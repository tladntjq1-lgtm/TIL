# Agent 평가, 관측, 비용

- 학습일: 2026-12-02 (Lesson 13)
- 이전 글: [16. Agent의 State와 Memory](16-agent-state-and-memory.md)

## 오늘의 한 줄

**평가는 측정한 것만 말한다.** Fixture 점수는 실제 LLM 정확도가 아니고, 로컬 검사 시간은 모델 응답 시간이 아니며, 가상 비용은 청구액도 TCO도 아니다.

## 1. 핵심 개념

| 구분 | 이번에 측정한 것 | 측정하지 않은 것 |
|---|---|---|
| Evaluation | `actual.strip() == expected.strip()` + 출처 이름 존재 | 의미, 근거의 타당성 |
| Observability | `local_check_ms` (문자열 검사 코드의 시간) | 실제 LLM API 지연 |
| TCO | 가상 입력·출력 토큰 비용 | 실제 청구액, 서버·인력·운영비 |

- 판정 규칙 `pass = answer_ok and source_ok`는 이번 강의가 정한 학습용 AND 규칙이다. 실제 서비스에서는 근거가 없을 때 **보류하는 것이 올바른 동작**일 수 있다.
- 비용식은 `(입력 토큰 × $1 + 출력 토큰 × $3) / 1,000,000`이다 (가상 단가). 입력과 출력에 서로 다른 단가를 쓰는 이유는 실제 요금이 따로 매겨지기 때문이다.

## 2. 실습 결과

직접 작성하는 강의였다. `agent_evaluation.py`와 `tests/test_agent_evaluation.py`를 만들었고 표준 라이브러리만 썼다.

| STEP | 출력으로 확인한 내용 | 판정 |
|---|---|---|
| 04 파일, 05 문법 | `Test-Path` True, 문법 종료 코드 0 | PASS |
| 06 Baseline | notice, math PASS / join, missing FAIL, `passed=2/4; pass_rate=50%`, 종료 코드 0 | PASS |
| 07 Candidate | join이 PASS로 바뀜, `passed=3/4; pass_rate=75%`, missing은 FAIL 유지, 종료 코드 0 | PASS |
| 13~14 신규 테스트 | `Ran 13 tests`, `OK` | PASS |
| 09 JSON 출력 | 실행 출력을 확인하지 못함 | 미확인 |
| 15 전체 회귀 (예상 164개) | 확인하지 못함 | 미확인 |
| 16 Git 상태 | 확인하지 못함 | 미확인 |
| 17~20 선택 실습 | 실행하지 않음 | NOT_RUN |
| 실제 API | 호출하지 않음 | NOT_RUN |

## 3. 출력에서 읽은 것

- **종료 코드가 둘 다 0**이다. FAIL 케이스가 있어도 프로그램은 정상 종료한다. **평가 실패 ≠ 실행 실패**다. 11강에서 `missing`이 종료 코드 2였던 것과 대비된다.
- Baseline과 Candidate의 차이는 `join`의 답 문자열 1건뿐이다. 25%포인트 차이는 모델 개선의 증거가 아니고 샘플도 4건이다.
- `missing`은 `answer_ok=True`인데 FAIL이다. `source_ok=False`이기 때문이다.
- `simulated_cost_usd=0.000515`가 두 variant에서 같았다 (입력 110, 출력 135 토큰). 직접 계산해도 맞았다.
- `local_check_ms`는 0.201과 0.004로 달랐다. 실행마다 달라지는 값이라 성능 지표로 쓸 수 없다.

## 4. 헷갈렸던 점

- **`[FAIL]`이 보여도 종료 코드가 0일 수 있다.**
- **점수가 올랐다 ≠ 모델이 좋아졌다.** 샘플이 4건이고 바뀐 것은 문자열 1건이다. 9강 글에서 본 "개발 데이터 점수 vs 별도 데이터 점수"와 같은 이야기다. → [12. Tool Calling](12-tool-calling-allowlist-and-validation.md)의 7절
- **측정하지 않은 것을 말하지 않는다.** 로컬 시간을 응답 속도로, 가상 비용을 청구액으로 옮겨 적으면 안 된다.
