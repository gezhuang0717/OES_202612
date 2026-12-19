"""Count non-extrapolated AME entries, including the free neutron at cutoff 0."""
from pathlib import Path
def read(year):
    rows=set()
    for line in Path(f'LD2026/input/mass_1.mas{year}').read_bytes().splitlines()[36:]:
        if line.strip() and b'#' not in line[28:54]:
            rows.add((int(line[9:14]),int(line[4:9])))
    return rows
for cut in (0,8):
    a,b=({r for r in read(y) if min(r)>=cut} for y in (20,26))
    print('min Z,N',cut,'2020, 2026, added, removed',len(a),len(b),len(b-a),len(a-b))
all20={(int(r[9:14]),int(r[4:9])) for r in Path('LD2026/input/mass_1.mas20').read_bytes().splitlines()[36:] if r.strip()}
delta=read(26)-read(20)
assert len(delta)==148 and len(delta-all20)==8
assert delta-(b-a)=={(7,2),(12,6)}
bs={tuple(map(int,t.split()[:2])) for t in open('analysis/data/raw/2025-BSkG4.txt') if t.strip() and not t.startswith('#')}
assert (b-a)-bs=={(8,20)}
print('140 previously extrapolated + 8 absent. Exclude 9N and 18Mg for LD fits. 28O is absent from BSkG4.')
