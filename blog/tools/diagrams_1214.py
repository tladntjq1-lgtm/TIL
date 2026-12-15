"""2026.12.14 SS01 Deep Agents 환경 구축(STEP 03~10, 4대 PASS, 막힌 곳 세 군데) 블로그용 그림 4장을 만든다.

사용법: python diagrams_1214.py <출력 폴더>
그림 파일 이름은 한글로 짓는다. 그림 속 내용은 원본 TIL에 있는 것만 쓴다.
비밀번호, API 키, 개인 프로젝트 이름은 그림에 넣지 않는다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)

CODE_BG = "#0f172a"
CODE_INK = "#e5e7eb"


def step_flow(path):
    c = Board3(960, 488)
    c.text(480, 30, "STEP 03~10 흐름과 결과", 26, bold=True)
    c.text(480, 58, "최종 상태 LIVE_PASS: 4대 PASS + LangSmith 연결 PASS", 16, GREEN, bold=True)

    # (STEP, 내용, 결과, 칩 종류, 보충 한 줄)
    steps = [
        ("STEP 03", "도구 버전 확인", "PASS", "plain", "PostgreSQL 18.4: 조건부 PASS"),
        ("STEP 04", "GitHub Clone\n(튜터 저장소)", "PASS", "plain", None),
        ("STEP 05", "의존성 설치\n(setup.ps1)", "SETUP: PASS (141초)", "four", None),
        ("STEP 06", "PostgreSQL + pgvector\n+ init-db.ps1", "INIT-DB: PASS", "four", None),
        ("STEP 07", ".env 환경변수 설정", "형식 확인 완료", "plain", None),
        ("STEP 08", "API 실제 호출 검증", "CHECK-ENV: PASS\nCHECK-ENV (Live): PASS", "four", None),
        ("STEP 09", "LangSmith 연결", "PASS (개인 프로젝트)", "ls", None),
        ("STEP 10", "전체 통합 검증", "4대 PASS 모두 확인", "plain", None),
    ]
    chip_color = {"four": (GREEN_BG, GREEN), "ls": (BLUE_BG, BLUE), "plain": (GRAY_BG, GRAY)}
    w, gap, x0, h = 210, 24, 24, 126
    rows_y = [78, 240]
    for i, (step, label, result, kind, note) in enumerate(steps):
        row, col = divmod(i, 4)
        x, y = x0 + col * (w + gap), rows_y[row]
        c.box(x, y, w, h, "#ffffff", GRAY, radius=12, width=2)
        c.text(x + w / 2, y + 18, step, 15, BLUE, bold=True)
        two_result = "\n" in result
        if note:
            c.text(x + w / 2, y + 44, label, 17, INK, bold=True)
            c.text(x + w / 2, y + 68, note, 13, AMBER, bold=True)
        elif "\n" in label:
            c.text(x + w / 2, y + 52, label, 16, INK, bold=True)
        elif two_result:
            c.text(x + w / 2, y + 44, label, 17, INK, bold=True)
        else:
            c.text(x + w / 2, y + 50, label, 17, INK, bold=True)
        bg, line = chip_color[kind]
        if two_result:
            c.box(x + 12, y + 64, w - 24, 50, bg, line, radius=8, width=2)
            c.text(x + w / 2, y + 89, result, 14, INK, bold=True)
        else:
            c.box(x + 12, y + 84, w - 24, 30, bg, line, radius=8, width=2)
            c.text(x + w / 2, y + 99, result, 14, INK, bold=True)
        if col < 3:
            c.arrow(x + w + 3, y + h / 2, x + w + gap - 3, y + h / 2, INK, width=3, head=9)

    # STEP 06 → STEP 07 되돌아가는 연결선
    x_from = x0 + 3 * (w + gap) + w / 2
    x_to = x0 + w / 2
    y_mid = rows_y[0] + h + (rows_y[1] - rows_y[0] - h) / 2
    c.line(x_from, rows_y[0] + h + 2, x_from, y_mid, INK, 3)
    c.line(x_from, y_mid, x_to, y_mid, INK, 3)
    c.down_arrow(x_to, y_mid, rows_y[1] - 3, INK, width=3, head=10)

    # 범례
    ly = 386
    c.box(206, ly - 9, 18, 18, GREEN_BG, GREEN, radius=4, width=2)
    c.text(232, ly, "4대 PASS (SETUP, INIT-DB, CHECK-ENV, CHECK-ENV (Live))", 14, INK, anchor="lm")
    c.box(632, ly - 9, 18, 18, BLUE_BG, BLUE, radius=4, width=2)
    c.text(658, ly, "LangSmith 연결 PASS", 14, INK, anchor="lm")

    # 막힌 곳 세 군데
    c.box(24, 402, 912, 76, RED_BG, RED, radius=12)
    c.text(480, 420, "막힌 곳 세 군데", 16, RED, bold=True)
    issues = [
        "① 확장이 postgres DB에 (STEP 06)",
        "② init-db 두 번째 DB 자동 생성 (STEP 06)",
        "③ LangSmith 403 (STEP 08~09)",
    ]
    cw, cg = 288, 12
    cx0 = 24 + (912 - (3 * cw + 2 * cg)) / 2
    for i, s in enumerate(issues):
        x = cx0 + i * (cw + cg)
        c.box(x, 436, cw, 32, "#ffffff", RED, radius=8, width=2)
        c.text(x + cw / 2, 452, s, 14, INK, bold=True)
    c.save(path)


def dbeaver_wrong_db(path):
    c = Board3(960, 468)
    c.text(480, 30, "막힌 곳 ①: vector 확장이 postgres DB에 켜져 있었다", 24, bold=True)
    c.text(480, 60, "지금 어느 DB인지는 탭 이름이 아니라 SELECT current_database()로 확인한다", 16, RED, bold=True)

    # 왼쪽: DBeaver 편집기
    px, py, pw, ph = 24, 82, 440, 256
    c.box(px, py, pw, ph, "#ffffff", GRAY, radius=12, width=2)
    c.text(px + pw / 2, py + 20, "DBeaver SQL 편집기 (처음 상태)", 16, MUTED, bold=True)
    c.box(px + 20, py + 40, 150, 32, GRAY_BG, GRAY, radius=8, width=2)
    c.text(px + 95, py + 56, "postgres 2", 15, INK, bold=True)
    c.text(px + 184, py + 56, "탭 이름: 연결 이름일 뿐", 14, MUTED, bold=True, anchor="lm")
    c.box(px + 20, py + 82, 150, 32, RED_BG, RED, radius=8, width=2)
    c.text(px + 95, py + 98, "public@postgres", 15, INK, bold=True)
    c.text(px + 184, py + 98, "툴바: 실제로 연결된 DB", 14, RED, bold=True, anchor="lm")

    c.box(px + 20, py + 126, pw - 40, 34, CODE_BG, CODE_BG, radius=6, width=1)
    c.text(px + 34, py + 143, "CREATE EXTENSION IF NOT EXISTS vector;", 14, CODE_INK, anchor="lm")
    c.text(px + 34, py + 176, "→ \"이미 있음, 건너뜀\"", 15, AMBER, bold=True, anchor="lm")
    c.box(px + 20, py + 196, 250, 34, CODE_BG, CODE_BG, radius=6, width=1)
    c.text(px + 34, py + 213, "SELECT current_database();", 14, CODE_INK, anchor="lm")
    c.text(px + 284, py + 213, "→ postgres", 15, RED, bold=True, anchor="lm")

    # 오른쪽: DB 두 개
    dx, dw = 572, 364
    c.box(dx, 92, dw, 104, RED_BG, RED, radius=12)
    c.text(dx + dw / 2, 116, "postgres DB", 20, INK, bold=True)
    c.text(dx + dw / 2, 160, "에디터가 실제로 연결된 곳\nvector가 이미 있어서 건너뜀", 15, INK)
    c.box(dx, 222, dw, 104, GREEN_BG, GREEN, radius=12)
    c.text(dx + dw / 2, 246, "ss01_student DB", 20, INK, bold=True)
    c.text(dx + dw / 2, 290, "확장을 켜려던 곳\n다시 실행 후: ss01_student | vector | 0.8.7", 15, INK)

    ax0, ax1 = px + pw + 8, dx - 8
    c.arrow(ax0, 150, ax1, 150, RED, width=3, head=10)
    c.text((ax0 + ax1) / 2, 132, "실제 실행", 14, RED, bold=True)
    c.dashed(ax0, 274, ax1 - 12, 274, GRAY, width=3)
    c.arrow(ax1 - 14, 274, ax1, 274, GRAY, width=3, head=10)
    c.text((ax0 + ax1) / 2, 256, "생각한 곳", 14, MUTED, bold=True)

    # 아래: 해결
    c.box(24, 356, 912, 98, AMBER_BG, AMBER, radius=12)
    c.text(480, 376, "해결: ss01_student에서 새 SQL 스크립트를 열고 다시 실행", 17, INK, bold=True)
    c.text(480, 404, "연결 → Edit Connection → PostgreSQL 탭 → \"Show all databases\" 체크 → ss01_student 우클릭", 15, INK)
    c.text(480, 430, "→ SQL 편집기 → 새 SQL 스크립트(Ctrl + ])에서 다시 실행", 15, INK)
    c.save(path)


def initdb_two_dbs(path):
    c = Board3(960, 482)
    c.text(480, 30, "막힌 곳 ②: init-db.ps1은 DB를 두 개 준비한다", 24, bold=True)
    c.text(480, 60, "FAIL 메시지는 \"연결할 수 없다\"였지만 원인은 비밀번호가 아니었다", 16, RED, bold=True)

    # 1단: 스크립트와 DB 두 개
    c.box(24, 96, 180, 104, GRAY_BG, GRAY, radius=12)
    c.text(114, 134, "init-db.ps1", 19, INK, bold=True)
    c.text(114, 164, "DB 2개 준비", 15, INK)
    rows = [
        (82, "ss01_student", "메인, Live 색인용", "메인 DB 단계: 성공", GREEN, GREEN_BG),
        (154, "ss01_student_offline", "오프라인 데모용", "자동 생성 실패", RED, RED_BG),
    ]
    c.line(208, 148, 232, 148, INK, 3)
    c.line(232, 112, 232, 184, INK, 3)
    for y, name, role, res, col, bg in rows:
        c.arrow(232, y + 30, 256, y + 30, INK, width=3, head=9)
        c.box(260, y, 400, 60, BLUE_BG, BLUE, radius=10)
        c.text(280, y + 20, name, 18, INK, bold=True, anchor="lm")
        c.text(280, y + 44, role, 14, MUTED, bold=True, anchor="lm")
        c.arrow(664, y + 30, 690, y + 30, INK, width=3, head=9)
        c.box(694, y + 10, 242, 40, bg, col, radius=8)
        c.text(815, y + 30, res, 16, INK, bold=True)

    # 2단: 왜 실패했나
    c.text(24, 242, "왜 실패했나", 16, MUTED, bold=True, anchor="lm")
    y2, h2 = 256, 84
    c.box(24, y2, 270, h2, AMBER_BG, AMBER, radius=12)
    c.text(159, y2 + 26, "한글 로케일", 17, INK, bold=True)
    c.text(159, y2 + 58, "Korean_Korea.949\n(SHOW lc_messages 결과)", 14, INK)
    c.arrow(298, y2 + h2 / 2, 326, y2 + h2 / 2, INK, width=3, head=9)
    c.box(330, y2, 300, h2, AMBER_BG, AMBER, radius=12)
    c.text(480, y2 + h2 / 2, "스크립트가 \"DB가 없음\"\n오류 메시지를 알아보지 못함", 16, INK, bold=True)
    c.arrow(634, y2 + h2 / 2, 662, y2 + h2 / 2, INK, width=3, head=9)
    c.box(666, y2, 270, h2, RED_BG, RED, radius=12)
    c.text(801, y2 + 24, "INIT-DB: FAIL", 18, RED, bold=True)
    c.text(801, y2 + 58, "DB에 연결할 수 없습니다\n(OperationalError)", 14, INK)

    # 3단: 해결
    c.text(24, 364, "해결", 16, MUTED, bold=True, anchor="lm")
    y3, h3 = 378, 60
    c.box(24, y3, 380, h3, BLUE_BG, BLUE, radius=12)
    c.text(214, y3 + 19, "DBeaver에서 직접 실행", 15, INK, bold=True)
    c.text(214, y3 + 42, "CREATE DATABASE ss01_student_offline;", 14, INK)
    c.arrow(408, y3 + h3 / 2, 436, y3 + h3 / 2, INK, width=3, head=9)
    c.box(440, y3, 210, h3, BLUE_BG, BLUE, radius=12)
    c.text(545, y3 + h3 / 2, "init-db.ps1 재실행", 16, INK, bold=True)
    c.arrow(654, y3 + h3 / 2, 682, y3 + h3 / 2, INK, width=3, head=9)
    c.box(686, y3, 250, h3, GREEN_BG, GREEN, radius=12)
    c.text(811, y3 + h3 / 2, "INIT-DB: PASS", 18, GREEN, bold=True)

    c.text(480, 462, "INIT-DB: PASS — DB ss01_student_offline (pgvector 0.8.7), 활성 청크 6개, 프로필 3명", 15, INK, bold=True)
    c.save(path)


def langsmith_403(path):
    c = Board3(960, 470)
    c.text(480, 30, "막힌 곳 ③: LangSmith 403, 계정은 APAC 지역이었다", 24, bold=True)
    c.text(480, 60, "401과 403은 다르다", 17, RED, bold=True)

    # 왼쪽: 401과 403
    c.box(24, 84, 290, 128, GRAY_BG, GRAY)
    c.text(169, 118, "401", 32, INK, bold=True)
    c.text(169, 170, "키가 아예 틀렸다", 16, INK)
    c.box(24, 226, 290, 128, RED_BG, RED)
    c.text(169, 260, "403", 32, RED, bold=True)
    c.text(300, 242, "이번 경우", 14, RED, bold=True, anchor="rm")
    c.text(169, 316, "키는 맞는데\n권한이나 지역이 안 맞는다", 16, INK)

    # 오른쪽 위: 처음
    rx = 346
    c.text(rx, 96, "처음", 16, RED, bold=True, anchor="lm")
    c.box(rx, 112, 150, 56, "#ffffff", GRAY, radius=10)
    c.text(rx + 75, 140, "스크립트", 17, INK, bold=True)
    c.arrow(rx + 154, 140, rx + 186, 140, INK, width=3, head=9)
    c.box(rx + 190, 112, 180, 56, "#ffffff", GRAY, radius=10)
    c.text(rx + 280, 140, "기본 미국 서버", 17, INK, bold=True)
    c.arrow(rx + 374, 140, rx + 402, 140, INK, width=3, head=9)
    c.box(rx + 406, 116, 184, 48, RED_BG, RED, radius=8)
    c.text(rx + 498, 140, "403 Forbidden", 17, RED, bold=True)
    c.text(rx + 295, 192, "계정은 APAC 지역인데 기본 미국 서버로 접속했다", 15, RED, bold=True)

    # 오른쪽 아래: 고친 뒤
    c.text(rx, 228, "고친 뒤: .env에 엔드포인트 설정", 16, GREEN, bold=True, anchor="lm")
    c.box(rx, 242, 590, 38, CODE_BG, CODE_BG, radius=8, width=1)
    c.text(rx + 16, 261, "LANGSMITH_ENDPOINT=https://apac.api.smith.langchain.com", 15, CODE_INK, anchor="lm")
    c.box(rx, 296, 150, 56, "#ffffff", GRAY, radius=10)
    c.text(rx + 75, 324, "스크립트", 17, INK, bold=True)
    c.arrow(rx + 154, 324, rx + 186, 324, INK, width=3, head=9)
    c.box(rx + 190, 296, 180, 56, "#ffffff", GRAY, radius=10)
    c.text(rx + 280, 324, "APAC 서버", 17, INK, bold=True)
    c.arrow(rx + 374, 324, rx + 402, 324, INK, width=3, head=9)
    c.box(rx + 406, 300, 184, 48, GREEN_BG, GREEN, radius=8)
    c.text(rx + 498, 324, "PASS", 17, GREEN, bold=True)

    # 아래: Trace
    c.box(24, 376, 912, 80, AMBER_BG, AMBER, radius=12)
    c.text(480, 400, "LangSmith에 Trace가 거의 없어도 정상이다", 17, INK, bold=True)
    c.text(480, 430, "실제 에이전트 실행 기록은 본 강의(S1-6, S2-2)에서 쌓인다", 15, INK)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    step_flow(out / "1214-STEP별-흐름과-4대-PASS.png")
    dbeaver_wrong_db(out / "1214-vector-확장이-postgres-DB에-켜진-문제.png")
    initdb_two_dbs(out / "1214-init-db가-준비하는-DB-두-개와-한글-로케일.png")
    langsmith_403(out / "1214-LangSmith-401과-403-APAC-엔드포인트.png")
    print("saved to", out)
