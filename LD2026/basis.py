"""Fit in MeV. Run from this directory. No network, no input changes."""
from pathlib import Path
import numpy as np,pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar
out=Path('results');out.mkdir(exist_ok=True);Path('figures').mkdir(exist_ok=True)
def save(x,name):pd.DataFrame(x).to_csv(out/(name+'.csv'),index=False,float_format='%.12g')
def read(file):
    nub='nubase' in file.name
    rows=[]
    for l in file.read_text(encoding='latin1').splitlines():
        if nub:
            if l.startswith('#') or l[7:8]!='0':continue
            z=int(l[4:7]);n=int(l[:3])-z;m,s=l[18:].split()[:2]
        else:
            if not l[14:19].strip().isdigit():continue
            n,z,a=map(int,[l[4:9],l[9:14],l[14:19]])
            assert n+z==a
            m,s=l[28:42],l[42:54]
        if m=="non-exist":continue
        rows.append((z,n,float(m.replace('#','')),float(s.replace('#','')),'#' in m+s))
    d=pd.DataFrame(rows,columns=['Z','N','ME_keV','u_keV','estimated']).set_index(['Z','N'],verify_integrity=True)
    d['B']=(d.index.get_level_values(0)*d.loc[(1,0),'ME_keV']+d.index.get_level_values(1)*d.loc[(0,1),'ME_keV']-d.ME_keV)/1000
    return d
# Ground-state inputs are keyed on Z,N, with original hashes in SHA256SUMS.
raw={('NU' if 'nubase' in f.name else 'AM')+('26' if '26' in f.name else '20'):read(f) for f in sorted(Path('input').glob('*mas*'))}
D={k:v.reset_index().query('Z>=8 and N>=8 and not estimated').set_index(['Z','N']) for k,v in raw.items()}
save([dict(source=k,total=len(v),nonestimated=sum(~v.estimated),fit=len(D[k])) for k,v in raw.items()],'counts')
for y in ['20','26']:
    a=raw['AM'+y].join(raw['NU'+y],lsuffix='_AME',rsuffix='_NU',how='outer')
    a['delta_keV']=a.ME_keV_NU-a.ME_keV_AME
    save(a.reset_index(),'audit'+y)
old,new=D['AM20'],D['AM26']
common=old.index.intersection(new.index)
front=new.loc[new.index.difference(old.index)]
models=['LD5','Z2','Surface','Wigner','Extended','Curvature']
def design(d,model,p):
    z,n=d.index.to_frame(index=False).values.T.astype(float);A=z+n;i=(n-z)/A
    X=dict(volume=A,surface=-A**(2/3),coulomb=-z*(z-(model!='Z2'))/A**(1/3),symmetry=-A*i*i,pair=(1-z%2-n%2)*A**(-p))
    if model in models[2:]:X['surface_sym']=A**(2/3)*i*i
    if model in models[3:]:X['wigner']=-abs(i)
    if model in models[4:]:X['diffuse']=z*z/A
    if model=='Curvature':X['curvature']=-A**(1/3)
    return np.column_stack(list(X.values())),list(X)
def rms(e):return np.sqrt(np.mean(e**2))
def solve(x,y):
    b,_,r,_=np.linalg.lstsq(x,y,rcond=None);assert r==x.shape[1];return b
def predict(d,m,p,b):return design(d,m,p)[0]@b-d.B.values
