# Advanced RAG Chapter 03 Part 1 (2): Embedding, Vector Store, 적재와 상태 관리

- 학습일: 2026-12-11 (Advanced RAG Chapter 03 Part 1, 18.3~18.4와 T2 튜터 시연)
- 이전 글: [27. Document와 Text Splitter](27-advanced-rag-chapter03-document-and-text-splitter.md)
- 이어지는 글: [10. 임베딩, 코사인 유사도](10-embedding-cosine-similarity-ann-and-temperature.md), [13. VectorStore와 Retriever](13-vectorstore-retriever-and-cosine-distance.md), [26. RAG 오류 유형과 증분 갱신](26-rag-failure-types-incremental-indexing-and-lost-in-the-middle.md)
- **외부 호출 0, 비용 0, 커밋 0**의 로컬 실습이다. 키, 토큰, DB 비밀번호는 넣지 않았다.

## 오늘의 한 줄

**점수가 높다고 정답 근거는 아니다.** 그리고 적재는 "파일 지문을 본 적 있나, 같은 문서의 활성 판이 있나"를 순서대로 따져서 중복 호출을 막고, 상태(ACTIVE만 검색)로 판 교체를 관리한다.

## 1. 18.3 Embedding과 Vector Store

| 단계 | 결과 |
|---|---|
| STEP 10 | 문서 `[[1,1,0,0,1,0,0,0]]`, 질문 `[1,1,0,0,0,0,0,0]`, `dimension: 8` |
| STEP 11 store | `stored: 3`, `memory_only` |
| STEP 11 search "안전대 실제 수량" | FALL-01 **0.8165**, FALL-02 **0.4082**, MGMT-01 없음 |
| STEP 11 search "날씨" | `[]` |
| STEP 11 직접 계산 | 0.8165 / 0.4082 / 0.0 → search 점수와 일치 |

- **차원은 설문지 질문의 개수**와 같다. 8개 단어(안전대, 실제 수량, 필요 수량, 관리 절차, 8개, 10개, 기록, 확인)가 있으면 1, 없으면 0이다. 문서와 질문이 **같은 설문지**를 써야 칸끼리 비교할 수 있다. 진짜 모델은 질문이 1536개이고 답은 소수다. (이번 8차원은 학습용 가짜 임베딩이다.)
- `embed_documents`는 여러 개를 받아 `[[...]]`를, `embed_query`는 하나를 받아 `[...]`를 돌려준다.
- 코사인 = 겹치는 칸 수 ÷ (√질문의 1 개수 × √문서의 1 개수). FALL-01은 2 ÷ (√2 × √3) = 0.8165다. 거리 = 1 − 유사도다.
- **점수가 높다 ≠ 정답 근거다.** "실제 수량"을 물어도 "안전대"만 겹친 FALL-02(필요 수량)가 2위로 나왔다. "안전대 수량"이면 0.577로 동점이 된다(Part 2 STEP 19에서 다룬다).
- `k`는 최대 개수다. 이 실습은 0점과 영벡터를 걸러서 2개와 0개가 나왔지만, 실제 `match_v2`에는 이런 하한이 없다.
- FALL-01의 chunk_id `75cc07…`은 STEP 06의 40/8 결과와 같다(lesson18 기본 설정이 40/8이라서).

## 2. 18.4 적재와 상태 관리

적재 판단 순서:

```text
① 파일 지문(sha256)을 본 적 있나?          → DUPLICATE (자르기·임베딩 안 함, 호출 0)
② 같은 문서 이름표의 ACTIVE 판이 있나?      → VERSION_CHANGE_DEFERRED (보류, 기록도 안 만듦)
③ 처음 보는 키 → NEW_DOCUMENT / 이전 판이 내려간 키 → NEW_VERSION
   PROCESSING → 자르기 → 임베딩(문서당 1번) → 저장
④ 전부 저장 → ACTIVE / 실패 → FAILED
```

| 상태 | 검색 |
|---|---|
| PROCESSING, FAILED, REVOKED | 안 됨 |
| ACTIVE | 됨 (이것만) |

| 단계 | 결과 |
|---|---|
| STEP 12 1차 | NEW_DOCUMENT × 6, 조각 6·2·1·2·1·1 = 13, 호출 6 |
| STEP 12 2차 | DUPLICATE × 6, 호출 **0**, `searchable_chunks: 13`, 전체 호출 6 |
| STEP 13 ① v2 시도 | VERSION_CHANGE_DEFERRED, doc_id null, 호출 0 |
| STEP 13 ② v1 내림 | v1 REVOKED |
| STEP 13 ③ v2 다시 | NEW_VERSION, v2 ACTIVE, 2조각, 호출 1 |
| STEP 13 ④ v1 다시 | DUPLICATE, v1 REVOKED 유지, 호출 0 |
| 검색 | `["SYN3-RAILING@v2"]`만 |

- **결과 코드(이번에 무슨 일)와 상태(지금 처지)는 다른 것**이다.
- 임베딩 호출은 조각마다가 아니라 **문서마다 1번**이다(조각을 묶어서 보낸다).
- REVOKED 조각은 지우지 않고 검색에서만 뺀다(추적 가능).
- 내린 판 파일을 다시 넣어도 ①에서 DUPLICATE가 되므로 되살아나지 않는다.
- **한계:** v1을 내리고 v2가 들어오기 전에는 ACTIVE 판이 없다. 판이 섞이는 것은 막지만 **중단 없는 교체는 보장하지 않는다.**
- 창고는 내용의 선악을 판단하지 않는다. INJECT 문서도 ACTIVE로 들어간다. 그래서 막는 일은 **답변 단계**에서 해야 한다.
- 26번 글의 증분 갱신(`SQLRecordManager`)은 LangChain의 도구이고, 이 글의 파일 지문 기반 적재는 교안의 직접 구현이다. 둘 다 "바뀐 것만 반영해서 호출을 줄인다"는 같은 생각이다. 이 연결은 내 정리이고 교안이 직접 비교한 것은 아니다.

## 3. T2 튜터 시연 (읽기만)

- 실제 Supabase 확인: 사전 13/13, 사후 22/22, 권한 시험 39/39, 다른 스키마 접근은 42501로 거부됐다.
- D18 3조각 + D13·D05·D12 6·4·4 = **17조각**이었다. 다시 실행하면 모두 DUPLICATE이고 요청은 0, 비용 상한은 약 $0.0005였다.
- **역할 분리:** 테이블 주인(로그인 불가) / Indexer(적재 함수만) / Query(`match_v2`만). Vercel에는 Query 열쇠만 둔다. 그래서 열쇠가 새도 쓰기와 삭제가 안 된다.
- 직접 실행한 것이 아니라 튜터님 시연을 읽은 것이다.

## 4. 지금 상태와 남은 일

| 항목 | 상태 |
|---|---|
| Ch01, Ch02 | 완료 |
| Ch03 Part1 (STEP 01~13, B1, B2, T1, T2) | 완료 |
| Ch03 Part2 | 대기 (강의안이 나오면) |

- [ ] Ch03 Part2: Retriever, 답변 연결, INJECT 문서 검증(STEP 19~20 등)
- [ ] 개념 정리 남은 정거장: ⑨ 검색, ⑩ 답변 생성, ⑪ 검증, ⑫ UI, ⑬ 테스트·평가·Trace, ⑭ 커밋·PR·배포
- [ ] (선택) chapter02 Vercel 루트를 튜터님께 확인, B2 사용량을 OpenAI 콘솔에서 확인해 기록

### 계속 지키는 규칙

- 키, 토큰, DB 비밀번호는 채팅·스크린샷·커밋에 넣지 않는다. 값은 SET/MISSING으로만 확인한다.
- `.env`는 Git에 안 올리고 PDF는 `C:\temp`에만 둔다.
- `git add .` 금지, `git reset --hard`, `git stash`, force 금지.
- LIVE와 Trace는 명시적 승인 후에만 쓰고, 자동 재시도와 대체 모델은 없다. 쉴 때는 서버를 MOCK으로 둔다.
- 공용 프로젝트에서 `schema.sql`을 실행하지 않는다.

## 헷갈렸던 점

- **상태와 결과 코드는 다르다.** DUPLICATE는 이번에 일어난 일이고, REVOKED는 지금 판의 처지다.
- **임베딩은 조각마다가 아니라 문서마다 한 번 호출한다.**
- **판을 내려도 파일을 지우지 않는다.** 검색에서만 뺀다.
- **창고는 내용을 판단하지 않는다.** 위험한 문장도 ACTIVE로 들어가므로 답변 단계에서 막아야 한다.
