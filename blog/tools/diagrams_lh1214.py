"""LH 청년 임대 공고 알림 비서 12/14(킥오프) 블로그용 그림 3장.

사용법: python diagrams_lh1214.py <출력 폴더>
그림 속 내용은 프로젝트 문서(README, CONTRIBUTING, roles, 12/14 일지)에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def three_results(path):
    c = Board3(960, 440)
    c.text(480, 28, "공고가 뜨면 판정은 세 가지, 필요 없으면 조용히 멈춘다", 26, bold=True)
    c.text(480, 58, "새 공고 · 정정공고 + 내 조건(소득, 자산, 무주택, 거주지) + 신청 이력", 16, MUTED, bold=True)

    c.box(24, 92, 220, 120, BLUE_BG, BLUE, radius=12, width=2)
    c.text(134, 118, "새 공고 / 정정공고", 17, BLUE, bold=True)
    c.text(134, 150, "공고문 원문", 15, INK)
    c.text(134, 174, "이전 버전과 비교", 15, INK)
    c.text(134, 196, "내 조건 · 신청 이력", 15, INK)

    c.box(270, 92, 170, 120, GRAY_BG, GRAY, radius=12, width=2)
    c.text(355, 134, "근거 조항을", 16, INK, bold=True)
    c.text(355, 160, "인용해 판정", 16, INK, bold=True)
    c.arrow(246, 152, 268, 152, INK, width=3, head=9)

    rows = [
        (84, "ACTION", "자격이 되고 새로 할 일이 있다", "판정, 서류 체크리스트,\n일정(.ics) 초안 → 승인 대기", GREEN_BG, GREEN),
        (194, "SILENT", "이미 처리했거나 내 조건과 무관", "아무것도 보내지 않는다", GRAY_BG, GRAY),
        (304, "HOLD", "근거가 부족하다", "추측하지 않고 부족한 정보를\n적어 보류한다", AMBER_BG, AMBER),
    ]
    for y, name, cond, act, bg, line in rows:
        c.arrow(442, 152, 486, y + 36, INK, width=2, head=8)
        c.box(490, y, 446, 98, bg, line, radius=12, width=2)
        c.text(570, y + 24, name, 20, line, bold=True)
        c.text(740, y + 24, cond, 15, INK, bold=True)
        c.text(713, y + 62, act, 15, INK)
    c.box(24, 244, 416, 150, "#ffffff", GRAY, radius=12, width=2)
    c.text(232, 272, "서비스의 핵심은 멈추는 것", 17, INK, bold=True)
    c.text(232, 306, "검색해서 보여 주는 서비스가 아니라", 15, INK)
    c.text(232, 332, "새 공고와 정정공고에 반응하는 서비스", 15, INK)
    c.text(232, 364, "알림이 많은 것이 아니라 필요 없을 때 조용한 것", 15, MUTED, bold=True)
    c.save(path)


def roles(path):
    c = Board3(960, 460)
    c.text(480, 28, "역할 분담: 각자 공통 인프라 하나와 시나리오 묶음을 맡는다", 25, bold=True)
    c.text(480, 58, "발제 요구: 검색 도구, 그래프 분기, 에이전트 작업, 평가 사례를 직접 구현", 16, MUTED, bold=True)

    cols = [
        (24, "나: PM, 발표, 데이터·판정", BLUE_BG, BLUE, [
            ("공통 인프라", "얇은 전체 흐름, 공고 수집·적재,\n검색 도구, 요청 횟수·토큰 제한"),
            ("시나리오", "S01 정상, S02 중복,\nS04 근거 부족, S05 개인화"),
            ("Deep Agents", "공고 조사, 자격 판정"),
            ("개선 실험", "실험 1: 검색 품질"),
        ]),
        (492, "팀원: 흐름·서비스", GREEN_BG, GREEN, [
            ("공통 인프라", "LangGraph 상태·분기·체크포인트,\nFastAPI와 SSE, 화면, 배포"),
            ("시나리오", "S03 정정, S06 승인, S07 거절"),
            ("Deep Agents", "조정자, 일정·서류 정리"),
            ("개선 실험", "실험 2: 판정 정확도"),
        ]),
    ]
    for x, title, bg, line, items in cols:
        c.box(x, 84, 444, 360, "#ffffff", line, radius=12, width=2)
        c.box(x, 84, 444, 46, bg, line, radius=12, width=2)
        c.text(x + 222, 107, title, 19, line, bold=True)
        y = 148
        for label, body in items:
            lines = body.count("\n") + 1
            h = 28 + 22 * lines
            c.box(x + 14, y, 416, h + 4, bg, line, radius=8, width=1)
            c.text(x + 80, y + (h + 4) / 2, label, 15, INK, bold=True)
            for i, ln in enumerate(body.split("\n")):
                c.text(x + 250, y + 18 + 22 * i + 4, ln, 14, INK)
            y += h + 14
    c.save(path)


def collab_cycle(path):
    c = Board3(960, 470)
    c.text(480, 28, "합치는 길: 이슈에서 시작해 CI를 통과하면 직접 합친다", 26, bold=True)
    c.text(480, 58, "리뷰 대신 셀프 검증 (공통 약속을 바꾸는 PR만 상대 동의)", 16, MUTED, bold=True)

    steps = [
        ("이슈", "하루 안에\n끝낼 크기"),
        ("브랜치", "종류/이슈번호-\n짧은-설명"),
        ("커밋", "종류: 한 일\n(#이슈번호)"),
        ("PR", "Closes #번호\n증거를 적는다"),
        ("CI 4개", "모두 초록이어야\n합친다"),
        ("셀프 검증", "체크리스트 5줄\n후 Squash merge"),
    ]
    w, gap, x0, y, h = 138, 17, 24, 92, 110
    for i, (t, d) in enumerate(steps):
        x = x0 + i * (w + gap)
        hot = t.startswith("CI")
        c.box(x, y, w, h, AMBER_BG if hot else BLUE_BG, AMBER if hot else BLUE, radius=12, width=2)
        c.text(x + w / 2, y + 26, t, 18, INK, bold=True)
        for j, ln in enumerate(d.split("\n")):
            c.text(x + w / 2, y + 58 + 22 * j, ln, 14, INK)
        if i < len(steps) - 1:
            c.arrow(x + w + 1, y + h / 2, x + w + gap - 1, y + h / 2, INK, width=3, head=8)

    c.text(480, 236, "CI가 대신 막아 주는 것", 20, INK, bold=True)
    checks = [
        ("비밀값 검사", "gitleaks로 커밋 기록 전체에서\nAPI 키를 찾는다", RED_BG, RED),
        ("백엔드", "ruff check, pytest\n(가짜 응답으로 시험)", GREEN_BG, GREEN),
        ("프론트엔드", "lint, build, test", GREEN_BG, GREEN),
        ("PR 규칙", "제목 형식, 브랜치 이름,\nCloses #이슈번호", GRAY_BG, GRAY),
    ]
    cw, cgap, cx0 = 210, 24, 24
    for i, (t, d, bg, line) in enumerate(checks):
        x = cx0 + i * (cw + cgap)
        c.box(x, 262, cw, 112, bg, line, radius=12, width=2)
        c.text(x + cw / 2, 288, t, 17, INK, bold=True)
        for j, ln in enumerate(d.split("\n")):
            c.text(x + cw / 2, 320 + 22 * j, ln, 14, INK)
    c.box(24, 394, 912, 56, "#ffffff", GRAY, radius=10, width=2)
    c.text(480, 413, "키가 커밋되면 지우는 것으로 끝내지 않고 바로 알리고 폐기해 다시 발급한다", 15, INK, bold=True)
    c.text(480, 436, "main 보호 설정은 비공개 무료 저장소라 불가 → 체크리스트와 CI로 대신", 14, MUTED)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    three_results(out / "LH킥오프-판정-세-가지.png")
    roles(out / "LH킥오프-역할-분담.png")
    collab_cycle(out / "LH킥오프-합치는-길과-CI.png")
    print("saved to", out)
