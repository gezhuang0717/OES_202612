"""Recheck the AME arithmetic without using the original filter routines, then audit candidate ZIPs."""
from decimal import Decimal as D
from pathlib import Path
from zipfile import ZipFile
from collections import Counter
import csv, math, sys, re, hashlib, fitz
P=Path(__file__).resolve().parent
R=Path(sys.argv[1]) if len(sys.argv)>1 else P.parents[1]
C=Path(sys.argv[2]) if len(sys.argv)>2 else R/'downloads/submission/20261220_caption_only'
def rows(f):
 with f.open() as a:return list(csv.DictReader(a))
mass={(int(s[9:14]),int(s[4:9])):(D(s[28:42]),D(s[42:54])) for s in (R/'LD2026/input/mass_1.mas26').read_text().splitlines()[36:] if s.strip() and '#' not in s[28:54]}
data=rows(R/'OES3D/N90/K.csv')
boxes={}
for z in range(54,67):
 for n in range(86,97):
  if not all((z,j) in mass for j in range(n-3,n+3)):continue
  def gap(t):return sum(c*mass[z,t+j][0] for j,c in [(-2,1),(0,-2),(2,1)])
  def three(t):return (-1)**t*(mass[z,t-1][0]-2*mass[z,t][0]+mass[z,t+1][0])/2
  def r(t):return (-1)**t*(three(t)-three(t-2))
  k=(gap(n)-gap(n-1))/2
  assert k==r(n)+r(n+1)
  boxes[z,n]=k
  u=sum((mass[z,n+j][1]*c)**2 for j,c in enumerate([-1,1,2,-2,-1,1],-3)).sqrt()/2
  q=next(a for a in data if int(a['Z'])==z and int(a['N'])==n)
  assert D(q['x'])==n+D('0.5') and D(q['measured'])==k and abs(u-D(q['diag']))<D('1e-8')
assert len(boxes)==len(data)==130
assert min(boxes.values())==D('-494.792') and max(boxes.values())==D('508.4715')
changes=[v*boxes[z,n+1]<0 for (z,n),v in boxes.items() if (z,n+1) in boxes]
assert (len(changes),sum(changes))==(117,41)
print('Decimal gap difference = parity-adjusted sum of increments = archived K at 130 cells. 13 incomplete. Diagonal errors agree within 1e-8 keV.')
print('At N=90, x=90.5, Ba and Sm (keV)',boxes[56,90],boxes[62,90])
print('Opposite signs for 41 of 117 available neighbouring pairs.')
for l in ['EN','ZH']:
 f='OES_'+l
 with ZipFile(R/'downloads/submission'/f'{f}_submission.zip') as old,ZipFile(C/f'{f}_submission.zip') as new:
  assert not new.testzip() and Counter(old.namelist())==Counter(new.namelist())
  changed={n for n in new.namelist() if old.read(n)!=new.read(n)}
  assert changed=={f+'.tex',f+'.pdf'}
  assert sum(n.startswith('figures/') for n in new.namelist())==14
  a,b=[z.read(f+'.tex').decode().splitlines() for z in [old,new]]
  diff=[i for i,(x,y) in enumerate(zip(a,b),1) if x!=y]
  assert len(a)==len(b) and diff==[1287 if l=='EN' else 1283]
  assert b[diff[0]-1].startswith(r'\caption{') and r'\delta_{2n}(N-1)' in b[diff[0]-1]
  assert new.read(f+'.tex')==(C/(f+'.tex')).read_bytes() and new.read(f+'.pdf')==(C/(f+'.pdf')).read_bytes()
  pdf=fitz.open(C/(f+'.pdf'))
  assert len(pdf)==(37 if l=='EN' else 32)
  for page in pdf:
   assert '??' not in page.get_text() and '\ufffd' not in page.get_text()
   assert len(set(page.get_pixmap(matrix=fitz.Matrix(.3,.3),colorspace=fitz.csGRAY).samples))>20
  print(l,'caption only at line',diff[0],len(pdf),'pages. All 14 original figures identical. K90 sha256',hashlib.sha256(new.read('figures/K90.pdf')).hexdigest())
