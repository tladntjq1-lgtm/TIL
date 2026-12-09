"""2026.12.09 질의 라우팅 복습(else 분기) 퀴즈 글 블로그용 그림 3장을 만든다.

사용법: python diagrams_1209a.py <출력 폴더>
그림 파일 이름은 한글로 짓는다. 그림 속 내용은 원본 TIL에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def strategy_table(path):
    c = Board3(960, 400)
    c.text(480, 34, "질의 유형별 적합한 검색 전략", 28, bold=True)

    c.text(150, 78, "질의 유형", 15, MUTED, bold=True)
    c.text(430, 78, "적합한 검색 전략", 15, MUTED, bold=True)
    c.text(740, 78, "이유", 15, MUTED, bold=True)

    rows = [
        ("고유명사,\n단순 키워드형", "키워드 검색\n(BM25)", "형태 그대로 일치", BLUE, BLUE_BG),
        ("일상 구어체, 동의어,\n상황 묘사 (의미 탐색형)", "벡터 검색\n(Vector)", "단어가 달라도\n문맥 의도를 파악", GREEN, GREEN_BG),
    ]
    for i, (q, who, why, color, bg) in enumerate(rows):
        y = 92 + i * 106
        c.box(24, y, 912, 96, "#ffffff", "#e5e7eb", radius=10, width=1)
        c.box(36, y + 10, 230, 76, GRAY_BG, "#e5e7eb", radius=8, width=1)
        c.text(151, y + 48, q, 18, INK, bold=True)
        c.arrow(272, y + 48, 322, y + 48, INK, width=2, head=8)
        c.box(330, y + 10, 200, 76, bg, color, radius=8, width=2)
        c.text(430, y + 48, who, 22, color, bold=True)
        c.arrow(536, y + 48, 566, y + 48, INK, width=2, head=8)
        c.text(740, y + 48, why, 18, INK)

    c.box(24, 312, 912, 62, GRAY_BG, GRAY, radius=12)
    c.text(480, 333, "교안에 제시된 전략이 아닌 것", 17, INK, bold=True)
    c.text(480, 358, "캐시 기반 검색, 정규표현식 매칭", 17, INK)
    c.save(path)


def else_branch(path):
    c = Board3(960, 470)
    c.text(480, 34, "decision에 bm25가 있는지로 갈린다", 28, bold=True)

    # decision
    c.box(24, 120, 200, 110, AMBER_BG, AMBER)
    c.text(124, 152, "decision", 22, INK, bold=True)
    c.text(124, 196, "라우터가 반환한\n문자열", 16, INK)
    c.arrow(228, 175, 276, 175, INK, width=3, head=10)

    # 조건 상자
    c.box(280, 130, 230, 90, GRAY_BG, GRAY)
    c.text(395, 164, "\"bm25\" in decision", 18, INK, bold=True)
    c.text(395, 196, "포함되어 있는가?", 16, INK)

    # 갈래
    c.vec(514, 160, 620, 108, INK, width=3, head=12)
    c.vec(514, 190, 620, 252, INK, width=3, head=12)
    c.text(556, 118, "if (있다)", 15, BLUE, bold=True)
    c.text(556, 250, "else (없다)", 15, GREEN, bold=True)

    c.box(624, 60, 312, 90, BLUE_BG, BLUE)
    c.text(780, 92, "BM25 검색기 호출", 20, BLUE, bold=True)
    c.text(780, 126, "(개념 이해용 예시)", 15, INK)

    c.box(624, 208, 312, 90, GREEN_BG, GREEN)
    c.text(780, 240, "vector_retriever 호출", 20, GREEN, bold=True)
    c.text(780, 274, "bm25가 아닌 모든 결과(예: vector)", 15, INK)

    c.box(24, 330, 912, 120, AMBER_BG, AMBER, radius=12)
    c.text(480, 358, "개념 이해용 예시, 실제 교안 코드가 아님", 20, INK, bold=True)
    c.text(480, 392, "해설 문장을 바탕으로 구조를 그린 것이다", 16, INK)
    c.text(480, 422, "전날 글의 \"개더타운 접속 일정\"이 BM25로 갔던 것은 if 쪽으로 간 경우다", 16, INK)
    c.save(path)


def wrong_answer(path):
    c = Board3(960, 440)
    c.text(480, 34, "5번 오답: 함수 이름과 검색기 변수 이름", 28, bold=True)

    # 바깥 함수 상자
    c.box(24, 66, 600, 230, GRAY_BG, GRAY)
    c.text(40, 90, "route_and_retrieve  (함수 이름 = 전체 흐름)", 18, INK, bold=True, anchor="lm")
    c.box(60, 118, 528, 56, "#ffffff", "#e5e7eb", radius=8, width=1)
    c.text(324, 146, "if \"bm25\" in decision:  BM25 검색기 호출", 17, INK)
    c.box(60, 190, 528, 90, GREEN_BG, GREEN, radius=8, width=3)
    c.text(324, 214, "else:  'bm25'가 없으면 여기로", 17, INK)
    c.text(324, 252, "vector_retriever  (호출되는 검색기 변수)", 18, GREEN, bold=True)

    # 답 비교
    c.box(656, 66, 280, 104, RED_BG, RED)
    c.text(796, 92, "내가 쓴 답", 15, MUTED, bold=True)
    c.text(796, 128, "route_and_retrieve\n(함수 이름)", 17, RED, bold=True)

    c.box(656, 192, 280, 104, GREEN_BG, GREEN)
    c.text(796, 218, "정답", 15, MUTED, bold=True)
    c.text(796, 254, "vector_retriever\n(검색기 변수)", 17, GREEN, bold=True)

    c.box(24, 322, 912, 98, AMBER_BG, AMBER, radius=12)
    c.text(480, 350, "질문이 묻는 것은 else 분기에서 호출되는 검색기 변수의 이름", 19, INK, bold=True)
    c.text(480, 386, "문제를 끝까지 읽고 \"무엇의 이름을 묻는가\"를 먼저 확인한다", 17, INK)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    strategy_table(out / "1209a-질의-유형별-적합한-검색-전략.png")
    else_branch(out / "1209a-else-분기와-vector_retriever.png")
    wrong_answer(out / "1209a-5번-오답-함수-이름-vs-검색기-변수.png")
    print("saved to", out)
