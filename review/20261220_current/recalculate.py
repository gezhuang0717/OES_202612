"""Recalculate the current edition's main checks using the pinned AME mass tables."""
from pathlib import Path
import numpy as np,pandas as pd,sys,re,hashlib
P=Path(__file__).resolve().parent
R=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P.parents[1]
def read(yr):
 raw=(R/f'LD2026/input/mass_1.mas{yr}').read_bytes()
 print(yr,hashlib.sha256(raw).hexdigest())
 return {(int(l[9:14]),int(l[4:9])):(float(l[28:42]),float(l[42:54])) for l in raw.splitlines()[36:] if l.strip() and b'#' not in l[28:54]}
a,b=read(20),read(26)
assert len(b)==2687
fitkeys=lambda d:sorted(i for i in d if min(i)>=8)
novel=sorted(set(fitkeys(b))-set(fitkeys(a)))
print('nonextrapolated',len(b),'added',len(b.keys()-a.keys()),'training',len(fitkeys(a)),len(fitkeys(b)),'transfer',len(novel))
def rms(y):return np.sqrt(np.mean(np.square(y)))
def design(data,k,idx):
 z,n=np.array(idx,float).T
 A=z+n;I=(n-z)/A;h=A**(1/3);p=.5 if k==5 else .364956041789
 X=np.column_stack([A,-A**(2/3),-z*(z-1)/h,-I**2*A,((-1.)**z+(-1.)**n)*.5*A**(-p),I**2*A**(2/3),-abs(I),z*z/A,-h])[:,:k]
 return X,(data[1,0][0]*z+data[0,1][0]*n-np.array([data[i][0] for i in idx]))/1000
pred={}
for k in (5,9):
 for year,d in [(20,a),(26,b)]:
  idx=fitkeys(d);X,Y=design(d,k,idx)
  H=np.linalg.norm(X,axis=0);u,_,rank,s=np.linalg.lstsq(X/H,Y,rcond=None);c=u/H
  assert rank==k
  print(k,year,'rank',rank,'condition',s[0]/s[-1],'rms',rms(X@c-Y))
  if year==20:
   Q,t=design(b,k,novel);err=rms(Q@c-t)
   assert round(err,3)=={5:4.620,9:2.918}[k]
   print(k,'frozen',err)
  else:
   assert round(rms(X@c-Y),3)=={5:3.178,9:2.446}[k]
   pred[k]={i:(b[i][0]-1000*e,0.) for i,e in zip(idx,X@c-Y)}
   for i in [(0,1),(1,0)]:pred[k][i]=b[i]
def weight(ax,f,z,n):
 j=n if ax=='n' else z
 s=(-1)**j
 if f in ['Vpn','V1']:
  h=2 if f=='Vpn' else 1
  return {(z-i,n-k):(1 if i!=k else -1)/h**2 for i in [0,h] for k in [0,h]}
 # Each definition is a small dictionary of coefficient and coordinate.
 def D(t):return {t-1:(-1)**(j+t)*.5,t:-(-1)**(j+t),t+1:(-1)**(j+t)*.5}
 def combine(*items):
  g={}
  for c,v in items:
   for i,val in v.items():g[i]=g.get(i,0)+c*val
  return {i:x for i,x in g.items() if x}
 def H(t):return combine((1,D(t)),(-1,D(t-2)))
 def A(t):return combine((.5,H(t)),(.5,H(t+1)))
 if f in ('D3','CD'):v=D(0)
 elif f in ('Roes','C'):v=H(0)
 elif f=='R':v=combine((s,H(0)))
 elif f=='K':v=combine((s,H(0)),(-s,H(1)))
 elif f=='Abar':v=A(0)
 elif f=='D4':v=combine((.5,D(-1)),(.5,D(0)))
 elif f=='D5':v=combine((.25,D(-1)),(.5,D(0)),(.25,D(1)))
 elif f=='gap':v={-2:1,0:-2,2:1}
 elif f=='End':v=combine((1,D(2)),(-1,D(-2)))
 elif f=='G':v=combine((1,A(2)),(-1,A(0)))
 elif f in ('S1','S2'):v={-int(f[1]):1,0:-1}
 else:raise ValueError(f)
 t={0:1,1:-.5,-1:-.5} if f in ('C','CD') else {0:1}
 w={(z+l,n+i) if ax=='n' else (z+i,n+l):x*y for i,x in v.items() for l,y in t.items()}
 if f in ('S1','S2'):w[(0,1) if ax=='n' else (1,0)]=int(f[1])
 return w
def val(d,w):return sum(d[i][0]*c for i,c in w.items())
def diag(d,w):return np.sqrt(sum((d[i][1]*c)**2 for i,c in w.items()))
def near(x,y,eps=1e-5):np.testing.assert_allclose(x,y,atol=eps,rtol=0)
F=pd.read_csv(R/'UQ/data/summary.csv')
E=R/'Literature/evidence'
ends=pd.read_csv(E/'fig14_chains_keV.csv').set_index(['Z','M'])
rows=[];rec={};err={}
for row in F.itertuples():
 ax,f=row.axis,row.filter
 r={};g={}
 for z,n in sorted(b):
  if z<8 or (f=='End' and (z,n) not in ends.index):continue
  w=weight(ax,f,z,n)
  if not all(i in b for i in w):continue
  y=val(b,w);r[z,n]=y
  if all(i in pred[5] for i in w):g[z,n]=[val(pred[k],w)-y for k in [5,9]]
 e=np.array(list(g.values()))
 rows.append([ax,f,len(r),row.total,len(g),row.ld_n,rms(e[:,0]),row.rms5,rms(e[:,1]),row.rms9])
 rec[ax,f]=r;err[ax,f]=g
T=pd.DataFrame(rows,columns='axis filter n published_n n_fit published_n_fit LD5 reported5 LD9 reported9'.split())
T.to_csv(P/'filter_checks.csv',index=False)
print('Filter totals',T.n.sum(),'max RMS deviation',max(abs(T.LD5-T.reported5).max(),abs(T.LD9-T.reported9).max()))
print(T[(T.n!=T.published_n)|(T.n_fit!=T.published_n_fit)|(abs(T.LD5-T.reported5)>.0001)|(abs(T.LD9-T.reported9)>.0001)].to_string(index=False))
B=pd.read_csv(E/'fig14_inputs.csv')
for (z,n),row in ends.iterrows():
 w=weight('n','End',z,n)
 block=B[(B.Z==z)&(B.M==n)]
 assert len(block)==6
 for q in block.itertuples():near([w[z,q.N],*b[z,q.N]],[q.weight,q.ME_keV,q.u_keV])
 near([val(b,w),diag(b,w),sum(abs(c)*b[i][1] for i,c in w.items())],[row.measured,row.diag,row.bound])
print('All 360 inputs, 60 endpoint values, diagonal uncertainties and upper bounds match')
C=pd.read_csv(E/'contrast.csv')
for q in C.query('Z>=8 and all_nonextrapolated==1').itertuples():
 near([rec['n','CD'][q.Z,q.N],rec['p','CD'][q.Z,q.N],diag(b,weight('n','CD',q.Z,q.N))],[q.Cn_keV,q.Cp_keV,q.u_diag_keV])
odd={i:v for i,v in rec['n','CD'].items() if i[0]%2}
print('Odd Z',len(odd),'negative',sum(v<0 for v in odd.values()),'positive',[i for i,v in odd.items() if v>0])
rng=np.random.default_rng(20261218)
matched=[]
for ax,m in [('n',28),('n',50),('n',82),('n',126),('p',28),('p',50),('p',82)]:
 r={((z,n) if ax=='n' else (n,z)):v for (z,n),v in rec[ax,'Roes'].items()}
 for start in [-5,-4]:
  v=[];seq=[]
  for j in sorted({i[0] for i in r}):
   try:
    x,y=[np.mean([r[j,m+t+h] for h in range(4)]) for t in (start,3)]
   except KeyError:continue
   v.append(y-x);seq.append(j)
  sam=rng.choice(v,(100000,len(v))).mean(1)
  matched.append([ax,m,start,len(v),np.mean(v),*np.percentile(sam,[2.5,97.5,2.5/7,100-2.5/7]),' '.join(map(str,seq))])
pd.DataFrame(matched,columns='axis M start chains mean p025 p975 simultaneous_low simultaneous_high chain_ids'.split()).to_csv(P/'closure_checks.csv',index=False)
print('Matched',[(j[1],j[3],np.round(j[4:9]).astype(int).tolist()) for j in matched[1:8:2]])
r=rec['n','Roes']
pairs={(z,n):([r[z,n],r[z,n+1]][::(-1)**n]) for z,n in r if (z,n+1) in r and z+n>=40 and min(abs(n+.5-m) for m in [2,8,20,28,50,82,126])>3}
Q=pd.read_csv(R/'Literature/axes/v5_parity_pairs.csv')
assert len(pairs)==len(Q)==1525
near([pairs[q.Z,q.N] for q in Q.itertuples()],Q[['E','O']].to_numpy(),.00051)
x,y=np.array(list(pairs.values())).T
h,j=np.std([x,y],axis=1,ddof=1)
print('pairs',len(pairs),'overlap',sum((z,n+1) in pairs for z,n in pairs),'sd',h,j,'ratio',j/h,'Pearson',np.corrcoef(x-y,(x+y)/2)[0,1],'signed scale',np.sqrt(2*(j*j-h*h)/3))
assert round(j/h,2)==1.32
for f in ['Roes','C']:
 g=err['n',f]
 for label in (['all','even','odd'] if f=='Roes' else ['all']):
  l=np.array([[z,*v] for (z,n),v in g.items() if label=='all' or n%2==int(label=='odd')])
  z,ii=np.unique(l[:,0],return_inverse=True)
  W=np.random.default_rng(91001).multinomial(len(z),np.ones(len(z))/len(z),size=20000)
  D=np.column_stack([np.sqrt((W@np.bincount(ii,e*e))/(W@np.bincount(ii))) for e in l[:,1:].T])
  print('paired independent 20000 draws',f,label,len(l),rms(l[:,1]),rms(l[:,2]),np.percentile(D[:,1]-D[:,0],[2.5,97.5]))
claims=pd.read_csv(E/'full_text/claim_audit.csv')
for L in ['EN','ZH']:
 s=(R/f'Literature/{L}/OES_{L}.tex').read_text()
 uses=[(i,k) for i,line in enumerate(s.splitlines(),1) for c in re.findall(r'\\cite\{([^}]+)\}',line) for k in c.split(',')]
 print(L,'Figures',s.count(r'\includegraphics'),'Tables',s.count(r'\begin{table'),'references',s.count(r'\bibitem'),'uses',len(uses),'line and key matches',sum(u==v for u,v in zip(uses,zip(claims[L+'_line'],claims.key))))
print('Citation status',claims.review.value_counts().to_dict())
print('9 changes beyond 3',pd.read_csv(E/'table_XIX.csv').n3.sum())
scores=pd.read_csv(R/'Literature/axes/recomputed.csv')
print('Score leaders',scores.loc[scores.groupby('filter').Smu.idxmax(),'model'].value_counts().to_dict())
assert np.all(T.n==T.published_n) and np.all(T.n_fit==T.published_n_fit) and T.n.sum()==57662
for k in (5,9):near(T[f'LD{k}'],T[f'reported{k}'],1e-5)
# Separate AME2026 sensitivity experiment. Do not feed tuned exponents into transfer fits.
from scipy.optimize import minimize_scalar
p_rows=[]
for d,k in [(a,9),(b,5),(b,9)]:
 idx=fitkeys(d);X,Y=design(d,k,idx)
 Z,N=np.array(idx).T
 folds=np.array_split(np.unique(Z),10)
 def obj(p,cv):
  X[:,4]=(((-1.)**Z+(-1.)**N)/2)/(Z+N)**p
  if not cv:return rms(X@np.linalg.lstsq(X,Y,rcond=None)[0]-Y)
  residual=np.empty(len(Z))
  for fold in folds:
   test=np.isin(Z,fold)
   residual[test]=X[test]@np.linalg.lstsq(X[~test],Y[~test],rcond=None)[0]-Y[test]
  return rms(residual)
 for cv in (False,True):
  res=minimize_scalar(lambda t:obj(t,cv),bounds=(0,1),method='bounded',options={'xatol':1e-9})
  p_rows.append([2020 if d is a else 2026,k,'block' if cv else 'training',res.x,res.fun])
print('exponents',p_rows)
pd.DataFrame(p_rows,columns='year terms criterion exponent rms_MeV'.split()).to_csv(P/'exponents.csv',index=False)
# Check table, labels and bibliography for the current manuscript.
for L in ['EN','ZH']:
 src=(R/f'Literature/{L}/OES_{L}.tex').read_text()
 uses=[(i,k) for i,line in enumerate(src.splitlines(),1) for c in re.findall(r'\\cite\{([^}]+)\}',line) for k in c.split(',')]
 assert uses==list(zip(claims[L+'_line'],claims.key))
 keys=re.findall(r'\\bibitem\{(.*?)\}',src)
 assert len(keys)==100 and all(keys[q.ref-1]==q.key for q in claims.itertuples())
 assert src.count(r'\includegraphics')==14 and src.count(r'\begin{table')==23
assert len(odd)==1006 and sum(v<0 for v in odd.values())==1002
out=claims[claims.review=='Original passage required']
assert len(out)==13 and out.ref.nunique()==10
claims[['id','ref','key','EN_line','ZH_line','review','evidence_scope','primary_url']].to_csv(P/'citation_checks.csv',index=False)
print('All numerical assertions passed. Bibliographic status is inherited from the pinned register.')
# Alternative inputs stay separated by experiment.
raw={}
for l in (R/'LD2026/input/mass_1.mas26').read_bytes().splitlines()[36:]:
 if l.strip():
  z,n=int(l[9:14]),int(l[4:9]);raw[str(z+n)+l[20:23].decode().strip()]=(z,n,*[float(v.strip(b'#')) for v in l[28:54].split()[:2]])
new=b.copy()
for q in pd.read_csv(E/'mass_sources.csv').itertuples():
 z,n,m,u=raw[q.nuclide]
 near([m,u,q.original_ME_keV-m,np.hypot(u,q.original_u_keV)],[q.AME26_ME_keV,q.AME26_u_keV,q.difference_keV,q.quadrature_keV],.00001)
 if q.source=='JYFL2026':new[z,n]=(q.original_ME_keV,q.original_u_keV)
print('Fig. 10 checked 18 rows. Ba substitution, with diagonal errors')
for n in [90,91,92,93]:
 w=weight('n','K',56,n)
 print(n+.5,val(b,w),diag(b,w),val(new,w),diag(new,w))
for z,n in [(51,85),(51,86),(83,129),(83,130),(83,131),(83,132)]:
 w=weight('n','C',z,n)
 print('C',z,n,val(b,w),diag(b,w),sum(abs(c)*b[i][1] for i,c in w.items()))
q=pd.read_csv(E/'table_XIX.csv')
near(q.ME26-q.ME20,q.dom_dME)
assert q.n3.sum()==9 and (q.n3>0).sum()==4
for m in Q.columns[2::2]:
 x=Q[m].values;y=Q[m.replace('E','O',1)].values
 print('parity',m,np.std(x,ddof=1),np.std(y,ddof=1),np.corrcoef(x-y,x+y)[0,1])
