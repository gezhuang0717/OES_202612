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
