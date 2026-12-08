# Advanced RAG 1일차: 기본 RAG 기준선과 실제 PDF 준비

- 학습일: 2026-12-08 (Advanced RAG Day 1, Chapter 01 기본 RAG 복습과 실제 PDF 준비)
- 이어지는 글: [08. RAG 파이프라인](08-rag-pipeline-indexing-and-query.md), [11. 청킹과 텍스트 분할기](11-chunking-and-langchain-text-splitters.md), [15. Agent 워크플로우 (HOLD)](15-agent-plan-act-check-report.md)
- 오늘의 목표는 정확도를 높이는 것이 아니다. 이후 개선을 비교할 수 있는 **재현 가능한 기준선**(공단 안전대 PDF 기반 Basic RAG)을 확보하는 것이다.

## 오늘의 한 줄

**기준선은 "측정할 수 있는 출발점"이다.** 개선 전에 환경, 입력 파일, 설정을 고정하고 기록해 둬야 나중에 무엇이 달라졌는지 비교할 수 있다.

## 1. 진행 현황

| STEP | 내용 | 결과 |
|---|---|---|
| 01 | 환경 확인 | SHA `e974e9e`, Python 3.12.10, Node 24, `pip check` OK, pytest 350 passed |
| 02 | MOCK API | health ok / 법령 → regulation / 예방 → prevention / 빈 질문 422 / 공백 422 / 승인 없는 LIVE 403 |
| 03 | 코드 읽기 | route → retrieve → regulation·prevention → specialist (LangGraph) |
| 04 | PDF 준비 | 공단 "올바른 안전대 사용을 위한 ABC" 웹용·인쇄용, `C:\temp`(Git 저장소 밖) |
| 05 | 해시 | 웹용 SHA256 `D0B34BAA…D83B`, 인쇄용 `73D5B3B7…2820` |
| 06 | 추출 비교 | pypdf FAIL(한글 깨짐), pypdfium2 PASS |
| 07 | 청킹 | 실제 설정 1000/800(overlap 200), 페이지 단위, 3청크 예상 |
| 08 | Supabase | pgvector 0.8.2, 합성 벡터 거리 0/1, 개인 스키마 권한 모두 true |
| 09-A | Dry-run | pypdfium2 자동 선택, 3청크, 외부 호출 0, 종료 코드 0 |
| 09-05 | 호환성 | Starter Kit은 `public` + `service_role` 방식이라 개인 스키마와 안 맞음 → **HOLD** |

## 2. RAG는 두 개의 파이프라인

```text
적재: PDF → 페이지 텍스트 → 청크 → 임베딩(1536차원) → pgvector 저장
질문: 질문 → 질문 벡터 → Top-4 검색 → LLM 답변 또는 보류
```

- **검색 후보가 나왔다고 답이 맞는 것은 아니다.** 검색, 답변 정확도, 출처 일치는 따로 평가한다.

## 3. LangGraph = 노드 + 엣지 + State

| 구성 | 역할 | 이번 코드의 예 |
|---|---|---|
| 노드 | 일하는 함수 | `route`, `retrieve`, `specialist` |
| 엣지 | 실행 순서 | 노드 → 노드 |
| 조건부 엣지 | 갈림길 | route 결과에 따라 regulation 또는 prevention |
| State | 노드들이 함께 들고 다니는 메모장 | `question`, `route`, `evidence`, `answer` |

- 현재 regulation과 prevention은 **이름만 다르고 같은 specialist 함수**를 쓴다.

## 4. MOCK과 LIVE의 승인 경계

- `live=true`는 `LIVE_ENABLED=1` + 서버 토큰 + 요청 토큰이 **모두 맞아야** 통과한다. 하나라도 틀리면 403이다.
- 검사를 **외부 API 호출 전에** 하므로 막힌 요청은 비용이 0이다. (15강의 "live 모드는 모델 호출 전에 차단"과 같은 생각이다.)
- MOCK에서 `sources`가 비어 있는 것은 실패가 아니라 **정상 계약**이다.

## 5. PDF는 확장자가 같아도 속이 다르다

| 라이브러리 | 글자 수 (3페이지) | 한글 |
|---|---|---|
| pypdf | 381 / 512 / 707 | 본문이 엉뚱한 문자로 **깨짐** |
| pypdfium2 | 394 / 505 / 710 | 정상 |

- **글자 수만으로 품질을 판단하면 안 된다.** 숫자는 비슷했는데 pypdf는 내용이 깨졌다.
- 남은 한계: 장식 글자 분리(A·B·C), 읽는 순서 섞임, 그림 속 글자 미추출. OCR과 이미지 분석은 후속 과제다.

## 6. 해시의 의미

- SHA256이 같다 = **파일 바이트가 같다.**
- 최신 버전이라거나 법적 효력이 있다는 보장은 아니다.
- 해시를 기록해 두면 "같은 파일로 실험했다"는 증거가 된다.

## 7. 청킹 크기 트레이드오프

| | 장점 | 단점 |
|---|---|---|
| 작은 청크 | 정밀하다 | "실제 수량은 8개"처럼 숫자와 라벨이 **갈라질** 수 있다 |
| 큰 청크 | 문맥이 보존된다 | 관련 없는 내용이 **섞일** 수 있다 |

## 8. 데이터 경계

- 원본 PDF는 Git 저장소 밖(`C:\temp`)에 둔다. 공개 저장소로 재배포되는 것을 막기 위해서다.
- 문서 사용 승인 범위: 학습용, 상업적 사용 금지, 원문 수정·재배포 금지.
- **로컬 사용 승인 ≠ 외부 전송(OpenAI, LangSmith) 승인.** 외부로 보내는 것은 따로 확인한다.

## 9. 트러블슈팅

| 문제 | 원인 | 해결 |
|---|---|---|
| pytest 2 errors (`reading from stdin`) | 연습용 `db_*_test.py`를 pytest가 테스트로 수집했고 `getpass`에서 멈춤 | 두 파일을 저장소 밖(`C:\dev\db-practice`)으로 이동 → 350 passed |
| PowerShell 해시가 `...`로 잘림 | 표 너비 | 전체 해시를 따로 출력해 기록 |
| 다운로드 파일명에 `[ ]` | PowerShell이 와일드카드로 해석 | `-LiteralPath` 사용 |

## 10. HOLD로 남긴 것과 내일 할 일

09-05 호환성 점검에서 Starter Kit이 `public` 스키마와 `service_role` 방식을 전제하는데 내 환경은 개인 스키마를 쓴다. 그대로 적재하지 않고 **HOLD**로 두었다.

- [ ] 튜터님 방법 확인: 개인 스키마에 RAG 테이블을 만들고 `ingest.py`, `index.py`를 psycopg 방식으로 보완
- [ ] OpenAI 키, `CHAT_MODEL`, LangSmith 설정 받기 (외부 전송·비용 승인 확인)
- [ ] 09-B 실제 적재 → SQL로 3청크·1536차원 확인 → LIVE 질문 → LangSmith Trace
- [ ] 09-C Fixture 오프라인 복습 (`fixture_rag.py`, 5/5, 7/7)
- [ ] STEP 10 React 개인화 + 검색 근거 목록 직접 구현
- [ ] STEP 11 회귀 확인, `PORTFOLIO.md` 작성
- [ ] STEP 12 `day1-ui` 브랜치 push, Vercel Preview 확인

> 아직 실행하지 않은 것: 실제 적재(09-B), LIVE 질문, LangSmith Trace, 오프라인 Fixture 복습(09-C), React 개인화, Vercel Preview. 오늘은 모두 **NOT_RUN**이다.
