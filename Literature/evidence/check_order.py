"""Run from a checkout with Python 3 and Poppler pdftotext."""
from pathlib import Path
import subprocess,re,csv,zipfile
root=Path(__file__).resolve().parents[1]
if not (root/'EN').exists():raise RuntimeError('Expected Literature/EN')
out=[]
sources=list(csv.DictReader((root/'evidence/sources.csv').open()))
claims=list(csv.DictReader((root/'evidence/claims.csv').open()))
rom="I II III IV V VI VII VIII IX X XI XII XIII XIV XV XVI XVII XVIII XIX XX XXI XXII XXIII".split()
for l in ['EN','ZH']:
 p=root/l/('OES_'+l)
 s=p.with_suffix('.tex').read_text()
 pdf=subprocess.check_output(['pdftotext','-raw',str(p.with_suffix('.pdf')),'-']).decode()
 pages=[re.sub(r'([A-Za-z])-\n([a-z])',r'\1\2',x) for x in pdf.split('\f') if x.strip()]
 print(l,len(pages),'pages')
 assert '??' not in pdf and '[1–6]' in pages[0]
 labels=re.findall(r'\\label\{(.*?)\}',s)
 assert len(labels)==len(set(labels))
 refs=re.findall(r'\\(?:eq)?ref\{(.*?)\}',s)
 assert set(refs)<=set(labels)
 cited=[k for x in re.findall(r'\\cite\{(.*?)\}',s) for k in x.split(',')]
 keys=re.findall(r'\\bibitem\{(.*?)\}',s)
 assert list(dict.fromkeys(cited))==keys==[r['key'] for r in sources]
 assert len(cited)==len(claims)
 for r in claims:assert r['key'] in s.splitlines()[int(r[l+'_line'])-1]
 print(len(refs),'cross-references,',len(keys),'references,',len(cited),'citation uses')
 for typ,nums,caption,mention in [('figure',list(map(str,range(1,15))),r'FIG\.' if l=='EN' else '图',r'\bFig(?:ure)?s?\.?' if l=='EN' else '图'),('table',rom,'TABLE' if l=='EN' else '表',r'\bTables?' if l=='EN' else '表')]:
  items=list(re.finditer(r'\\begin\{'+typ+r'\*?\}.*?\\end\{'+typ+r'\*?\}',s,re.S))
  names=[re.search(r'\\label\{(.*?)\}',m[0])[1] for m in items]
  assert len(names)==len(nums) and len(set(names))==len(nums)
  assert list(dict.fromkeys(k for k in refs if k in names))==names
  rx=r'\s*([0-9]+|[IVX]+)'
  caps=[(m[1],i+1) for i,x in enumerate(pages) for m in re.finditer(caption+rx+r'\.',x) if m[1] in nums]
  assert [a for a,b in caps]==nums,caps
  first={}
  for i,x in enumerate(pages):
   for m in re.finditer(mention+rx,x):
    if m[1] not in nums or (l=='ZH' and x[m.end():].startswith('.')):continue
    first.setdefault(m[1],i+1)
  print(typ,'first mentions',list(first))
  assert list(first)==nums,(first,nums)
  for m,k,(n,page) in zip(items,names,caps):
   start=s.index('ref{'+k+'}')
   assert start<m.start() and first[n]<=page,(k,first[n],page)
   out.append([l,typ,n,k,s.count('\n',0,start)+1,s.count('\n',0,m.start())+1,first[n],page])
 z=root.parent/'downloads'/('OES_bib_'+l+'.zip')
 if not z.exists():z=root/(l+'.zip')
 with zipfile.ZipFile(z) as f:
  assert f.testzip() is None
  for ext in ['.pdf','.tex']:
   a=p.with_suffix(ext)
   assert f.read(l+'/'+a.name)==a.read_bytes()
  for a in (root/l/'figures').glob('*.pdf'):
   assert f.read(l+'/figures/'+a.name)==a.read_bytes()
with (root/'evidence/order.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow('edition,kind,number,label,first_callout_line,float_start_line,first_callout_page,caption_page'.split(','));w.writerows(out)
