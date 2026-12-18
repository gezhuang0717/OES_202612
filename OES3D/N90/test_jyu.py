import os
from playwright.sync_api import sync_playwright
p=sync_playwright().start()
b=p.chromium.launch(proxy={'server':os.environ['HTTPS_PROXY']} if 'HTTPS_PROXY' in os.environ else None,executable_path=os.environ.get('CHROME'),args=['--no-sandbox','--enable-unsafe-swiftshader'])
t=b.new_page(ignore_https_errors=os.environ.get('TEST_PROXY')=='1',viewport={'width':1450,'height':1000})
t.on('pageerror',lambda e: print(str(e)[:120],flush=True))
t.goto('https://users.jyu.fi/~zgexy/lab/',wait_until='domcontentloaded',timeout=100000)
t.set_default_timeout(16000)
t.locator('#nuclear-3d-studio summary').first.click()
t.wait_for_timeout(4500)
h=t.locator('#nuclear-3d-studio')


from pathlib import Path
q=lambda k:h.locator('[data-studio="'+k+'"]').first
canvas=h.locator('[data-studio-canvas="0"]').first
for i in [6,1,2,3,4,5]:
 s=Path(__file__).with_name(f'example{i}.csv').read_text()
 q('local-text').evaluate("(e,v)=>{e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}))}",s)
 t.wait_for_timeout(450)
 h.locator('[data-studio-action="apply-local"]').first.evaluate('e=>e.click()')
 t.wait_for_timeout(900)
 mode=['scatter','wireframe','scatter','scatter','scatter','hist3d'][i-1]
 def choose(key,v):
  q(key).evaluate("(e,v)=>{e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}",v)
  t.wait_for_timeout(350)
 choose('mode',mode)
 choose('x','c6' if i==6 else 'c1')
 choose('y','c0')
 choose('z','c3')
 choose('colour','c3')
 if i==6:choose('histMetric','value')
 t.wait_for_timeout(850)
 n=[2151,2136,1992,326,425,130][i-1]
 print(i,q('mode').input_value(),q('x').input_value(),q('y').input_value(),q('z').input_value(),canvas.get_attribute('data-points'),canvas.get_attribute('data-bins'),canvas.get_attribute('data-hist-metric'),flush=True)
 assert q('x').input_value()==('c6' if i==6 else 'c1') and q('y').input_value()=='c0' and q('z').input_value()=='c3'
 assert int(canvas.get_attribute('data-points'))==n
 if i==6:
  canvas.screenshot(path='live_K.png')
  assert canvas.get_attribute('data-hist-metric')=='value'
b.close()
