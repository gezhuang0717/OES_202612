"""Independent scalar cross-check of all 13 paired results."""
import csv, math
from pathlib import Path
base = Path(__file__).resolve().parent
def read(name):
    with (base / name).open() as f:
        return list(csv.DictReader(f))
C = {(int(r['Z']),int(r['N1']),int(r['N2'])):float(r['cov_keV2']) for r in read('blocks.csv')}
rows = read('chains.csv')
assert [int(r['Z']) for r in rows] == list(range(54,67))
assert sum(bool(r['full_keV']) for r in rows) == 7
for r in rows:
    z=int(r['Z'])
    w=dict(zip([86,88,90,92],[-1,3,-3,1]))
    missing=[n for n in w if (z,n,n) not in C]
    assert missing == list(map(int,r['missing_N'].split()))
    assert bool(r['full_keV']) == (not missing)
    if not missing:
        q=sum(w[i]*w[j]*C[z,min(i,j),max(i,j)] for i in w for j in w)
        assert abs(math.sqrt(q)-float(r['full_keV'])) < 1e-10
print('13 coverage checks and 7 independent scalar sums passed')
