"""Offline cross-checks on pinned copies from OES_202612, d7da0a7b610e316b661a9ac06f13584e1cd0ac9d.
Python >=3.10, numpy, scipy. Run python review_checks.py to write checks/ alongside this file.
No imports from the authors' programs. All errors are in keV unless otherwise indicated.
"""
import csv,hashlib,math
from itertools import combinations
from pathlib import Path
import numpy as np
from scipy.stats import t as td
p=Path(__file__).resolve().parent/'inputs'
out=p.parent/'checks'
out.mkdir(exist_ok=True)
for path,digest in {
'mass.mas26':'475e2b8e092ccb12855a2e0f56e51bbc72af797aaa385f173ad5afb4ec0ebe45',
'models.csv':'9e55b0b44edda26ada4528da76fb8e4097fa57be8a86be3111363986f827cd39',
'pairs.csv':'5d118ae4daafb413a869bbf61140a146847946c963259ff640baf727eec2a4b5',
'S33.csv':'84e4848fbd9a6e4bd9a471542de8a47d8d42d9c00bdf9620af9c411282218f23'
}.items():
    assert hashlib.sha256((p/path).read_bytes()).hexdigest()==digest,path

def save(name,head,rows):
    with open(out/(name+'.csv'),'w',newline='',encoding='utf-8') as fp:
        w=csv.writer(fp);w.writerow(head.split());w.writerows(rows)

def rows(name):
    with open(p/name,newline='',encoding='utf-8') as fp:
        return list(csv.DictReader(fp))

M={};V={}
for l in (p/'mass.mas26').read_text(encoding="latin-1").splitlines()[36:]:
    z,n=int(l[9:14]),int(l[4:9]); assert z+n==int(l[14:19])
    if '#' not in l[28:54]:M[z,n]=float(l[28:42]);V[z,n]=float(l[42:54])
R=rows('models.csv');names=list(R[0])[2:]
models={k:{(int(r['Z']),int(r['N'])):float(r[k]) for r in R if r[k]} for k in names}
def val(f,m,z,n):
    d3=lambda x,y:(m[x,y+1]+m[x,y-1]-2*m[x,y])*(.5*(-1)**y)
    ro=lambda y: .5*(-1)**y*(m[z,y+1]-2*m[z,y]+2*m[z,y-2]-m[z,y-3])
    if f=='mass':return m[z,n]
    if f=='D3':return d3(z,n)
    if f=='D4':return (d3(z,n)+d3(z,n-1))/2
    if f=='D5':return (d3(z,n-1)+2*d3(z,n)+d3(z,n+1))/4
    if f=='CD':return d3(z,n)-(d3(z+1,n)+d3(z-1,n))/2
    if f=='Roes':return ro(n)
    if f=='gap':return m[z,n-2]-2*m[z,n]+m[z,n+2]
    if f=='gap_p':return m[z-2,n]-2*m[z,n]+m[z+2,n]
    if f=='Vpn':return (m[z,n-2]-m[z,n]+m[z-2,n]-m[z-2,n-2])/4
    if f=='K':return (ro(n)-ro(n+1))*(-1)**n
    if f=='Abar':return (ro(n)+ro(n+1))/2
    if f=='G':return (ro(n+2)+ro(n+3)-ro(n)-ro(n+1))/2
    raise KeyError(f)
def values(f,m,cutoff=8):
    a={}
    for z,n in M:
        if z>=cutoff:
            try: a[z,n]=val(f,m,z,n)
            except KeyError:pass
    return a
filters=['mass','D3','D4','D5','gap','Vpn','Roes','K','Abar','G','CD']
C={}
assert names==['WS4','HFB-27','FRDM-2012','BSkG4']
assert len(M)==2687 and sum(min(k)>=8 for k in M)==2592
assert abs(M[40,40]+54355.860)<1e-6
assert abs(val('Roes',M,50,83)+443.479)<0.001
assert abs(val('CD',M,51,83)+396.8)<0.05
assert abs(val('CD',models['HFB-27'],51,83)-440)<0.05
expected=[2591,2340,2230,2125,2154,2048,2135,2024,2024,1832,1952]
data={}
for f,k in zip(filters,expected):
    d=values(f,M)
    if f=='Roes':assert len(d)==2151
    if f=='CD':assert sum(z%2 for z,n in d)==1006 and sum(z%2 and v<0 for (z,n),v in d.items())==1002
    a=[values(f,m) for m in models.values()]
    C[f]=set(d).intersection(*a)
    assert len(C[f])==k
    data[f]={i:np.array([d[i],*(b[i] for b in a)]) for i in C[f]}
common=set.intersection(*list(C.values())[1:])
assert len(common)==1676
scores=[]
for label in ['by_filter','joint_10']:
    for f in filters:
        if f=='mass' and label=='joint_10':continue
        obs,*predict=np.array([data[f][i] for i in sorted(C[f] if label=='by_filter' else common)]).T
        rmse=np.mean((np.array(predict)-obs)**2,axis=1)**.5
        assert np.argmin(rmse)==0
        scores.extend([[label,f,len(obs),obs.std(),n,r,1-r*r/obs.var()] for n,r in zip(names,rmse)])
save('scores','mask filter n SD_pop_keV model RMSE_keV S_mu',scores)
# Paired closure contrasts. Use independent chain means and family of 7 as in the draft.
matched=[];chains=[]
for axis,closures in [('n',[28,50,82,126]),('p',[28,50,82])]:
    masses=M if axis=='n' else {(n,z):v for (z,n),v in M.items()}
    for m in closures:
        v=[]
        for z in range(8 if axis=='n' else 1,180):
            try:
                fall=-np.mean([val('Roes',masses,z,n) for n in range(m-4,m)])
                rise=np.mean([val('Roes',masses,z,n) for n in range(m+3,m+7)])
                # Derive the same valley directly from the three-point values.
                direct=sum(val('D3',masses,z,m+j)*(1 if abs(j)>=5 else -1) for j in [-6,-5,-2,-1,1,2,5,6])/4
                assert abs(direct-fall-rise)<1e-8
                v.append((fall,rise,fall+rise,fall-rise));chains.append([axis,m,z,fall,rise,fall+rise,fall-rise])
            except KeyError:pass
        for estimand,y in zip(['fall','rise','valley','fall_minus_rise'],np.array(v).T):
            h=y.std(ddof=1)/np.sqrt(len(y))*td.isf(.025/7,len(y)-1) if len(y)>=4 else np.nan
            if estimand=='valley' and axis=='n' and m!=28:
                assert round(y.mean())=={50:140,82:128,126:164}[m] and np.all(y>0)
            matched.append([axis,m,len(y),estimand,y.mean(),y.mean()-h,y.mean()+h])
save('closures','axis closure chains quantity mean_keV lower7_keV upper7_keV',matched)
save('matched_chains','axis closure spectator fall_keV rise_keV valley_keV fall_minus_rise_keV',chains)
# Reconstruct the archived sample explicitly. Verify each coordinate and pair against fresh calculations.
magic=[8,20,28,50,82,126]
def allowed(n,delta):return all(abs(n+delta-m)>3 for m in magic)
pairs=rows('pairs.csv')
Q={(int(r['Z']),int(r['N'])) for r in pairs}
assert len(Q)==len(pairs)==1525 and Q=={(z,n) for z,n in C['K'] if z+n>=40 and allowed(n,.5)}
for r in pairs:
    z,n=int(r['Z']),int(r['N'])
    for s,T in [('',M)]+[('_'+name,m) for name,m in models.items()]:
        for label,j in [('E',n+n%2),('O',n+1-n%2)]:
            assert abs(float(r[label+s])-val('Roes',T,z,j))<=.000501
masks={'all':Q,'published_cut':Q,'drop_magic_inputs':{(z,n) for z,n in Q if set(range(n-3,n+3)).isdisjoint(magic)},'mass_midpoint':{(z,n) for z,n in C['K'] if z+n>=40 and allowed(n,-.5)},'no_A_cut':{(z,n) for z,n in C['K'] if allowed(n,.5)}}
parity=[];rng=np.random.default_rng(20261226)
for label,valueset in masks.items():
    t=sorted((z,n) for z,n in valueset if label=='all' or n-z>=4)
    for model,T in [('AME2026',M),*models.items()]:
        e,o=np.array([[val('Roes',T,z,n+n%2),val('Roes',T,z,n+1-n%2)] for z,n in t]).T
        h={(z,x):val('Roes',T,z,x) for z,n in t for x in (n,n+1)}
        lag=np.array([[v,h[z,n+2]] for (z,n),v in h.items() if n%2 and (z,n+2) in h])
        ci=['','']
        if model=='AME2026':
            # Cluster bootstrap on whole Z chains keeping repeated increments as in the paper.
            stats=np.array([[1,x,y,x*x,y*y] for x,y in zip(e,o)])
            ix=np.array([z for z,n in t])
            g=np.array([stats[ix==z].sum(axis=0) for z in np.unique(ix)])
            n,sx,sy,sxx,syy=(rng.multinomial(len(g),[1/len(g)]*len(g),size=20000)@g).T
            ci=np.quantile(np.sqrt((syy-sy**2/n)/(sxx-sx**2/n)),[.025,.975])
        d=2*(o.var(ddof=1)-e.var(ddof=1))/3
        parity.append([label,model,len(t),e.std(ddof=1),o.std(ddof=1),o.std()/e.std(),*ci,np.sign(d)*np.sqrt(abs(d)),len(lag),np.corrcoef(lag.T)[0,1]])
assert parity[5][2]==1480 and abs(parity[5][5]-1.40289)<.00001
assert parity[10][2]==1418 and abs(parity[10][5]-1.48035)<.00001
save('parity','mask model pairs sigma_E sigma_O SD_ratio lo95 hi95 signed_Q_keV odd_lag_pairs odd_lag_r',parity)
# S32 unweighted regression y=a-b I^2. Two clustering directions on identical points.
result=[];rng=np.random.default_rng(20261223)
for axis,T in [('n',M),('p',{(n,z):v for (z,n),v in M.items()})]:
    for j in [0,1]:
        a=[]
        for z,n in sorted(M):
            i,s=(n,z) if axis=='n' else (z,n)
            if z>=20 and n-z>2 and i%2==1 and s%2==j and all(abs(i-m)!=1 for m in magic):
                try:
                    x=-((n-z)/(z+n))**2;y=val('D3',T,s,i)*(z+n)**(1/3)/1000
                except KeyError:continue
                a.append((i,s,1,x,y,x*x,x*y))
        a=np.array(a)
        def fit(q):
            l,u,v,w,p=q.T
            b=(l*p-u*v)/(l*w-u**2)
            return np.array([(v-b*u)/l,b]).T
        coef=fit(a[:,2:].sum(axis=0))
        for k,lab in [(0,'as_caption'),(1,'same_chain')]:
            g=np.array([a[a[:,k]==i,2:].sum(axis=0) for i in np.unique(a[:,k])])
            bsrng=rng if k==0 else np.random.default_rng(20261227+len(a))
            b=fit(g[bsrng.integers(len(g),size=(1000 if k==0 else 20000,len(g)))].sum(axis=1))
            result.append([axis,j,len(a),lab,len(g),len(b),*coef,*b.std(axis=0,ddof=1),np.corrcoef(b.T)[0,1]])
assert round(result[0][9],1)==3.7 and round(result[4][9],1)==5.8
save('S32','axis spectator_parity n clustering clusters draws a_MeV b_MeV SE_a_MeV SE_b_MeV corr_ab',result)
# S33 repeat all rows. For each panel and missing mass, retain the maximum span as displayed.
entries={};W={'gap':{(0,-2):1,(0,0):-2,(0,2):1},'gap_p':{(-2,0):1,(0,0):-2,(2,0):1},'Vpn':{(0,0):-.25,(-2,0):.25,(0,-2):.25,(-2,-2):-.25}}
for r in rows('S33.csv'):
    f=r['quantity'];z,n=int(r['at_Z']),int(r['at_N']);k=(int(r['Z']),int(r['N']));panel=r['panel']
    v=np.array([val(f,T,z,n) for T in models.values()])
    assert np.max(abs(v-np.array([float(r[a]) for a in names])))<.001 and abs(np.ptp(v)-float(r['plotted_keV']))<.001
    w={(z+x,n+y):b for (x,y),b in W[f].items()}
    assert set(w)-set(M)=={k}
    floor=math.sqrt(sum((c*V[q])**2 for q,c in w.items() if q!=k))
    uc=math.hypot(floor,100*w[k]);dist,i,j=min((abs(v[i]-v[j]),i,j) for i,j in combinations(range(4),2))
    possible=math.sqrt(max(0,(dist/2)**2-floor**2))/abs(w[k])
    key=(panel,k)
    if key not in entries or entries[key][6]<np.ptp(v):
        entries[key]=[panel,*k,f,z,n,np.ptp(v),dist,names[i],names[j],floor,w[k],uc,int(dist>2*uc),possible]
assert len(entries)==911
save('S33','panel Z_missing N_missing quantity at_Z at_N spread_keV nearest_keV first second known_floor_keV weight u_at_100keV passes_2u best_allowed_u_new_keV',sorted(entries.values(),key=lambda x:(x[0],-x[6])))
for panel in 'ab':
    a=[r for r in entries.values() if r[0]==panel]
    assert (len(a),sum(r[-2] for r in a),sum(r[-1]==0 for r in a))=={'a':(563,64,298),'b':(348,9,228)}[panel]
    print('S33',panel,len(a),'closest pair > 2u at 100 keV:',sum(r[-2] for r in a),'impossible at known floor:',sum(r[-1]==0 for r in a))
# Additional comparison: simultaneous central bootstrap band via a common chain draw across 30 differences.
# Normalize each centered bootstrap difference by its bootstrap SD, then take the 95th quantile of
# the maximum absolute standardized fluctuation. This is a fixed-SE band, not a nested bootstrap.
zgrid=sorted({z for f in filters[1:] for z,n in C[f]})
summaries=[]
for f in filters[1:]:
    rowsums=np.zeros((len(zgrid),6))
    for (z,n),row in sorted(data[f].items()):
        obs,ws,*others=row
        rowsums[zgrid.index(z)] += [1,obs,obs**2,*((np.array(others)-obs)**2-(ws-obs)**2)]
    summaries.append(rowsums)
g=np.stack(summaries,axis=1)
def score_diff(tot):
    count,s,q=np.moveaxis(tot[...,:3],-1,0)
    return tot[...,3:]/(q-s*s/count)[...,None]
base=score_diff(g.sum(axis=0))
result=[]
for grouping in (1,2):
    groups=(np.array(zgrid)-min(zgrid))//grouping
    b=np.array([g[groups==i].sum(axis=0) for i in np.unique(groups)])
    draws=np.random.default_rng(20261230+grouping).multinomial(len(b),[1/len(b)]*len(b),size=20000)
    estimates=score_diff((draws@b.reshape(len(b),-1)).reshape(-1,10,6))
    se=estimates.std(axis=0,ddof=1)
    assert np.isfinite(estimates).all() and (se>0).all()
    critical=np.quantile(abs((estimates-base)/se).max(axis=(1,2)),.95)
    lo,hi=base-critical*se,base+critical*se
    i,j=np.unravel_index(np.argmin(lo),lo.shape)
    print('30-comparison band, contiguous Z group size',grouping, 'groups',len(b), 'critical',critical,'positive lower limits',np.sum(lo>0),'lowest',filters[i+1],names[j+1],lo[i,j])
    for i,f in enumerate(filters[1:]):
        for j,k in enumerate(names[1:]):
            result.append([grouping,len(b),f,k,base[i,j],se[i,j],critical,lo[i,j],hi[i,j]])
save('simultaneous','Z_block groups filter WS4_minus mean_diff boot_SE critical lower95 upper95',result)
print("Z union and gaps",min(zgrid),max(zgrid),sorted(set(range(min(zgrid),max(zgrid)+1))-set(zgrid)))
# Direct HFB-27 distribution comparison. Values in the user website's RIPL JSON are already keV.
import json
from decimal import Decimal
for fn,digest in {'ripl4-hfb27.json':'f1240b676b71a19dec42730961a0c5fbe85021f0cd4afd6f62ad33838998149c',
                  'hfb27.txt':'880ec4813caeb931f9a663fcfec58ae413f205739b2fb9263cacfeb0627a0953'}.items():
    assert hashlib.sha256((p/fn).read_bytes()).hexdigest()==digest
ripl=json.loads((p/'ripl4-hfb27.json').read_text(encoding='utf-8'))
assert ripl['columns'][:3]==['Z','N','Mth_keV']
r={(z,n):v for z,n,v,b in ripl['rows']}
u={}
for line in (p/'hfb27.txt').read_text(encoding='utf-8').splitlines():
    if not line or line.startswith('#'):continue
    z,A,v,b=line.split()
    key=int(z),int(A)-int(z);assert key not in u
    u[key]=int(Decimal(v)*1000)
m=models['HFB-27']
assert len(r)==len(ripl['rows'])==10175 and len(u)==8386 and u.keys()<=m.keys()
assert len(m)==8507 and m=={i:x for i,x in r.items() if i[0]<=110}
s=[]
for f in filters:
    for label,idx in [('table',m.keys()),('common_AME',C[f])]:
        a=[]
        for z,n in sorted(idx):
            try:x=val(f,m,z,n)
            except KeyError:continue
            try:y=val(f,u,z,n)
            except KeyError:y=np.nan
            a.append(x-y)
        d=np.array(a);sample=d[np.isfinite(d)]
        s.append([f,label,len(d),len(sample),sum(sample==0),np.sqrt(np.mean(sample**2)),np.abs(sample).max()])
assert s[0][4]==831 and s[0][-1]==5
save('HFB27_distribution','filter domain OES_n also_in_ULB identical rms_difference_keV max_abs_difference_keV',s)
print('OES HFB-27 = exact RIPL subset for Z<=110.',s[0])
print("All assertions passed.")
