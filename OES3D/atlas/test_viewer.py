from playwright.sync_api import sync_playwright
from pathlib import Path
import os
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME') or None,args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
 t=b.new_page(viewport={'width':1360,'height':1000});errors=[];t.on('pageerror',lambda e: errors.append(str(e)))
 t.goto(Path(__file__).with_name('index.html').resolve().as_uri()+'?fig=6&lang=zh')
 t.set_default_timeout(12000)
 assert t.locator('#chain').input_value()=='56'
 for l in ['zh','en']:
  for j,n in enumerate([2151,2136,1992,326,425,130]):
   t.locator('#tabs button').nth(j).click()
   t.wait_for_function('n=>document.querySelector("#b").data[0].x.length===n',arg=n)
   assert t.evaluate("document.getElementById('a').data[0].x.length")==n
   assert t.evaluate("document.documentElement.lang")==l
   print(l,j+1,n,flush=True)
   if j==5:
    with t.expect_download(timeout=30000) as dl:t.locator('#png').click()
    assert Path(dl.value.path()).stat().st_size>10000
    with t.expect_download() as dl:t.locator('#csv').click()
    assert len(Path(dl.value.path()).read_text().splitlines())==131
  t.locator('#lang').click()
 t.set_viewport_size({'width':390,'height':844});t.wait_for_timeout(800)
 print('mobile width',t.evaluate('document.documentElement.scrollWidth'))
 assert not errors,errors
 b.close()
