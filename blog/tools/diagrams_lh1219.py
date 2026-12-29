"""LH 청년 임대 공고 알림 비서 12/19~12/21 블로그용 그림 4장.

사용법: python diagrams_lh1219.py <출력 폴더>
수치와 내용은 프로젝트 문서(eval/README, contracts 8절, 12/21 커밋과 작업 일지)에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def three_days(path):
    c = Board3(960, 440)
    c.text(480, 28, "12/19~12/21: 정답을 먼저 못 박고, 마지막 날 기능을 몰아 붙였다", 25, bold=True)
    c.text(480, 58, "공모전 제출 12/21 20:00 · 발표 12/24 15:00", 16, MUTED, bold=True)
    cols = [
        ("12/19 (토)", BLUE_BG, BLUE, ["평가 사례 검토", "초안 4건을 공고문 PDF·약속과 대조", "사례 3건 추가 → 27건", "공개 주소 시연 확인", "(정정 · 승인 · 거절)"]),
        ("12/20 (일)", AMBER_BG, AMBER, ["문서·산출물 상태 정리", "README에 아키텍처·실험 요약", "공개 서버에서 시나리오 4개 실행", "시연 백업 화면 4장 저장", "자동 시험 257 통과"]),
        ("12/21 (월)", GREEN_BG, GREEN, ["지도와 관심 지역 알림", "승인한 공고를 메일로 받기", "성별 전용 집 판정", "대화 화면과 대화 비서 API", "모의 발송 · 시연 영상"]),
    ]
    w, gap, x0 = 288, 24, 24
    for i, (t, bg, line, items) in enumerate(cols):
        x = x0 + i * (w + gap)
        c.box(x, 84, w, 270, "#ffffff", line, radius=12, width=2)
        c.box(x, 84, w, 46, bg, line, radius=12, width=2)
        c.text(x + w / 2, 107, t, 19, line, bold=True)
        for j, it in enumerate(items):
            c.text(x + w / 2, 160 + 36 * j, it, 14, INK, bold=(j == 0))
        if i < 2:
            c.arrow(x + w + 2, 219, x + w + gap - 2, 219, INK, width=3, head=8)
    c.box(24, 372, 912, 52, GRAY_BG, GRAY, radius=10, width=2)
    c.text(480, 398, "12/21 하루에 PR 30개 가까이 합침  ·  만든다 → 공개 서버에서 써 본다 → 고친다를 반복", 15, INK, bold=True)
    c.save(path)


def eval_cases(path):
    c = Board3(960, 470)
    c.text(480, 28, "평가 사례 29개: 정답은 공고문 원문으로 구현보다 먼저", 26, bold=True)
    c.text(480, 58, "행동 일치율 29/29 · 순위 일치율 1.0 · 근거 Hit@3 0.74 (사례 근거를 한 줄로 찾은 값)", 16, MUTED, bold=True)

    # 시나리오별 사례 수 막대
    rows = [
        ("S01 정상", 6, "순위, 서류, 인용 쪽수", BLUE_BG, BLUE),
        ("S04 근거 부족", 5, "정보가 없으면 추측하지 않고 HOLD", AMBER_BG, AMBER),
        ("S05 개인화", 10, "한 칸만 다른 5쌍: 행동이 바뀌는지", GREEN_BG, GREEN),
        ("S02 중복", 2, "다시 와도 검색·발송 추가 없음", GRAY_BG, GRAY),
        ("S03 정정", 2, "이전 승인 무효 후 다시 판정", GRAY_BG, GRAY),
        ("S06 승인", 2, "발송함 정확히 1건", GRAY_BG, GRAY),
        ("S07 거절", 2, "발송 0건, 다시 와도 SILENT", GRAY_BG, GRAY),
    ]
    y0, step, unit = 90, 40, 26
    for i, (name, n, desc, bg, line) in enumerate(rows):
        y = y0 + i * step
        c.text(24, y + 14, name, 16, INK, bold=True, anchor="lm")
        c.box(170, y, n * unit, 28, bg, line, radius=6, width=2)
        c.text(170 + n * unit + 10, y + 14, f"{n}개", 15, INK, bold=True, anchor="lm")
        c.text(300 + 0, y + 14, "", 12, INK)
        c.text(520, y + 14, desc, 14, INK, anchor="lm")

    c.box(24, 384, 912, 76, AMBER_BG, AMBER, radius=12, width=2)
    c.text(480, 408, "S05 경계 쌍 예: 본인 소득 457만원 → ACTION, 458만원 → SILENT", 16, INK, bold=True)
    c.text(480, 436, "한계도 문서에 적었다: 정정(S03)은 해시를 바꾼 가상 정정이고 실제 정정 공고 사례는 아직 없다", 14, INK)
    c.save(path)


def chat_api(path):
    c = Board3(960, 480)
    c.text(480, 28, "대화하는 비서: 판정은 코드, 화면에는 검사를 통과한 말만", 26, bold=True)
    c.text(480, 58, "POST /api/chat 은 SSE로 이벤트를 한 줄씩 보낸다", 16, MUTED, bold=True)

    c.box(24, 90, 170, 150, BLUE_BG, BLUE, radius=12, width=2)
    c.text(109, 116, "화면 (대화)", 17, INK, bold=True)
    c.text(109, 150, "메시지 입력", 14, INK)
    c.text(109, 176, "조건 칸으로 답하기", 14, INK)
    c.text(109, 202, "오류면 한 줄 찾기로", 14, INK)
    c.arrow(196, 150, 232, 150, INK, width=3, head=8)

    c.box(236, 90, 300, 150, GREEN_BG, GREEN, radius=12, width=2)
    c.text(386, 116, "서버: 코드가 판정·숫자·건수", 16, GREEN, bold=True)
    c.text(386, 150, "되묻기는 코드가 정함", 14, INK)
    c.text(386, 176, "모델이 숫자·순위를 바꿔 말하면", 14, INK)
    c.text(386, 200, "코드 문장으로 교체", 14, INK, bold=True)
    c.arrow(538, 150, 574, 150, INK, width=3, head=8)

    c.box(578, 90, 358, 150, GRAY_BG, GRAY, radius=12, width=2)
    c.text(757, 112, "이벤트", 16, INK, bold=True)
    evs = [("start", "첫 이벤트, 대화 ID"), ("step", "진행 (모델 전에 바로)"), ("message", "검사 거친 말만"),
           ("ask", "빠진 정보 되묻기"), ("results", "판정 목록 (코드 값)")]
    for i, (a, b) in enumerate(evs):
        c.text(600, 136 + i * 20, a, 13, BLUE, bold=True, anchor="lm")
        c.text(680, 136 + i * 20, b, 13, INK, anchor="lm")

    c.text(480, 268, "서브에이전트와 가정 질문은 이렇게 묶었다", 18, INK, bold=True)
    items = [
        ("공고문 읽기 서브에이전트", "메시지당 한 번, 공고문 질문일 때만, 검색은 두 번까지"),
        ("가정 질문", "가정 판정만 하고 내 조건은 바꾸지 않는다"),
        ("대화 저장", "하지 않는다. 비서가 503·오류면 '한 줄로 찾기'로 복귀"),
        ("첫 진행 표시", "첫 메시지는 1초 안에 (멈춘 것처럼 보이지 않게)"),
    ]
    for i, (a, b) in enumerate(items):
        col, row = divmod(i, 2)
        x = 24 + col * 462
        y = 292 + row * 66
        c.box(x, y, 450, 56, "#ffffff", BLUE, radius=8, width=2)
        c.text(x + 225, y + 18, a, 14, BLUE, bold=True)
        c.text(x + 225, y + 41, b, 13, INK)
    c.box(24, 430, 912, 38, AMBER_BG, AMBER, radius=8, width=2)
    c.text(480, 449, "만든 직후 공개 서버에서 써 보며 고쳤다: '없음'을 0으로 읽기, 이미 신청했어·가정 질문이 조건을 바꾸지 않게", 14, INK, bold=True)
    c.save(path)


def mock_mail(path):
    c = Board3(960, 460)
    c.text(480, 28, "공개 서버는 모의 발송, 제출 전에 발제문과 한 줄씩 대조", 26, bold=True)
    c.text(480, 58, "되돌릴 수 없는 일은 공개 서버에 열어 두지 않는다", 16, MUTED, bold=True)

    c.box(24, 86, 430, 134, RED_BG, RED, radius=12, width=2)
    c.text(239, 110, "열어 두면 안 되는 것", 17, RED, bold=True)
    c.text(239, 144, "누구나 실제 메일을 보낼 수 있음", 15, INK)
    c.text(239, 172, "승인 → 메일 발송이 공개 주소에서 그대로 실행", 14, INK)
    c.arrow(456, 153, 506, 153, INK, width=3, head=8)

    c.box(510, 86, 426, 134, GREEN_BG, GREEN, radius=12, width=2)
    c.text(723, 110, "MAIL_MODE=mock", 17, GREEN, bold=True)
    c.text(723, 144, "메일 서버에 접속하지 않고", 15, INK)
    c.text(723, 170, "보낼 메일의 미리보기만 보여 준다", 15, INK)
    c.text(723, 198, "배포 스크립트도 이 값을 고정", 14, INK, bold=True)

    c.text(480, 250, "발제문과 저장소를 대조해 찾은 어긋남과 조치", 18, INK, bold=True)
    rows = [
        ("공개 서버는 모의 발송이어야 함", "MAIL_MODE=mock으로 고정"),
        ("웹 흐름에서 Deep Agents를 쓰지 않음", "대화 비서를 웹 대화에 연결"),
        ("7개 시나리오 결과표가 없음", "평가 결과표와 실행 기록 링크 추가"),
        ("S05는 사용자 이력만 바꿔야 함", "신청 이력만 다른 S05 사례 추가"),
        ("예제 공고 표시가 없음", "'12/15 기준 예제', '시연용 가상 정정' 표시"),
    ]
    for i, (a, b) in enumerate(rows):
        y = 272 + i * 36
        c.box(24, y, 440, 30, AMBER_BG, AMBER, radius=6, width=1)
        c.text(244, y + 15, a, 14, INK, bold=True)
        c.arrow(466, y + 15, 494, y + 15, INK, width=2, head=6)
        c.box(496, y, 440, 30, GREEN_BG, GREEN, radius=6, width=1)
        c.text(716, y + 15, b, 14, INK)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    three_days(out / "LH1219-3일-한눈에-보기.png")
    eval_cases(out / "LH1219-평가-사례-29개.png")
    chat_api(out / "LH1219-대화하는-비서와-이벤트.png")
    mock_mail(out / "LH1219-모의-발송과-발제문-대조.png")
    print("saved to", out)
