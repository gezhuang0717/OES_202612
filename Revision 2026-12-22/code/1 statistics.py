"""Recompute every number changed in the 22 December 2026 revision.
Inputs (all inside this repository): UQ/data/filters.csv, Literature/axes/v5_parity_pairs.csv,
Literature/axes/v5_skill_values.csv, LD2026/input/mass_1.mas26 and .mas20, and
inputs/spin_test.csv + inputs/pair_noise.csv (copied from the analysis archive).
Run:  python "1 statistics.py"      Output: ../results/*.csv and numbers.json"""
import json,math
from pathlib import Path
import numpy as np,pandas as pd
from scipy import stats
H=Path(__file__).resolve().parent;R=H.parents[1];OUT=H.parent/'results';OUT.mkdir(exist_ok=True)
rng=np.random.default_rng(20261222);J={}
F=pd.read_csv(R/'UQ/data/filters.csv')
c=pd.read_csv(R/'Literature/axes/v5_parity_pairs.csv').merge(pd.read_csv(H.parent/'inputs/pair_noise.csv')[['Z','N','nvE','nvO','ncv','smax']],on=['Z','N'])
M=['WS4','HFB-27','FRDM-2012','BSkG4'];CUT=4
mad=lambda x:np.median(abs(x-np.median(x)))
sgnroot=lambda d:np.sign(d)*abs(d)**.5
def groups(q,block=1):
    z=np.array(sorted(q.Z.unique()));ix={k:np.where(q.Z.values==k)[0] for k in z}
    return [np.concatenate([ix[k] for k in z[i:i+block]]) for i in range(0,len(z),block)] if block>1 else [ix[k] for k in z]
def boot(q,f,n=5000,block=1):
    g=groups(q,block);return np.array([f(q.iloc[np.concatenate([g[i] for i in rng.integers(len(g),size=len(g))])]) for _ in range(n)])
ci=lambda b:[float(x) for x in np.nanpercentile(b,[2.5,97.5],axis=0)]
def ratio(q,m=''): return q['O'+m].std(ddof=1)/q['E'+m].std(ddof=1)
def table(q,m):
    E,O=q['E'+m],q['O'+m];sE,sO=E.std(ddof=1),O.std(ddof=1);D=2/3*(sO**2-sE**2);cv=np.cov(E,O)[0,1]
    K,A=E-O,(E+O)/2
    def f(p):
        a,b=p['E'+m].values,p['O'+m].values;va,vb=a.var(ddof=1),b.var(ddof=1);d=2/3*(vb-va)
        return [(vb/va)**.5,sgnroot(d),np.corrcoef(a-b,(a+b)/2)[0,1]]
    b=boot(q,f,3000)
    return dict(sE=sE,sO=sO,ratio=sO/sE,ratio_ci=ci(b[:,0]),mad=mad(O)/mad(E),cov=cv,corr=cv/sE/sO,rhoP=np.corrcoef(K,A)[0,1],rhoP_calc=(sE**2-sO**2)/((sE**2+sO**2)**2-4*cv**2)**.5,rhoP_ci=ci(b[:,2]),rhoS=stats.spearmanr(K,A)[0],D=D,Q=sgnroot(D),Q_ci=ci(b[:,1]))
RR=F[(F['filter']=='Roes')&(F.axis=='n')].set_index(['Z','N']).measured.to_dict()
def lag(q,m,h):
    v={(z,n+(h if n%2==0 else 1-h) ):x for z,n,x in zip(q.Z,q.N,q[('E' if h==0 else 'O')+m])}
    a=[(z,v[z,n],v[z,n+2]) for z,n in v if (z,n+2) in v];d=pd.DataFrame(a,columns=['Z','x','y'])
    r=np.corrcoef(d.x,d.y)[0,1];return dict(n=len(d),r=r,ci=ci(boot(d,lambda p:np.corrcoef(p.x,p.y)[0,1],3000)))
def full(q,tag):
    o={'n':len(q),'chains':int(q.Z.nunique()),'tables':{m or 'AME2026':table(q,('_'+m) if m else '') for m in ['']+M}}
    o['block2']=ci(boot(q,ratio,3000,2))
    o['lag']={(m or 'AME2026'):{h:lag(q,('_'+m) if m else '',k) for k,h in ((0,'even'),(1,'odd'))} for m in ['']+M}
    S=set(zip(q.Z,q.N));o['overlap']=sum((z,n+1) in S for z,n in S)
    U=S|{(z,n+1) for z,n in S};o['unique']=len(U)
    e=lambda h,k=U:np.array([RR[x] for x in k if x[1]%2==h])
    o['unique_ratio']=e(1).std(ddof=1)/e(0).std(ddof=1)
    o['start']={h:ratio(q[q.N%2==k]) for k,h in ((0,'even'),(1,'odd'))}
    v=np.array([[[len(x),x.sum(),(x*x).sum()] for x in (e(0,[u for u in U if u[0]==z]),e(1,[u for u in U if u[0]==z]))] for z in sorted({u[0] for u in U})],float)
    sd=lambda t:np.sqrt((t[...,2]-t[...,1]**2/t[...,0])/(t[...,0]-1))
    w=sd(v[v[:,:,0].min(1)>=4]);k=int((w[:,1]>w[:,0]).sum());o['sign']=dict(chains=len(w),larger=k,p=sum(math.comb(len(w),i) for i in range(k,len(w)+1))/2**len(w))
    obs=np.divide(*sd(v.sum(0))[::-1]);hit=0
    for _ in range(100):
        a=rng.integers(2,size=(1000,len(v)))@(v[:,1]-v[:,0]).reshape(len(v),-1);a=a.reshape(1000,3)+v[:,0].sum(0)
        hit+=int((sd(v.sum((0,1))-a)/sd(a)>=obs).sum())
    o['perm']=dict(hits=hit,p=(hit+1)/100001)
    o['cuts']=[dict(cut=t,n=len(p),ratio=ratio(p),ci=ci(boot(p,ratio,3000))) for t in (5,10,20,50,100,None) for p in [q if t is None else q[q.smax<=t]]]
    vE,vO,cn=q.nvE.mean(),q.nvO.mean(),q.ncv.mean();a=o['tables']['AME2026']
    nE,nO=a['sE']**2-vE,a['sO']**2-vO;o['noise']=dict(vE=vE,vO=vO,ratio=(nO/nE)**.5,Q=(2/3*(nO-nE))**.5)
    D=1.5*a['D'];Dn=nO-nE;o['ar1']={str(r):[(D/(1.5-2*r+.5*r*r))**.5,(Dn/(1.5-2*r+.5*r*r))**.5] for r in (-.3,0,.3,.5,.7)}
    def trim(x):lo,hi=np.percentile(x,[2.5,97.5]);return x[(x>=lo)&(x<=hi)].std(ddof=1)
    o['Zpar']={}
    for k,h in ((0,'even'),(1,'odd')):
        p=q[q.Z%2==k];o['Zpar'][h]=dict(n=len(p),ratio=ratio(p),ci=ci(boot(p,ratio,3000)),mad=mad(p.O)/mad(p.E),trim=trim(p.O)/trim(p.E))
    J[tag]=o
full(c[c.N-c.Z>=CUT],'cut');full(c,'all')
J['ratio_vs_cut']=[dict(cut=k,n=len(p),ratio=ratio(p),ci=ci(boot(p,ratio,2000))) for k in range(-1,13) for p in [c[c.N-c.Z>=k]]]
s=pd.read_csv(H.parent/'inputs/spin_test.csv');s=s[s.q.isin(['firm','tent'])]
def spin(d):
    a,b=d[d.changed].R,d[~d.changed].R
    return a.std(ddof=1)/b.std(ddof=1)
J['spin']={}
for tag,q in (('all',s),('cut',s[s.N-s.Z>=CUT])):
    for z in ('even','odd'):
        p=q[q.zpar==z];obs=spin(p);lab=p.changed.values;x=p.R.values;hits=0
        for _ in range(4000):
            l=rng.permutation(lab);hits+=x[l].std(ddof=1)/x[~l].std(ddof=1)>=obs
        J['spin'][tag+'_'+z]=dict(n=[int(p.changed.sum()),int((~p.changed).sum())],ratio=obs,ci=ci(boot(p,spin,3000)),p=(hits+1)/4001)
# ---- closures: Student t on independent chain means -------------------------------------------------
Rr=F[(F['filter']=='Roes')&(F.Z>=8)&(F.N>0)];D3=F[F['filter']=='D3'];rows=[];val=[];one=[]
def tint(v,a):h=stats.t.ppf(1-a/2,len(v)-1)*v.std(ddof=1)/len(v)**.5;return [v.mean()-h,v.mean()+h]
def flip(v):
    n=len(v);x=v.values;s=((np.arange(2**n)[:,None]>>np.arange(n))&1)*2-1;return float(np.mean(abs(s@x)>=abs(x.sum())-1e-9))
for ax,Ms in (('n',(28,50,82,126)),('p',(28,50,82))):
    x,y=('N','Z') if ax=='n' else ('Z','N');t=Rr[Rr.axis==ax].pivot(index=y,columns=x,values='measured');d=D3[D3.axis==ax].pivot(index=y,columns=x,values='measured')
    for m in Ms:
        up=t[range(m+3,m+7)].dropna().mean(axis=1)
        for name,i in (('original',-5),('mirrored',-4)):
            lo=t[range(m+i,m+i+4)].dropna().mean(axis=1);v=(up-lo).dropna();n=len(v);o=dict(axis=ax,M=m,window=name,n=n,mean=v.mean(),chains=' '.join(map(str,v.index)),min=v.min(),max=v.max())
            if n>=4:o.update(zip(['t95_lo','t95_hi'],tint(v,.05)));o.update(zip(['sim_lo','sim_hi'],tint(v,.05/7)));o['signflip_p']=flip(v)
            rows.append(o)
            if name=='mirrored':
                q=d.loc[v.index];g=lambda *k:q[[m+a for a in k]].mean(axis=1).mean()
                w=dict(axis=ax,M=m,n=n,outer_below=g(-6,-5),inner_below=g(-2,-1),inner_above=g(1,2),outer_above=g(5,6));w['outer_minus_inner']=(w['outer_below']+w['outer_above']-w['inner_below']-w['inner_above'])/2
                w['fall_below']=(w['outer_below']-w['inner_below'])/2;w['rise_above']=(w['outer_above']-w['inner_above'])/2;w['step']=w['inner_above']-w['inner_below']
                assert abs(w['outer_minus_inner']-v.mean())<1e-6;val.append(w)
        for side,k in (('below',range(m-5,m-1)),('above',range(m+3,m+7))):
            v=t[k].dropna().mean(axis=1);one.append(dict(axis=ax,M=m,side=side,n=len(v),mean=v.mean(),**dict(zip(['t95_lo','t95_hi'],tint(v,.05))),**dict(zip(['sim_lo','sim_hi'],tint(v,.05/14))),signflip_p=flip(v)))
for n,x in (('matched closures',rows),('valley levels',val),('single windows',one)):pd.DataFrame(x).to_csv(OUT/(n+'.csv'),index=False,float_format='%.4f')
T=F[F['filter']=='End'].copy();T['M']=T.N
g=[]
for m,q in T.groupby('M'):
    v=q.set_index('Z').measured
    for lab,p in (('all',v),('even Z',v[v.index%2==0]),('odd Z',v[v.index%2==1])):g.append(dict(M=m,Z=lab,n=len(p),mean=p.mean(),sd=p.std(ddof=1),t95_lo=tint(p,.05)[0],t95_hi=tint(p,.05)[1],min=p.min(),max=p.max()))
pd.DataFrame(g).to_csv(OUT/'cross shell steps.csv',index=False,float_format='%.3f')
# ---- liquid drop against a constant prediction ------------------------------------------------------
ld=[]
for f in ('D3','Roes','K','Abar','G','CD','gap','Vpn'):
    q=F[(F['filter']==f)&(F.axis==('pn' if f=='Vpn' else 'n'))].dropna(subset=['LD5','LD9']);x=q.measured
    ld.append(dict(filter=f,n=len(q),sd=x.std(ddof=0),**{k:v for m in('LD5','LD9') for k,v in ((m+'_rms',((q[m]-x)**2).mean()**.5),(m+'_S',1-((q[m]-x)**2).mean()/x.var(ddof=0)),(m+'_amp',(q[m]**2).mean()**.5))}))
pd.DataFrame(ld).to_csv(OUT/'liquid drop scores.csv',index=False,float_format='%.4f')
# ---- 80Y contrast: contributions of each mass -------------------------------------------------------
def masses(p):
    o={}
    for l in p.read_text(errors='replace').splitlines()[36:]:
        try:o[int(l[9:14]),int(l[4:9])]=(float(l[28:42].replace('#','.')),float(l[42:54].replace('#','.')),'#' in l[28:54])
        except ValueError:pass
    return o
a,b=masses(R/'LD2026/input/mass_1.mas26'),masses(R/'LD2026/input/mass_1.mas20');y=[]
for dz in(-1,0,1):
    for dn in(-1,0,1):
        w=(1 if dz else -2)*(1 if dn else -2)/4;k=(39+dz,41+dn);y.append(dict(Z=k[0],N=k[1],weight=w,ME2026=a[k][0],u2026=a[k][1],ME2020=b[k][0],u2020=b[k][1],extrapolated2020=b[k][2],shift=w*(a[k][0]-b[k][0]),var2020=(w*b[k][1])**2))
y=pd.DataFrame(y);y.to_csv(OUT/'80Y contributions.csv',index=False);J['Y80']=dict(C=float((y.weight*y.ME2026).sum()),u=float(((y.weight*y.u2026)**2).sum()**.5),shift=float(y['shift'].sum()),var_Zr=float(y[(y.Z==40)&(y.N==40)].var2020.iloc[0]/y.var2020.sum()))
q=c.copy();q['A']=q.Z+q.N;q['abs_max']=q[['E','O']].abs().max(axis=1);q['N_minus_Z']=q.N-q.Z;q.nlargest(20,'abs_max')[['Z','N','N_minus_Z','E','O']].to_csv(OUT/'largest increments.csv',index=False)
J['largest20_within4']=int((q.nlargest(20,'abs_max').N_minus_Z<4).sum())
(OUT/'numbers.json').write_text(json.dumps(J,indent=1,default=float))
