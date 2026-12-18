import re,fitz,csv,zipfile,collections
from pathlib import Path
for l in ['EN','ZH']:
 p=Path('Literature/'+l+'/OES_'+l)
 tex=p.with_suffix('.tex').read_text()
 doc=fitz.open(p.with_suffix('.pdf'))
 body=tex.split(r'\begin{thebibliography}')[0]
 assert not re.search(r'\bwe\b|textbook|teaching|D_3|我们|教学|lab/#nuclear-3d-studio',body,re.I)
 assert all('CoN_PT/' in p.with_suffix('.'+e).read_text() for e in ('tex','md','html'))
 with zipfile.ZipFile(p.with_suffix('.docx')) as z:assert any(b'CoN_PT/' in z.read(n) for n in z.namelist() if n.endswith('rels'))
 print(l,'PDF',len(doc),'pages. Link verified in source, Word, HTML, Markdown')
 nums=collections.Counter(re.findall(r'(?<![a-zA-Z])\d+\.\d+',body))
 if l=='EN':prev=nums
 else:print('Decimal differences',list((prev-nums).items())[:12],list((nums-prev).items())[:12])
 for n in [2,10,11,12,14]:
  r=next(i for i in csv.reader(open('Literature/evidence/order.csv')) if i[:3]==[l,'figure',str(n)])
  print(l,n,r[-1],len(doc[int(r[-1])-1].get_links()))
 print('link count',sum(len(p.get_links()) for p in doc))
print(collections.Counter(r['evidence'] for r in csv.DictReader(open('Literature/evidence/sources.csv'))).most_common(6))
