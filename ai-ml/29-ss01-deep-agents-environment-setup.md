# SS01 Deep Agents 특강 STEP 00: 개발 환경 구축

- 학습일: 2026-12-14 (SS01 STEP 00, Deep Agents 프로젝트 개발 환경 구축)
- 이어지는 글: [22. Chapter 01 마무리 (개인 스키마, LangSmith)](22-advanced-rag-chapter01-personal-schema-live-and-deploy.md), [20. Advanced RAG 1일차 (기준선)](20-advanced-rag-day1-baseline-and-pdf-preparation.md)
- 최종 상태: **LIVE_PASS** (4대 PASS + LangSmith 연결 PASS)
- 비밀번호와 API 키는 이 글에 적지 않았다. 실제 값은 로컬 `starter-kit\.env`에만 있다.

## 오늘의 한 줄

**환경 구축은 "설치했다"가 아니라 "스크립트가 PASS를 낸다"로 끝난다.** 막힌 세 곳(엉뚱한 DB에 켜진 확장, 한글 로케일 때문에 실패한 DB 자동 생성, 지역이 다른 LangSmith 서버)은 모두 **지금 어디에 연결돼 있는지**를 확인하지 않아서 생겼다.

## 1. 한눈에 보기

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

4대 PASS = `SETUP`, `INIT-DB`, `CHECK-ENV`, `CHECK-ENV (Live)`.

## 2. STEP 03 도구 버전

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

## 3. STEP 04~05 Clone과 의존성 설치

- 튜터 저장소를 `C:\dev\ss01`로 clone했다. **`ss01` 폴더는 미리 만들지 않는다.** `git clone`이 직접 만들고, 폴더에 이미 파일이 있으면 실패한다.
- 실제 작업 폴더는 `C:\dev\ss01\special-sessions\01-deep-agents\starter-kit`이다. 주요 폴더는 `backend`, `frontend`, `scripts`, `checkpoints`, `data`, `docs`다.

```powershell
Set-ExecutionPolicy -Scope Process Bypass -Force   # 새 터미널마다 1회
.\scripts\setup.ps1
```

`setup.ps1`이 하는 일:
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
CREATE DATABASE ss01_student_offline;   -- init-db 오류 뒤 추가로 직접 생성 (7절)

-- ss01_student에서
CREATE EXTENSION IF NOT EXISTS vector;
SELECT current_database(), extname, extversion FROM pg_extension WHERE extname = 'vector';
-- ss01_student | vector | 0.8.7
```

- `.env`의 DB 주소는 `postgresql://postgres:<비밀번호>@127.0.0.1:5432/ss01_student` 형식이다.
- **비밀번호의 특수문자는 URL 인코딩한다:** `!`→`%21`, `@`→`%40`, `#`→`%23`, `$`→`%24`, `%`→`%25`, `&`→`%26`, `:`→`%3A`, `/`→`%2F`, `?`→`%3F`. 주소 안에서 `@`, `:`, `/`는 구분 기호로 쓰이기 때문이다.
- `SS01_PG_PASSWORD`는 Docker(옵션 B)용이라 그대로 뒀다.

```powershell
.\scripts\init-db.ps1
```

결과: `INIT-DB: PASS — DB ss01_student_offline (pgvector 0.8.7), 활성 청크 6개, 프로필 3명`

- **`init-db.ps1`은 DB를 2개 준비한다:** 메인 `ss01_student`(Live 색인용) + `ss01_student_offline`(오프라인 데모용).

## 5. STEP 07 `.env` 환경변수

| 항목 | 값 |
|---|---|
| `SS01_DATABASE_URL` | 4절 형식 |
| `OPENAI_API_KEY` | 본인 키 |
| `CHAT_MODEL` | 노트에 적힌 이름 `gpt-6-luna` |
| `OPENAI_EMBEDDING_MODEL` | `text-embedding-3-small` |
| `LANGSMITH_API_KEY` | 본인 키 |
| `LANGSMITH_TRACING` | `true` |
| `LANGSMITH_ENDPOINT` | `https://apac.api.smith.langchain.com` (7절) |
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

- 지금 LangSmith에 Trace가 거의 없어도 정상이다. 실제 에이전트 실행 기록은 본 강의(S1-6, S2-2)에서 쌓인다.
- 비용이 없는 검사를 먼저 하고, 그다음 실제 호출 검사를 한다. ([12. Tool Calling](12-tool-calling-allowlist-and-validation.md)의 Fixture → Live 순서와 같다.)

## 7. 트러블슈팅 (내가 겪은 문제)

| 증상 | 원인 | 해결 |
|---|---|---|
| `CREATE EXTENSION` 실행 시 "이미 있음, 건너뜀", 확인해 보니 `current_database()`가 `postgres` | DBeaver 에디터가 아직 `postgres` DB에 연결된 상태 (툴바 `public@postgres`) | 연결 → Edit Connection → PostgreSQL 탭 → "Show all databases" 체크 → `ss01_student` 우클릭 → SQL 편집기 → 새 SQL 스크립트(`Ctrl + ]`)에서 다시 실행 |
| `init-db.ps1` → `INIT-DB: FAIL — DB에 연결할 수 없습니다(OperationalError)` | 비밀번호 문제가 아니었다(메인 DB 단계는 성공). 두 번째 DB `ss01_student_offline`을 자동 생성하려다 실패. 한글 로케일(`Korean_Korea.949`) 때문에 스크립트가 "DB가 없음" 오류 메시지를 알아보지 못했다 | DBeaver에서 `CREATE DATABASE ss01_student_offline;` 직접 실행 → `init-db.ps1` 재실행 → PASS |
| LangSmith `403 Forbidden` | 계정이 **APAC 지역**인데 스크립트는 기본 미국 서버로 접속 | `.env`에 `LANGSMITH_ENDPOINT=https://apac.api.smith.langchain.com` 설정 |

- **탭 이름(`postgres 2`)은 연결 이름일 뿐이다.** 지금 어느 DB인지는 `SELECT current_database()`로 확인한다.
- **401과 403은 다르다.** 키가 아예 틀리면 401, 키는 맞는데 권한이나 지역이 안 맞으면 403이다.
- 오류 메시지가 "연결할 수 없다"여도 원인이 비밀번호라고 단정하지 않는다. 어느 단계까지 성공했는지부터 본다.

## 8. 기타

- 터미널에서 `!`로 시작하는 메시지를 입력하면 PowerShell 명령으로 실행된다.
- 새 PowerShell 창마다 `Set-ExecutionPolicy -Scope Process Bypass -Force`를 먼저 실행해야 스크립트가 실행된다.

## 9. 제출 요약

| 항목 | 값 |
|---|---|
| Python / Node.js / PostgreSQL / pgvector | 3.12.10 / v24.19.0 / 18.4 / 0.8.7 |
| DB 구성 방식 | Local |
| SETUP / INIT-DB / CHECK-ENV / CHECK-ENV Live / LangSmith | 모두 PASS |
| 최종 상태 | LIVE_PASS |

문제 발생 내용으로는 7절의 init-db 자동 생성 실패, LangSmith 403, PostgreSQL 18.4 사용(권장 15~17, pgvector 0.8.7 정상 동작 확인) 세 가지를 적어 냈다.

## 헷갈렸던 점

- **"이미 있음, 건너뜀"은 성공 메시지가 아니다.** 내가 생각한 DB가 아닌 곳에 이미 있다는 뜻일 수 있다.
- **같은 FAIL 메시지라도 원인은 다를 수 있다.** 이번 `OperationalError`는 비밀번호가 아니라 두 번째 DB가 없어서였다.
- **권장 버전 밖(PostgreSQL 18.4)이면 "조건부 PASS"로 적고,** 실제로 동작하는지(pgvector 0.8.7) 확인한 근거를 같이 남긴다.
