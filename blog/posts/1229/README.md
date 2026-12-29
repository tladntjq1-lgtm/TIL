# [2026.12.29] SS01 LangGraph 퀴즈: Reducer가 없으면 덮어쓴다, 일치율은 정확도가 아니다

SS01 특강의 LangGraph Query Graph 퀴즈 5문항을 풀었다. 3문항을 맞히고 2문항을 틀렸다. 틀린 문제는 **State Reducer(1번)**와 **Citation Guard의 상태값(4번)**이다. 이 글은 문항 순서대로 정답과 이유를 정리하고, 왜 틀렸는지를 남긴다. 비밀번호와 API 키는 이 글에 적지 않았다.

## 오늘의 한 줄 정리

**LangGraph State의 필드는 기본이 "덮어쓰기"이고, 누적하려면 그 필드에 Reducer를 따로 지정해야 한다.** 그리고 직접 실행과 그래프 실행이 18/18 일치했다는 것은 "정확도가 올랐다"가 아니라 **"옮기면서 회귀가 생기지 않았다"**는 뜻이다.

## 1. 채점 결과 한눈에 보기

| 번호 | 주제 | 내 답 | 정답 | 결과 |
|---|---|---|---|---|
| 1 | State Reducer | `value`도 리스트로 누적 | `value: "B"`, `events: ["A", "B"]` | 오답 |
| 2 | compile과 실행 | `invoke` | `invoke` | 정답 |
| 3 | 고정 Edge에서 retrieve 실패 | 뒷 Node 호출, `SKIPPED` 기록 | 같음 | 정답 |
| 4 | Citation Guard 상태값 | `validate` | `REJECTED` | 오답 |
| 5 | 동등성 18/18의 의미 | 회귀 없음 | 회귀 없음 | 정답 |

## 2. 1번 State Reducer: 지정한 필드만 누적된다

![1번 State Reducer: 지정한 필드만 누적된다](1229-Reducer%EB%8A%94-%EC%A7%80%EC%A0%95%ED%95%9C-%ED%95%84%EB%93%9C%EB%A7%8C-%EC%8C%93%EB%8A%94%EB%8B%A4.png)


문제는 이렇다. Node A는 `{value: "A", events: ["A"]}`를, Node B는 `{value: "B", events: ["B"]}`를 차례로 반환한다. `events`에만 `Annotated[list, operator.add]`를 지정했다. 최종 State는?

```python
from typing import Annotated, TypedDict
import operator

class State(TypedDict):
    value: str                                   # Reducer 없음: 덮어쓰기
    events: Annotated[list, operator.add]        # Reducer 있음: 이어 붙이기
```

| 필드 | Reducer | 합쳐지는 방식 | 최종 값 |
|---|---|---|---|
| `value` | 없음 | 마지막 Node의 값으로 덮어쓰기 | `"B"` |
| `events` | `operator.add` | 리스트를 이어 붙이기 | `["A", "B"]` |

- 정답은 `value: "B", events: ["A", "B"]`다.
- 나는 `value`까지 `["A", "B"]`로 쌓인다고 답했다. Reducer가 State 전체에 적용된다고 착각한 것이다.
- Reducer는 **지정한 필드에만** 적용된다. 지정하지 않은 필드는 기본 규칙인 덮어쓰기다.
- `value: "A"`가 남는다는 보기는 덮어쓰기 규칙에 어긋나고, `events: ["B"]`만 남는다는 보기는 Reducer 지정 효과를 무시한 것이다.
- 기억할 것: **누적이 필요한 필드에만 Reducer를 단다.**

## 3. 2번 compile은 검사, 실행은 invoke

- `builder.compile()`은 그래프 설계도를 검사해 **실행 가능한 그래프**를 만든다. 검색이나 모델은 호출하지 않는다.
- `invoke`가 입력 State를 받아 Node들을 **실제로 실행**한다.
- 빈 질문 같은 잘못된 입력은 타입 검사가 실행 중에 강제되지 않는다. 그래서 `invoke` 전에 따로 막아야 한다.

```python
graph = builder.compile()      # 설계도 검사만
result = graph.invoke(state)   # 여기서 실제 실행
```

## 4. 3번 고정 Edge에서 retrieve가 실패하면

![3번 고정 Edge에서 retrieve가 실패하면](1229-%EA%B3%A0%EC%A0%95-%EC%A7%81%EC%84%A0-%EA%B7%B8%EB%9E%98%ED%94%84%EC%99%80-%EC%83%81%ED%83%9C%EA%B0%92.png)


그래프는 `START → retrieve → generate → validate → END`로 이어지는 고정 직선이다.

- retrieve가 실패해도 **generate와 validate는 그대로 호출된다.**
- 뒤 Node들은 앞 단계의 `status`를 확인하고, 실제 작업은 하지 않은 채 trace에 `SKIPPED`만 남긴다.
- 이 Query Graph에는 **조건부 Edge가 없어서** 건너뛰며 이동하지 않는다. "곧바로 END로 간다"는 보기는 틀리다.
- 예외로 즉시 중단되지도 않는다. `ERROR` 결과를 반환하고 trace가 남는다.
- 근거 없이 답을 만들어 validate가 통과시키는 일도 없다.

## 5. 4번 Citation Guard: 가짜 인용은 REJECTED

문제는 이렇다. 인용에 존재하지 않는 `FAKE-99`를 끼워 넣었더니 `retrieve:OK`, `generate:OK`였다. 마지막 validate Node에 기록되는 **상태값**은 무엇인가?

- 정답은 `REJECTED`다.
- 나는 `validate`라고 답했다. 질문이 묻는 "상태값" 대신 Node 이름을 적은 것이다.
- validate는 인용이 **선택한 근거 안에 있는지** 규칙으로 검사한다. 허용되지 않은 `FAKE-99`가 있으면 `REJECTED`다.
- 일부만 고치지 않고 답 전체를 `ABSTAINED(CITATION_NOT_ALLOWED)`로 보류하며, `sources`는 `[]`로 비운다.
- 이 검사는 사실 여부나 안전 전문 판단이 아니다. **인용 범위와 값이 존재하는지**만 보는 규칙 검사다.
- 기억할 것: 무엇을 "기록하나"를 물으면 Node 이름이 아니라 `OK`, `REJECTED`, `SKIPPED`, `ERROR` 같은 **상태 이름**으로 답한다.

## 6. 5번 동등성 18/18이 말해 주는 것

![5번 동등성 18/18이 말해 주는 것](1229-%EB%8F%99%EB%93%B1%EC%84%B1-18-18%EC%9D%98-%EC%9D%98%EB%AF%B8.png)


질문 6개에 k(1~3)를 곱해 총 18건을 돌렸더니 직접 실행과 LangGraph 실행의 결과가 18/18 일치했다.

| 보기 | 맞나 | 이유 |
|---|---|---|
| 옮기는 과정에서 결과가 깨지지 않았다 (회귀 없음) | 맞음 | 동등성 일치의 의미 |
| 답변 정확도가 향상됐다 | 틀림 | 같다는 것이지 좋아졌다는 뜻이 아니다 |
| 응답 시간이 동일하다 | 틀림 | 실습 중앙값이 직접 0.016ms, 그래프 0.539ms로 다르다 |
| 실패 처리 방식이 같다 | 틀림 | 직접 실행은 예외를 발생시키고, 그래프는 `ERROR` 결과를 반환한다 |

- 한 줄로 줄이면 **동등성 검증은 회귀 테스트**다. 개선이 아니라 "안 깨졌다"를 확인한다.

## 7. 오늘 틀린 곳 정리

1. Reducer는 필드 단위다. 지정하지 않은 필드는 마지막 값으로 덮어쓴다.
2. compile은 검사, invoke가 실행이다.
3. 조건부 Edge가 없으면 실패해도 뒤 Node가 호출되고 `SKIPPED`가 남는다.
4. 상태값을 묻는 문제에서는 Node 이름이 아니라 `REJECTED` 같은 상태 이름으로 답한다.
5. 일치율은 정확도가 아니라 회귀 여부를 보여 준다.
