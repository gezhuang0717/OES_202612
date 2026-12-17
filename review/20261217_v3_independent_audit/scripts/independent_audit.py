from audit_core import *
from scipy.stats import spearmanr, rankdata
import pandas as pd

d=pd.read_csv(P/'results/ame2026/filters_long.csv')
errs=[]
for row in d[d.filt!='R'].itertuples():
    k=kern(row.Z,row.N,row.axis,row.filt)
    if row.filt=='K':
        # direct definition as difference of shell gaps (independent check)
        a=(d2(row.Z,row.N,row.axis)-d2(*shift(row.Z,row.N,-1,row.axis),row.axis))/2
    else: a=val(k)[0]
    b,sig,measured=val(k)
    errs.append([row.filt,abs(a-row.value),abs(b-row.value),abs(sig-row.sigma),measured!=row.measured])
errors=pd.DataFrame(errs,columns=['f','formula','kernel','sigma','flag'])
print('max error by filter',errors.groupby('f').max())
assert errors[['formula','kernel','sigma']].to_numpy().max()<1e-6 and not errors.flag.any()
assert len(mass)==3723 and sum(v[2] for v in mass.values())==2687
assert len(errs)==42375
# use independently derived R on raw mass rows and bootstrap sums/counts by group
records=[]
for (z,n) in mass:
    for ax in ['n','p']:
        k=kern(z,n,ax,'Roes')
        if z>=8 and all(p in mass and mass[p][2] for p in k):
            records.append((ax,z,n,n if ax=='n' else z,z if ax=='n' else n,R(z,n,ax)))
r=pd.DataFrame(records,columns=['ax','Z','N','pos','chain','value'])
rng=np.random.default_rng(20261217)
def boot(g,c='chain',B=20000):
    a=g.groupby(c).value.agg(['sum','count']).to_numpy(); ix=rng.integers(len(a),size=(B,len(a)))
    sims=a[ix].sum(axis=1); return np.quantile(sims[:,0]/sims[:,1],[.025,.975])
print('window tests independent 20k replicates; and paired 2-chain blocks')
for (ax,m) in [('n',28),('n',50),('n',82),('n',126),('p',28),('p',50),('p',82)]:
    for lo,hi in [(3,6),(3,5),(3,8),(4,7)]:
        g=r[(r.ax==ax)&r.pos.between(m+lo,m+hi)].copy()
        g['pair']=g.chain//2
        print(ax,m,(lo,hi),len(g),g.chain.nunique(),round(g.value.mean(),2),np.round(boot(g),2),np.round(boot(g,'pair'),2))
# baseline: all vs rest actual
for ax in ['n','p']:
    g=r[(r.ax==ax)&(r.Z+r.N>=40)]
    rest=g[~g.pos.map(lambda x:any(m+3<=x<=m+6 for m in ([28,50,82,126] if ax=='n' else [28,50,82])))]
    print('baseline',ax,len(g),g.value.mean(),len(rest),rest.value.mean())
# direct Cdelta and recovery from combined kernel not variance addition
for z,n in [(51,82),(51,83),(51,84),(51,85),(51,86),(83,126),(83,127),(83,128),(83,130),(83,132)]:
    k=kern(z,n,'n','CD')
    print('CD',z,n,val(k))
    if (z,n) in [(51,86),(83,130),(83,132)]:
        k0=kern(z,n-2,'n','CD'); both=Counter(k); both.subtract(k0); both={p:w for p,w in both.items() if w}
        print('diff CD',val(both))
# candidate data, list required masses
sc=pd.read_csv(P/'results/compare_2020_2026/screen.csv')
print('screen selected',sc[sc.candidate].to_string(index=False))
# all statistics common support established/new: create additional filters direct kernels and model data from tables
# reproduce ranks using CSV, compare K vs C etc
mods=['WS4','HFB-27','FRDM-2012','BSkG4']
for ax in ['n','p']:
    a=d[(d.axis==ax)&d.clean & d.filt.isin(['K','Abar','G','C','Roes'])].dropna(subset=mods)
    p=a.pivot(index=['Z','N'],columns='filt',values='value').dropna().index
    a=a.set_index(['Z','N']).loc[p].reset_index()
    print('common filter positions',ax,len(p))
    for f,g in a.groupby('filt'):
        print(f,[round(1-np.mean((g.value-g[m])**2)/np.mean(g.value**2),3) for m in mods])
