# Reuse the standalone independent parser and kernels, not original code.
from audit_core import *
from scipy.stats import spearmanr
from scipy.special import comb
import glob
D=pd.read_csv(P/'results/ame2026/filters_long.csv')
modfiles={'WS4':'2014-WS4-RIPL4.dat','HFB-27':'2013-HFB27-RIPL4.dat','FRDM-2012':'2012-FRDM-RIPL4.dat','BSkG4':'2025-BSkG4.txt'}
models={}
for m,fn in modfiles.items():
    t={}
    for l in (P/'data/raw'/fn).read_text(encoding='latin-1').splitlines():
        if l.startswith('#') or not l.strip():continue
        try:
            if m=='BSkG4':
                p=l.split(); z,n=int(p[0]),int(p[1]); v=float(p[3])*1000
            else:
                z,a=int(l[:4]),int(l[4:8]); n=a-z; v=float(l[33:43])*1000
            t[z,n]=v
        except ValueError: continue
    models[m]=t
print('model mass counts', {m:len(t) for m,t in models.items()})
print('common N,Z>=8 mass rms',[(m, np.sqrt(np.mean([(mass[p][0]-t[p])**2 for p in mass if mass[p][2] and min(p)>=8 and all(p in u for u in models.values())]))) for m,t in models.items()])
for m,t in models.items():
    errs=[]
    for row in D[D[m].notna() & (D.filt!='R')].itertuples():
        k=kern(row.Z,row.N,row.axis,row.filt)
        errs.append(abs(sum(w*t[p] for p,w in k.items())-D.at[row.Index,m]))
    print('model filter max discrepancy',m,max(errs),len(errs))
# established filters for same mass region as paper: independent kernels
new=['D3','Roes','K','Abar','G','CD','C']
est=['D4','D5','d2n','dVpn']
def allk(z,n,f):
    if f in new:return kern(z,n,'n',f)
    s=(-1)**n
    if f=='dVpn': return {(z,n):-.25,(z,n-2):.25,(z-2,n):.25,(z-2,n-2):-.25}
    w={'D4':{-2:-s/4,-1:3*s/4,0:-3*s/4,1:s/4},'D5':dict(zip(range(-2,3),-s/8*np.array([1,-4,6,-4,1]))),'d2n':{-2:1,0:-2,2:1}}[f]
    return {shift(z,n,j,'n'):w for j,w in w.items()}
score={}
for f in new+est:
    rows=[]
    for z,n in mass:
        if z<8:continue
        k=allk(z,n,f)
        if not all(p in mass and mass[p][2] and all(p in u for u in models.values()) for p in k):continue
        y=val(k)[0]; pred=[sum(w*t[p] for p,w in k.items()) for t in models.values()]
        rows.append((z,n,y,*pred))
    a=np.array(rows); y=a[:,2]; yh=a[:,3:]; mse=((y[:,None]-yh)**2).mean(axis=0)
    print('score',f,len(y),'mean/sd',round(y.mean(),1),round(y.std(),1),'rmse',np.sqrt(mse).round(1),'zero', (1-mse/np.mean(y*y)).round(3),'mean',(1-mse/y.var()).round(3))
    score[f]=set(map(tuple,a[:,:2].astype(int)))
# all Cdelta distribution
for ax in ['n','p']:
    x=D[(D.filt=='CD')&(D.axis==ax)&D.clean].copy(); x=x[(x.Z if ax=='n' else x.N)%2==1]
    print('CD odd perpendicular',ax,'n',len(x),'positive',sum(x.value>0),'mean',x.value.mean(),'range',x.value.min(),x.value.max())
# local exact worst-case covariance bound and significance for Sb C and recovery
for z,n in [(51,85),(51,86),(83,130)]:
    k=kern(z,n,'n','C')
    y,s,flag=val(k); worst=sum(abs(w)*mass[p][1] for p,w in k.items()); print('C covariance unknown upper',z,n,y,s,worst, 'nominal and conservative z',y/s,y/worst)
# rank vs geometric confound: model and exp high-pass and rates as function of N/chain. Parity detrending test
x=D[(D.clean)&(D.axis=='n')&D.filt.isin(['K','Abar'])].pivot(index=['Z','N'],columns='filt',values='value').dropna().reset_index()
x=x[(x.Z+x.N>=40)&x.N.map(lambda n:all(abs(n+.5-m)>3 for m in (2,8,20,28,50,82,126)))]
def rho(x): return spearmanr(x.K,x.Abar).statistic
print('K/A rho',len(x),rho(x))
for min_d in [3,4,5,6,8,10]:
    a=x[x.N.map(lambda n:all(abs(n+.5-m)>min_d for m in (2,8,20,28,50,82,126)))]
    print('closure exclusion',min_d,len(a),rho(a))
for size in [2,3,4,5,6,8]:
    a=x[(x.Z+x.N>=40)].groupby(['Z','N']).size()
# direct check high phenom odd odd filter continuity of smooth nonlinear Wigner absolute value
for d in range(-4,5):
    q=kern(40,40+d,'n','CD')
    print('Wigner Cdelta',d,sum(w*abs(p[1]-p[0]) for p,w in q.items()),'C',sum(w*abs(p[1]-p[0]) for p,w in kern(40,40+d,'n','C').items()))
