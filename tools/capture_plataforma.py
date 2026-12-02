"""Capture the real Plataforma UI with explicitly synthetic API responses.

Run its frontend locally with VITE_MSW=0 and VITE_API_BASE_URL=http://127.0.0.1:4174.
Requires Playwright and its Chromium browser. This does not use the project's dataset.
"""
import json
from pathlib import Path
from urllib.parse import urlparse
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
def rows(values):
    return {"rows": values, "missing_fields": []}

countries = [("Venezuela", 120), ("Haiti", 80), ("Paraguai", 60), ("Argentina", 40)]
municipalities = [("Curitiba", 2200), ("Maringa", 1300), ("Londrina", 900)]
# The country/sector and municipality values mirror the repository's demo handlers.
# All other values below are additional synthetic fixtures, not research findings.
fixtures = {
    "available_ufs": ["PR"],
    "available_competencias": ["2025-01", "2025-02", "2025-03", "2025-04"],
    "kpi_panel": {"uf": "PR", "competencia": "2025-04", "total_records": 300,
                  "salary_mean": 2766.67, "salary_median": 2700, "salary_p90": 3900,
                  "countries_count": 4, "missing_fields": []},
    "top_countries": rows([{"pais": p, "total": n} for p, n in countries]),
    "top_municipios_mov": rows([{"municipio": m, "saldo_sum": n} for m, n in municipalities]),
    "timeseries_saldo": rows([{"competenciamov": f"2025-0{i}", "saldo_sum": n}
                             for i, n in enumerate([2200, 3100, 2700, 4400], 1)]),
    "salary_by_age_gender": rows([{"faixa_etaria": a, "sexo": s, "salario_medio": n, "total": 25}
        for a, s, n in [("18–24", "Masculino", 2200), ("18–24", "Feminino", 2100),
                        ("25–39", "Masculino", 2900), ("25–39", "Feminino", 2800),
                        ("40–59", "Masculino", 3400), ("40–59", "Feminino", 3300)]]),
    "salary_box_by_education": rows([{"nivel_instrucao": "Ensino médio", "min_salary": 1600,
         "q1_salary": 2200, "median_salary": 2700, "q3_salary": 3200, "max_salary": 4500, "total": 300}]),
    "treemap_sector_country": [
        {"secao": sector, "pais": p, "contagem": n, "salario_medio": salary}
        for (p, n), sector, salary in zip(countries, ["Industria", "Industria", "Comercio", "Construcao"],
                                         [2800, 2400, 3100, 2600])],
    "heatmap_salary_sector_age": {"rows": ["Industria", "Comercio"], "cols": ["18–24", "25–39"],
                                   "values": [[2400, 2800], [2300, 3100]], "missing_fields": []},
    "table": rows([]),
}

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page(viewport={"width": 1440, "height": 1470}, device_scale_factor=1)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    def serve(route):
        key = urlparse(route.request.url).path.rsplit("/", 1)[-1]
        if key not in fixtures:
            raise ValueError(f"Unmocked endpoint: {key}")
        route.fulfill(status=200, content_type="application/json", body=json.dumps(fixtures[key]))
    page.route("http://127.0.0.1:4174/api/**", serve)
    page.goto("http://127.0.0.1:4174/dashboard?uf=PR&competencia=2025-04", wait_until="networkidle")
    page.wait_for_timeout(1800)
    # Annotation only: retain the interface, but remove claims that these fixtures are RAIS results.
    page.evaluate("""() => {
      const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      const nodes = []; while (walker.nextNode()) nodes.push(walker.currentNode);
      nodes.forEach(n => { n.textContent = n.textContent
        .replaceAll('(dados RAIS)', '(dados simulados)')
        .replaceAll('Fonte: RAIS 2025. Elaboração do autor.', 'Prévia local: dados sintéticos para demonstração.'); });
      const label = document.createElement('div');
      label.textContent = 'LOCAL PREVIEW · SYNTHETIC DEMONSTRATION DATA · NOT PUBLISHED RESULTS';
      label.style.cssText = 'position:fixed;top:0;left:0;right:0;height:40px;display:flex;align-items:center;justify-content:center;background:#713d29;color:white;font:700 14px Arial;letter-spacing:.06em;z-index:9999';
      document.body.prepend(label);
    }""")
    page.add_style_tag(content="body{padding-top:40px}header{top:40px!important}")
    page.screenshot(path=str(ROOT / "docs/assets/plataforma-demo.png"))
    print(json.dumps({"browser_errors": errors, "canvas_charts": page.locator('canvas').count()}))
    browser.close()
