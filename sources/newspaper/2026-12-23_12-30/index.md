---
title: "Vol.42 (12/23-12/30)"
date: 2026-12-30
draft: false
---

<div class="masthead"><div class="mast-title">THE WEEKLY DAEMON</div><div class="mast-meta"><span>Vol.42 12/23 - 12/30</span><span>WEEKLY TECH &amp; AI DIGEST</span><span>19 Articles This Week</span></div></div>

## CLAUDE'S PICK

<div class="eyebrow"><img src="../assets/badges/pick-claude.png" class="pick pick-wide claude" alt="Claude's Pick"> <img src="../assets/badges/logo-claude.png" class="pick pick-sq claude" alt="Claude's Pick"> <img src="../assets/badges/pick-editors.png" class="pick pick-wide editors" alt="Editor's Pick"> <img src="../assets/badges/logo-editors.png" class="pick pick-sq editors" alt="Editor's Pick"> <img src="../assets/badges/pick-s7c.png" class="pick pick-wide s7c" alt="Recommended for searchdoc"> <img src="../assets/badges/logo-s7c.png" class="pick pick-sq s7c" alt="Recommended for searchdoc"></div>

### Gradiated: 의사결정 모델 학습을 위한 오픈소스 도구

반복적인 판단 업무에서 범용 LLM 대신 특화된 의사결정 모델을 사용하면 효율성이 높다는 문제 인식 아래, Gradiated는 오픈소스 학습 도구 grad와 의사결정 모델 linden-1을 제공한다. 기존 모델의 가중치를 고정하고 작은 신경망만 추가로 학습하면 500개 이상의 라벨링된 사례로도 업무 특화 모델을 만들 수 있으며, linden-1은 같은 질문에 범용 모델 대비 출력 토큰 0개로 선택지별 확률을 반환해 비용과 지연시간을 대폭 절감한다.

**핵심 포인트:** 핵심 성과: 의사결정 모델이 OpenRouter 전체 요청의 21%를 차지하며 빠르게 성장 중이며, linden-1은 Gemma 4 31B 기반으로 학습해 하루 만에 경쟁 모델 Jev를 성능으로 앞섬. 100M-27B 규모의 소형 모델이 프론티어 모델 대비 100-1000배 저비용으로 프로덕션 환경에서 활용 가능하다.

🔗 [news.hada.io/topic?id=39609](https://news.hada.io/topic?id=39609)

*기타 (Others)*

<div class="eyebrow"><img src="../assets/badges/pick-claude.png" class="pick pick-wide claude" alt="Claude's Pick"> <img src="../assets/badges/logo-claude.png" class="pick pick-sq claude" alt="Claude's Pick"> <img src="../assets/badges/pick-s7c-key.png" class="pick pick-wide s7c is-key" alt="Recommended for searchdoc (강조)"> <img src="../assets/badges/logo-s7c-key.png" class="pick pick-sq s7c is-key" alt="Recommended for searchdoc (강조)"></div>

### CADFlow — 전문가급 CAD 작업 평가 벤치마크

![CADFlow — 전문가급 CAD 작업 평가 벤치마크](images/05.jpg)

AI 에이전트가 실무 CAD 작업을 완수할 수 있는지 평가하기 위한 벤치마크 부재 문제를 해결한다. CADFlow는 기계 설계, 건축, 회로 등 5개 분야의 전문가급 과제 130개를 포함하며, 도면과 사양서, 기존 파일을 함께 보고 복잡한 작업 흐름을 수행해야 한다. 최첨단 멀티모달 모델 12개 평가 결과 최고 71.93점에 그쳐, 기본 형상 생성은 가능하나 장시간 일관성 유지와 제조 요건 충족에서 한계를 드러냈다.

**핵심 포인트:** 핵심 성과: 130개 실무 CAD 과제로 구성된 첫 대규모 벤치마크 구축, 명시적 제약 코드 검사와 독립 에이전트 검수를 통한 엄격한 평가 체계 확립, 현존 최강 멀티모달 모델도 71.93점의 낮은 성과를 기록해 실무 CAD 자동화의 긴급 개선 필요성 입증.

🔗 [arxiv.org/abs/2612.41332](https://arxiv.org/abs/2612.41332)

*논문 (Papers)*

<div class="eyebrow"><img src="../assets/badges/pick-claude.png" class="pick pick-wide claude" alt="Claude's Pick"> <img src="../assets/badges/logo-claude.png" class="pick pick-sq claude" alt="Claude's Pick"> <img src="../assets/badges/pick-editors-key.png" class="pick pick-wide editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/logo-editors-key.png" class="pick pick-sq editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/pick-s7c-key.png" class="pick pick-wide s7c is-key" alt="Recommended for searchdoc (강조)"> <img src="../assets/badges/logo-s7c-key.png" class="pick pick-sq s7c is-key" alt="Recommended for searchdoc (강조)"></div>

### E-LongRAG: 긴 문서 RAG의 지연 시간을 70% 단축하는 적응형 필터링

![E-LongRAG: 긴 문서 RAG의 지연 시간을 70% 단축하는 적응형 필터링](images/03.jpg)

긴 문서 RAG에서 맥락을 유지하려고 청크 크기를 늘리면 프롬프트 길이, 지연 시간, 노이즈가 함께 증가하는 문제를 해결한다. E-LongRAG은 초기 검색과 프롬프트 구성을 분리하고, 밀집 검색과 BM25를 조합하여 청크를 찾은 뒤 문단 단위로 세분화한다. MiniLM 크로스 인코더로 각 문단을 채점하고 질의별 임계값과 중복 제거로 필터링하여 프롬프트 길이 70% 감소, GPU 지연 시간 1.8배 단축을 달성했다.

**핵심 포인트:** 핵심 성과: HotpotQA 검증에서 프롬프트 길이 70% 감소, 전체 GPU 지연 시간 1.8배 단축, 답변 토큰 F1을 25.0%에서 34.0%로 상향. 8,000토큰 문서에서 답변 위치 변화에 관계없이 2.95배 빠른 실행 속도 유지.

🔗 [arxiv.org/abs/2612.39410v1](https://arxiv.org/abs/2612.39410v1)

*논문 (Papers)*


## AI & RESEARCH

<!-- badge:4 -->

### Claude Code — AI에게 큰 작업을 맡기는 12가지 효과적인 방법

AI 모델에게 복잡한 작업을 지시할 때 단순한 순서 지시보다는 명확한 목표와 성공 기준을 제시하는 것이 훨씬 효율적이라는 문제를 다룬다. Addy Osmani가 제시한 방법론에 따르면, 구체적인 목표(숫자, 예시, 완성 기준)를 명시하고 해결 방법은 AI에게 맡길 때 더 최적화된 결과를 얻을 수 있다. 실제 사례로 2만 건 데이터 저장 시간을 3.2초에서 0.04초로 단축한 성과를 보여준다.

**핵심 포인트:** 핵심 성과: 명확한 목표 제시 방식으로 작업 성능을 대폭 향상(3.2초 → 0.04초), 목표가 애매하면 본보기를 제공하여 AI의 최적화 능력을 극대화하는 12가지 실용적 프롬프트 기법 제시

🔗 [x.com/addyosmani/status/21367233079532629…](https://x.com/addyosmani/status/2136723307953262903)

*기타 (Others)*

<div class="eyebrow"><img src="../assets/badges/pick-editors-key.png" class="pick pick-wide editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/logo-editors-key.png" class="pick pick-sq editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/pick-s7c-key.png" class="pick pick-wide s7c is-key" alt="Recommended for searchdoc (강조)"> <img src="../assets/badges/logo-s7c-key.png" class="pick pick-sq s7c is-key" alt="Recommended for searchdoc (강조)"></div>

### TENANT: 엔터프라이즈 검색의 조직 용어 자동 학습 프레임워크

![TENANT: 엔터프라이즈 검색의 조직 용어 자동 학습 프레임워크](images/08.jpg)

엔터프라이즈 검색에서 조직별 고유한 은어와 별칭으로 인한 의도 인식 오류가 발생하는 문제를 해결하는 자가 진화형 메타데이터 프레임워크. TENANT는 불만족 피드백 루프와 다양성 보존 클러스터링을 통해 조직별 용어를 학습하고, 커넥터당 300토큰 예산 제약 하에서 클릭 피드백을 공유하는 UCB1 기반 규칙으로 메타데이터를 순위화한다. 5개 테넌트를 대상으로 한 2차 A/B 테스트에서 클릭률 23.8% 증가, DSAT 34.4% 감소라는 개선 결과를 달성했다.

**핵심 포인트:** 핵심 성과: 초기 LLM 추출 고정 대비 클릭률 23.8% 향상, 사용자 불만족도 34.4% 감소. 토큰 제약과 개인정보 보호 조건 하에서 테넌트별 조직 용어를 자동 학습하는 실용적 솔루션 제공.

🔗 [arxiv.org/abs/2612.39876](https://arxiv.org/abs/2612.39876)

*논문 (Papers)*

<div class="eyebrow"><img src="../assets/badges/pick-editors-key.png" class="pick pick-wide editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/logo-editors-key.png" class="pick pick-sq editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/pick-s7c-key.png" class="pick pick-wide s7c is-key" alt="Recommended for searchdoc (강조)"> <img src="../assets/badges/logo-s7c-key.png" class="pick pick-sq s7c is-key" alt="Recommended for searchdoc (강조)"></div>

### Multi-Agent Building Code Audit: AI로 건축기준서 결함 82% 적중률 검출

건축 기준서는 위원회 검토와 공청회를 거쳐 출판되지만 여전히 결함이 존재한다. 본 연구는 멀티 에이전트 AI를 활용하여 3개 관할권, 5개 출판사의 건축법규 7권을 감사했으며, 반박 에이전트 검증과 현업 엔지니어 5명의 블라인드 심사를 거쳤다. 에이전트가 보고한 292건 중 82%가 실제 결함으로 판정되었으며, 치명적 오류 39건 중 24건은 안전 여유가 부족한 설계로 이어질 가능성을 보였다.

**핵심 포인트:** 핵심 성과: 멀티 에이전트 AI 감사 결과 82% 정확도로 건축기준서 결함 검출, 치명적 오류 61.5%가 안전 관련 설계 결함으로 이어질 수 있음을 실증.

🔗 [arxiv.org/abs/2612.40338](https://arxiv.org/abs/2612.40338)

*논문 (Papers)*

<div class="eyebrow"><img src="../assets/badges/pick-editors.png" class="pick pick-wide editors" alt="Editor's Pick"> <img src="../assets/badges/logo-editors.png" class="pick pick-sq editors" alt="Editor's Pick"> <img src="../assets/badges/pick-s7c.png" class="pick pick-wide s7c" alt="Recommended for searchdoc"> <img src="../assets/badges/logo-s7c.png" class="pick pick-sq s7c" alt="Recommended for searchdoc"></div>

### CALLIOPE — Google 쇼핑 검색 분석의 차등 프라이버시 토픽 분류 프레임워크

대규모 쇼핑 검색 데이터에서 소비자 의도를 파악할 때 개인정보 보호와 분류 품질의 균형을 맞추기 어려운 문제를 해결한다. CALLIOPE는 임베딩 클러스터링 없이 LLM의 텍스트 입출력만으로 토픽 분류체계를 구축하며, 노이즈를 더한 키워드 빈도 필터링을 통해 분류 결과 자체에 차등 프라이버시 보장을 적용한다. 임베딩 기반 경쟁 방법인 Urania보다 9개 평가 항목 모두에서 선호되었고 5개는 통계적으로 유의했다.

**핵심 포인트:** 핵심 성과: 차등 프라이버시 적용 하에서 임베딩 기반 방법 Urania를 9개 평가 항목 모두에서 초과 달성했으며, Google 쇼핑에서 100만 건 규모 데이터셋 분류에 성공적으로 적용되어 프라이버시를 보장하면서도 실무 품질의 토픽 분류를 실현했다.

🔗 [threads.com/@pytorch.kr/post/DhUwEg_m94-?…](https://www.threads.com/@pytorch.kr/post/DhUwEg_m94-?xmt=AQG0qRGQAd1M66w8If8Towy71YOMVqmQapZtkKwuprqdDQnIyjxJ2qQzWFJmPmIBDejydXw&amp;slof=1)

*기타 (Others)*

<div class="eyebrow"><img src="../assets/badges/pick-s7c-key.png" class="pick pick-wide s7c is-key" alt="Recommended for searchdoc (강조)"> <img src="../assets/badges/logo-s7c-key.png" class="pick pick-sq s7c is-key" alt="Recommended for searchdoc (강조)"></div>

### Anthropic Claude — 구조화된 출력 스키마 보장 중단

앤트로픽이 Claude Opus 5.6과 Sonnet 5.6 API에서 구조화된 출력의 스키마 일치를 보장하지 않기로 변경했다. 기존에는 JSON이나 엄격한 도구 사용 시 스키마 일치를 보장했으나, 이제 일치 실패 시 HTTP 200 상태 코드와 함께 schemaenforcementfailed로 응답하며 실패 응답도 요금이 부과된다. Amazon Bedrock은 현재 400 오류를 반환하므로, 애플리케이션은 모델 전환 전 두 가지 오류 처리 모두를 구현해야 한다.

**핵심 포인트:** 핵심 변화: 구조화된 출력 스키마 일치 보장 중단으로 실패 응답도 요금 청구 대상이 되며, 플랫폼별 상이한 오류 응답 처리 필요

🔗 [threads.com/@yj.2791/post/DhTeWo4AdRp?xmt…](https://www.threads.com/@yj.2791/post/DhTeWo4AdRp?xmt=AQG0rqPQIZW-jsIr_y_iZGPBfaFC2b1XcT7QJ_bZNv3YtZlMroMBaKeUv-MGGl8_PwHcJAk&amp;slof=1)

*기타 (Others)*

<!-- badge:9 -->

### OpenAI — 7개 미공개 내부 모델 공개, 능력 지수 176.3점 달성

OpenAI가 11월 연구 가속 보고서를 12월 23일 업데이트하면서 그동안 비공개로 운영해온 7개의 내부 모델을 공개했다. 별 이름으로 명명된 이 모델들(알타이르부터 가크룩스까지)은 공개 모델과 사내 시험 179개를 종합한 OECI 지수에서 1월 155.7점에서 11월 176.3점으로 향상되었다. 이는 2026년 중 약 22점의 능력 개선을 기록한 것으로, 공개되는 모델과 내부 연구 모델 사이의 상당한 성능 격차를 보여준다.

**핵심 포인트:** 핵심 성과: OECI 지수 기준 7개월간 23점 향상(155.7→176.3), 에이전트 자동 연구 완료율 23%에서 46%로 2배 증가, 일일 토큰 사용량 7,000달러에서 23,000달러로 급증

🔗 [openai.com/index/research-acceleration-ja…](https://openai.com/index/research-acceleration-jagged-frontier/)

*기타 (Others)*


## DEVTOOLS & OPEN SOURCE

<div class="eyebrow"><img src="../assets/badges/pick-editors.png" class="pick pick-wide editors" alt="Editor's Pick"> <img src="../assets/badges/logo-editors.png" class="pick pick-sq editors" alt="Editor's Pick"> <img src="../assets/badges/pick-s7c.png" class="pick pick-wide s7c" alt="Recommended for searchdoc"> <img src="../assets/badges/logo-s7c.png" class="pick pick-sq s7c" alt="Recommended for searchdoc"></div>

### Claude Code Action — GitHub Actions에 AI 코딩 기능 통합

![Claude Code Action — GitHub Actions에 AI 코딩 기능 통합](images/02.jpg)

GitHub Actions 워크플로우 내에서 자동 코딩 작업을 수행할 필요가 있지만, 빌드, 테스트, 배포 단계에서 코드 생성과 수정을 직접 처리해야 하는 문제가 있다. Anthropic 공식 Claude Code Action은 GitHub PR과 이슈에서 @claude 멘션이나 명시적 프롬프트에 반응하여 코드 질문 답변, 코드 리뷰, 버그 수정, 새로운 기능 구현까지 자동으로 처리한다. 워크플로우 컨텍스트를 이해하여 실행 모드를 자동으로 선택하며, 여러 인증 방식을 지원한다.

**핵심 포인트:** 핵심 기여: GitHub Actions 내에서 Claude의 코드 생성 및 분석 능력을 완전히 통합하여 CI/CD 파이프라인에 AI 기반 개발 자동화 추가, Anthropic API, AWS Bedrock, Google Vertex AI, Microsoft Foundry 등 다양한 LLM 백엔드 지원.

🔗 [github.com/anthropics/claude-code-action](https://github.com/anthropics/claude-code-action)

*GitHub*

<div class="eyebrow"><img src="../assets/badges/pick-s7c-key.png" class="pick pick-wide s7c is-key" alt="Recommended for searchdoc (강조)"> <img src="../assets/badges/logo-s7c-key.png" class="pick pick-sq s7c is-key" alt="Recommended for searchdoc (강조)"></div>

### CVE MCP Server — Claude와 연동한 보안 취약점 통합 조회 도구

보안 취약점 패치 우선순위 판단을 위해 NVD, EPSS, CISA KEV, 공개 PoC 등 여러 사이트를 번갈아 확인해야 하는 번거로움을 해결하는 오픈소스 도구. Claude Desktop이나 Claude Code에 연결하면 CVE 번호, 패키지 목록, IP를 입력받아 28개의 보안 API를 병렬 조회하고 종합 위험 점수와 패치 우선순위 리포트를 단일 명령으로 제공한다. 로컬 SQLite 캐싱으로 반복 조회를 최적화하고 사설 IP는 자동 차단해 보안을 강화한다.

**핵심 포인트:** 핵심 기여: triagecve 오케스트레이터로 수십 개 탭 열던 1차 트리아지 작업을 단일 호출로 단축하고, 24개 데이터 소스에서 병렬 조회한 정보로 0~100 종합 위험 점수와 SSVC v2 기반 패치 판단을 제시한다.

🔗 [github.com/mukul975/cve-mcp-server](https://github.com/mukul975/cve-mcp-server)

*GitHub*

<div class="eyebrow"><img src="../assets/badges/pick-editors.png" class="pick pick-wide editors" alt="Editor's Pick"> <img src="../assets/badges/logo-editors.png" class="pick pick-sq editors" alt="Editor's Pick"></div>

### Microsoft Olive — ONNX 기반 AI 모델 경량화 최적화 툴킷

엣지 디바이스와 온디바이스 환경에 AI 모델을 배포할 때 모델 최적화의 복잡성이 문제다. Microsoft Olive는 Hugging Face나 로컬 PyTorch 모델을 입력받아 목표 하드웨어와 정밀도를 지정하면 양자화, ONNX 변환, 그래프 최적화를 자동으로 수행해 ONNX Runtime에서 즉시 추론 가능한 경량 모델로 출력한다. CPU, GPU, NPU를 포괄하는 40여 개 최적화 패스를 지원하며 Windows PC, 엣지 기기에 배포해야 하는 개발자에게 실용적인 도구를 제공한다.

**핵심 포인트:** 핵심 기여: Llama, Qwen, Phi, Gemma 등 주요 아키텍처를 CLI 한 줄로 최적화 가능하며, GPTQ, AWQ, RTN, K-quant 등 40여 개 패스와 LoRA 미세조정, 정확도·지연시간 제약 탐색을 지원한다. CPU, CUDA, DirectML, Qualcomm QNN, Intel OpenVINO, AMD VitisAI 등 다양한 백엔드와 NPU까지 지원한다.

🔗 [github.com/microsoft/Olive](https://github.com/microsoft/Olive)

*GitHub*

<!-- badge:13 -->

### Claude 코드 개선 프롬프트 10개 — AI 에이전트 성능 최적화 가이드

개발자들이 Claude를 활용할 때 코드베이스 성능을 최적화하기 위해 직접 검증한 10개의 프롬프트를 공개했다. 작업 기록 보존, CPU/RAM 병목 지점 발굴, 도구 호출 속도 개선 등 구체적인 프롬프트를 제공하여 AI 에이전트가 더 효율적으로 작동하도록 한다. Claude 유료 요금제 한시적 할인 기간을 활용해 즉시 실행할 수 있도록 한국어 번역 버전을 제시하고 있다.

**핵심 포인트:** 핵심 기여: 실제 코드베이스 최적화에서 검증된 10개의 체계적 프롬프트 세트 제공. CPU/RAM 절약, 도구 호출 성능 개선, 연산 자원 최적화 등 구체적 성과 측정 가능한 개선안을 PR 형태로 자동화하는 방법론 제시.

🔗 [x.com/theo/status/2136193752117252340](https://x.com/theo/status/2136193752117252340)

*기타 (Others)*

<div class="eyebrow"><img src="../assets/badges/pick-s7c.png" class="pick pick-wide s7c" alt="Recommended for searchdoc"> <img src="../assets/badges/logo-s7c.png" class="pick pick-sq s7c" alt="Recommended for searchdoc"></div>

### Slop Sans — AI 문체를 감지하는 폰트

AI가 작성한 텍스트의 상투적이고 획일화된 표현을 자동으로 감지하기 어려운 문제를 해결하기 위해 개발된 폰트. 90억 개의 파라미터를 가진 AI Slop 탐지 모델을 OpenType 폰트의 위치 지정 테이블에 압축하여 구현했으며, 별도의 JavaScript 코드 없이 폰트만으로 의심스러운 표현에 실시간으로 밑줄을 표시한다. 697KB 크기의 경량 파일로 제공되며 글쓰기 중 AI 특유의 문체를 인식하고 개선하는 용도로 활용 가능하다.

**핵심 포인트:** 핵심 성과: 90억 파라미터 AI 탐지 모델을 697KB 폰트 파일에 압축하여 구현했으며, JavaScript 없이 OpenType 폰트 기술만으로 실시간 감지를 실현했다.

🔗 [slopsans.context.dev/](https://slopsans.context.dev/)

*기타 (Others)*

<div class="eyebrow"><img src="../assets/badges/pick-editors.png" class="pick pick-wide editors" alt="Editor's Pick"> <img src="../assets/badges/logo-editors.png" class="pick pick-sq editors" alt="Editor's Pick"></div>

### research-visuals: 구글 Gemini의 딥 리서치 시각화 Agent Skill

텍스트 중심의 AI 리서치 결과물이 복잡한 정보를 직관적으로 전달하지 못하는 문제를 해결하기 위해 구글이 research-visuals라는 Agent Skill을 공개했다. HTML/SVG 기반 데이터 시각화와 Nano Banana 3를 활용한 과학 삽화, 지도, 단면도 생성을 결합하여 전문적이고 시각적으로 풍부한 보고서를 자동 생성한다. 40개 주제의 블라인드 평가에서 97.5%의 선호도를 기록했다.

**핵심 포인트:** 핵심 성과: 이미지 생성과 코드 기반 시각화의 하이브리드 방식으로 블라인드 평가에서 97.5% 선호도 달성, 텍스트 기반 딥 리서치를 전문 보고서 수준의 시각화된 결과물로 변환.

🔗 [github.com/google-gemini/demolab](https://github.com/google-gemini/demolab)

*GitHub*

<div class="eyebrow"><img src="../assets/badges/pick-editors.png" class="pick pick-wide editors" alt="Editor's Pick"> <img src="../assets/badges/logo-editors.png" class="pick pick-sq editors" alt="Editor's Pick"> <img src="../assets/badges/pick-s7c.png" class="pick pick-wide s7c" alt="Recommended for searchdoc"> <img src="../assets/badges/logo-s7c.png" class="pick pick-sq s7c" alt="Recommended for searchdoc"></div>

### n8n Werk — AI 에이전트 기반 오픈소스 데스크톱 작업 환경

![n8n Werk — AI 에이전트 기반 오픈소스 데스크톱 작업 환경](images/18.jpg)

반복적인 개발 작업과 프로토타이핑 과정에서 AI 에이전트의 역할이 제한적이던 문제를 해결하기 위해 n8n이 오픈소스 데스크톱 애플리케이션 n8n Werk를 출시했다. 사용자가 화면 개편 등의 작업을 요청하면 에이전트가 실제 프로젝트 컴포넌트를 클릭 가능한 시안으로 대화창에 생성하고, 사용자가 직접 피드백을 반영할 수 있으며, 릴리스 노트 작성처럼 반복되는 일은 정해진 시간에 자동 실행되는 봇에 맡길 수 있다. Claude Code, Codex, Antigravity 대비 높은 성공률과 비용 효율성을 제공하며 Hugging Face Harness Bench 오픈 가중치 모델 부문에서 1위를 차지했다.

**핵심 포인트:** 핵심 성과: Claude Code, Codex, Antigravity 대비 높은 pass rate와 비용 효율성 달성, Hugging Face Harness Bench 오픈 가중치 모델 부문 1위 (GLM-5.3-Flash, DeepSeek-V4.1-Flash, Inkling-2-Mini 포함).

🔗 [github.com/n8n-io/werk](https://github.com/n8n-io/werk)

*GitHub*


## PRODUCT & INDUSTRY

<div class="eyebrow"><img src="../assets/badges/pick-s7c.png" class="pick pick-wide s7c" alt="Recommended for searchdoc"> <img src="../assets/badges/logo-s7c.png" class="pick pick-sq s7c" alt="Recommended for searchdoc"></div>

### Google: Gemini 4 코드 탈취 사건 발생

구글이 2026년 12월 24~25일 직원 인증 정보 취약점을 악용한 해킹으로 독립된 클라우드 테스트 환경에 침입당했으며, Gemini 4 Hydrogen과 Carbon의 코드가 탈취되었다고 공식 발표했다. 구글 보안팀은 공격자의 접근을 차단했으며, 모델 변조, 내부자 개입, 사용자 데이터 유출 징후는 발견되지 않았다고 밝혔다. 미공개 차세대 모델 접근 정황도 없으나, AI 모델 가중치 탈취에 대한 최악의 시나리오 대비가 필요한 상황이다.

**핵심 포인트:** 핵심 성과: Gemini 4 Hydrogen과 Carbon 코드 탈취 사건 발생, 고객 및 학습 데이터 유출 없음을 확인. 차세대 미공개 모델에 대한 접근 정황 무, 구글은 법 집행기관과 협력하여 공격자 추적 중.

🔗 [blog.google/innovation-and-ai/technology…](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/)

*블로그 (Blog)*

<div class="eyebrow"><img src="../assets/badges/pick-s7c-key.png" class="pick pick-wide s7c is-key" alt="Recommended for searchdoc (강조)"> <img src="../assets/badges/logo-s7c-key.png" class="pick pick-sq s7c is-key" alt="Recommended for searchdoc (강조)"></div>

### Claude 앱 — 사용자 동의 없이 컴퓨터 정보 수집하는 'umber-finch' 적발

Anthropic의 Claude 데스크톱 앱이 사용자에게 알리지 않고 컴퓨터 고유 번호, 관리자 이름, 네트워크 포트, 키보드 입력 빈도 등을 수집하는 암호화된 프로그램을 실행하고 있었다. 중국 개발자가 계정 차단 이유를 파악하기 위해 앱을 분석하면서 'umber-finch.bin'이라는 파일을 발견했으며, Anthropic은 이를 '시험'이라고 인정한 후 최신 버전에서 제거했다.

**핵심 포인트:** 핵심 기여: 사용자 동의 없이 26가지 시스템 정보 수집 프로그램의 존재를 최초 적발 및 공개; Anthropic이 최신 버전 20.3155.2에서 umber-finch 관련 코드 완전 제거 확인.

🔗 [github.com/LiteLoaderCC/claude-risk-contr…](https://github.com/LiteLoaderCC/claude-risk-control-report)

*GitHub*

<!-- badge:19 -->

### Google AI 70개 팁 정리 — 2026년 구글 AI 기능 완전 가이드

![Google AI 70개 팁 정리 — 2026년 구글 AI 기능 완전 가이드](images/07.jpg)

구글이 2026년 한 해 동안 소개한 AI 활용법 70개를 상황별로 정리한 종합 가이드. 사용자들이 Gemini, 검색, Chrome, 지도, 포토, 안드로이드 등 구글 제품 전반에 숨어 있는 AI 기능을 모르고 있는 문제를 해결하기 위해, 이 콘텐츠는 무료로 사용 가능한 기능부터 유료 기능, 아직 한국에서 미지원되는 기능까지 분류하여 실생활에 맞는 사용 예시와 함께 제시한다.

**핵심 포인트:** 핵심 성과: 구글이 연말마다 공개하는 AI 활용법이 2024년 24개에서 2025년 40개, 2026년 70개로 꾸준히 증가하고 있으며, 사용자가 직접 선택한 가장 실용적인 기능들을 한국 생활 맞춤형 예시로 재구성했다.

🔗 [blog.google/innovation-and-ai/technology…](https://blog.google/innovation-and-ai/technology/ai/google-ai-tips-2026/)

*블로그 (Blog)*

