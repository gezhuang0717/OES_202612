from pathlib import Path
import shutil,re
for l in ['EN','ZH']:
 p=Path('Literature')/l;d=p/'figures';names=re.findall(r'\\includegraphics\[.*?\]\{(.*?)\}',(p/f'OES_{l}.tex').read_text())
 assert len(set(names))==14
 for i,n in enumerate(names,1):
  a=Path('analysis')/l/'figures'/n
  if i in (2,3,7):a=Path('Literature/axes')/l/n
  if i==11:a=Path('OES3D/N90/K90_'+l)
  for ext in ('.pdf','.png'):shutil.copyfile(a.with_suffix(ext),d/(n+ext))
