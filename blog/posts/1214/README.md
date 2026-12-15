# [2026.12.14] SS01 Deep Agents 환경 구축: 4대 PASS까지 막힌 곳 세 군데

SS01 Deep Agents 특강의 STEP 00은 Deep Agents 프로젝트의 개발 환경 구축이다. 튜터 저장소를 clone해 의존성을 설치하고, PostgreSQL + pgvector와 `.env`를 준비한 뒤 API 실제 호출과 LangSmith 연결까지 확인했다. 최종 상태는 **LIVE_PASS**(4대 PASS + LangSmith 연결 PASS)다. 가는 길에 세 군데서 막혔다. 이 글은 STEP 순서대로 정리하고, 막힌 세 곳은 7~9절에 따로 모았다. 비밀번호와 API 키는 이 글에 적지 않았다. 실제 값은 로컬 `starter-kit\.env`에만 있다.

## 오늘의 한 줄 정리

**환경 구축은 "설치했다"가 아니라 "스크립트가 PASS를 낸다"로 끝난다.** 막힌 세 곳(엉뚱한 DB에 켜진 확장, 한글 로케일 때문에 실패한 DB 자동 생성, 지역이 다른 LangSmith 서버)은 모두 **지금 어디에 연결돼 있는지**를 확인하지 않아서 생겼다.

## 1. 한눈에 보기: STEP 01~10과 4대 PASS

![한눈에 보기: STEP 01~10과 4대 PASS](1214-STEP%EB%B3%84-%ED%9D%90%EB%A6%84%EA%B3%BC-4%EB%8C%80-PASS.png)


| STEP | 내용 | 결과 |
|---|---|---|
| 01~02 | 프로젝트, 아키텍처 이해 (읽기) | - |
| 03 | 도구 버전 확인 | PASS |
| 04 | GitHub Clone (`C:\dev\ss01`) | PASS |
| 05 | 의존성 설치 (`setup.ps1`) | `SETUP: PASS` (141초) |
| 06 | PostgreSQL + pgvector + `init-db.ps1` | `INIT-DB: PASS` |
| 07 | `.env` 환경변수 설정 | 형식 확인 완료 |
| 08 | API 실제 호출 검증 | `CHECK-ENV: PASS`, `CHECK-ENV (Live): PASS` |
| 09 | LangSmith 연결 | PASS (개인 프로젝트) |
| 10 | 전체 통합 검증 | 4대 PASS 모두 확인 |

4대 PASS는 `SETUP`, `INIT-DB`, `CHECK-ENV`, `CHECK-ENV (Live)` 네 가지다. 막힌 세 곳 중 두 곳(엉뚱한 DB에 켜진 확장, init-db의 DB 자동 생성 실패)은 STEP 06에서, 나머지 한 곳(LangSmith 403)은 STEP 08~09의 LangSmith 연결 확인에서 나왔다.

## 2. STEP 03 도구 버전 확인

```powershell
$PSVersionTable.PSVersion
git --version
py -3.12 --version
python --version
node --version
npm --version
psql --version
```

| 도구 | 내 PC | 기준 | 판정 |
|---|---|---|---|
| PowerShell | 5.1 | 5.1 이상 | PASS |
| Git | 2.55.0 | 2.x | PASS |
| Python (`py -3.12`, `python`) | 3.12.10 | 3.12.x | PASS |
| Node.js | v24.19.0 | 22.13+ 또는 24 LTS | PASS |
| npm | 11.17.0 | Node 포함 | PASS |
| PostgreSQL | 18.4 | 15~17 권장 | 조건부 PASS (pgvector 0.8.7 정상 동작 확인) |
| Docker | 29.7.2 | 선택 | 설치됨 (옵션 B 대비) |

- 튜터님 PC는 기본 `python`이 3.14라서 `py -3.12`를 쓰라고 권장했다. 내 PC는 `python`도 3.12라 문제가 없었다.
- PostgreSQL은 권장 범위(15~17) 밖이라 그냥 PASS가 아니라 **조건부 PASS**로 적었다.

## 3. STEP 04~05 Clone과 의존성 설치

- 튜터 저장소를 `C:\dev\ss01`로 clone했다. **`ss01` 폴더는 미리 만들지 않는다.** `git clone`이 직접 만들고, 폴더에 이미 파일이 있으면 실패한다.
- 실제 작업 폴더는 `C:\dev\ss01\special-sessions\01-deep-agents\starter-kit`이다. 주요 폴더는 `backend`, `frontend`, `scripts`, `checkpoints`, `data`, `docs`다.

```powershell
Set-ExecutionPolicy -Scope Process Bypass -Force   # 새 터미널마다 1회
.\scripts\setup.ps1
```

`setup.ps1`이 하는 일은 다음 네 가지다.

1. Python 3.12 가상환경(`.venv`) 생성
2. 백엔드 패키지 설치 + `pip check` (처음 2~4분)
3. 프론트엔드 `npm ci`
4. `.env`가 없으면 `.env.example`을 복사해 만든다 (DB 비밀번호는 무작위로 채운다)

결과는 `SETUP: PASS (141초)`였다. VS Code의 "python.terminal.useEnvFile" 팝업은 Don't Show Again으로 닫았다. 스크립트가 `.env`를 직접 읽어서 필요 없다.

## 4. STEP 06 PostgreSQL + pgvector (옵션 A: 로컬, 포트 5432)

- 사전 확인: 서비스 `postgresql-x64-18` 실행 중, 포트 5432 열림, pgvector **0.8.7** 설치됨.
- DBeaver에서 점검 SQL(`current_database()`, `version()`, `SHOW lc_messages` → `Korean_Korea.949`)을 먼저 돌렸다.

```sql
CREATE DATABASE ss01_student;           -- 한 줄만 단독 실행
CREATE DATABASE ss01_student_offline;   -- init-db 오류 뒤 추가로 직접 생성 (8절)

-- ss01_student에서
CREATE EXTENSION IF NOT EXISTS vector;
SELECT current_database(), extname, extversion FROM pg_extension WHERE extname = 'vector';
-- ss01_student | vector | 0.8.7
```

- 처음에는 이 `CREATE EXTENSION`이 `ss01_student`가 아니라 `postgres` DB에서 실행됐다(7절).
- `.env`의 DB 주소는 `postgresql://postgres:<비밀번호>@127.0.0.1:5432/ss01_student` 형식이다.
- **비밀번호의 특수문자는 URL 인코딩한다:** `!`→`%21`, `@`→`%40`, `#`→`%23`, `$`→`%24`, `%`→`%25`, `&`→`%26`, `:`→`%3A`, `/`→`%2F`, `?`→`%3F`. 주소 안에서 `@`, `:`, `/`는 구분 기호로 쓰이기 때문이다.
- `SS01_PG_PASSWORD`는 Docker(옵션 B)용이라 그대로 뒀다.

```powershell
.\scripts\init-db.ps1
```

결과는 `INIT-DB: PASS — DB ss01_student_offline (pgvector 0.8.7), 활성 청크 6개, 프로필 3명`이었다.

- **`init-db.ps1`은 DB를 2개 준비한다:** 메인 `ss01_student`(Live 색인용) + `ss01_student_offline`(오프라인 데모용). 처음 실행은 이 두 번째 DB 때문에 FAIL이었다(8절).

## 5. STEP 07 `.env` 환경변수

| 항목 | 값 |
|---|---|
| `SS01_DATABASE_URL` | 4절 형식 |
| `OPENAI_API_KEY` | 본인 키 |
| `CHAT_MODEL` | 노트에 적힌 이름 `gpt-6-luna` |
| `OPENAI_EMBEDDING_MODEL` | `text-embedding-3-small` |
| `LANGSMITH_API_KEY` | 본인 키 |
| `LANGSMITH_TRACING` | `true` |
| `LANGSMITH_ENDPOINT` | `https://apac.api.smith.langchain.com` (9절) |
| `SS01_LANGSMITH_PROJECT` | 개인 프로젝트 이름 (주석 `# ` 제거) |

- `.env`는 `.gitignore`에 등록돼 있어 Git에 올라가지 않는다.
- **Windows 시스템/사용자 환경변수에 같은 이름이 있으면 `.env`보다 먼저 적용된다.** 겹치는 값이 없는 것을 확인했다.
- 키와 비밀번호는 채팅, 캡처, Slack에 절대 올리지 않는다.

## 6. STEP 08~09 API 실제 호출 검증

```powershell
.\scripts\check-env.ps1          # 비용 없음
.\scripts\check-env.ps1 -Live    # 실제 호출 (1원 미만)
```

```text
PASS  LLM 호출                 gpt-6-luna
PASS  Embedding 호출           dim 1536
PASS  LangSmith(선택)          (개인 프로젝트)
CHECK-ENV (Live): PASS
```

- 비용이 없는 검사를 먼저 하고, 그다음 실제 호출 검사를 한다. 앞서 Tool Calling을 정리할 때 본 Fixture → Live 순서와 같다.
- 지금 LangSmith에 Trace가 거의 없어도 정상이다. 실제 에이전트 실행 기록은 본 강의(S1-6, S2-2)에서 쌓인다.

## 7. 막힌 곳 ①: vector 확장이 postgres DB에 켜져 있었다

![막힌 곳 ①: vector 확장이 postgres DB에 켜져 있었다](1214-vector-%ED%99%95%EC%9E%A5%EC%9D%B4-postgres-DB%EC%97%90-%EC%BC%9C%EC%A7%84-%EB%AC%B8%EC%A0%9C.png)


STEP 06에서 `ss01_student`에 vector 확장을 켜려고 DBeaver에서 `CREATE EXTENSION`을 실행했을 때 생긴 일이다.

| 구분 | 내용 |
|---|---|
| 증상 | `CREATE EXTENSION` 실행 시 "이미 있음, 건너뜀". 확인해 보니 `current_database()`가 `postgres` |
| 원인 | DBeaver 에디터가 아직 `postgres` DB에 연결된 상태였다 (툴바 `public@postgres`) |
| 해결 | 연결 → Edit Connection → PostgreSQL 탭 → "Show all databases" 체크 → `ss01_student` 우클릭 → SQL 편집기 → 새 SQL 스크립트(`Ctrl + ]`)에서 다시 실행 |

- **탭 이름(`postgres 2`)은 연결 이름일 뿐이다.** 지금 어느 DB인지는 `SELECT current_database()`로 확인한다.
- `ss01_student`에서 다시 실행한 뒤의 확인 결과가 4절 SQL 마지막 줄의 `ss01_student | vector | 0.8.7`이다.

## 8. 막힌 곳 ②: init-db가 두 번째 DB를 자동 생성하지 못했다

![막힌 곳 ②: init-db가 두 번째 DB를 자동 생성하지 못했다](1214-init-db%EA%B0%80-%EC%A4%80%EB%B9%84%ED%95%98%EB%8A%94-DB-%EB%91%90-%EA%B0%9C%EC%99%80-%ED%95%9C%EA%B8%80-%EB%A1%9C%EC%BC%80%EC%9D%BC.png)


`init-db.ps1`을 처음 실행했을 때 FAIL이 나왔다. 메시지만 보면 비밀번호 문제 같았지만 아니었다.

| 구분 | 내용 |
|---|---|
| 증상 | `init-db.ps1` → `INIT-DB: FAIL — DB에 연결할 수 없습니다(OperationalError)` |
| 원인 | 비밀번호 문제가 아니었다(메인 DB 단계는 성공). 두 번째 DB `ss01_student_offline`을 자동 생성하려다 실패했다. 한글 로케일(`Korean_Korea.949`) 때문에 스크립트가 "DB가 없음" 오류 메시지를 알아보지 못했다 |
| 해결 | DBeaver에서 `CREATE DATABASE ss01_student_offline;` 직접 실행 → `init-db.ps1` 재실행 → PASS |

- `init-db.ps1`이 준비하는 DB는 메인 `ss01_student`(Live 색인용)와 `ss01_student_offline`(오프라인 데모용) 두 개다. 이번 FAIL은 이 중 두 번째 DB에서 났다.
- STEP 06 점검 SQL의 `SHOW lc_messages` 결과도 `Korean_Korea.949`였다.
- 오류 메시지가 "연결할 수 없다"여도 원인이 비밀번호라고 단정하지 않는다. **어느 단계까지 성공했는지부터 본다.**

## 9. 막힌 곳 ③: LangSmith 403, 계정은 APAC 지역이었다

![막힌 곳 ③: LangSmith 403, 계정은 APAC 지역이었다](1214-LangSmith-401%EA%B3%BC-403-APAC-%EC%97%94%EB%93%9C%ED%8F%AC%EC%9D%B8%ED%8A%B8.png)


| 구분 | 내용 |
|---|---|
| 증상 | LangSmith `403 Forbidden` |
| 원인 | 계정이 **APAC 지역**인데 스크립트는 기본 미국 서버로 접속했다 |
| 해결 | `.env`에 `LANGSMITH_ENDPOINT=https://apac.api.smith.langchain.com` 설정 |

- **401과 403은 다르다.** 키가 아예 틀리면 401, 키는 맞는데 권한이나 지역이 안 맞으면 403이다.
- 엔드포인트를 설정한 뒤에는 6절 결과처럼 LangSmith도 PASS였다.

## 10. 기타

- 터미널에서 `!`로 시작하는 메시지를 입력하면 PowerShell 명령으로 실행된다.
- 새 PowerShell 창마다 `Set-ExecutionPolicy -Scope Process Bypass -Force`를 먼저 실행해야 스크립트가 실행된다.

## 11. 제출 요약

| 항목 | 값 |
|---|---|
| Python / Node.js / PostgreSQL / pgvector | 3.12.10 / v24.19.0 / 18.4 / 0.8.7 |
| DB 구성 방식 | Local |
| SETUP / INIT-DB / CHECK-ENV / CHECK-ENV Live / LangSmith | 모두 PASS |
| 최종 상태 | LIVE_PASS |

문제 발생 내용으로는 init-db 자동 생성 실패(8절), LangSmith 403(9절), PostgreSQL 18.4 사용(권장 15~17, pgvector 0.8.7 정상 동작 확인) 세 가지를 적어 냈다.

## 12. 헷갈렸던 점

- **"이미 있음, 건너뜀"은 성공 메시지가 아니다.** 내가 생각한 DB가 아닌 곳에 이미 있다는 뜻일 수 있다.
- **같은 FAIL 메시지라도 원인은 다를 수 있다.** 이번 `OperationalError`는 비밀번호가 아니라 두 번째 DB가 없어서였다.
- **권장 버전 밖(PostgreSQL 18.4)이면 "조건부 PASS"로 적고,** 실제로 동작하는지(pgvector 0.8.7) 확인한 근거를 같이 남긴다.
