#!/usr/bin/env python3
"""스티커 딸깍 도우미 서버 (로컬 전용, 127.0.0.1:8099).

웹 신문에서 기사 옆 버튼을 클릭하면 data/badge_pending.json 에 적어만 두고(화면은 바로 갱신),
발행할 때 한꺼번에 반영한다. 클릭마다 파일을 고치면 Quartz가 재빌드하며 탭을 새로고침하기 때문이다.
  1. newspaper/{week}/index.md 의 배지(div.badges) 추가/제거
  2. newspaper/{week}/vol-NN.pdf 에 스탬프 주석 삽입/제거 (헤드라인 위치 자동)
  3. 04_Wiki/research/weekly-daemon-vol-NN.md 색인 줄에 픽 마커 ⟨C⟩⟨E⟩⟨S⟩ 반영

실행:
  uv run --with pypdf --with pillow --with pdfminer.six python3 src/badge_server.py
  ... python3 src/badge_server.py --apply     # 대기 중인 배지만 반영하고 종료 (publish.sh가 호출)
"""
import contextlib
import fcntl
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unicodedata
import zlib
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
NEWS = PROJECT / "newspaper"
WIKI_RESEARCH = Path.home() / "Documents" / "04_Wiki" / "research"
BADGES = NEWS / "assets" / "badges"
PENDING = PROJECT / "data" / "badge_pending.json"    # newspaper/ 밖이라 Quartz가 감지하지 않는다

# 픽 종류와 등급. 중요도는 개수 반복이 아니라 에셋 색 변형(기본/강조) 2단계로 표현한다.
# claude 는 강조본이 없다 (19호 전수에서 98%가 1개 = 중요도 축이 없음).
KINDS = ("claude", "editors", "s7c")
HAS_KEY = {"claude": False, "editors": True, "s7c": True}
ALT = {"claude": "Claude's Pick", "editors": "Editor's Pick",
       "s7c": "Recommended for searchdoc"}


def _suffix(kind: str, level: str) -> str:
    return "-key" if (level == "key" and HAS_KEY[kind]) else ""


def sticker_png(kind: str, level: str = "base") -> Path:
    """PDF 스탬프용 정사각 로고. 정사각이라 edit_pdf의 정사각 CTM을 그대로 쓴다."""
    return BADGES / f"logo-{kind}{_suffix(kind, level)}.png"


def eyebrow_html(picks: dict[str, str]) -> str:
    """{kind: level} → 아이브로우 줄 HTML.

    가로 pill과 정사각 로고를 둘 다 심는다. 좁은 컬럼(288~444px)에서는 pill 3개가
    한 줄에 안 들어가므로 CSS 컨테이너 쿼리가 정사각으로 교체한다.
    """
    parts = []
    for k in KINDS:
        lv = picks.get(k)
        if lv is None:
            continue
        sfx = _suffix(k, lv)
        key_cls = " is-key" if sfx else ""
        alt = ALT[k] + (" (강조)" if sfx else "")
        parts.append(f'<img src="../assets/badges/pick-{k}{sfx}.png" '
                     f'class="pick pick-wide {k}{key_cls}" alt="{alt}">')
        parts.append(f'<img src="../assets/badges/logo-{k}{sfx}.png" '
                     f'class="pick pick-sq {k}{key_cls}" alt="{alt}">')
    return '<div class="eyebrow">' + " ".join(parts) + "</div>"


KIND_MARK = {"claude": "⟨C⟩", "editors": "⟨E⟩", "s7c": "⟨S⟩"}
# 아이브로우 줄에서 (종류, 강조여부) 추출 — pick-* 만 본다 (logo-* 는 같은 정보의 중복)
IMG_KIND_RE = re.compile(r'badges/pick-(claude|editors|s7c)(-key)?\.png')
EYEBROW_LINE_RE = re.compile(r'^(?:<!-- badge:\d+ -->|<div class="eyebrow">.*</div>)\s*$')
HEADLINE_RE = re.compile(r"^### ")


def norm(s: str) -> str:
    return re.sub(r"[\s ]+", "", unicodedata.normalize("NFC", s))


# ---------- md 편집 ----------

def edit_md(week: str, n: int, kind: str, level: str) -> str:
    """n번째(1-based) 기사의 아이브로우에서 kind 를 level 로 설정. 반환: 기사 제목.

    level: "none"(제거) / "base"(기본) / "key"(강조)

    아이브로우 줄은 헤드라인 **위**에 있다. 그래서 헤드라인에서 위로 거슬러
    올라가며 찾는다. 그리고 자리표시/아이브로우와 '### ' 사이에는 빈 줄이
    반드시 있어야 한다 — CommonMark HTML 블록은 빈 줄에서만 끝나므로 빈 줄이
    없으면 헤드라인이 raw 텍스트로 흡수돼 h3가 사라진다.
    """
    p = NEWS / week / "index.md"
    lines = p.read_text().splitlines()
    counter = 0
    for i, line in enumerate(lines):
        if not HEADLINE_RE.match(line):
            continue
        counter += 1
        if counter != n:
            continue
        title = line[4:].strip()

        # 헤드라인 위로 거슬러 올라가 아이브로우/자리표시 줄을 찾는다 (빈 줄 건너뜀)
        j = i - 1
        while j >= 0 and not lines[j].strip():
            j -= 1
        if j >= 0 and EYEBROW_LINE_RE.match(lines[j].strip()):
            picks = {m.group(1): ("key" if m.group(2) else "base")
                     for m in IMG_KIND_RE.finditer(lines[j])}
        else:
            # 없으면 헤드라인 바로 위에 새로 만든다 (+ 빈 줄 한 줄)
            lines.insert(i, "")
            lines.insert(i, "")
            j = i
            picks = {}

        if level == "none":
            picks.pop(kind, None)
        else:
            picks[kind] = level

        lines[j] = eyebrow_html(picks) if picks else f"<!-- badge:{n} -->"

        # ⚠️ 아이브로우 다음 줄은 반드시 빈 줄 (없으면 헤드라인이 흡수된다)
        if j + 1 >= len(lines) or lines[j + 1].strip():
            lines.insert(j + 1, "")
        p.write_text("\n".join(lines) + "\n")
        return title
    raise ValueError(f"기사 {n} 없음 (총 {counter})")


def read_md_picks(week: str) -> dict[int, dict[str, str]]:
    """현재 md의 기사별 {kind: level}. badge.js 초기 상태 표시에 쓴다."""
    lines = (NEWS / week / "index.md").read_text().splitlines()
    out: dict[int, dict[str, str]] = {}
    n = 0
    pending: dict[str, str] = {}
    for line in lines:
        if line.strip().startswith('<div class="eyebrow">'):
            pending = {m.group(1): ("key" if m.group(2) else "base")
                       for m in IMG_KIND_RE.finditer(line)}
        elif HEADLINE_RE.match(line):
            n += 1
            if pending:
                out[n] = pending
            pending = {}
    return out


# ---------- 위키 색인 마커 ----------

def edit_wiki(week: str, title: str, kind: str, op: str) -> bool:
    weeks = sorted(d.name for d in NEWS.iterdir() if d.is_dir() and d.name[:4].isdigit())
    if week not in weeks:
        return False
    vol = weeks.index(week) + 1
    wp = WIKI_RESEARCH / f"weekly-daemon-vol-{vol:02d}.md"
    if not wp.exists():
        return False
    key = norm(title)[:14]
    lines = wp.read_text().splitlines()
    mark = KIND_MARK[kind]
    for i, line in enumerate(lines):
        if not line.startswith("- ") or key not in norm(line)[:120]:
            continue
        if op == "add":
            lines[i] = line + " " + mark
        elif mark in line:
            lines[i] = "".join(line.rsplit(" " + mark, 1)) if (" " + mark) in line else line.replace(mark, "", 1)
        wp.write_text("\n".join(lines) + "\n")
        return True
    return False


# ---------- 대기 중인 배지 (발행 때 반영) ----------
# {주차: [{"n": 3, "title": "…", "kind": "claude", "level": "base"}, …]}  클릭 순서 유지 (PDF 도장 배치 순서)

@contextlib.contextmanager
def _pending_lock():
    """서버(클릭)와 publish.sh --apply 가 동시에 대기 파일을 고치지 않게 한다."""
    PENDING.parent.mkdir(parents=True, exist_ok=True)
    with PENDING.with_suffix(".lock").open("w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        yield


def _load_pending() -> dict[str, list[dict]]:
    return json.loads(PENDING.read_text()) if PENDING.exists() else {}


def _save_pending(data: dict[str, list[dict]]) -> None:
    data = {w: items for w, items in data.items() if items}
    tmp = PENDING.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1))
    tmp.replace(PENDING)


def pending_count() -> int:
    return sum(len(v) for v in _load_pending().values())


def _titles(week: str) -> list[str]:
    return [l[4:].strip() for l in (NEWS / week / "index.md").read_text().splitlines() if HEADLINE_RE.match(l)]


def _resolve_n(item: dict, titles: list[str]) -> int | None:
    """대기 항목의 현재 기사 번호. 클릭 뒤 md가 다시 만들어져 순서가 바뀌었으면 제목으로 찾는다."""
    if item["n"] <= len(titles) and titles[item["n"] - 1] == item["title"]:
        return item["n"]
    same = [i for i, t in enumerate(titles, 1) if t == item["title"]]
    return same[0] if len(same) == 1 else None


def set_pending(week: str, n: int, kind: str, level: str) -> str:
    """배지 변경을 대기 목록에 적는다. md의 현재 상태와 같아지면 항목을 지운다. 반환: 기사 제목."""
    titles = _titles(week)
    if not 1 <= n <= len(titles):
        raise ValueError(f"기사 {n} 없음 (총 {len(titles)})")
    title = titles[n - 1]
    with _pending_lock():
        data = _load_pending()
        items = [i for i in data.get(week, []) if not (i["title"] == title and i["kind"] == kind)]
        if read_md_picks(week).get(n, {}).get(kind, "none") != level:
            items.append({"n": n, "title": title, "kind": kind, "level": level})
        data[week] = items
        _save_pending(data)
    return title


def pending_picks(week: str) -> dict[int, dict[str, str]]:
    """badge.js가 md 상태 위에 덧그릴 대기 변경: {n: {kind: level|"none"}}."""
    out: dict[int, dict[str, str]] = {}
    items = _load_pending().get(week, [])
    titles = _titles(week) if items else []
    for i in items:
        n = _resolve_n(i, titles)
        if n:
            out.setdefault(n, {})[i["kind"]] = i["level"]
    return out


def apply_pending() -> int:
    """대기 중인 배지를 md·PDF·위키에 반영. 반환: 반영 건수.

    PDF는 임시 사본에 도장을 다 찍은 뒤 한 번에 바꿔 넣는다 (Quartz 재빌드·새로고침을 1회로).
    기사를 못 찾은 항목이 있으면 대기 목록에서 빼고 예외를 낸다 → 발행이 멈추고 화면에 알린다.
    """
    done, lost = 0, []
    with _pending_lock():
        data = _load_pending()
        for week in list(data):
            titles = _titles(week) if (NEWS / week / "index.md").exists() else []
            todo = []
            for i in data[week]:
                n = _resolve_n(i, titles)
                if n:
                    todo.append((n, i))
                else:
                    lost.append(f"{week} '{i['title']}' {i['kind']}")
            pdf = _pdf_path(week) if todo else None
            with tempfile.TemporaryDirectory(dir=PENDING.parent) as td:
                tmp = None
                if pdf and pdf.exists():
                    tmp = Path(shutil.copy2(pdf, Path(td) / pdf.name))
                    stamped = False
                    for n, i in todo:
                        try:
                            ok = edit_pdf(week, n, i["title"], i["kind"], i["level"], tmp)
                        except Exception as e:
                            ok = f"error: {e}"
                        stamped = stamped or ok is True
                        if ok is not True and i["level"] != "none":
                            print(f"⚠️  PDF 도장 실패(웹만 반영): {i['title']} — {ok}", flush=True)
                for n, i in todo:
                    edit_md(week, n, i["kind"], i["level"])
                    edit_wiki(week, i["title"], i["kind"], "remove" if i["level"] == "none" else "add")
                if tmp and stamped:
                    tmp.replace(pdf)
            done += len(todo)
            del data[week]
            _save_pending(data)
    if done:
        print(f"배지 {done}건을 md·PDF에 반영", flush=True)
    if lost:
        raise ValueError("기사를 찾지 못해 배지 변경을 취소했습니다. 확인 후 다시 발행하세요: " + ", ".join(lost))
    return done


# ---------- 발행 ----------

PUBLISH_STATE = {"running": False, "ok": None, "log": "", "released": None}


def _latest_week():
    weeks = sorted(d for d in NEWS.iterdir() if d.is_dir() and d.name[:4].isdigit())
    return weeks[-1] if weeks else None


def _latest_draft():
    """최신 호가 draft: true면 주차명, 아니면 None."""
    d = _latest_week()
    if d and re.search(r"^draft: true$", (d / "index.md").read_text(), re.M):
        return d.name
    return None


def _release_draft(week: str) -> None:
    p = NEWS / week / "index.md"
    p.write_text(re.sub(r"^draft: true$", "draft: false", p.read_text(), count=1, flags=re.M))


def _run_publish(week: str | None):
    # 로그인 셸 + ~/.zshrc 로 npx/uv/gh/git 인증 환경 확보 (데몬에서 실행되므로)
    cmd = f'source ~/.zshrc >/dev/null 2>&1; exec "{PROJECT}/src/publish.sh"'
    try:
        n = apply_pending()            # draft 해제보다 먼저: 실패하면 draft인 채로 멈춘다
        if n:
            PUBLISH_STATE["log"] += f"배지 {n}건 반영\n"
        if week:
            _release_draft(week)
        proc = subprocess.Popen(
            ["/bin/zsh", "-lc", cmd], cwd=str(PROJECT), text=True,
            stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            env={**os.environ, "GIT_TERMINAL_PROMPT": "0"},
        )
        for line in proc.stdout:
            PUBLISH_STATE["log"] += line
        PUBLISH_STATE["ok"] = proc.wait() == 0
    except Exception as e:
        PUBLISH_STATE["log"] += f"\n{e}"
        PUBLISH_STATE["ok"] = False
    finally:
        PUBLISH_STATE["running"] = False


def start_publish() -> str | None:
    """대기 배지 반영 + 최신 호 draft 해제 + publish.sh 백그라운드 실행. 반환: 해제한 주차명(없으면 None)."""
    if PUBLISH_STATE["running"]:
        raise ValueError("이미 발행이 진행 중입니다")
    week = _latest_draft()
    PUBLISH_STATE.update(running=True, ok=None, log="", released=week)
    threading.Thread(target=_run_publish, args=(week,), daemon=True).start()
    return week


# ---------- PDF 스탬프 ----------

class _Row:
    """pdfminer가 한 행을 여러 조각으로 끊은 것을 이어 붙인 논리 줄 (LTTextLine과 같은 속성만)."""

    def __init__(self, parts):
        self.parts = parts
        self.x0, self.x1 = parts[0].x0, parts[-1].x1
        self.y0, self.y1 = min(p.y0 for p in parts), max(p.y1 for p in parts)
        self.height = max(p.height for p in parts)

    def get_text(self):
        return "".join(p.get_text().rstrip("\n") for p in self.parts) + "\n"


def _merge_row_fragments(lines, mid_x: float):
    """양쪽 정렬 제목은 단어 간격이 넓어 pdfminer가 '건축 AI:' | '렌더링 도구에서…'처럼 끊는다.
    같은 행·같은 칼럼(페이지 좌/우 절반)의 조각을 왼쪽부터 이어 붙인다. 조각 간격(최대 ~70pt)이
    칼럼 사이 간격(최소 ~18pt)보다 커서 간격 기준으로는 못 가르므로 칼럼으로 가른다."""
    out, used = [], set()
    for l in sorted(lines, key=lambda l: l.x0):
        if id(l) in used:
            continue
        parts = [l]
        used.add(id(l))
        for m in sorted(lines, key=lambda m: m.x0):
            if (id(m) not in used and abs(m.y0 - l.y0) < 1.5 and abs(m.height - l.height) < l.height * 0.2
                    and m.x0 >= parts[-1].x1 and (m.x0 < mid_x) == (l.x0 < mid_x)):
                parts.append(m)
                used.add(id(m))
        out.append(parts[0] if len(parts) == 1 else _Row(parts))
    return out


def _find_anchor(pdf_path: Path, title: str):
    """제목의 마지막 줄 기준 앵커 탐색.

    반환: (page, last_x0, last_x1, last_y0, last_y1, col_right, n_lines)
    제목이 줄바꿈되면 이어지는 줄(같은 x0, 바로 아래, 비슷한 높이)을 따라가
    마지막 줄을 찾는다. col_right = 제목 줄들의 최대 x1 (칼럼 오른쪽 추정).
    """
    from pdfminer.high_level import extract_pages
    from pdfminer.layout import LTTextContainer, LTTextLine
    key = norm(title)
    klen = min(12, len(key))
    # 전 페이지에서 후보 수집 → 본문에 제목 앞부분이 등장해도(예: "Claude Code…")
    # 글자가 가장 큰 줄(제목 폰트)을 채택해 오매칭 방지
    pages = []
    cands = []
    for pidx, layout in enumerate(extract_pages(str(pdf_path))):
        all_lines = []
        for el in layout:
            if isinstance(el, LTTextContainer):
                all_lines.extend(l for l in el if isinstance(l, LTTextLine))
        all_lines = _merge_row_fragments(all_lines, layout.width / 2)
        pages.append(all_lines)
        for line in all_lines:
            nt = norm(line.get_text())
            # ① 보통은 줄 앞부분이 제목 앞 klen자로 시작한다.
            # ② 제목이 짧게 끊긴 줄(예: 'PIKE-RAG:' 9자, 'ClaudeCode:' 11자)은
            #    줄 자체가 klen보다 짧아 ①이 실패한다. 그 경우 반대 방향으로 —
            #    줄 전체가 제목의 접두인지 — 확인한다. 아래 while 루프가 이어지는
            #    줄을 따라가므로 첫 줄만 잡히면 된다.
            if nt[: klen + 2].startswith(key[:klen]) or (len(nt) >= 6 and key.startswith(nt)):
                cands.append((pidx, line))
    if not cands:
        return None
    pidx, line = max(cands, key=lambda c: c[1].height)
    all_lines = pages[pidx]
    tls = [line]
    acc = norm(line.get_text())
    h0 = line.height
    cur = line
    while len(acc) < len(key) - 1:
        nxt = None
        for l2 in all_lines:
            if l2 in tls or abs(l2.height - h0) > h0 * 0.35:
                continue
            if abs(l2.x0 - cur.x0) < 12 and -2 <= (cur.y0 - l2.y1) < h0 * 1.2:
                nxt = l2
                break
        if not nxt:
            break
        tls.append(nxt)
        acc += norm(nxt.get_text())
        cur = nxt
    first, last = tls[0], tls[-1]
    return (pidx, first.x0, first.x1, first.y0, first.y1,
            last.x0, last.x1, last.y0, last.y1, max(l.x1 for l in tls), len(tls))


def _pdf_path(week: str) -> Path:
    weeks = sorted(d.name for d in NEWS.iterdir() if d.is_dir() and d.name[:4].isdigit())
    return NEWS / week / f"vol-{weeks.index(week) + 1:02d}.pdf"


def edit_pdf(week: str, n: int, title: str, kind: str, level: str, pdf_path: Path | None = None) -> bool:
    """(kind, n) 스탬프를 level 로 설정. level: "none" / "base" / "key".

    종류당 스탬프는 항상 최대 1개다 (등급은 색 변형으로 표현하므로 반복이 없다).
    등급만 바뀌는 경우 기존 좌표를 그대로 재사용해 손으로 맞춘 위치를 잃지 않는다.
    """
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import (ArrayObject, DictionaryObject, FloatObject,
                               NameObject, NumberObject, StreamObject, TextStringObject)
    from PIL import Image

    pdf_path = pdf_path or _pdf_path(week)
    if not pdf_path.exists():
        return False

    nm = f"dybadge:{kind}:{n}"
    reader = PdfReader(pdf_path)
    writer = PdfWriter()
    writer.append(reader)

    # 같은 (kind, n) 스탬프가 이미 있으면 (쪽, 좌표)를 챙겨두고 제거한다.
    # 등급 변경 = 제거 후 '같은 자리'에 다시 붙이기 → 손으로 맞춘 위치를 잃지 않는다.
    prev = None                      # (pidx, rect)
    for pi, page in enumerate(writer.pages):
        annots = page.get("/Annots")
        if not annots:
            continue
        keep = ArrayObject()
        for a in annots:
            o = a.get_object()
            if str(o.get("/NM", "")) == nm:
                if prev is None:
                    prev = (pi, [float(v) for v in o["/Rect"]])
                continue
            keep.append(a)
        page[NameObject("/Annots")] = keep

    def _save() -> bool:
        tmp = pdf_path.with_suffix(".tmp.pdf")
        with tmp.open("wb") as f:
            writer.write(f)
        PdfReader(tmp)               # 검증: 깨졌으면 예외 → 원본 보존
        tmp.replace(pdf_path)
        return True

    if level == "none":
        return _save() if prev is not None else False

    size = 34.0
    if prev is not None:
        pidx, rect = prev
        page = writer.pages[pidx]
    else:
        anchor = _find_anchor(pdf_path, title)
        if not anchor:
            return False
        pidx, fx0, fx1, fy0, fy1, lx0, lx1, ly0, ly1, col_right, nlines = anchor
        page = writer.pages[pidx]
        # 같은 기사의 다른 종류 스탬프 x좌표 — 좌표 기준으로 다음 슬롯 배정
        # (뗐다 다시 붙여도 남은 스탬프와 안 겹침)
        xs = []
        for a in page.get("/Annots") or []:
            o_ = a.get_object()
            nm_ = str(o_.get("/NM", ""))
            if nm_.startswith("dybadge:") and nm_.split(":")[-1] == str(n):
                xs.append(float(o_["/Rect"][0]))
        step = size * 0.55
        if n == 1:
            # 헤드라인: 마지막 줄 끝 오른쪽 (한 줄이면 제목 끝 아래)
            if nlines >= 2:
                x0 = (max(xs) + step) if xs else (lx1 + 6)
                x0 = min(x0, col_right - size + 14)
                y0 = ly1 - size + 10
            else:
                x0 = (min(xs) - step) if xs else (lx1 - size + 4)
                y0 = ly0 - size - 2
        else:
            # 일반 기사: 제목 왼쪽 위 (추가 스탬프는 오른쪽으로)
            x0 = (max(xs) + step) if xs else (fx0 - 4)
            y0 = fy1 - 6  # 스탬프 하단이 제목 첫 줄 상단에 살짝 걸침
        x0 = max(8.0, min(x0, float(page.mediabox.width) - size - 4))
        rect = [x0, y0, x0 + size, y0 + size]

    img = Image.open(sticker_png(kind, level)).convert("RGBA")
    img.thumbnail((160, 160))
    w, h = img.size
    rgb = zlib.compress(img.convert("RGB").tobytes())
    alpha = zlib.compress(img.getchannel("A").tobytes())

    smask = StreamObject()
    smask._data = alpha
    smask.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Image"),
                  NameObject("/Width"): NumberObject(w), NameObject("/Height"): NumberObject(h),
                  NameObject("/ColorSpace"): NameObject("/DeviceGray"), NameObject("/BitsPerComponent"): NumberObject(8),
                  NameObject("/Filter"): NameObject("/FlateDecode")})
    smask_ref = writer._add_object(smask)

    imx = StreamObject()
    imx._data = rgb
    imx.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Image"),
                NameObject("/Width"): NumberObject(w), NameObject("/Height"): NumberObject(h),
                NameObject("/ColorSpace"): NameObject("/DeviceRGB"), NameObject("/BitsPerComponent"): NumberObject(8),
                NameObject("/Filter"): NameObject("/FlateDecode"), NameObject("/SMask"): smask_ref})
    imx_ref = writer._add_object(imx)

    form = StreamObject()
    form._data = f"q {size} 0 0 {size} 0 0 cm /Im0 Do Q".encode()
    form.update({NameObject("/Type"): NameObject("/XObject"), NameObject("/Subtype"): NameObject("/Form"),
                 NameObject("/BBox"): ArrayObject([NumberObject(0), NumberObject(0), FloatObject(size), FloatObject(size)]),
                 NameObject("/Resources"): DictionaryObject({NameObject("/XObject"): DictionaryObject({NameObject("/Im0"): imx_ref})})})
    form_ref = writer._add_object(form)

    annot = DictionaryObject({
        NameObject("/Type"): NameObject("/Annot"), NameObject("/Subtype"): NameObject("/Stamp"),
        NameObject("/Rect"): ArrayObject([FloatObject(v) for v in rect]),
        NameObject("/AP"): DictionaryObject({NameObject("/N"): form_ref}),
        NameObject("/NM"): TextStringObject(nm), NameObject("/F"): NumberObject(4),
    })
    annot_ref = writer._add_object(annot)
    annots = page.get("/Annots")
    if annots is None:
        page[NameObject("/Annots")] = ArrayObject([annot_ref])
    else:
        annots.append(annot_ref)

    return _save()

# ---------- 클라이언트 스크립트 ----------

BADGE_JS = r"""
(function () {
  if (!/^(localhost|127\.0\.0\.1)$/.test(location.hostname)) return;
  var API = "http://127.0.0.1:8099";

  // ---- 발행 버튼 (localhost 전용, 모든 페이지 우하단) ----
  var btn = document.createElement("button");
  btn.textContent = "발행";
  btn.style.cssText = "position:fixed;right:18px;bottom:18px;z-index:9999;" +
    "padding:10px 20px;border:none;border-radius:24px;cursor:pointer;" +
    "background:#6B3FA0;color:#fff;font-weight:700;font-size:14px;font-family:inherit;" +
    "box-shadow:0 2px 8px rgba(0,0,0,.3);";
  document.body.appendChild(btn);

  // 배지 클릭은 대기 목록에만 쌓이고 발행할 때 md·PDF에 반영된다 → 버튼에 건수를 보여준다
  var pendingCount = 0;
  function setPending(c) {
    pendingCount = c || 0;
    if (!btn.disabled) setIdle();
  }

  function setBusy(last) {
    btn.disabled = true;
    btn.style.opacity = ".6";
    btn.style.cursor = "wait";
    btn.textContent = "발행 중…";
    btn.title = last || "";
  }
  function setIdle() {
    btn.disabled = false;
    btn.style.opacity = "1";
    btn.style.cursor = "pointer";
    btn.textContent = pendingCount ? "발행 (배지 " + pendingCount + ")" : "발행";
    btn.title = pendingCount ? "발행하면 배지 변경 " + pendingCount + "건이 md·PDF에 반영됩니다" : "";
  }

  function pollPublish() {
    fetch(API + "/api/publish/status").then(function (r) { return r.json(); }).then(function (s) {
      if (s.running) {
        setBusy(s.last);
        setTimeout(pollPublish, 3000);
        return;
      }
      pendingCount = s.pending || 0;
      if (s.ok === true) {
        setIdle();
        alert("✅ 발행 완료 — 1~2분 후 라이브 반영\nhttps://rabieddin.github.io/dy-weekly-daemon/" +
          (s.released ? "\n(draft 해제: " + s.released + ")" : ""));
      } else if (s.ok === false) {
        setIdle();
        alert("❌ 발행 실패:\n" + (s.tail || "로그 없음"));
      } else {
        setIdle();
      }
    }).catch(function () { setIdle(); });
  }

  btn.addEventListener("click", function () {
    fetch(API + "/api/publish/status").then(function (r) { return r.json(); }).then(function (s) {
      if (s.running) { setBusy(s.last); pollPublish(); return; }
      var msg = s.latest_draft
        ? "이번 호(" + s.latest_draft + ") draft를 해제하고 발행할까요?"
        : "새 draft 없음 — 현재 상태 그대로 재발행할까요?";
      if (s.pending) msg += "\n배지 변경 " + s.pending + "건을 md·PDF에 반영합니다.";
      if (!confirm(msg + "\n(빌드+업로드 1~3분 소요)")) return;
      setBusy("");
      fetch(API + "/api/publish", { method: "POST" }).then(function (r) { return r.json(); }).then(function (res) {
        if (!res.ok) { setIdle(); alert("발행 시작 실패: " + res.error); return; }
        pollPublish();
      }).catch(function () { setIdle(); alert("배지 서버가 꺼져 있습니다"); });
    }).catch(function () { alert("배지 서버가 꺼져 있습니다"); });
  });

  // 페이지 이동 후에도 진행 중이던 발행 이어서 표시
  fetch(API + "/api/publish/status").then(function (r) { return r.json(); }).then(function (s) {
    setPending(s.pending);
    if (s.running) { setBusy(s.last); pollPublish(); }
  }).catch(function () {});

  var slug = document.body.dataset.slug || "";
  var m = slug.match(/^(\d{4}-\d{2}-\d{2}_\d{2}-\d{2})/);
  if (!m) return;
  var week = m[1];
  var ALT = { claude: "Claude's Pick", editors: "Editor's Pick", s7c: "Recommended for searchdoc" };
  // 컨트롤 5개: 기본/강조를 각각 따로 둔다 (숨은 순환 없이 한 번에 고르기)
  var VARIANTS = [
    { kind: "claude",  level: "base" },
    { kind: "editors", level: "base" },
    { kind: "editors", level: "key"  },
    { kind: "s7c",     level: "base" },
    { kind: "s7c",     level: "key"  }
  ];
  function sfx(level) { return level === "key" ? "-key" : ""; }
  function pathOf(prefix, kind, level) {
    return "../assets/badges/" + prefix + "-" + kind + sfx(level) + ".png";
  }

  function post(n, kind, level, cb) {
    fetch("http://127.0.0.1:8099/api/badge", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ week: week, n: n, kind: kind, level: level }),
    }).then(function (r) { return r.json(); })
      .then(function (res) {
        if (!(res && res.ok)) { alert("실패: " + (res && res.error)); return; }
        setPending(res.pending);
        // PDF 앵커를 못 찾으면 조용히 웹에만 붙는다(2026-09-27 Vol.28 '건축 AI') → 누를 때 미리 알린다
        if (level !== "none" && res.pdf !== true) alert("발행해도 PDF에는 도장이 안 붙습니다(웹만 반영): " + res.title + " — " + res.pdf);
        cb(res);
      })
      .catch(function () { alert("배지 서버가 꺼져 있습니다"); });
  }

  // 아이브로우 줄은 헤드라인 '앞'에 있다 → 이전 형제로 거슬러 찾는다.
  // (구버전은 앞으로 훑어서, 줄이 위로 옮겨간 뒤로는 본문 <p>를 만나 null을
  //  반환하고 헤드라인 뒤에 빈 줄을 새로 만드는 버그가 있었다)
  function eyebrowFor(h3) {
    var el = h3.previousElementSibling;
    for (var i = 0; i < 3 && el; i++) {
      if (el.classList && el.classList.contains("eyebrow")) return el;
      if (["H2", "H3"].indexOf(el.tagName) >= 0) break;
      el = el.previousElementSibling;
    }
    return null;
  }
  function ensureEyebrow(h3) {
    var div = eyebrowFor(h3);
    if (!div) {
      div = document.createElement("div");
      div.className = "eyebrow";
      h3.insertAdjacentElement("beforebegin", div);
    }
    return div;
  }
  function readLevels(h3) {
    var out = {}, div = eyebrowFor(h3);
    if (!div) return out;
    Array.from(div.querySelectorAll("img.pick-wide")).forEach(function (img) {
      var mm = img.getAttribute("src").match(/pick-(claude|editors|s7c)(-key)?\.png/);
      if (mm) out[mm[1]] = mm[2] ? "key" : "base";
    });
    return out;
  }

  function build(h3, n, levels, paint) {
    var div = ensureEyebrow(h3);
    div.innerHTML = "";
    ["claude", "editors", "s7c"].forEach(function (kind) {
      var lv = levels[kind];
      if (!lv) return;
      [["pick", "pick-wide"], ["logo", "pick-sq"]].forEach(function (pair) {
        var img = document.createElement("img");
        img.src = pathOf(pair[0], kind, lv);
        img.className = "pick " + pair[1] + " " + kind + (lv === "key" ? " is-key" : "");
        img.alt = ALT[kind];
        // 기존 동작: 붙은 스티커를 클릭하면 뗀다
        img.dataset.removable = "1";
        img.title = ALT[kind] + " — 클릭하면 뗍니다";
        img.addEventListener("click", function () {
          post(n, kind, "none", function () {
            delete levels[kind];
            build(h3, n, levels, paint);
            paint();
          });
        });
        div.appendChild(img);
        div.appendChild(document.createTextNode(" "));
      });
    });
    if (!Object.keys(levels).length) div.remove();
  }

  var article = document.querySelector(".center article");
  if (!article) return;
  function init(pending) {
    Array.from(article.querySelectorAll("h3")).forEach(function (h3, idx) {
      var n = idx + 1;
      var levels = readLevels(h3);
      // 아직 발행 전이라 md에 없는 변경을 덧그린다
      var wait = pending[n] || {};
      Object.keys(wait).forEach(function (k) {
        if (wait[k] === "none") delete levels[k]; else levels[k] = wait[k];
      });
      var ctrl = document.createElement("span");
      ctrl.className = "badge-controls";
      var imgs = [];
      function paint() {
        imgs.forEach(function (o) {
          var on = levels[o.v.kind] === o.v.level;
          o.el.dataset.active = on ? "1" : "0";
          o.el.title = ALT[o.v.kind] + (o.v.level === "key" ? " (강조)" : "")
                     + (on ? " — 적용됨" : " 붙이기");
        });
      }
      VARIANTS.forEach(function (v) {
        var b = document.createElement("img");
        b.src = pathOf("logo", v.kind, v.level);     // 컨트롤은 정사각 로고 (작아도 알아보기 쉬움)
        b.addEventListener("click", function (e) {
          e.stopPropagation();
          if (levels[v.kind] === v.level) return;    // 이미 그 등급이면 아무것도 안 함
          post(n, v.kind, v.level, function () {
            levels[v.kind] = v.level;
            build(h3, n, levels, paint);
            paint();
          });
        });
        imgs.push({ el: b, v: v });
        ctrl.appendChild(b);
      });
      h3.appendChild(ctrl);
      paint();
      // 이미 붙어 있는 스티커에도 떼기 동작을 걸어준다
      build(h3, n, levels, paint);
    });
  }
  fetch(API + "/api/badge/pending?week=" + week).then(function (r) { return r.json(); })
    .catch(function () { return {}; }).then(init);
})();
"""


class Handler(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json"):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_OPTIONS(self):
        self._send(200, "{}")

    def do_GET(self):
        if self.path == "/badge.js":
            self._send(200, BADGE_JS, "application/javascript")
        elif self.path == "/ping":
            self._send(200, '{"ok":true}')
        elif self.path.startswith("/api/badge/pending?week="):
            week = self.path.split("=", 1)[1]
            ok = re.fullmatch(r"\d{4}-\d{2}-\d{2}_\d{2}-\d{2}", week) and (NEWS / week / "index.md").exists()
            self._send(200, json.dumps(pending_picks(week) if ok else {}))
        elif self.path == "/api/publish/status":
            lines = [l for l in PUBLISH_STATE["log"].splitlines() if l.strip()]
            self._send(200, json.dumps({
                "running": PUBLISH_STATE["running"], "ok": PUBLISH_STATE["ok"],
                "released": PUBLISH_STATE["released"],
                "last": lines[-1] if lines else "",
                "tail": "\n".join(lines[-15:]),
                "latest_draft": _latest_draft(), "pending": pending_count(),
            }, ensure_ascii=False))
        else:
            self._send(404, '{"error":"not found"}')

    def do_POST(self):
        if self.path == "/api/publish":
            try:
                released = start_publish()
                return self._send(200, json.dumps({"ok": True, "released": released}, ensure_ascii=False))
            except Exception as e:
                return self._send(500, json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False))
        if self.path != "/api/badge":
            return self._send(404, '{"error":"not found"}')
        try:
            req = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            week, n, kind = req["week"], int(req["n"]), req["kind"]
            # level: none/base/key (3단계 토글). 구버전 클라이언트의 op=add/remove 도 받는다.
            level = req.get("level") or {"add": "base", "remove": "none"}.get(req.get("op"))
            assert kind in KINDS and level in ("none", "base", "key")
            assert re.fullmatch(r"\d{4}-\d{2}-\d{2}_\d{2}-\d{2}", week)
            title = set_pending(week, n, kind, level)
            # 읽기만 한다: 발행 때 PDF에서 제목 자리를 찾을 수 있는지 미리 확인
            pdf_ok = True
            if level != "none":
                try:
                    pdf_ok = _find_anchor(_pdf_path(week), title) is not None
                except Exception as e:
                    pdf_ok = f"error: {e}"
            self._send(200, json.dumps({"ok": True, "title": title, "level": level,
                                        "pending": pending_count(), "pdf": pdf_ok}, ensure_ascii=False))
        except Exception as e:
            self._send(500, json.dumps({"ok": False, "error": str(e)}, ensure_ascii=False))

    def log_message(self, fmt, *args):
        pass


if __name__ == "__main__":
    if "--apply" in sys.argv:
        try:
            apply_pending()
        except ValueError as e:
            sys.exit(f"❌ {e}")
        sys.exit(0)
    print("badge server: http://127.0.0.1:8099 (ctrl+c로 종료)")
    HTTPServer(("127.0.0.1", 8099), Handler).serve_forever()
