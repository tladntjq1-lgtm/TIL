"""2026.12.10 Advanced RAG Chapter 02(구조화 출력, batch·async·stream, 기존 서비스에 LCEL 연결) 블로그용 그림 4장을 만든다.

사용법: python diagrams_1210b.py <출력 폴더>
그림 파일 이름은 한글로 짓는다. 그림 속 내용은 원본 TIL에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def schema_check(path):
    c = Board3(960, 400)
    c.text(480, 34, "스키마 검증은 형식만 본다 (S08·S09)", 28, bold=True)
    c.text(480, 66, "JSON 구조화 출력을 Pydantic으로 검증한 세 경우", 16, MUTED, bold=True)

    w, gap, x0, y0, h = 288, 24, 24, 90, 190
    cols = [
        ("A", "수용", "검증을 통과해\n받아들인다", GREEN, GREEN_BG),
        ("B", "거부", "검증에서 걸려\n받아들이지 않는다", RED, RED_BG),
        ("C", "형식만 통과", "스키마는 통과하지만\n내용이 맞지 않는다", AMBER, AMBER_BG),
    ]
    for i, (name, result, note, color, bg) in enumerate(cols):
        x = x0 + i * (w + gap)
        cx = x + w / 2
        c.box(x, y0, w, h, bg, color)
        c.text(cx, y0 + 36, "케이스 " + name, 24, INK, bold=True)
        c.box(x + 44, y0 + 66, w - 88, 44, "#ffffff", color, radius=10, width=2)
        c.text(cx, y0 + 88, result, 22, INK, bold=True)
        c.text(cx, y0 + 148, note, 17, INK)

    c.box(24, 298, 912, 82, AMBER_BG, AMBER, radius=12)
    c.text(480, 324, "\"99개\"도 형식과 출처는 통과한다", 21, INK, bold=True)
    c.text(480, 356, "형식(스키마) 검증은 사실을 보장하지 않는다. 의미 검증은 따로 필요하다", 17, INK)
    c.save(path)


def latency_bars(path):
    c = Board3(960, 480)
    c.text(480, 34, "batch · async · stream 지연 측정", 28, bold=True)
    c.text(480, 66, "3건 처리, 워밍업 2, 반복 5, 모두 match=True", 16, MUTED, bold=True)

    names = ["invoke", "batch", "async", "stream 첫 조각", "stream 전체"]
    colors = [GRAY, BLUE, GREEN, AMBER, AMBER]

    # 왼쪽: 합성 지연 50ms
    lx, lw, py, ph = 24, 560, 88, 308
    c.box(lx, py, lw, ph, "#ffffff", "#e5e7eb", radius=12, width=2)
    c.text(lx + lw / 2, py + 24, "합성 지연 50ms (단위 ms)", 19, INK, bold=True)
    vals = [152.5, 103.1, 61.7, 51.1, 63.9]
    scale = 1.9
    for i, (n, v, col) in enumerate(zip(names, vals, colors)):
        y = py + 50 + i * 50
        c.text(lx + 16, y + 20, n, 16, INK, bold=True, anchor="lm")
        bx = lx + 150
        c.box(bx, y + 6, v * scale, 28, col, col, radius=4, width=1)
        c.text(bx + v * scale + 10, y + 20, f"{v}ms", 17, INK, bold=True, anchor="lm")

    # 오른쪽: 지연 0ms
    rx, rw = 604, 332
    c.box(rx, py, rw, ph, "#ffffff", "#e5e7eb", radius=12, width=2)
    c.text(rx + rw / 2, py + 24, "지연 0ms (단위 ms)", 19, INK, bold=True)
    vals0 = [0.63, 1.83, 1.90]
    labels0 = ["0.63", "1.83", "1.90"]
    scale0 = 78
    for i, (n, v, col, lab) in enumerate(zip(names[:3], vals0, colors[:3], labels0)):
        y = py + 50 + i * 50
        c.text(rx + 16, y + 20, n, 16, INK, bold=True, anchor="lm")
        bx = rx + 84
        c.box(bx, y + 6, v * scale0, 28, col, col, radius=4, width=1)
        c.text(bx + v * scale0 + 10, y + 20, f"{lab}ms", 17, INK, bold=True, anchor="lm")
    c.text(rx + 16, py + 50 + 3 * 50 + 20, "stream", 16, INK, bold=True, anchor="lm")
    c.text(rx + 84, py + 50 + 3 * 50 + 20, "(측정 안 함)", 16, MUTED, anchor="lm")
    c.text(rx + rw / 2, py + 50 + 4 * 50 + 22, "기다림이 0이면 동시 실행이\n오히려 느리다", 16, RED, bold=True)

    c.box(24, 410, 912, 56, AMBER_BG, AMBER, radius=12)
    c.text(480, 438, "합성(가짜) 지연이며 실제 모델의 응답 시간이 아니다", 19, INK, bold=True)
    c.save(path)


def service_flow(path):
    c = Board3(960, 436)
    c.text(480, 34, "기존 서비스에 LCEL 연결 (api/index.py)", 28, bold=True)

    w, gap, x0, y0, h = 190, 50, 25, 66, 96
    steps = [
        ("route", "", GRAY, GRAY_BG),
        ("retrieve", "", GRAY, GRAY_BG),
        ("chain.invoke", "LangGraph를 뺐다", BLUE, BLUE_BG),
        ("출처 검증", "미등록 출처 거부", GREEN, GREEN_BG),
    ]
    for i, (name, sub, color, bg) in enumerate(steps):
        x = x0 + i * (w + gap)
        cx = x + w / 2
        c.box(x, y0, w, h, bg, color)
        if sub:
            c.text(cx, y0 + 34, name, 22, INK, bold=True)
            c.text(cx, y0 + 68, sub, 16, INK)
        else:
            c.text(cx, y0 + h / 2, name, 22, INK, bold=True)
        if i < 3:
            c.arrow(x + w + 6, y0 + h / 2, x + w + gap - 6, y0 + h / 2, INK, width=3, head=10)

    cy, ch = 186, 112
    c.box(24, cy, 300, ch, GRAY_BG, GRAY)
    c.text(174, cy + 34, "기존 응답 필드", 20, INK, bold=True)
    c.text(174, cy + 74, "그대로 유지한다", 17, INK)

    c.box(344, cy, 592, ch, GREEN_BG, GREEN)
    c.text(640, cy + 28, "추가된 필드 4개", 20, INK, bold=True)
    chips = ["abstained", "cited_ids", "validation", "chain"]
    cw, cg = 128, 12
    cx0 = 344 + (592 - (4 * cw + 3 * cg)) / 2
    for i, n in enumerate(chips):
        x = cx0 + i * (cw + cg)
        c.box(x, cy + 54, cw, 44, "#ffffff", GREEN, radius=10, width=2)
        c.text(x + cw / 2, cy + 76, n, 18, INK, bold=True)

    c.box(24, 316, 912, 104, AMBER_BG, AMBER, radius=12)
    c.text(480, 338, "새 테스트 10건", 20, INK, bold=True)
    c.text(480, 370, "정상 답변 · 미등록 출처 거부 · 빈 근거 시 모델 호출 0", 17, INK)
    c.text(480, 398, "계정·스키마 불일치 차단 · 호출 한도 403/429 · 모델 실패 시 재시도 없음", 17, INK)
    c.save(path)


def regression_summary(path):
    c = Board3(960, 480)
    c.text(480, 34, "회귀 결과와 남은 것", 28, bold=True)

    w, gap, x0, y0, h = 288, 24, 24, 62, 204
    c.box(x0, y0, w, h, GRAY_BG, GRAY)
    c.text(x0 + w / 2, y0 + 28, "수정 전 (S14)", 20, INK, bold=True)
    c.text(x0 + w / 2, y0 + 124, "pytest 350 passed\npip check OK\nMOCK 법령→regulation\n예방→prevention, 보류\nusage 0/0", 16, INK)

    x1 = x0 + w + gap
    c.box(x1, y0, w, h, GREEN_BG, GREEN)
    c.text(x1 + w / 2, y0 + 28, "수정 후 (B6)", 20, INK, bold=True)
    c.text(x1 + w / 2, y0 + 124, "pytest 352 passed\n8 skipped\n(Starter Kit service_role\n경로 전용, 사유 명시)\nMOCK 기존 필드 동일", 16, INK)

    x2 = x1 + w + gap
    c.box(x2, y0, w, h, AMBER_BG, AMBER)
    c.text(x2 + w / 2, y0 + 28, "Vercel Preview", 20, INK, bold=True)
    c.text(x2 + w / 2, y0 + 82, "Ready, health ok\nMOCK 두 질문 정상", 16, INK)
    c.text(x2 + w / 2, y0 + 138, "chapter02 변경은\n배포되지 않았다", 18, RED, bold=True)
    c.text(x2 + w / 2, y0 + 184, "(instructor-starter-kit 폴더 배포)", 14, INK)

    by = 282
    c.box(24, by, 912, 186, "#ffffff", "#e5e7eb", radius=12, width=2)
    c.text(48, by + 24, "남은 것", 20, INK, bold=True, anchor="lm")
    rows = [
        "chapter02를 Vercel Preview로 배포할지 튜터에게 확인",
        "B2 사용량·비용은 OpenAI 콘솔에서 확인해 기록",
    ]
    for i, t in enumerate(rows):
        y = by + 58 + i * 34
        c.box(48, y - 11, 22, 22, "#ffffff", INK, radius=4, width=2)
        c.text(84, y, t, 17, INK, anchor="lm")
    y = by + 58 + 2 * 34
    c.box(48, y - 13, 100, 26, RED_BG, RED, radius=6, width=2)
    c.text(98, y, "NOT_RUN", 15, RED, bold=True)
    c.text(164, y, "B5 실제 데이터 LIVE 요청은 실행하지 않았다", 17, INK, anchor="lm")
    c.line(48, by + 148, 912, by + 148, "#e5e7eb", 2)
    c.text(480, by + 168, "MOCK 회귀 성공은 응답 형식만 증명한다. DB 연결이나 LIVE 품질의 증거가 아니다", 16, INK, bold=True)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    schema_check(out / "1210b-스키마-검증-A-B-C.png")
    latency_bars(out / "1210b-batch-async-stream-지연-측정.png")
    service_flow(out / "1210b-기존-서비스에-LCEL-연결-흐름.png")
    regression_summary(out / "1210b-회귀-결과와-남은-것.png")
    print("saved to", out)
