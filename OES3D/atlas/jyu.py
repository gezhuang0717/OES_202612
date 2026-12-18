"""Incremental JYU installer. Run on JYU. Default is preview. No full-site package."""
from pathlib import Path
import hashlib,gzip,os,re,sys,tempfile,urllib.request as http,shutil,time,argparse
SHA='982466974eb63c3781039c58bf0d7b1085d4edb92842b722a03aae06b1a24ba8'
URL='https://raw.githubusercontent.com/gezhuang0717/gezhuang0717.github.io/8a399efed29dba86d9083344d4b28af87cea66ef/static/oes/atlas.html'
def get(url):
 with http.urlopen(url,timeout=40) as r:
  data=r.read()
  if data[:2]==b'\x1f\x8b':
   if 'gzip' not in r.headers.get('Content-Encoding',''):raise ValueError('Gzip sent without encoding')
   data=gzip.decompress(data)
  return data
def write(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as t:t.write(b)
 os.chmod(t.name,0o644);os.replace(t.name,p)
import re,html,json
def repair(raw):
 def fix(m):
  urls=re.findall(r'https://users\.jyu\.fi/~zgexy/js/[a-z0-9-]+\.js\?v=[0-9a-f]{64}',m[1].decode())
  if [u.split('/')[-1].split('?')[0] for u in urls]!=['nuclear-3d-core.js','nuclear-3d-render.js','nuclear-studio-workspace.js','nuclear-3d-ui.js']:
   json.loads(html.unescape(m[1].decode()))
   return m[0]
  return ('data-modules="'+html.escape(json.dumps(urls))+'"').encode()
 return re.sub(rb'data-modules="([^"]*)"',fix,raw)

def patch(raw,zh):
 raw=repair(raw)
 if b'id="oes-six-paper"' in raw:return raw
 m=re.search(rb'<details\b[^>]*\bdata-nc-studio\b[^>]*>',raw,re.I)
 if not m:raise ValueError('No chart studio anchor')
 label='论文图例 · 三维、二维及同位素链' if zh else 'Paper examples · 3D, chart and isotope chain'
 lang='zh' if zh else 'en'
 link='<p id="oes-six-paper">'+label+' '+ ' · '.join('<a href="../oes/atlas.html?fig=%d&amp;lang=%s">%d</a>'%(i,lang,i) for i in range(1,7))+'</p>'
 return raw[:m.start()]+link.encode()+raw[m.start():]
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--apply',action='store_true');ap.add_argument('--root',type=Path);ap.add_argument('--source',type=Path);a=ap.parse_args()
 h=Path.home()
 candidates=[a.root] if a.root else [Path('/wwwhome/home/zgexy/public_html'),Path('/autowebhome/home/zgexy/public_html'),Path('/wwwhome'+str(h)+'/html'),Path('/wwwhome'+str(h)+'/public_html'),h/'www',h/'public_html']
 roots={p.resolve() for p in candidates if (p/'CoN_PT/index.html').is_file()}
 if len(roots)!=1:raise ValueError('Specify --root with a unique existing chart site')
 root=roots.pop()
 src=a.source.read_bytes() if a.source else get(URL)
 if hashlib.sha256(src).hexdigest()!=SHA and hashlib.sha1(b'blob '+str(len(src)).encode()+b'\0'+src).hexdigest()!='c1a7c98776471b91d36e4006739171b3fe0091df':raise ValueError('Viewer digest mismatch')
 plan={'oes/atlas.html':src};orig={}
 for name in ('index','zh'):
  rel='CoN_PT/'+name+'.html';p=root/rel
  if not p.exists():continue
  old=p.read_bytes()
  if old.startswith(b'\x1f\x8b'):raise ValueError('Unexpected compressed HTML. Use the site build workflow.')
  plan[rel]=patch(old,name=='zh')
 for rel in plan:
  p=root/rel
  if p.is_symlink() or root not in p.resolve().parents:raise ValueError(rel)
  orig[rel]=p.read_bytes() if p.exists() else None
  if (root/(rel+'.gz')).exists() or (root/(rel+'.br')).exists():raise ValueError('Compressed siblings detected. Use site build workflow.')
 print('Changed',[(k,len(v)) for k,v in plan.items() if v!=orig[k]])
 if not a.apply:return
 if h==root or root in h.parents:raise ValueError('Private backup required')
 backup=Path(tempfile.mkdtemp(dir=h,prefix='jyu-six-'));print('Private backup',backup)
 changed=[]
 try:
  for k,v in plan.items():
   if orig[k]==v:continue
   p=root/k
   if orig[k] is not None:
    (backup/k).parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,backup/k)
   if (p.read_bytes() if p.exists() else None)!=orig[k]:raise ValueError('Concurrent change')
   write(p,v);changed.append(k)
  for k,v in plan.items():
   if get('https://users.jyu.fi/~zgexy/'+k+'?verify='+str(time.time_ns()))!=v:raise ValueError('HTTPS mismatch '+k)
 except BaseException:
  for k in reversed(changed):
   p=root/k
   if p.read_bytes()==plan[k]:
    if orig[k] is None:p.unlink()
    else:write(p,orig[k])
  raise
 print('HTTPS verified')
if __name__=='__main__':main()
