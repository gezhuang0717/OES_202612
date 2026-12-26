"""Run with python test_browser.py [path-to-chrome] after installing Playwright."""
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright
here=Path(__file__).resolve().parent
chrome=Path(sys.argv[1] if len(sys.argv)>1 else 'build/chrome').resolve()
with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True,**({'executable_path':str(chrome)} if chrome.exists() else {}))
    page=browser.new_page(viewport={'width':1050,'height':1000},offline=True)
    errors=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: errors.append(r.url) if not r.url.startswith('file:') else None)
    page.goto((here/'HFB_check.html').as_uri())
    assert page.locator('#shift').text_content()=='+139 keV'
    assert page.locator('#quantity').input_value()=='oes_ro_n'
    assert '4 of 4' in page.locator('#cov').inner_text()
    assert page.locator('#nuclide option').count()==15 and page.locator('#quantity option').count()==29
    assert page.evaluate("""() => data.rows.every(r=>{A=r.A;q=r.quantity;render();return el('shift').textContent===(r.HFB17_minus_old===null?'Unavailable':num(r.HFB17_minus_old,true)+' keV')&&[r.HFB17,r.old,r.HFB24,r.HFB27_RIPL4,r.AME26].every((v,i)=>document.querySelectorAll('.row:not(.head)')[i].children[1].textContent===num(v))})""")
    page.locator('#presets button').nth(1).click()
    assert page.locator('#shift').text_content()=='+1,627 keV'
    page.locator('#lang').click()
    assert page.locator('#shift').text_content()=='+1,627 keV'
    assert page.evaluate("""() => data.rows.every(r=>{A=r.A;q=r.quantity;render();return el('shift').textContent===(r.HFB17_minus_old===null?'缺失':num(r.HFB17_minus_old,true)+' keV')&&[r.HFB17,r.old,r.HFB24,r.HFB27_RIPL4,r.AME26].every((v,i)=>document.querySelectorAll('.row:not(.head)')[i].children[1].textContent===num(v))})""")
    page.locator('#presets button').nth(1).click()
    for w in [320,375,430,800,1024]:
        page.set_viewport_size(dict(width=w,height=850))
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    page.locator('#presets button').nth(2).click()
    assert page.locator('#shift').text_content()=='缺失'
    assert '零' in page.locator('#notice').text_content()
    page.locator('#lang').click()
    page.locator('#nuclide').select_option('100')
    page.locator('#quantity').select_option('oes_ro_n')
    assert page.locator('#shift').text_content()=='−1,707.5 keV'
    assert 'unavailable' in page.locator('#notice').text_content()
    page.locator('#presets button').nth(0).click()
    assert page.locator('#shift').text_content()=='+139 keV'
    assert not errors,errors
    browser.close()
    print('PASS: offline file, all 435 example rows, bilingual presets, null handling, five viewport widths')
