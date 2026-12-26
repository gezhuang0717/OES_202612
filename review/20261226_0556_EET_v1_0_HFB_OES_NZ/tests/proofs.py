"""Render every page of the illustrated drafts and guide. Check text, page counts, ink and links."""
from pathlib import Path
import fitz
t=Path(__file__).resolve().parents[1]
for name,n in [('docs/HFB_OES_Review_EN_ZH.pdf',8),('papers/OES/illustrated/OES_EN_illustrated.pdf',83),('papers/OES/illustrated/OES_ZH_illustrated.pdf',76),('papers/NZ/validation/NZ_EN_preview.pdf',25),('papers/NZ/validation/NZ_ZH_preview.pdf',23)]:
 with fitz.open(t/name) as f:
  assert len(f)==n
  links=0
  for p in f:
   pix=p.get_pixmap(matrix=fitz.Matrix(.5,.5),colorspace=fitz.csGRAY)
   assert min(pix.samples)<160 and len(p.get_text().strip())>12,(name,p.number)
   links+=sum(l['kind']==fitz.LINK_URI for l in p.get_links())
  if name.startswith('docs'):assert links>=18
  print(name,len(f),'pages rendered, no blank pages, URI link annotations',links)
