"""Audit every stored linear filter involving the AME2026 80Zr mass."""
import sys,csv,math
from pathlib import Path
sys.path.insert(0,'analysis')
from oes.filters import FILTERS
def table(path):
 return {(int(s[9:14]),int(s[4:9])):(float(s[28:42].strip().strip(b'#')),float(s[42:54].strip().strip(b'#')),b'#' in s[28:54]) for s in Path(path).read_bytes().splitlines()[36:] if s.strip()}
m=table('LD2026/input/mass_1.mas26')
for path in ('Audit/mass.mas26','analysis/data/ame2026/mass_1.mas26','LD2026/input/mass_1.mas26'):
 assert table(path)[40,40]==(-54355.860,1.490,False)
print('80Zr Z=40 N=40 AME2026 ME = -54355.860 +/- 1.490 keV, 26Er.A')
count=good=0
for row in csv.DictReader(open('analysis/results/ame2026/filters_long.csv')):
 z,n=int(row['Z']),int(row['N'])
 if abs(z-40)>6 or abs(n-40)>6:continue
 k=FILTERS[row['filt']](z,n,row['axis'])
 if not k.get((40-z,40-n)):continue
 t=[(w,*m[z+i,n+j]) for (i,j),w in k.items()]
 v=sum(w*a for w,a,s,e in t);u=math.sqrt(sum((w*s)**2 for w,a,s,e in t))
 assert abs(v-float(row['value']))<1e-6 and abs(u-float(row['sigma']))<1e-6,(row,v,u)
 flag=not any(e for w,a,s,e in t)
 assert flag==(row['measured']=='True')
 count+=1;good+=flag
assert count and good
print(count,'affected filter rows reproduced including diagonal errors and flags;',good,'fully measured stencils')
