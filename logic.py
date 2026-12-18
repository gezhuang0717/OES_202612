"""Audit bilingual equation order, prerequisites, and rendered floats from the restored root."""
from pathlib import Path
import re,csv,subprocess,sys,math,collections
import fitz
P=Path('Literature');out=P/'evidence'
sys.path.insert(0,'analysis')
from oes.filters import FILTERS
def kernel(name,n):
 return {n+j:w for (i,j),w in FILTERS[name](40,n,'n').items()}
def dot(a,b):return sum(w*b.get(i,0) for i,w in a.items())
def cos(a,b):return dot(a,b)/math.sqrt(dot(a,a)*dot(b,b))
print('1. Algebra and definitions')
for n in (40,41):
 gap={n-2:1,n:-2,n+2:1};d=kernel('D3',n);k=kernel('K',n);a=kernel('Abar',n)
 assert math.isclose(cos(d,gap),(-1)**n*2/3)
 assert math.isclose(cos(gap,k),1/math.sqrt(2))
 assert dot(a,k)==0
 for j in [-1,1]:assert abs(dot(k,kernel('Abar',n+j)))==1.75
 for b in (-60,0,60):
  m={j:-(1+(-1)**j)*(1100+b*(j-n))/2 for j in range(n-6,n+7)}
  assert dot(k,m)==0 and dot(a,m)==2*b and dot(kernel('Roes',n),m)==2*b
 print(n,cos(d,gap),cos(gap,k),cos(a,k),'linear-amplitude tests passed')
assert [sum(w*f(j-40) for j,w in kernel(name,40).items()) for name in ['K','Abar'] for f in [lambda x:x**3,lambda x:x**4,lambda x:(-1)**x*x**2]]==[12,-24,8,0,-12,4]
print('Polynomial and alternating-surface responses passed')
w={2:0.5,1:-1,-1:1,-2:-0.5}
assert [sum(v*j**m for j,v in w.items()) for m in range(8)]==[0,0,0,6,0,30,0,126]
assert sum(abs(v*j**7) for j,v in w.items())==130
for h in (1,0.5,0.25,0.125):
 assert sum(v*(h*j)**5 for j,v in w.items())/h**3==30*h**2
print("Eq. 8 moments 0 through 7, absolute remainder factor and h^2 scaling passed")
seq=['Pb proton gap','smooth binding','two-neutron separation energy','three-point OES','residual','sign correction','four masses','Taylor expansion','same-parity identity','sum rule','decomposition','K','mean increment','curvature','transverse contrast','contrast increment','gap identity','five-point average','mixed contrast','endpoints','frequency response','uncertainty propagation','four-point OES','odd-odd perturbation','precision threshold','closure window','parity covariance','Pearson correlation','variance contrast','reference surface','parity components','fluctuation covariance','mixed interaction','replacement errors','paired gaps','LD5','LD9']
assert len(seq)==37
refs=[];records=[];toc=[];pats=r'\\begin\{(align|equation|multline)(\*?)\}(.*?)\\end\{\1\2\}'
for l in ['EN','ZH']:
 p=P/l/f'OES_{l}';s=p.with_suffix('.tex').read_text();aux=p.with_suffix('.aux').read_text()
 labels={k:(int(num),int(page)) for k,num,page in re.findall(r'\\newlabel\{(.*?)\}\{\{(\d+)\}\{(\d+)\}\{\}\{equation\.',aux)}
 assert len(labels)==32,len(labels)
 groups=list(re.finditer(pats,s,re.S));assert len(groups)==33
 for k in labels:
  start=s.index('\\label{'+k+'}')
  for m in re.finditer(r'\\(?:eq)?ref\{'+re.escape(k)+r'\}',s):assert m.start()>start,(l,k)
 for keys in ['s2n d3 residual r rkernel taylor identity sumrule','identity roesdecomp K Abar G','identity CD C CDmixed CDV1','K Kdelta Kpair','paritycov pearsonKA DQ refsurf qdecomp gammas','sumrule crossshell']:
  v=[labels['eq:'+q][0] for q in keys.split()];assert v==sorted(v)
 assert s.index('label{eq:G}')<s.index('label{sec:centres}')<s.index('label{fig:kernels}')<s.index('label{eq:covprop}')<s.index('label{tab:paircov}')
 assert s.index('label{eq:crossshell}')<s.index('Physical interpretation of the mass filters' if l=='EN' else '质量滤波器的物理意义')
 assert s.index('label{eq:covprop}')<s.index('u_c/u_d')
 assert not re.search(r'\b[Ww]e\b|我们|HamakerZr|01395-w|sec:datamodels',s)
 paragraphs=[' '.join(x.split()) for x in s.split('\n\n') if len(x)>118]
 assert not [x for x,c in collections.Counter(paragraphs).items() if c>1]
 order=re.findall(r'\\(?:eq)?ref\{([^}]+)\}',s)
 refs.append(collections.Counter(order))
 print(l,len(groups),'display blocks,',len(order),'internal references,',len(paragraphs),'long blocks with no verbatim duplicates')
 toc.append(re.findall(r'\\(section|subsection|paragraph)\*?\{',s))
 doc=fitz.open(p.with_suffix('.pdf'))
 number=1
 for page in doc:
  words=sorted(page.get_text('words'),key=lambda w:(w[2]>420,w[1],w[0]))
  for w in words:
   if w[4]!=f'({number})' or min(abs(w[2]-300),abs(w[2]-563))>2:continue
   key=next((k for k,(n,q) in labels.items() if n==number),'')
   if key:assert labels[key][1]==page.number+1
   records.append([l,number,seq[number-1],key,page.number+1]);number+=1
 assert number==38,(l,number)
assert refs[0]==refs[1],(refs[0]-refs[1],refs[1]-refs[0])
print('2. Cross-language section, citation and caption order')
for t in toc:print(collections.Counter(t))
assert toc[0]==toc[1]
with (out/'equations.csv').open('w') as f:
 w=csv.writer(f);w.writerow(['edition','equation','topic','label','page']);w.writerows(records)
print('3. Rendered numbers 1 through 37 in both editions, all labeled equations precede references')
for l in ['EN','ZH']:
 rows=[r for r in csv.DictReader(open(out/'order.csv')) if r['edition']==l]
 assert len(rows)==37
 for kind,n in [('figure',14),('table',23)]:
  rr=[r for r in rows if r['kind']==kind]
  assert len(rr)==n
  for f in ['first_callout_line','float_start_line','first_callout_page','caption_page']:
   x=[int(r[f]) for r in rr];assert x==sorted(x)
  assert all(int(r['first_callout_page'])<=int(r['caption_page']) for r in rr)
  print(l,kind,n,'first mentions and caption pages sequential. Maximum page distance',max(int(r['caption_page'])-int(r['first_callout_page']) for r in rr))
