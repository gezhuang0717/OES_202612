"""Run from the repository root with Python, SciPy, NumPy and pandas."""
from pathlib import Path
import numpy as np,pandas as pd,sys,hashlib,zipfile,io
from scipy.linalg import lstsq
from scipy.optimize import minimize_scalar
out=Path(__file__).parent
def read(p):
 d={}
 for l in Path(p).read_text(encoding='latin1').splitlines()[36:]:
  n,z,a=map(int,l[4:19].split()); assert n+z==a
  m,u=l[28:54].split()[:2]
  d[z,n]=float(m.strip('#')),float(u.strip('#')),'#' in m+u
 return d
old=read('LD2026/input/mass_1.mas20')
M=read(sys.argv[1])
ref=read('LD2026/input/mass_1.mas26')
print('official vs working mass rows',len(M),sum(v!=ref[k] for k,v in M.items()))
print([(k,v,ref[k]) for k,v in M.items() if v!=ref[k]])
assert {k for k in M if M[k]!=ref[k]}=={(1,0),(1,1),(1,2),(2,1)}
M=ref # preserve extra digits for the hydrogen reference
def eligible(d):return sorted(k for k,v in d.items() if not v[2] and min(k)>=8)
a,b=eligible(old),eligible(M)
extra=sorted(set(b)-set(a))
for year,keys,file in [(20,a,'2020_nubase_4.mas20.txt'),(26,b,'nubase_1.mas26')]:
 nu={(int(l[4:7]),int(l[:3])-int(l[4:7])) for l in Path('LD2026/input/'+file).read_text(encoding='latin1').splitlines() if l[:3].isdigit() and l[7]=='0' and '#' not in l[18:42] and 'non-exist' not in l[18:42]}
 print(year,len(keys),'missing ground states',len(set(keys)-nu))
 assert set(keys)<=nu
def xy(d,keys,p,k):
 z,n=np.array(keys,dtype=float).T
 A=z+n;t=(n-z)/A;h=np.cbrt(A)
 X=np.array([A,-h*h,-z*(z-1)/h,-A*t*t,(((-1.)**z+(-1.)**n)/2)/A**p,h*h*t*t,-abs(t),z*z/A,-h]).T
 return X[:,:k],(z*d[1,0][0]+n*d[0,1][0]-[d[i][0] for i in keys])/1000
def fit(x,y):return lstsq(x,y,lapack_driver='gelsy')[0]
def rms(r):return np.linalg.norm(r)/np.sqrt(len(r))
Z=np.array(a)[:,0]
F=[np.isin(Z,g) for g in np.array_split(np.unique(Z),10)]
def cv(p,k=9):
 x,y=xy(old,a,p,k)
 return rms(np.concatenate([x[m]@fit(x[~m],y[~m])-y[m] for m in F]))
P=minimize_scalar(cv,bracket=(.3,.365,.45),method='brent').x
print('LD9 p',P,'CV',cv(P),'LD5 CV',cv(.5,5))
assert abs(P-.364956041789)<3e-6
# Replay the published chain draws. The first two blocks belonged to a separately tuned five-term model.
rng=np.random.default_rng(20261218)
def draws(keys):
 z=np.array(keys)[:,0];g=[np.where(z==i)[0] for i in np.unique(z)]
 return rng.integers(len(g),size=(1000,len(g))),g
draws(a);draws(b)
pred={};rows=[]
for k,p,model in [(9,.364956041789,'Curvature'),(5,.5,'Fixed')]:
 for keys,d,year in [(a,old,'AM20'),(b,M,'AM26')]:
  X,y=xy(d,keys,p,k);c=fit(X,y);r=X@c-y
  print(k,year,len(r),'rms',rms(r),'condition',np.linalg.cond(X/np.linalg.norm(X,axis=0)))
  if year=='AM20':
   Q,t=xy(M,extra,p,k);print('new coverage',len(extra),rms(Q@c-t))
  else:pred[k]={i:M[i][0]-1000*e for i,e in zip(keys,r)}
  samples,g=draws(keys)
  ix=[np.concatenate([g[i] for i in w]) for w in samples]
  boot=np.array([fit(X[j],y[j]) for j in ix])
  se=boot.std(0,ddof=1)
  B=pd.read_csv('LD2026/results/uncertainties.csv')
  B=B[(B.model==model)&(B.source==year)]
  np.testing.assert_allclose(c,B.value,atol=2e-7)
  np.testing.assert_allclose(se,B.SE,atol=2e-7)
  print('independent fixed residual rms SE',np.std([rms(r[j]) for j in ix],ddof=1))
  rows.extend(zip([year]*k,[k]*k,B.term,c,se))
pd.DataFrame(rows,columns=['edition','terms','coefficient','MeV','chain_SE_MeV']).to_csv(out/'fit.csv',index=False)
raw=zipfile.ZipFile(sys.argv[2]).read('covariance.mas26')
assert hashlib.sha256(raw).hexdigest()=='445210bd7ee925160a4167276de00af3aea59a383d8634ec5a203458055a43c0'
i,j,v=np.loadtxt(io.BytesIO(raw),skiprows=5).T
ids,ix=np.unique(i,return_inverse=True)
assert len(i)==len(ids)*(len(ids)+1)//2==1112286
C=np.full((len(ids),len(ids)),np.nan)
jx=np.searchsorted(ids,j);assert np.all(ids[jx]==j)
C[ix,jx]=C[jx,ix]=v*.00093149410242**2
assert np.isfinite(C).all()
loc={k:t for t,k in enumerate(ids)}
mass={k:x for k,x in M.items() if not x[2]}
for k in [(0,1),(1,0)]:
 for d in pred.values():d[k]=mass[k][0]
def weights(f,z,n,axis):
 s=(-1)**(n if axis=='n' else z)
 if f in ['Vpn','V1']:
  h=1 if f=='V1' else 2
  return {(z-i,n-j):(-1 if i==j else 1)/h**2 for i in [0,h] for j in [0,h]}
 # Polynomials in the forward shift. R is the second difference of S2 with factor -1/2.
 D=np.array([1,-2,1]);R=np.convolve(D,[-1,0,1])*.5
 t,w={'D3':(-1,D*s/2),'D4':(-2,np.diff([0,1,-2,1,0])*(-s/4)),'D5':(-2,np.convolve(D,D)*(-s/8)),
 'gap':(-2,[1,0,-2,0,1]),'R':(-3,R),'Roes':(-3,s*R),'K':(-3,np.convolve(R,[1,1])),
 'Abar':(-3,np.convolve(R,[1,-1])*s/2),'G':(-3,np.convolve(R,[-1,1,1,-1])*s/2),
 'C':(-3,R*s),'CD':(-1,D*s/2),'End':(-3,np.convolve(D,[-1,0,0,0,1])*.5),
 'S1':(-1,[1,-1]),'S2':(-2,[1,0,-1])}[f]
 W={}
 for a,h in enumerate(w,t):
  if h:
   for b,q in ([(0,1),(-1,-.5),(1,-.5)] if f in ('CD','C') else [(0,1)]):
    W[(z+b,n+a) if axis=='n' else (z+a,n+b)]=h*q
 if f in ('S1','S2'):W[(0,1) if axis=='n' else (1,0)]=-t
 return W
df=pd.read_csv('UQ/data/filters.csv')
res=[]
for row in df.itertuples():
 W=weights(row.filter,row.Z,row.N,row.axis)
 w=np.array(list(W.values()))
 u=np.array([mass[k][1] for k in W])
 d=np.linalg.norm(w*u)
 y=sum(h*mass[k][0] for k,h in W.items())
 L=[sum(h*m.get(k,np.nan) for k,h in W.items()) for m in pred.values()]
 idx=[loc.get(10000*(z+n)+10*z) for z,n in W]
 level='missing';c=np.nan
 if None not in idx:
  B=C[np.ix_(idx,idx)]
  level='diagonal'
  if np.all(abs(np.sqrt(np.diag(B))-u)<=np.maximum(.001,.02*u)):
   val,V=np.linalg.eigh(B)
   assert min(val)>=-1e-10*max(1,B.max())
   c=np.linalg.norm((w@V)*np.sqrt(val.clip(0)))
   level='full'
 res.append([y,*L,d,c,c/d,level])
r=pd.DataFrame(res,columns=['measured','LD9','LD5','diag','full','ratio','status'])
print('rows',len(df),r.status.value_counts().to_dict())
assert (df.status==r.status).all()
for col in r.columns[:-1]:
 print(col,'max abs diff',abs(df[col]-r[col]).max())
 np.testing.assert_allclose(df[col],r[col],atol=2e-5,rtol=1e-9)
r[['axis','filter','N','Z']]=df[['axis','filter','N','Z']]
summary=[]
for (a,f),g in r.groupby(['axis','filter']):
 h=g.dropna(subset=['full']);t=g.dropna(subset=['LD5']);q=t.dropna(subset=['full'])
 summary.append([a,f,len(g),len(h),h['diag'].median(),h.full.median(),h.ratio.median(),len(t),len(q)]+[rms((x[m]-x.measured).values) for x in (t,q) for m in ('LD5','LD9')])
S=pd.DataFrame(summary,columns='axis filter total covered med_diag med_full median ld_n ld_covered rms5 rms9 matched5 matched9'.split())
S.to_csv(out/'filters.csv',index=False)
print(S[S['filter']=='Roes'].to_string(index=False))
assert len(r)==57662 and r.full.count()==10461
# Recreate fixed-residual bootstrap seeds from the archived model order, without using old residuals.
rand=np.random.default_rng(569)
a,b=eligible(old),eligible(M)
for label in ['LD5','Z2','Surface','Wigner','Extended','Curvature','Fixed']:
 for tag,keys in [('NU20',a),('AM20',a),('AM26',b),('NU26',b),('common20',sorted(set(a)&set(b))),('common26',sorted(set(a)&set(b)))]:
  def weights(keys,skip=False):
   z,idx=np.unique(np.array(keys)[:,0],return_inverse=True)
   if skip:rand.integers(len(z),size=(1000,len(z)))
   return rand.multinomial(len(z),np.ones(len(z))/len(z),size=1000),idx
  use=label in ['Fixed','Curvature'] and tag in ['AM20','AM26']
  w,j=weights(keys,not(use or (label=='LD5' and tag in ['AM20','AM26'])))
  if use:
   k,p=(5,.5) if label=='Fixed' else (9,.364956041789)
   X,y=xy(old if tag=='AM20' else M,keys,p,k);c=fit(X,y)
   def score(X,y,w,j):return np.sqrt(w@np.bincount(j,(X@c-y)**2)/(w@np.bincount(j))).std(ddof=1)
   print('replay RMS SE',label,tag,score(X,y,w,j))
  if tag=='AM20':
   w,j=weights(extra)
   if use:print('coverage RMS SE',label,score(*xy(M,extra,p,k),w,j))
   weights(extra)
rand=np.random.default_rng(20261219)
paired=[]
for (axis,f),g in r.dropna(subset=['LD5']).groupby(['axis','filter']):
 groups={'all':g,'covered':g.dropna(subset=['full'])}
 if (axis,f)==('n','Roes'):groups.update(even=g[g.N%2==0],odd=g[g.N%2==1])
 for name,t in groups.items():
  t=t.copy()
  for m in ['LD5','LD9']:t[m]=(t[m]-t.measured)**2
  h=t.groupby('Z' if axis=='n' else 'N').agg({'LD5':'sum','LD9':'sum','N':'size'})
  n=len(h);x=rand.multinomial(n,np.ones(n)/n,size=5000)@h.values
  e=np.sqrt(x[:,:2]/x[:,2:])
  paired.append([axis,f,name,len(t),*e.std(axis=0,ddof=1),*np.percentile(e[:,1]-e[:,0],[2.5,97.5])])
  if (axis,f)==('n','Roes'):print('paired',name,e.std(axis=0,ddof=1),np.percentile(e[:,1]-e[:,0],[2.5,97.5]))
print('204Pt AME',M[78,126],'26Fe.C input converted from micro-u',-19473.6*.93149410242,10.4*.93149410242)
print('GSI v1 minus AME in keV',-18023.27-M[78,126][0],np.hypot(6.92,9.688))
P=pd.DataFrame(paired,columns='axis filter sample n SE5 SE9 low high'.split())
P.to_csv(out/'paired.csv',index=False)
np.testing.assert_allclose(P[['SE5','SE9','low','high']],pd.read_csv('UQ/data/paired.csv')[['SE5','SE9','low','high']],atol=2e-5)
print('All paired checks passed')
# Enumerate the neutron OES domain independently of any stored row list.
U={(z,n) for z,n in mass if z>=8 and all((z,n+i) in mass for i in [-3,-2,0,1])}
H={k for k in U if all(10000*(sum(k)+i)+10*k[0] in loc for i in [-3,-2,0,1])}
nrows=r[(r.axis=='n')&(r['filter']=='Roes')]
assert U==set(zip(nrows.Z,nrows.N))
h=nrows.dropna(subset=['full'])
assert H==set(zip(h.Z,h.N))
print('OES enumeration',len(U),len(H),'median ratio',h.ratio.median(),'ratio of medians',h.full.median()/h['diag'].median())
np.testing.assert_allclose(np.array([-19473.6,10.4])*.93149410242,M[78,126][:2],rtol=0,atol=.0005)
assert not M[78,126][2]
print('PASS')
