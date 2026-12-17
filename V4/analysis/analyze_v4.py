"""Parity-resolved diagnostics. Python 3.12. Run from repository root:
python V4/analysis/analyze_v4.py
All input files remain unchanged under history/drive_originals_20261217.
"""
from pathlib import Path
import numpy as np, pandas as pd, scipy.stats as st
import json, math, hashlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
ROOT=Path(__file__).resolve().parents[2]
SRC=ROOT/'history/drive_originals_20261217/OES_v3_EN'
OUT=ROOT/'V4/results'; OUT.mkdir(exist_ok=True,parents=True)
F=ROOT/'V4/figures'
D=pd.read_csv(SRC/'results/ame2026/filters_long.csv')
C=pd.read_csv(SRC/'results/compare_2020_2026/filter_diff.csv')
S=pd.read_csv(SRC/'results/compare_2020_2026/screen.csv')
mods=['WS4','HFB-27','FRDM-2012','BSkG4']
rng=np.random.default_rng(20261217)
mass={}
for line in (SRC/'code/data/ame2026/mass_1.mas26').read_text(encoding='latin-1').splitlines():
    try:
        n,z,a=(int(line[i:j]) for i,j in [(4,9),(9,14),(14,19)])
        if z+n!=a: continue
        me,u=line[28:42].strip(),line[42:54].strip()
        m,e=float(me.replace('#','')),float(u.replace('#',''))
        assert (z,n) not in mass
        mass[z,n]=(m,e,'#' not in me+u)
    except ValueError: continue
assert len(mass)==3723 and sum(v[2] for v in mass.values())==2687
def shift(z,n,j,ax): return (z,n+j) if ax=='n' else (z+j,n)
def kernel(z,n,ax,f):
    s=(-1)**(n if ax=='n' else z)
    w={'D3':{-1:s/2,0:-s,1:s/2},'Roes':{-3:-s/2,-2:s,0:-s,1:s/2},'K':dict(zip(range(-3,3),[-.5,.5,1,-1,-.5,.5])), 'Abar':dict(zip(range(-3,3),np.array([-.25,.75,-.5,-.5,.75,-.25])*s)), 'G':dict(zip(range(-3,5),np.array([.25,-.75,.25,1.25,-1.25,-.25,.75,-.25])*s)), 'D4':{-2:-s/4,-1:3*s/4,0:-3*s/4,1:s/4}, 'D5':dict(zip(range(-2,3),-s/8*np.array([1,-4,6,-4,1]))),'d2n':{-2:1,0:-2,2:1}}
    if f in w: return {shift(z,n,j,ax):float(v) for j,v in w[f].items()}
    if f=='dVpn': return {(z,n):-.25,(z,n-2):.25,(z-2,n):.25,(z-2,n-2):-.25}
    perp='p' if ax=='n' else 'n'; base='D3' if f=='CD' else 'Roes'
    return {k:v*c for j,c in [(-1,-.5),(0,1),(1,-.5)] for k,v in kernel(*shift(z,n,j,perp),ax,base).items()}
def val(k):
    return sum(w*mass[p][0] for p,w in k.items()),math.sqrt(sum((w*mass[p][1])**2 for p,w in k.items())),sum(abs(w)*mass[p][1] for p,w in k.items())
models={}
for m,fn in zip(mods,['2014-WS4-RIPL4.dat','2013-HFB27-RIPL4.dat','2012-FRDM-RIPL4.dat','2025-BSkG4.txt']):
    t={}
    for l in (SRC/'code/data/raw'/fn).read_text(encoding='latin-1').splitlines():
        if l.startswith('#') or not l.strip():continue
        try:
            if m=='BSkG4':
                p=l.split(); z,n=int(p[0]),int(p[1]); v=float(p[3])*1000
            else:
                z,a=int(l[:4]),int(l[4:8]); n=a-z; v=float(l[33:43])*1000
            t[z,n]=v
        except ValueError:continue
    models[m]=t
# independent check of all seven non-R stencil types.
for r in D[D.filt!='R'].itertuples():
    k=kernel(r.Z,r.N,r.axis,r.filt); v,e,b=val(k)
    assert abs(r.value-v)<1e-6 and abs(r.sigma-e)<1e-6
    assert bool(r.measured)==all(mass[p][2] for p in k)
# Common support for each filter and all new filters.
rows=[]; cache={}
for ax in ['n','p']:
    for f in ['D3','D4','D5','d2n','dVpn','Roes','K','Abar','G','CD','C']:
        if ax=='p' and f=='dVpn':continue
        data=[]
        for z,n in mass:
            if z<8:continue
            k=kernel(z,n,ax,f)
            if all(p in mass and mass[p][2] and all(p in t for t in models.values()) for p in k):
                y,e,b=val(k);data.append((z,n,y,e,*[sum(w*t[p] for p,w in k.items()) for t in models.values()]))
        g=pd.DataFrame(data,columns=['Z','N','value','sigma',*mods]);cache[ax,f]=g
    all5=set.intersection(*[set(map(tuple,cache[ax,f][['Z','N']].to_numpy())) for f in ['Roes','K','Abar','G','C']])
    for f in ['D3','D4','D5','d2n','dVpn','Roes','K','Abar','G','CD','C']:
        if (ax,f) not in cache:continue
        g=cache[ax,f]
        for kind,h in [('per_filter',g),('common_new5',g[g[['Z','N']].apply(tuple,axis=1).isin(all5)])] if f in ['Roes','K','Abar','G','C'] else [('per_filter',g)]:
            y=h.value.to_numpy();base0=np.mean(y*y);basem=np.var(y); by=h.groupby([h.Z%2,h.N%2]).value.transform('mean');basep=np.mean((y-by)**2)
            for m in mods:
                r=y-h[m].to_numpy(); mse=np.mean(r*r)
                rows.append(dict(axis=ax,filter=f,mask=kind,model=m,n=len(y),mean_keV=y.mean(),sd_keV=y.std(),bias_keV=r.mean(),rmse_keV=np.sqrt(mse),medae_keV=np.median(np.abs(r)),skill_zero=1-mse/base0,skill_mean=1-mse/basem,skill_parity_mean=1-mse/basep))
scores=pd.DataFrame(rows);scores.to_csv(OUT/'model_scores.csv',index=False)
# New-information evaluation: descriptive temporal subset, not independent forecast.
rr=[]
for (ax,f),g in C[C.clean_new & C.new_info].dropna(subset=mods+['new']).groupby(['axis','filt']):
    y=g.new.to_numpy()
    for m in mods:
        r=y-g[m].to_numpy()
        rr.append(dict(axis=ax,filter=f,model=m,n=len(g),rmse_keV=np.sqrt(np.mean(r*r)),bias_keV=np.mean(r),skill_zero=1-np.mean(r*r)/np.mean(y*y),skill_mean=1-np.mean(r*r)/np.var(y)))
pd.DataFrame(rr).to_csv(OUT/'edition_new_scores.csv',index=False)
# parity identity and parity-preserving circular rotation at unique odd Roes level.
g=D[(D.axis=='n')&D.clean&D.filt.isin(['K','Abar'])]
g=g[g.filt=='K'][['Z','N','value',*mods]].merge(g[g.filt=='Abar'][['Z','N','value',*mods]],on=['Z','N'],suffixes=('_K','_A'))
g=g[(g.Z+g.N>=40)&g.N.map(lambda n:all(abs(n+.5-m)>3 for m in [2,8,20,28,50,82,126]))].reset_index(drop=True)
assert len(g)==1525
prac=[]
for m in ['value']+mods:
    k=g[m+'_K'].to_numpy(); a=g[m+'_A'].to_numpy();e=a+k/2;o=a-k/2
    cp=np.cov(k,a,ddof=0)[0,1]; ci=(e.var()-o.var())/2; assert np.isclose(cp,ci,atol=1e-9)
    prac.append(dict(dataset='AME2026' if m=='value' else m,n=len(g),even_sd_keV=e.std(),odd_sd_keV=o.std(),covariance_keV2=cp,identity_keV2=ci,pearson=st.pearsonr(k,a).statistic,spearman=st.spearmanr(k,a).statistic))
    if m=='value': ee=e.copy();oo=o.copy()
parity=pd.DataFrame(prac);parity.to_csv(OUT/'parity_variance.csv',index=False)
# each odd Roes contributes to one or two stored positions. Collapse before shifting.
g['odd_N']=np.where(g.N%2==1,g.N,g.N+1)
pairs=pd.DataFrame({'Z':g.Z,'odd_N':g.odd_N,'v':oo}); uniq=pairs.groupby(['Z','odd_N'],as_index=False).v.mean()
assert pairs.groupby(['Z','odd_N']).v.std().fillna(0).max()<2e-7
key={tuple(x):i for i,x in enumerate(uniq[['Z','odd_N']].to_numpy())}; idx=np.array([key[tuple(x)] for x in pairs[['Z','odd_N']].to_numpy()])
segments=[]
for z,j in uniq.groupby('Z'):
    for seg in np.split(j.index.to_numpy(),np.flatnonzero(np.diff(j.odd_N.to_numpy())!=2)+1):
        if len(seg)>1:segments.append(seg)
q=uniq.v.to_numpy();null=[]
for _ in range(2500):
    a=q.copy()
    for ix in segments:a[ix]=np.roll(q[ix],rng.integers(len(ix)))
    b=a[idx];null.append(st.spearmanr(ee-b,(ee+b)/2).statistic)
pd.DataFrame({'spearman':null}).to_csv(OUT/'parity_rotation_diagnostic.csv',index=False)
# 2D pn contrast parity strata.
pv=[]
for z,n,y in [(r.Z,r.N,r.value) for r in D[(D.axis=='n')&D.clean&(D.filt=='CD')].itertuples()]:
    q=kernel(z,n,'n','dVpn')
    if all(p in mass and mass[p][2] for p in q):pv.append((z,n,y,val(q)[0]))
pv=pd.DataFrame(pv,columns=['Z','N','CD_keV','Vpn_keV']);pv['CD_aligned_keV']=pv.CD_keV*(-1)**pv.Z
pv.to_csv(OUT/'pn_common.csv',index=False)
pr=[]
for (z,n),j in pv.groupby([pv.Z%2,pv.N%2]):
    pr.append(dict(Z_parity=z,N_parity=n,n=len(j),rho=st.spearmanr(j.CD_keV,j.Vpn_keV).statistic))
pr+=[dict(Z_parity='all',N_parity='all',n=len(pv),rho=st.spearmanr(pv.CD_keV,pv.Vpn_keV).statistic),dict(Z_parity='aligned',N_parity='all',n=len(pv),rho=st.spearmanr(pv.CD_aligned_keV,pv.Vpn_keV).statistic)]
pr=pd.DataFrame(pr);pr.to_csv(OUT/'pn_parity.csv',index=False)
assert len(pv)==1857 and abs(pr.iloc[-2].rho)<.01 and pr.iloc[-1].rho>.65
# Closure means, complete-window and equal-chain robustness; two-dimensional dependency not claimed solved.
cl=[];bas=[]
def resample(j,keys,B=30000):
    a=j.groupby(keys).value.agg(['sum','count']).to_numpy(); ix=rng.integers(len(a),size=(B,len(a)));v=a[ix].sum(axis=1);return v[:,0]/v[:,1]
for ax,ms in [('n',[28,50,82,126]),('p',[28,50,82])]:
    h=D[(D.axis==ax)&D.clean&(D.filt=='Roes')].copy()
    h['x']=h.N if ax=='n' else h.Z;h['chain']=h.Z if ax=='n' else h.N
    a=h[h.A>=40];b=a[~a.x.map(lambda x:any(m+3<=x<=m+6 for m in ms))]
    bas.append(dict(axis=ax,all_n=len(a),all_mean=a.value.mean(),rest_n=len(b),rest_mean=b.value.mean()))
    for m in ms:
        for lo,hi in [(3,6),(3,5),(3,8),(4,7)]:
            j=h[h.x.between(m+lo,m+hi)].copy();b0=resample(j,'chain')
            j['adjacent_pair']=j.chain//2;b1=resample(j,'adjacent_pair')
            group=j.groupby('chain');good=group.x.nunique();complete=j[j.chain.isin(good[good==hi-lo+1].index)]
            cl.append(dict(axis=ax,closure=m,lo=lo,hi=hi,n=len(j),chains=j.chain.nunique(),mean_keV=j.value.mean(),lo95=np.quantile(b0,.025),hi95=np.quantile(b0,.975),lo_bonf28=np.quantile(b0,.05/56),hi_bonf28=np.quantile(b0,1-.05/56),adjacent_lo95=np.quantile(b1,.025),adjacent_hi95=np.quantile(b1,.975),equal_chain_mean=group.value.mean().mean(),complete_n=len(complete),complete_chains=complete.chain.nunique(),complete_mean=complete.value.mean(),odd_mean=j[j.x%2==1].value.mean(),even_mean=j[j.x%2==0].value.mean()))
cl=pd.DataFrame(cl);cl.to_csv(OUT/'closure_windows.csv',index=False);pd.DataFrame(bas).to_csv(OUT/'chart_reference.csv',index=False)
# Sb/Bi with conservative arbitrary-covariance upper bound and same-kernel diagonal error.
qrows=[]
for z,m in [(51,82),(83,126)]:
    for n in range(m,m+7):
        for f in ['CD','C']:
            k=kernel(z,n,'n',f)
            if all(p in mass and mass[p][2] for p in k):
                y,e,b=val(k);qrows.append(dict(Z=z,N=n,d=n-m,filter=f,value_keV=y,sigma_diag_keV=e,sigma_max_keV=b,**{model:sum(w*t[p] for p,w in k.items()) if all(p in t for p in k) else np.nan for model,t in models.items()}))
qrows=pd.DataFrame(qrows);qrows.to_csv(OUT/'Sb_Bi_contrast.csv',index=False)
# candidates direction and old-2020 mass-driver contributions.
s=S[S.candidate].copy();s=s[~((s.filt=='CD')&(s.axis=='p')&(s.Z==39)&(s.N==41))].copy();s['same_sign_old_and_models']=np.sign(s.z_sys)==np.sign(s.z_WS4);s.to_csv(OUT/'candidates.csv',index=False)
old={}
for l in (SRC/'code/data/raw/2020_nubase_4.mas20.txt').read_text(encoding='latin-1').splitlines():
    if l.startswith('#') or len(l)<42 or l[7]!='0':continue
    try:
        a,z=int(l[:3]),int(l[4:7]);mm,ee=l[18:31].strip(),l[31:42].strip();old[z,a-z]=(float(mm.replace('#','')),float(ee.replace('#','')),'#' not in mm+ee)
    except ValueError:continue
drivers=[]
for r in s.itertuples():
    for (z,n),w in kernel(r.Z,r.N,r.axis,r.filt).items():
        v=mass[z,n];oldv=old.get((z,n),(np.nan,np.nan,False))
        drivers.append(dict(candidate_Z=r.Z,candidate_N=r.N,axis=r.axis,filter=r.filt,Z=z,N=n,weight=w,old_me_keV=oldv[0],new_me_keV=v[0],old_sigma_keV=oldv[1],new_sigma_keV=v[1],old_nonextrapolated=oldv[2],weighted_change_keV=w*(v[0]-oldv[0])))
pd.DataFrame(drivers).to_csv(OUT/'candidate_mass_drivers.csv',index=False)
# BSkG4 internal structure diagnostics: not experiment and not independent means.
struct={}
for l in (SRC/'code/data/raw/2025-BSkG4.txt').read_text(encoding='latin-1').splitlines():
    if not l or l.startswith('#'):continue
    try:
        a=l.split();struct[int(a[0]),int(a[1])]=(float(a[8]),1000*float(a[12]),1000*float(a[13]))
    except (ValueError,IndexError):continue
pro=[]
for r in g.itertuples():
    z,n=r.Z,r.N;cells=[(z,n+i) for i in [-2,-1,0,1]]
    if all(p in struct for p in cells):
        b2=[struct[p][0] for p in cells];p=[struct[p][1] for p in cells]
        pro.append(dict(Z=z,N=n,K_exp=r.value_K,A_exp=r.value_A,K_BSkG4=r.BSkG4_K,A_BSkG4=r.BSkG4_A,pair_gap_increment=(p[2]+p[3]-p[0]-p[1])/2,beta2_increment=(b2[2]+b2[3]-b2[0]-b2[1])/2))
pro=pd.DataFrame(pro);pro.to_csv(OUT/'BSkG4_internal_proxies.csv',index=False)
pro_stats={a:{b:float(st.spearmanr(pro[a],pro[b]).statistic) for b in ['pair_gap_increment','beta2_increment']} for a in ['K_exp','A_exp','K_BSkG4','A_BSkG4']}
summary=dict(mass_records=len(mass),nonextrapolated=sum(v[2] for v in mass.values()),checked_rows=len(D[D.filt!='R']),null_mean=float(np.mean(null)),null_interval=np.quantile(null,[.025,.975]).tolist(),null_note='Unique odd Roes circular rotation of contiguous odd-N segments; illustrative, not calibrated; repeated pairs reconstructed.',proxy_n=len(pro),proxy_rank=pro_stats)
(OUT/'summary.json').write_text(json.dumps(summary,indent=2))
# publication-ready EN / ZH plots, unchanged data and scales.
font='Noto Sans CJK SC' if any(f.name=='Noto Sans CJK SC' for f in font_manager.fontManager.ttflist) else 'Noto Sans CJK JP'
assert any(f.name==font for f in font_manager.fontManager.ttflist), 'Install a Noto CJK font'
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42,'ps.fonttype':42,'axes.unicode_minus':False,'figure.dpi':150})
def save(fig,name,lang):
    d=F/lang;d.mkdir(parents=True,exist_ok=True)
    for ext in ['png','pdf']:fig.savefig(d/f'{name}.{ext}',dpi=300,bbox_inches='tight')
    plt.close(fig)
for lang in ['EN','ZH']:
    zh=lang=='ZH';plt.rcParams['font.family']=font if zh else 'DejaVu Sans';plt.rcParams['pdf.fonttype']=3 if zh else 42
    fig,ax=plt.subplots(1,2,figsize=(10,3.8),layout='constrained')
    x=np.arange(len(parity));ax[0].bar(x-.17,parity.even_sd_keV,.34,color='#326B9B',label='偶数' if zh else 'Even');ax[0].bar(x+.17,parity.odd_sd_keV,.34,color='#CB8B37',label='奇数' if zh else 'Odd');ax[0].set_xticks(x,parity.dataset,rotation=20);ax[0].set_ylabel('标准差 (keV)' if zh else 'Standard deviation (keV)');ax[0].legend(frameon=False);ax[1].bar(x,parity.spearman,color=['#366E9D' if t>0 else '#AA4A44' for t in parity.spearman]);ax[1].axhline(0,color='k',lw=.8);ax[1].set_xticks(x,parity.dataset,rotation=20);ax[1].set_ylabel('Spearman 等级相关' if zh else 'Spearman rank correlation');save(fig,'01_parity_variance',lang)
    fig,ax=plt.subplots(1,2,figsize=(10,3.8),layout='constrained');ax[0].hist(null,bins=32,color='#5D85AA');ax[0].axvline(parity.iloc[0].spearman,color='#A93C3C',lw=2,label='真实值' if zh else 'Observed');ax[0].legend(frameon=False);ax[0].set_xlabel('Spearman 相关' if zh else 'Spearman correlation');ax[0].set_ylabel('次数' if zh else 'Rotations');labs=['偶偶','偶奇','奇偶','奇奇','合并','符号对齐'] if zh else ['ee','eo','oe','oo','pooled','aligned'];ax[1].bar(labs,pr.rho,color=['#326B9B' if x>=0 else '#AA4A44' for x in pr.rho]);ax[1].axhline(0,color='k',lw=.8);ax[1].set_ylim(-.9,.9);ax[1].set_ylabel('Spearman 相关' if zh else 'Spearman correlation');save(fig,'02_correlation_diagnostics',lang)
    fig,ax=plt.subplots(1,2,figsize=(10,4),layout='constrained');h=scores[(scores.axis=='n')&(scores['mask']=='per_filter')&(scores['filter'].isin(['D3','D5','d2n','dVpn']))]
    for i,model in enumerate(mods):
        v=h[h.model==model].set_index('filter').loc[['D3','D5','d2n','dVpn']];x=np.arange(4)+(i-1.5)*.19
        ax[0].bar(x,v.skill_zero,.19,label=model);ax[1].bar(x,v.skill_mean,.19,label=model)
    for a in ax:a.set_xticks(np.arange(4),['D3','D5','δ2n','δVpn']);a.axhline(0,color='k',lw=.7)
    ax[0].set_ylabel('零基准得分' if zh else 'Zero-reference skill');ax[1].set_ylabel('均值基准得分' if zh else 'Mean-reference skill');ax[0].legend(fontsize=8,frameon=False);save(fig,'03_model_skill',lang)
    h=cl[(cl.lo==3)&(cl.hi==6)]; fig,ax=plt.subplots(figsize=(8,4),layout='constrained');x=np.arange(len(h));ax.errorbar(x,h.mean_keV,yerr=[h.mean_keV-h.lo95,h.hi95-h.mean_keV],fmt='o',color='#326B9B',capsize=3,label='链重采样 95%' if zh else 'Chain resampling 95%');ax.scatter(x,h.complete_mean,marker='D',color='#CB8B37',label='完整窗口' if zh else 'Complete windows');ax.axhline(0,color='k',lw=.8);ax.set_xticks(x,[f'{a.upper()}={m}' for a,m in zip(h.axis,h.closure)]);ax.set_ylabel('平均 OES 增量 (keV)' if zh else 'Mean OES increment (keV)');ax.legend(frameon=False);save(fig,'04_post_closure',lang)
    fig,ax=plt.subplots(2,2,figsize=(10,7),layout='constrained')
    styles=['--',':','-.',(0,(4,2,1,2))]
    colors=['#2676A5','#BC6625','#557D42','#97719C']
    for i,(z,lab) in enumerate([(51,'Sb'),(83,'Bi')]):
        for j,f in enumerate(['CD','C']):
            a=ax[i,j];h=qrows[(qrows.Z==z)&(qrows['filter']==f)]
            a.errorbar(h.d,h.value_keV,yerr=h.sigma_max_keV,fmt='none',color='black',alpha=.25,capsize=2)
            a.errorbar(h.d,h.value_keV,yerr=h.sigma_diag_keV,fmt='o-',color='black',capsize=3,label='实验' if zh else 'AME2026',zorder=5)
            for m,style,col in zip(mods,styles,colors):a.plot(h.d,h[m],ls=style,color=col,label=m,lw=1.2)
            a.axhline(0,color='k',lw=.6);a.set_title(lab+' — '+('$C_\\Delta$' if f=='CD' else '$C$'));a.set_xlabel('距闭壳层中子数' if zh else 'Neutrons beyond closure');a.set_ylabel('keV')
    ax[0,0].legend(frameon=False,fontsize=7,ncol=2);save(fig,'05_Sb_Bi',lang)
    fig,ax=plt.subplots(1,2,figsize=(11,4),layout='constrained')
    for a,direction in zip(ax,['n','p']):
        h=scores[(scores.axis==direction)&(scores['mask']=='common_new5')]
        for i,m in enumerate(mods):
            v=h[h.model==m].set_index('filter').loc[['K','Roes','Abar','G','C']];a.bar(np.arange(5)+(i-1.5)*.19,v.skill_mean,.19,label=m)
        a.set_xticks(np.arange(5),['K','R','Ā','G','C']);a.axhline(0,color='k',lw=.8);a.set_ylabel('均值基准得分' if zh else 'Mean-reference skill');a.set_title(('中子' if direction=='n' else '质子') if zh else ('Neutrons' if direction=='n' else 'Protons'))
    ax[0].legend(frameon=False,ncol=2,fontsize=8);save(fig,'06_common_support',lang)
print(json.dumps(summary,indent=2));print('V4 checks PASS; results and bilingual figures generated')
