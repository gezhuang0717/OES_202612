import pandas as pd,numpy as np
rng=np.random.default_rng(20261219)
def boot(x,g):
    _,i=np.unique(g,return_inverse=True);n=max(i)+1
    w=rng.multinomial(n,np.ones(n)/n,size=5000)
    return np.sqrt((w@np.column_stack([np.bincount(i,v*v) for v in x.T]))/(w@np.bincount(i))[:,None])
f=pd.read_csv('data/filters.csv').dropna(subset=['LD5'])
rows=[]
for (ax,k),a in f.groupby(['axis','filter']):
    for sub,t in [('all',a),('covered',a.dropna(subset=['full'])),('even',a[a.N%2==0]),('odd',a[a.N%2==1])]:
        if sub in ['even','odd'] and (ax,k)!=('n','Roes'):continue
        x=t[['LD5','LD9']].values-t.measured.values[:,None]
        g=t.Z if ax=='n' else t.N
        b=boot(x,g);y=b[:,1]-b[:,0];h=np.sqrt((x*x).mean(0))
        rows.append([ax,k,sub,len(t),g.nunique(),*h,*b.std(0,ddof=1),h[1]-h[0],y.std(ddof=1),*np.quantile(y,[.025,.975])])
p=pd.DataFrame(rows,columns='axis filter sample n groups rms5 rms9 SE5 SE9 difference SE low high'.split())
p.to_csv('data/paired.csv',index=False)
print(p.query("axis=='n' and filter=='Roes'").to_string(index=False))
B=pd.read_csv('../LD2026/results/benchmark.csv')
D=pd.read_csv('data/predictions.csv')
for i,r in B.iterrows():
    t=D[(D.model=='Fixed')&(D.source==r.source)&(D['sample']=='fit')]
    z,n=t.Z,t.N;a=z+n;I=(n-z)/a
    e=r.volume*a-r.surface*a**(2/3)-r.coulomb*z*(z-1)*a**(-1/3)-r.symmetry*a*I**2+r.pair*(1-z%2-n%2)*a**(-r.p)-t.B
    if r.model=='Curvature':e+=r.surface_sym*a**(2/3)*I**2-r.wigner*abs(I)+r.diffuse*z*z/a-r.curvature*a**(1/3)
    v=dict(zip(zip(z,n),e));j=np.array([(Z,500*(v[Z,N-1]+v[Z,N+1]-2*u)) for (Z,N),u in v.items() if N%2 and (Z,N-1) in v and (Z,N+1) in v])
    for key,x,g in [('rms_MeV',e.values,z),('odd_D3_keV',j[:,1],j[:,0])]:
        assert np.isclose(np.sqrt(np.mean(x*x)),r[key])
        B.loc[i,key+'_SE']=boot(x[:,None],g).std(ddof=1)
B.to_csv('data/history.csv',index=False)
