"""Build the playbook as a portable, dependency-free static website in English and Spanish.

Install the build dependency: python3 -m pip install -r requirements.txt
Then run: python3 build.py

English pages are built from content/ into docs/.
Spanish pages are built from content/es/ into docs/es/.
Every page links to the same page in the other language.
"""
from pathlib import Path
import html
import re
import shutil
import markdown

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "docs"
CONTENT = ROOT / "content"

# Interface text for each language. Page content lives in content/ and content/es/.
TEXT = {
    "en": {
        "out": OUT, "content": CONTENT, "assets": "assets/", "other": "es", "other_prefix": "es/",
        "switch_label": "Ver en español", "switch_short": "ES", "current_short": "EN",
        "site": "Migrant Digital Service Playbook", "brand": 'Migrant Digital Service <span class="accent">Playbook</span>',
        "description": "A practical guide to improving migrant services: decisions, pilots, coordination, and reliable delivery.",
        "skip": "Skip to content", "quick_links": "Quick links", "glossary": "Glossary", "examples": "Examples and tools",
        "browse": "Browse the playbook", "playbook_nav": "Playbook", "start_here": "Start here", "about": "About this playbook",
        "nine_modules": "The nine modules", "supporting": "Supporting material", "working_draft": "Working draft",
        "on_this_page": "On this page", "draft_date": "Working draft · December 2026",
        "footer": "This is a working draft. Open decisions and missing sources are marked in the text.",
        "review_nav": "Review material", "kicker_playbook": "The playbook", "kicker_supporting": "Supporting material",
        "kicker_review": "Editorial review", "module_of": "Module {n} of 9", "pager_label": "Previous and next modules",
        "prev": "Previous module", "next": "Next module", "about_short": "About the playbook",
        "appendix": "Technical appendix", "table_label": "Scrollable table",
        "glossary_find": "Find a term", "glossary_placeholder": "Try API, intake, or governance",
        "modules": [
            "Understand where services break down", "Assess readiness and set priorities",
            "Improve intake", "Choose a case management system", "Run a pilot and learn",
            "Design with service users", "Coordinate across agencies", "Decide how to expand",
            "Keep the service safe and reliable",
        ],
        "support": [("technical-appendix", "Technical appendix"), ("glossary", "Glossary"),
                    ("resources", "Resources"), ("plataforma", "Examples and tools")],
        "reviews": [("open-questions", "Author questions"), ("accuracy-review", "Accuracy review"),
                    ("version-history", "Version history")],
        "intro": '''<h1>Better services.<br><span class="accent">Clearer decisions.</span></h1>
<p class="standfirst">A practical playbook for teams improving migrant services.</p>
<p>Start with the problems people face. Understand what needs to change, test an approach, and decide what to build on.</p>
<div class="actions"><a class="button" href="module-1.html">Start with Module 1</a><a href="module-1.html#dashboard-example">Try the Module 1 example</a></div>
<hr><h2 id="about">Who this is for</h2><p>Service directors, program managers, policy advisers, government leaders, and project teams. The main text focuses on decisions and working practices. The <a href="technical-appendix.html">technical appendix</a> covers implementation, and the <a href="glossary.html">glossary</a> explains unfamiliar terms.</p>
<h2 id="find-your-place">Find your place</h2><div class="reading-paths">
<div><h3>Considering a change</h3><p>Define the problem and assess readiness.</p><a href="module-1.html">Begin with Modules 1–2</a></div>
<div><h3>Planning a pilot</h3><p>Agree on the work, the team, and responsibilities.</p><a href="module-3.html">Explore Modules 3–7</a></div>
<div><h3>Running a service</h3><p>Review results, funding, and reliability.</p><a href="module-8.html">Use Modules 8–9</a></div></div>
<h2 id="contents">The playbook</h2><ol class="module-index">''',
        "module_word": "Module",
        "feature": '''</ol><section class="feature"><p class="eyebrow">A working example</p><h2>Read the figures before using them</h2>
<p>Compare a total with its monthly pattern, check what missing records mean, and see what to examine before adopting an analytics tool.</p>
<a href="plataforma.html"><img src="assets/plataforma-demo.png" loading="lazy" alt="Plataforma’s dashboard rendered locally with clearly labeled synthetic demonstration data."></a>
<p class="small">Actual Plataforma interface, shown with synthetic data. The interactive illustration is separate from the platform.</p>
<a class="button secondary" href="module-1.html#dashboard-example">Read the example and try the demo</a></section>''',
    },
    "es": {
        "out": OUT / "es", "content": CONTENT / "es", "assets": "../assets/", "other": "en", "other_prefix": "../",
        "switch_label": "View in English", "switch_short": "EN", "current_short": "ES",
        "site": "Guía de Servicios Digitales para Personas Migrantes", "brand": 'Guía de Servicios Digitales <span class="accent">para Personas Migrantes</span>',
        "description": "Una guía práctica para mejorar los servicios para personas migrantes: decisiones, pilotos, coordinación y servicios confiables.",
        "skip": "Ir al contenido", "quick_links": "Accesos rápidos", "glossary": "Glosario", "examples": "Ejemplos y herramientas",
        "browse": "Explorar la guía", "playbook_nav": "Guía", "start_here": "Empieza aquí", "about": "Acerca de esta guía",
        "nine_modules": "Los nueve módulos", "supporting": "Material de apoyo", "working_draft": "Borrador de trabajo",
        "on_this_page": "En esta página", "draft_date": "Borrador de trabajo · diciembre de 2026",
        "footer": "Este es un borrador de trabajo. Las decisiones abiertas y las fuentes faltantes están marcadas en el texto.",
        "review_nav": "Material de revisión", "kicker_playbook": "La guía", "kicker_supporting": "Material de apoyo",
        "kicker_review": "Revisión editorial", "module_of": "Módulo {n} de 9", "pager_label": "Módulos anterior y siguiente",
        "prev": "Módulo anterior", "next": "Módulo siguiente", "about_short": "Acerca de la guía",
        "appendix": "Anexo técnico", "table_label": "Tabla desplazable",
        "glossary_find": "Busca un término", "glossary_placeholder": "Prueba con API, registro o gobernanza",
        "modules": [
            "Entender dónde fallan los servicios", "Evaluar la preparación y fijar prioridades",
            "Mejorar el registro inicial", "Elegir un sistema de gestión de casos", "Hacer un piloto y aprender",
            "Diseñar con las personas usuarias", "Coordinar entre instituciones", "Decidir cómo ampliar",
            "Mantener el servicio seguro y confiable",
        ],
        "support": [("technical-appendix", "Anexo técnico"), ("glossary", "Glosario"),
                    ("resources", "Recursos"), ("plataforma", "Ejemplos y herramientas")],
        "reviews": [("open-questions", "Preguntas para el autor"), ("accuracy-review", "Revisión de exactitud"),
                    ("version-history", "Historial de versiones")],
        "intro": '''<h1>Mejores servicios.<br><span class="accent">Decisiones más claras.</span></h1>
<p class="standfirst">Una guía práctica para los equipos que mejoran los servicios para personas migrantes.</p>
<p>Empieza por los problemas que enfrentan las personas. Entiende qué tiene que cambiar, prueba un enfoque y decide sobre qué construir.</p>
<div class="actions"><a class="button" href="module-1.html">Empezar con el Módulo 1</a><a href="module-1.html#dashboard-example">Prueba el ejemplo del Módulo 1</a></div>
<hr><h2 id="about">A quién va dirigida</h2><p>Directores de servicios, gerentes de programa, asesores de política pública, autoridades de gobierno y equipos de proyecto. El texto principal se centra en decisiones y formas de trabajo. El <a href="technical-appendix.html">anexo técnico</a> trata la implementación y el <a href="glossary.html">glosario</a> explica los términos menos conocidos.</p>
<h2 id="find-your-place">Encuentra tu punto de partida</h2><div class="reading-paths">
<div><h3>Si estás considerando un cambio</h3><p>Define el problema y evalúa la preparación.</p><a href="module-1.html">Empieza con los Módulos 1 y 2</a></div>
<div><h3>Si estás planeando un piloto</h3><p>Acuerda el trabajo, el equipo y las responsabilidades.</p><a href="module-3.html">Explora los Módulos 3 a 7</a></div>
<div><h3>Si operas un servicio</h3><p>Revisa resultados, financiamiento y confiabilidad.</p><a href="module-8.html">Usa los Módulos 8 y 9</a></div></div>
<h2 id="contents">La guía</h2><ol class="module-index">''',
        "module_word": "Módulo",
        "feature": '''</ol><section class="feature"><p class="eyebrow">Un ejemplo práctico</p><h2>Lee las cifras antes de usarlas</h2>
<p>Compara un total con su patrón mensual, revisa qué significan los registros faltantes y descubre qué examinar antes de adoptar una herramienta de análisis.</p>
<a href="plataforma.html"><img src="assets/plataforma-demo.png" loading="lazy" alt="Tablero de Plataforma ejecutado localmente con datos sintéticos de demostración claramente identificados."></a>
<p class="small">Interfaz real de Plataforma con datos sintéticos. La ilustración interactiva es independiente de la plataforma.</p>
<a class="button secondary" href="module-1.html#dashboard-example">Lee el ejemplo y prueba la demostración</a></section>''',
    },
}


def links(text):
    text = re.sub(r'href="(?:playbook\.md)?#module-(\d+)"', r'href="module-\1.html"', text)
    text = text.replace('href="playbook.md"', 'href="index.html"')
    return re.sub(r'href="([\w-]+)\.md([#\w-]*)"', r'href="\1.html\2"', text)


def render(text, t):
    md = markdown.Markdown(extensions=["tables", "fenced_code", "toc", "sane_lists"])
    body = links(md.convert(text))
    heading_ids = set(re.findall(r'<h[1-6] id="([^"]+)"', body))
    body = re.sub(r'<a id="([^"]+)"></a>', lambda m: '' if m[1] in heading_ids else m[0], body)
    body = re.sub(r'<blockquote>\s*<p><strong>(AUTHOR|DIAGRAM PENDING|AUTOR|DIAGRAMA PENDIENTE)',
                  r'<blockquote class="author-note"><p><strong>\1', body)
    body = body.replace("<table>", f'<div class="table-scroll" role="region" aria-label="{t["table_label"]}" tabindex="0"><table>')
    body = body.replace("</table>", "</table></div>")
    return body, md.toc_tokens


def navlink(slug, label, current):
    active = ' aria-current="page"' if slug == current else ''
    return f'<a href="{slug}.html"{active}>{label}</a>'


def nav(current, t):
    modules = ''.join(navlink(f"module-{i}", f'<span class="chapter-no">{i:02}</span><span>{label}</span>', current)
                      for i, label in enumerate(t["modules"], 1))
    return f'''<details class="chapter-menu" open><summary>{t["browse"]}</summary>
      <nav aria-label="{t["playbook_nav"]}"><p class="nav-label">{t["start_here"]}</p>{navlink('index', t["about"], current)}
      <p class="nav-label">{t["nine_modules"]}</p>{modules}<p class="nav-label">{t["supporting"]}</p>
      {''.join(navlink(s, l, current) for s, l in t["support"])}
      <p class="nav-label">{t["working_draft"]}</p>{navlink('open-questions', t["reviews"][0][1], current)}</nav></details>'''


def toc_list(tokens):
    items = []
    for tok in tokens:
        if tok['level'] == 2:
            name = re.sub('<[^>]+>', '', tok['name'])
            items.append(f'<li><a href="#{tok["id"]}">{name}</a></li>')
        else:
            items.extend(toc_list(tok.get('children', [])))
    return items


def language_switch(slug, lang, t):
    other = TEXT[t["other"]]
    return (f'<span class="lang-switch"><span class="lang-current" aria-hidden="true">{t["current_short"]}</span>'
            f'<a href="{t["other_prefix"]}{slug}.html" hreflang="{t["other"]}" lang="{t["other"]}">'
            f'<span aria-hidden="true">{t["switch_short"]}</span><span class="visually-hidden">{t["switch_label"]}</span></a></span>')


def page(slug, title, body, lang, tokens=None, kicker=None, pager=""):
    t = TEXT[lang]
    kicker = kicker or t["kicker_playbook"]
    toc = ''.join(toc_list(tokens or []))
    side = f'<aside class="on-this-page"><p class="nav-label">{t["on_this_page"]}</p><ul>{toc}</ul></aside>' if toc else ''
    en_href = f'{slug}.html' if lang == 'en' else f'../{slug}.html'
    es_href = f'es/{slug}.html' if lang == 'en' else f'{slug}.html'
    a = t["assets"]
    document = f'''<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)} · {t["site"]}</title>
<meta name="description" content="{t["description"]}">
<link rel="alternate" hreflang="en" href="{en_href}"><link rel="alternate" hreflang="es" href="{es_href}">
<link rel="icon" href="{a}favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="{a}styles.css">
<script defer src="{a}site.js"></script></head>
<body><a class="skip-link" href="#main">{t["skip"]}</a>
<header class="site-header"><a class="brand" href="index.html">{t["brand"]}</a>
<nav aria-label="{t["quick_links"]}"><a href="glossary.html">{t["glossary"]}</a><a href="plataforma.html">{t["examples"]}</a>{language_switch(slug, lang, t)}</nav></header>
<div class="site-layout"><aside class="sidebar">{nav(slug, t)}</aside>
<main id="main" tabindex="-1"><p class="eyebrow">{kicker} <span>{t["draft_date"]}</span></p>
<article class="prose">{body}</article>{pager}
<footer class="page-footer"><p>{t["footer"]}</p>
<nav aria-label="{t["review_nav"]}">{''.join(navlink(s, l, slug) for s, l in t["reviews"])}</nav></footer></main>{side}</div></body></html>'''
    if lang != 'en':
        document = re.sub(r'(src|href)="assets/', rf'\1="{a}', document)
    (t["out"] / f"{slug}.html").write_text(document, encoding="utf-8")


def build_language(lang):
    t = TEXT[lang]
    modules = t["modules"]
    t["out"].mkdir(parents=True, exist_ok=True)
    text = (t["content"] / "playbook.md").read_text(encoding="utf-8")
    chunks = re.split(r'<a id="module-(\d+)"></a>\s*', text)
    for i in range(1, len(chunks), 2):
        n, section = int(chunks[i]), chunks[i+1]
        section = re.sub(r'^# PART.+$', '', section, flags=re.M).strip().strip('-').strip()
        section = re.sub(r'^(#{2,4}) ', lambda m: m[1][1:] + ' ', section, flags=re.M)
        body, tokens = render(section, t)
        pager = f'<nav class="page-turn" aria-label="{t["pager_label"]}">'
        pager += navlink(f'module-{n-1}', f'<small>{t["prev"]}</small>{modules[n-2]}', '') if n > 1 else navlink('index', f'<small>{t["start_here"]}</small>{t["about_short"]}', '')
        pager += navlink(f'module-{n+1}', f'<small>{t["next"]}</small>{modules[n]}', '') if n < 9 else navlink('technical-appendix', f'<small>{t["supporting"]}</small>{t["appendix"]}', '')
        page(f'module-{n}', modules[n-1], body, lang, tokens, t["module_of"].format(n=n), pager + '</nav>')
    for slug, label in t["support"] + t["reviews"]:
        body, tokens = render((t["content"] / f"{slug}.md").read_text(encoding="utf-8"), t)
        if slug == "glossary":
            body = body.replace('<div class="table-scroll"', f'<label class="glossary-label" for="glossary-filter">{t["glossary_find"]}</label><input id="glossary-filter" type="search" placeholder="{t["glossary_placeholder"]}"><p id="glossary-count" class="small" role="status"></p><div class="table-scroll"', 1)
        kicker = t["kicker_supporting"] if (slug, label) in t["support"] else t["kicker_review"]
        page(slug, label, body, lang, tokens, kicker)

    intro = t["intro"]
    intro += ''.join(f'<li><a href="module-{i}.html"><span>{t["module_word"]} {i:02}</span>{m}</a></li>' for i, m in enumerate(modules, 1))
    intro += t["feature"]
    page('index', t["about_short"], intro, lang, kicker=t["site"])
    return len(list(t["out"].glob("*.html")))


def build():
    OUT.mkdir(exist_ok=True)
    shutil.copytree(ROOT / "theme", OUT / "assets", dirs_exist_ok=True)
    shutil.copytree(ROOT / "media", OUT / "assets", dirs_exist_ok=True)
    (OUT / ".nojekyll").touch()
    counts = {lang: build_language(lang) for lang in TEXT}
    print(f'Built {counts["en"]} English pages in {OUT} and {counts["es"]} Spanish pages in {OUT / "es"}')


if __name__ == "__main__":
    build()
