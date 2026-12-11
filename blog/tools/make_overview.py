"""blog/README.md 와 각 글의 source.md 로 블로그 글 모음 HTML(blog/overview.html)을 만든다.

사용법 (저장소 루트에서):  python blog/tools/make_overview.py
- 글 목록과 그림 수는 blog/README.md 의 표에서 읽는다.
- 한 줄 요약은 각 글 source.md 의 "오늘의 한 줄 정리" 아래 첫 문단에서 가져온다(없으면 도입 첫 문단).
- 새 글을 추가하면 CATEGORIES 에 폴더 이름을 넣고 다시 실행한다.
"""
import html
import re
from pathlib import Path

BLOG = Path(__file__).resolve().parent.parent
REPO_URL = "https://github.com/tladntjq1-lgtm/TIL/blob/main/blog/posts"

# (분류 이름, 설명, 글 폴더 목록)
CATEGORIES = [
    ("개발 환경과 Git/GitHub", "환경 세팅, 패키지 관리, Git 스냅샷, 팀 협업 흐름",
     ["day-01", "day-02", "project-team"]),
    ("Python 기초", "변수부터 클래스, 재귀, 오답노트까지",
     ["0811", "0812", "0813", "0818"]),
    ("데이터베이스 (SQL)", "DDL/DML, JOIN, 서브쿼리, ERD, pandas 교차 검증",
     ["0819", "0820", "0921", "0923", "1021b"]),
    ("데이터 분석 (Pandas)", "DataFrame, 결측치, EDA, 분석 자동화 파이프라인",
     ["0821", "0825", "1015"]),
    ("프론트엔드와 Next.js", "Flexbox·Grid, JavaScript DOM, Next.js, FastAPI 연동",
     ["1021a", "1014", "1110"]),
    ("백엔드 (FastAPI, Django, 배포)", "요청 흐름, Pydantic, 로그, N+1, EC2, Django 세팅",
     ["1029", "1102", "1103", "1105", "1106", "project-django"]),
    ("AI/ML 이론과 AI 리터러시", "어텐션, 프롬프팅, 경사하강법, 환각, AI 활용 전략",
     ["0922", "0929", "1001", "1020", "ai-tutor", "1118"]),
    ("RAG 기초와 검색", "파이프라인, 청킹, 하이브리드 검색, 라우팅, 어휘 불일치, 오류 유형",
     ["1117a", "1117b", "1119", "1207", "1208a", "1209a", "1210a", "1211a"]),
    ("Agent, Tool Calling, MCP", "도구 호출, MCP, 계획-실행-검증, State와 Memory, 평가, HTTP API",
     ["1201a", "1201b", "1202a", "1202b", "1202c", "1202d"]),
    ("Advanced RAG", "기준선 만들기, 개인 스키마 적재, LangChain(LCEL), Document와 Splitter, 임베딩과 적재 상태",
     ["1208b", "1209b", "1209c", "1210b", "1211b", "1211c"]),
    ("프로젝트 기록", "출석 키오스크와 Brother RAG Agent 프로젝트",
     ["project-kiosk", "1120", "1121", "1124", "1125", "1126", "1127", "1130"]),
]

ROW = re.compile(r"^\| \[(.+)\]\(posts/([^/]+)/README\.md\) \| (\d+)장 \|", re.M)


def clean(text: str) -> str:
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"^\s*[-*]\s+", "", text)
    return re.sub(r"\s+", " ", text).strip()


def summary(folder: str) -> str:
    src = BLOG / "posts" / folder / "source.md"
    if not src.exists():
        return ""
    lines = src.read_text(encoding="utf-8").split("\n")
    for i, line in enumerate(lines):
        if re.match(r"^##\s*(오늘의 )?한 줄", line):
            for nxt in lines[i + 1:]:
                if nxt.strip() and not nxt.startswith("#"):
                    return clean(nxt)
    # 한 줄 정리가 없는 글: 제목 다음 첫 문단
    for nxt in lines[1:]:
        if nxt.strip() and not nxt.startswith(("#", "|", "-", ">", "```")):
            return clean(nxt)
    return ""


def split_title(full: str):
    m = re.match(r"^\[([^\]]*\d{4}\.\d{2}\.\d{2}[^\]]*)\]\s*(.*)$", full)
    if m:
        return m.group(1), m.group(2)
    m = re.match(r"^\[([^\]]+)\]\s*(.*)$", full)
    if m:
        return m.group(1), m.group(2)
    return "", full


def main():
    rows = {m.group(2): (m.group(1), int(m.group(3))) for m in ROW.finditer((BLOG / "README.md").read_text(encoding="utf-8"))}
    used = {f for _, _, fs in CATEGORIES for f in fs}
    missing = [f for f in rows if f not in used]
    unknown = [f for f in used if f not in rows]
    if missing or unknown:
        raise SystemExit(f"분류에 없는 글: {missing} / 목록에 없는 폴더: {unknown}")

    total_posts = len(rows)
    total_imgs = sum(n for _, n in rows.values())

    nav, sections = [], []
    for idx, (name, desc, folders) in enumerate(CATEGORIES):
        sid = f"c{idx}"
        nav.append(f'<a href="#{sid}" class="chip" data-cat="{sid}">{html.escape(name)}<span>{len(folders)}</span></a>')
        cards = []
        for f in folders:
            full, imgs = rows[f]
            date, title = split_title(full)
            sm = summary(f)
            url = f"{REPO_URL}/{f}/README.md"
            search = html.escape((full + " " + sm).lower(), quote=True)
            cards.append(
                f'<a class="card" href="{url}" target="_blank" rel="noopener" data-s="{search}">'
                f'<div class="meta"><span class="date">{html.escape(date) if date else "&nbsp;"}</span>'
                f'<span class="imgs">그림 {imgs}장</span></div>'
                f'<h3>{html.escape(title)}</h3>'
                f'<p>{html.escape(sm) if sm else ""}</p></a>'
            )
        sections.append(
            f'<section id="{sid}"><div class="sh"><h2>{html.escape(name)}</h2>'
            f'<span class="cnt">{len(folders)}편</span></div>'
            f'<p class="desc">{html.escape(desc)}</p><div class="grid">{"".join(cards)}</div></section>'
        )

    page = TEMPLATE.format(
        posts=total_posts, imgs=total_imgs, cats=len(CATEGORIES),
        nav="".join(nav), sections="".join(sections),
    )
    out = BLOG / "overview.html"
    out.write_text(page, encoding="utf-8")
    print(f"saved {out} ({total_posts} posts, {total_imgs} images, {len(CATEGORIES)} categories)")


TEMPLATE = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>블로그 글 모음</title>
<style>
:root {{
  --bg:#f6f7f9; --surface:#ffffff; --ink:#1f2933; --muted:#667085; --line:#e3e6ea;
  --accent:#2563eb; --accent-bg:#e8f0fe;
}}
@media (prefers-color-scheme: dark) {{
  :root {{ --bg:#14171c; --surface:#1d2128; --ink:#e6e9ee; --muted:#9aa3b0; --line:#2c323b;
           --accent:#7aa7ff; --accent-bg:#233252; }}
}}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--bg); color:var(--ink);
        font-family:"Malgun Gothic","Apple SD Gothic Neo","Noto Sans KR",system-ui,sans-serif; line-height:1.6; }}
header {{ max-width:1100px; margin:0 auto; padding:40px 16px 8px; }}
h1 {{ margin:0 0 6px; font-size:28px; }}
.sub {{ color:var(--muted); margin:0 0 20px; }}
.stats {{ display:flex; gap:12px; flex-wrap:wrap; margin-bottom:20px; }}
.stat {{ background:var(--surface); border:1px solid var(--line); border-radius:12px; padding:10px 18px; }}
.stat b {{ font-size:22px; display:block; line-height:1.2; }}
.stat span {{ color:var(--muted); font-size:13px; }}
.tools {{ position:sticky; top:0; z-index:5; background:var(--bg); padding:10px 0 12px;
          border-bottom:1px solid var(--line); }}
#q {{ width:100%; padding:11px 14px; font-size:16px; border:1px solid var(--line); border-radius:10px;
      background:var(--surface); color:var(--ink); }}
.chips {{ display:flex; gap:8px; flex-wrap:wrap; margin-top:10px; }}
.chip {{ text-decoration:none; color:var(--ink); background:var(--surface); border:1px solid var(--line);
         padding:5px 12px; border-radius:999px; font-size:14px; }}
.chip span {{ margin-left:6px; color:var(--muted); }}
.chip:hover {{ border-color:var(--accent); color:var(--accent); }}
main {{ max-width:1100px; margin:0 auto; padding:8px 16px 60px; }}
section {{ margin-top:32px; scroll-margin-top:130px; }}
.sh {{ display:flex; align-items:baseline; gap:10px; border-bottom:2px solid var(--ink); padding-bottom:6px; }}
.sh h2 {{ margin:0; font-size:22px; }}
.cnt {{ color:var(--muted); font-size:14px; }}
.desc {{ color:var(--muted); margin:8px 0 14px; font-size:14px; }}
.grid {{ display:grid; grid-template-columns:repeat(auto-fill,minmax(300px,1fr)); gap:14px; }}
.card {{ display:block; text-decoration:none; color:inherit; background:var(--surface); border:1px solid var(--line);
         border-radius:12px; padding:14px 16px; transition:border-color .15s, transform .15s; }}
.card:hover {{ border-color:var(--accent); transform:translateY(-2px); }}
.meta {{ display:flex; justify-content:space-between; font-size:12px; color:var(--muted); margin-bottom:6px; }}
.date {{ color:var(--accent); font-weight:700; }}
.card h3 {{ margin:0 0 6px; font-size:16px; line-height:1.4; }}
.card p {{ margin:0; font-size:13px; color:var(--muted);
          display:-webkit-box; -webkit-line-clamp:3; -webkit-box-orient:vertical; overflow:hidden; }}
.hide {{ display:none; }}
#none {{ display:none; text-align:center; color:var(--muted); padding:40px 0; }}
footer {{ text-align:center; color:var(--muted); font-size:13px; padding:0 16px 40px; }}
@media (max-width:560px) {{ h1 {{ font-size:23px; }} .grid {{ grid-template-columns:1fr; }} }}
</style>
</head>
<body>
<header>
  <h1>블로그 글 모음</h1>
  <p class="sub">부트캠프에서 공부한 내용을 티스토리에 정리한 글을 주제별로 모았다. 카드를 누르면 글(GitHub)이 열린다.</p>
  <div class="stats">
    <div class="stat"><b>{posts}</b><span>글</span></div>
    <div class="stat"><b>{imgs}</b><span>그림</span></div>
    <div class="stat"><b>{cats}</b><span>주제</span></div>
  </div>
  <div class="tools">
    <input id="q" type="search" placeholder="제목이나 내용으로 찾기 (예: RAG, 환각, SQL)" autocomplete="off">
    <div class="chips">{nav}</div>
  </div>
</header>
<main>
  {sections}
  <div id="none">찾는 글이 없다.</div>
</main>
<footer>이 페이지는 blog/tools/make_overview.py 로 만들었다.</footer>
<script>
const q = document.getElementById('q');
q.addEventListener('input', () => {{
  const v = q.value.trim().toLowerCase();
  let any = false;
  document.querySelectorAll('section').forEach(sec => {{
    let shown = 0;
    sec.querySelectorAll('.card').forEach(c => {{
      const ok = !v || c.dataset.s.includes(v);
      c.classList.toggle('hide', !ok);
      if (ok) shown++;
    }});
    sec.classList.toggle('hide', shown === 0);
    if (shown) any = true;
  }});
  document.getElementById('none').style.display = any ? 'none' : 'block';
}});
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
