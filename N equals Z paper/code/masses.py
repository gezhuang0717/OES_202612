"""Masses, filters and predictions for nuclei near N = Z. All other scripts import this file.
AME2026 and AME2020 are read from ../../LD2026/input, 14 mass models from ../inputs/mass models.csv (sources beside it).
MODEL holds the six mass models, the newest available table of each family. MODEL_ALL is the same set (older versions are not used).
80Zr is taken from AME2026 only. Extrapolated values (marked # in the tables) are never used as data; they appear only where the text tests them.
A filter is a dictionary {(Z, N): weight}. It acts on mass excesses in keV. A new filter needs one line; everything else (value,
uncertainty, models, response to the Wigner cusp) follows from the weights."""
import math
from pathlib import Path
import numpy as np,pandas as pd
R=Path(__file__).resolve().parents[2];P=Path(__file__).resolve().parents[1]
EL='n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba'.split()
MA,MH,MN=2424.91587,7288.97106,8071.31806                     # alpha particle, hydrogen atom, neutron (keV)
def table(name):
    o={}
    for l in (R/'LD2026/input'/name).read_text(errors='replace').splitlines()[36:]:
        try:o[int(l[9:14]),int(l[4:9])]=(float(l[28:42].replace('#','.')),float(l[42:54].replace('#','.')),'#' in l[28:54])
        except ValueError:pass
    return o
A26,A20=table('mass_1.mas26'),table('mass_1.mas20')
M26={k:v[:2] for k,v in A26.items() if not v[2]};M20={k:v[:2] for k,v in A20.items() if not v[2]}
_m=pd.read_csv(P/'inputs/mass models.csv').set_index(['Z','N'])
MODEL_ALL={k:{i:(float(v),0.) for i,v in _m[k].dropna().items()} for k in _m}
MODEL={k:MODEL_ALL[k] for k in ('WS4','HFB-27','FRDM-2012','BSkG4','HFB-D1M','KTUY05')}
# lowest T=1 (0+) and T=0 states of odd-odd N=Z nuclei, NUBASE2026, excitation energies in keV
T1,T0={},{}
def _nubase():
    S={}
    for l in (R/'LD2026/input/nubase_1.mas26').read_text(errors='replace').splitlines():
        if l.startswith('#') or not l[:3].strip().isdigit():continue
        A,z=int(l[:3]),int(l[4:7])
        if A==2*z and z%2 and z<50:S.setdefault(z,[]).append((float(l[42:54].replace('#','').strip() or 0),l[88:102].replace('*','').strip()))
    for z,s in S.items():
        for e,j in s:
            if j.startswith(('0+','(0+)')) and ('T=1' in j or z>=39):T1.setdefault(z,e)
            if 'T=0' in j or (z in(13,21,39,41) and j[:3] in('5+','7+','(5+')):T0[z]=min(e,T0.get(z,1e9))
_nubase()
def filt(*terms):
    """Sum of (factor, filter)."""
    o={}
    for f,k in terms:
        for i,w in k.items():o[i]=o.get(i,0)+f*w
    return {i:w for i,w in o.items() if abs(w)>1e-12}
def d2n(z,n):return {(z,n+2):1,(z,n-2):1,(z,n):-2}             # two-neutron gap
def d2p(z,n):return {(z+2,n):1,(z-2,n):1,(z,n):-2}             # two-proton gap
def da(z,n):return {(z+2,n+2):1,(z-2,n-2):1,(z,n):-2}          # alpha gap, constant N-Z: Q_alpha(Z+2,N+2) - Q_alpha(Z,N)
def rem(z,n):return filt((1,da(z,n)),(-1,da(z,n+2)),(-1,da(z-2,n)))   # non-additive part of a doubly closed shell
def dV(z,n):return {(z,n):-.25,(z,n-2):.25,(z-2,n):.25,(z-2,n-2):-.25}   # even-even double difference
def dV1(z,n):return {(z,n):-1.,(z,n-1):1.,(z-1,n):1.,(z-1,n-1):-1.}      # last proton with last neutron, odd-odd nuclei
def W(z):return filt((1,dV(z,z)),(-.5,dV(z-2,z)),(-.5,dV(z,z+2)))        # Wigner coefficient, Satula et al.
def rung(z,n):return {(z,n):1,(z-1,n-1):-.5,(z+1,n+1):-.5}     # odd-odd nucleus against its even-even neighbors at the same N-Z
def dterm(z):return filt((1,rung(z,z)),(-.5,rung(z-2,z)),(-.5,rung(z,z+2)))
LINK={(52,52):(50,50),(54,54):(52,52)}                        # masses known only through an alpha decay to the next nucleus
def value(k,t=M26,shift=0.):
    """Value and uncertainty in keV, or None if a mass is missing. The alpha-decay links are followed, other covariances are not included."""
    if any(i not in t for i in k):return None
    v=sum(w*t[i][0] for i,w in k.items())+shift
    q=dict(k);s=0.
    if t is M26 or t is MIR:
        for a,b in reversed(LINK.items()):
            if a in q:w=q.pop(a);q[b]=q.get(b,0)+w;s+=w*w*max(t[a][1]**2-t[b][1]**2,0)
    return v,math.sqrt(s+sum((w*t[i][1])**2 for i,w in q.items()))
# isospin symmetry: Coulomb slope b(A) from mirror pairs and curvature c(A) from T=1 triplets
def _b():
    r=[]
    for z in range(8,42):
        for t in (1,2):
            if (z,z+t) in M26 and (z+t,z) in M26:a,b=M26[z,z+t],M26[z+t,z];r.append((2*z+t,t,(a[0]-b[0])/t,math.hypot(a[1],b[1])/t))
    return np.array(r)
B=_b()
def _fits():
    F=[]
    X=[lambda a:a**(2/3),lambda a:(a-1)/a**(1/3)]
    for lo in (20,40):
        for x in X:s=B[:,0]>=lo;F.append((x,np.polyfit(x(B[s,0]),B[s,2],1)))
    s=B[:,0]>=50;F.append((X[0],np.polyfit(X[0](B[s,0]),B[s,2],1)))
    s=B[:,0]>=20;k=np.polyfit(X[0](B[s,0]),B[s,2],1)[0]
    for lo in (60,66):s=B[:,0]>=lo;F.append((X[0],np.array([k,(B[s,2]-k*X[0](B[s,0])).mean()])))
    return F
FIT=_fits()
def b(a):
    """Coulomb slope and its uncertainty: mean of seven fits, their spread and the scatter of the data."""
    v=np.array([np.polyval(p,x(a)) for x,p in FIT]);return v.mean(),math.hypot(v.std(),BRMS)
_s=B[:,0]>=40;BRMS=float(np.std(B[_s,2]-np.mean([np.polyval(p,x(B[_s,0])) for x,p in FIT],axis=0)))
def triplet(z,t=M26):
    """Curvature c of the T=1 triplet around the odd-odd N=Z nucleus with proton number z."""
    k=[(z-1,z+1),(z+1,z-1),(z,z)]
    if any(i not in t for i in k) or z not in T1:return None
    a,d,m=(t[i] for i in k);return (a[0]+d[0])/2-m[0]-T1[z],math.sqrt((a[1]**2+d[1]**2)/4+m[1]**2)
CT=np.array([(2*z,*triplet(z)) for z in sorted(T1) if triplet(z) and z>=13])
_c=np.polyfit(CT[:,0],CT[:,1],1);CRMS=float(np.std(CT[:,1]-np.polyval(_c,CT[:,0]),ddof=2))
def c(a):return np.polyval(_c,a),CRMS
# Coulomb curvature of the T=2 quintets. It is smaller than that of the T=1 triplets. Excitation energies (keV) of the T=2, 0+ states of even-even N=Z nuclei: NUBASE2026
T2={28:15227.,32:12047.84,36:10852.2,40:11988.,44:9338.,48:8760.,52:8557.,56:9944.,60:7367.}
def _q(a):z=a//2;return (M26[z-2,z+2][0]-2*b(a)[0]-M26[z,z][0]-T2[a])/4
CQ=np.array([_q(a)/c(a)[0] for a in range(40,64,4)]);CQM,CQS=float(CQ.mean()),float(CQ.std(ddof=1))     # ratio to the triplet curvature, A=40-60
def mirror(z,n):
    """Mass excess of a nucleus with N < Z from its measured mirror partner."""
    t=z-n;m=M26[n,z];x=b(z+n);return m[0]-t*x[0],math.hypot(m[1],t*x[1])
def analog(z):
    """Mass excess of the T=1 state of the odd-odd N=Z nucleus z, from the even-even nucleus (z-1, z+1)."""
    m=M26[z-1,z+1];x,y=b(2*z),c(2*z);return m[0]-x[0]-y[0],math.sqrt(m[1]**2+x[1]**2+y[1]**2)
RUNG1=np.array([(2*z,value(rung(z,z))[0]+T1[z]) for z in range(23,43,2) if z in T1 and value(rung(z,z))])
_l=RUNG1[:,0]*RUNG1[:,1];LAW=(float(_l.mean()),float(_l.std(ddof=1)))     # A * Lambda_1 in keV
def ladder(z):
    """The same state from its two even-even N=Z neighbors and the law Lambda_1 = LAW/A."""
    p,q=M26[z-1,z-1],M26[z+1,z+1];return (p[0]+q[0])/2+LAW[0]/(2*z),math.sqrt((p[1]**2+q[1]**2)/4+(LAW[1]/(2*z))**2)
MIR=dict(M26)
for _z in range(40,52,2):
    if (_z,_z-2) not in MIR:MIR[_z,_z-2]=mirror(_z,_z-2)                  # one mirror-derived mass per nucleus, used only in W
# liquid drop with nine terms fitted to AME2026 (Table of the companion paper), for the smooth background of the alpha gap
def ld9(z,n):
    a=z+n;I=(n-z)/a
    return -(16.368*a-23.730*a**(2/3)-.7403*z*(z-1)/a**(1/3)-31.876*a*I*I+57.078*a**(2/3)*I*I+55.399*abs(I)*-1+1.408*z*z/a+9.571*a**(1/3))*1e3+z*MH+n*MN
LD={(z,n):(ld9(z,n),0.) for z in range(2,90) for n in range(2,134)}
FIVE=[(8,8),(14,14),(20,28),(28,28),(82,126)]                    # double closures used for the estimate of 100Sn and 126Pd
def expected(ridges,z,n):
    """Remainder expected at a double closure (keV) from the five others, in three ways: the same remainder, the same gain above the liquid drop, the same ratio to the two ridges."""
    r=np.array([value(rem(*k))[0] for k in FIVE]);l=np.array([value(rem(*k),LD)[0] for k in FIVE]);s=np.array([value(da(*k))[0] for k in FIVE])-r
    return np.array([r.mean(),(r-l).mean()+value(rem(z,n),LD)[0],(r/s).mean()*ridges]),float(r.std(ddof=1))*math.sqrt(1+1/len(r))
# allowed beta decay: statistical rate function f = f(positron) + f(capture) of a transition with decay energy Q (keV, atomic masses, level energy
# already subtracted) from the parent (z, a). Point-charge Fermi function at the nuclear radius with the finite-size correction L0, atomic screening
# after Rose, and capture from the K shell enlarged by 15.5% for the higher shells. It agrees within 0.2% with the values of Hardy and Towner for
# the superallowed decays of 26mAl, 42Sc, 46V, 54Co, 62Ga and 74Rb (script 4).
from scipy.integrate import quad
from scipy.special import gamma,loggamma
def rate(Q,z,a):
    al,me=1/137.035999,510.99895;zd=z-1;R_=1.2*a**(1/3)/386.159;g=math.sqrt(1-(al*zd)**2);W0=Q/me-1;Vs=1.13*al**2*zd**(4/3);f=0.
    if W0>1:
        def h(w):
            wt=w+Vs;p=math.sqrt(wt*wt-1);fermi=2*(1+g)*(2*p*R_)**(2*g-2)*math.exp(-math.pi*al*zd*wt/p+2*loggamma(complex(g,-al*zd*wt/p)).real)/gamma(2*g+1)**2
            return fermi*p*wt*(W0-w)**2*(1+13/60*(al*zd)**2+w*R_*al*zd*(41-26*g)/15/(2*g-1))
        f=quad(h,1+1e-9,W0,limit=200)[0]
    ze=al*(z-.3);g=math.sqrt(1-ze**2);q=Q/me-1.05*13.6e-3*zd**2/me
    return f+(math.pi/2*(2*ze)**(2*g+1)*(1+g)/(2*gamma(2*g+1))*R_**(2*g-2)*q*q*1.155 if q>0 else 0.)
def QEC(z,m=None):return (M26[z,z][0] if m is None else m)-M26[z-1,z+1][0]
SUPER={21:(680.72,1.),23:(422.62,1.),25:(283.21,1.),27:(193.27,1.),31:(116.122,.999),37:(64.78,.995)}     # half-life (ms), superallowed branch
FTS={z:t/br/1e3*rate(QEC(z),z,2*z) for z,(t,br) in SUPER.items()}      # ft values in s
FT=float(np.mean([FTS[31],FTS[37]]));KGT=6144.5/1.2754**2             # superallowed ft near A=70; B(GT)=KGT/ft
def halflife(z,m):return FT*1e3/rate(QEC(z,m),z,2*z)
HALF={39:(54,5),41:(51,5),43:(55,6),45:(29,3),47:(26.2,.9),49:(30.2,.9)}  # ms, NUBASE2026, 0+ states
