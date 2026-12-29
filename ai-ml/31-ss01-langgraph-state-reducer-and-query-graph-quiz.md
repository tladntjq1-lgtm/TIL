# SS01 LangGraph 퀴즈: State Reducer, compile/invoke, 고정 Edge, Citation Guard, 동등성 검증

- 학습일: 2026-12-29 (SS01 LangGraph Query Graph 퀴즈 5문항)
- 이전 글: [30. SS01 STAGE 1 PDF에서 검색 근거까지](30-ss01-stage1-pdf-to-retrieval-evidence.md)
- 결과: 5문항 중 3문항 정답 (1번, 4번 오답)
- 비밀번호와 API 키는 이 글에 적지 않았다.

## 오늘의 한 줄

**LangGraph는 State의 각 필드를 "덮어쓰기"가 기본으로 합친다. 누적하려면 Reducer를 그 필드에 따로 지정해야 한다.** 그리고 그래프로 옮긴 뒤 결과가 같다는 것은 "정확도가 올랐다"가 아니라 "회귀가 없다"는 뜻이다.

## 1. State Reducer: 필드마다 합치는 규칙이 다르다 (1번, 오답)

문제: Node A는 `{value: "A", events: ["A"]}`, Node B는 `{value: "B", events: ["B"]}`를 차례로 반환한다. `events`에만 `Annotated[list, operator.add]`를 지정했다.

| 필드 | Reducer | 합쳐지는 방식 | 최종 값 |
|---|---|---|---|
| `value` | 없음 | 마지막 Node의 값으로 **덮어쓰기** | `"B"` |
| `events` | `operator.add` | 리스트를 **이어 붙이기** | `["A", "B"]` |

- 정답: `value: "B", events: ["A", "B"]`
- 내 답: `value: ["A", "B"], events: ["A", "B"]` (value도 리스트로 쌓인다고 착각)
- 틀린 이유: Reducer는 **지정한 필드에만** 적용된다. 지정하지 않은 필드는 기본 규칙(덮어쓰기)이다.
- 다른 보기가 틀린 이유
  - `value: "A"`로 남는다: 덮어쓰기 규칙에 어긋난다.
  - `events: ["B"]`만 남는다: Reducer 지정 효과를 무시한 것이다.

```python
from typing import Annotated, TypedDict
import operator

class State(TypedDict):
    value: str                                   # Reducer 없음 → 덮어쓰기
    events: Annotated[list, operator.add]        # Reducer 있음 → 이어 붙이기
```

- 기억할 것: "누적이 필요한 필드만 Reducer를 단다." 모든 필드가 쌓이는 게 아니다.

## 2. compile은 검사, 실행은 invoke (2번, 정답)

- `builder.compile()`: 그래프 설계도를 검사해 **실행 가능한 그래프**를 만든다. 검색이나 모델 호출은 하지 않는다.
- `invoke`: 입력 State를 받아 Node들을 **실제로 실행**한다.
- 주의: 잘못된 입력(예: 빈 질문)은 타입 검사가 실행 중에 강제되지 않는다. 그래서 `invoke` 전에 따로 막아야 한다.

```python
graph = builder.compile()      # 설계도 검사만
result = graph.invoke(state)   # 여기서 실제 실행
```

## 3. 고정 Edge에서 retrieve가 실패하면 (3번, 정답)

그래프: `START → retrieve → generate → validate → END` (고정 직선)

- retrieve가 실패해도 **generate와 validate는 그대로 호출된다.**
- 뒤 Node들은 앞 단계 `status`를 확인하고 실제 작업은 하지 않고, trace에 `SKIPPED`만 남긴다.
- 이 Query Graph에는 **조건부 Edge가 없어서** 건너뛰며 이동하지 않는다.
- 실패해도 예외로 즉시 중단되지 않고 `ERROR` 결과를 반환하며 trace가 남는다.
- 근거 없이 답을 만들어 validate가 통과시키는 일도 없다.

## 4. Citation Guard: 가짜 인용은 REJECTED (4번, 오답)

문제: 인용에 존재하지 않는 `FAKE-99`를 끼워 넣었더니 `retrieve:OK`, `generate:OK`였다. 마지막 validate Node에 기록되는 **상태값**은?

- 정답: `REJECTED`
- 내 답: `validate` (질문이 묻는 "상태값"이 아니라 Node 이름을 적었다.)
- 동작: validate는 인용이 **선택한 근거 안에 있는지** 규칙으로 검사한다. 허용되지 않은 `FAKE-99`가 있으면 `REJECTED`다.
- 일부만 고치지 않고 답 전체를 `ABSTAINED(CITATION_NOT_ALLOWED)`로 보류하고, `sources`는 `[]`로 비운다.
- 한계: 이 검사는 사실 여부나 안전 전문 판단이 아니다. **인용 범위와 값이 존재하는지**만 보는 규칙 검사다.
- 기억할 것: 질문이 "무엇을 기록하나"를 물으면 Node 이름이 아니라 `OK / REJECTED / SKIPPED / ERROR` 같은 상태값을 답한다.

## 5. 동등성 18/18이 말해 주는 것 (5번, 정답)

질문 6개 × k(1~3) = 18건에서 직접 실행과 LangGraph 실행 결과가 18/18 일치했다.

| 보기 | 맞나 | 이유 |
|---|---|---|
| 옮기는 과정에서 결과가 깨지지 않았다 (회귀 없음) | 맞음 | 동등성 일치의 의미 |
| 답변 정확도가 향상됐다 | 틀림 | 같다는 것이지 좋아졌다는 뜻이 아니다 |
| 응답 시간이 동일하다 | 틀림 | 실습 중앙값이 직접 0.016ms, 그래프 0.539ms로 다르다 |
| 실패 처리 방식이 같다 | 틀림 | 직접 실행은 예외를 발생시키고, 그래프는 `ERROR` 결과를 반환한다 |

- 한 줄 정리: **동등성 검증 = 회귀 테스트**다. 개선이 아니라 "안 깨졌다"를 확인한다.

## 오늘 헷갈린 점 정리

1. Reducer는 필드 단위다. 지정 안 한 필드는 마지막 값으로 덮어쓴다.
2. compile은 검사, invoke가 실행이다.
3. 조건부 Edge가 없으면 실패해도 뒷 Node가 호출되고 `SKIPPED`가 남는다.
4. 상태값을 묻는 문제에서는 Node 이름이 아니라 상태 이름(`REJECTED`)으로 답한다.
5. 일치율은 정확도가 아니라 회귀 여부를 보여 준다.
