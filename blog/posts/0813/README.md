# [2026.08.13] Python 기초 3 - 모듈과 가상환경, 딕셔너리, 파일 입출력, 예외 처리

오늘은 파이썬 기초의 세 번째 묶음이다. 남이 만든 코드를 가져다 쓰는 모듈과 가상환경, 이름으로 값을 찾는 딕셔너리, 파일을 읽고 쓰는 방법, 그리고 오류가 났을 때 프로그램이 죽지 않게 다루는 예외 처리까지 정리한다.

## 오늘의 한 줄 정리

- 모듈은 `.py` 파일이고, `import`로 가져온다. 외부 패키지는 `pip install`로 설치한다.
- 가상환경은 프로젝트마다 독립된 패키지 환경이다. 활성화되면 터미널 앞에 `(.venv)`가 뜬다.
- 딕셔너리는 순서가 아니라 **키(key)** 로 값을 찾고, 없는 키는 `get()`이나 `in`으로 안전하게 다룬다.
- 파일은 `with open()`으로 열면 블록이 끝날 때 자동으로 닫힌다.
- 예외는 `except`에 **이름을 적어서** 처리한다. 이름 없는 `except:`는 피한다.

## 1. 모듈과 import

![모듈과 import](0813-import-%EC%84%B8-%EA%B0%80%EC%A7%80-%EB%B0%A9%EC%8B%9D.png)


모듈은 파이썬 코드를 담은 `.py` 파일이다. `import`로 표준 라이브러리와 직접 만든 모듈을 불러올 수 있고, 관련 모듈을 패키지 폴더로 묶어 관리할 수 있다.

```python
import math                    # math 모듈 전체를 math라는 이름으로 사용
from math import sqrt          # math에서 sqrt만 가져와 바로 사용
import statistics as stats     # statistics를 stats라는 별칭으로 사용
```

- `import module`: 모듈 전체를 가져와 `모듈이름.함수이름()` 형태로 호출.
- `from module import name`: 모듈 내부의 특정 함수/클래스만 선택해서 가져오며, 모듈 이름 없이 함수 이름만으로 호출 가능.
- `import module as alias`: 별칭 부여.

표준 라이브러리(별도 설치 없이 기본 제공)와 외부 패키지(`pip install`로 설치)는 구분해야 한다.

## 2. 가상환경과 패키지 설치

프로젝트마다 독립된 패키지 환경을 만들기 위해 가상환경을 사용한다.

```powershell
python -m venv .venv                              # .venv 가상환경 생성
.venv\scripts\activate                            # 가상환경 활성화 (Windows)
# venv/bin/activate                                # 가상환경 활성화 (Mac)

Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned  # 최초 1회, 실행 권한 정책
```

터미널 앞에 초록색 `(.venv)`가 뜨면 가상환경이 정상 활성화된 상태다.

### 패키지 설치와 requirements.txt

```powershell
python -m pip install --upgrade pip           # pip 최신화
python -m pip install -r requirements.txt     # requirements.txt에 적힌 패키지 설치
pip freeze > requirements.txt                  # 현재 설치된 패키지를 기록
```

`requirements.txt`로 필요한 패키지와 버전을 기록해 두면, 팀원 간 환경을 동일하게 맞출 수 있다. 버전이 다르면 오류가 날 수 있으므로 아래처럼 확인하는 습관이 필요하다.

```powershell
python -c "import sys; print(sys.executable)"       # 실행 중인 파이썬 경로 확인
python -c "import pandas; print(pandas.__version__)" # 라이브러리 버전 확인
```

### VS Code에서 인터프리터 선택

`Ctrl+Shift+P` → `Python: Select Interpreter` → 프로젝트의 `.venv` 선택. `.venv` 폴더가 여러 개 보일 수 있으므로 `Scripts` 폴더 안의 정확한 경로를 선택해야 한다.

## 3. ModuleNotFoundError 점검 순서

![ModuleNotFoundError 점검 순서](0813-%EA%B0%80%EC%83%81%ED%99%98%EA%B2%BD-%EC%88%9C%EC%84%9C%EC%99%80-%EB%AA%A8%EB%93%88-%EC%98%A4%EB%A5%98-%EC%A0%90%EA%B2%80.png)


모듈을 못 찾는다는 오류가 나면 다음 순서로 확인한다.

1. 파일 위치(경로)가 맞는지 확인
2. 현재 활성화된 파이썬 환경이 맞는지 확인 (베이스 환경으로 실행되고 있지는 않은지)
3. 해당 가상환경에 패키지가 실제로 설치되어 있는지 확인

> 가상환경이 없는데도 `python 00_01.py`가 실행되는 경우, 사실은 시스템의 베이스(전역) 환경으로 실행된 것이다. 프로젝트별로 격리되지 않으므로 좋은 습관이 아니다.

## 4. 딕셔너리: key와 value

![딕셔너리: key와 value](0813-%EB%94%95%EC%85%94%EB%84%88%EB%A6%AC-%ED%82%A4-%EC%A1%B0%ED%9A%8C%EC%99%80-%ED%91%9C-%EA%B5%AC%EC%A1%B0.png)


딕셔너리는 중괄호와 `키: 값` 형식으로 만든다. 리스트가 순서(인덱스)로 값을 찾는 것과 달리, 딕셔너리는 **키(key)** 로 값을 찾는다.

```python
student = {"name": "민수", "score": 85}
print(student["name"])   # 민수
```

- `key`는 데이터베이스의 **PK(주키)** 와 비슷한 역할로, 값을 식별하는 이름표다.
- key-value 구조를 쓰는 이유: 순서가 아니라 **의미 있는 이름**으로 값을 조회할 수 있어서다.

### 조회, 추가, 수정, 삭제

```python
student["age"] = 20        # 새 키 추가
student["score"] = 90      # 기존 키 값 수정

del student["age"]         # 삭제
student.pop("score")       # 삭제 (삭제된 값을 반환)
```

### 안전하게 조회하기: get(), in

없는 키를 그냥 `student["없는키"]`로 조회하면 `KeyError`가 발생한다. 안전하게 다루려면:

```python
student.get("height", "정보 없음")   # 키가 없으면 기본값 반환
"name" in student                    # 키 존재 여부 확인 (bool)
```

### keys(), values(), items()

```python
for key in student.keys():
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(key, value)
```

## 5. 리스트와 딕셔너리 조합, 중첩 딕셔너리

여러 건의 데이터를 표현할 때는 **리스트 안에 딕셔너리**를 담는 구조를 가장 많이 쓴다. 엑셀 시트처럼 한 행 = 딕셔너리 하나로 보면 된다.

```python
students = [
    {"name": "민수", "score": 85, "attendance": 92},
    {"name": "지영", "score": 72, "attendance": 95},
    {"name": "현우", "score": 91, "attendance": 78},
    {"name": "수빈", "score": 88, "attendance": 90},
]

selected_students = []
for student in students:
    name = student["name"]
    score = student["score"]
    attendance = student["attendance"]
    if score >= 80 and attendance >= 80:
        selected_students.append(student)

for student in selected_students:
    print(
        f"{student['name']}: "
        f"점수 {student['score']}점, "
        f"출석률 {student['attendance']}%"
    )
```

### 중첩 딕셔너리

바깥 키부터 한 단계씩 읽어 내려가면 헷갈리지 않는다.

```python
member = {
    "id": 1,
    "profile": {"email": "test@example.com", "unique": True},
}
print(member["profile"]["email"])
```

`email` 처럼 **UNIQUE 제약**이 필요한 값과, 학번처럼 **UNIQUE 또는 NOT NULL** 제약이 필요한 값을 구분해서 설계하는 감각은 이후 SQL 테이블 설계와도 이어진다.

## 6. 파일 열기와 모드: with open()

![파일 열기와 모드: with open()](0813-%ED%8C%8C%EC%9D%BC-%EC%97%B4%EA%B8%B0%EC%99%80-r-w-a-%EB%AA%A8%EB%93%9C.png)


```python
with open("memo.txt", "r", encoding="utf-8") as file:
    content = file.read()
```

- `"memo.txt"` → 파일 이름
- `"r"` → 읽기 모드
- `encoding="utf-8"` → 문자 인코딩

`with`를 쓰면 블록이 끝날 때 파일이 자동으로 닫히므로 안전하다.

### 모드: r / w / a

| 모드 | 의미 |
|---|---|
| `r` | 읽기 |
| `w` | 쓰기 (기존 내용을 덮어씀) |
| `a` | 추가 (append, 기존 내용 뒤에 이어 씀) |

```python
with open("result.txt", "w", encoding="utf-8") as file:
    file.write("파이썬 파일 쓰기 실습\n")
    file.write("두 번째 줄입니다.\n")

with open("result.txt", "a", encoding="utf-8") as file:
    file.write("새로운 내용을 추가합니다.\n")
```

### read(), readline(), 파일 반복

```python
# 전체 내용
with open("memo.txt", "r", encoding="utf-8") as file:
    content = file.read()

# 한 줄만
with open("memo.txt", "r", encoding="utf-8") as file:
    first_line = file.readline()

# 한 줄씩 반복 처리
with open("memo.txt", "r", encoding="utf-8") as file:
    for line in file:
        print(line.strip())  # 줄 끝의 \n 제거
```

## 7. 경로 다루기와 CSV 파일

### 경로 다루기: pathlib.Path

사람마다 파일을 저장해 두는 위치가 다르기 때문에, 실행 파일 기준으로 경로를 계산하는 `BASE_DIR` 패턴을 사용한다.

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]
file_path = BASE_DIR / "data" / "chapter16" / "memo.txt"
```

- `BASE_DIR`처럼 변수 이름을 대문자로 쓰는 것은 **상수처럼 취급**하겠다는 관례적 표시다.
- 파일이 없어도 코드는 작성할 수 있으며, 실행 시점에 `FileNotFoundError`로 확인하면 된다.

```python
file_path = Path("message.txt")
try:
    with open(file_path, "r", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("파일을 찾을 수 없습니다. 경로를 확인해 주세요.")
```

### CSV 파일

CSV는 쉼표로 구분된 텍스트 파일이다. `csv.reader`는 각 행을 리스트로, `csv.DictReader`는 각 행을 딕셔너리(헤더를 key로)로 돌려준다.

```python
import csv

with open("data.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        price = float(row["price"])  # CSV에서 읽은 값은 문자열이므로 형변환 필요

with open("output.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["name", "score"])
```

> CSV를 떠올리면 자연스럽게 **pandas의 DataFrame**을 떠올려야 한다. 표 형태 데이터를 다룰 때는 pandas가 훨씬 편리하다.

### 자주 만나는 예외

- `FileNotFoundError`: 파일 이름·경로 확인
- 인코딩 문제: `encoding="utf-8"` 명시로 대부분 해결
- `KeyError`: `DictReader`에서 없는 컬럼명 접근
- `ValueError`: 문자열을 숫자로 변환할 수 없을 때 (`int()`, `float()`)

## 8. 오류의 세 종류와 try - except - else - finally

![오류의 세 종류와 try - except - else - finally](0813-try-except-else-finally-%ED%9D%90%EB%A6%84.png)


오류는 크게 세 종류로 나눈다.

- **문법 오류(SyntaxError)**: 코드를 실행하기도 전에 걸러짐
- **실행 중 예외(Exception)**: 실행되다가 특정 조건에서 발생
- **논리 오류**: 오류는 안 나지만 결과가 잘못됨 (가장 찾기 어려움)

트레이스백(Traceback)의 **마지막 줄**에서 예외 이름과 설명을 먼저 확인하고, 파일명과 줄 번호를 따라 실제 오류 위치를 찾아간다.

```python
try:
    number = int(input("정수: "))
except ValueError:
    print("정수가 아닙니다.")
else:
    print(f"입력 성공: {number}")   # try에서 예외가 없었을 때만 실행
finally:
    print("입력 처리를 마쳤습니다.")  # 성공/실패 관계없이 항상 실행
```

| 키워드 | 실행 조건 |
|---|---|
| `try` | 예외가 발생할 수 있는 코드를 시도 |
| `except` | 지정한 예외가 발생했을 때 대응 |
| `else` | `try`에서 예외가 없었을 때 실행 |
| `finally` | 성공/실패와 관계없이 마지막에 항상 실행 |

## 9. 대표 예외 5가지와 올바른 입력 받기

| 예외 | 대표 상황 | 먼저 확인할 것 |
|---|---|---|
| `ValueError` | `int("abc")` | 값의 형식 |
| `ZeroDivisionError` | `10 / 0` | 나누는 값 |
| `FileNotFoundError` | 없는 파일 열기 | 파일 이름·경로 |
| `KeyError` | 없는 딕셔너리 키 | 키 이름·존재 여부 |
| `IndexError` | 범위를 벗어난 인덱스 | 리스트 길이·인덱스 |

### while + try로 올바른 입력을 받을 때까지 반복

```python
while True:  # break 조건이 없으면 무한히 돈다
    try:
        score = int(input("점수(0~100): "))
    except ValueError:
        print("숫자로 입력해 주세요.")
        continue

    if 0 <= score <= 100:
        break
    print("0부터 100 사이의 값을 입력해 주세요.")

print(f"입력된 점수: {score}")
```

## 10. 피해야 할 형태: 이름 없는 except

```python
# 나쁜 예
try:
    result = 100 / number
except:
    print("오류")
```

문제점:

- 어떤 오류가 발생했는지 알 수 없다.
- 예상하지 못한 개발 버그까지 조용히 숨겨버린다.
- 디버깅할 정보가 줄어든다.

```python
# 좋은 예
try:
    result = 100 / number
except ZeroDivisionError:
    print("0으로 나눌 수 없습니다.")
```

## 11. 계산기 예제로 보는 예외 테스트

```python
def calculate(a, b, operator):
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        return a / b
```

이 함수를 테스트할 때는 **정상 입력만으로는 예외 처리 품질을 확인할 수 없다.** 아래처럼 경계값과 비정상 입력을 같이 테스트해야 한다.

```
10, 2, /    → 정상 계산
10, 0, /    → ZeroDivisionError
abc, 2, +   → ValueError
10, 2, %    → 지원하지 않는 연산자
```

> 예외 처리와 "값의 범위를 검증하는 것"은 서로 다른 문제다. 예외 처리는 프로그램이 죽지 않게 막는 것이고, 범위 검증은 값 자체가 요구사항에 맞는지 확인하는 것이다.

## 정리와 복습

| 주제 | 기억할 것 |
|---|---|
| import | `import` / `from ... import` / `import ... as` 세 가지 방식 |
| 가상환경 | `python -m venv .venv` → activate → `(.venv)` 표시 확인 |
| `requirements.txt` | `pip install -r`로 설치, `pip freeze >`로 기록 |
| 딕셔너리 | 키로 조회, 없는 키는 `get()` / `in`, 표 데이터는 리스트 안에 딕셔너리 |
| 파일 | `with open(...)`, 모드 `r` / `w` / `a`, `encoding="utf-8"` 명시 |
| CSV | `DictReader`로 읽으면 행이 딕셔너리, 값은 문자열이라 형변환 필요 |
| 예외 | `try` / `except` / `else` / `finally`, 이름 없는 `except:` 금지 |
