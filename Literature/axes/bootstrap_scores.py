"""Recompute both Fig. 2(c) scores on paired whole-chain samples."""
from pathlib import Path
import numpy as np,pandas as pd,json
root=Path(__file__).resolve().parent
def scores():
 data=pd.read_csv(root/'v5_skill_values.csv')
 old=json.loads((root/'v5.json').read_text())['skill']['per_filter']
 rng=np.random.default_rng(20261219)
 rows=[]
 models=['WS4','HFB-27','FRDM-2012','BSkG4']
 for k in 'D3 D4 D5 d2n dVpn Roes K Abar G CD'.split():
  d=data[data.filt==k];y=d.exp.to_numpy()
  err=(d[models].to_numpy()-y[:,None])**2
  mat=np.column_stack([np.ones(len(y)),y,y*y,err])
  z,ix=np.unique(d.Z,return_inverse=True)
  agg=np.zeros((len(z),7));np.add.at(agg,ix,mat)
  counts=rng.multinomial(len(z),np.ones(len(z))/len(z),5000)
  t=counts@agg
  def calc(t):
   n,a,b=t[:,:3].T
   return np.stack([1-t[:,3:]/v[:,None] for v in (b-a*a/n,b)],axis=-1)
  vals=calc(t);point=calc(agg.sum(axis=0,keepdims=True))[0]
  assert np.isfinite(vals).all() and (vals<=1).all()
  for i in [0,199,4999]:
   sel=np.repeat(np.arange(len(y)),counts[i,ix])
   for j,base in enumerate([y[sel].mean(),0.]):
    np.testing.assert_allclose(vals[i,:,j],1-err[sel].mean(0)/np.mean((y[sel]-base)**2),atol=1e-10)
  lo,hi=np.percentile(vals,[2.5,97.5],axis=0)
  for m,q in enumerate(models):
   mu,zero=[old[k][q][f] for f in ('Smu','S0')]
   np.testing.assert_allclose(point[m],[mu,zero],atol=1e-5)
   assert lo[m,0]<mu<hi[m,0] and lo[m,1]<zero<hi[m,1]
   rows.append([k,q,len(y),len(z),mu,lo[m,0],hi[m,0],zero,lo[m,1],hi[m,1]])
 return pd.DataFrame(rows,columns='filter model n chains S_mu lower95 upper95 S_0 S0_lower95 S0_upper95'.split())
if __name__=='__main__':
 t=scores();t.to_csv(root/'fig2c.csv',index=False)
 print(t[t['filter']=='Roes'].to_string(index=False))
