"""2026.12.11 Advanced RAG Chapter 03 Part 1(Document, Text Splitter) 블로그용 그림 4장을 만든다.

사용법: python diagrams_1211b.py <출력 폴더>
그림 파일 이름은 한글로 짓는다. 그림 속 내용은 원본 TIL에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def two_paths(path):
    c = Board3(960, 480)
    c.text(480, 28, "RAG의 두 길과 Chapter 01 · 02 · 03", 28, bold=True)

    # 적재 길
    py, ph = 52, 160
    c.box(12, py, 936, ph, "#ffffff", GREEN, radius=14, width=3)
    c.text(28, py + 22, "적재 길 (Indexing): 미리 한 번", 19, INK, bold=True, anchor="lm")
    steps = ["PDF", "글자 뽑기\n(파싱)", "품질 검사", "조각내기\n(청킹)", "좌표 만들기\n(임베딩)", "창고(DB)에\n저장"]
    hi = {1: True, 2: True, 3: True}
    w, gap, x0, by, bh = 132, 24, 24, py + 44, 62
    for i, s in enumerate(steps):
        x = x0 + i * (w + gap)
        if i in hi:
            c.box(x, by, w, bh, GREEN_BG, GREEN, radius=10, width=3)
        else:
            c.box(x, by, w, bh, GRAY_BG, GRAY, radius=10, width=2)
        c.text(x + w / 2, by + bh / 2, s, 16, INK, bold=True)
        if i < 5:
            c.arrow(x + w + 3, by + bh / 2, x + w + gap - 3, by + bh / 2, INK, width=3, head=9)
    ty = by + bh + 24
    c.text(24 + 1.5 * (w + gap) + w / 2 + 0, ty, "18.1 Document (파서 비교 · 품질 검사)", 15, GREEN, bold=True)
    c.text(x0 + 3 * (w + gap) + w / 2, ty, "18.2 Text Splitter", 15, GREEN, bold=True)
    c.text(x0 + 4.5 * (w + gap) + w / 2, ty, "다음 글: Embedding, Vector Store", 15, MUTED, bold=True)

    # 질문 길
    qy, qh = 224, 148
    c.box(12, qy, 936, qh, "#ffffff", BLUE, radius=14, width=3)
    c.text(28, qy + 22, "질문 길 (Query): 질문할 때마다", 19, INK, bold=True, anchor="lm")
    qs = ["질문", "요청\n검사", "모드\n선택", "LIVE\n관문", "경로\n분류", "Top-4\n조각 검색", "AI에게\n질문", "출처\n검증", "응답"]
    qw, qg, qby, qbh = 90, 12, qy + 42, 58
    for i, s in enumerate(qs):
        x = 24 + i * (qw + qg)
        if i == 6:
            c.box(x, qby, qw, qbh, BLUE_BG, BLUE, radius=10, width=3)
        else:
            c.box(x, qby, qw, qbh, GRAY_BG, GRAY, radius=10, width=2)
        c.text(x + qw / 2, qby + qbh / 2, s, 15, INK, bold=True)
        if i < 8:
            c.arrow(x + qw + 1, qby + qbh / 2, x + qw + qg - 1, qby + qbh / 2, INK, width=2, head=8)
    qty = qby + qbh + 22
    c.text(24 + 2 * (qw + qg) + qw / 2, qty, "모드: MOCK / FIXTURE / LIVE", 15, MUTED, bold=True)
    c.text(24 + 6 * (qw + qg) + qw / 2, qty, "Ch02: LCEL 부품으로 교체", 15, BLUE, bold=True)

    # 챕터
    cy, ch, cw, cg = 380, 92, 296, 12
    cols = [
        ("Ch01", "두 길을 직접 손으로\n만들어 봄 (Starter Kit)", GRAY, GRAY_BG),
        ("Ch02", "질문 길의 \"AI에게 묻기\"를\nLangChain 부품(LCEL)으로 교체", BLUE, BLUE_BG),
        ("Ch03 Part 1", "적재 길을 LangChain 부품으로 교체\nDocument · Splitter ·\nEmbedding · Vector Store", GREEN, GREEN_BG),
    ]
    for i, (name, note, color, bg) in enumerate(cols):
        x = 12 + i * (cw + cg)
        c.box(x, cy, cw, ch, bg, color, radius=12)
        c.text(x + cw / 2, cy + 18, name, 18, INK, bold=True)
        c.text(x + cw / 2, cy + 58, note, 14, INK)
    c.save(path)


def document_cards(path):
    c = Board3(960, 420)
    c.text(480, 30, "Document 한 장 = page_content(본문) + metadata(출처)", 26, bold=True)
    c.text(480, 62, "HARNESS 3쪽은 Document 3장이 된다 (쪽마다 한 장)", 16, MUTED, bold=True)

    w, gap, x0, y0, h = 288, 24, 24, 84, 168
    cards = [("1쪽", "212자"), ("2쪽", "213자"), ("3쪽", "203자")]
    for i, (pg, n) in enumerate(cards):
        x = x0 + i * (w + gap)
        c.box(x, y0, w, h, GRAY_BG, GRAY)
        c.text(x + w / 2, y0 + 26, f"HARNESS {pg} → Document 한 장", 17, INK, bold=True)
        sw, sg = 126, 12
        sx = x + 12
        sy, sh = y0 + 50, 104
        c.box(sx, sy, sw, sh, BLUE_BG, BLUE, radius=10)
        c.text(sx + sw / 2, sy + 28, "page_content", 16, INK, bold=True)
        c.text(sx + sw / 2, sy + 70, f"본문\n{n}", 16, INK)
        mx = sx + sw + sg
        c.box(mx, sy, sw, sh, GREEN_BG, GREEN, radius=10)
        c.text(mx + sw / 2, sy + 28, "metadata", 16, INK, bold=True)
        c.text(mx + sw / 2, sy + 70, "출처\n(8개 항목)", 16, INK)

    c.box(24, 266, 912, 62, AMBER_BG, AMBER, radius=12)
    c.text(480, 286, "함정: 2쪽과 3쪽은 같은 문장으로 시작한다", 19, INK, bold=True)
    c.text(480, 312, "sha256은 세 쪽이 같다. 그래도 Document는 쪽마다 따로 만든다", 16, INK)

    c.box(24, 340, 912, 62, BLUE_BG, BLUE, radius=12)
    c.text(480, 360, "본문 없이 metadata만 봐도 짚을 수 있다", 19, INK, bold=True)
    c.text(480, 386, "어느 문서, 몇 쪽, 어떤 판 (예: FALL-01 1쪽, MGMT-01 2쪽, fixture-v1)", 16, INK)
    c.save(path)


def parser_ratio(path):
    c = Board3(960, 470)
    c.text(480, 30, "같은 PDF, 파서에 따라 달라진 한글 비율", 28, bold=True)
    c.text(480, 60, "D18(웹용 PDF), 쪽별 한글 비율", 16, MUTED, bold=True)

    # 범례
    c.box(24, 84, 20, 20, RED, RED, radius=4, width=2)
    c.text(52, 94, "pypdf", 16, INK, bold=True, anchor="lm")
    c.box(130, 84, 20, 20, GREEN, GREEN, radius=4, width=2)
    c.text(158, 94, "pypdfium2", 16, INK, bold=True, anchor="lm")
    c.text(790, 94, "글자 수 (pypdf / pypdfium2)", 15, MUTED, bold=True)

    data = [
        ("1쪽", 0.039, 0.845, "381 / 394"),
        ("2쪽", 0.037, 0.888, "512 / 505"),
        ("3쪽", 0.061, 0.91, "707 / 710"),
    ]
    scale = 560
    bx = 110
    for i, (pg, a, b, n) in enumerate(data):
        gy = 116 + i * 80
        c.box(12, gy, 936, 72, "#ffffff", "#e5e7eb", radius=10, width=2)
        c.text(60, gy + 36, pg, 20, INK, bold=True)
        c.box(bx, gy + 10, a * scale, 24, RED, RED, radius=3, width=1)
        c.text(bx + a * scale + 10, gy + 22, f"{a}", 16, INK, bold=True, anchor="lm")
        c.box(bx, gy + 38, b * scale, 24, GREEN, GREEN, radius=3, width=1)
        c.text(bx + b * scale + 10, gy + 50, f"{b}", 16, INK, bold=True, anchor="lm")
        c.text(790, gy + 36, n, 20, INK, bold=True)

    c.box(24, 366, 912, 96, AMBER_BG, AMBER, radius=12)
    c.text(480, 388, "글자 수는 거의 같은데 한글 비율만 20배 가까이 차이가 난다", 19, INK, bold=True)
    c.text(480, 416, "pypdf는 글자를 빠뜨린 것이 아니라 엉뚱한 글자로 바꿨다", 17, INK)
    c.text(480, 442, "판정: pypdfium2 사용", 17, GREEN, bold=True)
    c.save(path)


def split_compare(path):
    c = Board3(960, 480)
    c.text(480, 30, "HARNESS 1쪽을 RCTS로 자르면: 상한별 조각 길이", 26, bold=True)
    c.text(480, 60, "문단 23 · 65 · 71 · 47자 (빈 줄 3개 = 6자), 합계 212자. 막대 길이는 글자 수에 비례", 15, MUTED, bold=True)

    sc = 3.0
    lx = 24
    bx = 150
    rows = [
        ("원문 문단", [23, 65, 71, 47], GRAY_BG, GRAY, "4문단"),
        ("200/40", [163, 47], BLUE_BG, BLUE, "2조각"),
        ("140/20", [90, 120], BLUE_BG, BLUE, "2조각"),
        ("100/20", [90, 71, 47], BLUE_BG, BLUE, "3조각"),
        ("80/20", [23, 65, 71, 47], BLUE_BG, BLUE, "4조각"),
    ]
    y0, rh = 82, 46
    for i, (name, lens, bg, col, cnt) in enumerate(rows):
        y = y0 + i * rh
        c.text(lx, y + 20, name, 18, INK, bold=True, anchor="lm")
        x = bx
        for L in lens:
            wd = L * sc
            c.box(x, y + 4, wd, 34, bg, col, radius=6, width=2)
            c.text(x + wd / 2, y + 21, str(L), 17, INK, bold=True)
            x += wd + 8
        c.text(880, y + 20, cnt, 17, INK, bold=True)
    c.text(lx, y0 + 5 * rh + 12, "설정 = 최대 크기 / 최대 겹침 (예: 200/40 = 최대 200자, 겹침 최대 40자)", 15, MUTED, bold=True, anchor="lm")

    cy, chh, cw = 342, 126, 444
    c.box(24, cy, cw, chh, RED_BG, RED)
    c.text(24 + cw / 2, cy + 24, "고정 창", 20, INK, bold=True)
    c.text(24 + cw / 2, cy + 76, "정해진 글자 수에서 딱 자른다 (단어도 찢음)\n문단을 보지 않는다\n(크기 - 겹침)만큼 출발점을 옮긴다", 16, INK)
    c.box(492, cy, cw, chh, GREEN_BG, GREEN)
    c.text(492 + cw / 2, cy + 24, "RCTS (RecursiveCharacterTextSplitter)", 20, INK, bold=True)
    c.text(492 + cw / 2, cy + 76, "상한 안에서 빈 줄, 줄바꿈, 띄어쓰기, 글자 순으로\n빈틈을 찾는다. 문단을 앞에서부터 이어 붙이다가\n상한을 넘으면 끊는다", 16, INK)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    two_paths(out / "1211b-적재-길과-질문-길-Chapter-위치.png")
    document_cards(out / "1211b-Document-본문과-출처-쪽마다-한-장.png")
    parser_ratio(out / "1211b-pypdf-pypdfium2-한글-비율.png")
    split_compare(out / "1211b-고정-창-RCTS-HARNESS-상한별-조각-길이.png")
    print("saved to", out)
