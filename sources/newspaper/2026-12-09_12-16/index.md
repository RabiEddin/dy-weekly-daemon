---
title: "Vol.40 (12/9-12/16)"
date: 2026-12-16
draft: false
---

<div class="masthead"><div class="mast-title">THE WEEKLY DAEMON</div><div class="mast-meta"><span>Vol.40 12/9 - 12/16</span><span>WEEKLY TECH &amp; AI DIGEST</span><span>10 Articles This Week</span></div></div>

## CLAUDE'S PICK

<div class="eyebrow"><img src="../assets/badges/pick-claude.png" class="pick pick-wide claude" alt="Claude's Pick"> <img src="../assets/badges/logo-claude.png" class="pick pick-sq claude" alt="Claude's Pick"> <img src="../assets/badges/pick-editors.png" class="pick pick-wide editors" alt="Editor's Pick"> <img src="../assets/badges/logo-editors.png" class="pick pick-sq editors" alt="Editor's Pick"></div>

### Fermisense: 루프 트랜스포머로 의료기기 입찰 규정 준수 검증

![Fermisense: 루프 트랜스포머로 의료기기 입찰 규정 준수 검증](images/04.jpg)

의료기기 공급업체가 병원 입찰에서 모든 요구사항을 충족하는지 증명하기 어려운 문제를 해결하기 위해 Gemma 4 31B 모델을 루프 트랜스포머와 자체 증류 기법으로 fine-tune했다. 고객의 보안 환경에서 로컬 실행되며 제품 명세와 입찰가를 비공개로 유지하면서, 기존 Gemma 4의 83.1% 정확도에서 85.9%로 향상시켰다.

**핵심 포인트:** 핵심 성과: 루프 기반 자체 증류 기법으로 Gemma 4 대비 2.8 percentage points 정확도 향상, 단일 GPU에서 로컬 실행 가능하며 의료기기 입찰 규정 준수 검증에서 에러율 약 16% 감소 달성

🔗 [fermisense.com/teaching-a-model-to-think…](https://fermisense.com/teaching-a-model-to-think-twice/)

*기타 (Others)*

<div class="eyebrow"><img src="../assets/badges/pick-claude.png" class="pick pick-wide claude" alt="Claude's Pick"> <img src="../assets/badges/logo-claude.png" class="pick pick-sq claude" alt="Claude's Pick"> <img src="../assets/badges/pick-editors.png" class="pick pick-wide editors" alt="Editor's Pick"> <img src="../assets/badges/logo-editors.png" class="pick pick-sq editors" alt="Editor's Pick"> <img src="../assets/badges/pick-s7c.png" class="pick pick-wide s7c" alt="Recommended for searchdoc"> <img src="../assets/badges/logo-s7c.png" class="pick pick-sq s7c" alt="Recommended for searchdoc"></div>

### RAG-NIMBF: RAG 파이프라인 자동 구성 분석 벤치마킹 프레임워크

RAG 시스템의 청킹, 임베딩, 검색, 재순위화, 프롬프트, 생성 모델 등 광대한 구성 공간에서 최적 조합을 찾기 어려운 문제를 해결한다. RAG-NIMBF는 기존 RAG 파이프라인에 비침습적으로 연결되는 모듈형 벤치마킹 프레임워크로, 제어된 절제 실험과 엔드투엔드 추적을 통해 구성 공간을 평가한다. SQuAD 데이터셋 검증에서 MMR 기반 검색이 nDCG@5를 4~11포인트 향상시키고, 상세한 프롬프트가 생성 답변의 근거 충실도를 10~13포인트 개선함을 발견했다.

**핵심 포인트:** 핵심 기여: MMR 기반 검색으로 nDCG@5를 최대 11포인트 개선하고, 로컬 Qwen3.6-27B 모델이 GPT-4o-mini와 동등한 충실도 0.89 달성. MLflow 추적 및 블랙박스 HTTP 서비스 평가 지원으로 RAG 구성 최적화 프로세스 완전 자동화.

🔗 [arxiv.org/html/2610.27816](https://arxiv.org/html/2610.27816)

*GitHub*

<div class="eyebrow"><img src="../assets/badges/pick-claude.png" class="pick pick-wide claude" alt="Claude's Pick"> <img src="../assets/badges/logo-claude.png" class="pick pick-sq claude" alt="Claude's Pick"> <img src="../assets/badges/pick-editors.png" class="pick pick-wide editors" alt="Editor's Pick"> <img src="../assets/badges/logo-editors.png" class="pick pick-sq editors" alt="Editor's Pick"> <img src="../assets/badges/pick-s7c.png" class="pick pick-wide s7c" alt="Recommended for searchdoc"> <img src="../assets/badges/logo-s7c.png" class="pick pick-sq s7c" alt="Recommended for searchdoc"></div>

### sweet-ANN — 벡터 검색 품질 기준 ANN 라이브러리 벤치마크

근사 최근접 이웃 인덱스 평가 시 리콜 지표가 실제 검색 순위 품질을 정확히 반영하지 못하는 문제가 있다. 이 연구는 개발 쿼리에서 정확 검색 대비 99% MRR@10 또는 nDCG@10을 유지하는 가장 빠른 설정으로 각 시스템을 평가하는 방식을 제안한다. sweet-ANN 시스템은 이진 코드와 HNSW 보행으로 후보를 찾고 재점수화하며, FAISS, USearch, hnswlib 등 6개 라이브러리와 x86, ARM CPU에서 비교 평가되어 최대 2.83배 빠른 성능을 보였다.

**핵심 포인트:** 핵심 성과: sweet-ANN이 선언된 페이지 폴트 규칙 하에서 모든 6개 지연 시간 테스트에서 개발 최적 라이브러리보다 1.45~2.83배 빠른 성능을 달성하였으며, MS MARCO 데이터셋의 3개 테스트에서 더 빠르면서도 품질 열화가 없음을 입증했다.

🔗 [arxiv.org/abs/2612.14076](https://arxiv.org/abs/2612.14076)

*논문 (Papers)*


## AI & RESEARCH

<div class="eyebrow"><img src="../assets/badges/pick-editors-key.png" class="pick pick-wide editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/logo-editors-key.png" class="pick pick-sq editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/pick-s7c-key.png" class="pick pick-wide s7c is-key" alt="Recommended for searchdoc (강조)"> <img src="../assets/badges/logo-s7c-key.png" class="pick pick-sq s7c is-key" alt="Recommended for searchdoc (강조)"></div>

### TREC RAG 2026: 증거 준비와 생성 모델 선택의 영향 분석

TREC RAG 2026 과제에서 긴 형식의 답변을 생성할 때 검색된 문서를 사전 처리하는 것이 더 약한 생성 모델의 성능 차이를 보완할 수 있는지를 조사한 연구다. 고정된 검색 및 재순위 지정 하에서 GPT-5.6 Terra와 Gemma 4 31B 두 생성 모델을 원본 문서와 추출된 주장 두 입력 방식과 교차 실험했다. 주장 기반 생성이 두 모델에서 선호되었으나, 주장 추출이 더 약한 모델의 성능 격차를 메우지 못했으며, GPT-5.6 Terra의 문서 기반 생성이 119개 중 116개 서술에서 Gemma 4 31B의 주장 기반 생성을 능가했다.

**핵심 포인트:** 핵심 성과: GPT-5.6 Terra를 주장 추출과 함께 사용한 제출 실행이 NIST 평가자가 작성한 25개 서술의 너깟 커버리지에서 평가된 모든 실행 중 가장 높은 점수를 달성했으며, 증거 준비만으로는 생성 모델의 성능 차이를 극복할 수 없음을 증명했다.

🔗 [arxiv.org/abs/2612.12984](https://arxiv.org/abs/2612.12984)

*논문 (Papers)*

<div class="eyebrow"><img src="../assets/badges/pick-editors-key.png" class="pick pick-wide editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/logo-editors-key.png" class="pick pick-sq editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/pick-s7c.png" class="pick pick-wide s7c" alt="Recommended for searchdoc"> <img src="../assets/badges/logo-s7c.png" class="pick pick-sq s7c" alt="Recommended for searchdoc"></div>

### Gemini Decision 2 — 판단 전용 모델의 성능 대폭 향상

![Gemini Decision 2 — 판단 전용 모델의 성능 대폭 향상](images/03.jpg)

생성형 AI 모델이 텍스트를 단어별로 작성하는 반면, 판단 모델은 고정된 선택지 중에서 확률을 계산하는 방식으로 작동한다. 구글의 Gemini Decision 2는 Artificial Analysis 판단 모델 지수에서 13점 올라 공동 1위를 차지했으며, 처리 시간을 40% 단축하면서도 가격은 입력 100만 토큰당 0.1달러로 유지했다. 텍스트, 이미지, 음성, 영상, PDF를 모두 처리할 수 있으며 한 번에 최대 25만 6,000토큰을 받을 수 있고, 요청부터 응답까지 0.12초에서 0.17초 사이에 완료된다.

**핵심 포인트:** 핵심 성과: 판단 모델 지수에서 공동 1위 달성, 처리 시간 40% 단축, 가격 유지. API 공개 한 달 만에 구글 내외 팀의 판단 호출이 300억 건을 초과했으며, Google AI Studio와 Gemini for business를 통해 접근 가능하다.

🔗 [blog.google/innovation-and-ai/models-and…](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/)

*블로그 (Blog)*

<div class="eyebrow"><img src="../assets/badges/pick-s7c.png" class="pick pick-wide s7c" alt="Recommended for searchdoc"> <img src="../assets/badges/logo-s7c.png" class="pick pick-sq s7c" alt="Recommended for searchdoc"></div>

### DP-RAG: RAG 시스템의 문서 공급망 중독 공격 91.5% 성공률 달성

![DP-RAG: RAG 시스템의 문서 공급망 중독 공격 91.5% 성공률 달성](images/05.jpg)

RAG 시스템의 검색 단계에서 발생하는 문서 공급망 공격 취약점을 분석한 연구. 학술 데이터베이스의 9.6%만 오염돼도 블랙박스 환경에서 91.5%의 공격 성공률을 기록했다. 키워드 채우기, 컨텍스트 창 소모, 유니코드 조작 등 세 가지 공격 기법을 결합하며, 정상 벡터DB와 오염된 벡터DB를 병렬 운영해 문서 오염 효과를 정확히 측정했다.

**핵심 포인트:** 핵심 성과: 학술 문서 9.6% 오염으로 RAG 공격 성공률 91.5% 달성, 블랙박스 조건에서 복합 공격 기법의 누적 효과 검증, 검색 순위·의미 이탈도·공격 성공률·Elo 점수 네 가지 지표로 공격 전파 과정 추적.

🔗 [arxiv.org/abs/2612.15364v1](https://arxiv.org/abs/2612.15364v1)

*논문 (Papers)*

<!-- badge:7 -->

### GPT-6.3 Astra: 오픈AI의 차세대 플래그십 모델 공개

![GPT-6.3 Astra: 오픈AI의 차세대 플래그십 모델 공개](images/06.jpg)

오픈AI가 12월 11일 GPT-6.3 Astra를 출시했다. 이 모델은 9개 벤치마크 중 7개에서 1위를 기록했으며, 같은 가격에 3배 증가된 사용량을 제공한다. 코딩, 비주얼 디자인, 전문 작업 분야에서 경쟁 모델 대비 우수한 성능을 보이며, 엔지니어링과 시뮬레이션 최적화 과제에서 추론 시간 증가에 따라 성능이 0.26에서 0.52로 향상되었다.

**핵심 포인트:** 핵심 성과: Terminal-Bench 4.1에서 Claude Fable 5.2의 10분의 1 비용으로 더 높은 점수 달성, 내부 모델이 추론 시간 증가 시 성능 2배 향상(0.26→0.52), 벤치마크 7개 분야에서 경쟁 모델 압도.

🔗 [openai.com/index/introducing-gpt-6-3-astr…](https://openai.com/index/introducing-gpt-6-3-astra/)

*기타 (Others)*

<div class="eyebrow"><img src="../assets/badges/pick-editors.png" class="pick pick-wide editors" alt="Editor's Pick"> <img src="../assets/badges/logo-editors.png" class="pick pick-sq editors" alt="Editor's Pick"></div>

### Universal Neuralese: 멀티에이전트 LLM의 KV 캐시 직접 통신

멀티에이전트 LLM 시스템에서 에이전트 간 영어 텍스트 통신의 느린 토큰 디코딩 문제를 해결하는 연구. KV 캐시를 직접 전달하여 출력 단어 없이도 내부 상태를 통신하며, 서로 다른 모델 패밀리 간에도 작동한다. 8개 경로 코드 라우팅 작업에서 영어 요약 대비 1%p 이내 정확도를 유지하면서 16.6배에서 19.4배의 속도 향상을 달성했으며, 식별자 제거 고난도 과제에서는 15.9배 빠르게 85.60% 정확도를 기록했다.

**핵심 포인트:** 핵심 성과: KV 캐시 직접 통신으로 16.6배~19.4배 속도 향상 달성, 서로 다른 모델 패밀리 간 통신 가능, 영어 요약 대비 1%p 이내 정확도 유지, 고난도 작업에서 15.9배 빠른 속도로 85.60% 정확도 기록.

🔗 [arxiv.org/abs/2612.08683](https://arxiv.org/abs/2612.08683)

*논문 (Papers)*


## DEVTOOLS & OPEN SOURCE

<div class="eyebrow"><img src="../assets/badges/pick-editors-key.png" class="pick pick-wide editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/logo-editors-key.png" class="pick pick-sq editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/pick-s7c-key.png" class="pick pick-wide s7c is-key" alt="Recommended for searchdoc (강조)"> <img src="../assets/badges/logo-s7c-key.png" class="pick pick-sq s7c is-key" alt="Recommended for searchdoc (강조)"></div>

### AFFiNE — 노션과 미로를 합친 오픈소스 올인원 워크스페이스

![AFFiNE — 노션과 미로를 합친 오픈소스 올인원 워크스페이스](images/07.jpg)

노션에서 문서 작성 시 화이트보드 기능이 분리되어 있고, 미로 같은 무한 캔버스 도구는 별도로 사용해야 하는 문제를 해결한다. AFFiNE는 오픈소스 기반으로 문서 편집, 무한 캔버스, 테이블 기능을 하나의 플랫폼에서 제공하며, 로컬 우선 방식으로 데이터를 사용자 컴퓨터에 저장한다. Page 모드에서 문서를 작성하다가 Edgeless 모드로 전환하면 같은 콘텐츠가 무한 캔버스로 변환되어 회의 메모 정리에 용이하다.

**핵심 포인트:** 핵심 성과: MIT 라이선스 에디터 오픈소스 제공, 로컬 우선 아키텍처로 데이터 보안 보장, 무료 설치 및 사용 가능하며 AI 기능(월 8.9달러)으로 자동 마인드맵/슬라이드 생성 지원

🔗 [affine.pro/](https://affine.pro/)

*GitHub*

<div class="eyebrow"><img src="../assets/badges/pick-editors-key.png" class="pick pick-wide editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/logo-editors-key.png" class="pick pick-sq editors is-key" alt="Editor's Pick (강조)"> <img src="../assets/badges/pick-s7c-key.png" class="pick pick-wide s7c is-key" alt="Recommended for searchdoc (강조)"> <img src="../assets/badges/logo-s7c-key.png" class="pick pick-sq s7c is-key" alt="Recommended for searchdoc (강조)"></div>

### Stitch Loop — 배포 후에도 지속적으로 개선하는 AI Agent

![Stitch Loop — 배포 후에도 지속적으로 개선하는 AI Agent](images/09.jpg)

기존 코딩 에이전트는 코드 작성과 PR 병합으로 작업을 완료하지만, Google의 Stitch Loop는 배포 이후에도 제품을 개선한다. 프로덕션 로그 분석, 사용자 피드백, 보안 취약점 탐지, 성능 개선을 거쳐 자동으로 개선안을 GitHub PR로 제시하고 실제 운영 지표로 효과를 측정한다. Suggestions→Solutions→Build→Reflect의 4단계로 순환하며, Security, Latency, Accessibility 등 기본 Loop와 커스텀 Loop를 제공한다.

**핵심 포인트:** 핵심 기여: Gemini 4 Carbon과 CodeMender를 활용한 실시간 보안 취약점 탐지, 180개 이상의 Integration으로 애플리케이션 로그·사용자 행동·제품 분석 지표를 연결하여 지속적인 Product Context 유지, 개발자 명시적 요청 없이도 자동으로 개선 기회 발견 및 개선 효과 측정.

🔗 [stitch.google.com/loop/](https://stitch.google.com/loop/)

*기타 (Others)*

