"""Recalculate the Table XX deviations before rounding. Validate the sign and threshold flags."""
from pathlib import Path
import numpy as np,pandas as pd
x=pd.read_csv('analysis/results/compare_2020_2026/filter_diff.csv')
cases=[('p','Abar',27,41),('p','CD',39,41),('n','C',33,35)]
for ax,f,z,n in cases:
 y=x[(x.axis==ax)&(x.filt==f)&x.clean_new]
 r=y[(y.Z==z)&(y.N==n)].iloc[0]
 sys=(r.new-r.old)/np.hypot(r.sig_new,r.sig_old)
 zm=[(r.new-r[m])/np.hypot(r.sig_new,((y.new-y[m])**2).mean()**.5) for m in ['WS4','HFB-27','FRDM-2012','BSkG4']]
 assert (abs(sys)>2 and min(map(abs,zm))>1 and len(set(np.sign(zm)))==1)==(z!=33)
 vals=[f'{v:+.3f}'.replace('-','$-$') for v in [sys,*zm]]
 for l in ['EN','ZH']:
  p=Path(f'Literature/{l}/OES_{l}.tex')
  s=p.read_text().split(r'\label{tab:cands}')[1].split(r'\bottomrule')[0]
  line=[a for a in s.splitlines() if a.startswith('$^')][cases.index((ax,f,z,n))]
  assert line.split(' & ')[2:7]==vals,(vals,line)
 print(z,n,f,*vals)
