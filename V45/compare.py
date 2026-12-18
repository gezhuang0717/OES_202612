"""Recompute the AME2026 filters from mass excesses. All energies in keV."""
import numpy as np,pandas as pd,sys,hashlib
from pathlib import Path
import kernels as k
from itertools import combinations_with_replacement
root=Path(__file__).resolve().parent
data=root/'data';data.mkdir(exist_ok=True)
m={}
for s in (data/'mass_1.mas26').read_text(encoding='latin1').splitlines()[36:]:
 if '#' not in s[28:54]:m[int(s[9:14]),int(s[4:9])]=[float(s[28:42]),float(s[42:54])]
assert len(m)==2687
def ident(t):
 z,n=t;return 10000*(n+z)+10*z
# A full source file is optional. The distribution includes the needed sparse subset.
unit=.00093149410242
if len(sys.argv)>1:
 file=Path(sys.argv[1])
 assert hashlib.sha256(file.read_bytes()).hexdigest()=='445210bd7ee925160a4167276de00af3aea59a383d8634ec5a203458055a43c0'
 ids=set(map(ident,m));raw={};nr=0
 for line in file.open():
  if not line.strip() or not line.split()[0].isdigit():continue
  i,j,v=line.split();i,j=int(i),int(j);nr+=1
  if i in ids and j in ids:raw[min(i,j),max(i,j)]=float(v)
 assert nr==1112286 and sum(i==j for i,j in raw)==1338
else:raw={(int(i),int(j)):v for i,j,v in np.loadtxt(data/'cov_nu2.csv',delimiter=',',skiprows=1)}
co=pd.read_csv(data/'coefficients.csv').query("source=='AM26'").set_index('model')
def LD(t,b):
 z,n=t;a=z+n;i=(n-z)/a
 B=b.volume*a-b.surface*a**(2/3)-b.coulomb*z*(z-1)/a**(1/3)-b.symmetry*a*i*i+b.pair*(1-z%2-n%2)*a**(-b.p)
 B+=b.surface_sym*a**(2/3)*i*i-b.wigner*abs(i)+b.diffuse*z*z/a-b.curvature*a**(1/3)
 return z*m[1,0][0]+n*m[0,1][0]-1000*B
vals={t:[v[0]]+[LD(t,co.fillna(0).loc[j]) if min(t)>=8 else np.nan for j in ('Fixed','Curvature')] for t,v in m.items()}
def operators(z,n,axis):
 x=n if axis=='n' else z
 def line(start,w,scale=1):return k._to2d(dict(enumerate(w,start)),axis,scale=scale)
 for f,g in k.FILTERS.items():yield f,g(z,n,axis)
 yield 'D4',line(-2,[-1,3,-3,1],(-1)**x/4)
 yield 'D5',line(-2,[1,-4,6,-4,1],-(-1)**x/8)
 yield 'gap',line(-2,[1,0,-2,0,1])
 for j in (1,2):yield 'S'+str(j),k._to2d({-j:1,0:-1},axis)
 if axis=='n':
  for j in (1,2):yield ('V1' if j==1 else 'Vpn'),{(0,0):-1/j**2,(-j,0):1/j**2,(0,-j):1/j**2,(-j,-j):-1/j**2}
  if n in [28,50,82,126]:yield 'End',line(-3,[-.5,1,-.5,0,.5,-1,.5])
rows=[];used=set()
for z,n in sorted(m):

 for axis in ['n','p']:
  for f,K in operators(z,n,axis):
   if z<8 and f not in k.FILTERS:continue
   W={(z+i,n+j):w for (i,j),w in K.items() if w}
   if not W.keys()<=m.keys():continue
   if f in ('S1','S2'):W[(0,1) if axis=='n' else (1,0)]=int(f[-1])
   w=np.array(list(W.values()));ids=list(map(ident,W));u=np.array([m[t][1] for t in W])
   Y=np.array([vals[t] if sum(t)>1 else [m[t][0]]*3 for t in W])
   exp,l5,l9=w@Y
   d=np.linalg.norm(w*u);bound=abs(w)@u
   pairs=[(min(i,j),max(i,j)) for i,j in combinations_with_replacement(ids,2)]
   used.update(pairs)
   status='missing';c=np.nan
   if all(t in raw for t in pairs):
    C=np.array([[raw[min(i,j),max(i,j)] for j in ids] for i in ids])*unit**2
    status='diagonal'
    if np.all(abs(np.sqrt(C.diagonal())-u)<=np.maximum(.001,.02*u)):
     status='PSD'
     if np.linalg.eigvalsh(C)[0]>=-1e-10*max(1,C.max()):
      c=np.sqrt(max(0,w@C@w));status='full'
      alt=sum(w[i]*w[j]*C[i,j]*(1 if i==j else 2) for i in range(len(w)) for j in range(i+1))
      assert np.isclose(alt,c*c,atol=1e-8)
   rows.append([axis,f,z,n,exp,l5,l9,d,c,c/d if d else np.nan,bound,status])
if len(sys.argv)>1:
 with (data/'cov_nu2.csv').open('w') as h:
  print('id1,id2,cov_nano_u_squared',file=h)
  for i,j in sorted(used&raw.keys()):print(i,j,raw[i,j],sep=',',file=h)
df=pd.DataFrame(rows,columns='axis filter Z N measured LD5 LD9 diag full ratio bound status'.split())
legacy=df[df['filter'].isin(set(k.FILTERS)-{'R'})]
print("prior all Z",len(legacy),legacy.full.count(),legacy.ratio.quantile([.05,.5,.95]))
df=df[df.Z>=8].copy()
for j in ['LD5','LD9']:
 for field in ['diag','full']:
  df[j+'_'+field+'_abs']=abs(df[j]-df.measured)/df[field]
df.to_csv(data/'filters.csv',index=False,float_format='%.10g')
def rms(a):return np.sqrt(np.mean(a**2))
summary=[]
for (ax,f),g in df.groupby(['axis','filter']):
 h=g.dropna(subset=['full']);a=g.dropna(subset=['LD5','LD9']);b=a.dropna(subset=['full'])
 summary.append([ax,f,len(g),len(h),h.diag.median(),h.full.median(),*h.ratio.quantile([.05,.5,.95]),len(a),len(b),*[rms(u[j]-u.measured) for u in [a,b] for j in ['LD5','LD9']]])
s=pd.DataFrame(summary,columns='axis filter total covered med_diag med_full q05 median q95 ld_n ld_covered rms5 rms9 matched5 matched9'.split())
s.to_csv(data/'summary.csv',index=False)
print(s[['axis','filter','total','covered','median','ld_n','rms5','rms9']].round(3).to_string(index=False))
print(df.status.value_counts())
e=df.query("filter=='End'").merge(pd.read_csv(data/'endpoint.csv'),left_on=['Z','N'],right_on=['Z','M'])
assert len(e)==60 and np.allclose(e.measured,e.net) and np.allclose(e.diag_x,e.diag_y)
p=df[df['filter'].isin(set(k.FILTERS)-{'R'})]
print(len(p),p.full.count(),p.ratio.quantile([.05,.5,.95]))
