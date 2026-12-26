"""Recompute the evidence in keV. Inputs are exact table snapshots. Requires NumPy."""
from pathlib import Path
import numpy as np
import csv, json, zlib, hashlib, collections
P=Path(__file__).resolve().parents[1]
I=P/'records/inputs'
R=P/'results'
R.mkdir(exist_ok=True)
if not __debug__: raise RuntimeError('Assertions required')
def write(name,head,rows):
 with (R/(name+'.csv')).open('w',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(head.split());w.writerows(rows)
def norm(path):
 x={}
 for row in path.read_text().splitlines():
  if not row or row[0]=='#':continue
  z,a,m,b=row.split();p=int(z),int(a)-int(z);assert p not in x
  x[p]=round(1000*float(m))
 return x
def ame():
 a={};s={};allrows=json.loads((I/'ame2026.json').read_text())['rows']
 for l in (I/'ame2026-mass-full.txt').read_text().splitlines()[36:]:
  if not l.strip():continue
  n,z,t=int(l[4:9]),int(l[9:14]),int(l[14:19]);assert n+z==t
  if '#' not in l[28:42]:
   a[z,n]=float(l[28:42]);s[z,n]=float(l[42:54].replace('#','.'))
 assert a=={(z,t-z):m for z,t,_,m,u,h,g in allrows if not h} and len(a)==2687
 return a,s
A,U=ame()
old=norm(P/'records/original/tools/data/massmodels/hfb17.txt')
new=norm(P/'website/tools/data/massmodels/hfb17.txt')
b24=norm(I/'hfb24.txt')
b27={(z,n):v for z,n,v,b in json.loads((I/'ripl4-hfb27.json').read_text())['rows']}
for k,d in [('hfb17',new),('hfb24',b24)]:
 rows=json.loads((P/f'website/static/data/massmodels/{k}.json').read_text())['rows']
 assert {(z,n):round(m) for z,n,m,b in rows}==d
assert all(abs(m-(b24 if p[0]<110 else b27)[p])<=5 for p,m in old.items())
assert len(old)==9985 and len(new)==8388 and len(b24)==8392
surfs=[A,old,new,b24,b27]
def rms(x):return float(np.sqrt(np.mean(np.square(x))))
matches=[]
for label,B in [('HFB17',new),('HFB24_ULB',b24),('HFB27_RIPL4',b27)]:
 for domain,gate in [('shared',lambda p:True),('AME26',lambda p:p in A),('Z8-109',lambda p:p[0]<110),('Z110-124',lambda p:p[0]>=110)]:
  pts=sorted(p for p in B.keys()&old.keys() if gate(p))
  x=np.array([abs(old[p]-B[p]) for p in pts])
  matches.append([label,domain,len(pts),*(int(sum(x<=j)) for j in [0,5,15]),rms(x),max(x),*pts[x.argmax()]])
write('identity','reference mask N exact le5 le15 rms_keV max_abs_keV Z_max N_max',matches)
write('mass_ledger','Z N A AME26_keV old_keV HFB17_keV HFB24_keV HFB27_RIPL4_keV corrected_minus_old_keV',([*p,sum(p),*(M.get(p) for M in surfs),new[p]-old[p] if p in new and p in old else None] for p in sorted(old.keys()|new.keys()|b24.keys())))
# Form coefficients by adding complete definitions, before asking for available masses.
def kernel(name,z,n):
 c=collections.defaultdict(float)
 proton=name.endswith('p');x=z if proton else n
 sign=(-1)**x
 def add(i,w,y=0):c[(z+i,n+y) if proton else (z+y,n+i)]+=w
 def gap(i,w):
  add(i-2,w);add(i,-2*w);add(i+2,w)
 def d3(i,w,y=0):
  for j,v in enumerate([.5,-1,.5],-1):add(i+j,w*sign*(-1)**i*v,y)
 def ro(i,w,y=0):d3(i,w,y);d3(i-2,-w,y)
 def cd(i,w):
  for y,v in [(0,1),(-1,-.5),(1,-.5)]:d3(i,w*v,y)
 def avg(i,w):ro(i,w/2);ro(i+1,w/2)
 const=0
 if name=='me':c[z,n]=1
 elif name in ['sn','s2n','sp','s2p']:
  step=2 if '2' in name else 1;add(-step,1);add(0,-1);const=step*A[(1,0) if proton else (0,1)]
 elif name in ['d2n','d2p']:gap(0,1)
 elif name in ['d3n','d3p']:d3(0,1)
 elif name in ['d5n','d5p']:
  for j,v in enumerate([-1,4,-6,4,-1],-2):add(j,sign*v/8)
 elif name=='vpn':
  a,b=2-z%2,2-n%2
  for i,j,w in [(0,0,-1),(a,0,1),(0,b,1),(a,b,-1)]:c[z-i,n-j]=w/(a*b)
 elif name=='alpha_gap':
  for i,w in [(2,1),(0,-2),(-2,1)]:c[z+i,n+i]=w
 else:
  f=name.split('_')[1]
  if f=='r':ro(0,sign)
  elif f=='ro':ro(0,1)
  elif f=='k':gap(0,.5);gap(-1,-.5)
  elif f=='a':avg(0,1)
  elif f=='g':avg(2,1);avg(0,-1)
  elif f=='cd':cd(0,1)
  elif f=='c':cd(0,1);cd(-2,-1)
  elif f=='t':d3(2,1);d3(-2,-1)
  else:raise KeyError(name)
 return {k:v for k,v in c.items() if v},const
def val(M,c,k):
 try:return k+sum(v*M[p] for p,v in c.items())
 except KeyError:return None
def obs(M,q,p):return val(M,*kernel(q,*p))
names='me sn s2n sp s2p d2n d2p d3n d3p d5n d5p vpn alpha_gap'.split()+['oes_'+f+'_'+a for a in 'np' for f in 'r ro k a g cd c t'.split()]
raw=zlib.decompress((P/'website/static/data/ame2026-covariance.bin').read_bytes()[4:])
assert hashlib.sha256(raw).hexdigest()=='eb39dd55d097d0af40326a4498f47b81a5c8c922c148f445495cf352e1e3c84d'
codes=np.frombuffer(raw,'<u4',1491);C=np.frombuffer(raw,'<f8',offset=4*1491)
ix={(v//10%1000,v//10000-v//10%1000):i for i,v in enumerate(map(int,codes)) if v%10==0}
def sigma(c):
 use=[(ix[p],w) for p,w in c.items() if p in ix]
 v=sum((U[p]*w)**2 for p,w in c.items() if p not in ix)
 v+=sum(a*b*C[max(i,j)*(max(i,j)+1)//2+min(i,j)] for i,a in use for j,b in use)*.00093149410372**2
 return sum((U[p]*w)**2 for p,w in c.items())**.5,v**.5 if v>=0 else None,len(use),len(c)
scores=[];selected=[];grid=[];gold=[];drip=[]
anchors={(8,8),(10,9),(20,28),(28,28),(28,50),(40,40),(47,47),(50,50),(50,82),(50,83),(51,83),(62,90),(82,126),(105,150),(110,161)}
for q in names:
 group=[];sample=[];edges=[collections.defaultdict(dict) for _ in range(3)]
 for p in sorted(new.keys()|old.keys()|b24.keys()):
  z,n=p;c,k=kernel(q,z,n)
  vs=[val(M,c,k) if p in M else None for M in surfs]
  if q in ['sn','sp','s2p','s2n']:
   i,j=p if q.endswith('n') else p[::-1]
   for e,v in zip(edges,vs[1:4]):
    if v!=None:e[i][j]=v
  if q.startswith('oes_'):gold.append([z,n,q,*vs[2:4]])
  shift=vs[2]-vs[1] if None not in vs[1:3] else None
  if p in anchors:selected.append([z,n,z+n,q,*vs,shift,*(sigma(c) if vs[0]!=None else [None,None,None,len(c)])])
  if shift==None:continue
  group.append(shift)
  if None in vs[:4]: continue
  sample.append([z,n,*vs[:4]])
  grid.append([z,n,q,*vs[:4],shift])
 if q in ['sn','sp','s2p','s2n']:
  def last(b):
   j=max((j for j,v in b.items() if v>0),default=None)
   return j if j!=None and b.get(j+1,1)<=0 else None
  for i in sorted(set().union(*edges)):
   vals=[last(e[i]) for e in edges]
   if any(v!=None for v in vals):drip.append([q,i,*vals])
 X=np.array(sample);d=X[:,4]-X[:,3];worst=sample[abs(d).argmax()]
 scores.append([q,len(group),rms(group),len(sample),d.mean(),rms(d),max(abs(d)),*worst[:2],int(sum(abs(d)>100)),int(sum(X[:,3]*X[:,4]<0)),*[rms(X[:,i]-X[:,2]) for i in [3,4,5]]])
write('impact','quantity common_models rms_shift_all_keV common_measured mean_shift_keV rms_shift_keV max_shift_abs_keV Zmax Nmax above_100keV sign_reversal old_rmse_keV HFB17_rmse_keV HFB24_rmse_keV',scores)
write('examples','Z N A quantity AME26 old HFB17 HFB24 HFB27_RIPL4 HFB17_minus_old diag_u AMDC_partial_u covered inputs',selected)
write('measured_grid','Z N q AME26 old HFB17 HFB24 HFB17_minus_old',grid)
write('drip','quantity fixed old HFB17 HFB24',drip)
write('filter_reference','Z N q HFB17 HFB24',gold)
for q in ['sn','s2n','sp','s2p']:
 rows=[r[2:4] for r in drip if r[0]==q]
 print(q,'old, new, both, shifted',sum(a!=None for a,b in rows),sum(b!=None for a,b in rows),sum(None not in x for x in rows),sum(a!=b and a!=None and b!=None for a,b in rows))
print('All energies in keV. Common measured means anchor and every nonzero input available.')
print(len(names),'observables',len(grid),'matched rows',len(gold),'paired kernel tests')
