import numpy as np, pandas as pd
from scipy.stats import spearmanr, rankdata
from pathlib import Path
from collections import Counter
import math
P=Path('audit_input')
mass={}
for l in (P/'data/ame2026/mass_1.mas26').read_text(encoding='latin-1').splitlines():
    try:
        n,z,a=(int(l[s:e]) for s,e in [(4,9),(9,14),(14,19)])
        if z+n!=a: continue
        me,u=l[28:42].strip(),l[42:54].strip()
        m,err=float(me.replace('#','')),float(u.replace('#',''))
        assert (z,n) not in mass
        mass[z,n]=(m,err,'#' not in me+u)
    except ValueError: continue
print('raw counts',len(mass),sum(v[2] for v in mass.values()))
def shift(z,n,j,ax): return (z,n+j) if ax=='n' else (z+j,n)
def d3(z,n,ax):
    return (-1)**(n if ax=='n' else z)/2*sum(w*mass[shift(z,n,j,ax)][0] for j,w in [(-1,1),(0,-2),(1,1)])
def d2(z,n,ax):
    return sum(w*mass[shift(z,n,j,ax)][0] for j,w in [(-2,1),(0,-2),(2,1)])
def R(z,n,ax): return d3(z,n,ax)-d3(*shift(z,n,-2,ax),ax)
# exact kernels expressed independently, ascending offsets
def kern(z,n,ax,f):
    s=(-1)**(n if ax=='n' else z)
    w={'D3':{-1:s/2,0:-s,1:s/2},'Roes':{-3:-s/2,-2:s,0:-s,1:s/2},'K':dict(zip(range(-3,3),[-.5,.5,1,-1,-.5,.5])), 'Abar':dict(zip(range(-3,3),np.array([-.25,.75,-.5,-.5,.75,-.25])*s)), 'G':dict(zip(range(-3,5),np.array([.25,-.75,.25,1.25,-1.25,-.25,.75,-.25])*s))}
    if f in w: return {shift(z,n,j,ax):v for j,v in w[f].items()}
    perp='p' if ax=='n' else 'n'
    base='D3' if f=='CD' else 'Roes'
    return {k:v*c for j,c in [(-1,-.5),(0,1),(1,-.5)] for k,v in kern(*shift(z,n,j,perp),ax,base).items()}
def val(k):
    return sum(w*mass[p][0] for p,w in k.items()),math.sqrt(sum((w*mass[p][1])**2 for p,w in k.items())),all(mass[p][2] for p in k)
