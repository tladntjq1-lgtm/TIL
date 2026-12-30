"""2026.12.30 SS01 퀴즈(PGVector Upsert, Command+Edge, 승인 지문) 블로그용 그림 3장.

사용법: python diagrams_1230.py <출력 폴더>
그림 속 내용은 원본 TIL(퀴즈 해설)에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def upsert(path):
    c = Board3(960, 460)
    c.text(480, 28, "같은 ID로 다시 저장하면 새로 쌓지 않고 갱신한다", 26, bold=True)
    c.text(480, 58, "Upsert = Update + Insert  ·  langchain_pg_embedding 테이블", 16, MUTED, bold=True)

    rows = [
        (92, "처음 보는 ID", 'add_texts(["규칙 v1"], ids=["rule_chunk_002"])', "새로 삽입", "행 1개 · 규칙 v1", BLUE_BG, BLUE),
        (212, "이미 있는 ID", 'add_texts(["규칙 v2"], ids=["rule_chunk_002"])', "최신 내용으로 갱신", "행 1개 · 규칙 v2", GREEN_BG, GREEN),
    ]
    for y, tag, call, act, result, bg, line in rows:
        c.box(24, y, 912, 100, bg, line, radius=12, width=2)
        c.text(130, y + 26, tag, 18, line, bold=True)
        c.text(130, y + 62, act, 17, INK, bold=True)
        c.text(470, y + 34, call, 15, INK, bold=True)
        c.arrow(700, y + 60, 740, y + 60, INK, width=3, head=9)
        c.box(744, y + 36, 176, 48, "#ffffff", line, radius=10, width=3)
        c.text(832, y + 60, result, 15, INK, bold=True)

    c.box(24, 330, 912, 110, RED_BG, RED, radius=12, width=2)
    c.text(480, 356, "내 답: 하나더 안생김  →  오답 처리", 18, RED, bold=True)
    c.text(480, 388, "결과만 말하고 이유와 핵심이 빠졌다: 같은 ID는 갱신(Upsert)되어 최신 내용이 된다", 16, INK, bold=True)
    c.text(480, 416, "서술형은 조건, 동작, 효과를 다 넣는다", 16, INK)
    c.save(path)


def command_edge(path):
    c = Board3(960, 460)
    c.text(480, 28, "Command와 고정 Edge가 함께 있으면 둘 다 실행될 수 있다", 26, bold=True)
    c.text(480, 58, "decide Node가 Command(goto=\"left\")를 반환", 16, MUTED, bold=True)

    # 왼쪽: 고정 Edge가 남은 경우
    c.text(250, 98, "고정 Edge가 남은 설계", 18, RED, bold=True)
    c.box(150, 120, 200, 56, AMBER_BG, AMBER, radius=10, width=2)
    c.text(250, 148, "decide", 18, INK, bold=True)
    c.arrow(200, 180, 120, 240, INK, width=3, head=9)
    c.arrow(300, 180, 380, 240, INK, width=3, head=9)
    c.box(30, 244, 180, 56, GREEN_BG, GREEN, radius=10, width=2)
    c.text(120, 266, "left", 17, INK, bold=True)
    c.text(120, 288, "Command", 13, MUTED, bold=True)
    c.box(290, 244, 180, 56, GREEN_BG, GREEN, radius=10, width=2)
    c.text(380, 266, "right", 17, INK, bold=True)
    c.text(380, 288, "고정 Edge", 13, MUTED, bold=True)
    c.text(250, 326, "left와 right 두 경로가 모두 실행될 수 있다", 15, RED, bold=True)

    # 오른쪽: Command만 사용
    c.text(710, 98, "Command만 사용한 설계", 18, GREEN, bold=True)
    c.box(610, 120, 200, 56, AMBER_BG, AMBER, radius=10, width=2)
    c.text(710, 148, "decide", 18, INK, bold=True)
    c.arrow(660, 180, 580, 240, INK, width=3, head=9)
    c.box(490, 244, 180, 56, GREEN_BG, GREEN, radius=10, width=2)
    c.text(580, 266, "left", 17, INK, bold=True)
    c.text(580, 288, "Command", 13, MUTED, bold=True)
    c.box(750, 244, 180, 56, GRAY_BG, GRAY, radius=10, width=2)
    c.text(840, 266, "right", 17, MUTED, bold=True)
    c.text(840, 288, "연결 없음", 13, MUTED, bold=True)
    c.text(710, 326, "left만 실행된다", 15, GREEN, bold=True)

    c.box(24, 360, 912, 80, AMBER_BG, AMBER, radius=12, width=2)
    c.text(480, 386, "흔한 오해: 어느 한쪽이 자동으로 무시된다", 18, INK, bold=True)
    c.text(480, 416, "한쪽만 실행하려면 고정 Edge를 남기지 않는 등 연결을 명확히 설계한다", 16, INK, bold=True)
    c.save(path)


def approval(path):
    c = Board3(960, 480)
    c.text(480, 28, "승인은 대상에 묶인다: 지문이 달라지면 낡은 승인이다", 26, bold=True)
    c.text(480, 58, "interrupt 승인 후 resume  ·  저장 직전에 지문(Fingerprint) 확인", 16, MUTED, bold=True)

    steps = [("승인 요청", "interrupt"), ("응답", "accepted"), ("resume", "Node 첫 줄부터"), ("저장 직전", "지문 비교")]
    w, gap, x0, y, h = 190, 50, 30, 92, 70
    for i, (a, b) in enumerate(steps):
        x = x0 + i * (w + gap)
        c.box(x, y, w, h, BLUE_BG, BLUE, radius=10, width=2)
        c.text(x + w / 2, y + 26, a, 17, INK, bold=True)
        c.text(x + w / 2, y + 52, b, 15, INK, bold=True)
        if i < 3:
            c.arrow(x + w + 3, y + h / 2, x + w + gap - 3, y + h / 2, INK, width=3, head=9)

    rows = [
        (210, "지문 일치", "승인한 대상 = 저장할 대상", "저장 진행", GREEN_BG, GREEN),
        (310, "지문 불일치", "승인한 대상과 저장할 대상이 달라짐", "APPROVAL_STALE · 저장 안 함", RED_BG, RED),
    ]
    for y2, tag, why, act, bg, line in rows:
        c.box(24, y2, 912, 84, bg, line, radius=12, width=2)
        c.text(150, y2 + 28, tag, 18, line, bold=True)
        c.text(150, y2 + 58, "응답은 accepted", 15, INK)
        c.text(500, y2 + 42, why, 16, INK, bold=True)
        c.box(716, y2 + 10, 204, 64, "#ffffff", line, radius=10, width=3)
        for k, part in enumerate(act.split(" · ")):
            c.text(818, y2 + 30 + k * 24 if " · " in act else y2 + 42, part, 15, INK, bold=True)

    c.box(160, 414, 640, 40, AMBER_BG, AMBER, radius=8, width=2)
    c.text(480, 434, "지문을 새로 만들어 저장하면 승인의 의미가 사라진다", 16, INK, bold=True)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    upsert(out / "1230-같은-ID는-덮어쓴다-Upsert.png")
    command_edge(out / "1230-Command와-고정-Edge는-둘-다-실행된다.png")
    approval(out / "1230-지문이-다르면-APPROVAL_STALE.png")
    print("saved to", out)
