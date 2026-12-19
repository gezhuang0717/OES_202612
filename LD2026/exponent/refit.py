"""Run from LD2026 with python exponent/refit.py. Outputs in exponent/."""
import sys
from pathlib import Path
sys.path[:0]=['.','../V45']
from basis import *
dest=Path('exponent')
v=Path('../V45')
ns={'__file__':str(v/'compare.py')}
exec((v/'compare.py').read_text().split('rows=[]')[0],ns)
rng=np.random.default_rng(20261219)
def fit(d,m,p,cv=False):
 X,names=design(d,m,p);y=d.B.to_numpy()
 if cv:
  e=np.zeros(len(y))
  for block in np.array_split(d.index.unique(0).sort_values(),10):
   t=d.index.get_level_values(0).isin(block)
   e[t]=X[t]@solve(X[~t],y[~t])-y[t]
  return rms(e)
 c=solve(X,y)
 return c,names,X@c-y
def opt(d,m,cv):
 def fun(p):return fit(d,m,p,True) if cv else rms(fit(d,m,p)[2])
 p=minimize_scalar(fun,bounds=(0,1),method='bounded',options={'xatol':1e-7}).x
 assert fun(p)<=min(map(fun,np.linspace(0,1,21)))+1e-10
 return p
def bootstrap(err,chains):
 _,i=np.unique(chains,return_inverse=True);n=max(i)+1
 w=rng.multinomial(n,np.ones(n)/n,size=5000)
 return np.sqrt((w@np.column_stack([np.bincount(i,v*v) for v in err.T]))/(w@np.bincount(i))[:,None])
f=pd.read_csv('../UQ/data/filters.csv').dropna(subset=['LD9']).copy()
params=[];rows=[]
for m,tag in [('LD5','LD5'),('Curvature','LD9')]:
 p0=.5 if tag=='LD5' else opt(old,m,True)
 c,_,_=fit(old,m,p0)
 test=rms(predict(front,m,p0,c))
 assert len(front)==146 and round(test,3)==(4.620 if tag=='LD5' else 2.918)
 errors=[];labels=['reference','CV26','profile26']
 for label,p in zip(labels,[p0,opt(new,m,True),opt(new,m,False)]):
  c,names,e=fit(new,m,p)
  X,_=design(new,m,p)
  q,r=np.linalg.qr(X);np.testing.assert_allclose(c,np.linalg.solve(r,q.T@new.B),atol=1e-8)
  params.append(dict(model=tag,method=label,p=p,rms_MeV=rms(e),blocked_MeV=fit(new,m,p,True),pair100=c[4]*100**(-p),frozen146_MeV=test if label=='reference' else None,**dict(zip(names,c))))
  errors.append(e)
 E=np.column_stack(errors)
 b=bootstrap(E,new.index.get_level_values(0))
 for j in range(3):
  params[-3+j].update(SE_MeV=b[:,j].std(ddof=1))
 lookup=dict(zip(new.index,-1000*E))
 for (axis,k),g in f.groupby(['axis','filter']):
  a=[]
  for z,n in zip(g.Z,g.N):
   op=dict(ns['operators'](z,n,axis))[k]
   a.append(sum(w*lookup[z+i,n+j] for (i,j),w in op.items() if w))
  a=np.array(a)
  np.testing.assert_allclose(a[:,0],g[tag]-g.measured,atol=.001)
  for sample,t in [('all',np.ones(len(g),bool)),('cov',g.full.notna().values)]:
   x=a[t];b=bootstrap(x,(g.Z if axis=='n' else g.N).values[t])
   for j,label in enumerate(labels):
    lo,hi=np.percentile(b[:,j]-b[:,0],[2.5,97.5])
    rows.append([tag,axis,k,sample,len(x),label,rms(x[:,j]),b[:,j].std(ddof=1),rms(x[:,j])-rms(x[:,0]),lo,hi])
P=pd.DataFrame(params);F=pd.DataFrame(rows,columns='model axis filter sample n method rms_keV SE_keV delta_keV low95 high95'.split())
for name,d in [('parameters',P),('filters',F)]:d.to_csv(dest/(name+'.csv'),index=False,float_format='%.12g')
with pd.ExcelWriter(dest/'comparison.xlsx',engine='openpyxl') as w:
 for name,d in [('parameters',P),('filters',F)]:d.to_excel(w,sheet_name=name,index=False,freeze_panes=(1,2))
print(P.to_string(index=False));print(F.query("axis=='n' and filter in ['D3','Roes'] and sample=='all'").to_string(index=False))
