"""2026.12.08 질의 라우팅 퀴즈 글 블로그용 그림 4장을 만든다.

사용법: python diagrams_1208a.py <출력 폴더>
그림 파일 이름은 한글로 짓는다. 그림 속 내용은 원본 TIL에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def router_flow(path):
    c = Board3(960, 380)
    c.text(480, 34, "질의 라우팅: Router가 검색기를 먼저 고른다", 28, bold=True)

    # 질문
    c.box(24, 120, 170, 100, GRAY_BG, GRAY)
    c.text(109, 170, "사용자\n질문", 20, INK, bold=True)
    c.arrow(198, 170, 262, 170, INK, width=3, head=10)

    # Router
    c.box(266, 100, 250, 140, AMBER_BG, AMBER)
    c.text(391, 134, "Router", 24, INK, bold=True)
    c.text(391, 182, "질문의 의도를\n분석해서 분기", 17, INK)

    # 두 갈래
    c.vec(520, 150, 640, 98, INK, width=3, head=12)
    c.vec(520, 190, 640, 242, INK, width=3, head=12)

    c.box(644, 60, 292, 80, BLUE_BG, BLUE)
    c.text(790, 88, "BM25", 22, BLUE, bold=True)
    c.text(790, 118, "키워드 검색", 17, INK)

    c.box(644, 200, 292, 80, GREEN_BG, GREEN)
    c.text(790, 228, "Vector", 22, GREEN, bold=True)
    c.text(790, 258, "의미 검색", 17, INK)

    c.box(24, 304, 912, 56, AMBER_BG, AMBER, radius=12)
    c.text(480, 332, "질문을 검색 엔진에 바로 넘기지 않고, 분류기가 먼저 가장 적합한 검색기로 보낸다", 17, INK, bold=True)
    c.save(path)


def question_types(path):
    c = Board3(960, 440)
    c.text(480, 34, "질문 유형별로 유리한 검색기", 28, bold=True)

    c.text(150, 78, "질문 유형", 15, MUTED, bold=True)
    c.text(430, 78, "유리한 검색기", 15, MUTED, bold=True)
    c.text(730, 78, "이유", 15, MUTED, bold=True)

    rows = [
        ("고유명사, 조항 번호,\n일련번호", "BM25", "글자가 그대로\n일치해야 한다", BLUE, BLUE_BG),
        ("표현만 다르고\n의미는 같은 질문", "벡터", "BM25는 어휘 불일치로\n놓친다", GREEN, GREEN_BG),
    ]
    for i, (q, who, why, color, bg) in enumerate(rows):
        y = 92 + i * 106
        c.box(24, y, 912, 96, "#ffffff", "#e5e7eb", radius=10, width=1)
        c.box(36, y + 10, 230, 76, GRAY_BG, "#e5e7eb", radius=8, width=1)
        c.text(151, y + 48, q, 18, INK, bold=True)
        c.arrow(272, y + 48, 322, y + 48, INK, width=2, head=8)
        c.box(330, y + 10, 200, 76, bg, color, radius=8, width=2)
        c.text(430, y + 48, who, 26, color, bold=True)
        c.arrow(536, y + 48, 566, y + 48, INK, width=2, head=8)
        c.text(740, y + 48, why, 18, INK)

    c.box(24, 316, 912, 104, AMBER_BG, AMBER, radius=12)
    c.text(480, 346, "어휘 불일치(Vocabulary Mismatch)", 21, INK, bold=True)
    c.text(480, 376, "의미는 같은데 글자 표기가 달라서 BM25가 문서를 못 찾는 현상", 17, INK)
    c.text(480, 404, "임베딩은 고유 식별자나 특수 코드를 평균적인 의미로 흡수해 버릴 수 있다", 16, INK)
    c.save(path)


def gathertown_result(path):
    c = Board3(960, 420)
    c.text(480, 34, "실습 결과: 고유명사형 질문은 BM25로 갔다", 28, bold=True)

    y0, h = 70, 150
    items = [
        (24, 200, "입력 질문", "\"개더타운\n접속 일정\"", GRAY, GRAY_BG),
        (268, 200, "route_and_retrieve", "라우터가\nBM25를 선택", AMBER, AMBER_BG),
        (512, 200, "BM25 검색", "고유명사를\n글자 그대로 일치", BLUE, BLUE_BG),
        (756, 180, "결과", "원본 문서를\n정확히 가져옴", GREEN, GREEN_BG),
    ]
    for i, (x, w, head, body, color, bg) in enumerate(items):
        c.box(x, y0, w, h, bg, color)
        c.text(x + w / 2, y0 + 34, head, 17, color if color != GRAY else INK, bold=True)
        c.text(x + w / 2, y0 + 92, body, 18, INK, bold=True)
        if i < 3:
            c.arrow(x + w + 4, y0 + h / 2, x + w + 40, y0 + h / 2, INK, width=3, head=10)

    c.box(24, 250, 912, 150, GRAY_BG, GRAY, radius=12)
    c.text(480, 278, "이번 실습 코드에 구현되어 있지 않은 것", 20, INK, bold=True)
    c.box(70, 304, 360, 66, "#ffffff", RED, radius=8, width=2)
    c.text(250, 337, "하이브리드 검색", 19, INK, bold=True)
    c.box(530, 304, 360, 66, "#ffffff", RED, radius=8, width=2)
    c.text(710, 337, "크로스 인코더 재순위화", 19, INK, bold=True)
    c.text(480, 386, "하이브리드는 전날 글에서 개념으로만 다뤘다", 15, MUTED)
    c.save(path)


def ensemble_vs_routing(path):
    c = Board3(960, 440)
    c.text(480, 34, "앙상블은 모두 쓰고, 라우팅은 먼저 고른다", 28, bold=True)

    # 열 머리글
    c.box(190, 64, 360, 44, BLUE_BG, BLUE, radius=10, width=2)
    c.text(370, 86, "EnsembleRetriever (전날 글)", 17, BLUE, bold=True)
    c.box(570, 64, 366, 44, GREEN_BG, GREEN, radius=10, width=2)
    c.text(753, 86, "질의 라우팅 (오늘)", 17, GREEN, bold=True)

    rows = [
        ("방식", "여러 검색기를 모두 쓰고\n순위를 합친다", "질문에 맞는 검색기를\n먼저 고른다"),
        ("조절하는 것", "weights", "라우터의 분류 기준"),
        ("비용", "검색기를 매번\n모두 호출", "선택한 검색기만\n호출"),
    ]
    for i, (label, a, b) in enumerate(rows):
        y = 120 + i * 78
        c.box(24, y, 912, 70, "#ffffff", "#e5e7eb", radius=10, width=1)
        c.box(34, y + 8, 146, 54, GRAY_BG, "#e5e7eb", radius=8, width=1)
        c.text(107, y + 35, label, 17, INK, bold=True)
        c.text(370, y + 35, a, 17, INK)
        c.text(753, y + 35, b, 17, INK)

    c.box(24, 362, 912, 62, AMBER_BG, AMBER, radius=12)
    c.text(480, 383, "두 방식은 서로 배타적이지 않다 (내 정리, 퀴즈 해설에 없는 내용)", 18, INK, bold=True)
    c.text(480, 409, "어느 쪽이 더 나은지는 이 자료로는 알 수 없고, 검색 실패 분석 같은 평가로 확인해야 한다", 15, INK)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    router_flow(out / "1208a-Router가-검색기를-고르는-흐름.png")
    question_types(out / "1208a-질문-유형별-유리한-검색기.png")
    gathertown_result(out / "1208a-개더타운-실습-라우팅-결과.png")
    ensemble_vs_routing(out / "1208a-앙상블과-라우팅-비교.png")
    print("saved to", out)
