# [2026.12.02] Lesson 11 - Agent 워크플로우: 계획이 있다고 실행된 것은 아니다

어제 글에서는 Lesson 09(Tool Calling)와 Lesson 10(MCP)을 다뤘다. 모델이 도구 사용을 "요청"하면 Python이 검증하고 실행한다는 내용이었다. 오늘 Lesson 11은 그 도구들을 한 줄로 이어서 쓰는 방법이다. 9강에서 만든 `dispatch()`를 그대로 재사용해, 여러 단계를 계획하고 실행하고 검증하고 보고하는 흐름을 직접 돌려 봤다.

이번 실습의 원칙은 하나다. 터미널 출력으로 직접 확인한 항목만 PASS로 적는다. 못 본 것은 "미확인", 하지 않은 것은 "NOT_RUN"으로 적는다.

## 오늘의 한 줄 정리

**계획이 있다 ≠ 실행됐다.** Plan → Act → Check → Report 순서로 가고, 검증이 실패하면 HOLD로 멈추고 뒤 단계는 `[NOT_RUN]`으로 남긴다.

## 1. Plan, Act, Check, Report 네 단계

![Plan, Act, Check, Report 네 단계](1202a-Plan-Act-Check-Report-%EB%84%A4-%EB%8B%A8%EA%B3%84.png)


Agent 워크플로우는 네 단계로 나눈다. 이번 실습에서는 "공지를 조회한 뒤 계산한다"는 두 단계짜리 계획으로 돌려 봤다.

| 단계 | 질문 | 이번 실습 |
|---|---|---|
| Plan | 무엇을 어떤 순서로? | 공지 조회 → 계산 |
| Act | 어떤 허용된 도구를? | `find_notice`, `add_numbers` (9강 `dispatch()` 재사용) |
| Check | 실제로 성공했나? | 출처와 기한 문구, 계산 결과 |
| Report | 무엇이 확인됐나? | `COMPLETED` 또는 `HOLD` |

- Plan에서는 도구를 실행하지 않는다. 계획만 보여 준다.
- Act는 9강의 허용 목록 안에 있는 도구만 부른다.
- Check는 "실행했다"가 아니라 "성공했다"를 따로 확인하는 단계다.
- Report는 확인된 것과 확인되지 않은 것을 나눠서 알려 준다.

## 2. 상태값 다섯 개와 "근거가 있다 ≠ 기한이 확인됐다"

![상태값 다섯 개와 "근거가 있다 ≠ 기한이 확인됐다"](1202a-%EC%83%81%ED%83%9C%EA%B0%92-%EB%8B%A4%EC%84%AF-%EA%B0%9C%EC%9D%98-%EC%9D%98%EB%AF%B8.png)


보고에 쓰는 상태값은 다섯 개다.

| 상태 | 의미 |
|---|---|
| `PLAN_ONLY` | 계획만 표시, 도구 실행 없음 |
| `PASS` / `FAIL` | 해당 단계의 검증 결과 |
| `COMPLETED` | 모든 계획 단계가 검증 통과 |
| `HOLD` | 실패나 근거 부족으로 중단 |
| `NOT_RUN` | 실행하지 않음 |

몇 가지 규칙도 함께 정리했다.

- 검색 결과가 있어도 "과제 제출 기한" 뒤에 요일과 시각 패턴이 없으면 FAIL이다. **근거가 있다 ≠ 기한이 확인됐다.**
- `MAX_STEPS=3`으로 단계 수 상한을 둔다.
- Fixture의 계획은 사람이 정한 규칙이다. 모델이 제안한 계획은 자동으로 실행하지 않는다. `run --mode live`는 차단된다.
- `COMPLETED`는 이번에 정의한 기준을 만족했다는 뜻이지 운영 정확성의 보증이 아니다.

## 3. 실습 결과

![실습 결과](1202a-%EC%8B%9C%EB%82%98%EB%A6%AC%EC%98%A4%EB%B3%84-%EA%B2%B0%EA%B3%BC-%EB%B9%84%EA%B5%90.png)


준비 파일은 `agent_workflow.py`(신규), `tests/test_agent_workflow.py`와 `tests/test_live_response.py`(신규)이다. 그리고 **`main.py`와 `tests/test_main.py`는 구버전이라 교체**해야 했다. 이 부분은 4절에서 따로 정리한다.

| 항목 | 출력으로 확인한 내용 | 판정 |
|---|---|---|
| `plan --scenario combined` | `steps=2`, `check=deadline`, `[PLAN_ONLY]`, `model_api_calls=0` | PASS |
| `plan --scenario math` | `steps=1`, `[PLAN_ONLY]` | PASS |
| `run --scenario combined` | `found=True; source=lesson04_notice.md`, `sum=42`, `COMPLETED; completed=2/2`, 종료 코드 0 | PASS |
| `run --scenario math --a -5 --b 7` | `sum=2`, `completed=1/1`, 종료 코드 0 | PASS |
| `run --scenario missing` | 1단계 FAIL, `[NOT_RUN] step=2`, `HOLD; completed=1/2`, `[RESULT] sum=` 줄 없음, 종료 코드 2 | PASS |
| `run --mode live` | `설정 오류: Live 모드는 계획 제안만 허용...`, 종료 코드 2 (모델 호출 전 차단, 비용 없음) | PASS |
| Lesson 11 전용 테스트 | `Ran 20 tests`, `OK` | PASS |
| 공통 Live 응답 테스트 | `main.py` 교체 후 `Ran 6 tests`, `OK` | PASS |
| 전체 회귀 | 139개 실행, FAIL 1 + ERROR 1 (5절) | 부분 |
| 선택 C (Live 계획 제안) | 실행하지 않음 | NOT_RUN |

시나리오별로 눈여겨볼 점은 다음과 같다.

- `combined`는 2단계가 모두 통과해 `COMPLETED; completed=2/2`가 나오고 종료 코드는 0이다.
- `missing`은 1단계 검증이 FAIL이라 `HOLD`로 멈춘다. 2단계는 `[NOT_RUN] step=2`로 남고, 계산 결과인 `[RESULT] sum=` 줄도 나오지 않는다. 종료 코드는 2다.
- `live`는 모델을 부르기 전에 막힌다. 그래서 비용이 들지 않는다.

`completed=1/2`의 1은 실패한 검색을 포함해 실행 기록에 남은 단계 수다. 통과한 단계는 `status=PASS`로 센다.

## 4. 트러블슈팅: 공통 파일을 바꾸면 그 테스트도 맞춰야 한다

![트러블슈팅: 공통 파일을 바꾸면 그 테스트도 맞춰야 한다](1202a-%ED%8A%B8%EB%9F%AC%EB%B8%94%EC%8A%88%ED%8C%85-4%EB%8B%A8%EA%B3%84.png)


`test_live_response`를 돌리면서 오류를 네 번에 걸쳐 풀었다.

| 순서 | 증상 | 원인 | 해결 |
|---|---|---|---|
| 1 | `test_live_response`: `ImportError: cannot import name '_openai_output_limit' from 'main'` | 로컬 `main.py`가 구버전 | 튜터 저장소의 최신 `main.py`로 교체 (백업 후) |
| 2 | `Downloads` 경로에 파일 없음 | 다운로드 위치가 달랐음 | VS Code에서 직접 복사해 붙여넣기 |
| 3 | `test_main`: `ImportError: cannot import name 'parse_max_output_tokens' from 'main'` | **로컬 `tests/test_main.py`가 구버전** (새 `main.py`에는 그 함수가 없음) | 최신 `test_main.py`로 교체 |
| 4 | 교체 후 `test_live_response` 6개 `OK`, 전체 회귀 에러 목록에서 `test_main`이 사라짐 | | 해결 (`test_main`의 `ok` 줄을 직접 본 것은 아님) |

- 1번은 `main.py`가 구버전이라 생긴 오류이고, 3번은 새 `main.py`로 바꾼 뒤 이번에는 `tests/test_main.py`가 구버전이라 생긴 오류다. 공통 파일을 바꾸면 그 파일의 테스트도 같이 맞춰야 한다.
- 교체 확인은 `py_compile` 종료 코드 0과, `Select-String`으로 `_openai_output_limit`, `1024`, `OPENAI_DEBUG`가 들어 있는지 줄 번호로 봤다.
- 4번에서 `test_main`이 에러 목록에서 사라진 것은 확인했지만, `test_main`의 `ok` 줄을 직접 본 것은 아니다. 그래서 완전히 확인했다고 적지 않았다.

## 5. 미해결 항목 (전체 회귀 139개)

전체 회귀 139개 중 두 건은 해결하지 못했다. 숨기지 않고 그대로 남긴다.

| 구분 | 테스트 | 원인 |
|---|---|---|
| FAIL | 4강 `test_question_board_phrase_retrieves_section`: `'과제 제출' != '질문 응대'` | 9강부터 반복. `document_qa.py`와 `data/lesson04_notice.md`가 수정(`M`) 상태라 튜터 버전과 다를 가능성. **원인 미확인** |
| ERROR | 10강 `test_mcp_lesson10_stdio`: `ImportError: DLL load failed while importing win32api: 애플리케이션 제어 정책에서 이 파일을 차단했습니다.` | PC의 앱 제어 정책(환경 문제). 수동 MCP 통신은 PASS였다 |

- 4강 FAIL은 9강 글에서도 적었던 그 실패다. 수정 상태가 의심되지만 아직 원인을 확인하지 못했다. 확인 방법은 `git diff .\document_qa.py`, `git diff .\data\lesson04_notice.md`다.
- 10강 ERROR는 코드 문제가 아니라 PC의 앱 제어 정책이 DLL을 막은 환경 문제로 본다. 수동 MCP 통신은 PASS였다.

## 6. 헷갈렸던 점

- **`python.exe` 없이 `.py`를 실행**하면 PowerShell이 프로그램 이름으로 찾다가 실패한다. `python.exe .\파일.py`로 실행한다.
- **공통 파일(`main.py`)을 바꾸면 그 테스트(`test_main.py`)도 같이 맞춘다.**
- **종료 코드는 상황을 구분한다.** 검증 실패로 HOLD면 2, 정상 완료면 0이다.
- **출력이 잘려 있으면 PASS로 적을 수 없다.** `Ran N tests`와 `OK`가 보이는 줄을 확인한다.

## 7. 오늘 복습

1. 계획이 있다고 실행된 것이 아니다. Plan → Act → Check → Report로 가고, 검증이 실패하면 HOLD로 멈춰 뒤 단계는 `[NOT_RUN]`으로 남긴다.
2. 근거가 있다고 기한이 확인된 것이 아니다. 요일과 시각 패턴까지 확인해야 PASS다.
3. `COMPLETED`는 이번에 정의한 기준을 만족했다는 뜻일 뿐, 운영 정확성의 보증이 아니다.
4. 공통 파일을 바꾸면 그 테스트도 맞춘다. 직접 본 줄만 PASS로 적고, 해결하지 못한 실패(4강 FAIL, 10강 stdio ERROR)는 숨기지 않고 기록한다.
