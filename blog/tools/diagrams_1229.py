"""2026.12.29 SS01 LangGraph 퀴즈 블로그용 그림 3장.

사용법: python diagrams_1229.py <출력 폴더>
그림 속 내용은 원본 TIL(퀴즈 해설)에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def reducer(path):
    c = Board3(960, 440)
    c.text(480, 28, "Reducer가 없는 필드는 덮어쓰고, 있는 필드만 쌓는다", 26, bold=True)
    c.text(480, 58, "Node A, Node B가 차례로 반환  ·  events에만 operator.add 지정", 16, MUTED, bold=True)

    # 입력 상자 두 개
    c.box(24, 84, 250, 74, BLUE_BG, BLUE, radius=10, width=2)
    c.text(149, 106, "Node A 반환", 16, BLUE, bold=True)
    c.text(149, 134, 'value "A" · events ["A"]', 15, INK, bold=True)
    c.box(24, 190, 250, 74, BLUE_BG, BLUE, radius=10, width=2)
    c.text(149, 212, "Node B 반환", 16, BLUE, bold=True)
    c.text(149, 240, 'value "B" · events ["B"]', 15, INK, bold=True)

    # 두 필드 행
    rows = [
        (96, "value", "Reducer 없음", "마지막 값으로 덮어쓰기", '"B"', AMBER_BG, AMBER),
        (200, "events", "Reducer 있음 (operator.add)", "리스트를 이어 붙이기", '["A", "B"]', GREEN_BG, GREEN),
    ]
    for y, name, rule, how, result, bg, line in rows:
        c.arrow(278, y + 22, 318, y + 22, INK, width=3, head=9)
        c.box(322, y - 10, 330, 64, bg, line, radius=10, width=2)
        c.text(487, y + 8, f"{name}: {rule}", 16, INK, bold=True)
        c.text(487, y + 34, how, 15, INK)
        c.arrow(656, y + 22, 696, y + 22, INK, width=3, head=9)
        c.box(700, y - 4, 236, 52, "#ffffff", line, radius=10, width=3)
        c.text(818, y + 22, result, 22, INK, bold=True)

    c.text(818, 80, "최종 State", 15, MUTED, bold=True)

    # 오답 지점 박스
    c.box(24, 300, 912, 116, RED_BG, RED, radius=12, width=2)
    c.text(480, 326, "내가 고른 답: value가 [\"A\", \"B\"]로 쌓인다", 18, RED, bold=True)
    c.text(480, 358, "Reducer는 State 전체가 아니라 지정한 필드에만 적용된다", 17, INK, bold=True)
    c.text(480, 388, "누적이 필요한 필드에만 Reducer를 단다", 16, INK)
    c.save(path)


def query_graph(path):
    c = Board3(960, 480)
    c.text(480, 28, "고정 직선 Query Graph: 실패해도 뒤 Node가 호출된다", 26, bold=True)
    c.text(480, 58, "START → retrieve → generate → validate → END  ·  조건부 Edge 없음", 16, MUTED, bold=True)

    names = ["retrieve", "generate", "validate"]
    w, gap, x0, h = 240, 56, 40, 60
    ys = {"fail": 110, "cite": 290}

    def lane(y, title, statuses, colors):
        c.text(480, y - 22, title, 18, INK, bold=True)
        for i, (n, st, (bg, line)) in enumerate(zip(names, statuses, colors)):
            x = x0 + i * (w + gap)
            c.box(x, y, w, h, bg, line, radius=10, width=2)
            c.text(x + w / 2, y + 22, n, 17, INK, bold=True)
            c.text(x + w / 2, y + 44, st, 15, INK, bold=True)
            if i < 2:
                c.arrow(x + w + 3, y + h / 2, x + w + gap - 3, y + h / 2, INK, width=3, head=9)

    lane(ys["fail"], "상황 1: retrieve 실패", ["ERROR", "SKIPPED", "SKIPPED"],
         [(RED_BG, RED), (GRAY_BG, GRAY), (GRAY_BG, GRAY)])
    c.text(480, ys["fail"] + 92, "뒤 Node는 앞 단계 status를 보고 작업 없이 trace에 SKIPPED만 남긴다", 15, MUTED, bold=True)
    c.text(480, ys["fail"] + 116, "예외로 즉시 중단되지 않고 ERROR 결과를 반환하며 trace가 남는다", 15, MUTED, bold=True)

    lane(ys["cite"], "상황 2: 인용에 FAKE-99를 끼워 넣음", ["OK", "OK", "REJECTED"],
         [(GREEN_BG, GREEN), (GREEN_BG, GREEN), (RED_BG, RED)])
    c.text(480, ys["cite"] + 92, "허용되지 않은 인용이 있으면 답 전체를 ABSTAINED(CITATION_NOT_ALLOWED)로 보류", 15, MUTED, bold=True)
    c.text(480, ys["cite"] + 116, "sources는 [] 로 비운다  ·  인용 범위만 보는 규칙 검사", 15, MUTED, bold=True)

    c.box(160, 438, 640, 32, AMBER_BG, AMBER, radius=8, width=2)
    c.text(480, 454, "상태값을 묻는 문제: Node 이름(validate)이 아니라 REJECTED로 답한다", 15, INK, bold=True)
    c.save(path)


def equivalence(path):
    c = Board3(960, 440)
    c.text(480, 28, "18/18 일치는 정확도가 아니라 회귀 없음을 말한다", 26, bold=True)
    c.text(480, 58, "질문 6개 × k(1~3) = 18건  ·  직접 실행 vs LangGraph 실행", 16, MUTED, bold=True)

    # (보기, 판정, 근거, 색)
    rows = [
        ("옮기는 과정에서 결과가 깨지지 않았다", "맞음", "동등성 일치의 의미 (회귀 없음)", GREEN_BG, GREEN),
        ("답변 정확도가 향상됐다", "틀림", "같다는 것이지 좋아졌다는 뜻이 아님", RED_BG, RED),
        ("응답 시간이 동일하다", "틀림", "중앙값 직접 0.016ms, 그래프 0.539ms", RED_BG, RED),
        ("실패 처리 방식이 같다", "틀림", "직접은 예외 발생, 그래프는 ERROR 결과 반환", RED_BG, RED),
    ]
    y0, step, h = 86, 84, 70
    for i, (opt, verdict, why, bg, line) in enumerate(rows):
        y = y0 + i * step
        c.box(24, y, 912, h, bg, line, radius=10, width=2)
        c.text(250, y + 24, opt, 17, INK, bold=True)
        c.text(250, y + 50, why, 15, INK)
        c.box(780, y + 14, 130, 42, "#ffffff", line, radius=8, width=3)
        c.text(845, y + 35, verdict, 20, line, bold=True)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    reducer(out / "1229-Reducer는-지정한-필드만-쌓는다.png")
    query_graph(out / "1229-고정-직선-그래프와-상태값.png")
    equivalence(out / "1229-동등성-18-18의-의미.png")
    print("saved to", out)
