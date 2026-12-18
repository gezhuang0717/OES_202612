from basis import *
# Lock model selection to 2020.
folds=np.array_split(np.unique(old.index.get_level_values(0)),10)
masks=[old.index.get_level_values(0).isin(f) for f in folds]
trace=[]
def cv(p,m):
    x,_=design(old,m,p);y=old.B.values;e=np.zeros(len(y))
    for mask in masks:e[mask]=x[mask]@solve(x[~mask],y[~mask])-y[mask]
    trace.append(dict(model=m,p=p,CV=rms(e),**{'fold%d'%j:rms(e[t]) for j,t in enumerate(masks)}))
    return rms(e)
settings={}
for m in models:
    for p in np.linspace(0,1,21):cv(p,m)
    opt=minimize_scalar(cv,args=(m,),method='bounded',bounds=(0,1),options={'xatol':1e-7})
    best=min((r for r in trace if r['model']==m),key=lambda r:r['CV'])
    settings[m]=best['p'],best['CV']
settings['Fixed']=.5,cv(.5,'LD5')
win=min(settings,key=lambda m:settings[m][1])
save(trace,'iterations')
print('WIN',win,settings)
fits=[];scores=[];preds=[];stats=[];rng=np.random.default_rng(20261218)
for label,(p,score) in settings.items():
    m='LD5' if label=='Fixed' else label
    for src,d in {**D,'common20':old.loc[common],'common26':new.loc[common]}.items():
        x,names=design(d,m,p);y=d.B.values;b=solve(x,y);e=x@b-y
        assert np.allclose(b,np.linalg.pinv(x)@y,rtol=1e-7,atol=1e-8)
        fits.append(dict(model=label,source=src,p=p,count=len(d),rms=rms(e),MAE=np.mean(abs(e)),bias=e.mean(),condition=np.linalg.cond(x/np.linalg.norm(x,axis=0)),**dict(zip(names,b))))
        if src=='AM20':
            t=predict(front,m,p,b)
            scores.append(dict(model=label,p=p,CV=score,front_rms=rms(t),front_MAE=np.mean(abs(t)),n=len(t)))
        if src in ['AM20','AM26']:
            for target,ds in [('fit',d),('front',front)] if src=='AM20' else [('fit',d)]:
                tmp=ds.reset_index();tmp['model']=label;tmp['source']=src;tmp['sample']=target
                tmp['Bfit']=design(ds,m,p)[0]@b;tmp['resid']=tmp.Bfit-tmp.B
                preds.append(tmp)
        if src in ['AM20','AM26'] and label in {'Fixed',win,'LD5'}:
            # Resample complete chains. Pairing exponent held at its 2020 CV value.
            z=d.index.get_level_values(0).values;groups=[np.where(z==j)[0] for j in np.unique(z)]
            boot=[]
            for _ in range(1000):
                ix=np.concatenate([groups[j] for j in rng.integers(len(groups),size=len(groups))])
                boot.append(solve(x[ix],y[ix]))
            for name,val,se,(lo,hi) in zip(names,b,np.std(boot,axis=0,ddof=1),np.percentile(boot,[2.5,97.5],axis=0).T):
                stats.append(dict(model=label,source=src,term=name,value=val,SE=se,low=lo,high=hi))
            pd.DataFrame(np.cov(np.array(boot).T),index=names,columns=names).to_csv(out/f'cov_{label}_{src}.csv')
save(stats,'uncertainties');save(fits,'coefficients');save(scores,'scores')
pred=pd.concat(preds);save(pred,'predictions')
print(pd.DataFrame(scores));print(pd.read_csv(out/'counts.csv'))
# Local filter validation: evaluate residual operators on common, complete stencils.
rows=[]
for (m,s),g in pred.query("sample=='fit'").groupby(['model','source']):
    t=g.set_index(['Z','N']).resid.to_dict()
    for f,w in {'D3':{-1:.5,0:-1,1:.5},'R':{-3:-.5,-2:1,0:-1,1:.5},'S2n':{0:1,-2:-1},'gap':{-2:-1,0:2,2:-1}}.items():
        for par in [0,1]:
            v=[sum(c*t[z,n+j] for j,c in w.items()) for z,n in t if n%2==par and all((z,n+j) in t for j in w)]
            rows.append(dict(model=m,source=s,filter=f,parity=par,n=len(v),rms_keV=1000*rms(np.array(v))))
save(rows,'local')
plt.rcParams.update({'font.size':10,'axes.spines.right':False,'axes.spines.top':False,'axes.titlelocation':'left','axes.titleweight':'bold','figure.facecolor':'white','axes.labelcolor':'#13344a'})
def export(fig,name):
    for ext in ['png','pdf']:fig.savefig('figures/'+name+'.'+ext,dpi=210,bbox_inches='tight')
    plt.close(fig)
fig,ax=plt.subplots(1,2,figsize=(10,4),layout='constrained')
for m,c in zip(models,['#123b59','#b95518','#009580','#77479a','#e09d1b','#bc386b']):
    u=pd.DataFrame(trace).query('model==@m').iloc[:21]
    ax[0].plot(u.p,u.CV,label=m,c=c,lw=2)
ax[0].set(xlabel='Pairing exponent p',ylabel='Blocked RMS (MeV)',title='A    Hold out proton-number ranges');ax[0].legend(fontsize=8,ncol=2)
u=pd.DataFrame(scores).sort_values('CV')
for j,(k,c,t) in enumerate([('CV','#123b59','2020 blocks'),('front_rms','#cf612d','New coverage')]):
    ax[1].barh(np.arange(len(u))+.36*j,u[k],height=.34,color=c,label=t)
ax[1].set_yticks(np.arange(len(u))+.18,u.model);ax[1].set(xlabel='RMS (MeV)',title='B    Frozen 2020 coefficients');ax[1].legend(fontsize=8,loc='lower right')
export(fig,'selection')
g=pred.query("source=='AM26' and model==@win")
fig,ax=plt.subplots(figsize=(9,4),layout='constrained')
a=ax.scatter(g.N,g.Z,c=g.resid,cmap='RdBu_r',vmin=-8,vmax=8,s=9,marker='s',linewidth=0)
for k in [20,28,50,82,126]:ax.axvline(k,color='#222b',lw=.6,ls=':')
ax.set(xlabel='Neutron number N',ylabel='Proton number Z',title='Remaining mass structure   /   '+win+'   •   2026 refit')
fig.colorbar(a,ax=ax,label='B(fit) − B(data)   (MeV)',extend='both')
export(fig,'residuals')
