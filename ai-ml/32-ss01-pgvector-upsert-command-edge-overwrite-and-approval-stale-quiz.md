# SS01 퀴즈: PGVector 테이블, Upsert, Command와 고정 Edge, Overwrite, APPROVAL_STALE

- 학습일: 2026-12-30 (SS01 PGVector 저장 + LangGraph 승인 흐름 퀴즈 5문항)
- 이전 글: [31. SS01 LangGraph 퀴즈 (State Reducer, compile/invoke, 고정 Edge, Citation Guard, 동등성 검증)](31-ss01-langgraph-state-reducer-and-query-graph-quiz.md)
- 결과: 5문항 중 4문항 정답 (2번 오답)
- 비밀번호와 API 키는 이 글에 적지 않았다.

## 오늘의 한 줄

**같은 ID로 다시 저장하면 "하나 더 생기지 않고, 최신 내용으로 덮어쓴다(Upsert)." 그리고 승인은 "그때 본 대상"에 대한 것이라, 저장 직전 지문이 다르면 accepted여도 저장하지 않는다.**

## 1. PGVector가 만드는 두 테이블 (1번, 정답)

문제: LangChain의 PGVector로 PostgreSQL에 청크를 저장했을 때, 실제 본문 텍스트와 벡터 좌표값이 저장되는 테이블은?

| 테이블 | 저장하는 것 |
|---|---|
| `langchain_pg_collection` | 컬렉션 정보 (이름 등 메타데이터) |
| `langchain_pg_embedding` | **실제 본문 텍스트와 벡터 좌표값** |

- 정답: `langchain_pg_embedding`
- 다른 보기가 틀린 이유
  - `pg_extension`: 활성화된 확장 목록을 보는 시스템 테이블이다. 청크 저장과 무관하다.
  - `vector_metadata`: 교안에 나오지 않는 테이블이다.
- 기억할 것: 컬렉션(이름표)은 collection 테이블, 청크 본문과 벡터는 embedding 테이블이다.

## 2. 같은 ID로 add_texts를 다시 하면: Upsert (2번, 오답)

문제: 이미 저장된 ID(예: `rule_chunk_002`)와 같은 ID로 `add_texts`를 다시 실행하면 DB에는 어떤 일이 일어나나? 한 문장으로 답하기.

- 내 답: "하나더 안생김"
- 정답: **같은 ID가 있으면 새로 쌓지 않고 최신 내용으로 갱신(덮어쓰기)된다.**
- 틀린 이유: "중복이 안 생긴다"는 결과만 말했고, **왜 안 생기는지(Upsert: 없으면 삽입, 있으면 갱신)**와 **내용이 최신으로 바뀐다**는 핵심이 빠졌다.
- Upsert = Update + Insert
  - 새 ID: 삽입
  - 이미 있는 ID: 갱신
- 효과: 같은 청크를 다시 저장해도 중복과 오염이 쌓이지 않는다.

```python
# 같은 ids로 두 번 실행해도 행은 1개, 내용은 마지막 값
store.add_texts(texts=["규칙 v1"], ids=["rule_chunk_002"])
store.add_texts(texts=["규칙 v2"], ids=["rule_chunk_002"])  # 갱신됨
```

- 기억할 것: 한 문장 서술형은 "(조건) → (동작) → (효과)"를 다 넣는다. "같은 ID가 있으면 갱신하므로 중복이 쌓이지 않는다."

## 3. Command와 고정 Edge가 같이 있으면 (3번, 정답)

문제: `decide` Node가 `Command(goto="left")`를 반환하는데 `decide → right` 고정 Edge도 남아 있다.

- 정답: **left와 right 두 경로가 모두 실행될 수 있다.**
- Command가 지정한 경로와 고정 Edge가 가리키는 경로가 **둘 다** 실행된다.
- 흔한 오해: "한쪽이 자동으로 무시된다."
- 해결: 한쪽만 실행하려면 고정 Edge를 남기지 않고, 그래프 연결을 명확히 설계한다.

| 설계 | 결과 |
|---|---|
| `Command(goto="left")` + 고정 Edge `decide→right` | left, right 모두 실행될 수 있음 |
| `Command(goto="left")`만 사용 | left만 실행 |

## 4. 이전 값을 통째로 교체하는 Overwrite (4번, 정답)

문제: `trace`에 `operator.add` Reducer가 있을 때 `{"trace": []}`를 반환해도 이전 기록이 안 지워진다. 통째로 교체하려면?

- 정답: **Overwrite**
- 이유: `operator.add`는 기존 값에 새 값을 **합치므로** 빈 리스트를 더해도 기존 리스트가 남는다.
- `Overwrite`는 Reducer를 거치지 않고 기존 값을 **통째로 교체**하라는 표시다.
- 쓰는 곳: 새 턴을 시작할 때 임시 상태(trace 등)를 초기화한다.
- 31번(Reducer는 필드 단위)과 이어진다: Reducer가 있는 필드는 "빈 값 반환"으로 초기화되지 않는다.

## 5. 승인 뒤 지문이 달라졌다: APPROVAL_STALE (5번, 정답)

문제: 사람 승인(interrupt) 후 resume해 저장하려는데, 응답은 `accepted`이지만 저장 직전 지문(Fingerprint)이 승인 당시 지문과 다르다. 올바른 처리는?

- 정답: **`APPROVAL_STALE`로 처리하고 저장하지 않는다.**
- 이유: 지문이 다르면 **사용자가 승인한 대상과 실제 저장 대상이 달라진 것**이다. `accepted`여도 승인은 낡았다(stale).
- 틀린 처리: 지문을 새로 만들어 저장하면 승인의 의미가 사라진다.
- 같이 기억할 것: resume은 멈춘 줄의 다음이 아니라 **해당 Node의 첫 줄부터 다시 실행**된다. 그래서 저장 직전에 지문을 다시 확인한다.

| 상황 | 처리 |
|---|---|
| 응답 `accepted` + 지문 일치 | 저장 진행 |
| 응답 `accepted` + 지문 불일치 | `APPROVAL_STALE`, 저장 안 함 |

## 오늘 헷갈린 점 정리

1. 컬렉션 정보는 `langchain_pg_collection`, 본문과 벡터는 `langchain_pg_embedding`이다.
2. 같은 ID 재저장은 Upsert다. "안 생긴다"만이 아니라 "최신으로 갱신된다"까지 답한다.
3. Command와 고정 Edge가 같이 있으면 둘 다 실행될 수 있다.
4. Reducer 필드를 비우려면 빈 값 반환이 아니라 `Overwrite`다.
5. 승인은 대상에 묶인다. 지문이 다르면 `accepted`여도 `APPROVAL_STALE`이다.
