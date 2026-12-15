"""2026.12.15 SS01 STAGE 1(PDF에서 검색 근거까지) 블로그용 그림 4장을 만든다.

사용법: python diagrams_1215.py <출력 폴더>
그림 파일 이름은 한글로 짓는다. 그림 속 내용은 원본 TIL에 있는 것만 쓴다.
비밀번호, API 키, 개인 프로젝트 이름은 그림에 넣지 않는다.
Windows 경로의 역슬래시는 맑은 고딕에서 ₩로 보이므로 그림에는 경로를 넣지 않는다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def six_steps(path):
    c = Board3(960, 488)
    c.text(480, 28, "STAGE 1: PDF에서 검색 근거까지 여섯 단계", 26, bold=True)
    c.text(480, 56, "준비(CHECK-ENV: PASS) → S1-1~S1-6 → 최종 상태 LIVE_PASS", 16, GREEN, bold=True)

    # (단계, 첫 줄, 둘째 줄, 작성 코드, 코드 칩 종류, 결과)
    steps = [
        ("S1-1", "공공 PDF 7개 받기", "SHA-256 확인", "fetch-corpus.ps1 실행", "plain", "FETCH: PASS — 7/7"),
        ("S1-2", "페이지별 텍스트", "개인정보 가림", "TODO 1-1 · loader.py", "todo", "TODO 1-1: PASS"),
        ("S1-3", "청크 35개", "chunk_id, 메타데이터", "TODO 1-2 · chunker.py", "todo",
         "TODO 1-2: PASS\nINSPECT: PASS — 청크 5개"),
        ("S1-4", "임베딩 API 호출", "1536차원 벡터", "TODO 1-3 · embedder.py", "todo", "TODO 1-3: PASS"),
        ("S1-5", "pgvector 저장", "Live 색인", "TODO 1-4 · indexer.py", "todo",
         "TODO 1-4: PASS\nINDEX: PASS — 청크 35개"),
        ("S1-6", "유사도 검색", "근거 정리", "TODO 1-5a, 1-5b · retrieval.py", "mine",
         "STEP 1: PASS\nSTEP 1 LIVE: PASS"),
    ]
    chip_color = {"plain": (GRAY_BG, GRAY), "todo": (BLUE_BG, BLUE), "mine": (AMBER_BG, AMBER)}
    w, gap, x0, h = 280, 36, 24, 168
    rows_y = [76, 284]
    for i, (step, line1, line2, code, kind, result) in enumerate(steps):
        row, col = divmod(i, 3)
        x, y = x0 + col * (w + gap), rows_y[row]
        c.box(x, y, w, h, "#ffffff", GRAY, radius=12, width=2)
        c.text(x + w / 2, y + 18, step, 15, BLUE, bold=True)
        c.text(x + w / 2, y + 44, line1, 17, INK, bold=True)
        c.text(x + w / 2, y + 68, line2, 15, INK)
        bg, line = chip_color[kind]
        c.box(x + 12, y + 86, w - 24, 26, bg, line, radius=8, width=2)
        c.text(x + w / 2, y + 99, code, 14, INK, bold=True)
        c.box(x + 12, y + 118, w - 24, 40, GREEN_BG, GREEN, radius=8, width=2)
        c.text(x + w / 2, y + 138, result, 14, INK, bold=True)
        if col < 2:
            c.arrow(x + w + 3, y + h / 2, x + w + gap - 3, y + h / 2, INK, width=3, head=9)

    # S1-3 → S1-4 이어지는 연결선
    x_from = x0 + 2 * (w + gap) + w / 2
    x_to = x0 + w / 2
    y_mid = rows_y[0] + h + (rows_y[1] - rows_y[0] - h) / 2
    c.line(x_from, rows_y[0] + h + 2, x_from, y_mid, INK, 3)
    c.line(x_from, y_mid, x_to, y_mid, INK, 3)
    c.down_arrow(x_to, y_mid, rows_y[1] - 3, INK, width=3, head=10)

    # 범례
    ly = 472
    items = [
        (BLUE_BG, BLUE, "작성 코드 (TODO)"),
        (AMBER_BG, AMBER, "TODO 1-5b는 직접 작성 (1-5a는 강의안 코드)"),
        (GREEN_BG, GREEN, "검사 결과"),
    ]
    lx = [161, 349, 712]
    for (bg, line, label), x in zip(items, lx):
        c.box(x, ly - 9, 18, 18, bg, line, radius=4, width=2)
        c.text(x + 26, ly, label, 14, INK, anchor="lm")
    c.save(path)


def d05_pages(path):
    c = Board3(960, 470)
    c.text(480, 30, "D05 쪽별 글자 수와 청크: 800자를 넘은 p.3만 2개로 나뉜다", 24, bold=True)
    c.text(480, 60, "청크는 최대 800자, 겹침 120자 (분할 코드는 이미 제공됨)  ·  결과 INSPECT: PASS — 청크 5개", 15,
           MUTED, bold=True)

    px, py, pw, ph = 24, 80, 912, 222
    c.box(px, py, pw, ph, "#ffffff", GRAY, radius=12, width=2)
    bar_x0, scale = 110, 0.5
    limit_x = bar_x0 + 800 * scale
    hy = py + 22
    c.text(62, hy, "쪽", 14, MUTED, bold=True)
    c.text(bar_x0, hy, "글자 수", 14, MUTED, bold=True, anchor="lm")
    c.text(limit_x, hy, "최대 800자", 14, RED, bold=True)
    c.text(600, hy, "청크", 14, MUTED, bold=True, anchor="lm")

    pages = [
        ("p.1", 630, ["D05-p001-c00"]),
        ("p.2", 725, ["D05-p002-c00"]),
        ("p.3", 841, ["D05-p003-c00", "D05-p003-c01"]),
        ("p.4", 645, ["D05-p004-c00"]),
    ]
    row_y0, step = py + 62, 44
    for i, (pg, n, ids) in enumerate(pages):
        y = row_y0 + i * step
        over = n > 800
        c.text(62, y, pg, 16, INK, bold=True)
        c.box(bar_x0, y - 13, n * scale, 26, AMBER_BG if over else BLUE_BG, AMBER if over else BLUE,
              radius=6, width=2)
        # 글자 수는 막대 안쪽, 800자 점선보다 왼쪽에 쓴다(점선과 겹치지 않게)
        c.text(min(bar_x0 + n * scale, limit_x) - 10, y, f"{n}자", 15, INK, bold=True, anchor="rm")
        c.text(600, y, f"{len(ids)}개", 15, AMBER if over else INK, bold=True, anchor="lm")
        for j, cid in enumerate(ids):
            x = 640 + j * 146
            c.box(x, y - 14, 136, 28, AMBER_BG if over else GREEN_BG, AMBER if over else GREEN, radius=8, width=2)
            c.text(x + 68, y, cid, 14, INK, bold=True)
    c.dashed(limit_x, py + 36, limit_x, py + ph - 12, RED, width=2)

    # 아래 왼쪽: chunk_id 형식
    by, bh = 318, 140
    c.box(24, by, 446, bh, GRAY_BG, GRAY, radius=12, width=2)
    c.text(247, by + 22, "chunk_id 형식 (예: D05-p001-c00)", 16, INK, bold=True)
    parts = [("D05", "문서 ID", BLUE_BG, BLUE), ("p001", "p + 쪽 3자리", GREEN_BG, GREEN),
             ("c00", "c + 순번 2자리", AMBER_BG, AMBER)]
    pw2, dash = 110, 22
    sx = 24 + (446 - (3 * pw2 + 2 * dash)) / 2
    for k, (txt, label, bg, line) in enumerate(parts):
        x = sx + k * (pw2 + dash)
        c.box(x, by + 44, pw2, 44, bg, line, radius=8, width=2)
        c.text(x + pw2 / 2, by + 66, txt, 20, INK, bold=True)
        c.text(x + pw2 / 2, by + 108, label, 14, MUTED, bold=True)
        if k < 2:
            c.text(x + pw2 + dash / 2, by + 66, "-", 20, INK, bold=True)

    # 아래 오른쪽: Chunk에 함께 담기는 값
    rx = 490
    c.box(rx, by, 446, bh, GRAY_BG, GRAY, radius=12, width=2)
    c.text(rx + 223, by + 22, "청크 하나에 함께 담기는 값", 16, INK, bold=True)
    fields = ["chunk_id", "document_id", "page", "ordinal", "text", "content_hash"]
    fw, fg = 130, 12
    fx0 = rx + (446 - (3 * fw + 2 * fg)) / 2
    for k, name in enumerate(fields):
        r, col = divmod(k, 3)
        x, y = fx0 + col * (fw + fg), by + 40 + r * 36
        if name == "chunk_id":
            bg, line = GREEN_BG, GREEN
        elif name == "content_hash":
            bg, line = AMBER_BG, AMBER
        else:
            bg, line = "#ffffff", GRAY
        c.box(x, y, fw, 28, bg, line, radius=8, width=2)
        c.text(x + fw / 2, y + 14, name, 14, INK, bold=True)
    c.text(rx + 223, by + 122, "content_hash: 내용이 같으면 다시 임베딩하지 않아 비용을 아낀다", 14, AMBER, bold=True)
    c.save(path)


def rerun_hash(path):
    c = Board3(960, 476)
    c.text(480, 30, "content_hash: 다시 실행하면 skipped_existing 35, 비용 0", 24, bold=True)
    c.text(480, 60, "같은 content_hash는 다시 임베딩하지 않는다", 16, GREEN, bold=True)

    x0, w, gap, bh = 110, 184, 30, 60

    def lane(y, label, boxes):
        c.box(24, y, 72, bh, GRAY_BG, GRAY, radius=10, width=2)
        c.text(60, y + bh / 2, label, 16, INK, bold=True)
        for k, (txt, bg, line) in enumerate(boxes):
            x = x0 + k * (w + gap)
            c.box(x, y, w, bh, bg, line, radius=10, width=2)
            c.text(x + w / 2, y + bh / 2, txt, 15, INK, bold=True)
            if k < len(boxes) - 1:
                c.arrow(x + w + 3, y + bh / 2, x + w + gap - 3, y + bh / 2, INK, width=3, head=9)

    lane(84, "처음\n실행", [
        ("청크 35개", "#ffffff", GRAY),
        ("임베딩 API 호출\n이번에 35개", BLUE_BG, BLUE),
        ("청크 수와 벡터 수\n같은지 확인", "#ffffff", GRAY),
        ("pgvector 저장", "#ffffff", GRAY),
    ])
    c.text(x0 + (4 * w + 3 * gap) / 2, 164,
           "INDEX: PASS — 청크 35개, 임베딩 35개, 이번에 임베딩 35개(토큰 19133), 5.68초", 14, GREEN, bold=True)
    lane(192, "다시\n실행", [
        ("청크 35개", "#ffffff", GRAY),
        ("같은 content_hash", AMBER_BG, AMBER),
        ("다시 임베딩하지 않음", GRAY_BG, GRAY),
        ("skipped_existing: 35\n비용 0", GREEN_BG, GREEN),
    ])

    # 아래 왼쪽: 저장 전 확인
    by, bh2 = 284, 176
    c.box(24, by, 446, bh2, "#ffffff", GRAY, radius=12, width=2)
    c.text(247, by + 24, "저장 전 확인 (store_chunks)", 16, INK, bold=True)
    c.text(247, by + 52, "청크 수와 벡터 수가", 15, INK, bold=True)
    checks = [
        ("같다", GREEN_BG, GREEN, "청크마다 pgvector에 저장(UPSERT)"),
        ("다르다", RED_BG, RED, "ValueError로 멈추고 저장하지 않는다"),
    ]
    for k, (tag, bg, line, desc) in enumerate(checks):
        y = by + 76 + k * 44
        c.box(48, y, 86, 32, bg, line, radius=8, width=2)
        c.text(91, y + 16, tag, 15, INK, bold=True)
        c.arrow(140, y + 16, 166, y + 16, INK, width=3, head=8)
        c.text(174, y + 16, desc, 15, INK, anchor="lm")

    # 아래 오른쪽: DBeaver 확인
    rx = 490
    c.box(rx, by, 446, bh2, "#ffffff", GRAY, radius=12, width=2)
    c.text(rx + 223, by + 24, "DBeaver(ss01_student 연결)에서 확인", 16, INK, bold=True)
    rows = [
        ("② 임베딩 있는 수, 누락 수, 문서 수", "with_embedding 35 · missing 0 · docs 7"),
        ("④ 벡터 차원과 임베딩 모델 (한 줄이어야 정상)", "1536 · text-embedding-3-small · 35 (한 줄)"),
    ]
    for k, (label, value) in enumerate(rows):
        y = by + 52 + k * 62
        c.text(rx + 24, y, label, 14, MUTED, bold=True, anchor="lm")
        c.box(rx + 20, y + 12, 406, 32, GREEN_BG, GREEN, radius=8, width=2)
        c.text(rx + 223, y + 28, value, 15, INK, bold=True)
    c.save(path)


def live_ranking(path):
    c = Board3(960, 496)
    c.text(480, 30, "Live 검색 결과: 유사도 1등이 정답은 아니다", 26, bold=True)
    c.text(480, 60, "질문: \"비계 작업발판 안전난간 설치 기준\"  →  직접 근거는 2위와 5위", 16, MUTED, bold=True)

    px, py, pw, ph = 24, 80, 912, 264
    c.box(px, py, pw, ph, "#ffffff", GRAY, radius=12, width=2)
    bar_x0, bar_full = 104, 340
    thr_x = bar_x0 + 0.45 * bar_full
    hy = py + 20
    c.text(60, hy, "순위", 14, MUTED, bold=True)
    c.text(bar_x0, hy, "점수 (0~1)", 14, MUTED, bold=True, anchor="lm")
    c.text(thr_x, hy, "min_score 0.45", 14, RED, bold=True)
    c.text(515, hy, "출처", 14, MUTED, bold=True)
    c.text(578, hy, "질문에 직접 답하나?", 14, MUTED, bold=True, anchor="lm")

    rows = [
        (1, 0.585, "D13 p.6", "주제만 비슷하다 (지붕 작업 이야기)", "near"),
        (2, 0.572, "D05 p.1", "직접 근거 (난간 구조 그림과 명칭)", "direct"),
        (3, 0.567, "D15 p.2", "점검표 (설치 상태 점검)", "other"),
        (4, 0.562, "D13 p.2", "추락 방지 일반 규정", "other"),
        (5, 0.549, "D05 p.2", "직접 근거 (\"발끝막이판 10cm 이상\")", "direct"),
    ]
    style = {"near": (AMBER_BG, AMBER), "direct": (GREEN_BG, GREEN), "other": ("#ffffff", GRAY)}
    y0, step = py + 54, 40
    for k, (rank, score, src, judge, kind) in enumerate(rows):
        y = y0 + k * step
        bg, line = style[kind]
        c.box(36, y - 17, 888, 34, bg, line, radius=8, width=1 if kind == "other" else 2)
        c.circle(60, y, 12, "#ffffff", line if kind != "other" else MUTED, width=2)
        c.text(60, y, str(rank), 14, INK, bold=True)
        c.box(bar_x0, y - 9, score * bar_full, 18, BLUE_BG, BLUE, radius=4, width=1)
        c.text(bar_x0 + score * bar_full + 8, y, f"{score:.3f}", 15, INK, bold=True, anchor="lm")
        src_color = GREEN if kind == "direct" else INK
        c.text(515, y, src, 15, src_color, bold=True)
        c.text(578, y, judge, 15, INK, bold=kind != "other", anchor="lm")
    c.dashed(thr_x, py + 32, thr_x, y0 + 4 * step + 18, RED, width=2)
    c.text(480, py + ph - 16, "점수 차이는 0.585~0.549로 작다. 검색 결과는 근거 \"후보\"이고 원문을 열어 확인한다", 14,
           MUTED, bold=True)

    # 아래 왼쪽: 점수 읽기
    by, bh = 356, 128
    c.box(24, by, 446, bh, AMBER_BG, AMBER, radius=12, width=2)
    c.text(247, by + 22, "점수 읽기", 16, INK, bold=True)
    lines = [
        "<=> : pgvector의 코사인 거리 (0에 가까울수록 비슷)",
        "score = 1 - 거리 (1에 가까울수록 비슷)",
        "min_score 0.45 미만은 버린다 (같으면 남긴다)",
    ]
    for k, s in enumerate(lines):
        c.text(44, by + 52 + k * 28, s, 15, INK, anchor="lm")

    # 아래 오른쪽: 검색 시간
    rx = 490
    c.box(rx, by, 446, bh, GRAY_BG, GRAY, radius=12, width=2)
    c.text(rx + 223, by + 22, "느린 쪽은 검색이 아니라 질문을 벡터로 바꾸는 API 호출", 15, INK, bold=True)
    times = [
        ("질의 임베딩 (API 호출)", 650, "약 650ms", RED_BG, RED),
        ("DB 검색 (pgvector)", 7, "3~7ms", GREEN_BG, GREEN),
    ]
    for k, (label, ms, txt, bg, line) in enumerate(times):
        y = by + 62 + k * 38
        c.text(rx + 18, y, label, 14, MUTED, bold=True, anchor="lm")
        bw = max(ms * 0.28, 5)
        c.box(rx + 176, y - 10, bw, 20, bg, line, radius=4, width=1)
        c.text(rx + 176 + bw + 10, y, txt, 15, INK, bold=True, anchor="lm")
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    six_steps(out / "1215-PDF에서-검색-근거까지-여섯-단계.png")
    d05_pages(out / "1215-D05-쪽별-글자-수와-청크.png")
    rerun_hash(out / "1215-content-hash로-다시-실행하면-비용-0.png")
    live_ranking(out / "1215-Live-검색-순위와-직접-근거.png")
    print("saved to", out)
