"""Recompute both Fig. 2(c) scores and validate Fig. 3 coordinates/data against UQ."""
from pathlib import Path
import pandas as pd,numpy as np,re,json
P=Path(__file__).resolve().parent
models=['WS4','HFB-27','FRDM-2012','BSkG4']
x=pd.read_csv(P/'v5_skill_values.csv')
assert (x.Z+x.N==x.A).all() and (x[['N','Z','A']]%1==0).all().all()
assert not x.duplicated(['filt','N','Z']).any()
s=json.loads((P/'v5.json').read_text())['skill']['per_filter']
out=[]
for k,g in x.groupby('filt'):
 v=g.exp.to_numpy()
 assert len(g)==s[k]['n']
 for m in models:
  mse=np.mean((v-g[m])**2)
  a=1-mse/np.var(v);b=1-mse/np.mean(v**2)
  out.append([k,m,len(v),a,b,a-s[k][m]['Smu'],b-s[k][m]['S0']])
a=pd.DataFrame(out,columns=['filter','model','n','Smu','S0','diff_mu','diff_0'])
a.to_csv(P/'recomputed.csv',index=False)
print('Filter-model pairs',len(a),'maximum score differences',a[['diff_mu','diff_0']].abs().max().to_dict())
assert len(a)==40 and a[['diff_mu','diff_0']].abs().max().max()<1e-5
print('Common model sample',len(x),'distinct anchors across all filters',x.groupby(['Z','N']).ngroups)
assert (x.groupby(['Z','N']).size()==10).sum()==1676
d=pd.read_csv(P/'chart.csv');u=pd.read_csv(P.parents[1]/'UQ/data/filters.csv').query("axis=='n'")
assert (d[['N','Z']]%1==0).all().all()
assert (d.pos==d.N+0.5*d.filt.isin(['K','Abar'])).all()
t=d.merge(u,left_on=['Z','N','filt'],right_on=['Z','N','filter'],validate='one_to_one')
print('Map rows',len(t),'maximum difference (keV)',abs(t.value-t.measured).max())
assert len(t)==len(d)==8004 and abs(t.value-t.measured).max()<1e-6
print('Map counts',d.groupby('filt').size().to_dict())
for l in ['EN','ZH']:
 tex=(P.parent/l/f'OES_{l}.tex').read_text()
 assert not re.search(r'\b[NZA]\s*=\s*\d+\.5\b',tex)
 assert 'x=N+1/2=90.5' in tex and r'\label{fig:K90}' in tex
 assert tex.count('includegraphics')==14
 print(l,'14 figures, no half-integer nuclear counts assigned')
