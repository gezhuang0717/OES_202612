"""Rebuild signed weights by composing finite differences without importing the production kernels."""
from pathlib import Path
import numpy as np,pandas as pd
from collections import defaultdict
from functools import lru_cache
import csv
source=Path('../V45/data')
m={}
for line in (source/'mass_1.mas26').read_text(encoding='latin1').splitlines()[36:]:
 if '#' not in line[28:54]:
    m[int(line[9:14]),int(line[4:9])]=[float(line[28:42]),float(line[42:54])]
cov={(int(i),int(j)):v for i,j,v in np.loadtxt(source/'cov_nu2.csv',delimiter=',',skiprows=1)}
def code(t):return 10000*sum(t)+10*t[0]
@lru_cache(None)
def kernel(k,sign):
    def val(M):
        D=lambda i,j=0:sign*(-1)**i*(M(i+1,j)/2+M(i-1,j)/2-M(i,j))
        A=lambda i,j=0:D(i,j)-D(i-2,j)
        B=lambda i:(A(i)+A(i+1))/2
        L=lambda i,j=0:M(i-2,j)-M(i,j)
        gap=lambda i:L(i)-L(i+2)
        C=lambda i:D(i)-(D(i,-1)+D(i,1))/2
        if k=='R':return L(0)-(L(-1)+L(1))/2
        if k=='Roes':return A(0)
        if k=='K':return (gap(0)-gap(-1))/2
        if k=='Abar':return B(0)
        if k=='G':return B(2)-B(0)
        if k=='C':return C(0)-C(-2)
        if k=='CD':return C(0)
        if k=='End':return D(2)-D(-2)
        if k=='D3':return D(0)
        if k=='D4':return (D(0)+D(-1))/2
        if k=='D5':return (D(1)+2*D(0)+D(-1))/4
        if k=='gap':return gap(0)
        if k in ['V1','Vpn']:
            a=1 if k=='V1' else 2
            return (M(-a,0)+M(0,-a)-M(-a,-a)-M(0,0))/a**2
        if k in ['S1','S2']:return M(-int(k[1]),0)-M(0,0)
        raise ValueError(k)
    W={}
    for i in range(-4,5):
        for j in range(-2,2):
            v=val(lambda x,y:int((x,y)==(i,j)))
            if v:W[i,j]=v
    return W
df=pd.read_csv('../UQ/data/filters.csv')
errors=[];checked=defaultdict(int)
for row in df.itertuples(index=False,name=None):
 axis,k,z,n,f,_,_,u,full,ratio,bound=row[:11];a=axis=='n'
 W={(z+j,n+i) if a else (z+i,n+j):w for (i,j),w in kernel(k,(-1)**(n if a else z)).items()}
 if k in ['S1','S2']:W[(0,1) if a else (1,0)]=int(k[1])
 v=sum(m[t][0]*w for t,w in W.items())
 q=[m[t][1]*abs(w) for t,w in W.items()]
 delta=abs(f-v);du=abs(u-sum(x*x for x in q)**.5);db=abs(sum(q)-bound);dc=0
 if np.isfinite(full):
    h=sorted((code(t),w) for t,w in W.items())
    var=sum((1 if i==j else 2)*w*b*cov[i,j] for i,w in h for j,b in h if i<=j)
    dc=abs(max(var,0)**.5*.00093149410242-full)
    checked['full']+=1
 errors.append([delta,du,db,dc]);checked['rows']+=1
assert checked=={'rows':57662,'full':10461}
assert np.max(errors)<1e-5
print(dict(checked),'max abs errors keV (central, diagonal, bound, full)',np.max(errors,axis=0))
for k in ['R','Roes','K','Abar','G','CD','C','End']:
 w=kernel(k,1)
 print(k,len(w),sum(x*x for x in w.values()))
p=df[(df.axis=='n')&(df['filter']=='CD')&(df.Z%2==1)]
assert len(p)==1006 and (p.measured<0).sum()==1002
print('negative odd-Z contrasts',sum(p.measured<0),'of',len(p))
