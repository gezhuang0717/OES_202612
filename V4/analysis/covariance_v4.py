"""Official AME2026 covariance propagation on archived mass stencils.
Any missing pair is NOT zero-filled. Code uses same kernel as analysis without importing/run.
"""
from pathlib import Path
import math, zipfile, re, json
import pandas as pd, numpy as np
ROOT=Path(__file__).resolve().parents[2]; V=ROOT/'V4'; SRC=ROOT/'history/drive_originals_20261217/OES_v3_EN'
# Load declared functions and mass dictionary from analysis without repeating figures or analyses.
code=(V/'analysis/analyze_v4.py').read_text()
exec(code[code.index('mass={}'):code.index('models={}')].replace("SRC/'code/data/ame2026/mass_1.mas26'","SRC/'code/data/ame2026/mass_1.mas26'"))
D=pd.read_csv(SRC/'results/ame2026/filters_long.csv')
def ident(p): z,n=p;return (z+n)*10000+10*z
# AME covariance units nano-u squared; 1 nano-u * c^2 = 0.000931494 keV.
conv=(931494.10242e-9)**2
diags={};cov={}
with zipfile.ZipFile(V/'source_verification/AME2026_covariance.zip') as z:
    with z.open(z.namelist()[0]) as f:
        for l in f:
            p=l.split()
            if len(p)!=3:continue
            try:a,b=int(p[0]),int(p[1]);v=float(p[2])*conv
            except ValueError:continue
            if a==b:diags[a]=v
            cov[min(a,b),max(a,b)]=v
print('Covariance rows:',len(cov),'diagonals:',len(diags))
ratios=[]
for p,(_,e,measured) in mass.items():
    i=ident(p)
    if measured and i in diags and e>0:ratios.append((p,e,math.sqrt(diags[i]),math.sqrt(diags[i])/e))
print('Matched nonextrapolated diagonals:',len(ratios),'ratio quantiles',np.quantile([r[-1] for r in ratios],[0,.01,.5,.99,1]))
pd.DataFrame([(p[0],p[1],e,d,r) for p,e,d,r in ratios],columns=['Z','N','table_sigma_keV','cov_sigma_keV','ratio']).to_csv(V/'results/covariance_diagonal_check.csv',index=False)
# Full covariance available only for stencils whose every pair is present and diagonals compatible.
def propagate(k):
    ids=[ident(p) for p in k];w=np.array(list(k.values()))
    missing=sum((min(a,b),max(a,b)) not in cov for a in ids for b in ids)
    if missing:return np.nan,missing,'missing_pair'
    M=np.array([[cov[min(a,b),max(a,b)] for b in ids] for a in ids])
    # Reference table uncertainty can differ through rounding, matching to 2% or 0.001 keV absolute.
    e=np.array([mass[p][1] for p in k])
    if not np.allclose(np.sqrt(M.diagonal()),e,rtol=.02,atol=.001):return np.nan,0,'diagonal_mismatch'
    if np.linalg.eigvalsh(M).min() < -max(np.max(M.diagonal()),1)*1e-6:return np.nan,0,'non_psd'
    return math.sqrt(max(w@M@w,0.)),0,'full'
rows=[]
for r in D[(D.filt!='R')&D.measured].itertuples():
    k=kernel(r.Z,r.N,r.axis,r.filt);s,missing,flag=propagate(k)
    rows.append((r.axis,r.filt,r.Z,r.N,r.sigma,s,missing,flag))
o=pd.DataFrame(rows,columns=['axis','filter','Z','N','sigma_diag_keV','sigma_cov_keV','missing_matrix_entries','status'])
o.to_csv(V/'results/covariance_propagated.csv',index=False)
g=o.groupby(['axis','filter','status']).size().reset_index(name='n');g.to_csv(V/'results/covariance_coverage.csv',index=False)
sb=pd.read_csv(V/'results/Sb_Bi_contrast.csv')
for i,r in sb.iterrows():
    s,missing,flag=propagate(kernel(int(r.Z),int(r.N),'n',r['filter']));sb.loc[i,'sigma_cov_keV']=s;sb.loc[i,'covariance_status']=flag
sb.to_csv(V/'results/Sb_Bi_covariance.csv',index=False)
print(g.to_string(index=False));print(sb[['Z','N','filter','value_keV','sigma_diag_keV','sigma_cov_keV','covariance_status']].to_string(index=False))
