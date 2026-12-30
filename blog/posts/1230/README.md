# [2026.12.30] SS01 퀴즈: 같은 ID로 다시 저장하면 덮어쓴다, 승인은 지문이 달라지면 낡은 것이다

SS01 특강의 PGVector 저장과 LangGraph 승인 흐름 퀴즈 5문항을 풀었다. 4문항을 맞히고 1문항을 틀렸다. 틀린 문제는 **같은 ID로 `add_texts`를 다시 실행하면 어떻게 되는가(2번)**다. 이 글은 문항 순서대로 정답과 이유를 정리하고, 왜 틀렸는지를 남긴다. 비밀번호와 API 키는 이 글에 적지 않았다.

## 오늘의 한 줄 정리

**같은 ID로 다시 저장하면 하나 더 생기지 않고 최신 내용으로 덮어쓴다(Upsert).** 그리고 **사람이 승인한 뒤 저장 직전 지문이 달라졌다면, 응답이 `accepted`여도 `APPROVAL_STALE`로 처리하고 저장하지 않는다.**

## 1. 채점 결과 한눈에 보기

| 번호 | 주제 | 내 답 | 정답 | 결과 |
|---|---|---|---|---|
| 1 | PGVector가 본문과 벡터를 저장하는 테이블 | `langchain_pg_embedding` | `langchain_pg_embedding` | 정답 |
| 2 | 같은 ID로 `add_texts` 재실행 | 하나 더 안 생김 | 같은 ID는 최신 내용으로 갱신(Upsert) | 오답 |
| 3 | `Command`와 고정 Edge가 함께 있을 때 | left와 right 모두 실행 | 같음 | 정답 |
| 4 | 이전 값을 통째로 교체하는 표시 | `Overwrite` | `Overwrite` | 정답 |
| 5 | 승인 뒤 지문이 달라졌을 때 | `APPROVAL_STALE`, 저장 안 함 | 같음 | 정답 |

## 2. 1번 PGVector는 테이블 두 개를 만든다

LangChain의 PGVector로 PostgreSQL에 청크를 저장하면 역할이 다른 테이블 두 개가 쓰인다.

| 테이블 | 저장하는 것 |
|---|---|
| `langchain_pg_collection` | 컬렉션 정보(이름 등 메타데이터) |
| `langchain_pg_embedding` | 실제 본문 텍스트와 벡터 좌표값 |

- 정답은 `langchain_pg_embedding`이다.
- `pg_extension`은 활성화된 확장 목록을 보는 시스템 테이블이라 청크 저장과 무관하다.
- `vector_metadata`는 교안에 나오지 않는 테이블이다.
- 기억할 것: **이름표는 collection 테이블, 본문과 벡터는 embedding 테이블**이다.

## 3. 2번 같은 ID로 다시 저장하면: Upsert

![2번 같은 ID로 다시 저장하면: Upsert](1230-%EA%B0%99%EC%9D%80-ID%EB%8A%94-%EB%8D%AE%EC%96%B4%EC%93%B4%EB%8B%A4-Upsert.png)


문제는 이렇다. 이미 저장된 ID(예: `rule_chunk_002`)와 같은 ID로 `add_texts`를 다시 실행하면 데이터베이스에 어떤 일이 일어나는가. 한 문장으로 답하는 문제였다.

```python
# 같은 ids로 두 번 실행해도 행은 1개, 내용은 마지막 값
store.add_texts(texts=["규칙 v1"], ids=["rule_chunk_002"])
store.add_texts(texts=["규칙 v2"], ids=["rule_chunk_002"])  # 갱신됨
```

- 내 답은 "하나더 안생김"이었다. 결과는 맞지만 오답 처리됐다.
- 정답은 **같은 ID가 있으면 새로 쌓지 않고 최신 내용으로 갱신한다**는 것이다.
- 이 저장 방식이 **Upsert**다. Update와 Insert를 합친 말이다.

| 상황 | 동작 |
|---|---|
| 처음 보는 ID | 새로 삽입 |
| 이미 있는 ID | 최신 내용으로 갱신 |

- 틀린 이유: "중복이 안 생긴다"는 결과만 말하고, **왜 안 생기는지(Upsert)**와 **내용이 최신으로 바뀐다**는 핵심이 빠졌다.
- 효과: 같은 청크를 다시 저장해도 중복과 오염이 쌓이지 않는다.
- 기억할 것: 한 문장 서술형 답은 **조건, 동작, 효과**를 다 넣는다. "같은 ID가 있으면 갱신하므로 중복이 쌓이지 않는다."

## 4. 3번 Command와 고정 Edge가 같이 있으면

![3번 Command와 고정 Edge가 같이 있으면](1230-Command%EC%99%80-%EA%B3%A0%EC%A0%95-Edge%EB%8A%94-%EB%91%98-%EB%8B%A4-%EC%8B%A4%ED%96%89%EB%90%9C%EB%8B%A4.png)


문제는 이렇다. `decide` Node가 `Command(goto="left")`를 반환하는데, 그래프에 `decide`에서 `right`로 가는 고정 Edge도 남아 있다.

- 정답은 **left와 right 두 경로가 모두 실행될 수 있다**는 것이다.
- `Command`가 지정한 경로와 고정 Edge가 가리키는 경로가 **둘 다** 실행된다.
- 흔한 오해는 "어느 한쪽이 자동으로 무시된다"는 가정이다.
- 한쪽 경로만 실행하려면 고정 Edge를 남기지 않는 등 그래프 연결을 명확히 설계해야 한다.

| 설계 | 결과 |
|---|---|
| `Command(goto="left")`와 고정 Edge `decide→right`가 함께 있음 | left와 right 모두 실행될 수 있음 |
| `Command(goto="left")`만 사용 | left만 실행 |

## 5. 4번 이전 값을 통째로 교체하는 Overwrite

문제는 이렇다. `trace`에 `operator.add` Reducer가 설정되어 있을 때, 새 턴에서 `{"trace": []}`를 반환해도 이전 기록이 지워지지 않는다. 통째로 교체하려면 어떤 표시를 써야 하는가.

- 정답은 **`Overwrite`**다.
- `operator.add`는 기존 값에 새 값을 **합친다**. 그래서 빈 리스트를 더해도 기존 리스트가 그대로 남는다.
- `Overwrite`는 Reducer를 거치지 않고 기존 값을 **통째로 교체하라**는 표시다.
- 새 턴을 시작할 때 임시 상태를 초기화하는 곳에 쓴다.
- 어제 퀴즈의 "Reducer는 필드 단위"와 이어진다. Reducer가 있는 필드는 빈 값을 반환한다고 초기화되지 않는다.

## 6. 5번 승인 뒤 지문이 달라졌다: APPROVAL_STALE

![5번 승인 뒤 지문이 달라졌다: APPROVAL_STALE](1230-%EC%A7%80%EB%AC%B8%EC%9D%B4-%EB%8B%A4%EB%A5%B4%EB%A9%B4-APPROVAL_STALE.png)


문제는 이렇다. 사람 승인(interrupt) 후 resume해서 저장을 진행하려는데, 응답은 `accepted`이지만 저장 직전 지문(Fingerprint)이 승인 당시 지문과 다르다. 올바른 처리는 무엇인가.

- 정답은 **`APPROVAL_STALE`로 처리하고 저장하지 않는다**는 것이다.
- 지문이 다르면 **사용자가 승인한 대상과 실제 저장 대상이 달라진 것**이다. 응답이 `accepted`여도 그 승인은 낡았다(stale).
- 지문을 새로 만들어 저장하면 승인의 의미가 사라진다.
- 같이 기억할 것: resume은 멈춘 줄의 다음이 아니라 **해당 Node의 첫 줄부터 다시 실행**된다.

| 상황 | 처리 |
|---|---|
| 응답 `accepted`, 지문 일치 | 저장 진행 |
| 응답 `accepted`, 지문 불일치 | `APPROVAL_STALE`, 저장 안 함 |

## 7. 오늘 헷갈린 점 정리

1. 컬렉션 정보는 `langchain_pg_collection`, 본문과 벡터는 `langchain_pg_embedding`에 저장된다.
2. 같은 ID로 재저장하면 Upsert다. "안 생긴다"만이 아니라 "최신으로 갱신된다"까지 답한다.
3. `Command`와 고정 Edge가 같이 있으면 둘 다 실행될 수 있다.
4. Reducer가 있는 필드를 통째로 바꾸려면 빈 값 반환이 아니라 `Overwrite`를 쓴다.
5. 승인은 대상에 묶인다. 지문이 다르면 `accepted`여도 `APPROVAL_STALE`이다.
