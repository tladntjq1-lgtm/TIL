# [Kant AX 과정] 2일차 - 패키지 설치, .env와 .gitignore, Git 스냅샷과 HEAD

오늘은 어제 만든 가상환경에 본격적으로 **패키지를 설치**하고, Git 관리와 Jupyter Notebook 실습까지 이어서 진행했다. 한 번에 다 이해되지는 않았지만, 오늘 한 작업과 아직 헷갈리는 부분을 나눠서 정리해 둔다.

## 오늘의 한 줄 정리

- 가상환경에서 **pip 최신화 → `requirements.txt`로 패키지 일괄 설치 → 설치 확인** 순서로 환경을 만든다.
- **`.env`는 내 컴퓨터에만**, **`.env.example`은 팀이 공유하는 샘플**이다. 둘의 차이는 `.gitignore`가 만든다.
- Git은 커밋할 때마다 그 순간의 전체 파일 상태를 **스냅샷**으로 저장한다.

## 1. 패키지 설치와 설치 확인

![패키지 설치와 설치 확인](2%EC%9D%BC%EC%B0%A8-%ED%99%98%EA%B2%BD%EC%A4%80%EB%B9%84-%EC%88%9C%EC%84%9C.png)


가상환경을 활성화한 상태에서 먼저 pip를 최신으로 올리고, `requirements.txt`에 정리된 패키지를 한 번에 설치했다.

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

`requirements.txt`는 이 프로젝트에 필요한 **패키지 목록**이다. 같은 목록으로 설치하면 팀원들도 같은 환경을 만들 수 있다.

설치가 끝나면 잘 설치됐는지 확인하는 코드를 실행했다.

```bash
python -c "import pandas, jupyter"
```

### 인터프리터 선택과 환경 확인

VS Code에서 인터프리터를 고를 때 `.venv`가 여러 개 보였다. 튜터님 안내대로 **경로 중에 `Scripts` 폴더 안에 있는 `.venv`** 를 골랐다.

```bash
python -c "import sys; print(sys.executable)"           # 지금 쓰고 있는 Python의 위치
python -c "import pandas; print(pandas.__version__)"    # 설치된 pandas 버전
```

팀원마다 pandas 버전이 다르면 오류가 날 수 있어서, 이렇게 **같은 Python과 같은 버전을 쓰고 있는지** 확인한다.

## 2. .gitignore: 커밋에 올리지 않을 파일 정하기

`.gitignore` 파일을 만들어서 **원본 소스가 커밋에 올라가지 않게 제외**했다. 튜터님 강의용 저장소의 내용을 그대로 복사해서 붙여 넣었다.

- `.gitignore`에 적힌 파일과 폴더는 Git이 추적하지 않는다. (예: `.venv/`, `.env` 같은 것)
- 어떤 파일을 넣고 뺄지는 아직 스스로 판단하기 어렵다. 먼저 따라 하고, 이유는 계속 확인하기로 했다.

## 3. 샘플 데이터 만들기와 Jupyter Notebook 실습

![샘플 데이터 만들기와 Jupyter Notebook 실습](2%EC%9D%BC%EC%B0%A8-%EC%83%98%ED%94%8C%EB%8D%B0%EC%9D%B4%ED%84%B0-%EB%85%B8%ED%8A%B8%EB%B6%81-%ED%9D%90%EB%A6%84.png)


`scripts` 폴더를 만들고 `generate_sample_data.py` 파일을 넣어 실행했다.

```bash
python scripts/generate_sample_data.py
```

- 실행하니 `data/raw` 폴더가 **자동으로 생기고**, 그 안에 **CSV 파일 4개**가 만들어졌다.
- Jupyter Notebook(`ch_01_data_analysis_intro.ipynb`)을 만들어 **마크다운 셀과 코드 셀을 번갈아** 써 봤다.
- `head()` 괄호 안에 숫자를 넣으면 원하는 개수만큼 앞부분 데이터를 볼 수 있다.

```python
products.head(5)   # 예시: 제품 데이터의 앞 5행 (괄호 안 숫자 = 볼 행의 개수)
orders.head(5)     # 오늘 과제: orders 데이터로 같은 방식으로 작성하기
```

> 스크립트 안에서 정확히 무엇을 하는지는 아직 코드를 열어보지 못했다. 다음에 읽어 볼 것이다.

## 4. .env와 .env.example

![.env와 .env.example](2%EC%9D%BC%EC%B0%A8-env%EC%99%80-gitignore.png)


오늘 가장 헷갈렸던 부분이다. 파일 이름이 비슷해서 구분이 안 됐다.

| 파일 | 역할 | Git |
|---|---|---|
| `.env.example` | **팀장이 공유하는 샘플** | **커밋된다** (GitHub에 올라간다) |
| `.env` | **내 컴퓨터에서만 쓰는 실제 값** | **올라가지 않는다** |

"왜 하나는 올라가고 하나는 안 올라가지?" 했는데, **`.gitignore`에 `.env`가 등록되어 있기 때문**이었다. 실제 값이 들어 있는 파일은 GitHub에 올리지 않는다는 규칙이다.

## 5. Git 스냅샷 모델과 세 영역

![Git 스냅샷 모델과 세 영역](2%EC%9D%BC%EC%B0%A8-git-%EC%84%B8%EC%98%81%EC%97%AD%EA%B3%BC-%EC%8A%A4%EB%83%85%EC%83%B7.png)


Git은 커밋할 때마다 **그 순간의 전체 프로젝트 파일 상태를 사진(스냅샷)처럼** 저장한다. 실습으로 새 저장소를 만들어 봤다.

```bash
mkdir git-basic-lab
cd git-basic-lab
git init
git branch -M main
```

`README.md` 파일을 만든 뒤 `git add` → `git commit`까지 해 봤다. 파일이 거치는 세 영역은 이렇다.

| 영역 | 의미 | 이동 명령어 |
|---|---|---|
| Working Directory | 내가 파일을 수정하는 작업 폴더 | |
| Staging Area | 다음 커밋에 포함할 파일을 올려 두는 곳 | `git add` |
| Repository | 커밋으로 저장된 기록 | `git commit` |

## 6. HEAD, 브랜치 포인터, 커밋 ID

![HEAD, 브랜치 포인터, 커밋 ID](2%EC%9D%BC%EC%B0%A8-HEAD%EC%99%80-%EB%B8%8C%EB%9E%9C%EC%B9%98.png)


| 용어 | 의미 |
|---|---|
| **커밋 ID** | 각 커밋을 구분하는 고유 해시값 |
| **HEAD** | 지금 내가 작업 중인 위치를 가리키는 포인터 |
| **브랜치 포인터** | 특정 커밋을 가리키는 이동 가능한 이름표 (예: `main`) |

```bash
git log --oneline --decorate --graph --all   # 커밋 그래프 보기
```

커밋이 쌓이면 `main`이 가장 최근 커밋을 가리키고, `HEAD`는 지금 작업 중인 브랜치(`main`)를 가리킨다.

## 7. 변경 내용을 골라서 커밋하기

![변경 내용을 골라서 커밋하기](2%EC%9D%BC%EC%B0%A8-%EC%BB%A4%EB%B0%8B-%EB%82%98%EB%88%84%EA%B8%B0.png)


`README.md`와 `analysis.py`를 동시에 수정한 다음, 파이썬 파일만 먼저 커밋하고 README는 따로 커밋했다.

```bash
git add analysis.py
git commit -m "refactor: improve project entry point"

git add README.md
git commit -m "docs: add learning topic"
```

> **하나의 커밋에는 하나의 작업 의도만 담는다.** 그래야 나중에 이력을 이해하고 관리하기 쉽다.

## 오늘의 핵심 명령어 정리

| 명령어 | 의미 |
|---|---|
| `python -m pip install -r requirements.txt` | 패키지 일괄 설치 |
| `git status` / `git add` / `git commit` | 기본 흐름 |
| `git log --oneline` | 커밋 이력 확인 |
| `git diff` | 변경 내용 비교 |
| `git ls-tree`, `git show --stat` | 특정 커밋 상세 확인 |

## 아직 헷갈려서 다시 볼 것

- `requirements.txt` 안에 실제로 무엇이 적혀 있는지 열어보기
- `.venv`가 여러 개 보이는 이유를 튜터님께 다시 여쭤보기
- `generate_sample_data.py`가 하는 일을 코드로 읽어 보기
- 스냅샷과 HEAD가 이동하는 개념을 그림으로 다시 정리하기
- "이 변경은 하나의 의도인가, 두 개인가"를 스스로 판단하는 연습
- 오늘 한 실습은 집에서 한 번 더 손으로 따라 치며 복습하기
