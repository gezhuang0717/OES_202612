"""Run from UQ, next to LD2026 and V45. Never change the published inputs."""
import os,sys,shutil,tempfile
from pathlib import Path
import numpy as np,pandas as pd
root=Path.cwd(); out=root/'data';out.mkdir(exist_ok=True)
ld=root.parent/'LD2026';v=root.parent/'V45'
tmp=tempfile.TemporaryDirectory();os.chdir(tmp.name);shutil.copytree(ld/'input','input')
sys.path[:0]=[str(ld),str(v)]
import basis as b
rng=np.random.default_rng(20261218)
other=np.random.default_rng(569)
def save(d,f):d.to_csv(out/(f+'.csv'),index=False,float_format='%.11g')
def err(y,groups):
    # Bootstrap the composition of a fixed set of residuals, keeping entire chains.
    _,g=np.unique(groups,return_inverse=True);n=max(g)+1
    if n<2:return np.nan
    w=other.multinomial(n,np.ones(n)/n,size=1000)
    return np.sqrt((w@np.bincount(g,y*y))/(w@np.bincount(g))).std(ddof=1)
dsets={**b.D,'common20':b.old.loc[b.common],'common26':b.new.loc[b.common]}
co=pd.read_csv(ld/'results/coefficients.csv');pred=[];cov={};scores=pd.read_csv(ld/'results/scores.csv')
for i,r in co.iterrows():
    m=r.model;s=r.source;d=dsets[s];lab='LD5' if m=='Fixed' else m
    x,names=b.design(d,lab,r.p);y=d.B.to_numpy();a=b.solve(x,y);e=x@a-y
    assert np.isclose(b.rms(e),r.rms)
    z=d.index.get_level_values(0).to_numpy();groups=[np.where(z==j)[0] for j in np.unique(z)]
    gen=rng if s in ['AM20','AM26'] and m in ['Fixed','LD5','Curvature'] else other
    boot=[]
    for _ in range(1000):
        ix=np.concatenate([groups[j] for j in gen.integers(len(groups),size=len(groups))])
        boot.append(b.solve(x[ix],y[ix]))
    C=np.cov(np.array(boot).T);cov[m,s]=C
    f=ld/f'results/cov_{m}_{s}.csv'
    if f.exists():np.testing.assert_allclose(C,pd.read_csv(f,index_col=0),atol=1e-7,rtol=1e-6)
    for k,u in zip(names,np.sqrt(C.diagonal())):co.loc[i,k+'_SE']=u
    co.loc[i,'rms_SE']=err(e,z)
    co.loc[i,'p_status']='fixed' if m=='Fixed' else 'CV-selected'
    for sample,t in [('fit',d)]+([('front',b.front)] if s=='AM20' else []):
        X=b.design(t,lab,r.p)[0];res=X@a-t.B.values
        j=t.reset_index();j['source']=s;j['model']=m;j['sample']=sample;j['Bfit']=X@a;j['resid']=res
        j['Bfit_SE_MeV']=np.sqrt(np.sum((X@C)*X,axis=1))
        ref=b.raw['AM26' if sample=='front' else s.replace('common','AM')]
        j['B_diag_MeV']=np.sqrt(j.u_keV**2+(j.Z*ref.loc[(1,0),'u_keV'])**2+(j.N*ref.loc[(0,1),'u_keV'])**2)/1000
        pred.append(j)
        if sample=='front':
            scores.loc[scores.model==m,'front_rms_SE']=err(res,j.Z)
            g=j.groupby('Z').resid.agg(['size',lambda x:x.abs().sum()]).values
            w=other.multinomial(len(g),np.ones(len(g))/len(g),size=1000)@g
            scores.loc[scores.model==m,'front_MAE_SE']=(w[:,1]/w[:,0]).std(ddof=1)
save(co,'coefficients');save(pd.concat(pred),'predictions')
# Delete one validation block from scoring, keeping training folds fixed.
trace=pd.read_csv(ld/'results/iterations.csv')
sizes=np.array([b.old.index.get_level_values(0).isin(f).sum() for f in np.array_split(np.unique(b.old.index.get_level_values(0)),10)])
for i,r in scores.iterrows():
    t=trace[trace.model==('LD5' if r.model=='Fixed' else r.model)]
    if r.model=='Fixed':t=t[t.p==.5]
    loss=t.iloc[:,3:].values**2*sizes
    cv=np.sqrt((loss.sum(1)[:,None]-loss)/(sizes.sum()-sizes))
    p=t.p.values[cv.argmin(0)]
    scores.loc[i,['p_min','p_max','CV_min','CV_max']]=[p.min(),p.max(),cv.min(0).min(),cv.min(0).max()]
save(scores,'scores')
# Build signed filter design vectors using the published kernels.
ops=(v/'compare.py').read_text().split('rows=[]')[0]
ns={'__file__':str(v/'compare.py')};exec(ops,ns)
df=pd.read_csv(v/'data/filters.csv');summary=pd.read_csv(v/'data/summary.csv')
for m,tag in [('Fixed','LD5'),('Curvature','LD9')]:
    r=co.query("source=='AM26' and model==@m").iloc[0];x,_=b.design(b.new,'LD5' if m=='Fixed' else m,r.p)
    A=dict(zip(b.new.index,x));C=cov[m,'AM26'];se=[]
    for row in df.itertuples(index=False,name=None):
        axis,f,z,n=row[:4]
        if np.isnan(row[5]):se.append(np.nan);continue
        K=dict(ns['operators'](z,n,axis))[f]
        h=-1000*sum(w*A[z+i,n+j] for (i,j),w in K.items() if w)
        se.append(np.sqrt(max(0,h@C@h)))
    df[tag+'_fit_SE']=se
    assert df[tag].isna().equals(df[tag+'_fit_SE'].isna())
for i,r in summary.iterrows():
    g=df[(df.axis==r.axis)&(df['filter']==r['filter'])].dropna(subset=['LD5'])
    for prefix,h in [('rms',g),('matched',g.dropna(subset=['full']))]:
        for a in ['5','9']:
            e=(h['LD'+a]-h.measured).values
            assert np.isclose(b.rms(e),r[prefix+a])
            summary.loc[i,prefix+a+'_SE']=err(e,h.Z if r.axis=='n' else h.N)
save(df,'filters');save(summary,'summary')
sn=pd.read_csv(v/'data/Sn132.csv');C=cov['Curvature','AM26'];h=sn.basis.to_numpy()
sn['a9_SE']=np.sqrt(C.diagonal());sn['term_SE_MeV']=abs(h)*sn.a9_SE
save(sn,'Sn132')
print('Sn132',h@sn.a9,np.sqrt(h@C@h))
print(scores.to_string(index=False));print(co.query("model in ['Fixed','Curvature']")[['source','model','rms','rms_SE']])
print(df.count().tail(),summary.isna().sum().sum())
