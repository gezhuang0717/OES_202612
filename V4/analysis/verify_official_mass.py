"""Reproduce the official rounded table comparison. Optional unrounded download:
python V4/analysis/verify_official_mass.py /path/to/official/mass_1.mas26
"""
from pathlib import Path
import pandas as pd,sys,hashlib
ROOT=Path(__file__).resolve().parents[2];V=ROOT/'V4'
p=ROOT/'history/drive_originals_20261217/OES_v3_EN/code/data/ame2026/mass_1.mas26'
q=V/'source_verification/official_mass_2026.mas26'
def read(p):
    d={}
    for l in p.read_text(encoding='latin-1').splitlines():
        try:
            n,z,a=(int(l[i:j]) for i,j in [(4,9),(9,14),(14,19)])
            if n+z!=a:continue
            m,e=l[28:42].strip(),l[42:54].strip()
            d[z,n]=float(m.replace('#','')),float(e.replace('#','')),'#' not in m+e
        except ValueError:pass
    return d
a,b=read(p),read(q)
assert a.keys()==b.keys()
r=pd.DataFrame([(z,n,*a[z,n],*b[z,n],a[z,n][0]-b[z,n][0],a[z,n][1]-b[z,n][1]) for z,n in sorted(a)],columns=['Z','N','archived_ME','archived_sigma','archived_nonextrapolated','official_ME','official_sigma','official_nonextrapolated','ME_difference_keV','sigma_difference_keV'])
assert (r.archived_nonextrapolated==r.official_nonextrapolated).all()
r.to_csv(V/'results/official_mass_comparison.csv',index=False)
print(len(a),len(b),len(r),r.ME_difference_keV.abs().max(),r.sigma_difference_keV.abs().max())
if len(sys.argv)>1:
    source=Path(sys.argv[1]);assert source.read_bytes()==p.read_bytes()
    print('Official unrounded exact SHA-256:',hashlib.sha256(source.read_bytes()).hexdigest())
