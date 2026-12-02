# [2026.12.02] Lesson 13 - Agent 평가와 비용: 측정한 것만 말한다

앞 글(Lesson 12)에서는 Agent의 State와 Memory를 다뤘다. 이번 Lesson 13은 그렇게 만든 Agent를 어떻게 평가하고, 무엇을 보고 비용을 따질지 직접 작성하고 돌려 본 실습이다. 점수와 시간과 비용이 나왔을 때, 그 숫자가 실제로 무엇을 잰 것인지를 구분하는 연습이 핵심이었다.

## 오늘의 한 줄 정리

**평가는 측정한 것만 말한다.** Fixture 점수는 실제 LLM 정확도가 아니고, 로컬 검사 시간은 모델 응답 시간이 아니며, 가상 비용은 청구액도 TCO도 아니다.

## 1. 측정한 것과 측정하지 않은 것

![측정한 것과 측정하지 않은 것](1202c-%EC%B8%A1%EC%A0%95%ED%95%9C-%EA%B2%83%EA%B3%BC-%EC%B8%A1%EC%A0%95%ED%95%98%EC%A7%80-%EC%95%8A%EC%9D%80-%EA%B2%83.png)


평가(Evaluation), 관측(Observability), 비용(TCO)을 각각 이번에 무엇으로 쟀는지 정리했다.

| 구분 | 이번에 측정한 것 | 측정하지 않은 것 |
|---|---|---|
| Evaluation | `actual.strip() == expected.strip()` + 출처 이름 존재 | 의미, 근거의 타당성 |
| Observability | `local_check_ms` (문자열 검사 코드의 시간) | 실제 LLM API 지연 |
| TCO | 가상 입력·출력 토큰 비용 | 실제 청구액, 서버·인력·운영비 |

- 판정 규칙 `pass = answer_ok and source_ok`는 이번 강의가 정한 **학습용 AND 규칙**이다. 실제 서비스에서는 근거가 없을 때 **보류하는 것이 올바른 동작**일 수 있다.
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

확인하지 못한 항목과 실행하지 않은 항목은 PASS로 바꾸지 않고 그대로 남겨 둔다. 이 글에서 "확인했다"고 말하는 것은 위 표에서 PASS인 것뿐이다.

## 3. Baseline과 Candidate 비교: 바뀐 것은 한 건

![Baseline과 Candidate 비교: 바뀐 것은 한 건](1202c-Baseline%EA%B3%BC-Candidate-%EC%BC%80%EC%9D%B4%EC%8A%A4%EB%B3%84-%EB%B9%84%EA%B5%90.png)


같은 4개 케이스를 Baseline과 Candidate로 각각 돌렸다. 결과는 케이스별로 이렇다.

| 케이스 | Baseline | Candidate |
|---|---|---|
| notice | PASS | PASS |
| math | PASS | PASS |
| join | FAIL | **PASS** |
| missing | FAIL | FAIL |
| 합계 | `passed=2/4; pass_rate=50%` | `passed=3/4; pass_rate=75%` |

- Baseline과 Candidate의 차이는 `join`의 답 문자열 **1건**뿐이다. 25%포인트 차이는 모델 개선의 증거가 아니고, 샘플도 4건이다.
- `missing`은 `answer_ok=True`인데 FAIL이다. `source_ok=False`이기 때문이다. 답 문자열은 맞았지만 출처 이름이 없어서 AND 규칙에서 탈락했다.

## 4. 가상 비용 계산과 local_check_ms

![가상 비용 계산과 local_check_ms](1202c-%EA%B0%80%EC%83%81-%EB%B9%84%EC%9A%A9-%EA%B3%84%EC%82%B0%EA%B3%BC-local_check_ms.png)


`simulated_cost_usd=0.000515`가 두 variant에서 같았다. 입력 110 토큰, 출력 135 토큰이다. 가상 단가를 식에 넣어 직접 계산해도 맞았다.

```text
(입력 110 × $1 + 출력 135 × $3) / 1,000,000
= (110 + 405) / 1,000,000
= 515 / 1,000,000
= 0.000515
```

반면 `local_check_ms`는 Baseline 0.201, Candidate 0.004로 달랐다. 이 값은 문자열을 검사하는 로컬 코드의 시간이고 실행할 때마다 달라진다. 그래서 **성능 지표로 쓸 수 없다.** 모델 응답 시간도 아니다.

- 비용: 가상 단가로 계산한 값이다. 청구액도 아니고 서버, 인력, 운영비를 포함한 TCO도 아니다.
- 시간: 실제 LLM API 지연을 재지 않았다. 실제 API는 호출하지 않았다 (NOT_RUN).

## 5. 평가 실패 ≠ 실행 실패

![평가 실패 ≠ 실행 실패](1202c-%ED%8F%89%EA%B0%80-%EC%8B%A4%ED%8C%A8%EC%99%80-%EC%8B%A4%ED%96%89-%EC%8B%A4%ED%8C%A8-%EA%B5%AC%EB%B6%84.png)


Baseline과 Candidate 모두 **종료 코드가 0**이다. FAIL 케이스가 있어도 프로그램은 정상 종료한다. 평가에서 FAIL이 나온 것과 프로그램이 실패한 것은 다른 일이다.

11강에서 `missing`이 종료 코드 2였던 것과 대비된다. 이번에는 `missing`이 FAIL이어도 종료 코드는 0이다.

## 6. 헷갈렸던 점

- **`[FAIL]`이 보여도 종료 코드가 0일 수 있다.** 종료 코드는 프로그램이 정상 종료했는지를 말하고, 케이스 판정과는 별개다.
- **점수가 올랐다 ≠ 모델이 좋아졌다.** 샘플이 4건이고 바뀐 것은 문자열 1건이다. 9강 글에서 본 "개발 데이터 점수 vs 별도 데이터 점수"와 같은 이야기다.
- **측정하지 않은 것을 말하지 않는다.** 로컬 시간을 응답 속도로, 가상 비용을 청구액으로 옮겨 적으면 안 된다.

## 7. 오늘 복습

1. Evaluation은 문자열 일치와 출처 이름 존재만 봤다. 의미나 근거의 타당성은 측정하지 않았다.
2. 50%에서 75%로 오른 것은 `join` 1건이 바뀐 결과다. 샘플 4건으로 모델 개선을 말할 수 없다.
3. 가상 비용 0.000515는 (110×1 + 135×3) / 1,000,000으로 맞게 계산됐지만, 청구액이나 TCO가 아니다.
4. `local_check_ms`는 실행마다 달라지는 로컬 시간이라 성능 지표가 아니다.
5. JSON 출력, 전체 회귀, Git 상태는 미확인이고, 선택 실습과 실제 API는 NOT_RUN이다. 확인하지 못한 것은 그대로 남긴다.
