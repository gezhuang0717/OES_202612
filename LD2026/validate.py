"""Independent consistency tests using saved rows and explicit scalar formula."""
import pandas as pd,numpy as np
from pathlib import Path
def read(n):return pd.read_csv(Path('results')/(n+'.csv'))
t=read('predictions');c=read('coefficients');s=read('scores')
assert len(c)==42 and len(read('free_p'))==24
for y,k in [(20,2457),(26,2592)]:
    a=read('audit'+str(y))
    assert a.delta_keV.notna().all() and (a.estimated_AME==a.estimated_NU).all()
    assert len(a.query('Z>=8 and N>=8 and not estimated_AME'))==k
    print(y,'ground states',len(a),'max |AME-NU| keV',a.delta_keV.abs().max())
for (m,src,sample),d in t.groupby(['model','source','sample']):
    b=c[(c.model==m)&(c.source==src)].fillna(0).iloc[0]
    z,n=d.Z,d.N;A=z+n;I=(n-z)/A
    pair=((-1.)**z+(-1.)**n)/2
    B=b.volume*A-b.surface*A**(2/3)-b.coulomb*z*(z if m=='Z2' else z-1)/A**(1/3)-b.symmetry*I**2*A+b.pair*pair/A**b.p+b.surface_sym*I**2*A**(2/3)-b.wigner*abs(I)+b.diffuse*z*z/A-b.curvature*A**(1/3)
    assert abs(B-d.Bfit).max()<1e-6
    target=b.rms if sample=='fit' else s[s.model==m].front_rms.iloc[0]
    assert abs(np.sqrt(np.mean((B-d.B)**2))-target)<1e-6
    if sample=='front':
        old=t[(t.model==m)&(t.source=='AM20')&(t['sample']=='fit')]
        assert len(d)==146 and not set(zip(d.Z,d.N))&set(zip(old.Z,old.N))
for f in Path('results').glob('cov*'):
    a=pd.read_csv(f,index_col=0).values
    assert np.linalg.eigvalsh(a).min()>-1e-9
assert s.loc[s.CV.idxmin(),'model']=='Curvature'
print('PASS: 42 fits in table, 24 profiles, all 21 prediction sets, no 2020 training overlap, covariance PSD.')
