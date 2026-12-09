"""2026.12.09 Advanced RAG Chapter 01 마무리 블로그용 그림 4장을 만든다.

사용법: python diagrams_1209b.py <출력 폴더>
그림 파일 이름은 한글로 짓는다. 그림 속 내용은 원본 TIL에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def flow(path):
    c = Board3(960, 440)
    c.text(480, 34, "적재와 질문 흐름: 개인 스키마 poc_chunks", 28, bold=True)

    c.text(24, 80, "적재", 22, BLUE, bold=True, anchor="lm")
    ing = ["PDF", "파싱\npypdfium2", "청크\n쪽 단위, 1000자\n겹침 200", "임베딩\ntext-embedding\n-3-small\n1536차원", "개인 스키마\npoc_chunks\n(pgvector)"]
    w, gap, x0, y = 160, 28, 24, 98
    for i, t in enumerate(ing):
        x = x0 + i * (w + gap)
        c.box(x, y, w, 100, BLUE_BG, BLUE, radius=12)
        c.text(x + w / 2, y + 50, t, 14, INK, bold=True)
        if i < len(ing) - 1:
            c.arrow(x + w + 2, y + 50, x + w + gap - 2, y + 50, INK, width=3, head=9)

    c.text(24, 232, "질문", 22, GREEN, bold=True, anchor="lm")
    qs = ["질문", "route", "retrieve\nTop-4, 코사인", "specialist\nChatOpenAI", "근거 인용\n답변"]
    for i, t in enumerate(qs):
        x = x0 + i * (w + gap)
        c.box(x, 250, w, 84, GREEN_BG, GREEN, radius=12)
        c.text(x + w / 2, 292, t, 15, INK, bold=True)
        if i < len(qs) - 1:
            c.arrow(x + w + 2, 292, x + w + gap - 2, 292, INK, width=3, head=9)
    c.box(24, 356, 912, 70, AMBER_BG, AMBER, radius=12)
    c.text(480, 379, "공용 DB 프로젝트에서는 개인 스키마만 쓴다", 19, INK, bold=True)
    c.text(480, 406, "강의 SQL은 public에 만들기 때문에, 개인 스키마용 SQL로 실행하고 public과 격리된 것을 확인했다", 14, INK)
    c.save(path)


def pitfalls(path):
    c = Board3(960, 480)
    c.text(480, 34, "개인 DB로 고치며 만난 함정 네 가지", 28, bold=True)

    c.text(150, 76, "문제", 15, MUTED, bold=True)
    c.text(480, 76, "내용", 15, MUTED, bold=True)
    c.text(800, 76, "해결", 15, MUTED, bold=True)

    rows = [
        ("psycopg3 거래", "열린 거래 안의 conn.transaction()은\nsavepoint만 만들어 commit이 안 된다",
         "저장 연결은\nautocommit=True", BLUE, BLUE_BG),
        ("테스트가 진짜\nDB로 샘", ".env를 읽는 코드 때문에\n테스트 9개가 실패했다",
         "service_role 키가 있으면 개인 DB 경로 끔\n→ pytest 350개 통과, DB 행 수 확인", RED, RED_BG),
        ("출력 한도", "추론 모델이 생각하는 데 다 써서\nmax_tokens 800에서 빈 답",
         "3000으로 올려 해결", AMBER, AMBER_BG),
        ("LangSmith\n변수 충돌", "LANGSMITH_AGENT_ID와\nLANGSMITH_PROJECT를\n같이 쓰면 전송 안 됨",
         "PROJECT만 쓴다\n켜짐 확인은 -ceq 'YES'", GRAY, GRAY_BG),
    ]
    for i, (name, what, fix, color, bg) in enumerate(rows):
        y = 90 + i * 86
        c.box(24, y, 912, 78, "#ffffff", "#e5e7eb", radius=10, width=1)
        c.box(34, y + 8, 232, 62, bg, color, radius=8, width=2)
        c.text(150, y + 39, name, 16, INK, bold=True)
        c.text(282, y + 39, what, 14, INK, anchor="lm")
        c.arrow(572, y + 39, 592, y + 39, INK, width=2, head=8)
        c.text(764, y + 39, fix, 14, INK, bold=True)

    c.box(24, 438, 912, 36, AMBER_BG, AMBER, radius=10)
    c.text(480, 456, "고친 뒤에는 테스트 통과만 보지 말고 DB 행 수가 그대로인지 센다", 16, INK, bold=True)
    c.save(path)


def baseline(path):
    c = Board3(960, 470)
    c.text(480, 34, "평가 기준선 (일부 실행)과 한계", 28, bold=True)

    c.box(24, 62, 440, 190, GREEN_BG, GREEN)
    c.text(244, 86, "DEV-01 단일", 20, GREEN, bold=True)
    c.text(244, 114, "안전대 착용 기준", 15, MUTED)
    c.text(244, 168, "Hit@4 1\n근거 3/3\n원문 대조 일치", 18, INK, bold=True)

    c.box(496, 62, 440, 190, GREEN_BG, GREEN)
    c.text(716, 86, "DEV-02 복합 → PASS", 20, GREEN, bold=True)
    c.text(716, 114, "고정점 2.2톤 + 죔줄 2m + 법정 검사 주기", 14, MUTED)
    c.text(716, 168, "앞 두 개: 근거대로 답함\n법정 검사 주기: 자료에 없어 보류", 17, INK, bold=True)

    c.box(24, 270, 440, 90, AMBER_BG, AMBER)
    c.text(244, 292, "관찰", 16, AMBER, bold=True)
    c.text(244, 328, "\"법정\"이 라우팅 키워드에 없어서\nprevention으로 분류 (답에는 영향 없음)", 14, INK)

    c.box(496, 270, 440, 90, RED_BG, RED)
    c.text(716, 292, "한계", 16, RED, bold=True)
    c.text(716, 328, "청크가 3개뿐이라 Top-4면 항상 전부 검색\n→ Hit@4의 변별력이 낮음", 14, INK, bold=True)

    c.box(24, 378, 912, 76, GRAY_BG, GRAY, radius=12, dash=True)
    c.text(480, 402, "일부 실행: 평가 문항 전체를 돌린 것이 아니다", 18, INK, bold=True)
    c.text(480, 432, "자료에 없는 것을 보류한 것을 PASS로 봤다", 15, INK)
    c.save(path)


def properties(path):
    c = Board3(960, 420)
    c.text(480, 34, "검색, 생성, 유사도의 성질", 28, bold=True)

    cols = [
        ("검색", "거의 결정적", "같은 질문을 두 경로로 보내도\n순위는 같았고\n유사도 차이는 0.0002", BLUE, BLUE_BG),
        ("생성", "매번 다름", "같은 질문에서\n답 문장만 달랐다", AMBER, AMBER_BG),
        ("유사도", "정답 확률이 아님", "질문과의 거리 점수일 뿐이다", RED, RED_BG),
    ]
    w, gap, x0, y0, h = 288, 24, 24, 66, 246
    for i, (name, tag, body, color, bg) in enumerate(cols):
        x = x0 + i * (w + gap)
        cx = x + w / 2
        c.box(x, y0, w, h, bg, color)
        c.text(cx, y0 + 34, name, 26, color, bold=True)
        c.box(x + 24, y0 + 66, w - 48, 40, "#ffffff", color, radius=8, width=2)
        c.text(cx, y0 + 86, tag, 18, INK, bold=True)
        c.text(cx, y0 + 168, body, 16, INK)

    c.box(24, 330, 912, 74, AMBER_BG, AMBER, radius=12)
    c.text(480, 354, "기준선은 \"돌아간다\"가 아니다", 21, INK, bold=True)
    c.text(480, 384, "다시 돌려도 같은 결과가 나오고, 무엇을 확인했는지 말할 수 있어야 한다", 16, INK)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    flow(out / "1209b-적재와-질문-흐름.png")
    pitfalls(out / "1209b-개인-DB-함정-네-가지.png")
    baseline(out / "1209b-평가-기준선과-한계.png")
    properties(out / "1209b-검색-생성-유사도의-성질.png")
    print("saved to", out)
