"""Supply the path to the Hugo/CoN_PT public tree. Only files within that directory are served."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import sys,csv,io,mimetypes,math
from urllib.parse import urlsplit,unquote
BASE=Path(sys.argv[1]).resolve()
def handler(route):
    url=urlsplit(route.request.url)
    if url.hostname!='gezhuang0717.github.io':return route.abort()
    f=(BASE/unquote(url.path).lstrip('/')).resolve()
    if f.is_dir():f=f/'index.html'
    if BASE in f.parents and f.is_file():return route.fulfill(path=f,content_type=mimetypes.guess_type(str(f))[0] or 'application/octet-stream')
    return route.fulfill(status=404,body="no file")
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=sys.argv[2] if len(sys.argv)>2 else None,args=['--no-sandbox'])
 for lang,width in [('index',1365),('zh',390)]:
    pg=b.new_page(viewport=dict(width=width,height=890))
    pg.route('**/*',handler);errors=[]
    pg.on('pageerror',lambda e:errors.append(str(e)))
    pg.set_default_timeout(25000)
    pg.goto('https://gezhuang0717.github.io/CoN_PT/'+lang+'.html#nuclide-chart',wait_until='domcontentloaded')
    pg.wait_for_selector('[name=nc-model] option[value=hfb17]',state='attached')
    select=pg.locator('[name=nc-model]').first
    pick=pg.locator('.oes-manuscript-examples').first
    select.evaluate('e=>{for(let p=e.parentElement;p;p=p.parentElement)if(p.tagName==="DETAILS")p.open=true;}')
    for model in ['hfb17','hfb24','hfb17']:
        select.select_option(model)
        pg.wait_for_function("key=>!document.querySelector('[name=nc-model]').disabled && document.querySelector('.nc-mref a')?.href.endsWith(key)",arg='152503' if model=='hfb17' else '024308')
    pick.evaluate('e=>e.open=true')
    for recipe in ['sn-oes_ro_n','ni-d2n','co68','sn-oes_ro_n']:
        pick.locator('select').first.select_option(recipe)
        pick.locator('[data-compare-hfb]').click()
        pg.wait_for_function("()=>!document.querySelector('[data-compare-hfb]').disabled")
        info=pg.locator('canvas.nc-plot').first.evaluate('e=>({...e.dataset})')
        print(lang,recipe,info.get('amePoints'),info.get('modelPoints'),pick.locator('[role=status]').first.inner_text(),errors,flush=True)
        assert int(info['modelPoints'])==2*int(info['amePoints'])>0
        assert pg.locator('[name=nc-exp-filter]').first.input_value()=='measured'
        assert not pg.locator('[name=nc-est]').first.is_checked()
        if recipe=='sn-oes_ro_n':
            with pg.expect_download() as ev:
                pg.locator('[data-nc=pcsv]').first.evaluate('e=>e.click()')
            values=list(csv.DictReader(io.StringIO(Path(ev.value.path()).read_text(encoding='utf-8-sig'))))
            assert all(r['flag']!='#' for r in values)
            for name in ['hfb17','hfb24']:
                row=next(r for r in values if r['series']==name and r['Z']=='50' and r['N']=='82' and r['panel']=='value')
                import json
                d=json.loads((BASE/f'data/massmodels/{name}.json').read_text())
                x={n:m for z,n,m,_ in d['rows'] if z==50}
                target=(x[83]-2*x[82]+2*x[80]-x[79])/2
                assert math.isclose(1000*float(row['value']),target,abs_tol=1e-7)
                assert not row['uncertainty'] and row['model_raw_sha256']==d['source']['raw_sha256']
                print(name,'132Sn Roes keV',target,'blank sigma and raw hash OK',flush=True)
        pick.locator('button').first.click()
        pg.wait_for_function("()=>document.querySelector('canvas.nc-plot').dataset.modelPoints==='0'")
        assert not pg.locator('[data-model-series]:checked').count()
    assert not errors,errors
    pg.close()
 print('PASS English desktop + Chinese 390px. Local assets only.')
 b.close()
