from pathlib import Path
import fitz,subprocess,re,zipfile,hashlib
for l in ['EN','ZH']:
 p=Path('../work/Literature')/l;f=f'OES_{l}'
 names=re.findall(r'\\includegraphics\[.*?\]\{(.*?)\}',(p/(f+'.tex')).read_text());assert len(set(names))==14
 zname=f+'_submission.zip'
 with zipfile.ZipFile(zname,'w',8) as z:
  z.write(p/(f+'.pdf'),f+'.pdf')
  for a in [p/(f+'.tex')]+[p/'figures'/(n+'.pdf') for n in names]+list((p/'fonts').glob('*')):z.write(a,a.relative_to(p))
 with zipfile.ZipFile(zname) as z:z.extractall(l)
 (Path(l)/(f+'.pdf')).unlink()
 subprocess.run(['tectonic','--only-cached','--keep-logs',f+'.tex'],cwd=l,stdout=open(l+'.log','w'),stderr=subprocess.STDOUT,check=True)
 a,b=[fitz.open(d/(f+'.pdf')) for d in (p,Path(l))]
 assert len(a)==len(b) and all(j.get_pixmap(dpi=108).digest==k.get_pixmap(dpi=108).digest for j,k in zip(a,b))
 print(zname,len(a),'pages, 14 graphics, matched at 108 dpi',hashlib.sha256(Path(zname).read_bytes()).hexdigest(),flush=True)
