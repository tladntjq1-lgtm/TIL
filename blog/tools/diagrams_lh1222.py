"""LH 청년 임대 공고 알림 비서 12/22~12/26 블로그용 그림 4장.

사용법: python diagrams_lh1222.py <출력 폴더>
수치와 내용은 프로젝트 문서(improvement-plan 실험 4·5, eval/golden README, 12/24~26 커밋)에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def five_days(path):
    c = Board3(960, 440)
    c.text(480, 28, "12/22~12/26: 넓히고, 다시 재고, 모르는 것은 확정하지 않았다", 25, bold=True)
    c.text(480, 58, "공모전 제출 마감(12/21) 뒤의 5일", 16, MUTED, bold=True)
    cols = [
        ("12/22", BLUE_BG, BLUE, ["시연 영상 다시 녹화", "(2분 37초)", "프로젝트 메일 주소로만", "실제 발송", "화면 폭·메뉴 정리"]),
        ("12/24", GREEN_BG, GREEN, ["전국 · SH · 신혼부부", "LH 새 공고 매일 수집", "새 공고 검색 다시 재기", "(실험 4, 5)", "대화 비서 개선 20건 가까이"]),
        ("12/25", AMBER_BG, AMBER, ["외부 기술 검토 반영", "모르는 조건 확정 안 함", "Golden Test 15개", "목록 재시도", "정정공고 새 첨부"]),
        ("12/26", RED_BG, RED, ["규칙에 없는 조건 알림", "요청 횟수·로그인 DB 공유", "DB가 멈춰도 동작", "독립 정답 답안지 준비", "큰 파일 분리"]),
    ]
    w, gap, x0 = 216, 16, 24
    for i, (t, bg, line, items) in enumerate(cols):
        x = x0 + i * (w + gap)
        c.box(x, 84, w, 288, "#ffffff", line, radius=12, width=2)
        c.box(x, 84, w, 46, bg, line, radius=12, width=2)
        c.text(x + w / 2, 107, t, 19, line, bold=True)
        ys = [160, 192, 232, 264, 304]
        for j, it in enumerate(items):
            c.text(x + w / 2, ys[j], it, 14, INK, bold=(j == 0))
    c.box(24, 388, 912, 40, GRAY_BG, GRAY, radius=10, width=2)
    c.text(480, 408, "공통 원칙: 처음 점수를 믿지 않고, 모르는 것은 확정하지 않고, 되돌릴 수 없는 일은 좁게만 연다", 15, INK, bold=True)
    c.save(path)


def search_recheck(path):
    c = Board3(960, 480)
    c.text(480, 28, "새 공고에서 다시 재 보니: 처음 점수는 통하지 않았다", 26, bold=True)
    c.text(480, 58, "정답 쪽이 모델이 받는 글 안에 들어오는 비율 (섹션 없는 벡터 3개 → 실험 4 → 실험 5)", 16, MUTED, bold=True)

    rows = [
        ("처음 공고 2건 (49개)", [0.714, 1.000, 1.000]),
        ("새 공고 · 공고문 말 (243개)", [0.481, 0.971, 0.975]),
        ("새 공고 · 사용자 말투 (96개)", [0.417, 0.771, 0.948]),
        ("새 공고 · 새 점검용 (108개)", [None, 0.435, 0.898]),
    ]
    labels = ["고치기 전", "실험 4", "실험 5"]
    colors = [(RED_BG, RED), (AMBER_BG, AMBER), (GREEN_BG, GREEN)]
    x0, scale = 300, 400
    for k, (lab, (bg, line)) in enumerate(zip(labels, colors)):
        c.box(300 + k * 120, 84, 18, 18, bg, line, radius=4, width=2)
        c.text(324 + k * 120, 93, lab, 14, INK, bold=True, anchor="lm")
    y0, step = 116, 82
    for i, (name, vals) in enumerate(rows):
        y = y0 + i * step
        c.text(24, y + 40, name, 15, INK, bold=True, anchor="lm")
        for k, v in enumerate(vals):
            bg, line = colors[k]
            yy = y + k * 26
            if v is None:
                c.text(x0 + 6, yy + 11, "(고치기 전 값은 재지 않음. 방법을 고칠 때 쓰지 않은 질문)", 12, MUTED, anchor="lm")
                continue
            c.box(x0, yy, v * scale, 22, bg, line, radius=4, width=2)
            c.text(x0 + v * scale + 8, yy + 11, f"{v:.3f}", 13, INK, bold=True, anchor="lm")
    c.box(24, 446, 912, 28, AMBER_BG, AMBER, radius=8, width=2)
    c.text(480, 460, "처음 0.959는 처음 공고 2건에서 정답 섹션을 알려 주고 잰 값이었다", 14, INK, bold=True)
    c.save(path)


def auto_collect(path):
    c = Board3(960, 440)
    c.text(480, 28, "매일 자동 수집: 규칙은 사람이 승인해야 판정에 쓴다", 26, bold=True)
    c.text(480, 58, "모델이 만든 초안을 곧바로 믿지 않는다", 16, MUTED, bold=True)

    steps = [
        ("매일 수집", "새 공고와 정정을\n적재", BLUE_BG, BLUE),
        ("규칙 초안", "공고 조사 에이전트가\n초안 생성", BLUE_BG, BLUE),
        ("이슈로 올림", "초안을 이슈로\n올린다", AMBER_BG, AMBER),
        ("사람 승인", "'공고 승인' 라벨을\n달아야 함", AMBER_BG, AMBER),
        ("판정에 사용", "서버가 재배포 없이\nDB에서 받아 씀", GREEN_BG, GREEN),
    ]
    w, gap, x0, y, h = 168, 18, 24, 90, 130
    for i, (t, d, bg, line) in enumerate(steps):
        x = x0 + i * (w + gap)
        c.box(x, y, w, h, bg, line, radius=12, width=2)
        c.text(x + w / 2, y + 26, t, 17, INK, bold=True)
        for j, ln in enumerate(d.split("\n")):
            c.text(x + w / 2, y + 66 + 24 * j, ln, 14, INK)
        if i < 4:
            c.arrow(x + w + 1, y + h / 2, x + w + gap - 1, y + h / 2, INK, width=3, head=7)

    c.text(480, 246, "대상을 넓히며 실제 공고 8건으로 고친 것", 18, INK, bold=True)
    items = [
        ("못 읽는 엑셀", "'집이 없음'이 아니라\n'임대조건 모름'", RED_BG, RED),
        ("공고 하나의 오류", "검색 전체가 멈추지 않고\n그 공고만 '직접 확인'", AMBER_BG, AMBER),
        ("SH 공고문", "첫 읽기 16초 →\n미리 나눈 글로 0.3초", GREEN_BG, GREEN),
    ]
    cw, cg = 290, 21
    for i, (t, d, bg, line) in enumerate(items):
        x = 24 + i * (cw + cg)
        c.box(x, 270, cw, 130, bg, line, radius=12, width=2)
        c.text(x + cw / 2, 296, t, 16, INK, bold=True)
        for j, ln in enumerate(d.split("\n")):
            c.text(x + cw / 2, 336 + 26 * j, ln, 15, INK)
    c.text(480, 420, "모르는 것을 '없다'고 말하지 않고, 하나가 깨져도 전체는 계속 동작하게", 14, MUTED, bold=True)
    c.save(path)


def golden_answers(path):
    c = Board3(960, 470)
    c.text(480, 28, "내 답을 정답으로 쓰지 않는다: 독립 정답 답안지", 26, bold=True)
    c.text(480, 58, "실제 공고문(서울 청년 매입임대, 부천 행복주택 원본·정정)에 대한 비교 시험", 16, MUTED, bold=True)

    steps = [
        ("1", "두 사람이 공고문 PDF만 보고\n서로 보지 않고 따로 적는다", "사이트나 비서에게 묻지 않는다"),
        ("2", "가능 1~3순위 · 불가 · 모름\n날짜, 근거 쪽 번호", "신청자는 모두 가짜, 경계값 근처"),
        ("3", "둘의 답이 다르면\n공고문을 함께 다시 본다", "최종 답에 적는다"),
        ("4", "자동 시험이 우리 판정과 비교", "다르면 시험 실패"),
    ]
    w, gap, x0, y, h = 210, 24, 24, 90, 170
    for i, (n, d, sub) in enumerate(steps):
        x = x0 + i * (w + gap)
        c.box(x, y, w, h, BLUE_BG, BLUE, radius=12, width=2)
        c.circle(x + 28, y + 28, 16, "#ffffff", BLUE) if hasattr(c, "circle") else None
        c.text(x + 28, y + 28, n, 16, BLUE, bold=True)
        for j, ln in enumerate(d.split("\n")):
            c.text(x + w / 2 + 8, y + 70 + 24 * j, ln, 14, INK, bold=True)
        c.text(x + w / 2, y + 140, sub, 13, MUTED)
        if i < 3:
            c.arrow(x + w + 1, y + h / 2, x + w + gap - 1, y + h / 2, INK, width=3, head=7)

    c.box(24, 284, 450, 84, RED_BG, RED, radius=12, width=2)
    c.text(249, 308, "다르면 답안지를 판정에 맞춰 고치지 않는다", 16, RED, bold=True)
    c.text(249, 340, "공고문을 다시 본다", 15, INK, bold=True)
    c.box(486, 284, 450, 84, AMBER_BG, AMBER, radius=12, width=2)
    c.text(711, 308, "지금 상태는 '답 없음'", 16, AMBER, bold=True)
    c.text(711, 340, "답이 없는 줄은 건너뛰고 '통과'로 세지 않는다", 15, INK, bold=True)

    c.box(24, 388, 912, 68, GRAY_BG, GRAY, radius=12, width=2)
    c.text(480, 410, "같은 날 추가한 안전장치: 모르는 조건을 확정하지 않고, 검사를 통과한 답과 승인 기록만 쓴다 (Golden Test 15개)", 14, INK, bold=True)
    c.text(480, 438, "한계: 문제에서 빠진 조건은 이 시험으로 알 수 없다고 문서에 적었다", 14, MUTED)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    five_days(out / "LH1222-5일-한눈에-보기.png")
    search_recheck(out / "LH1222-새-공고에서-검색-다시-재기.png")
    auto_collect(out / "LH1222-자동-수집과-사람-승인.png")
    golden_answers(out / "LH1222-독립-정답-답안지.png")
    print("saved to", out)
