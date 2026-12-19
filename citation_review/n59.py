from pathlib import Path
import sys
sys.path=[p for p in sys.path if Path(p).resolve()!=Path.cwd()]
import math,csv
p=Path('../work/analysis/data/ame2026/mass_1.mas26')
if not p.exists():p=Path('../../../analysis/data/ame2026/mass_1.mas26')
m={(int(r[9:14]),int(r[4:9])):(float(r[28:42]),float(r[42:54])) for r in p.read_bytes().splitlines()[36:] if r.strip() and b'#' not in r[28:54]}
with open('n59.csv','w') as f:
 w=csv.writer(f);w.writerow(['element','Z','N','ME57','u57','ME59','u59','ME61','u61','gap_keV','u_diag_keV'])
 for z,e in zip([40,42,44],['Zr','Mo','Ru']):
  rows=[m[z,n] for n in (57,59,61)]
  a,b,c=[x for x,u in rows];d=a-2*b+c;u=math.sqrt(sum((k*x)**2 for k,(_,x) in zip([1,-2,1],rows)))
  assert abs(d-((a-b)-(b-c)))<1e-8
  print(e,d,u);w.writerow([e,z,59,*sum(rows,()),d,u])
# Zhang's four-pair difference scales by 1/4 for the per-pair convention.
# This test uses correlated synthetic inputs, not the experimental covariance.
from fractions import Fraction as F
v=[1,-1,-1,1]
C=[[int(i==j)*(i+1)+(i+2)*(j+2) for j in range(4)] for i in range(4)]
def var(w):return sum(a*b*C[i][j] for i,a in enumerate(w) for j,b in enumerate(w))
assert var(v)==16*var([F(x,4) for x in v])
assert sum(F(x,4)**2 for x in v)==F(1,4)
print('Exact covariance scaling passed. Per-pair standard uncertainty is one quarter of that of the unnormalized difference. Equal independent mass uncertainty gain = 0.5.')
