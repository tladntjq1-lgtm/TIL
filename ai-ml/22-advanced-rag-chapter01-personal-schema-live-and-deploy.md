# Advanced RAG Chapter 01 마무리: 개인 스키마 적재, LIVE 질의, 평가, 화면, 배포

- 학습일: 2026-12-09 (Advanced RAG Day 2)
- 이어지는 글: [20. Advanced RAG 1일차](20-advanced-rag-day1-baseline-and-pdf-preparation.md), [08. RAG 파이프라인](08-rag-pipeline-indexing-and-query.md)
- 어제 HOLD로 남겼던 개인 스키마 호환성 문제를 풀고, STEP 08~12(개인 DB 준비, 실제 적재, LIVE 질의, LangSmith, 평가, 화면, 회귀, 배포)를 마쳤다.
- 비밀값(API 키, DB 비밀번호, 토큰)과 PDF 원문은 이 글에 넣지 않았다.

## 오늘의 한 줄

**기준선은 "돌아간다"가 아니라 "다시 돌려도 같은 결과가 나오고 무엇을 확인했는지 말할 수 있다"이다.** 검색은 거의 결정적이고 생성은 매번 다르며, 유사도는 정답 확률이 아니다.

## 1. 전체 흐름

```text
적재: PDF → 파싱(pypdfium2) → 청크(쪽 단위, 1000자, 겹침 200)
      → 임베딩(text-embedding-3-small, 1536차원) → 개인 스키마 poc_chunks (pgvector)
질문: 질문 → LangGraph: route → retrieve(Top-4, 코사인) → specialist(ChatOpenAI) → 근거 인용 답변
```

## 2. 개인 DB로 고치면서 배운 것

- **공용 DB 프로젝트에서는 개인 스키마만 쓴다.** 강의 SQL은 `public`에 테이블을 만들기 때문에, 개인 계정으로 개인 스키마용 SQL을 실행하고 `public`과 격리된 것을 확인했다.
- **코드를 개인 DB용으로 고쳤다.** 적재와 검색을 `service_role` REST 대신 psycopg + `DB_SCHEMA`로 동작하게 바꿨다. 로컬에만 두고 커밋하지 않았다.
- **psycopg3 함정:** 열린 거래 안에서 `conn.transaction()`은 savepoint만 만들어서 commit이 안 된다. 그래서 저장 연결은 `autocommit=True`로 한다.
- **테스트가 진짜 DB로 새는 문제:** `.env`를 읽는 코드 때문에 테스트 9개가 실패했다. `service_role` 키가 있으면 개인 DB 경로를 끄는 규칙을 넣어 pytest 350개가 통과했다. 고친 뒤에는 DB 행 수가 그대로인지 꼭 확인한다.
- **추론 모델은 출력 한도를 생각하는 데 다 쓸 수 있다.** `max_tokens=800`에서 빈 답이 나왔고 3000으로 올려 해결했다. ([09. RAG 첫 실습](09-rag-first-practice-and-api-output-limits.md)의 출력 토큰 상한과 빈 응답과 같은 현상이다.)
- **LangSmith:** `LANGSMITH_AGENT_ID`와 `LANGSMITH_PROJECT`를 같이 쓰면 전송이 안 된다. `PROJECT`만 쓴다. 추적이 켜졌는지는 대소문자까지 확인한다(`-ceq 'YES'`).
- **Swagger는 `Authorization` 헤더 칸을 보내지 않는다** (OpenAPI 규칙). 그래서 LIVE는 PowerShell이나 화면(UI)으로 검증했다.

## 3. 검색과 생성의 성질

- **검색은 거의 결정적이고, 생성은 매번 다르다.** 같은 질문을 두 경로로 보내니 검색 순위는 같았고(유사도 차이 0.0002), 답 문장만 달랐다.
- **유사도는 정답 확률이 아니다.** 질문과의 거리 점수일 뿐이다. ([13. VectorStore와 Retriever](13-vectorstore-retriever-and-cosine-distance.md)의 점수 해석과 이어진다.)

## 4. 평가 기준선 (일부 실행)

| 문항 | 결과 |
|---|---|
| DEV-01 단일 (안전대 착용 기준) | Hit@4 1, 근거 3/3, 원문 대조 일치 |
| DEV-02 복합 (고정점 2.2톤 + 죔줄 2m + 법정 검사 주기) | 앞 두 개는 근거대로 답했고, 자료에 없는 검사 주기는 **보류** → PASS |
| 관찰 | "법정"이 라우팅 키워드에 없어서 regulation이 아닌 prevention으로 분류됨 (답에는 영향 없음) |
| 한계 | DB에 청크가 3개뿐이라 Top-4면 항상 전부 검색됨 → Hit@4의 변별력이 낮음 |

- "일부 실행"이라고 적은 이유는 평가 문항 전체를 돌린 것이 아니기 때문이다. 자료에 없는 것을 **보류**한 것을 PASS로 본 것은 [15. Agent 워크플로우](15-agent-plan-act-check-report.md)의 HOLD와 같은 생각이다.

## 5. 화면, 회귀, 배포

- `src.jsx`: 제목·색상 개인화 → 검색 근거 표 → 답변 칸, MOCK/LIVE 배지, 원본 JSON 접기 → **서비스형 화면**(상단 바, 서버 상태, 예시 질문, 로딩, 유사도 막대).
- 회귀: pytest 350, build, MOCK 200, 빈 질문 422, 공백 422, 토큰 없는 LIVE 403 → 매번 6/6.
- `day1-ui` 브랜치에 **`src.jsx`와 `PORTFOLIO.md` 두 파일만** 커밋했다 (`git add .` 금지). 커밋 2개를 push했다.
- Vercel: 프로젝트 **Overview의 Visit는 항상 Production(main)**으로 간다. 브랜치 화면은 **Deployments → Preview(day1-ui)**에서 열거나 `…-git-day1-ui-…vercel.app` 주소로 연다. Preview는 Vercel 로그인 보호가 걸려 있다.
- 실습 확인에는 Vercel에 API 키를 등록하지 않았다. MOCK은 키가 필요 없고, 키를 넣으면 인터넷 주소에서 과금 위험이 있어서다.

## 6. 비용과 남은 일

- 비용: 오늘 임베딩 1회 + 질의 약 6회로 수십 원 수준이다.
- [ ] 검색 지연 개선 (연결 재사용, 벡터 바이너리 전송)
- [ ] 라우팅 키워드("법정") 보강 검토
- [ ] `POC_TOKEN` 재발급 (화면 캡처에 일부 노출됨), Vercel 2FA 설정

## 헷갈렸던 점

- **MOCK은 키가 필요 없다.** 키를 인터넷 배포 환경에 넣는 것은 과금 위험이라 확인용으로는 넣지 않는다.
- **Overview의 Visit는 Production이다.** 브랜치 화면을 보려면 Deployments의 Preview로 간다.
- **고친 뒤에는 행 수를 센다.** 테스트가 통과해도 진짜 DB로 새어 나갔는지는 따로 확인한다.
