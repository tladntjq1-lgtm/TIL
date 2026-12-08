"""2026.12.08 Advanced RAG 1일차(기준선, PDF 준비) 블로그용 그림 4장을 만든다.

사용법: python diagrams_1208b.py <출력 폴더>
그림 파일 이름은 한글로 짓는다. 그림 속 내용은 원본 TIL에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def step_and_hold(path):
    c = Board3(960, 480)
    c.text(480, 34, "오늘 진행한 STEP과 HOLD 지점", 28, bold=True)

    steps = [
        ("01", "환경 확인", "pytest\n350 passed", GREEN, GREEN_BG),
        ("02", "MOCK API", "빈 질문 422\n승인 없는 LIVE 403", GREEN, GREEN_BG),
        ("03", "코드 읽기", "route → retrieve\n→ specialist", GREEN, GREEN_BG),
        ("04", "PDF 준비", "웹용·인쇄용\n2개 파일", GREEN, GREEN_BG),
        ("05", "해시", "파일마다\nSHA256 기록", GREEN, GREEN_BG),
        ("06", "추출 비교", "pypdf FAIL\npypdfium2 PASS", GREEN, GREEN_BG),
        ("07", "청킹", "페이지 단위\n3청크 예상", GREEN, GREEN_BG),
        ("08", "Supabase", "pgvector 0.8.2\n권한 모두 true", GREEN, GREEN_BG),
        ("09-A", "Dry-run", "3청크\n외부 호출 0", GREEN, GREEN_BG),
        ("09-05", "호환성 점검", "HOLD", RED, RED_BG),
    ]
    w, h, gap, x0 = 168, 100, 18, 24
    for i, (num, name, res, color, bg) in enumerate(steps):
        row, col = divmod(i, 5)
        x = x0 + col * (w + gap)
        y = 62 + row * 114
        cx = x + w / 2
        c.box(x, y, w, h, bg, color, radius=12, width=3 if color == RED else 2)
        c.text(cx, y + 16, f"STEP {num}", 14, MUTED, bold=True)
        c.text(cx, y + 36, name, 16, INK, bold=True)
        c.text(cx, y + 72, res, 14, color if color == RED else INK, bold=(color == RED))
        if col < 4:
            c.arrow(x + w + 2, y + h / 2, x + w + gap - 2, y + h / 2, INK, width=2, head=8)

    c.box(24, 290, 912, 56, RED_BG, RED, radius=12)
    c.text(480, 309, "HOLD 이유: Starter Kit은 public 스키마 + service_role 방식을 전제", 16, INK, bold=True)
    c.text(480, 332, "내 환경은 개인 스키마를 쓰므로 그대로 적재하지 않고 멈췄다", 15, INK)

    c.box(24, 358, 912, 112, GRAY_BG, GRAY, radius=12, dash=True)
    c.text(480, 378, "아직 실행하지 않은 것: 모두 NOT_RUN", 18, INK, bold=True)
    items = ["09-B 실제 적재", "LIVE 질문", "LangSmith Trace", "09-C Fixture 복습", "React 개인화", "Vercel Preview"]
    bw, bgap = 140, 14
    bx0 = 24 + (912 - (6 * bw + 5 * bgap)) / 2
    for i, t in enumerate(items):
        bx = bx0 + i * (bw + bgap)
        c.box(bx, 398, bw, 56, "#ffffff", GRAY, radius=8, width=2)
        if " " in t and len(t) > 9:
            a, b = t.split(" ", 1)
            t = a + "\n" + b
        c.text(bx + bw / 2, 426, t, 14, INK)
    c.save(path)


def two_pipelines(path):
    c = Board3(960, 440)
    c.text(480, 34, "RAG는 두 개의 파이프라인", 28, bold=True)

    # 적재
    c.text(24, 80, "적재", 22, BLUE, bold=True, anchor="lm")
    c.text(96, 80, "문서를 넣어 두는 쪽", 15, MUTED, anchor="lm")
    ing = ["PDF", "페이지 텍스트", "청크", "임베딩\n(1536차원)", "pgvector\n저장"]
    w, gap, x0, y = 152, 38, 24, 98
    for i, t in enumerate(ing):
        x = x0 + i * (w + gap)
        c.box(x, y, w, 70, BLUE_BG, BLUE, radius=12)
        c.text(x + w / 2, y + 35, t, 17, INK, bold=True)
        if i < len(ing) - 1:
            c.arrow(x + w + 3, y + 35, x + w + gap - 3, y + 35, INK, width=3, head=10)

    # 질문
    c.text(24, 212, "질문", 22, GREEN, bold=True, anchor="lm")
    c.text(96, 212, "질문에 답하는 쪽", 15, MUTED, anchor="lm")
    qs = ["질문", "질문 벡터", "Top-4 검색", "LLM 답변\n또는 보류"]
    for i, t in enumerate(qs):
        x = x0 + i * (w + gap)
        c.box(x, 230, w, 70, GREEN_BG, GREEN, radius=12)
        c.text(x + w / 2, 265, t, 17, INK, bold=True)
        if i < len(qs) - 1:
            c.arrow(x + w + 3, 265, x + w + gap - 3, 265, INK, width=3, head=10)
    # pgvector -> Top-4 검색 연결 (저장된 벡터를 검색)
    px = x0 + 4 * (w + gap) + w / 2
    sx = x0 + 2 * (w + gap) + w / 2
    c.dashed(px, 168, px, 200, MUTED, width=2)
    c.dashed(px, 200, sx, 200, MUTED, width=2)
    c.arrow(sx, 200, sx, 228, MUTED, width=2, head=8)
    c.text(px - 14, 190, "저장된 벡터를 검색", 13, MUTED, anchor="rm")

    c.box(24, 322, 912, 52, AMBER_BG, AMBER, radius=12)
    c.text(480, 340, "검색 후보가 나왔다 ≠ 답이 맞다", 20, INK, bold=True)
    c.text(480, 362, "검색, 답변 정확도, 출처 일치는 따로 평가한다", 15, INK)

    c.box(24, 386, 912, 40, GRAY_BG, GRAY, radius=12)
    c.text(480, 406, "오늘은 적재를 Dry-run(09-A)까지 확인했고, 실제 적재(09-B)는 NOT_RUN", 15, INK)
    c.save(path)


def mock_live_gate(path):
    c = Board3(960, 440)
    c.text(480, 34, "LIVE 승인 경계: 외부 호출 전에 막는다", 28, bold=True)

    # 요청
    c.box(24, 150, 170, 90, GRAY_BG, GRAY, radius=12)
    c.text(109, 183, "live=true\n요청", 19, INK, bold=True)
    c.arrow(197, 195, 247, 195, INK, width=3, head=11)

    # 검사 상자
    c.box(250, 66, 330, 262, AMBER_BG, AMBER, radius=14, width=3)
    c.text(415, 92, "외부 호출 전에 검사", 18, INK, bold=True)
    c.text(415, 118, "세 조건이 모두 맞아야 통과", 15, MUTED)
    conds = ["LIVE_ENABLED=1", "서버 토큰", "요청 토큰"]
    for i, t in enumerate(conds):
        y = 140 + i * 58
        c.box(272, y, 286, 46, "#ffffff", AMBER, radius=8, width=2)
        c.text(415, y + 23, t, 17, INK, bold=True)
    c.text(415, 316, "하나라도 틀리면 통과 못 함", 14, MUTED)

    # 통과
    c.arrow(583, 130, 650, 130, GREEN, width=3, head=11)
    c.text(618, 104, "모두\n맞음", 14, GREEN, bold=True)
    c.box(654, 90, 282, 80, GREEN_BG, GREEN, radius=12)
    c.text(795, 130, "외부 API 호출로 진행", 18, INK, bold=True)

    # 차단
    c.arrow(583, 262, 650, 262, RED, width=3, head=11)
    c.text(618, 236, "하나라도\n틀림", 14, RED, bold=True)
    c.box(654, 214, 282, 100, RED_BG, RED, radius=12)
    c.text(795, 244, "403 차단", 20, RED, bold=True)
    c.text(795, 282, "외부 호출 전이라\n비용 0", 16, INK)

    c.box(24, 346, 912, 76, BLUE_BG, BLUE, radius=12)
    c.text(480, 368, "MOCK에서 sources가 비어 있는 것은 실패가 아니라 정상 계약", 18, INK, bold=True)
    c.text(480, 398, "STEP 02 확인: 빈 질문 422, 공백 질문 422, 승인 없는 LIVE 403", 15, INK)
    c.save(path)


def pdf_extract_compare(path):
    c = Board3(960, 460)
    c.text(480, 34, "같은 PDF 3페이지, 추출 결과 비교", 28, bold=True)

    panels = [
        ("pypdf", [381, 512, 707], "한글 본문이 엉뚱한 문자로 깨짐", "FAIL", RED, RED_BG),
        ("pypdfium2", [394, 505, 710], "한글 정상", "PASS", GREEN, GREEN_BG),
    ]
    pw, gap, x0, y0, ph = 444, 24, 24, 62, 258
    maxlen = 250
    for k, (name, nums, korean, verdict, color, bg) in enumerate(panels):
        x = x0 + k * (pw + gap)
        c.box(x, y0, pw, ph, "#ffffff", color, radius=14, width=3)
        c.box(x, y0, pw, 44, bg, color, radius=14, width=3)
        c.text(x + pw / 2, y0 + 22, name, 22, color, bold=True)
        c.text(x + 20, y0 + 66, "페이지별 글자 수", 14, MUTED, bold=True, anchor="lm")
        for i, n in enumerate(nums):
            y = y0 + 92 + i * 36
            c.text(x + 20, y + 12, f"{i + 1}쪽", 15, INK, bold=True, anchor="lm")
            bar = maxlen * n / 710
            c.box(x + 72, y, bar, 24, GRAY_BG, GRAY, radius=6, width=2)
            c.text(x + 72 + bar + 10, y + 12, str(n), 16, INK, bold=True, anchor="lm")
        c.box(x + 16, y0 + 206, pw - 32, 40, bg, color, radius=10, width=2)
        c.text(x + pw / 2, y0 + 226, f"{korean} → {verdict}", 17, color, bold=True)

    c.box(24, 336, 912, 60, AMBER_BG, AMBER, radius=12)
    c.text(480, 356, "글자 수만으로 품질을 판단하면 안 된다", 20, INK, bold=True)
    c.text(480, 382, "숫자는 비슷했는데 pypdf는 내용이 깨졌다", 15, INK)

    c.text(480, 418, "남은 한계: 장식 글자 분리(A·B·C), 읽는 순서 섞임, 그림 속 글자 미추출", 15, INK)
    c.text(480, 441, "OCR과 이미지 분석은 후속 과제", 15, MUTED)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    step_and_hold(out / "1208b-진행-STEP과-HOLD-지점.png")
    two_pipelines(out / "1208b-적재와-질문-두-파이프라인.png")
    mock_live_gate(out / "1208b-MOCK-LIVE-승인-경계.png")
    pdf_extract_compare(out / "1208b-pypdf-pypdfium2-추출-비교.png")
    print("saved to", out)
