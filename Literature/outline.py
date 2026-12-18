"""Preserve original PDFs, then convert mismatched CID fonts to portable vector outlines."""
from pathlib import Path
import tempfile,shutil,re,subprocess as sp,fitz
from concurrent.futures import ThreadPoolExecutor
P=Path('ZH')
def fix(p):
 src=P/'source_pdf'/p.name
 if not src.exists():
  if b'Mismatch' not in sp.run(['pdffonts',p],capture_output=True).stderr:return
  shutil.copy2(p,src)
 with tempfile.TemporaryDirectory() as d:
  svg=Path(d)/'plate.svg';pdf=svg.with_suffix('.pdf')
  sp.run(['pdftocairo','-svg',src,svg],check=True,stderr=sp.DEVNULL)
  svg.write_text(re.sub(r'(width|height)="([\d.]+)"',r'\1="\2pt"',svg.read_text(),count=2))
  sp.run(['inkscape',svg,'-o',pdf],check=True,stderr=sp.DEVNULL)
  a=fitz.open(src);b=fitz.open(pdf)
  assert max(abs(i-j) for i,j in zip(a[0].rect,b[0].rect))<.05
  assert not b[0].get_fonts()
  shutil.copy2(pdf,p)
  print(p,flush=True)
(P/'source_pdf').mkdir(exist_ok=True)
with ThreadPoolExecutor(3) as pool:list(pool.map(fix,sorted((P/'figures').glob('*.pdf'))))
