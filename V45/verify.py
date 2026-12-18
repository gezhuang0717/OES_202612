from pathlib import Path
import pandas as pd,numpy as np,sys
d=pd.read_csv('data/filters.csv')
assert len(d)==57662 and d.full.count()==10461
assert d.loc[d.status!='full','full'].isna().all()
assert d[['axis','filter','Z','N']].duplicated().sum()==0
if len(sys.argv)>1:
 old=pd.read_csv(sys.argv[1]).query('clean').rename(columns={'filt':'filter'})
 g=d.merge(old,on=['axis','filter','Z','N'])
 print(len(g),len(old),abs(g.value-g.measured_x).max(),abs(g.sigma-g.diag).max())
 assert len(g)==len(old)==31159 and abs(g.value-g.measured_x).max()<1e-5 and abs(g.sigma-g.diag).max()<1e-5
for a in ['n','p']:
 x=d[d.axis==a].pivot(index=['Z','N'],columns='filter',values='measured')
 j=1 if a=='n' else 0
 for (z,n),row in x.dropna(subset=['Roes']).iterrows():
  assert abs(row.Roes-(-1)**((z,n)[j])*row.R)<1e-6
  prev=(z,n-2) if j else (z-2,n)
  if prev in x.index and np.isfinite(x.loc[prev,'D3']):
   assert abs(row.Roes-row.D3+x.loc[prev,'D3'])<1e-5
for par,count,v5,v9 in [(0,1057,393.815,353.556),(1,1079,221.814,268.347)]:
 g=d.query("axis=='n' and filter=='Roes' and N%2==@par").dropna(subset=['LD5'])
 assert len(g)==count
 for key,target in [('LD5',v5),('LD9',v9)]:
  assert abs(np.sqrt(np.mean((g.measured-g[key])**2))-target)<.001
print('PASS: filter keys, missing data, OES identities and both LD2026 parity benchmarks')
