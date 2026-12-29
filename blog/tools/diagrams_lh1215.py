"""LH 청년 임대 공고 알림 비서 12/15 블로그용 그림 4장.

사용법: python diagrams_lh1215.py <출력 폴더>
수치와 내용은 프로젝트 문서(improvement-plan, decisions, 12/15 정리)에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def pipeline(path):
    c = Board3(960, 470)
    c.text(480, 28, "하루 만에 이은 흐름: 공고 PDF에서 승인과 일정 파일까지", 26, bold=True)
    c.text(480, 58, "처음에는 수기 정리 1건으로 끝까지 돌리고, 한 칸씩 자동으로 바꿨다", 16, MUTED, bold=True)

    row1 = [
        ("LH API", "공고와 첨부 PDF·엑셀", BLUE_BG, BLUE),
        ("청크 저장", "PDF를 쪽 단위로\n청크 → pgvector", BLUE_BG, BLUE),
        ("검색", "섹션 필터 + 벡터\n원문 문장에 쪽수 인용", BLUE_BG, BLUE),
        ("판정", "숫자 비교는 코드\nACTION·SILENT·HOLD", GREEN_BG, GREEN),
    ]
    w, gap, x0, y, h = 210, 24, 24, 92, 118
    for i, (t, d, bg, line) in enumerate(row1):
        x = x0 + i * (w + gap)
        c.box(x, y, w, h, bg, line, radius=12, width=2)
        c.text(x + w / 2, y + 26, t, 19, INK, bold=True)
        for j, ln in enumerate(d.split("\n")):
            c.text(x + w / 2, y + 62 + 24 * j, ln, 15, INK)
        if i < 3:
            c.arrow(x + w + 2, y + h / 2, x + w + gap - 2, y + h / 2, INK, width=3, head=8)

    c.text(480, 240, "ACTION이면 사람에게 묻고 멈춘다", 18, INK, bold=True)
    row2 = [
        ("interrupt", "그래프 멈춤\n상태를 DB에 저장", AMBER_BG, AMBER),
        ("승인 / 거절", "같은 thread_id로\nresume", AMBER_BG, AMBER),
        ("일정 파일", "승인하면 .ics\n발송함에 1건", GREEN_BG, GREEN),
    ]
    w2, gap2, x2 = 280, 36, 40
    for i, (t, d, bg, line) in enumerate(row2):
        x = x2 + i * (w2 + gap2)
        c.box(x, 262, w2, 100, bg, line, radius=12, width=2)
        c.text(x + w2 / 2, 288, t, 18, INK, bold=True)
        for j, ln in enumerate(d.split("\n")):
            c.text(x + w2 / 2, 320 + 22 * j, ln, 15, INK)
        if i < 2:
            c.arrow(x + w2 + 2, 312, x + w2 + gap2 - 2, 312, INK, width=3, head=8)

    c.box(24, 384, 912, 70, "#ffffff", GRAY, radius=10, width=2)
    c.text(480, 406, "같은 날 함께 붙인 것", 15, MUTED, bold=True)
    c.text(480, 432, "중복은 content_hash로 판별(S02)  ·  근거 부족은 섹션 제한을 풀어 다시 찾고 HOLD(S04)  ·  게스트 ID로 사용자 분리", 14, INK, bold=True)
    c.save(path)


def checkpoint(path):
    c = Board3(960, 440)
    c.text(480, 28, "승인 대기는 메모리가 아니라 DB에 저장한다", 26, bold=True)
    c.text(480, 58, "체크포인터를 메모리 → SQLite → Postgres로 바꾸며 재시작에 강해졌다", 16, MUTED, bold=True)

    cols = [
        (24, "메모리", "서버가 재시작되면\n승인 대기가 사라진다", RED_BG, RED, "X"),
        (340, "SQLite 파일", "재시작 시험을 통과\n연결을 닫고 그래프를 새로 만들어도\n승인하면 발송함 1건", AMBER_BG, AMBER, "시험용"),
        (656, "Postgres (배포)", "여러 사용자와 재시작에 강함\nprepare_threshold=None\n쉬던 연결은 꺼낼 때 확인", GREEN_BG, GREEN, "배포용"),
    ]
    for x, t, d, bg, line, tag in cols:
        c.box(x, 84, 280, 170, bg, line, radius=12, width=2)
        c.text(x + 140, 112, t, 19, INK, bold=True)
        for j, ln in enumerate(d.split("\n")):
            c.text(x + 140, 154 + 24 * j, ln, 14, INK)
    c.arrow(306, 170, 338, 170, INK, width=3, head=8)
    c.arrow(622, 170, 654, 170, INK, width=3, head=8)

    c.box(24, 278, 912, 144, "#ffffff", GRAY, radius=12, width=2)
    c.text(480, 304, "로그인 없이 사용자 나누기: 체크포인트의 열쇠에 누구를 넣는다", 18, INK, bold=True)
    c.box(60, 326, 380, 40, BLUE_BG, BLUE, radius=8, width=2)
    c.text(250, 346, "사용자 ID = 게스트ID ~ 프로필", 16, INK, bold=True)
    c.box(520, 326, 380, 40, BLUE_BG, BLUE, radius=8, width=2)
    c.text(710, 346, "스레드 ID = 사용자 ID : 공고번호", 16, INK, bold=True)
    c.text(480, 392, "남의 스레드는 403, 형식이 이상한 ID는 400  ·  헤더가 없으면 예전처럼 동작해 기존 시험이 안 깨진다", 14, MUTED, bold=True)
    c.save(path)


def search_exp(path):
    c = Board3(960, 470)
    c.text(480, 28, "검색 실험 1: 섹션 필터가 가장 싸고 크게 올렸다", 26, bold=True)
    c.text(480, 58, "같은 질문 49개로 정답 쪽이 상위 3개에 들어오는 비율(Hit@3) 비교", 16, MUTED, bold=True)

    rows = [
        ("기준선: vector만", 0.714, "35/49", "4.04초 · 461토큰", GRAY_BG, GRAY),
        ("+ hybrid", 0.816, "40/49", "3.87초 · 463토큰", BLUE_BG, BLUE),
        ("hybrid + 섹션 필터", 0.959, "47/49", "3.87초 · 444토큰", GREEN_BG, GREEN),
        ("hybrid + rerank", 0.918, "45/49", "17.18초 · 26,328토큰", AMBER_BG, AMBER),
        ("hybrid + rerank + 필터", 0.980, "48/49", "15.58초 · 20,296토큰", AMBER_BG, AMBER),
    ]
    c.text(24, 92, "방법", 14, MUTED, bold=True, anchor="lm")
    c.text(330, 92, "Hit@3", 14, MUTED, bold=True, anchor="lm")
    c.text(780, 92, "응답시간 · 토큰", 14, MUTED, bold=True, anchor="lm")
    x0, scale = 330, 330
    y0, step = 120, 62
    for i, (name, v, frac, cost, bg, line) in enumerate(rows):
        y = y0 + i * step
        c.text(24, y + 20, name, 16, INK, bold=True, anchor="lm")
        c.box(x0, y + 4, v * scale, 32, bg, line, radius=6, width=2)
        c.text(x0 + v * scale + 10, y + 20, f"{v:.3f} ({frac})", 15, INK, bold=True, anchor="lm")
        c.text(780, y + 20, cost, 14, RED if "rerank" in name else INK, bold=("rerank" in name), anchor="lm")
    c.box(24, 438, 912, 28, "#ffffff", GRAY, radius=8, width=2)
    c.text(480, 452, "rerank는 필터 켠 상태에서 정답 1개를 더 얻는 대신 응답시간 약 4배, 토큰 약 45배", 14, INK, bold=True)
    c.save(path)


def deploy(path):
    c = Board3(960, 470)
    c.text(480, 28, "배포는 재 보고 정했다: 무료 후보에서 Lightsail Nano까지", 26, bold=True)
    c.text(480, 58, "컨테이너 1개가 화면(React 빌드)과 API(FastAPI)를 함께 내보낸다", 16, MUTED, bold=True)

    c.box(24, 84, 290, 128, RED_BG, RED, radius=12, width=2)
    c.text(169, 108, "Hugging Face Space", 18, INK, bold=True)
    c.text(169, 142, "무료로 알았지만", 15, INK)
    c.text(169, 166, "Docker Space가 유료로 바뀜", 15, INK)
    c.text(169, 192, "취소", 15, RED, bold=True)
    c.arrow(316, 148, 356, 148, INK, width=3, head=8)

    c.box(360, 84, 576, 128, GREEN_BG, GREEN, radius=12, width=2)
    c.text(648, 108, "AWS Lightsail 컨테이너 (시드니) + Neon (시드니)", 18, INK, bold=True)
    c.text(648, 142, "HTTPS 주소와 상태 확인을 기본 제공", 15, INK)
    c.text(648, 166, "무료 계정은 시드니만 가능 → DB도 시드니에 새로 만들어 가깝게", 15, INK)
    c.text(648, 192, "이미지는 GitHub Actions에서 빌드해 올림", 15, INK)

    c.text(480, 244, "Nano(512MB)로 충분한지 돈을 쓰기 전에 로컬에서 같은 제한으로 측정", 19, INK, bold=True)
    c.box(24, 266, 912, 100, "#ffffff", GRAY, radius=12, width=2)
    c.text(120, 290, "측정 방법", 14, MUTED, bold=True)
    c.text(480, 290, "docker run --memory 512m  ·  판정 3번 + 승인 1번  ·  docker stats 0.5초 간격", 15, INK, bold=True)
    bars = [("대기", 80, GRAY_BG, GRAY), ("최고", 173, AMBER_BG, AMBER), ("Nano 한도", 512, GREEN_BG, GREEN)]
    bx, bs = 150, 1.2
    for i, (lab, mb, bg, line) in enumerate(bars):
        yy = 312 + i * 18
        c.text(120, yy + 6, lab, 12, INK, bold=True, anchor="rm")
        c.box(bx, yy, mb * bs, 14, bg, line, radius=3, width=1)
        c.text(bx + mb * bs + 8, yy + 7, f"{mb}MiB", 12, INK, bold=True, anchor="lm")

    c.box(24, 384, 912, 70, AMBER_BG, AMBER, radius=10, width=2)
    c.text(480, 406, "결과: 메모리 부족 없음, CPU는 Nano와 Micro 모두 0.25 vCPU라 속도 차이 없음", 16, INK, bold=True)
    c.text(480, 434, "그래서 Nano(월 7달러)로 결정. 판정이 느리거나 재시작되면 Micro로 올린다", 15, INK)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    pipeline(out / "LH1215-공고-PDF에서-승인까지-하루-흐름.png")
    checkpoint(out / "LH1215-승인-대기는-DB에-저장.png")
    search_exp(out / "LH1215-검색-실험-1-Hit3-비교.png")
    deploy(out / "LH1215-배포는-재-보고-정했다.png")
    print("saved to", out)
