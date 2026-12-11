"""2026.12.11 Advanced RAG Chapter 03 (2)(임베딩 점수, 적재 판단 순서와 상태, T2 튜터 시연) 블로그용 그림 4장을 만든다.

사용법: python diagrams_1211c.py <출력 폴더>
그림 파일 이름은 한글로 짓는다. 그림 속 내용은 원본 TIL에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def embedding_cosine(path):
    c = Board3(960, 460)
    c.text(480, 34, "8차원 설문지 임베딩과 코사인 점수 (STEP 10·11)", 26, bold=True)
    c.text(480, 64, "학습용 가짜 임베딩이다. 진짜 모델은 질문이 1536개다", 16, RED, bold=True)

    words = ["안전대", "실제 수량", "필요 수량", "관리 절차", "8개", "10개", "기록", "확인"]
    doc = [1, 1, 0, 0, 1, 0, 0, 0]
    qry = [1, 1, 0, 0, 0, 0, 0, 0]
    x0, cw, gap = 150, 92, 6
    # 머리줄
    c.text(24 + 52, 108, "설문지", 16, MUTED, bold=True)
    for i, w in enumerate(words):
        x = x0 + i * (cw + gap)
        c.box(x, 88, cw, 40, GRAY_BG, GRAY, radius=8, width=2)
        c.text(x + cw / 2, 108, w, 15, INK, bold=True)
    for r, (label, vec) in enumerate([("문서", doc), ("질문", qry)]):
        y = 136 + r * 44
        c.text(24 + 52, y + 19, label, 18, INK, bold=True)
        for i, v in enumerate(vec):
            x = x0 + i * (cw + gap)
            both = doc[i] == 1 and qry[i] == 1
            if both:
                c.box(x, y, cw, 38, GREEN_BG, GREEN, radius=8, width=3)
            elif v:
                c.box(x, y, cw, 38, BLUE_BG, BLUE, radius=8, width=2)
            else:
                c.box(x, y, cw, 38, "#ffffff", "#e5e7eb", radius=8, width=2)
            c.text(x + cw / 2, y + 19, str(v), 20, INK if v else MUTED, bold=bool(v))
    c.text(480, 236, "초록 칸 = 문서와 질문이 함께 1인 칸 (겹치는 칸 2개)", 15, GREEN, bold=True)

    # 왼쪽: 계산식
    py, ph = 254, 130
    c.box(24, py, 450, ph, "#ffffff", "#e5e7eb", radius=12, width=2)
    c.text(249, py + 22, "코사인 계산", 18, INK, bold=True)
    c.text(249, py + 52, "겹치는 칸 수 ÷ (√질문의 1 개수 × √문서의 1 개수)", 15, INK)
    c.text(249, py + 80, "FALL-01 = 2 ÷ (√2 × √3) = 0.8165", 18, INK, bold=True)
    c.text(249, py + 110, "거리 = 1 - 유사도", 15, MUTED, bold=True)

    # 오른쪽: search 결과
    rx, rw = 494, 442
    c.box(rx, py, rw, ph, "#ffffff", "#e5e7eb", radius=12, width=2)
    c.text(rx + rw / 2, py + 22, "search \"안전대 실제 수량\" 결과", 18, INK, bold=True)
    rows = [("FALL-01", 0.8165, GREEN, "0.8165"), ("FALL-02", 0.4082, AMBER, "0.4082")]
    for i, (n, v, col, lab) in enumerate(rows):
        y = py + 42 + i * 28
        c.text(rx + 16, y + 11, n, 15, INK, bold=True, anchor="lm")
        c.box(rx + 94, y, v * 250, 22, col, col, radius=4, width=1)
        c.text(rx + 94 + v * 250 + 10, y + 11, lab, 16, INK, bold=True, anchor="lm")
    y = py + 42 + 2 * 28
    c.text(rx + 16, y + 11, "MGMT-01", 15, INK, bold=True, anchor="lm")
    c.text(rx + 94, y + 11, "직접 계산 0.0, 결과에 없음", 15, MUTED, anchor="lm")

    # 아래 경고
    c.box(24, 398, 912, 52, AMBER_BG, AMBER, radius=12)
    c.text(480, 417, "점수가 높다 ≠ 정답 근거다", 19, INK, bold=True)
    c.text(480, 438, "\"안전대\"만 겹친 FALL-02(필요 수량)도 2위로 나왔고, \"안전대 수량\"이면 0.577로 동점이 된다", 15, INK)
    c.save(path)


def ingest_flow(path):
    c = Board3(960, 480)
    c.text(480, 34, "적재 판단 순서 ①~④ (STEP 12·13)", 28, bold=True)

    lw, rx, rw = 410, 500, 436
    y0, h, gap = 62, 70, 24
    rows = [
        ("① 파일 지문(sha256)을\n본 적 있나?", "DUPLICATE", "자르기·임베딩 안 함, 호출 0", GRAY, GRAY_BG, "예"),
        ("② 같은 문서 이름표의\nACTIVE 판이 있나?", "VERSION_CHANGE_DEFERRED", "보류, 기록도 안 만듦", AMBER, AMBER_BG, "예"),
        ("③ 처음 보는 키,\n또는 이전 판이 내려간 키", "NEW_DOCUMENT / NEW_VERSION", "PROCESSING → 자르기 →\n임베딩(문서당 1번) → 저장", BLUE, BLUE_BG, ""),
        ("④ 전부 저장했나?", "ACTIVE / FAILED", "전부 저장 → ACTIVE, 실패 → FAILED", GREEN, GREEN_BG, ""),
    ]
    for i, (q, code, sub, col, bg, yes) in enumerate(rows):
        y = y0 + i * (h + gap)
        c.box(24, y, lw, h, "#ffffff", INK, radius=12, width=2)
        c.text(24 + lw / 2, y + h / 2, q, 18, INK, bold=True)
        c.box(rx, y, rw, h, bg, col, radius=12, width=2)
        two = "\n" in sub
        c.text(rx + rw / 2, y + (19 if two else 24), code, 19, INK, bold=True)
        c.text(rx + rw / 2, y + (47 if two else 52), sub, 15, INK)
        if yes:
            c.arrow(24 + lw + 6, y + h / 2, rx - 6, y + h / 2, INK, width=3, head=10)
            c.text(24 + lw + (rx - 24 - lw) / 2, y + h / 2 - 14, yes, 15, INK, bold=True)
        else:
            c.arrow(24 + lw + 6, y + h / 2, rx - 6, y + h / 2, INK, width=3, head=10)
        if i < 3:
            c.down_arrow(24 + lw / 2, y + h + 3, y + h + gap - 3, INK, width=3, head=10)
            if yes:
                c.text(24 + lw / 2 + 40, y + h + gap / 2, "아니오", 14, INK, bold=True)

    c.box(24, 424, 912, 44, AMBER_BG, AMBER, radius=12)
    c.text(480, 446, "결과 코드(이번에 무슨 일)와 상태(지금 처지)는 다른 것이다", 18, INK, bold=True)
    c.save(path)


def state_and_swap(path):
    c = Board3(960, 500)
    c.text(480, 34, "상태별 검색 가능 여부와 v1 → v2 교체 (STEP 13)", 26, bold=True)

    # 상태 띠
    c.box(24, 60, 570, 76, RED_BG, RED, radius=12)
    c.text(309, 80, "검색 안 됨", 17, RED, bold=True)
    names = ["PROCESSING", "FAILED", "REVOKED"]
    cw, cg = 168, 12
    cx0 = 24 + (570 - (3 * cw + 2 * cg)) / 2
    for i, n in enumerate(names):
        x = cx0 + i * (cw + cg)
        c.box(x, 94, cw, 30, "#ffffff", RED, radius=8, width=2)
        c.text(x + cw / 2, 109, n, 16, INK, bold=True)
    c.box(614, 60, 322, 76, GREEN_BG, GREEN, radius=12)
    c.text(775, 80, "검색 됨 (이것만)", 17, GREEN, bold=True)
    c.box(692, 94, 166, 30, "#ffffff", GREEN, radius=8, width=2)
    c.text(775, 109, "ACTIVE", 16, INK, bold=True)

    c.text(480, 160, "STEP 13: 같은 문서의 v1을 v2로 바꿔 본 네 번", 19, INK, bold=True)
    steps = [
        ("① v2 시도", "VERSION_CHANGE_DEFERRED, doc_id null", "호출 0", GRAY, GRAY_BG, False),
        ("② v1 내림", "v1 REVOKED", "-", AMBER, AMBER_BG, True),
        ("③ v2 다시", "NEW_VERSION, v2 ACTIVE, 2조각", "호출 1", GREEN, GREEN_BG, False),
        ("④ v1 다시", "DUPLICATE, v1 REVOKED 유지", "호출 0", GRAY, GRAY_BG, False),
    ]
    y0, h, gap = 180, 46, 8
    for i, (a, res, call, col, bg, gapnote) in enumerate(steps):
        y = y0 + i * (h + gap)
        c.box(24, y, 912, h, bg, col, radius=10, width=2)
        c.text(40, y + h / 2, a, 18, INK, bold=True, anchor="lm")
        c.text(176, y + h / 2, res, 17, INK, anchor="lm")
        if gapnote:
            c.text(500, y + h / 2, "이 순간 ACTIVE 판이 없다", 16, RED, bold=True, anchor="lm")
        chip_w = 90
        c.box(936 - 14 - chip_w, y + 8, chip_w, h - 16, "#ffffff", col, radius=8, width=2)
        c.text(936 - 14 - chip_w / 2, y + h / 2, call, 16, INK, bold=True)
    ys = y0 + 4 * (h + gap) - gap
    c.text(480, ys + 24, "마지막 검색 결과는 [\"SYN3-RAILING@v2\"]만 나온다", 17, INK, bold=True)

    c.box(24, 438, 912, 50, AMBER_BG, AMBER, radius=12)
    c.text(480, 456, "한계: 판이 섞이는 것은 막지만, 중단 없는 교체는 보장하지 않는다", 17, INK, bold=True)
    c.text(480, 477, "REVOKED 조각은 지우지 않고 검색에서만 뺀다", 15, INK)
    c.save(path)


def tutor_roles(path):
    c = Board3(960, 460)
    c.text(480, 34, "T2 튜터 시연: 열쇠를 역할별로 나눈다", 28, bold=True)
    c.text(480, 64, "직접 실행한 것이 아니라 튜터님 시연을 읽은 것", 17, RED, bold=True)

    w, gap, x0, y0, h = 288, 24, 24, 86, 100
    roles = [
        ("테이블 주인", "로그인 불가", GRAY, GRAY_BG),
        ("Indexer", "적재 함수만", BLUE, BLUE_BG),
        ("Query", "match_v2만", GREEN, GREEN_BG),
    ]
    for i, (n, sub, col, bg) in enumerate(roles):
        x = x0 + i * (w + gap)
        c.box(x, y0, w, h, bg, col)
        c.text(x + w / 2, y0 + 36, n, 24, INK, bold=True)
        c.text(x + w / 2, y0 + 72, sub, 18, INK)

    qx = x0 + 2 * (w + gap) + w / 2
    c.down_arrow(qx, y0 + h + 4, y0 + h + 40, GREEN, width=3, head=11)
    c.box(x0 + 2 * (w + gap), 230, w, 66, "#ffffff", GREEN, radius=12, width=2)
    c.text(qx, 252, "Vercel", 20, INK, bold=True)
    c.text(qx, 278, "Query 열쇠만 둔다", 17, INK)
    c.arrow(x0 + 2 * (w + gap) - 6, 263, x0 + 2 * (w + gap) - 34, 263, INK, width=3, head=10)
    c.box(24, 230, 2 * w + gap - 40 + 6, 66, GREEN_BG, GREEN)
    c.text(24 + (2 * w + gap - 34) / 2, 252, "그래서 열쇠가 새도", 19, INK, bold=True)
    c.text(24 + (2 * w + gap - 34) / 2, 280, "쓰기와 삭제가 안 된다", 19, INK, bold=True)

    # 시연 수치
    sy = 316
    c.box(24, sy, 444, 126, "#ffffff", "#e5e7eb", radius=12, width=2)
    c.text(246, sy + 24, "실제 Supabase 확인", 18, INK, bold=True)
    c.text(246, sy + 76, "사전 13/13  ·  사후 22/22\n권한 시험 39/39\n다른 스키마 접근은 42501로 거부", 16, INK)
    c.box(492, sy, 444, 126, "#ffffff", "#e5e7eb", radius=12, width=2)
    c.text(714, sy + 24, "적재 시연", 18, INK, bold=True)
    c.text(714, sy + 76, "D18 3조각 + D13·D05·D12 6·4·4 = 17조각\n다시 실행하면 모두 DUPLICATE, 요청 0\n비용 상한은 약 $0.0005", 16, INK)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    embedding_cosine(out / "1211c-8차원-임베딩과-코사인-점수.png")
    ingest_flow(out / "1211c-적재-판단-순서-흐름도.png")
    state_and_swap(out / "1211c-상태별-검색-가능-여부와-v1-v2-교체.png")
    tutor_roles(out / "1211c-튜터-시연-역할-분리.png")
    print("saved to", out)
