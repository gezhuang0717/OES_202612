"""Run in OES3D/N90/Cov with Python 3.12 and NumPy."""
import csv, hashlib, io, zipfile, urllib.request
from pathlib import Path
import numpy as np
base=Path(__file__).resolve().parent
src=base/'covariance.zip'
if not src.exists():
    urllib.request.urlretrieve('https://amdc.impcas.ac.cn/masstables/Ame2026/covariance.zip',src)
raw=zipfile.ZipFile(src).read('covariance.mas26')
assert hashlib.sha256(raw).hexdigest()=='445210bd7ee925160a4167276de00af3aea59a383d8634ec5a203458055a43c0'
i,j,v=np.loadtxt(io.BytesIO(raw),skiprows=5).T
ids,I=np.unique(i,return_inverse=True)
J=np.searchsorted(ids,j)
assert np.all(ids[J]==j) and len(v)==1112286
C=np.full((len(ids),len(ids)),np.nan)
C[I,J]=C[J,I]=v*0.00093149410242**2
assert np.isfinite(C).all()
loc={k:t for t,k in enumerate(ids)}
mass=base/'../../../LD2026/input/mass_1.mas26'
if not mass.exists(): mass=base.parent/'mass_1.mas26'
m={(int(r[9:14]),int(r[4:9])):(float(r[28:42]),float(r[42:54])) for r in mass.read_bytes().splitlines()[36:] if r.strip() and b'#' not in r[28:54]}
def read(name): return list(csv.DictReader((base.parent/name).open()))
def write(name,rows):
    with (base/name).open('w',newline='') as f:
        out=csv.DictWriter(f,fieldnames=rows[0]);out.writeheader();out.writerows(rows)
blocks={}
def propagate(z,ns,w):
    y,u=np.array([m[z,n] for n in ns]).T
    codes=[10000*(z+n)+10*z for n in ns]
    ok=np.array([k in loc for k in codes])
    idx=[loc[k] for k in codes if k in loc]
    B=C[np.ix_(idx,idx)]
    if idx: assert np.linalg.eigvalsh(B).min()>=-1e-10
    for a,r in enumerate(ns):
        for b,s in enumerate(ns):
            if ok[a] and ok[b] and s>=r:
                blocks[z,r,s]=C[loc[codes[a]],loc[codes[b]]]
    diag=np.linalg.norm(w*u)
    t=w[ok]
    q=t@B@t
    assert q>=0
    known=np.sqrt(q)
    # Each missing mass adds a vector of known length in a Gram representation.
    lengths=[known,*abs(w[~ok]*u[~ok])]
    hi=sum(lengths);lo=max(0.,2*max(lengths)-hi)
    return dict(Z=z,value_keV=w@y,diag_keV=diag,full_keV=known if ok.all() else '',
      ratio=known/diag if ok.all() else '',lower_keV=lo,upper_keV=hi,
      missing_N=' '.join(str(n) for n,b in zip(ns,ok) if not b),
      known_variance_keV2=q,known_cross_terms_keV2=q-t**2@B.diagonal())
W=np.array([-.5,.5,1,-1,-.5,.5])
ks=[];pairs=[]
for row in read('K.csv'):
    z,n=int(row['Z']),int(row['N'])
    r=propagate(z,range(n-3,n+3),W)
    np.testing.assert_allclose([r['value_keV'],r['diag_keV']],[float(row['measured']),float(row['diag'])],atol=1e-6)
    assert bool(row['full'])==(r['full_keV']!='')
    if row['full']: assert abs(float(row['full'])-r['full_keV'])<1e-6
    ks.append(dict(x=n+.5,**r))
for row in read('paired.csv'):
    z=int(row['Z'])
    # Two independent derivations of the four remaining weights.
    T=np.array([np.r_[W,0],np.r_[0,W]])
    assert np.array_equal(2*T.sum(axis=0),[-1,0,3,0,-3,0,1])
    r=propagate(z,[86,88,90,92],np.array([-1.,3.,-3.,1.]))
    np.testing.assert_allclose([r['value_keV'],r['diag_keV']],[float(row['gap90_minus_gap88_keV']),float(row['sigma_diag_keV'])],atol=1e-6)
    codes=[10000*(z+n)+10*z for n in range(86,93)]
    r['rho_K']=''
    if all(k in loc for k in codes):
        idx=[loc[k] for k in codes]
        V=T@C[np.ix_(idx,idx)]@T.T
        assert abs(4*V.sum()-r['full_keV']**2)<1e-8
        r['rho_K']=V[0,1]/np.sqrt(V[0,0]*V[1,1])
    pairs.append(r)
assert len(ks)==130 and len(pairs)==13
write('cells.csv',ks);write('chains.csv',pairs)
write('blocks.csv',[dict(Z=z,N1=n,N2=k,cov_keV2=v) for (z,n,k),v in sorted(blocks.items())])
for group in [ks,pairs]:
    a=[r['ratio'] for r in group if r['ratio']!='']
    print(len(a),len(group),min(a),np.median(a),max(a))
