"""2026.12.07 하이브리드 검색(BM25, RRF, EnsembleRetriever) 블로그용 그림 4장을 만든다.

사용법: python diagrams_1207.py <출력 폴더>
그림 파일 이름은 한글로 짓는다. 그림 속 내용은 원본 TIL에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def bm25_vs_vector(path):
    c = Board3(960, 410)
    c.text(480, 34, "검색 방식별로 잘 찾는 것", 28, bold=True)

    w, x0, y0, h = 444, 24, 66, 244
    cols = [
        ("BM25", "찾는 기준: 단어(글자)가 같은가",
         "VPN-01 같은 고유 코드,\n약어, 모델명", "표현만 다른\n같은 의미", BLUE, BLUE_BG),
        ("벡터 검색", "찾는 기준: 의미가 가까운가",
         "말을 바꿔 물은 질문", "코드·고유명사의\n정확한 일치", GREEN, GREEN_BG),
    ]
    for i, (name, basis, strong, weak, color, bg) in enumerate(cols):
        x = x0 + i * (w + 48)
        cx = x + w / 2
        c.box(x, y0, w, h, bg, color)
        c.text(cx, y0 + 32, name, 26, color, bold=True)
        c.text(cx, y0 + 66, basis, 17, INK)
        c.text(cx, y0 + 98, "강한 질문", 13, MUTED, bold=True)
        c.box(x + 20, y0 + 110, w - 40, 54, "#ffffff", GREEN, radius=10, width=2)
        c.text(cx, y0 + 137, strong, 16, INK, bold=True)
        c.text(cx, y0 + 182, "약한 질문", 13, MUTED, bold=True)
        c.box(x + 20, y0 + 192, w - 40, 44, "#ffffff", RED, radius=10, width=2)
        c.text(cx, y0 + 214, weak, 15, INK, bold=True)
    c.text(480, y0 + h / 2, "↔", 30, INK, bold=True)

    c.box(24, 326, 912, 66, AMBER_BG, AMBER, radius=12)
    c.text(480, 348, "약한 곳이 서로 다르다", 21, INK, bold=True)
    c.text(480, 374, "한쪽만 쓰면 다른 쪽이 놓치는 문서가 생기므로, 두 결과를 합치는 것이 하이브리드 검색이다", 16, INK)
    c.save(path)


def rrf_flow(path):
    c = Board3(960, 440)
    c.text(480, 34, "RRF: 점수를 버리고 순위만 합친다", 28, bold=True)

    # 1열: 두 검색 결과 목록
    c.box(24, 68, 240, 112, BLUE_BG, BLUE)
    c.text(144, 98, "BM25 결과 목록", 19, BLUE, bold=True)
    c.text(144, 138, "점수 0~수십", 17, INK)
    c.box(24, 198, 240, 112, GREEN_BG, GREEN)
    c.text(144, 228, "벡터 검색 결과 목록", 19, GREEN, bold=True)
    c.text(144, 268, "코사인 유사도 0~1", 17, INK)
    c.vec(268, 124, 322, 160, INK, width=3, head=10)
    c.vec(268, 254, 322, 218, INK, width=3, head=10)

    # 2열: 점수 대신 순위
    c.box(326, 68, 316, 242, AMBER_BG, AMBER)
    c.text(484, 96, "점수 체계가 달라서\n그대로 더할 수 없다", 17, INK, bold=True)
    c.text(484, 146, "각 목록에서의 순위(등수)만 쓴다", 16, INK)
    c.box(342, 174, 284, 56, "#ffffff", AMBER, radius=10, width=2)
    c.text(484, 202, "Σ 1 / (상수 + 순위)", 22, INK, bold=True)
    c.text(484, 256, "문서가 나온 모든 목록에 대해 합산", 15, INK)
    c.text(484, 284, "(해설 표기는 1/(순위+k))", 14, MUTED)
    c.arrow(646, 189, 692, 189, INK, width=3, head=10)

    # 3열: 결과
    c.box(696, 68, 240, 242, GREEN_BG, GREEN)
    c.text(816, 104, "합쳐진\n하나의 순위표", 19, GREEN, bold=True)
    c.text(816, 190, "두 목록 모두에서\n높은 순위에 있는\n문서가 위로 올라간다", 16, INK)
    c.text(816, 262, "글자 수, DB 응답 시간,\n각도 절댓값은 기준 아님", 14, MUTED)

    c.box(24, 330, 912, 92, AMBER_BG, AMBER, radius=12)
    c.text(480, 352, "RRF의 k ≠ Top-k의 k", 21, INK, bold=True)
    c.text(480, 382, "RRF의 k는 순위에 더하는 상수다 (프로젝트 1일차 글에서는 60, 1/(60+순위))", 16, INK)
    c.text(480, 406, "이름만 같고 다른 값이다", 15, MUTED)
    c.save(path)


def weights_compare(path):
    c = Board3(960, 450)
    c.text(480, 34, "\"VPN-01 오류코드 대처법\" 질문의 BM25 : 벡터 가중치", 25, bold=True)

    bx, bw = 320, 616
    rows = [
        ("정답", "BM25를 0.7~0.8로 높임", GREEN, GREEN_BG, 0.8, "예: 0.8 : 0.2"),
        ("내가 고른 답 (오답)", "BM25 0, 벡터 1.0", RED, RED_BG, 0.0, "정확 일치 단서를 버린다"),
    ]
    for i, (tag, desc, color, bg, bm, cap) in enumerate(rows):
        y = 64 + i * 112
        c.box(24, y, 276, 98, bg, color)
        c.text(162, y + 28, tag, 18, color, bold=True)
        c.text(162, y + 62, desc, 16, INK, bold=True)
        c.box(bx, y, bw, 98, "#ffffff", "#e5e7eb", radius=10, width=1)
        by, bh = y + 12, 48
        if bm > 0:
            w1 = (bw - 24) * bm
            c.box(bx + 12, by, w1, bh, BLUE_BG, BLUE, radius=8, width=2)
            c.text(bx + 12 + w1 / 2, by + bh / 2, "BM25 %.1f" % bm, 18, BLUE, bold=True)
            w2 = (bw - 24) - w1
            c.box(bx + 12 + w1, by, w2, bh, GREEN_BG, GREEN, radius=8, width=2)
            c.text(bx + 12 + w1 + w2 / 2, by + bh / 2, "벡터 %.1f" % (1 - bm), 16, GREEN, bold=True)
        else:
            c.box(bx + 12, by, bw - 24, bh, GREEN_BG, GREEN, radius=8, width=2)
            c.text(bx + bw / 2, by + bh / 2, "벡터 1.0 (BM25는 반영되지 않음)", 18, GREEN, bold=True)
        c.text(bx + bw / 2, y + 80, cap, 14, MUTED)
        if bm == 0:
            c.cross(24 + 276 - 22, y + 24, 12, RED)

    c.box(24, 296, 912, 134, AMBER_BG, AMBER, radius=12)
    c.text(480, 322, "코드는 글자가 100% 일치해야 식별된다", 21, INK, bold=True)
    c.text(480, 354, "벡터 검색은 의미가 비슷하면 잘 찾지만 VPN-01 같은 코드는 정확 일치가 가장 강한 단서다", 15, INK)
    c.text(480, 380, "말을 바꿔 묻는 질문이면 벡터 가중치를 올리는 쪽이 자연스럽다 (해설에 없는 내 추론)", 15, INK)
    c.text(480, 406, "0.7~0.8은 교안의 권장 예시이고, 최적값은 측정해서 정한다", 15, INK)
    c.save(path)


def ensemble_structure(path):
    c = Board3(960, 430)
    c.text(480, 34, "EnsembleRetriever: 여러 검색기를 가중치로 합친다", 27, bold=True)

    # 질문
    c.box(24, 120, 190, 130, GRAY_BG, GRAY)
    c.text(119, 146, "질문", 13, MUTED, bold=True)
    c.text(119, 196, "VPN-01\n오류코드 대처법", 16, INK, bold=True)

    # 검색기 둘
    c.box(264, 66, 240, 112, BLUE_BG, BLUE)
    c.text(384, 96, "BM25 검색기", 19, BLUE, bold=True)
    c.text(384, 138, "weights 0.8\n(개념 이해용 예시)", 15, INK)
    c.box(264, 192, 240, 112, GREEN_BG, GREEN)
    c.text(384, 222, "PostgreSQL 벡터 검색기", 18, GREEN, bold=True)
    c.text(384, 264, "weights 0.2\nas_retriever()도 가능", 15, INK)
    c.vec(218, 170, 260, 128, INK, width=3, head=10)
    c.vec(218, 200, 260, 248, INK, width=3, head=10)

    # 결합
    c.box(560, 66, 224, 238, AMBER_BG, AMBER)
    c.text(672, 98, "EnsembleRetriever", 19, INK, bold=True)
    c.text(672, 158, "독립된 검색기의\n결과를 받아\n가중치에 따라\n한 순위표로 합침", 16, INK)
    c.box(576, 228, 192, 60, "#ffffff", AMBER, radius=10, width=2)
    c.text(672, 258, "weights=[0.8, 0.2]", 16, INK, bold=True)
    c.vec(508, 122, 556, 160, INK, width=3, head=10)
    c.vec(508, 248, 556, 210, INK, width=3, head=10)

    # 결과
    c.arrow(788, 185, 824, 185, INK, width=3, head=10)
    c.box(828, 130, 108, 110, GREEN_BG, GREEN)
    c.text(882, 185, "하나의\n순위표", 17, GREEN, bold=True)

    c.box(24, 326, 912, 84, AMBER_BG, AMBER, radius=12)
    c.text(480, 352, "코드에서는 영어 클래스 이름 그대로 써야 동작한다", 20, INK, bold=True)
    c.text(480, 382, "한글 표기 \"앙상블리트리버\"가 아니라 EnsembleRetriever (LangChain, 실행해 본 코드는 아님)", 16, INK)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    bm25_vs_vector(out / "1207-BM25와-벡터-검색의-강약.png")
    rrf_flow(out / "1207-RRF는-점수-대신-순위를-합친다.png")
    weights_compare(out / "1207-고유-코드-질문의-가중치.png")
    ensemble_structure(out / "1207-EnsembleRetriever-구조.png")
    print("saved to", out)
