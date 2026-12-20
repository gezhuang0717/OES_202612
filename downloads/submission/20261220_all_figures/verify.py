"""Run from a full checkout with Python 3, numpy and pandas."""
from pathlib import Path
import re,zipfile,sys
import numpy as np,pandas as pd
P=Path(__file__).resolve().parent
R=Path(sys.argv[1]) if len(sys.argv)>1 else P.parents[2]
old=Path(sys.argv[2]) if len(sys.argv)>2 else P.parent/'20261220_caption_only'
for l in ['EN','ZH']:
 f='OES_'+l
 with zipfile.ZipFile(old/(f+'_submission.zip')) as a,zipfile.ZipFile(P/(f+'_submission.zip')) as b:
  assert a.namelist()==b.namelist() and b.testzip() is None
  assert [i for i in a.namelist() if a.read(i)!=b.read(i)] in ([f+'.tex',f+'.pdf'],[f+'.pdf',f+'.tex'])
  assert sum(i.startswith('figures/') and i.endswith('.pdf') for i in b.namelist())==14
  for x in ['.pdf','.tex']:assert b.read(f+x)==(P/(f+x)).read_bytes()
  def extract(z):
   t=z.read(f+'.tex').decode()
   c=[re.search(r'\\caption\{(.*?)\}\s*(?:\\label|\\end\{figure)',v,re.S)[1] for v in re.findall(r'\\begin\{figure.*?\\end\{figure',t,re.S)]
   assert len(c)==14
   for i in c:t=t.replace('\\caption{'+i+'}','CAPTION')
   return t,c
  t,c=extract(a);u,d=extract(b)
  assert t==u and [i+1 for i in range(14) if c[i]==d[i]]==[11]
  print(l,'13 captions changed, Fig. 11 and 14 original graphics preserved')
def mass(yr):
 raw=(R/f'LD2026/input/mass_1.mas{yr}').read_bytes()
 return {(int(l[9:14]),int(l[4:9])):(float(l[28:42].replace(b'#',b'.')),float(l[42:54].replace(b'#',b'.')),b'#' in l[28:54]) for l in raw.splitlines()[36:] if l.strip()}
a,b=mass(20),mass(26)
labels=[(18,12),(39,38),(39,40),(28,46),(36,35),(65,80),(93,150),(79,126),(21,17),(40,40),(31,29),(26,41)]
shifts=[round(b[i][0]-a[i][0]) for i in labels]
print('Fig. 12',shifts)
assert shifts==[-893,-469,-186,252,271,519,108,-500,-407,404,-425,-306]
Q=pd.read_csv(R/'Literature/axes/v5_parity_pairs.csv')
mx=np.array([max(b[z,i][1] for i in range(n-3,n+3)) for z,n in zip(Q.Z,Q.N)])
print([sum(mx<=v) for v in [5,10,20,50,100]])
t=pd.read_csv(R/'Literature/evidence/fig14_inputs.csv')
for q in pd.read_csv(R/'Literature/evidence/fig14_chains_keV.csv').itertuples():
 g=t[(t.Z==q.Z)&(t.M==q.M)]
 assert len(g)==6 and set(g.N-q.M)=={-3,-2,-1,1,2,3} and (g.A==g.Z+g.N).all()
 assert abs(sum(g.ME_keV*g.weight)-q.measured)<1e-5
print(t.groupby('M').Z.nunique())
assert [sum(mx<=v) for v in [5,10,20,50,100]]==[366,625,979,1351,1484] and len(mx)==1525
assert t.groupby('M').Z.nunique().to_dict()=={28:11,50:17,82:21,126:11}
assert all(b[q.Z,q.N][0]==q.ME_keV for q in t.itertuples())
def m(z,n):
 x,_,extra=b[z,n]
 if extra:raise KeyError
 return x
def D(z,n):return (-1)**n*(m(z,n-1)-2*m(z,n)+m(z,n+1))/2
# The coefficient at n-1 cancels exactly, including where its mass is unavailable.
def H(z,n):return (-1)**n*(m(z,n+1)-2*m(z,n)+2*m(z,n-2)-m(z,n-3))/2
def gap(z,n):return m(z,n-2)-2*m(z,n)+m(z,n+2)
def contrast(fn,z,n):return fn(z,n)-(fn(z-1,n)+fn(z+1,n))/2
def calc(k,z,n):
 if k=='Roes':return H(z,n)
 if k=='K':return (gap(z,n)-gap(z,n-1))/2
 if k=='Abar':return (H(z,n)+H(z,n+1))/2
 if k=='C':return contrast(H,z,n)
 raise ValueError(k)
d=pd.read_csv(R/'Literature/axes/chart.csv')
assert len(d)==8004 and not d.duplicated(['Z','N','filt']).any()
assert (d[['N','Z']]%1==0).all().all() and (d.pos==d.N+0.5*d.filt.isin(['K','Abar'])).all()
for k,g in d.groupby('filt'):
 delta=max(abs(q.value-calc(k,q.Z,q.N)) for q in g.itertuples())
 print(k,len(g),delta,'keV max error, beyond scale',sum(abs(g.value)>{'Roes':600,'K':1500,'C':400,'Abar':400}[k]))
 assert delta<1e-6
v=[]
for z,n in b:
 if z<8:continue
 try:
  contrast(D,z,n)
  v.append((m(z-2,n)+m(z,n-2)-m(z,n)-m(z-2,n-2))/4)
 except KeyError:pass
print('Fig. 8',len(v),min(v),max(v))
assert len(v)==1857 and min(v)>100 and max(v)<5000
