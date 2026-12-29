"""LH 청년 임대 공고 알림 비서 12/16~12/18 블로그용 그림 4장.

사용법: python diagrams_lh1216.py <출력 폴더>
수치와 내용은 프로젝트 문서(12/16~18 작업 일지, improvement-plan, decisions)에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def three_days(path):
    c = Board3(960, 440)
    c.text(480, 28, "12/16~12/18: 얇은 흐름 위에 쓸 수 있는 기능을 얹은 3일", 26, bold=True)
    c.text(480, 58, "12/18은 기능 프리즈 첫날, 매일 17:30 시연에서 공개 주소를 직접 돌려 봤다", 16, MUTED, bold=True)
    cols = [
        ("12/16 (수)", BLUE_BG, BLUE, ["요청 횟수·토큰 제한", "시연 재생 버튼 (S01~S07)", "자격 질문 · 조건 검색", "카카오톡 챗봇 첫 버전", "실험 2: 판정 방식 비교", "판정 공고 2건 → 5건"]),
        ("12/17 (목)", AMBER_BG, AMBER, ["승인 뒤 화면을", "'발송함' 대신", "'캘린더에 추가'로", "(.ics 받기 버튼)", "알림톡·메일은", "다음 단계로 미룸"]),
        ("12/18 (금)", GREEN_BG, GREEN, ["판정 보고서 (출처 절)", "설명 검증 기록", "카카오 실제 연결", "카드형 답 (인사·카드·마무리)", "'카톡으로 이어서 묻기' 버튼", "배포 15·16번"]),
    ]
    w, gap, x0 = 288, 24, 24
    for i, (t, bg, line, items) in enumerate(cols):
        x = x0 + i * (w + gap)
        c.box(x, 84, w, 270, "#ffffff", line, radius=12, width=2)
        c.box(x, 84, w, 46, bg, line, radius=12, width=2)
        c.text(x + w / 2, 107, t, 19, line, bold=True)
        for j, it in enumerate(items):
            c.text(x + w / 2, 156 + 32 * j, it, 15, INK, bold=(j == 0 and i != 1))
        if i < 2:
            c.arrow(x + w + 2, 219, x + w + gap - 2, 219, INK, width=3, head=8)
    c.box(24, 372, 912, 52, GRAY_BG, GRAY, radius=10, width=2)
    c.text(480, 398, "공개 서버 배포 11번 → 16번  ·  배포는 머지와 분리 (키를 GitHub에 두지 않고, 확인한 버전만 올림)", 15, INK, bold=True)
    c.save(path)


def judge_compare(path):
    c = Board3(960, 470)
    c.text(480, 28, "판정은 코드가 모든 칸에서 앞섰다 (실험 2)", 26, bold=True)
    c.text(480, 58, "판정 사례 18개 × 3번  ·  모델은 한 번 호출로 ACTION·SILENT·HOLD를 받는 방식", 16, MUTED, bold=True)

    c.box(24, 84, 444, 44, GREEN_BG, GREEN, radius=10, width=2)
    c.text(246, 106, "조건별 판정 노드 (코드)", 18, GREEN, bold=True)
    c.box(492, 84, 444, 44, AMBER_BG, AMBER, radius=10, width=2)
    c.text(714, 106, "모델 한 번 호출 (single-call)", 18, AMBER, bold=True)

    rows = [
        ("행동 일치", "18/18", "50/54 (0.926)", False),
        ("같은 입력에 같은 답 (3번)", "항상 같음", "15/18 (3개는 답이 바뀜)", True),
        ("응답시간 중앙값", "0.003초", "2.77초", False),
        ("사례당 비용", "$0", "$0.0013", False),
    ]
    y0, step = 146, 66
    for i, (label, a, b, hot) in enumerate(rows):
        y = y0 + i * step
        c.text(480, y + 4, label, 14, MUTED, bold=True)
        c.box(24, y + 16, 444, 38, "#ffffff", GREEN, radius=8, width=2)
        c.text(246, y + 35, a, 18, INK, bold=True)
        c.box(492, y + 16, 444, 38, RED_BG if hot else "#ffffff", RED if hot else AMBER, radius=8, width=2)
        c.text(714, y + 35, b, 18, RED if hot else INK, bold=True)

    c.box(24, 414, 912, 44, "#ffffff", GRAY, radius=10, width=2)
    c.text(480, 436, "알림 서비스는 같은 공고에 매번 같은 답이 필요하다  ·  쪽 번호만으로는 판정이 맞는지 알 수 없다", 15, INK, bold=True)
    c.save(path)


def explain_check(path):
    c = Board3(960, 470)
    c.text(480, 28, "모델 설명은 제안, 최종은 서버가 정한다", 26, bold=True)
    c.text(480, 58, "처음 걸리는 하나로 바꾸고, 바꾼 이유를 판정 결과에 남긴다", 16, MUTED, bold=True)

    c.box(24, 92, 200, 90, AMBER_BG, AMBER, radius=12, width=2)
    c.text(124, 118, "모델 설명", 18, INK, bold=True)
    c.text(124, 148, "제안일 뿐", 15, INK)
    c.arrow(226, 137, 256, 137, INK, width=3, head=8)

    c.box(260, 84, 440, 218, "#ffffff", BLUE, radius=12, width=2)
    c.text(480, 108, "서버가 규칙 순서로 확인", 17, BLUE, bold=True)
    checks = ["1. 모델이 없다", "2. 오류가 났다", "3. 빈 문장이다", "4. 판정 결과와 다르다", "5. 판정에 없는 숫자가 있다"]
    for i, t in enumerate(checks):
        c.box(290, 126 + i * 34, 380, 28, BLUE_BG, BLUE, radius=6, width=1)
        c.text(480, 140 + i * 34, t, 15, INK, bold=True)
    c.arrow(702, 193, 732, 193, INK, width=3, head=8)

    c.box(736, 92, 200, 200, GREEN_BG, GREEN, radius=12, width=2)
    c.text(836, 118, "최종 설명", 18, INK, bold=True)
    c.text(836, 156, "걸리면 코드 문장으로", 14, INK)
    c.text(836, 182, "교체하고", 14, INK)
    c.text(836, 214, "'모델 제안 · 최종 ·", 14, INK, bold=True)
    c.text(836, 238, "바꾼 이유'를 기록", 14, INK, bold=True)

    c.box(24, 326, 912, 126, GRAY_BG, GRAY, radius=12, width=2)
    c.text(480, 350, "판정 보고서(.md)도 서버 코드가 판정 결과로 쓴다", 17, INK, bold=True)
    c.box(70, 374, 360, 60, "#ffffff", GREEN, radius=8, width=2)
    c.text(250, 392, "본문 문장 끝의 [n]", 15, INK, bold=True)
    c.text(250, 418, "예(개념 이해용): 소득 기준을 충족한다 [1]", 14, MUTED)
    c.arrow(432, 404, 528, 404, INK, width=3, head=8)
    c.box(530, 374, 360, 60, "#ffffff", GREEN, radius=8, width=2)
    c.text(710, 392, "'출처' 절", 15, INK, bold=True)
    c.text(710, 418, "공고문 쪽수와 원문 문장", 14, MUTED)
    c.save(path)


def kakao(path):
    c = Board3(960, 470)
    c.text(480, 28, "카카오톡 챗봇: 5초 안에 답하고 개인정보는 남기지 않는다", 26, bold=True)
    c.text(480, 58, "한 줄 조건을 코드로 읽어 조건 검색과 같은 판정으로 바로 답한다 (응답 약 1.2초)", 16, MUTED, bold=True)

    steps = [
        ("한 줄 조건", "99년생 미혼 무주택\n월소득 250 ...", BLUE_BG, BLUE),
        ("코드로 읽기", "부정 표현 먼저\n(무주택x = 무주택 아님)", BLUE_BG, BLUE),
        ("판정", "조건 검색과 같은 코드\n0.1초 안쪽", GREEN_BG, GREEN),
        ("카드형 답", "인사·조건 요약\n공고 카드 · 마무리", GREEN_BG, GREEN),
    ]
    w, gap, x0, y, h = 210, 24, 24, 90, 120
    for i, (t, d, bg, line) in enumerate(steps):
        x = x0 + i * (w + gap)
        c.box(x, y, w, h, bg, line, radius=12, width=2)
        c.text(x + w / 2, y + 26, t, 18, INK, bold=True)
        for j, ln in enumerate(d.split("\n")):
            c.text(x + w / 2, y + 66 + 24 * j, ln, 14, INK)
        if i < 3:
            c.arrow(x + w + 2, y + h / 2, x + w + gap - 2, y + h / 2, INK, width=3, head=8)

    rows = [
        ("콜백을 쓰지 않는다", "스킬은 5초 안에 답해야 하고 코드 판정은 0.1초 안쪽이라 필요 없다"),
        ("사용자별로 저장하지 않는다", "소득과 자산을 저장하면 개인정보가 쌓인다. 메시지마다 읽고 버린다"),
        ("웹 결과를 보내지 않는다", "사용자가 먼저 말을 걸어야 답한다. 대신 '카톡으로 이어서 물어보기'로 조건 복사"),
    ]
    for i, (t, d) in enumerate(rows):
        y2 = 236 + i * 56
        c.box(24, y2, 912, 46, "#ffffff", GRAY, radius=8, width=2)
        c.text(190, y2 + 23, t, 15, INK, bold=True)
        c.text(620, y2 + 23, d, 13, INK)

    c.box(24, 410, 912, 48, AMBER_BG, AMBER, radius=10, width=2)
    c.text(480, 427, "막혔던 일: 봇 테스트는 되는데 휴대폰은 서버에 요청 0건", 15, INK, bold=True)
    c.text(480, 447, "원인은 채팅방이 1:1 상담원 모드에 걸림 → 서버 로그에 요청이 없으면 코드보다 입구를 의심", 14, INK)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    three_days(out / "LH1216-3일-한눈에-보기.png")
    judge_compare(out / "LH1216-판정은-코드가-앞섰다.png")
    explain_check(out / "LH1216-모델-설명은-제안-최종은-서버.png")
    kakao(out / "LH1216-카카오-챗봇-5초-안에-답하기.png")
    print("saved to", out)
