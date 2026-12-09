# LangChain 기초: Message, Prompt Template, Runnable, LCEL

- 학습일: 2026-12-09 (Advanced RAG Chapter 02, PART 1~2)
- 이어지는 글: [22. Chapter 01 마무리](22-advanced-rag-chapter01-personal-schema-live-and-deploy.md), [11. 청킹과 LangChain 텍스트 분할기](11-chunking-and-langchain-text-splitters.md)
- PART 1은 가짜 모델로 오프라인(비용 0)에서, PART 2는 실제 `ChatOpenAI`를 연결해서 진행했다.

## 오늘의 한 줄

**프롬프트, 모델, 파서는 모두 Runnable이고 `|`로 앞에서 뒤로 이어 붙인다.** 가짜 모델 자리에 `ChatOpenAI`만 끼우면 나머지 코드는 그대로 동작한다.

## 1. PART 1: Fixture (비용 0)

| STEP | 한 것 | 배운 것 |
|---|---|---|
| 01 | 가상환경, 패키지 확인 | langchain-core 1.9.0 / pydantic 2.14.4 / langchain-openai 1.8.6, 충돌 없음. **임의 업그레이드 금지** |
| 02 | `messages` | **SystemMessage**(규칙), **HumanMessage**(질문), **AIMessage**(모델의 답) |
| 03 | `prompt`, 빈 dict | 템플릿 `{question}`만 바뀌고 system은 그대로. 변수를 빼면 **KeyError**가 나서 모델을 부르기 전에 멈춘다 |
| 04 | `invoke`, `stages` | 가짜 모델(`RunnableLambda`)이 `AIMessage("8개")`를 돌려준다 |

- 오프라인 실습 전에는 추적을 끈다: `LANGSMITH_TRACING=false`, `LANGCHAIN_TRACING_V2=false`.

## 2. Runnable과 LCEL

```python
chain = prompt | model | StrOutputParser()
result = chain.invoke({"question": "안전대 실제 수량"})
```

- **Runnable:** `invoke()`로 실행할 수 있는 공통 부품이다. 프롬프트, 모델, 파서 모두 Runnable이다.
- **`|`:** 비트 OR가 아니라 부품을 앞에서 뒤로 잇는 조합이다. 만들어지는 타입은 **RunnableSequence**다.
- **흐름:** `dict` → `ChatPromptValue` → `AIMessage` → **`TextAccessor`**. `TextAccessor`는 `str`을 물려받은 타입이라 `isinstance(x, str)`이 True다.
- **Chain ≠ Agent:** Chain은 정해진 순서로 가고, Agent는 모델이 도구를 고른다. 이번 결과에서는 `tool_calls=[]`로 확인했다. ([12. Tool Calling](12-tool-calling-allowlist-and-validation.md)의 "요청은 AI, 실행은 Python"과 이어진다.)
- **테스트는 Fixture로 안정적으로, 실제 확인은 LIVE로.** 가짜 모델 자리에 `ChatOpenAI`만 끼우면 나머지 코드는 그대로 동작한다.

## 3. PART 2: 실제 연결

| 단계 | 결과 |
|---|---|
| B0-1 환경설정 인계 | `.env` 필수 키 11개 모두 SET |
| B0-2 개인 DB 및 출처 | 내 계정·스키마, D18.pdf 1~3쪽, 1536차원, 3청크 (읽기 전용 연결로 확인) |
| B1-1 실제 ChatOpenAI | 메시지를 직접 넣어 `model.invoke` → `AIMessage` "8개" |
| B1-2 실제 LCEL | `prompt \| model \| parser` → RunnableSequence, `TextAccessor` "8개" |

## 4. 근거를 넣으면 더 정확하고 더 싸다

이 실습에서 측정한 값이다. 모델이나 질문이 바뀌면 달라질 수 있다.

| 토큰 | 근거 없음 | 근거 + 추론 none |
|---|---|---|
| 입력 | 31 | 115 |
| 출력 | 195 | 21 |
| 추론 | 145 | 0 |
| 전체 | 226 | **136 (39.8%↓)** |
| 답 | 보류 (8개를 알 방법 없음) | **8개 [FALL-01]** |

- 근거 없이 물으면 모델은 보류하거나(내 실행), 숫자를 지어내기도 한다(튜터님 실행에서 "5개"). **같은 규칙이어도 실행마다 답이 다르다.**
- 추론 모델은 출력(특히 추론) 토큰이 비싸서, 근거를 넣어 고민을 줄이는 것이 정확도와 비용 모두에 좋다.
- `reasoning_effort`는 모델마다 허용 값이 다르다. 이 모델은 `none / low / medium / high / xhigh`이고, `minimal`은 400 오류가 났다(과금 없음).
- `max_retries=0`으로 실패 시 자동 재시도 과금을 막는다. 결과가 예상과 다르면 **무작정 재실행하지 않는다.**

## 5. 비용

- 실제 모델 호출 6회 (공식 2회 + 비교 실험 4회). 400 오류 1회는 과금이 없었다.
- Chapter 01 분과 합쳐 수십 원 수준이다.

## 6. 다음에 할 것

- Chapter 02 STEP 05 이후: 구조화 출력, Pydantic 검증, batch/async/stream 등

## 헷갈렸던 점

- **`|`는 비트 OR가 아니다.** Runnable끼리 이을 때만 조합 연산이다.
- **Chain과 Agent는 다르다.** 순서가 고정이면 Chain, 모델이 도구를 고르면 Agent다.
- **추론 토큰도 출력 요금이다.** 근거 없는 질문이 오히려 더 비쌌다.
- **예상과 다르면 재실행하지 않는다.** 재시도는 과금이다.
