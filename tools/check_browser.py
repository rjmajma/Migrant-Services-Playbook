"""Browser checks. Start a local server at the workspace parent before running.
Requires Playwright/Chromium; only needed for QA, not for publishing.
"""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright

ROOT=Path(__file__).resolve().parents[1]
BASE='http://127.0.0.1:4175/github-pages-site/docs/'
with sync_playwright() as p:
    browser=p.chromium.launch()
    page=browser.new_page(viewport={'width':1440,'height':1050},device_scale_factor=1)
    errors=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    for name in ['index','module-1','module-2','module-4','glossary','technical-appendix','plataforma']:
        page.goto(BASE+name+'.html',wait_until='networkidle')
        assert page.locator('h1').count()==1,name
        assert page.locator('em, i').count()==0,name+' italic markup'
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),name+' overflow'
    page.goto(BASE+'index.html',wait_until='networkidle')
    page.screenshot(path=str(ROOT/'preview/editorial-overview.png'))
    page.screenshot(path=str(ROOT/'preview/editorial-desktop.png'),full_page=True)
    page.goto(BASE+'glossary.html')
    page.locator('#glossary-filter').fill('API')
    assert page.locator('tbody tr:visible').count()>0
    page.locator('#glossary-filter').fill('zzzz-no-match')
    assert page.locator('tbody tr:visible').count()==0
    page.goto(BASE+'assets/demo.html',wait_until='networkidle')
    original=page.locator('#hires').inner_text()
    assert original=='1,163'
    assert page.locator('#separations').inner_text()=='1,027'
    assert page.locator('#net').inner_text()=='+136'
    page.locator('[data-view="total"]').click()
    assert page.locator('#hires').inner_text()=='404'
    assert page.locator('#separations').inner_text()=='356'
    assert page.locator('#net').inner_text()=='+48'
    page.locator('[data-view="month"]').click()
    assert page.locator('#net').inner_text()=='-32'
    assert page.locator('#month').input_value()=='2025-02'
    page.locator('[data-view="missing"]').click()
    assert page.locator('#empty').is_visible()
    assert page.locator('#net').inner_text()=='—'
    page.locator('#empty-reset').click()
    page.wait_for_function("document.querySelector('#hires').textContent === '1,163'")
    page.locator('#city').select_option('Curitiba')
    assert page.locator('#hires').inner_text()!=original
    assert page.locator('#city-chart .bar-row').count()==1
    page.locator('[data-metric="hires"]').click()
    assert page.locator('[data-metric="hires"]').get_attribute('aria-pressed')=='true'
    page.locator('#month').select_option('2025-03')
    page.locator('#city').select_option('Londrina')
    page.locator('#country').select_option('Argentina')
    assert page.locator('#empty').is_visible()
    page.locator('#empty-reset').click()
    page.wait_for_function("document.querySelector('#hires').textContent === '"+original+"'")
    assert page.locator('[data-metric="net"]').get_attribute('aria-pressed')=='true'
    page.locator('#data-details summary').click()
    displayed_hires=sum(int(t.replace(',','')) for t in page.locator('#data-rows td:nth-child(3)').all_text_contents())
    displayed_separations=sum(int(t.replace(',','')) for t in page.locator('#data-rows td:nth-child(4)').all_text_contents())
    assert displayed_hires==1163 and displayed_separations==1027
    with page.expect_download() as download:
        page.locator('#download').click()
    content=Path(download.value.path()).read_text(encoding='utf-8-sig')
    assert 'SYNTHETIC DEMO' in content
    assert len(content.splitlines())==36
    page.locator('#data-details summary').click()
    page.set_viewport_size({'width':1000,'height':900})
    page.screenshot(path=str(ROOT/'preview/interactive-demo.png'),full_page=True)
    page.goto(BASE+'module-1.html',wait_until='networkidle')
    page.locator('#dashboard-example').scroll_into_view_if_needed()
    page.screenshot(path=str(ROOT/'preview/module-1-example.png'))
    frame=page.locator('.demo-frame')
    frame.scroll_into_view_if_needed()
    child=page.frame_locator('.demo-frame')
    child.locator('[data-view="month"]').click()
    assert child.locator('#net').inner_text()=='-32'
    child.locator('.reset').click()
    child.locator('#data-details summary').click()
    page.wait_for_timeout(200)
    assert float(frame.get_attribute('style').split(':')[1].replace('px;','')) > 1000
    # Mobile navigation, responsive tables, and an embedded demo.
    page.set_viewport_size({'width':390,'height':844})
    for name in ['index','module-1','module-4','technical-appendix','glossary','plataforma']:
        page.goto(BASE+name+'.html',wait_until='networkidle')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),name+' mobile overflow'
        assert not page.locator('.chapter-menu').evaluate('(e)=>e.open')
    page.goto(BASE+'index.html')
    page.locator('.chapter-menu summary').click()
    assert page.locator('.chapter-menu').evaluate('(e)=>e.open')
    page.locator('.chapter-menu summary').click()
    page.screenshot(path=str(ROOT/'preview/editorial-mobile.png'),full_page=True)
    page.goto(BASE+'assets/demo.html',wait_until='networkidle')
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    page.screenshot(path=str(ROOT/'preview/demo-mobile.png'),full_page=True)
    # Content remains readable without JavaScript.
    plain=browser.new_context(java_script_enabled=False)
    nojs=plain.new_page()
    nojs.goto(BASE+'module-2.html')
    assert nojs.locator('h1').is_visible()
    assert nojs.locator('a[href="module-3.html"]').first.is_visible()
    assert not errors,errors
    print(json.dumps({'browser_errors':errors,'checks':'desktop/mobile, subpath hosting, filters, totals, empty state, reset, CSV, iframe resize, glossary, menu, no-JS content'}))
    browser.close()
