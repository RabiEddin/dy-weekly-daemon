#!/bin/bash
# THE WEEKLY DAEMON 발행 — 한 방 스크립트
#   빌드(draft 제외) → PDF 경량화 → publish/ repo 커밋 + push (= GitHub Pages 발행)
# 사용: src/publish.sh            (배지 지정 + draft:false 후 실행)
set -euo pipefail

PROJECT="$(cd "$(dirname "$0")/.." && pwd)"
SITE="$PROJECT/site"
PUB="$PROJECT/publish"
DOCS="$PUB/docs"
BUILD="$SITE/public-publish"

# 0) draft 안내 (draft: true인 호는 이번 발행에서 제외됨)
drafts=$(grep -l "^draft: true$" "$PROJECT"/newspaper/*/index.md 2>/dev/null || true)
[ -n "$drafts" ] && echo "ℹ️  발행 제외(draft): $drafts"

# 0.5) 웹에서 눌러 둔 배지(data/badge_pending.json)를 md·PDF·위키에 반영.
#   발행 버튼으로 실행하면 배지 서버가 이미 반영한 뒤라 할 일이 없고, 이 스크립트를 직접 돌릴 때를 위한 것.
uv run --with pypdf --with pillow --with pdfminer.six python3 "$PROJECT/src/badge_server.py" --apply

# 1) remove-draft 켠 발행 빌드 (별도 출력 폴더 — 로컬 프리뷰 8081엔 영향 없음)
cd "$SITE"
perl -0pi -e 's/(remove-draft\n\s*enabled: )false/${1}true/' quartz.config.yaml
trap 'cd "$SITE" && perl -0pi -e "s/(remove-draft\n\s*enabled: )true/\${1}false/" quartz.config.yaml' EXIT
npx quartz build -o public-publish

# 1.5) 검색 인덱스 기사 단위 분해 — 검색 결과가 호(vol)가 아닌 기사 제목으로 뜨고 기사 앵커로 이동
python3 "$PROJECT/src/split_search_index.py" "$BUILD"

# 2) 사이트 → docs/ (PDF·기사 이미지 제외 동기화, GitHub Pages가 이 폴더를 서빙)
mkdir -p "$DOCS"
# --exclude='*.bak*': 롤백용 백업(index.md.bak-*, vol-NN.pdf.bak-*)이 newspaper/ 안에 있으면
#   Quartz가 정적 파일로 복사해 공개 repo까지 따라 올라간다 (2026-07-27에 5MB PDF 백업이
#   실제로 배포됨). 백업은 content 트리 밖에 두는 게 원칙이지만 이중으로 막는다.
rsync -a --delete --exclude='vol-*.pdf' --exclude='/20*/images/' --exclude='*.bak*' "$BUILD/" "$DOCS/"
echo "weekly-daemon.searchdoc.ai" > "$DOCS/CNAME"   # 커스텀 도메인 (Pages가 이 파일로 도메인 등록 유지)
touch "$DOCS/.nojekyll"

# 2.5) 기사 이미지 경량화 (원본이 갱신된 것만 — 폭 1400px 상한 + 재압축, 원본 불변)
for d in "$PROJECT"/newspaper/*/images; do
  week="$(basename "$(dirname "$d")")"
  [ -d "$DOCS/$week" ] || continue   # draft 제외된 주차
  uv run --with pillow python3 "$PROJECT/src/compress_img.py" "$d" "$DOCS/$week/images"
done

# 2.6) 이미지 lazy loading 부여 (스크롤로 보일 때만 다운로드 — 빌드 HTML 후처리)
find "$DOCS" -name '*.html' -exec perl -pi -e 's/<img (?![^>]*loading=)/<img loading="lazy" /g' {} +

# 2.7) 기사 짧은 앵커(#34-07) + 제목 클릭 링크 복사 — 호 페이지(/<주차>/index.html, 깊이 1)에만 주입.
#   rsync --delete가 매번 지우므로 여기서 다시 복사. 이미 태그가 있으면 건너뜀(멱등).
cp "$PROJECT/src/article_anchors.js" "$DOCS/static/article-anchors.js"
for f in "$DOCS"/20*/index.html; do
  perl -0pi -e 's#</body>#<script src="../static/article-anchors.js" defer></script></body># unless /article-anchors\.js/' "$f"
done

# 3) PDF 경량화 (원본이 갱신된 것만 — AAPL 사설키 제거 + 스탬프 dedup + 이미지 재압축)
for src in "$PROJECT"/newspaper/*/vol-*.pdf; do
  week="$(basename "$(dirname "$src")")"
  [ -d "$DOCS/$week" ] || continue   # draft 제외된 주차
  dst="$DOCS/$week/$(basename "$src")"
  if [ ! -f "$dst" ] || [ "$src" -nt "$dst" ]; then
    uv run --with pikepdf --with pillow python3 "$PROJECT/src/compress_pdf.py" "$src" "$dst" 2>/dev/null
  fi
done

# 4) 소스 백업 (디자인·스크립트·신문 md — 재해 복구용)
SRCDIR="$PUB/sources"
mkdir -p "$SRCDIR/site/toc-dist-patch/components" "$SRCDIR/site/search-dist-patch/components" "$SRCDIR/src" "$SRCDIR/newspaper"
cp "$SITE/quartz.config.yaml" "$SITE/quartz/styles/custom.scss" "$SRCDIR/site/"
cp "$SITE/.quartz/plugins/table-of-contents/dist/index.js" "$SRCDIR/site/toc-dist-patch/"
cp "$SITE/.quartz/plugins/table-of-contents/dist/components/index.js" "$SRCDIR/site/toc-dist-patch/components/"
# 검색 한글 bigram 패치 (플러그인 업데이트 시 재적용 필요)
cp "$SITE/.quartz/plugins/search/dist/index.js" "$SRCDIR/site/search-dist-patch/"
cp "$SITE/.quartz/plugins/search/dist/components/index.js" "$SRCDIR/site/search-dist-patch/components/"
for f in render_newspaper_md.py sync_stickers.py badge_server.py compress_pdf.py compress_img.py split_search_index.py serve.sh publish.sh \
         migrate_eyebrow.py migrate_pdf_stamps.py article_anchors.js; do
  cp "$PROJECT/src/$f" "$SRCDIR/src/"
done
cp "$PROJECT/newspaper/index.md" "$SRCDIR/newspaper/"
for d in "$PROJECT"/newspaper/*/; do
  w="$(basename "$d")"
  [ -d "$DOCS/$w" ] || continue   # draft 주차 제외 — 미발행 기사가 공개 repo에 선공개되는 것 방지
  [ -f "$d/index.md" ] && mkdir -p "$SRCDIR/newspaper/$w" && cp "$d/index.md" "$SRCDIR/newspaper/$w/"
done

# 5) 커밋 + push
cd "$PUB"
git add -A
if git diff --cached --quiet; then
  echo "변경 없음 — push 생략"
else
  git commit -m "publish $(date +%F)"
  git push origin main
  # 2026-07 GitHub Pages 장애 우회: push 후 배포를 API로 직접 트리거 (자동 배포가 실패해도 이걸로 뜸)
  gh api -X POST "repos/RabiEddin/dy-weekly-daemon/pages/builds" >/dev/null 2>&1 || true
  echo "✅ 발행 완료 → https://rabieddin.github.io/dy-weekly-daemon/ (반영까지 1~2분)"
fi
