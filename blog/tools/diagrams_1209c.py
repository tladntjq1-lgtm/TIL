"""2026.12.09 LangChain 기초(Message, Prompt, Runnable, LCEL) 블로그용 그림 4장을 만든다.

사용법: python diagrams_1209c.py <출력 폴더>
그림 파일 이름은 한글로 짓는다. 그림 속 내용은 원본 TIL에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def message_types(path):
    c = Board3(960, 390)
    c.text(480, 34, "Message는 세 종류", 28, bold=True)

    w, gap, x0, y0, h = 288, 24, 24, 66, 214
    cols = [
        ("SystemMessage", "규칙", "프롬프트에서\n그대로 유지된다", AMBER, AMBER_BG),
        ("HumanMessage", "질문", "템플릿의 {question} 자리만\n질문에 따라 바뀐다", BLUE, BLUE_BG),
        ("AIMessage", "모델의 답", "가짜 모델이 돌려준 값\nAIMessage(\"8개\")", GREEN, GREEN_BG),
    ]
    for i, (name, role, note, color, bg) in enumerate(cols):
        x = x0 + i * (w + gap)
        cx = x + w / 2
        c.box(x, y0, w, h, bg, color)
        c.text(cx, y0 + 38, name, 24, color if color != AMBER else INK, bold=True)
        c.box(x + 54, y0 + 72, w - 108, 44, "#ffffff", color, radius=10, width=2)
        c.text(cx, y0 + 94, role, 22, INK, bold=True)
        c.text(cx, y0 + 164, note, 16, INK)

    c.box(24, 298, 912, 72, AMBER_BG, AMBER, radius=12)
    c.text(480, 322, "변수를 빼고(빈 dict) 호출하면 KeyError", 20, INK, bold=True)
    c.text(480, 351, "모델을 부르기 전에 멈춘다", 16, INK)
    c.save(path)


def chain_flow(path):
    c = Board3(960, 430)
    c.text(480, 34, "chain = prompt | model | StrOutputParser()", 26, bold=True)

    w, gap, x0 = 196, 42, 24
    data = [
        ("dict", "{\"question\":\n\"안전대 실제 수량\"}", GRAY, GRAY_BG),
        ("ChatPromptValue", "prompt의 출력", BLUE, BLUE_BG),
        ("AIMessage", "모델의 답", GREEN, GREEN_BG),
        ("TextAccessor", "str을 물려받은 타입\nisinstance(x, str) True", AMBER, AMBER_BG),
    ]
    ry, rh = 66, 56
    dy, dh = 190, 96
    ops = ["prompt", "model", "StrOutputParser()"]
    for i, (name, sub, color, bg) in enumerate(data):
        x = x0 + i * (w + gap)
        cx = x + w / 2
        c.box(x, dy, w, dh, bg, color)
        c.text(cx, dy + 26, name, 18, INK, bold=True)
        c.text(cx, dy + 62, sub, 15, INK)
        if i < 3:
            mx = x + w + gap / 2
            c.arrow(x + w + 4, dy + dh / 2, x + w + gap - 4, dy + dh / 2, INK, width=3, head=10)
            c.box(mx - 92, ry, 184, rh, "#ffffff", INK, radius=12, width=2)
            c.text(mx, ry + rh / 2, ops[i], 18 if i < 2 else 16, INK, bold=True)
            c.dashed(mx, ry + rh + 2, mx, dy + dh / 2 - 12, MUTED, width=2, seg=6, gap=5)

    c.text(480, 318, "위 상자 세 개는 모두 Runnable, 아래는 그 사이를 흐르는 데이터", 15, MUTED, bold=True)
    c.box(24, 336, 912, 72, AMBER_BG, AMBER, radius=12)
    c.text(480, 360, "| 는 비트 OR가 아니라 부품을 앞에서 뒤로 잇는 조합이다. 결과 타입은 RunnableSequence", 17, INK, bold=True)
    c.text(480, 388, "Chain은 정해진 순서로 가고, Agent는 모델이 도구를 고른다 (이번 결과는 tool_calls=[])", 15, INK)
    c.save(path)


def swap_model(path):
    c = Board3(960, 440)
    c.text(480, 34, "model 자리만 바꿔 끼운다", 28, bold=True)

    c.box(160, 62, 640, 56, "#ffffff", INK, radius=12, width=2)
    c.text(480, 90, "chain = prompt | model | StrOutputParser()", 22, INK, bold=True)
    c.down_arrow(214, 120, 152, INK, width=3, head=10)
    c.down_arrow(746, 120, 152, INK, width=3, head=10)

    pw, py, ph = 380, 156, 180
    panels = [
        (24, "PART 1: 가짜 모델", "RunnableLambda", "오프라인, 비용 0", "invoke → AIMessage(\"8개\")", GRAY, GRAY_BG),
        (556, "PART 2: 실제 연결", "ChatOpenAI", "실제 모델 호출", "B1-2 → TextAccessor \"8개\"", GREEN, GREEN_BG),
    ]
    for x, title, model, cost, result, color, bg in panels:
        cx = x + pw / 2
        c.box(x, py, pw, ph, bg, color)
        c.text(cx, py + 30, title, 22, INK, bold=True)
        c.box(x + 60, py + 54, pw - 120, 40, "#ffffff", color, radius=10, width=2)
        c.text(cx, py + 74, "model = " + model, 18, INK, bold=True)
        c.text(cx, py + 120, cost, 17, INK)
        c.text(cx, py + 152, result, 17, INK)

    c.arrow(410, py + ph / 2 + 6, 550, py + ph / 2 + 6, INK, width=4, head=12)
    c.text(480, py + ph / 2 - 14, "교체", 18, INK, bold=True)

    c.box(24, 356, 912, 66, AMBER_BG, AMBER, radius=12)
    c.text(480, 379, "나머지 코드는 그대로 동작한다", 21, INK, bold=True)
    c.text(480, 406, "테스트는 Fixture로 안정적으로, 실제 확인은 LIVE로", 16, INK)
    c.save(path)


def token_compare(path):
    c = Board3(960, 480)
    c.text(480, 34, "근거 없음 vs 근거 있음: 토큰 비교", 28, bold=True)
    c.text(480, 66, "이 실습에서 측정한 값 (모델이나 질문이 바뀌면 달라질 수 있다)", 16, MUTED, bold=True)

    lx, lw = 24, 150
    ax, aw = 184, 372
    bx, bw = 566, 370
    c.text(lx + lw / 2, 98, "토큰", 15, MUTED, bold=True)
    c.text(ax + aw / 2, 98, "근거 없음", 17, INK, bold=True)
    c.text(bx + bw / 2, 98, "근거 + 추론 none", 17, INK, bold=True)

    rows = [
        ("입력", 31, 115),
        ("출력", 195, 21),
        ("추론", 145, 0),
        ("전체", 226, 136),
    ]
    scale = 0.9
    rh, rg, y0 = 50, 8, 114
    for i, (name, a, b) in enumerate(rows):
        y = y0 + i * (rh + rg)
        total = name == "전체"
        c.box(lx, y, lw, rh, GRAY_BG, "#e5e7eb", radius=10, width=1)
        c.text(lx + lw / 2, y + rh / 2, name, 20, INK, bold=True)
        c.box(ax, y, aw, rh, RED_BG if total else "#ffffff", RED if total else "#e5e7eb", radius=10, width=2 if total else 1)
        c.box(bx, y, bw, rh, GREEN_BG if total else "#ffffff", GREEN if total else "#e5e7eb", radius=10, width=2 if total else 1)
        c.text(ax + 16, y + rh / 2, str(a), 22, INK, bold=True, anchor="lm")
        c.text(bx + 16, y + rh / 2, str(b), 22, INK, bold=True, anchor="lm")
        if a:
            c.box(ax + 80, y + 15, a * scale, 20, RED, RED, radius=4, width=1)
        if b:
            c.box(bx + 80, y + 15, b * scale, 20, GREEN, GREEN, radius=4, width=1)
        if name == "추론" and not b:
            c.text(bx + 96, y + rh / 2, "(추론 토큰 없음)", 15, MUTED, anchor="lm")
        if total:
            c.text(bx + bw - 14, y + rh / 2, "39.8% 감소", 19, GREEN, bold=True, anchor="rm")

    y = y0 + 4 * (rh + rg)
    c.box(lx, y, lw, rh, GRAY_BG, "#e5e7eb", radius=10, width=1)
    c.text(lx + lw / 2, y + rh / 2, "답", 20, INK, bold=True)
    c.box(ax, y, aw, rh, "#ffffff", "#e5e7eb", radius=10, width=1)
    c.text(ax + aw / 2, y + rh / 2, "보류 (8개를 알 방법 없음)", 17, INK, bold=True)
    c.box(bx, y, bw, rh, "#ffffff", "#e5e7eb", radius=10, width=1)
    c.text(bx + bw / 2, y + rh / 2, "8개 [FALL-01]", 18, INK, bold=True)

    c.box(24, 418, 912, 48, AMBER_BG, AMBER, radius=12)
    c.text(480, 442, "근거 없이 물으면 튜터님 실행에서는 \"5개\"라는 숫자가 나오기도 했다", 17, INK, bold=True)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    message_types(out / "1209c-Message-세-종류.png")
    chain_flow(out / "1209c-prompt-model-parser-흐름.png")
    swap_model(out / "1209c-가짜-모델에서-ChatOpenAI로-교체.png")
    token_compare(out / "1209c-근거-없음-vs-있음-토큰-비교.png")
    print("saved to", out)
