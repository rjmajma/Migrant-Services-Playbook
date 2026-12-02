"""Build the playbook as a portable, dependency-free static website.

Install the build dependency: python3 -m pip install -r requirements.txt
Then run: python3 build.py
"""
from pathlib import Path
import html
import re
import shutil
import markdown

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "docs"
CONTENT = ROOT / "content"
MODULES = [
    "Understand where services break down", "Assess readiness and set priorities",
    "Improve intake", "Choose a case management system", "Run a pilot and learn",
    "Design with service users", "Coordinate across agencies", "Decide how to expand",
    "Keep the service safe and reliable",
]
SUPPORT = [("technical-appendix", "Technical appendix"), ("glossary", "Glossary"),
           ("resources", "Resources"), ("plataforma", "Examples and tools")]
REVIEWS = [("open-questions", "Author questions"), ("accuracy-review", "Accuracy review"),
           ("version-history", "Version history")]

def links(text):
    text = re.sub(r'href="(?:playbook\.md)?#module-(\d+)"', r'href="module-\1.html"', text)
    text = text.replace('href="playbook.md"', 'href="index.html"')
    return re.sub(r'href="([\w-]+)\.md([#\w-]*)"', r'href="\1.html\2"', text)

def render(text):
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])
    body = links(md.convert(text))
    heading_ids = set(re.findall(r'<h[1-6] id="([^"]+)"', body))
    body = re.sub(r'<a id="([^"]+)"></a>', lambda m: '' if m[1] in heading_ids else m[0], body)
    body = re.sub(r'<blockquote>\s*<p><strong>(AUTHOR|DIAGRAM PENDING)',
                  r'<blockquote class="author-note"><p><strong>\1', body)
    body = body.replace("<table>", '<div class="table-scroll" role="region" aria-label="Scrollable table" tabindex="0"><table>')
    body = body.replace("</table>", "</table></div>")
    return body, md.toc_tokens

def navlink(slug, label, current):
    active = ' aria-current="page"' if slug == current else ''
    return f'<a href="{slug}.html"{active}>{label}</a>'

def nav(current):
    modules = ''.join(navlink(f"module-{i}", f'<span class="chapter-no">{i:02}</span><span>{label}</span>', current)
                      for i, label in enumerate(MODULES, 1))
    return f'''<details class="chapter-menu" open><summary>Browse the playbook</summary>
      <nav aria-label="Playbook"><p class="nav-label">Start here</p>{navlink('index', 'About this playbook', current)}
      <p class="nav-label">The nine modules</p>{modules}<p class="nav-label">Supporting material</p>
      {''.join(navlink(s, l, current) for s,l in SUPPORT)}
      <p class="nav-label">Working draft</p>{navlink('open-questions', 'Author questions', current)}</nav></details>'''

def toc_list(tokens):
    items = []
    for t in tokens:
        if t['level'] == 2:
            name = re.sub('<[^>]+>', '', t['name'])
            items.append(f'<li><a href="#{t["id"]}">{name}</a></li>')
        else:
            items.extend(toc_list(t.get('children', [])))
    return items

def page(slug, title, body, tokens=None, kicker="The playbook", pager=""):
    toc = ''.join(toc_list(tokens or []))
    side = f'<aside class="on-this-page"><p class="nav-label">On this page</p><ul>{toc}</ul></aside>' if toc else ''
    document = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · Migrant Digital Service Playbook</title>
<meta name="description" content="A practical guide to improving migrant services: decisions, pilots, coordination, and reliable delivery.">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="assets/styles.css">
<script defer src="assets/site.js"></script></head>
<body><a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><a class="brand" href="index.html">Migrant Digital Service <span class="accent">Playbook</span></a>
<nav aria-label="Quick links"><a href="glossary.html">Glossary</a><a href="plataforma.html">Examples and tools</a></nav></header>
<div class="site-layout"><aside class="sidebar">{nav(slug)}</aside>
<main id="main" tabindex="-1"><p class="eyebrow">{kicker} <span>Working draft · December 2026</span></p>
<article class="prose">{body}</article>{pager}
<footer class="page-footer"><p>This is a working draft. Open decisions and missing sources are marked in the text.</p>
<nav aria-label="Review material">{''.join(navlink(s,l,slug) for s,l in REVIEWS)}</nav></footer></main>{side}</div></body></html>'''
    (OUT / f"{slug}.html").write_text(document, encoding="utf-8")

def build():
    OUT.mkdir(exist_ok=True)
    shutil.copytree(ROOT / "theme", OUT / "assets", dirs_exist_ok=True)
    shutil.copytree(ROOT / "media", OUT / "assets", dirs_exist_ok=True)
    (OUT / ".nojekyll").touch()
    text = (CONTENT / "playbook.md").read_text()
    chunks = re.split(r'<a id="module-(\d+)"></a>\s*', text)
    for i in range(1, len(chunks), 2):
        n, section = int(chunks[i]), chunks[i+1]
        section = re.sub(r'^# PART .+$', '', section, flags=re.M).strip().strip('-').strip()
        section = re.sub(r'^(#{2,4}) ', lambda m: m[1][1:] + ' ', section, flags=re.M)
        body, tokens = render(section)
        pager = '<nav class="page-turn" aria-label="Previous and next modules">'
        pager += navlink(f'module-{n-1}', f'<small>Previous module</small>{MODULES[n-2]}', '') if n > 1 else navlink('index','<small>Start here</small>About the playbook','')
        pager += navlink(f'module-{n+1}', f'<small>Next module</small>{MODULES[n]}', '') if n < 9 else navlink('technical-appendix','<small>Supporting material</small>Technical appendix','')
        page(f'module-{n}', MODULES[n-1], body, tokens, f'Module {n} of 9', pager+'</nav>')
    for slug, label in SUPPORT + REVIEWS:
        if slug == "plataforma":
            body, tokens = render((CONTENT / "plataforma.md").read_text())
        else:
            body, tokens = render((CONTENT / f"{slug}.md").read_text())
        if slug == "glossary":
            body = body.replace('<div class="table-scroll"', '<label class="glossary-label" for="glossary-filter">Find a term</label><input id="glossary-filter" type="search" placeholder="Try API, intake, or governance"><p id="glossary-count" class="small" role="status"></p><div class="table-scroll"', 1)
        page(slug, label, body, tokens, 'Supporting material' if (slug,label) in SUPPORT else 'Editorial review')

    intro = '''<h1>Better services.<br><span class="accent">Clearer decisions.</span></h1>
<p class="standfirst">A practical playbook for teams improving migrant services.</p>
<p>Start with the problems people face. Understand what needs to change, test an approach, and decide what to build on.</p>
<div class="actions"><a class="button" href="module-1.html">Start with Module 1</a><a href="module-1.html#dashboard-example">Try the Module 1 example</a></div>
<hr><h2 id="about">Who this is for</h2><p>Service directors, program managers, policy advisers, government leaders, and project teams. The main text focuses on decisions and working practices. The <a href="technical-appendix.html">technical appendix</a> covers implementation, and the <a href="glossary.html">glossary</a> explains unfamiliar terms.</p>
<h2 id="find-your-place">Find your place</h2><div class="reading-paths">
<div><h3>Considering a change</h3><p>Define the problem and assess readiness.</p><a href="module-1.html">Begin with Modules 1–2</a></div>
<div><h3>Planning a pilot</h3><p>Agree on the work, the team, and responsibilities.</p><a href="module-3.html">Explore Modules 3–7</a></div>
<div><h3>Running a service</h3><p>Review results, funding, and reliability.</p><a href="module-8.html">Use Modules 8–9</a></div></div>
<h2 id="contents">The playbook</h2><ol class="module-index">'''
    intro += ''.join(f'<li><a href="module-{i}.html"><span>Module {i:02}</span>{t}</a></li>' for i,t in enumerate(MODULES,1))
    intro += '''</ol><section class="feature"><p class="eyebrow">A working example</p><h2>Read the figures before using them</h2>
<p>Compare a total with its monthly pattern, check what missing records mean, and see what to examine before adopting an analytics tool.</p>
<a href="plataforma.html"><img src="assets/plataforma-demo.png" loading="lazy" alt="Plataforma’s dashboard rendered locally with clearly labeled synthetic demonstration data."></a>
<p class="small">Actual Plataforma interface, shown with synthetic data. The interactive illustration is separate from the platform.</p>
<a class="button secondary" href="module-1.html#dashboard-example">Read the example and try the demo</a></section>'''
    page('index','About the playbook',intro,kicker='Migrant Digital Service Playbook')
    print(f'Built {len(list(OUT.glob("*.html")))} pages in {OUT}')

if __name__ == "__main__":
    build()
