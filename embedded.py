"""Verify every placed PDF drawing stream and caption page against the typeset edition."""
import csv,fitz,re,hashlib
from pathlib import Path
for l in ['EN','ZH']:
 r=Path('Literature')/l
 names=re.findall(r'\\includegraphics\[.*?\]\{(.*?)\}',(r/f'OES_{l}.tex').read_text())
 pages=[int(x['caption_page']) for x in csv.DictReader(open('Literature/evidence/order.csv')) if x['edition']==l and x['kind']=='figure']
 doc=fitz.open(r/f'OES_{l}.pdf')
 assert len(names)==len(pages)==14
 for i,(p,n) in enumerate(zip(pages,names),1):
  src=fitz.open(r/'figures'/(n+'.pdf'))
  data=src[0].read_contents().strip()
  assert data and any(doc.xref_stream(x).strip()==data for x,_,parent,_ in doc[p-1].get_xobjects() if not parent),(l,i,p,n)
  print(l,i,p,n,hashlib.sha256(data).hexdigest())
 text=' '.join(p.get_text() for p in doc)
 assert 'Hamaker' not in text and '54355.860' in text and 'LEBIT' in text and '1.490' in text
 assert '26Er.A' in Path('Literature/evidence/Zr80.md').read_text()
 assert not any(token in text for token in ('17:19','26Er.A','26Fe.C','mass_1.mas26','largest difference 0','最大差值为 0'))
