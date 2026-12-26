import sys
from pathlib import Path
from playwright.sync_api import sync_playwright
from urllib.parse import urlsplit,unquote
BASE=Path(sys.argv[1]).resolve()
def handler(route):
    url=urlsplit(route.request.url)
    f=(BASE/unquote(url.path).lstrip('/')).resolve()
    if url.hostname!='gezhuang0717.github.io' or BASE not in f.parents or not f.is_file():return route.abort()
    route.fulfill(path=f)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=sys.argv[2] if len(sys.argv)>2 else None,args=['--no-sandbox'])
 for lang,w in [('en',1365),('zh',390)]:
  pg=b.new_page(viewport=dict(width=w,height=880))
  pg.route('**/*',handler);errors=[]
  pg.on('pageerror',lambda e: errors.append(str(e)))
  for fig,n in [(47,2155),(52,563),(53,348)]:
   pg.goto(f'https://gezhuang0717.github.io/oes/atlas.html?fig={fig}&lang={lang}&view=chains',wait_until='domcontentloaded')
   pg.wait_for_function('()=>typeof data!=="undefined"&&data[i].data?.length>0')
   length=pg.evaluate('data[i].data.length')
   title=pg.locator('#title').inner_text()
   print(lang,fig,length,title,errors,flush=True)
   assert n==length and ('RIPL-4' in title if fig==47 else ('range' if lang=='en' else '极差') in title)
  assert not errors,errors
  pg.close()
 print('PASS. Local assets only.')
 b.close()
