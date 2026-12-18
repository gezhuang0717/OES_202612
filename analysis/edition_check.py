"""Recompute the selection from the two AME tables. Read spins separately."""
import pandas as pd,numpy as np
from pathlib import Path
from oes import data as D,filters as F
import os,json
os.chdir(Path(__file__).resolve().parent)
M=[D.read_any(p) for p in ('../LD2026/input/mass_1.mas20','data/ame2026/mass_1.mas26')]
nb=[]
for p in ['data/raw/2020_nubase_4.mas20.txt','data/ame2026/nubase_1.mas26']:
 nb.append({(int(r[4:7]),int(r[:3])-int(r[4:7])):r[88:102].strip() for r in Path(p).read_text('latin1').splitlines() if r[:3].isdigit() and r[7]=='0'})
sym={(int(l[9:14]),int(l[4:9])):l[20:23].strip() for l in Path('data/ame2026/mass_1.mas26').read_text('latin1').splitlines()[36:]}
r=Path('results/ame2026');s=pd.read_csv('results/compare_2020_2026/screen.csv')
trace=[];cases=[]
for row in s.itertuples():
 k=F.FILTERS[row.filt](row.Z,row.N,row.axis)
 a,b=[F.evaluate(m,row.Z,row.N,k) for m in M]
 assert b[2] and not a[2]
 z=(b[0]-a[0])/np.hypot(a[1],b[1])
 assert abs(z-row.z_sys)<.00051 and (abs(z)>2)==(abs(row.z_sys)>2)
 if row.candidate or (row.Z,row.N,row.filt,row.axis)==(33,35,'C','n'):
  cases.append([row.Z,row.N,row.axis,row.filt,z,row.candidate])
 if abs(z)<=2:continue
 con={(row.Z+i,row.N+j):w*(M[1][row.Z+i,row.N+j].me-M[0][row.Z+i,row.N+j].me) for (i,j),w in k.items()}
 dom=max(con,key=lambda key:abs(con[key]));u,v=[m[dom] for m in M];j,h=[n[dom] for n in nb]
 trace.append([row.axis,row.filt,row.Z,row.N,z,*dom,sum(dom),sym[dom],v.me-u.me,abs(con[dom])/sum(map(abs,con.values())),u.extrapolated,h,j,j!=h,u.me,u.sigma,v.me,v.sigma])
tr=pd.DataFrame(trace,columns='axis filt Z N z_sys dom_Z dom_N dom_A dom_el dom_dME dom_share was_extrap_2020 J26 J20 J_changed ME20 u20 ME26 u26'.split())
tr.to_csv(r/'v6_screen_trace.csv',index=False)
out=tr.groupby(['dom_Z','dom_N']).agg(A=('dom_A','first'),el=('dom_el','first'),n2=('axis','size'),n3=('z_sys',lambda a:sum(a.abs()>3)),**{v:(v,'first') for v in ['dom_dME','was_extrap_2020','J20','J26','ME20','u20','ME26','u26']}).sort_values(['n3','n2'],ascending=False)
out.to_csv('../Literature/evidence/table_XIX.csv',float_format='%.4f')
print(out.to_string());print(cases)
assert len(s)==1632 and len(tr)==47 and out.n3.sum()==9
src=pd.read_csv('data/recent/recent_measurements.csv',comment='#');e=pd.read_csv('../Literature/evidence/mass_sources.csv')
assert len(src)==len(e)==18
for t in src.itertuples():
 q=e[(e.source==t.source)&(e.nuclide==str(t.A)+t.el)].iloc[0];b=M[1][t.Z,t.A-t.Z]
 np.testing.assert_allclose([t.me_keV,t.sigma_keV,b.me,b.sigma,t.me_keV-b.me,np.hypot(t.sigma_keV,b.sigma)],q.iloc[[2,3,4,5,7,8]].astype(float),atol=1e-6,rtol=0)
print("18 source records and reference uncertainties verified")
