"""Run from repository root with Python 3, numpy and pandas."""
import pandas as pd,numpy as np,math,hashlib
from pathlib import Path
src=Path('LD2026/input/mass_1.mas26')
print(hashlib.sha256(src.read_bytes()).hexdigest(),src.read_text().splitlines()[1])
d=pd.read_csv('UQ/data/filters.csv')
r=d[(d['filter']=='Roes')&(d.Z>=8)]
rng=np.random.default_rng(20261218)
for ax,m in [('n',28),('n',50),('n',82),('n',126),('p',28),('p',50),('p',82)]:
 x,y=('N','Z') if ax=='n' else ('Z','N')
 t=r[r.axis==ax].pivot(index=y,columns=x,values='measured')
 for i in [-5,-4]:
    b=t[range(m+i,m+i+4)].dropna().mean(axis=1)
    a=t[range(m+3,m+7)].dropna().mean(axis=1)
    v=(a-b).dropna()
    boot=rng.choice(v.values,(100000,len(v))).mean(axis=1)
    print(ax,m,i,len(v),round(v.mean()),np.rint(np.percentile(boot,[2.5,97.5,2.5/7,100-2.5/7])).astype(int),list(v.index))
R=r[r.axis=='n'].set_index(['Z','N']).measured.to_dict()
P=[(z,n) for z,n in R if (z,n+1) in R and z+n>=40 and min(abs(n+.5-m) for m in (2,8,20,28,50,82,126))>3]
S=set(P)
print('pairs and overlaps',len(P),sum((z,n+1) in S for z,n in S))
def ratio(a,b):return np.std(b,ddof=1)/np.std(a,ddof=1)
for h in [0,1]:
 q=[(z,n) for z,n in P if n%2==h]
 print(h,ratio([R[z,n+h] for z,n in q],[R[z,n+1-h] for z,n in q]))
U=S|{(z,n+1) for z,n in S}
v=[]
for z in sorted(set(z for z,n in U)):
 a,b=([R[i,n] for i,n in sorted(U) if i==z and n%2==h] for h in (0,1))
 v.append([[len(x),sum(x),np.dot(x,x)] for x in (a,b)])
v=np.array(v)
sd=lambda t:np.sqrt((t[...,2]-t[...,1]**2/t[...,0])/(t[...,0]-1))
w=sd(v[v[:,:,0].min(axis=1)>=4])
k=sum(w[:,1]>w[:,0]);print(len(U),len(w),k,sum(math.comb(len(w),i) for i in range(k,len(w)+1))/2**len(w))
s=sd(v.sum(axis=0));obs=s[1]/s[0]
hits=0
for i in range(100):
 a=rng.integers(2,size=(1000,len(v)))@(v[:,1]-v[:,0])+v[:,0].sum(axis=0)
 hits+=sum(sd(v.sum(axis=(0,1))-a)/sd(a)>=obs)
print('unique ratio, whole-chain exchange',obs,hits,(hits+1)/100001)
for n,u,c in [(85,29.156,.25),(86,67.068,.5)]:
 f=d[(d.Z==51)&(d.N==n)&(d.axis=='n')&(d['filter']=='C')].iloc[0]
 print('Sb',n,(u*c/f.diag)**2)
for z,n,f in [(78,126,'S2'),(79,126,'D3'),(79,126,'Roes'),(56,90,'K'),(56,93,'K')]:
 v=d[(d.Z==z)&(d.N==n)&(d.axis=='n')&(d['filter']==f)].iloc[0]
 factor=2 if f=='D3' else 1
 print('baseline',z,n,f,factor,v.measured*factor,v.diag*factor)
