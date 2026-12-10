# [2026.12.10] Advanced RAG Chapter 02: 스키마를 통과했다고 정답은 아니다

오늘은 Advanced RAG Chapter 02의 17.1~17.4와 통합 실습을 진행했다. 전날 글에서 다룬 LangChain 기본 부품(Message, Prompt, LCEL) 위에 구조화 출력과 Pydantic 검증, batch·async·stream 측정을 얹었다. 마지막에는 기존 서비스의 `api/index.py`에 LCEL 체인을 연결하고 회귀 테스트까지 돌렸다. 제출 전 검사에서 `.env`, 키, PDF, 연결 문자열이 0건인 것을 확인했고, 이 글에도 비밀값은 넣지 않았다.

## 오늘의 한 줄 정리

**스키마를 통과했다고 정답이 아니다.** 형식이 맞는 것(`"99개"`도 통과한다)과 내용이 맞는 것은 따로 검증한다. MOCK 회귀가 성공해도 그것은 응답 형식의 증거일 뿐이다.

## 1. 작업 환경

- 개인 Fork `ai-agent-practice`의 브랜치 `ch02-lcel-integration`, 작업 폴더 `practice/advanced-rag/chapter02` (Starter Kit 복사본)
- Python 3.12.10, langchain-core 1.9.0, pydantic 2.14.4, langchain-openai 1.8.6
- 튜터 저장소 최신본을 병합했다 (PR #68 사전 검증·LIVE·Trace, PR #69 수량 채점 수정). 내 변경은 개인 Fork의 PR로 올렸다.

## 2. 17.1~17.3: 메시지, 프롬프트, LCEL, 구조화 출력

| STEP | 내용 | 결과 |
|---|---|---|
| B0 | 개인 DB 읽기 전용 확인: 계정·스키마 일치, vector 연산 정상, 청크 3개 | PASS |
| S02~S05 | 역할 분리, 변수 치환(누락 시 KeyError), 단계별 자료형 `dict → PromptValue → AIMessage → str` | PASS |
| S06·S07 | LCEL 결과와 직접 Python 결과 세 쌍이 동일 (8개 / 10개 / 보류) | PASS |
| S08·S09 | JSON 구조화 출력, Pydantic 검증: A 수용, B 거부, C는 형식만 통과하고 내용 불일치 | PASS |
| S10 | 모델 어댑터: 8개 / 8개 | PASS |
| B1 | 근거 포함 체인: 정상 답변, 등록 안 된 출처 거부, 빈 근거는 보류 | PASS |
| B2 | 실제 모델(노트에 적힌 이름 `gpt-6-luna`): 사전 검증 PASS → 승인된 1회 호출(재시도 0), 출처 FALL-01, 사실 확인 True | LIVE: PASS |

- B1은 **등록되지 않은 출처를 거부**하고 **근거가 비면 모델을 부르지 않고 보류**한다.
- B2는 호출 전에 사전 검증을 통과해야 하고, 승인된 1회만 호출했다. 재시도 0이라 비용이 늘 수 없다.

## 3. 스키마 검증은 형식만 보장한다

![스키마 검증은 형식만 보장한다](1210b-%EC%8A%A4%ED%82%A4%EB%A7%88-%EA%B2%80%EC%A6%9D-A-B-C.png)


S08·S09에서 JSON 구조화 출력을 Pydantic으로 검증했다. 세 경우의 결과는 다음과 같았다.

- **A:** 수용
- **B:** 거부
- **C:** 형식(스키마)은 통과하는데 내용이 맞지 않는다.

**S09의 C가 이번 실습의 핵심이다.** 스키마 검증은 **형식**을 보장할 뿐 사실을 보장하지 않는다. `"99개"`도 형식과 출처는 통과한다. 이전에 정리한 "Pydantic은 형식을 검사한다"와 같은 이야기다. 그래서 의미를 확인하는 검증은 따로 필요하다.

## 4. 17.4: batch, async, stream 지연 측정

![17.4: batch, async, stream 지연 측정](1210b-batch-async-stream-%EC%A7%80%EC%97%B0-%EC%B8%A1%EC%A0%95.png)


| STEP | 내용 | 결과 |
|---|---|---|
| S11 batch | 3건, 입력 순서 유지, `max_concurrency` 2 확인 | PASS |
| S12 | async 3건 / stream 2조각(`'8'`, `'개'`) | PASS |
| B3 측정 | 합성 지연 50ms, 워밍업 2, 반복 5 (아래 표) | 모두 match=True |
| S13 자동 테스트 | `Ran 20`, `OK` (튜터 최신본 기준) | PASS |
| B4 LangSmith Trace | 개인 프로젝트로 1회, run `ch02-synthetic-lcel` success. 하위 단계 ChatPromptTemplate → mock_model → StrOutputParser. 실행 후 추적 설정 복구 확인 | PASS |

| 지연 | invoke | batch | async | stream |
|---|---|---|---|---|
| 합성 50ms | 152.5ms | 103.1ms | 61.7ms | 첫 조각 51.1ms, 전체 63.9ms |
| 0ms | 0.63ms | 1.83ms | 1.90ms | (측정 안 함) |

- 3건을 한 건씩 차례로 처리하는 invoke가 약 150ms(50ms × 3)로 나왔다. 이 숫자들이 그렇게 보이는 이유는 내 계산이고 교안의 설명은 아니다: batch는 `max_concurrency` 2라 두 번에 나눠 약 100ms, async는 세 건이 동시에 돌아 약 50ms에 가깝다.
- **대기 시간이 0이면 동시 실행이 오히려 느리다** (0.63ms vs 1.83ms, 1.90ms). 동시 실행의 이득은 기다리는 시간이 있을 때만 생긴다.
- 지연은 **합성(가짜) 지연**이다. 실제 모델의 응답 시간이 아니다. 이전에 배운 "측정한 것만 말한다"와 같은 태도다.

## 5. 통합 실습: 기존 서비스에 LCEL 연결

![통합 실습: 기존 서비스에 LCEL 연결](1210b-%EA%B8%B0%EC%A1%B4-%EC%84%9C%EB%B9%84%EC%8A%A4%EC%97%90-LCEL-%EC%97%B0%EA%B2%B0-%ED%9D%90%EB%A6%84.png)


- **S14 수정 전 회귀:** `pip check` OK, pytest 350 passed, MOCK 법령→regulation / 예방→prevention, 보류, usage 0/0.
- **B5 LCEL 연결:** `api/index.py`에서 LangGraph를 빼고 `route → retrieve → chain.invoke → 출처 검증` 흐름으로 바꿨다. 기존 응답 필드는 유지하고 `abstained`, `cited_ids`, `validation`, `chain` 필드만 추가했다.
- 새 테스트 10건: 정상 답변, 미등록 출처 거부, 빈 근거 시 모델 호출 0, 계정·스키마 불일치 차단, 호출 한도 403/429, 모델 실패 시 재시도 없음.

## 6. 수정 후 회귀와 Preview 배포 확인

![수정 후 회귀와 Preview 배포 확인](1210b-%ED%9A%8C%EA%B7%80-%EA%B2%B0%EA%B3%BC%EC%99%80-%EB%82%A8%EC%9D%80-%EA%B2%83.png)


- **B6 수정 후 회귀:** pytest 352 passed, 8 skipped (Starter Kit `service_role` 경로 전용 테스트, 사유 명시), MOCK 기존 필드 동일.
- **Vercel Preview**(보호 유지, 로그인한 브라우저로 확인): Ready, health ok, MOCK 두 질문 정상. 다만 이 Preview는 `instructor-starter-kit` 폴더를 배포한 것이라 **chapter02 변경은 배포되지 않았다.** 배포 루트는 튜터에게 확인해야 한다.
- B5 실제 데이터 LIVE 요청은 실행하지 않았다 (**NOT_RUN**).

## 7. 17.6 이해도 평가

- Q1~10 답변을 `CH02_VALIDATION.md`에 작성했다.

## 8. 배운 점

- **스키마 통과 ≠ 정답.** `"99개"`도 형식과 출처는 통과한다. 의미 검증은 따로 필요하다.
- **실제 모델은 문장형으로 답할 수 있어서,** 문자열 완전 일치 채점은 정답도 FAIL로 만들 수 있다 (튜터 #67·#69 사례).
- **batch·async는 대기 시간이 있을 때만 이득이고,** 대기가 0이면 오히려 느리다.
- **MOCK 회귀 성공은 응답 형식만 증명한다.** DB 연결이나 LIVE 품질의 증거가 아니다.

## 9. 남은 것

- [ ] chapter02를 Vercel Preview로 배포할지 튜터에게 확인
- [ ] B2 사용량·비용은 OpenAI 콘솔에서 확인해 기록
- B5 실제 데이터 LIVE 요청은 실행하지 않았다 (**NOT_RUN**)
