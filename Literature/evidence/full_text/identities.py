"""Exact coefficient checks for the conventions of Refs. 48, 51, 58 and 85.
Run with Python 3.12 from this directory. No mass model is assumed.
"""
import sys
from pathlib import Path
sys.path=[p for p in sys.path if Path(p).resolve()!=Path.cwd()]
from fractions import Fraction as Q
import csv,re
count=0
for Z in (50,51):
 for N in (80,81):
  for i in range(-2,2):
   for j in range(-2,2):
    # Unit mass-excess vectors span the joint support. Affine terms in
    # binding energies cancel, so the variable part is minus mass excess.
    def M(z,n):return Q((z,n)==(Z+i,N+j))
    def B(z,n):return -M(z,n)
    def D(z,n):return (-1)**n*(M(z,n-1)-2*M(z,n)+M(z,n+1))/2
    def V(z,n):return B(z,n)-B(z-1,n)-B(z,n-1)+B(z-1,n-1)
    def Zhang(z,n):return B(z+1,n+1)-B(z+1,n-1)-B(z-1,n+1)+B(z-1,n-1)
    pair=-(M(Z,N)-M(Z,N-2)-M(Z-2,N)+M(Z-2,N-2))/4
    assert Zhang(Z-1,N-1)==4*pair
    contrast=D(Z,N)-(D(Z-1,N)+D(Z+1,N))/2
    assert contrast==(-1)**N*(V(Z+1,N+1)-V(Z+1,N)-V(Z,N+1)+V(Z,N))/4
    edges=sum(B(Z+a,N+b) for a,b in [(0,1),(0,-1),(1,0),(-1,0)])
    corners=sum(B(Z+a,N+b) for a in (-1,1) for b in (-1,1))
    ish=(-1)**(N+Z)*(2*edges-4*B(Z,N)-corners)/4
    assert contrast==(-1)**(Z+1)*ish
    if i==j==0 and N%2 and Z%2:assert contrast==1
    count+=1
print(count,'basis and parity cases passed for each identity, with exact rational arithmetic')
print('Zhang Eq. (6) at (Z-1,N-1) = 4 times the per-pair double difference at (Z,N)')
print('Cheng unit-step interaction gives the stated forward mixed difference')
print('Ishkhanov Eq. (19) multiplied by (-1)^(Z+1) gives the neutron contrast')
print('At an odd-odd center, adding binding alone lowers the neutron contrast')
d=Path('../work/Literature') if Path('../work').exists() else Path('../..')
if (d/'EN/OES_EN.tex').exists():
 for lang in ('EN','ZH'):
  s=(d/lang/f'OES_{lang}.tex').read_text()
  calls=[(k,1+s.count('\n',0,m.start())) for m in re.finditer(r'\\cite\{([^}]+)\}',s) for k in m[1].split(',')]
  ledger=list(csv.DictReader(open('claim_audit.csv',encoding='utf-8-sig')))
  assert len(calls)==len(ledger)==317
  assert calls==[(r['key'],int(r[lang+'_line'])) for r in ledger]
  print(lang,'317 keys and line numbers match the manuscript in order')
