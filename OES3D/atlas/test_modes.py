from pathlib import Path
import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.getenv('CHROME') or None,args=['--enable-unsafe-swiftshader','--use-gl=angle','--use-angle=swiftshader'])
 page=b.new_page();err=[];page.on('pageerror',lambda e:err.append(str(e)))
 page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
 for i in range(6):
  page.evaluate('j=>{i=j;z=data[j].z}',i)
  for mode in ['walls','mesh','columns','chains','scatter']:
   page.evaluate('m=>{mode=m;draw()}',mode)
   q=page.evaluate("document.getElementById('a').data.map(d=>[d.type,d.x.length])")
   if mode=='columns':assert q[2]==['mesh3d',8*q[0][1]]
   if mode=='walls':assert len(q)==5
   if mode in ('chains','mesh'):assert q[2][1]>0
   print(i+1,mode,q,flush=True)
 assert not err,err
 b.close()
