"""2026.12.11 RAG 오류 유형 퀴즈 글 블로그용 그림 4장을 만든다.

사용법: python diagrams_1211a.py <출력 폴더>
그림 파일 이름은 한글로 짓는다. 그림 속 내용은 원본 TIL에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def error_types(path):
    c = Board3(960, 480)
    c.text(480, 34, "RAG 오류 유형 4가지와 해결 방향", 28, bold=True)

    # 머리글
    c.box(24, 66, 176, 36, GRAY_BG, GRAY, radius=8)
    c.text(112, 84, "유형", 16, INK, bold=True)
    c.box(208, 66, 400, 36, GRAY_BG, GRAY, radius=8)
    c.text(408, 84, "어떤 상황", 16, INK, bold=True)
    c.box(616, 66, 320, 36, GRAY_BG, GRAY, radius=8)
    c.text(776, 84, "해결 방향", 16, INK, bold=True)

    rows = [
        ("검색 실패", BLUE_BG, BLUE,
         "검색기가 엉뚱한 문서를 가져옴\n(예: 어휘 불일치)",
         "검색 방식, 청크,\n가중치 조정"),
        ("환각", RED_BG, RED,
         "문서가 맞게 주어졌는데도 사전 학습된\n기억에 의존해 없는 사실을 지어냄",
         "참고 문서에 명시된 사실만\n근거하라는 제약"),
        ("문맥 무시", AMBER_BG, AMBER,
         "문서에 정답이 있는데 읽지 못하고\n과거 지식으로 답함",
         "컨텍스트 압축 등"),
        ("프롬프트 지시 불이행", GREEN_BG, GREEN,
         "내용은 맞지만 출력 형식,\n분량 규칙을 어김",
         "지시를 구조화하고\nFew-shot 예제 제공"),
    ]
    y = 110
    h = 84
    for name, bg, fg, situ, fix in rows:
        c.box(24, y, 176, h, bg, fg)
        c.box(208, y, 400, h, bg, fg)
        c.box(616, y, 320, h, bg, fg)
        cy = y + h // 2
        if name == "프롬프트 지시 불이행":
            c.text(112, cy, "프롬프트\n지시 불이행", 17, fg, bold=True)
        else:
            c.text(112, cy, name, 19, fg, bold=True)
        if name == "환각":
            c.text(408, cy - 15, situ, 16, INK)
            c.text(408, cy + 28, "1번: 정확한 문서가 왔는데 다른 답 = 생성 단계", 15, RED, bold=True)
        else:
            c.text(408, cy, situ, 16, INK)
        c.text(776, cy, fix, 16, INK)
        y += h + 8
    c.save(path)


def incremental_flow(path):
    c = Board3(960, 420)
    c.text(480, 34, "증분 갱신: 바뀐 것만 벡터 DB에 반영한다", 28, bold=True)

    c.box(24, 100, 200, 110, GRAY_BG, GRAY)
    c.text(124, 155, "문서 청크", 20, INK, bold=True)

    c.box(272, 100, 260, 110, BLUE_BG, BLUE)
    c.text(402, 135, "해시값과 출처 비교", 19, BLUE, bold=True)
    c.text(402, 172, "기존 DB 기록과 대조", 16, INK)

    c.vec(228, 155, 268, 155, INK, width=3, head=10)

    # 신규/수정
    c.box(600, 70, 336, 110, GREEN_BG, GREEN)
    c.text(768, 104, "신규 또는 수정된 청크", 19, GREEN, bold=True)
    c.text(768, 146, "add 또는 update", 19, INK, bold=True)

    # 동일
    c.box(600, 200, 336, 110, GRAY_BG, GRAY)
    c.text(768, 234, "변경 없는 청크", 19, INK, bold=True)
    c.text(768, 276, "skip (건너뜀)", 19, INK, bold=True)

    c.vec(536, 135, 596, 125, GREEN, width=3, head=10)
    c.vec(536, 175, 596, 255, GRAY, width=3, head=10)

    c.box(24, 340, 912, 62, AMBER_BG, AMBER, radius=12)
    c.text(480, 371, "전체 재색인보다 API 비용과 DB 입출력 병목이 줄어든다", 19, INK, bold=True)
    c.save(path)


def record_manager_result(path):
    c = Board3(960, 470)
    c.text(480, 34, "SQLRecordManager, cleanup='incremental' 결과", 26, bold=True)

    c.box(24, 66, 912, 46, GRAY_BG, GRAY, radius=12)
    c.text(480, 89, "해설에서 읽은 값이고 직접 돌려 본 것이 아니다", 18, INK, bold=True)

    # 문서 두 개
    c.box(24, 130, 440, 120, BLUE_BG, BLUE)
    c.text(244, 162, "도서관 규정 (개정됨)", 20, BLUE, bold=True)
    c.text(244, 212, "기존 청크 삭제(delete)\n+ 새 청크 추가(add)", 18, INK)

    c.box(496, 130, 440, 120, GRAY_BG, GRAY)
    c.text(716, 162, "장학 규정 (동일)", 20, INK, bold=True)
    c.text(716, 212, "건너뜀(skip)", 18, INK)

    # 결과 숫자 4칸
    cells = [
        ("num_added", "1", "새 청크 (도서관)", GREEN_BG, GREEN),
        ("num_updated", "0", "update로는 집계 안 됨", GRAY_BG, GRAY),
        ("num_skipped", "1", "장학", GRAY_BG, GRAY),
        ("num_deleted", "1", "옛 청크 (도서관)", RED_BG, RED),
    ]
    x = 24
    for name, val, sub, bg, fg in cells:
        c.box(x, 276, 216, 112, bg, fg)
        c.text(x + 108, 300, name, 17, INK, bold=True)
        c.text(x + 108, 340, val, 32, fg, bold=True)
        c.text(x + 108, 372, sub, 14, INK)
        x += 232

    c.box(24, 404, 912, 50, AMBER_BG, AMBER, radius=12)
    c.text(480, 429, "수정된 문서는 num_updated가 아니라 삭제 1 + 추가 1로 집계된다", 18, INK, bold=True)
    c.save(path)


def lost_in_middle(path):
    c = Board3(960, 440)
    c.text(480, 34, "Lost in the Middle: 긴 컨텍스트에서 중간을 놓친다", 26, bold=True)
    c.text(480, 72, "프롬프트(컨텍스트)가 너무 길 때의 개념도 (칸의 개수에는 뜻이 없다)", 15, MUTED)

    for i in range(10):
        x = 42 + i * 88
        if i < 2 or i > 7:
            c.box(x, 92, 84, 64, GREEN_BG, GREEN, radius=8)
        else:
            c.box(x, 92, 84, 64, RED_BG, RED, radius=8)

    c.text(128, 190, "시작 부분\n잘 기억함", 17, GREEN, bold=True)
    c.text(480, 190, "중간\n핵심 정보를 놓침", 17, RED, bold=True)
    c.text(832, 190, "끝 부분\n잘 기억함", 17, GREEN, bold=True)

    c.text(480, 250, "해결 방향", 19, INK, bold=True)
    c.box(24, 270, 440, 80, BLUE_BG, BLUE)
    c.text(244, 310, "Top-k를 2~3개 수준으로 제한", 19, BLUE, bold=True)
    c.box(496, 270, 440, 80, BLUE_BG, BLUE)
    c.text(716, 310, "불필요한 텍스트 정제", 19, BLUE, bold=True)

    c.box(24, 372, 912, 52, AMBER_BG, AMBER, radius=12)
    c.text(480, 398, "근거를 많이 넣는 것이 항상 이득은 아니다", 19, INK, bold=True)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    error_types(out / "1211a-RAG-오류-유형-4가지.png")
    incremental_flow(out / "1211a-증분-갱신-흐름.png")
    record_manager_result(out / "1211a-SQLRecordManager-실행-결과.png")
    lost_in_middle(out / "1211a-Lost-in-the-Middle.png")
    print("saved to", out)
