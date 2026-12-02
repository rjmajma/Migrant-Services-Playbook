# Migrant Digital Service Playbook

A static website in the editorial style, ready for GitHub Pages, in English and Spanish. Every page has an EN/ES switch in the header that opens the same page in the other language. Start with [the setup walkthrough](GITHUB_SETUP.md).

The site includes nine modules, a technical appendix, a searchable glossary, resources, author questions, and an accuracy review. Module 1 contains an interactive dashboard illustration. A separate example page shows a screenshot of the actual Plataforma interface alongside the illustration.

## Preview

Open `docs/index.html` in a browser. Navigation, styles, and the demo work from the included files. For a hosted preview, run `python3 -m http.server 8000 --directory docs` from this folder and visit `http://localhost:8000`. Stop the preview with Control-C.

## Files

| Location | Purpose |
|---|---|
| `docs/` | Complete website to publish; already built |
| `content/` | Editable Markdown text; `playbook.md` contains all nine modules |
| `content/es/` | Spanish translation of every file in `content/`, built into `docs/es/` |
| `theme/` | Styles, navigation behavior, and the interactive illustration |
| `media/` | Source screenshot copied into the site during a build |
| `build.py` | Turns the content into web pages; also contains the homepage and navigation text |
| `requirements.txt` | The one dependency needed to rebuild the site |
| `automation/publish.yml` | Optional automatic publishing recipe; inactive until installed |
| `tools/` | Link checks, browser checks, and screenshot reproduction helper |
| `preview/` | Desktop, mobile, and demo screenshots for review |
| `PLATAFORMA_PREVIEW.md` | Screenshot origin and demonstration-data details |

## Update the Text

Edit the relevant file in `content/`, and the matching Spanish file in `content/es/`. Interface labels (navigation, homepage, footer) for both languages are in the `TEXT` section at the top of `build.py`. The demo's Spanish page is `theme/demo.es.html`; its Spanish messages are in `theme/demo.js`. To update all the web pages from those files, run these commands from this folder:

```sh
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
python3 build.py
python3 tools/check_site.py
```

On later edits, activate the environment and run the final two commands. Upload the changed source files and the rebuilt `docs/` folder. The website does not need Python, Node, a database, or a separate application server to run. Do not upload `.venv/`.

If you prefer editing the text directly on GitHub, use the optional automatic publishing setup in the walkthrough. It rebuilds the site from your text after each change on `main`.

The generated HTML is also directly editable, but a later rebuild will overwrite those edits. Keep lasting changes in `content/`, `theme/`, or `build.py`.

## Draft Status

The author notes remain visible by request. Credits, licensing, some case-study evidence, diagrams, and the readiness decision rule are still open. See `content/open-questions.md`; this package does not claim they have been resolved. Publishing the current `docs/` folder publishes those draft notes and the review pages too.

The older Word and HTML exports in the original archive have not been regenerated. The website's current source is this package's `content/` folder. The earlier revision remains separately preserved in the workspace.

## Verification

The delivered build was checked for local links and fragments, duplicate IDs, image descriptions, desktop and mobile layout, and operation from a repository-style URL path. Browser checks covered the menu, glossary search, demo filtering, measures, reset, no-data state, CSV download, and embedded height adjustment. The main content is readable with JavaScript disabled. This is a functional review, not a complete accessibility audit or a test of a live GitHub deployment.

The demo uses synthetic aggregate data. It is original code for this playbook, not a redistribution of the Plataforma application. No publisher credit or blanket license for third-party material has been assumed.
