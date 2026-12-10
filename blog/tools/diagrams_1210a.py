"""2026.12.10 어휘 불일치 퀴즈 글 블로그용 그림 4장을 만든다.

사용법: python diagrams_1210a.py <출력 폴더>
그림 파일 이름은 한글로 짓는다. 그림 속 내용은 원본 TIL에 있는 것만 쓴다.
"""
import sys
from pathlib import Path

from diagrams_1118 import Board3
from diagrams_python_01 import (
    AMBER, AMBER_BG, BLUE, BLUE_BG, GRAY, GRAY_BG, GREEN, GREEN_BG, INK, MUTED, RED, RED_BG,
)


def word_mismatch(path):
    c = Board3(960, 420)
    c.text(480, 34, "뜻은 같은데 단어가 달라서 BM25가 놓친다", 28, bold=True)

    # 질문
    c.box(24, 80, 400, 110, BLUE_BG, BLUE)
    c.text(224, 106, "질문", 15, MUTED, bold=True)
    c.text(224, 150, "'낮에 먹는 밥값 얼마예요?'", 21, BLUE, bold=True)

    # 문서
    c.box(536, 80, 400, 110, GRAY_BG, GRAY)
    c.text(736, 106, "질문을 바꾸기 전 표현 (교안 예시)", 15, MUTED, bold=True)
    c.text(736, 150, "'점심 식권 가격 알려줘'", 21, INK, bold=True)

    # 가운데: 뜻은 같음
    c.dashed(430, 135, 530, 135, GREEN, width=3)
    c.text(480, 116, "뜻은 같다", 16, GREEN, bold=True)

    # BM25 판정
    c.box(24, 222, 912, 100, RED_BG, RED, radius=12)
    c.text(480, 252, "BM25: 같은 단어가 나오는 빈도로 찾는다", 19, INK, bold=True)
    c.text(480, 288, "단어의 형태가 일치하지 않아서 문서를 못 찾는다", 19, RED, bold=True)

    c.box(24, 340, 912, 62, AMBER_BG, AMBER, radius=12)
    c.text(480, 371, "이 현상의 이름이 어휘 불일치(Vocabulary Mismatch)", 19, INK, bold=True)
    c.save(path)


def same_query_compare(path):
    c = Board3(960, 460)
    c.text(480, 34, "같은 질문, 다른 결과 (교안 실습 결과)", 28, bold=True)

    c.box(24, 66, 912, 66, AMBER_BG, AMBER, radius=12)
    c.text(480, 99, "'새로 들어온 신입 직원 교육은 어디서 하나요?'", 21, INK, bold=True)

    # BM25
    c.box(24, 164, 440, 200, RED_BG, RED)
    c.text(244, 192, "BM25", 22, RED, bold=True)
    c.text(244, 238, "'정보보안 규정' 문서 (엉뚱함)", 19, INK, bold=True)
    c.text(244, 292, "어휘 불일치\n질문의 표면적 단어와 비슷한\n단어가 있는 문서를 반환", 16, INK)

    # 벡터
    c.box(496, 164, 440, 200, GREEN_BG, GREEN)
    c.text(716, 192, "벡터 검색", 22, GREEN, bold=True)
    c.text(716, 238, "'OJT 교육' 문서 (정확)", 19, INK, bold=True)
    c.text(716, 292, "'신입 직원'과 '신규 입사자'의\n의미적 유사성을 포착", 16, INK)

    c.vec(380, 134, 244, 160, INK, width=3, head=10)
    c.vec(580, 134, 716, 160, INK, width=3, head=10)

    c.box(24, 384, 912, 56, GRAY_BG, GRAY, radius=12)
    c.text(480, 412, "교안 실습에서 나온 결과이고, 직접 다시 돌려 본 것은 아니다", 17, INK, bold=True)
    c.save(path)


def mismatch_vs_hallucination(path):
    c = Board3(960, 460)
    c.text(480, 34, "3번 오답: 어휘 불일치와 환각은 일어나는 단계가 다르다", 26, bold=True)

    # 파이프라인
    c.box(24, 70, 250, 74, GRAY_BG, GRAY)
    c.text(149, 107, "질문", 20, INK, bold=True)
    c.arrow(278, 107, 330, 107, INK, width=3, head=10)
    c.box(334, 70, 290, 74, BLUE_BG, BLUE)
    c.text(479, 107, "검색 단계 (BM25)", 20, BLUE, bold=True)
    c.arrow(628, 107, 680, 107, INK, width=3, head=10)
    c.box(684, 70, 252, 74, GREEN_BG, GREEN)
    c.text(810, 107, "생성 단계 (LLM)", 20, GREEN, bold=True)

    # 어휘 불일치 (검색)
    c.box(24, 176, 440, 170, BLUE_BG, BLUE)
    c.text(244, 204, "어휘 불일치  (정답)", 20, BLUE, bold=True)
    c.text(244, 262, "뜻은 같은데 표기가 달라서\n문서를 못 찾음 = 누락", 18, INK)
    c.text(244, 322, "검색의 실패", 17, BLUE, bold=True)

    # 환각 (생성)
    c.box(496, 176, 440, 170, RED_BG, RED)
    c.text(716, 204, "환각  (내가 쓴 답)", 20, RED, bold=True)
    c.text(716, 262, "LLM이 근거 없는 내용을\n사실처럼 말함 = 지어냄", 18, INK)
    c.text(716, 322, "생성의 실패", 17, RED, bold=True)

    c.vec(479, 148, 244, 172, BLUE, width=3, head=10)
    c.vec(810, 148, 716, 172, RED, width=3, head=10)

    c.box(24, 368, 912, 72, AMBER_BG, AMBER, radius=12)
    c.text(480, 392, "핵심 단서: \"키워드 기반 검색 엔진이 문서를 누락시킨다\"", 18, INK, bold=True)
    c.text(480, 422, "누락은 검색의 실패이지 생성의 실패가 아니다", 17, INK)
    c.save(path)


def code_embedding(path):
    c = Board3(960, 440)
    c.text(480, 34, "고유 코드는 왜 BM25가 더 안정적인가", 28, bold=True)

    c.box(24, 68, 912, 54, AMBER_BG, AMBER, radius=12)
    c.text(480, 95, "개념 이해용: 오류 코드 ERR_902 같은 고유 문자열을 검색할 때", 18, INK, bold=True)

    # BM25
    c.box(24, 148, 440, 190, GREEN_BG, GREEN)
    c.text(244, 176, "BM25", 22, GREEN, bold=True)
    c.text(244, 232, "코드 문자열의 형태를\n그대로 일치시킨다", 19, INK)
    c.text(244, 304, "더 안정적이다", 19, GREEN, bold=True)

    # 임베딩
    c.box(496, 148, 440, 190, RED_BG, RED)
    c.text(716, 176, "벡터 임베딩", 22, RED, bold=True)
    c.text(716, 232, "문장 전체의 맥락을 압축하며\n희귀한 코드의 세부 문자를 놓친다", 18, INK)
    c.text(716, 304, "주변 단어의 평균적 의미로 흡수", 18, RED, bold=True)

    c.box(24, 358, 912, 62, GRAY_BG, GRAY, radius=12)
    c.text(480, 389, "미세한 차이를 노이즈로 처리하거나 뭉갤 수 있다", 19, INK, bold=True)
    c.save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    word_mismatch(out / "1210a-낮에-먹는-밥값과-점심-식권-가격.png")
    same_query_compare(out / "1210a-신입-직원-교육-BM25-vs-벡터.png")
    mismatch_vs_hallucination(out / "1210a-3번-오답-어휘-불일치-vs-환각.png")
    code_embedding(out / "1210a-고유-코드와-임베딩.png")
    print("saved to", out)
