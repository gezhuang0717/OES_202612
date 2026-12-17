"""Reproduce the two central correlation confounds and marginal N=28 inference.
Run from the root of this package. The parity-permutation null is illustrative,
not a formal p value: it preserves within-chain marginal distributions, not
adjacent-point autocorrelation or the full primary-mass covariance.
"""
from audit_core import *
from scipy.stats import spearmanr, pearsonr
D = pd.read_csv(P/'results/ame2026/filters_long.csv')
# 1. Parity mixing in CD versus conventional deltaVpn: recompute the latter.
d = D[(D.clean)&(D.axis=='n')&(D.filt=='CD')]
rows=[]
for row in d.itertuples():
    z,n=row.Z,row.N
    k={(z,n):-.25,(z,n-2):.25,(z-2,n):.25,(z-2,n-2):-.25}
    if all(p in mass and mass[p][2] for p in k):
        rows.append((z,n,row.value,val(k)[0]))
a=pd.DataFrame(rows,columns=['Z','N','CD','Vpn'])
print('CD and deltaVpn: n and Spearman pooled',len(a),spearmanr(a.CD,a.Vpn).statistic)
for p,g in a.groupby([a.Z%2,a.N%2]):
    print('Z,N parity',p,'n',len(g),'rho',spearmanr(g.CD,g.Vpn).statistic)
print('parity aligned rho',spearmanr(a.CD*(-1)**a.Z,a.Vpn).statistic)
assert len(a)==1857
assert abs(spearmanr(a.CD,a.Vpn).statistic)<.01
assert spearmanr(a.CD*(-1)**a.Z,a.Vpn).statistic>.65
# 2. K/Abar are the difference and half-sum of adjacent parity ROES.
d=D[(D.axis=='n')&D.clean&D.filt.isin(['K','Abar'])]
columns=['Z','N','value','WS4','HFB-27','FRDM-2012','BSkG4']
g=d[d.filt=='K'][columns].merge(d[d.filt=='Abar'][columns],on=['Z','N'],suffixes=('_K','_A'))
g=g[(g.Z+g.N>=40)&g.N.map(lambda n:all(abs(n+.5-m)>3 for m in (2,8,20,28,50,82,126)))]
assert len(g)==1525
for m in ['value','WS4','HFB-27','FRDM-2012','BSkG4']:
    k,a=g[m+'_K'].to_numpy(),g[m+'_A'].to_numpy()
    e=a+k/2; o=a-k/2
    cp=np.cov(k,a,ddof=0)[0,1]; c_identity=(e.var()-o.var())/2
    assert np.isclose(cp,c_identity,atol=1e-10)
    print(m,'even SD',e.std(),'odd SD',o.std(),'cov',cp,'half variance difference',c_identity,
          'Pearson',pearsonr(k,a).statistic,'Spearman',spearmanr(k,a).statistic)
    if m=='value': ee,oo=e.copy(),o.copy()
rng=np.random.default_rng(42)
null=[]
for _ in range(1000):
    op=rng.permutation(oo)
    null.append(spearmanr(ee-op,(ee+op)/2).statistic)
print('illustrative global parity-marginal shuffle mean/std/95%',np.mean(null),np.std(null),np.quantile(null,[.025,.975]))
ids=[np.flatnonzero(g.Z.to_numpy()==z) for z in g.Z.unique()]
null=[]
for _ in range(1000):
    op=oo.copy()
    for ix in ids: op[ix]=rng.permutation(oo[ix])
    null.append(spearmanr(ee-op,(ee+op)/2).statistic)
print('illustrative within-chain parity-marginal shuffle mean/std/95%',np.mean(null),np.std(null),np.quantile(null,[.025,.975]))
# 3. N=28 post-closure percentile boundary with large Monte Carlo sample
g=D[(D.axis=='n')&(D.filt=='Roes')&D.clean&D.N.between(31,34)]
a=g.groupby('Z').value.agg(['sum','count']).to_numpy();rng=np.random.default_rng(42)
ans=[]
for _ in range(10):
    ix=rng.integers(len(a),size=(100000,len(a)))
    v=a[ix].sum(axis=1);ans.append(v[:,0]/v[:,1])
v=np.concatenate(ans)
print('N28 1e6 resamples 95% percentile',np.quantile(v,[.025,.975]),'fraction <=0',np.mean(v<=0))
# 4. Exact same-position noise orthogonality does not imply lag independence.
k=kern(50,80,'n','K')
print('cross-lag kernel dot products')
for lag in range(-5,6):
    h=kern(50,80+lag,'n','Abar')
    print(lag,sum(w*h.get(p,0) for p,w in k.items()))
# 5. The abstract direction claim vs exported candidate sign columns.
s=pd.read_csv(P/'results/compare_2020_2026/screen.csv')
print('candidate direction audit')
print(s[s.candidate][['axis','filt','Z','N','z_sys','z_WS4','zmin_models']].to_string(index=False))
