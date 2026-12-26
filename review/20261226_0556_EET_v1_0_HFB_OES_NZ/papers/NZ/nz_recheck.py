"""Reproduce the N=Z numerical review from an extracted subset or refresh it
from a clean OES_202612 checkout at d7da0a7b610e316b661a9ac06f13584e1cd0ac9d.
Python 3.10+ and NumPy. No repository imports, network calls or modifications.
Examples: python nz_recheck.py
          python nz_recheck.py --extract /path/to/clean/OES_202612
"""
from pathlib import Path
import math, json, statistics, csv, argparse
import numpy as np
P=Path(__file__).resolve().parent
cache=P/'nz_input_extract.json'
def extract(root):
    nz=root/'N equals Z paper'
    def read(name):
        return list(csv.DictReader((nz/name).read_text(encoding="utf-8-sig").splitlines()))
    def js(name):
        return json.loads((nz/'results'/name).read_text())
    raw=(root/'LD2026/input/mass_1.mas26').read_text(errors="replace").splitlines()[36:]
    m={}
    for line in raw:
        if "#" in line[28:54]:continue
        n,z,a=(int(line[i:i+5]) for i in [4,9,14]);assert n+z==a
        m[z,n]=[float(line[28:42]),float(line[42:54])]
    models=read('inputs/mass models.csv')
    modelnames=list(models[0])[2:]
    assert len(modelnames)==6 and 'HFB-27' in modelnames
    sel=lambda z,n:24<=z<=52 and -6<=n-z<=10
    modelrows=[[int(r['Z']),int(r['N'])]+[float(r[k]) if r[k] else None for k in modelnames] for r in models if sel(int(r["Z"]),int(r["N"]))]
    gt=[[int(r['Z']),int(r['N']),float(r['E_X (MeV)'])] for r in read('data/Gamow-Teller energies.csv')]
    ladder=[[int(r['A']),float(r['E(T=1)-E(T=0)']),float(r['E(T=2)-E(T=0)']),r['T=1 rung'],r['T=2 state']] for r in read('data/isospin parameter x.csv') if 60<=int(r["A"])<=96]
    blind=[[r['nucleus'],float(r['analog minus measured']),float(r['ladder minus measured'])] for r in read('data/blind test.csv')]
    def ref(name,keys):
        q=js(name)
        return {k:q[k] for k in keys}
    five=read('data/additivity.csv')
    return dict(sha='d7da0a7b610e316b661a9ac06f13584e1cd0ac9d',m26_keV=[[z,n,*m[z,n]] for z,n in sorted(m) if sel(z,n) or (45<=z<=53 and 45<=n<=60)],
                models=modelnames,modelrows_keV=modelrows,centroids_MeV=gt,ladder_keV=ladder,blind_keV=blind,
                references=ref('numbers.json',['ratlo','rathi','ratm','Sn','uSn','SnAME','uSnAME','Sn1','Wmod','uda100','urem100Sn','W2','W2corr','dWn']),
                ref_shell=ref('numbers shell model.json',['ratlo','rathiSn']),
                ref_beta=ref('numbers beta.json',['mgt','umgt','Dcomb','gtrms','d94','ud94']),
                ref_decay=ref('numbers decay.json',['rmean','urmean']),
                additivity_keV={r['nucleus']:[float(r[x]) for x in ('R_alpha','liquid drop','d_alpha')] for r in five},
                sensitivity_orig_MeV=[float(r['u']) for r in read('data/what depends on 100Sn.csv')])
def audit(d):
    m,sd=({(z,n):v[j]/1000 for z,n,*v in d['m26_keV']} for j in (0,1))
    refs=d['references']
    def alpha(z,n,t):return (t[z+2,n+2]-t[z,n])-(t[z,n]-t[z-2,n-2])
    def da(z,n):return alpha(z,n,m)
    def vap(z,n,t):return ((t[z-2,n]-t[z-2,n-2])-(t[z,n]-t[z,n-2]))/4
    def w(z,t):return vap(z,z,t)-(vap(z-2,z,t)+vap(z,z+2,t))/2
    def close(a,b,tol=1e-6):assert abs(a-b)<tol,(a,b)
    for z in [28,40,50]:
        print("delta_alpha",2*z,"MeV",round(da(z,z),6))
    close(da(50,50),9.091517)
    us=sd[50,50];ut=sd[52,52];uc=sd[48,48]
    diag=(ut**2+4*us**2+uc**2)**.5
    linked=(diag**2-4*us**2)**.5
    # Linked 104Te = 100Sn + independent Q + constant mass of He.
    # Combine shared ridge coefficients before adding masses in quadrature.
    coef={}
    for z,n,s in [(50,50,1),(50,52,-1),(48,50,-1)]:
        for i,k in ((-2,1),(0,-2),(2,1)):
            a=(z+i,n+i)
            coef[a]=coef.get(a,0)+s*k
    vr=sum((sd[k]*v)**2 for k,v in coef.items())
    ur=(vr+2*coef[50,50]*coef[52,52]*us**2)**.5
    print("uncertainties, independent vs linked (MeV): alpha and R",diag,linked,math.sqrt(vr),ur)
    close(linked,refs["uda100"]);close(ur,refs["urem100Sn"])
    close(diag,d["sensitivity_orig_MeV"][1],.00051);close(math.sqrt(vr),d["sensitivity_orig_MeV"][3],.00051)
    cubic={i:i[0]**2*i[1] for i in m}
    close(w(28,cubic),-2)
    print("W(Z^2 N) =",w(28,cubic))
    for z in [28,40,48]:
        coul={(zz,nn):.7403*zz*(zz-1)/(zz+nn)**(1/3) for zz in range(z-4,z+3) for nn in range(z-4,z+3)}
        print("Coulomb-only W at A",2*z,"keV",round(w(z,coul)*1000,3))
    r=np.array([v[2]/v[1] for v in d['ladder_keV']])
    for key,x in zip(['ratlo','ratm','rathi'],[min(r),r.mean(),max(r)]):close(refs[key],x,2e-6)
    print("ladder range and mean",min(r),max(r),r.mean(),"overwritten minimum",d['ref_shell']['ratlo'],"law-derived E1",sum(x[3]=='law' for x in d['ladder_keV']))
    assert abs(min(r)-d['ref_shell']['ratlo'])>1
    print("number of mirror-derived central samples, Z=30:2:46",sum((z,z-2) not in m for z in range(30,48,2)))
    print("calculated model AW and excess (MeV), reflected total and direct k=-2 coverage")
    for j,key in enumerate(d['models']):
        t={(z,n):v[j]/1e3 for z,n,*v in d['modelrows_keV'] if v[j] is not None}
        aw=np.mean([2*z*w(z,t) for z in range(30,50,2)]);close(aw,refs['Wmod'][key])
        vals=[np.mean([(2*z+k)*vap(z,z+k,t) for z in range(30,48,2)]) for k in [0,2,4,6]]
        bg=sum(vals[2:])/2
        ci=[z for z in range(30,48,2) if all((q,n) in t for q in (z,z-2) for n in (z-2,z-4))]
        direct=np.mean([(2*z-2)*vap(z,z-2,t) for z in ci]) if ci else float("nan")
        print(key,round(aw,3),round(vals[0]-bg,3),round(vals[1]-bg,3),round(vals[0]+2*vals[1]-3*bg,3),len(ci),round(direct-bg,3))
    v=d['additivity_keV'];five=['16O','28Si','48Ca','56Ni','208Pb']
    offset=refs['Sn1']+statistics.mean(v[n][0] for n in five)/1000
    for extra in [[],['40Ca'],['40Ca','34Si']]:
        R,LD,D=np.array([v[n] for n in five+extra]).T/1000
        alternatives=np.array([np.mean(R),np.mean(R-LD)+v['100Sn'][1]/1000,np.mean(R/(D-R))*(v['100Sn'][2]-v['100Sn'][0])/1000])
        print('100Sn calibration sensitivity',len(R),'closures: mean R, sd R, direct ME, three-estimate mean ME',round(R.mean(),4),round(R.std(ddof=1),4),round(offset-R.mean(),4),round(offset-alternatives.mean(),4))
        if not extra:close(offset-alternatives.mean(),refs['Sn'],1e-5)
    z,n,ex=np.array(d['centroids_MeV']).T
    X=np.column_stack([np.ones(len(z)),(n-z)/(z+n),(z-1)/(z+n)**(1/3)-49/(100**(1/3)),z%2,n%2])
    y=ex-np.array([m[i,j]-m[i-1,j+1] for i,j in zip(z,n)])
    def regress(mask):
        p,_,rank,_=np.linalg.lstsq(X[mask],y[mask],rcond=None);assert rank==5
        pred=X@p
        return m[49,51]+2.76-p[0],y-pred
    mass,err=regress(z>0);close(mass,d['ref_beta']['mgt'])
    mse=(err@err)/len(err)
    print('GT prediction, RMS, residual s, leverage at 100Sn',mass,np.sqrt(mse),np.sqrt(err@err/(len(err)-5)),np.linalg.inv(X.T@X)[0,0])
    close(math.sqrt(err@err/(len(err)-5)),d['ref_beta']['gtrms'])
    for mask,label in [((n-z)/(n+z)>=.035,'I cut'),(z!=50,'no Sn'),(n!=50,'no N=50')]:
        mu,res=regress(mask);print('group test',label,'n=',sum(~mask),'ME and RMSE',mu,np.sqrt(np.mean(res[~mask]**2)))
    mu=np.array([refs["Sn"],mass]);s=np.array([refs["uSn"],d['ref_beta']['umgt']])
    weights=s**(-2)/sum(s**(-2))
    for rho in [0,.5,1]:
        sigma=math.sqrt(sum((weights*s)**2)+2*rho*np.prod(weights*s))
        zscore=(weights@mu-refs["SnAME"])/math.hypot(sigma,refs["uSnAME"])
        print("fixed weights, correlation sensitivity, rho",rho,"ME, sigma, z",weights@mu,sigma,zscore)
        if rho==0:close(zscore,d['ref_beta']['Dcomb'])
    blind=np.array([x[1:] for x in d["blind_keV"]])
    for alpha1 in [.5,.6,.7]:
        e=blind@np.array([alpha1,1-alpha1])
        print("blind analog weight",alpha1,"errors and max in keV",e.round(3),round(abs(e).max(),3))
    a,b=d["ref_decay"]["rmean"],d["ref_decay"]["urmean"]
    print("nominal 95% independent-normal bias interval (keV)",a-1.96*b,a+1.96*b)
    beta=d["ref_beta"]
    print("94Ag W fixed vs common slope sensitivity, neglecting covariance",beta["ud94"]*94/1000/refs["W2"],math.hypot(beta['ud94'],beta['d94']*refs['W2corr']/refs['W2'])*94/1000/refs["W2"])
    print("PASS")
if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument('--extract',type=Path)
    args=ap.parse_args()
    if args.extract:cache.write_text(json.dumps(extract(args.extract),ensure_ascii=False,allow_nan=False),encoding='utf-8')
    audit(json.loads(cache.read_text(encoding='utf-8')))
