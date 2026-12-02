# [2026.12.02] Lesson 14 - FastAPI로 Agent HTTP API 만들기: 200이 올바른 답은 아니다

앞 글(Lesson 13)에서는 Agent의 평가, 관측, 비용을 다뤘다. 오늘 Lesson 14에서는 그 Agent를 HTTP API로 감싸는 FastAPI 서버를 직접 만들어 보고, Swagger로 요청을 보내며 응답을 확인했다. 다만 실습을 끝까지 마치지는 못했다. 어디까지 확인했고 무엇을 확인하지 못했는지도 이 글에 그대로 남긴다.

## 오늘의 한 줄 정리

**HTTP 200 ≠ 올바른 답.** HTTP 상태 코드, 업무 상태(`COMPLETED`/`HOLD`), 답의 사실성은 서로 다른 층이다.

## 1. 세 가지 층

![세 가지 층](1202d-%EC%9D%91%EB%8B%B5%EC%9D%84-%EB%B3%BC-%EB%95%8C-%EC%84%B8-%EA%B0%80%EC%A7%80-%EC%B8%B5.png)


API 응답을 볼 때 "성공했다"는 말이 서로 다른 세 가지를 가리킬 수 있다.

| 층 | 값 | 의미 |
|---|---|---|
| HTTP 상태 코드 | 200 / 405 / 422 / 503 | 요청이 어떻게 처리됐나 |
| 업무 상태 | `COMPLETED` / `HOLD` | 준비된 답이 있었나 |
| 답의 사실성 | (측정 안 함) | Fixture라 검증 대상이 아님 |

- 첫 번째 층은 요청이 어떻게 처리됐는지, 두 번째 층은 준비된 답이 있었는지를 말한다.
- 세 번째 층인 답의 사실성은 이번 실습에서 아예 측정하지 않았다. 이번 `/ask`는 Fixture라서 검증할 대상이 없다.
- 그래서 200이 나와도, `COMPLETED`가 나와도 "답이 맞다"는 결론은 나오지 않는다.
- `/health`가 200이라고 LLM이나 DB가 정상이라는 뜻도 아니다. 외부 의존성을 검사하지 않기 때문이다.

## 2. 요청별로 어떤 응답이 나오나

![요청별로 어떤 응답이 나오나](1202d-%EC%9A%94%EC%B2%AD%EB%B3%84-%EC%9D%91%EB%8B%B5%EA%B3%BC-%ED%99%95%EC%9D%B8-%EC%97%AC%EB%B6%80.png)


| 요청 | HTTP | 응답 |
|---|---|---|
| `{"question":"12와 30의 합은?"}` | 200 | `COMPLETED`, `answer:"42"`, `source:"fixture:lesson14"` |
| 사전에 없는 질문 | 200 | `HOLD`, `answer:null`, `source:null` |
| 공백 질문, 질문 누락 | 422 | Pydantic 검증 오류 (처리 함수에 도달하기 전) |
| `GET /ask` | 405 | 이 경로는 POST만 정의됨 |
| 처리 함수 예외 (테스트에서만 주입) | 503 | 내부 예외 문자열은 노출하지 않음 |

- **200 + HOLD는 오류가 아니다.** 요청은 정상 처리됐고 준비된 답이 없을 뿐이다.
- **422는 서버 장애가 아니다.** 입력이 계약에 맞지 않은 것이다.
- 이 표 중 직접 화면으로 확인한 것은 정상 200, HOLD 200, 공백 질문 422뿐이다. 질문 누락 422, `GET /ask`의 405, 테스트에서 주입하는 503은 확인하지 못했다(7절).
- 503은 이 수업의 단순화다. 실제 서비스는 500과 503을 구분해야 한다.

## 3. answer "42"는 계산이 아니다

정상 응답의 `answer: "42"`를 보면 서버가 12와 30을 더한 것처럼 보이지만 그렇지 않다.

- `answer="42"`는 계산이나 검색 결과가 아니라, 정확히 같은 질문 문자열에 **미리 적어 둔 답**이다.
- `source="fixture:lesson14"`도 실제 문서 근거가 아니다.
- RAG도 LLM도 호출하지 않는다.
- 이번 강의의 `/ask`는 Fixture다. 실제 LLM이나 RAG를 연결하면 두 번째 층(업무 상태)과 세 번째 층(사실성)을 따로 확인할 방법이 필요하다.

## 4. Pydantic은 형식을 검사한다

![Pydantic은 형식을 검사한다](1202d-Pydantic-%ED%98%95%EC%8B%9D-%EA%B2%80%EC%82%AC.png)


질문에서 배운 내용이다.

- 클래스에 타입과 제약을 선언하면 입력을 자동으로 검사하고 변환하는 라이브러리다. 9강의 `validate_arguments()`를 선언형으로 만든 버전이라고 볼 수 있다.
- 기본은 값을 변환해서 받는 lax 모드라 `"12"`를 `12`로 받을 수 있다. 9강처럼 엄격하게 하려면 strict 설정이 필요하다.
- 검사하는 것은 **형식**이지 사실 여부가 아니다.
- FastAPI와 MCP SDK(`pip show mcp`의 `Requires`)가 내부에서 쓴다.
- 이번 `AskRequest`가 요청을, `AskResponse`가 `status`별 응답 계약(HOLD면 `answer`와 `source` 모두 null)을 검사한다.
- 글자 수 제한(200자)은 공백을 **자르기 전** 원본에 적용된다.

공백만 보낸 질문이 걸러지는 과정은 다음과 같다. 422의 `msg`에 붙는 `"Value error, "`는 Pydantic이 앞에 붙이는 말머리다. 공백 한 칸은 `min_length=1`을 통과하지만 `strip()` 뒤 비어서 `reject_blank`에서 걸렸다.

## 5. 준비와 실습 결과

직접 작성하는 강의였다. `agent_api.py`와 `tests/test_agent_api.py`(18개)를 만든다.

| 패키지 | 버전 | 비고 |
|---|---|---|
| fastapi | 0.165.0 | **이번에 새로 설치** (`pip check`: No broken requirements found) |
| pydantic | 2.14.3 | 10강에서 이미 설치됨 (v2 조건 충족) |
| uvicorn | 0.54.0 | 이미 설치됨 |
| httpx | 0.28.1 | 이미 설치됨 |

가상환경이 켜져 있는데 `fastapi`가 없다고 나온 것은 가상환경 문제가 아니라 이 환경에 설치한 적이 없어서였다.

| STEP | 출력으로 확인한 내용 | 판정 |
|---|---|---|
| 01~03 위치, 패키지, 신규 파일 확인 | `agent_api.py`, `test_agent_api.py`는 False(신규), `main.py`, `agent_workflow.py`는 True | PASS |
| 04 `agent_api.py` 작성 | `Test-Path` True | PASS |
| 05 문법, import | 종료 코드 0, `My AI Assistant - Lesson 14` | PASS |
| 06 Uvicorn 서버 | `Application startup complete.`, 요청 로그 `"GET /health HTTP/1.1" 200 OK` | PASS |
| 08 `GET /health` | PowerShell(`status ok / mode fixture`)과 Swagger(Code 200) 모두 확인 | PASS |
| 07 Swagger `/docs` | 브라우저에서 열림 (`GET /health`, `POST /ask`) | PASS |
| 09 `POST /ask` 정상 | Swagger: Code 200, `COMPLETED`, `"42"`, `fixture:lesson14`, `fixture` | PASS |
| 10 HOLD | Swagger: Code 200, `HOLD`, `answer: null`, `source: null` | PASS |
| 11 공백 질문 | Swagger: Code 422, `type: value_error`, `loc: [body, question]`, `msg: Value error, 질문을 입력해야 합니다.` | PASS |
| 11 `{}` (질문 누락) | 확인하지 못함 | 미확인 |
| 12 `GET /ask` 405 | 확인하지 못함 | 미확인 |
| 13 503 | 테스트 전용이라 테스트 실행 후 확인 | 미확인 |
| 14~15 `test_agent_api.py` 18개 | 아직 파일 생성과 실행 전 | 미확인 |
| 16 전체 회귀 | 확인하지 못함 | 미확인 |
| 17 브라우저 Network(F12) | 확인하지 못함 | 미확인 |
| 18 서버 종료, Git 상태 | 서버는 아직 실행 중, 종료 전 | 미확인 |
| 19~20 선택 | 실행하지 않음 | NOT_RUN |
| 실제 모델 API | 호출하지 않음 | NOT_RUN |

## 6. 서버 확인 방법과 증거 4종

![서버 확인 방법과 증거 4종](1202d-%EC%84%9C%EB%B2%84%EC%99%80-%EC%9A%94%EC%B2%AD-%EC%A6%9D%EA%B1%B0-4%EC%A2%85.png)


터미널 A에서 서버를 켜 두고, 터미널 B에서 요청을 보낸다. 본인이 켠 서버만 `Ctrl + C`로 종료한다.

증거는 네 종류를 따로 기록한다.

1. Swagger 표시
2. 실제 HTTP 요청
3. 서버 로그
4. TestClient 자동 테스트

이 중 오늘 실제로 확인한 것은 Swagger 표시, PowerShell의 실제 HTTP 요청(`GET /health`), 서버 로그다. TestClient 자동 테스트는 아직 파일을 만들기 전이라 확인하지 못했다.

출력에서 읽은 것은 다음과 같다.

- 서버 로그와 Swagger의 `Server response`가 서로 맞는다. 요청을 서버가 **실제로 받아서** 응답했다는 증거다.
- Swagger의 `Response body`에 보이는 값과 내가 붙인 해설을 구분한다. `"status": "HOLD"`는 화면 값이고, "준비된 답이 없어 보류"는 코드(`fixture_ask`)를 읽고 붙인 해설이다. API는 이유를 글로 알려 주지 않고 `status` 값만 준다.
- 422의 `msg`는 화면에 실제로 있는 글이다.

## 7. 확인하지 못한 것

- `{}` 입력의 422
- `GET /ask`의 405
- 테스트 18개
- 전체 회귀
- 브라우저 Network(F12)
- 서버 종료

위 여섯 가지는 모두 **미확인**이다. 서버는 글을 쓰는 시점에 종료하기 전이었다. 그리고 4강 `test_document_qa` 실패와 10강 stdio 테스트 ERROR는 11~14강 모두에서 같이 남아 있다.

## 8. 헷갈렸던 점

- **통신 성공, 응답 성공 ≠ 답이 맞음.** 200, `list` 출력, `[LLM_TOOL]` 모두 사실성을 보장하지 않는다.
- **화면에 보이는 값과 내가 붙인 해설을 구분한다.** `HOLD`는 화면 값이고 "보류 이유"는 내가 코드를 읽고 붙인 해설이다.
- **PowerShell 5.1에서는 한글 질문을 UTF-8 바이트로 보내야 한다.** 문자열을 그대로 보내면 깨져서 HOLD가 나온다. `Invoke-RestMethod`는 한글 답을 깨뜨려 보일 수 있으니 Swagger나 `UTF8.GetString`으로 확인한다.
- **`fastapi`가 없다는 오류는 가상환경 문제가 아니었다.** 이 환경에 설치한 적이 없어서였다.

## 9. 오늘 복습

1. HTTP 상태 코드, 업무 상태, 답의 사실성은 서로 다른 층이다. 200이라고 답이 맞는 것은 아니다.
2. 200 + `HOLD`는 오류가 아니고, 422는 서버 장애가 아니라 입력 계약 위반이다.
3. `answer: "42"`는 계산이 아니라 미리 적어 둔 답이다. 이번 `/ask`는 RAG도 LLM도 호출하지 않는 Fixture다.
4. Pydantic은 형식을 검사할 뿐 사실 여부를 검사하지 않는다.
5. 증거는 Swagger, 실제 HTTP 요청, 서버 로그, TestClient 네 종류를 따로 기록하고, 확인하지 못한 것은 미확인으로 남긴다.
