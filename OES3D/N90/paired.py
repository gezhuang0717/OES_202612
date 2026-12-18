"""Run from OES3D/N90 with Python 3.12. All energies in keV."""
import csv,math
from pathlib import Path
src=Path('LD2026/input/mass_1.mas26')
if not src.exists(): src=Path('../../LD2026/input/mass_1.mas26')
if not src.exists(): src=Path('mass_1.mas26')
m={(int(r[9:14]),int(r[4:9])):(float(r[28:42]),float(r[42:54])) for r in src.read_bytes().splitlines()[36:] if r.strip() and b'#' not in r[28:54]}
def calc(z,n,w):
    pairs=[m[z,n+i] if w[i] else (0,0) for i in range(len(w))]
    return sum(c*a for c,(a,b) in zip(w,pairs)), math.hypot(*(c*b for c,(a,b) in zip(w,pairs)))
rows={}
for r in csv.DictReader(open('gaps.csv')):
    z,n=int(r['Z']),int(r['N'])
    a,u=calc(z,n-3,[1,0,-2,0,1])
    b,v=calc(z,n-2,[1,0,-2,0,1])
    k=(b-a)/2
    for x,key in zip([a,u,b,v,k,math.hypot(u,v)/2],list(r)[3:]):
        assert abs(x-float(r[key]))<1e-6,(z,n,key,x)
    rows[z,n]=k
assert len(rows)==130
with open('paired.csv','w',newline='') as f:
    out=csv.writer(f)
    out.writerow(['Z','K89.5_keV','K90.5_keV','gap90_minus_gap88_keV','sigma_diag_keV'])
    for z in range(54,67):
        if (z,89) not in rows or (z,90) not in rows: continue
        d,s=calc(z,86,[-1,0,3,0,-3,0,1])
        assert abs(d-2*(rows[z,89]+rows[z,90]))<1e-6
        out.writerow([z,*[round(x,6) for x in [rows[z,89],rows[z,90],d,s]]])
