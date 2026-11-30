# [Kant AX 과정] 1일차 - 개발 환경 세팅과 Git/GitHub 기본 흐름

오늘은 칸트 부트캠프 첫날이었다. 오리엔테이션을 하고, Git과 GitHub, VS Code, Python 설치처럼 **개발 초반에 꼭 필요한 설정**을 배웠다. 처음이라 버벅이는 부분도 있었지만 튜터님과 옆자리 분이 친절하게 알려주셔서 잘 따라갈 수 있었다.

## 오늘의 한 줄 정리

- **Git**은 파일의 변경 이력을 저장하는 도구, **GitHub**는 Git 저장소를 온라인에서 공유하고 협업할 수 있게 해 주는 서비스다.
- 튜터님이 엄청 중요하다고 하신 것은 **기본 작업 흐름**이다. `status → add → commit → push`.

## 1. 개발 환경 세팅 순서

![개발 환경 세팅 순서](day-01-setup-flow.png)


첫날에 한 작업을 순서대로 정리하면 아래 14단계다.

1. Slack 설치
2. Python 설치 (최신 버전, Windows용, **PATH 포함** 체크)
3. Git 설치
4. VS Code 설치
5. GitHub 계정 생성
6. 강사님 GitHub 저장소(repository) 접속 확인
7. 내 GitHub에 실습용 저장소 생성
8. `dev` 폴더를 만들고 `git clone`
9. `code .` 으로 VS Code 열기
10. VS Code 확장(extension) 설치: Python, Jupyter
11. 터미널에서 가상환경 생성: `python -m venv .venv`
12. 가상환경 실행: `.venv\Scripts\activate`
13. `requirements.txt` 파일을 만들고 수정한 뒤 commit / push
14. 원격 저장소(GitHub)에서 올라온 파일 확인

```bash
python -m venv .venv          # 가상환경 생성
.venv\Scripts\activate        # 가상환경 실행 (Windows)
```

## 2. Git 기본 작업 흐름

![Git 기본 작업 흐름](day-01-git-flow.png)


```text
파일 수정 → 스테이징 → 커밋 → GitHub에 업로드
git status → git add → git commit → git push
```

| 명령어 | 하는 일 |
|---|---|
| `git status` | 현재 **변경된 파일 확인** |
| `git add` | **다음 커밋에 포함할 파일 선택** (스테이징) |
| `git commit` | 변경 내용을 **하나의 기록으로 저장** |
| `git push` | 로컬 커밋을 **GitHub에 업로드** |

> 튜터님이 엄청 중요하다고 강조하신 내용이다. 하루에 한 번씩은 다시 보자.

## 3. Pull Request(PR)와 Issue

![Pull Request(PR)와 Issue](day-01-pr-issue.png)


혼자 `main`에서 작업하지 않고 **새 브랜치**(예: `feature/login`)에서 작업한 뒤, "제 코드 확인해 주세요."라고 **검토를 요청**하는 것이 **Pull Request(PR)** 다.

### Issue 연결

버그나 해야 할 일을 **Issue**로 만든다. 예: `#12 로그인 오류`

- PR 본문에 `Closes #12`라고 쓰면 **PR이 병합될 때 Issue도 자동으로 완료**된다.
- `Closes`, `Fixes`, `Resolves`는 모두 비슷한 의미다.

## 4. Label, Milestone, Project

![Label, Milestone, Project](day-01-label-milestone-project.png)


| 기능 | 역할 | 예시 |
|---|---|---|
| **Label** | 이슈와 PR의 **종류나 상태를 구분**하는 표시 | `bug`, `enhancement`, `documentation`, `high-priority` |
| **Milestone** | 여러 이슈와 PR을 **하나의 목표, 버전, 일정**으로 묶음. 작업의 목표와 완료 일정을 관리할 때 사용 | 버전 1.0 출시, 8월 프로젝트 완료, 중간고사 실습 |
| **Project** | 이슈와 PR의 **진행 상태를 표나 보드 형태**로 관리. 전체 작업의 진행 흐름을 확인할 때 사용 | 할 일 → 진행 중 → 검토 중 → 완료 |

**한 줄 기억법**: Label은 분류, Milestone은 목표와 일정, Project는 진행 상태 관리.

## 5. 상황별 Git 명령어: stash, cherry-pick, reflog

![상황별 Git 명령어: stash, cherry-pick, reflog](day-01-command-map.png)


### 작업 중에 급하게 다른 브랜치로 가야 할 때: `git stash`

아직 커밋하지 않은 변경 내용을 **임시로 보관**할 수 있다. 현재 수정 중인 내용을 보관하고 작업 폴더를 최근 커밋 상태로 되돌린다.

```bash
git stash          # 현재 수정 중인 내용을 임시 보관 (git stash push 와 같다)
git stash list     # 보관 목록 확인
git stash pop      # 가장 최근에 보관한 작업을 다시 적용 (목록에서는 삭제)
git stash apply    # 적용하되 보관 목록에는 그대로 남기기
git stash -u       # 추적되지 않은 새 파일까지 함께 보관
```

### 커밋 확인, 병합, 골라 담기

```bash
git log --oneline         # 커밋 목록 확인
git merge                 # 다른 브랜치의 변경 이력 전체를 합침
git cherry-pick <커밋ID>   # 특정 커밋만 골라서 적용
```

```text
예시) 1q2w3e4r 로그인 오류 수정
      z0x9c8v7 검색 기능 추가
→ 필요한 커밋의 식별값을 확인한 뒤 적용: git cherry-pick 1q2w3e4r
```

### 사라진 것처럼 보이는 커밋 찾기: `git reflog`

브랜치를 삭제하거나 `git reset --hard` 같은 명령을 잘못 실행하면 커밋이 **사라진 것처럼** 보일 수 있다. 하지만 Git은 브랜치와 HEAD가 이동한 기록을 **일정 기간 보관**하고 있다. 이 기록은 `git reflog`로 확인한다.

```text
a1b2c3d HEAD@{0}: reset: moving to HEAD~1
d4e5f6g HEAD@{1}: commit: 기능 개발 완료
```

복구하려는 커밋을 찾았다면 두 가지 방법이 있다.

```bash
git switch -c recovery-branch d4e5f6g   # 그 위치에서 새 브랜치 만들기
git cherry-pick d4e5f6g                 # 또는 기존 브랜치에서 그 커밋 가져오기
```

## 핵심 명령어 정리

| 명령어 | 의미 |
|---|---|
| `git stash` | 커밋하지 않은 현재 작업 임시 보관 |
| `git cherry-pick` | 다른 브랜치의 특정 커밋만 적용 |
| `git reflog` | HEAD와 브랜치의 과거 이동 기록 확인 (삭제되거나 이동한 커밋을 찾을 때) |
| `git merge` | 다른 브랜치의 변경 이력 전체를 합침 |
| `git reset` | 현재 브랜치를 이전 커밋 위치로 이동 |
| `git log` | 현재 브랜치의 커밋 이력 확인 |

## 최종 복습

- PR과 이슈를 특정 키워드(`Closes`, `Fixes`, `Resolves`)로 연결하면 병합 시 자동 처리가 가능하다.
- Label은 분류, Milestone은 목표와 일정, Project는 진행 상태 관리에 사용한다.
- 작업 중인 변경 내용은 `git stash`로 잠시 보관할 수 있다.
- 다른 브랜치의 특정 커밋만 `cherry-pick`으로 가져올 수 있다.
- 브랜치나 커밋이 사라진 것처럼 보여도 `reflog`의 HEAD 이동 기록에서 찾을 수 있다.

위 내용을 잘 숙지하고 계속 봐서, 이해한 뒤에 직접 쓸 수 있으면 좋겠다.
