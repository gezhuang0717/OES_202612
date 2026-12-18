"""Recompute the nine-mass contrast from the original mass tables."""
from pathlib import Path
import sys
import pandas as pd
import numpy as np
root=Path(sys.argv[1])
q=pd.read_csv(root/'results_ame2026/v5_odd_proton.csv')
assert len(q)==60 and not q.duplicated(['Z','N']).any()
def contrast(x,m):
    return sum(-(-1)**int(x.N)*i*j*m[x.Z+dz,x.N+dn]/4 for dz,i in zip([-1,0,1],[1,-2,1]) for dn,j in zip([-1,0,1],[1,-2,1]))
ame={}
for row in Path(sys.argv[2]).read_text(encoding="latin1").splitlines()[36:]:
    if '#' not in row[28:54]:
        ame[int(row[9:14]),int(row[4:9])]=[float(row[28:42]),float(row[42:54])]
values={k:v[0] for k,v in ame.items()}
errors=[]
for _,x in q.iterrows():
    u=np.array([i*j*ame[x.Z+dz,x.N+dn][1]/4 for dz,i in zip([-1,0,1],[1,2,1]) for dn,j in zip([-1,0,1],[1,2,1])])
    errors.append([abs(contrast(x,values)-x.value),abs(np.linalg.norm(u)-x.sigma),abs(sum(u)-x.sigma_bound)])
print('AME2026',len(q),'maximum deviations (keV), value / diagonal / bound',np.max(errors,axis=0))
assert np.max(errors)<.000501
for model,year in zip(['WS4','HFB-27','FRDM-2012','BSkG4'],[2014,2013,2012,2025]):
 mass={}
 for line in next((root/'data/raw').glob(str(year)+'*')).read_text().splitlines():
  if not line.strip() or line.startswith('#'):continue
  t=line.split()
  if year==2025:mass[int(t[0]),int(t[1])]=1000*float(t[3])
  elif line[33:43].strip():mass[int(t[0]),int(t[1])-int(t[0])]=1000*float(line[33:43])
 err=[]
 for _,x in q[q.Z.isin([29,51,83])].iterrows():
  v=contrast(x,mass)
  err.append(abs(v-x[model]))
 print(model,len(err),max(err))
 assert len(err)==32 and np.isfinite(err).all() and max(err)<1e-6
