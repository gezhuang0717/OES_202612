"""All numbers of the paper. Run: python "1 analysis.py"
Writes ../results/numbers.json (every number quoted in the text) and the tables in ../data (one CSV per quantity, first line = column names)."""
import json
from masses import *
D,out=P/'data',{}
def save(name,rows,cols):pd.DataFrame(rows,columns=cols).to_csv(D/name,index=False,encoding='utf-8-sig',float_format='%.3f')
nm=lambda z,n:f'{z+n}{EL[z]}'
def row(k,**kw):
    v=value(k,**kw);return (np.nan,np.nan) if v is None else v
# 1 gaps along N=Z
G=[]
for z in range(8,54,2):
    G.append((nm(z,z),2*z,*row(d2n(z,z)),*row(d2p(z,z)),*row(da(z,z)),*row(dV(z,z)),*[row(da(z,z),t=MODEL[m])[0] for m in MODEL],value(da(z,z),LD)[0]))
save('gaps along N=Z.csv',G,['nucleus','A','d2n','u_d2n','d2p','u_d2p','d_alpha','u_d_alpha','dVpn','u_dVpn',*['d_alpha '+m for m in MODEL],'d_alpha liquid drop'])
g={r[1]:r for r in G}
for a in (16,28,40,56,60,64,68,72,76,80,84,88,92,96,100,104):
    out[f'da{a}'],out[f'uda{a}']=g[a][6]/1e3,g[a][7]/1e3;out[f'dn{a}'],out[f'dp{a}']=g[a][2]/1e3,g[a][4]/1e3;out[f'udn{a}'],out[f'udp{a}']=g[a][3]/1e3,g[a][5]/1e3;out[f'ld{a}']=g[a][-1]/1e3
out['da100diag']=math.sqrt(sum((w*M26[i][1])**2 for i,w in da(50,50).items()))/1e3
assert abs(value(da(50,50))[0]-((M26[52,52][0]-M26[50,50][0]-MA)-(M26[50,50][0]-M26[48,48][0]-MA)))<1e-6      # difference of two alpha energies
out['Qa104']=(M26[52,52][0]-M26[50,50][0]-MA)/1e3;out['uQa104']=math.sqrt(M26[52,52][1]**2-M26[50,50][1]**2)/1e3
for a in (56,60):   # identity d2n + d2p - 4 (dV + dV') = d_alpha
    z=a//2;s=4*(value(dV(z,z))[0]+value(dV(z+2,z+2))[0]);assert abs(value(d2n(z,z))[0]+value(d2p(z,z))[0]-s-value(da(z,z))[0])<1e-6;out[f'pn{a}']=s/1e3
mid=[r[6] for r in G if 60<=r[1]<=96];out['damid']=np.mean(mid)/1e3;out['damidmin'],out['damidmax']=min(mid)/1e3,max(mid)/1e3
out['bump']=(g[76][6]+g[80][6]-g[72][6]-g[84][6])/2e3;out['d2nmin']=min(r[2] for r in G if r[2]==r[2] and r[1]>=20)/1e3
out['rms']={m:float(np.sqrt(np.mean([(r[10+i]-r[6])**2 for r in G if 60<=r[1]<=96])))/1e3 for i,m in enumerate(MODEL)}
# 2 map of the alpha gap
save('alpha gap map.csv',[(nm(z,n),z,n,*value(da(z,n)),*[row(da(z,n),t=MODEL[m])[0] for m in MODEL]) for z in range(8,57,2) for n in range(8,83,2) if value(da(z,n))],['nucleus','Z','N','d_alpha','u',*MODEL])
# 3 additivity
MAG=[(8,8),(14,14),(20,20),(20,28),(28,28),(50,50),(82,126)];X=[]
for z,n in MAG+[(40,40),(28,40),(14,20),(40,50)]:
    X.append((nm(z,n) if z<57 else '208Pb',z,n,*value(da(z,n)),*value(da(z,n+2)),*value(da(z-2,n)),*value(rem(z,n)),*[row(rem(z,n),t=MODEL[m])[0] for m in MODEL],value(rem(z,n),LD)[0]))
save('additivity.csv',X,['nucleus','Z','N','d_alpha','u','proton ridge','u_p','neutron ridge','u_n','R_alpha','u_R',*MODEL,'liquid drop'])
x={r[0]:r for r in X};five=np.array([x[k][9] for k in ('16O','28Si','48Ca','56Ni','208Pb')])
for k in x:out['rem'+k],out['urem'+k]=x[k][9]/1e3,x[k][10]/1e3
out['remm'],out['rems'],out['remmax']=five.mean()/1e3,five.std(ddof=1)/1e3,abs(five).max()/1e3
fld=np.array([value(rem(*k),LD)[0] for k in FIVE]);out['remldlo'],out['remldhi'],out['gain'],out['ugain']=fld.max()/1e3,fld.min()/1e3,(five-fld).mean()/1e3,(five-fld).std(ddof=1)/1e3
for a,k in ((16,(8,8)),(28,(14,14)),(56,(28,28))):out[f'cusp{a}']=value(rem(*k),{i:(47e3/sum(i)*abs(i[1]-i[0]),0) for i in rem(*k)})[0]/1e3
out['remld100'],out['remld80']=value(rem(50,50),LD)[0]/1e3,value(rem(40,40),LD)[0]/1e3
k=rem(50,82);w=k[46,80];rest={i:v for i,v in k.items() if i!=(46,80)};v,u=value(rest)      # 132Sn: only 126Pd is missing
q=five/np.array([x[k][3] for k in ('16O','28Si','48Ca','56Ni','208Pb')]);e3,s3=expected(value(da(50,82))[0]*(1-q.mean()),50,82);out['Pd126k'],out['uPd126k']=(e3.mean()-v)/w,math.sqrt(u*u+s3**2+np.ptp(e3)**2/4);out['rem132']=[i/1e3 for i in e3];out['Pd126ext'],out['uPd126ext']=A26[46,80][:2]
out['rem132ext'],out['urem132ext']=(v+w*A26[46,80][0])/1e3,math.hypot(u,A26[46,80][1])/1e3
ridge=x['100Sn'][5]+x['100Sn'][7];out['ridge100']=ridge/1e3;out['ridge56']=(x['56Ni'][5]+x['56Ni'][7])/1e3
e3,s3=expected(ridge,50,50);m3=out['Qa104']*1e3+MA+M26[48,48][0]-ridge-e3;m=m3.mean();out['Sn1'],out['Sn2'],out['Sn3']=m3/1e3;out['rem100a'],out['rem100b'],out['rem100c']=e3/1e3;out['rem132c']=out['rem132'][2];out['rexp']=e3.mean()/1e3;out['urexp']=math.hypot(s3,np.ptp(e3)/2)/1e3
u=math.sqrt(s3**2+np.ptp(e3)**2/4+(out['uQa104']*1e3)**2+M26[48,48][1]**2+value(da(50,52))[1]**2+value(da(48,50))[1]**2)
out['Sn'],out['uSn']=m/1e3,u/1e3;out['SnAME'],out['uSnAME']=M26[50,50][0]/1e3,M26[50,50][1]/1e3;out['SnM']={k:MODEL[k][50,50][0]/1e3 for k in MODEL}
# 4 Wigner coefficient
Wd=[]
for z in range(8,52,2):
    v=value(W(z),MIR);Wd.append((nm(z,z),2*z,v[0],v[1],v[0]*2*z/1e3,v[1]*2*z/1e3,'mirror mass' if value(W(z)) is None else 'measured',*[row(W(z),t=MODEL[m])[0]*2*z/1e3 for m in MODEL]))
save('Wigner coefficient.csv',Wd,['nucleus','A','W','u','A*W (MeV)','u(A*W)','proton-rich mass',*['A*W '+m for m in MODEL]])
w={r[1]:r for r in Wd};s1=np.array([w[a][4] for a in range(20,80,4)]);s2=np.array([w[a][4] for a in range(80,100,4)])
out['W1'],out['W1s'],out['W2'],out['W2s'],out['W2u']=s1.mean(),s1.std(ddof=1),s2.mean(),s2.std(ddof=1),math.sqrt(sum(w[a][5]**2 for a in range(80,100,4)))/5
out['W2corr']=2*np.mean([b(2*z-2)[1]*.25*2*z/1e3 for z in range(40,50,2)])            # all five slopes wrong by the same amount
a=np.arange(20,100,4);y=np.log([w[i][2]/1e3 for i in a]);p=np.polyfit(np.log(a),y,1);rg=np.random.default_rng(1);bs=[np.polyfit(np.log(a[i]),y[i],1)[0] for i in rg.integers(0,len(a),(20000,len(a)))]
out['Wpow'],out['Wpowlo'],out['Wpowhi']=-p[0],*np.percentile([-q for q in bs],[2.5,97.5]);out['Wmod']={m:float(np.mean([w[i][7+j] for i in range(60,100,4)])) for j,m in enumerate(MODEL)};out['Wmodall']={m:float(np.mean([value(W(i//2),t)[0]*i/1e3 for i in range(60,100,4)])) for m,t in MODEL_ALL.items()}
for i in (56,76,80,84,88,92,96,100):out[f'W{i}A'],out[f'uW{i}A']=w[i][4],w[i][5]
out['Wexp6096']=float(np.mean([w[i][4] for i in range(60,100,4)]))
# 5 isospin rungs and the d term
L=[]
for z in range(13,43,2):
    q,lo,hi=value(rung(z,z)),value(rung(z-2,z)),value(rung(z,z+2));ref=(lo[0]+hi[0])/2 if lo and hi else np.nan
    if not q:continue
    t1=q[0]+T1[z] if z in T1 else np.nan;t0=q[0]+T0[z] if z in T0 else np.nan;we=np.interp(2*z,list(w),[w[i][2] for i in w])
    L.append((nm(z,z),2*z,t1,t1*2*z/1e3,t0,ref,t0-ref,(t0-ref)/we,q[1]))
save('isospin rungs.csv',L,['nucleus','A','Lambda1','A*Lambda1 (MeV)','Lambda0','P2 (mean of A-2 and A+2)','d','d/W','u'])
l={r[1]:r for r in L};out['law'],out['laws']=LAW[0]/1e3,LAW[1]/1e3
for i in (58,62,66,74,78,82):out[f'L1_{i}'],out[f'L1A_{i}'],out[f'P2_{i}']=l[i][2]/1e3,l[i][3],l[i][5]/1e3
dw=[r[7] for r in L if r[7]==r[7]];out['dWn'],out['dWm'],out['dWlo'],out['dWhi']=len(dw),float(np.mean(dw)),min(dw),max(dw)
for i in (58,78,82):out[f'dW{i}'],out[f'd{i}']=l[i][7],l[i][6]/1e3
save('pair staggering at constant N-Z.csv',[(k,nm(z,z+k),2*z+k,*value(rung(z,z+k))) for k in (0,2,4,6) for z in range(11,50,2) if value(rung(z,z+k))],['N-Z','nucleus','A','P','u'])
gap=[(l[i][5]-l[i][2])/1e3 for i in (62,66,74,78,82)];out['pairgain'],out['pglo'],out['pghi']=float(np.mean(gap)),min(gap),max(gap)
# T(T+x): T=2 from the N-Z=4 isobar, T=1 from the rungs
TX=[]
for z in range(14,50,2):
    a=2*z;r1=[r[1] for r in RUNG1 if abs(r[0]-a)==2]
    r1=[value(rung(q,q))[0]+T1[q] for q in (z-1,z+1) if q in T1 and value(rung(q,q))]
    if (z-2,z+2) not in M26 or (z,z) not in M26:continue
    e1=np.mean(r1) if len(r1)==2 else LAW[0]/a;bb,cc=(b(a)[0] if a>=40 else np.interp(a,B[:,0],B[:,2])),c(a)[0]
    old=M26[z-2,z+2][0]-2*bb-4*cc-M26[z,z][0];e2,u2=(T2[a],0.) if a in T2 else (M26[z-2,z+2][0]-2*bb-4*cc*CQM-M26[z,z][0],4*cc*CQS);u1=0. if len(r1)==2 else LAW[1]/a
    r=e2/e1;ur=r*math.hypot(u2/e2,u1/e1);TX.append((nm(z,z),a,e1,e2,r,(4-r)/(r-2),e2*a/6e3,'measured' if len(r1)==2 else 'law','measured' if a in T2 else 'analog nucleus',ur,old-e2,u2))
save('isospin parameter x.csv',TX,['nucleus','A','E(T=1)-E(T=0)','E(T=2)-E(T=0)','ratio','x','A*E2/6 (MeV)','T=1 rung','T=2 state','u(ratio)','triplet curvature minus this (keV)','u(E2)'])
OD=[]                                                          # odd A: ratio of the excitation energies of T=5/2 and T=3/2
for a in range(61,96,2):
    z0=(a-1)//2;k=[(z0-t,a-z0+t) for t in (0,1,2)]
    if any(i not in M26 for i in k):continue
    e=[M26[k[j]][0]-M26[k[0]][0]-j*b(a)[0]-c(a)[0]*((j+.5)**2-.25) for j in (1,2)];OD.append((e[1]/e[0],e[0]*a/3e3))
OD=np.array(OD);out['oddn'],out['oddr'],out['oddrs'],out['oddk'],out['oddks']=len(OD),OD[:,0].mean(),OD[:,0].std(ddof=1),OD[:,1].mean(),OD[:,1].std(ddof=1)
out['cq'],out['ucq']=CQM,CQS;out['t2old']=float(np.mean([abs(r[10]) for r in TX if 44<=r[1]<=60]));q=[r[6] for r in TX if 60<=r[1]<=96];out['kap2s']=float(np.std(q,ddof=1));q=[r[4] for r in TX if 60<=r[1]<=96];out['ratm'],out['ratlo'],out['rathi']=float(np.mean(q)),min(q),max(q);out['uratsys']=float(np.mean([r[9] for r in TX if 64<=r[1]<=96]))
xx=[r[5] for r in TX if 60<=r[1]<=96];out['xmed'],out['xlo'],out['xhi']=float(np.median(xx)),min(xx),max(xx)
# 6 isospin symmetry and predicted masses
C=[]
for z in range(5,50,2):
    if all(k in A26 for k in ((z-1,z+1),(z,z),(z+1,z-1))) and (z in T1):
        t=[A26[k] for k in ((z-1,z+1),(z+1,z-1),(z,z))];e=any(q[2] for q in t);v=triplet(z,{k:v[:2] for k,v in A26.items()});C.append((nm(z,z),2*z,*v,'extrapolated' if e else 'measured'))
save('triplet curvature.csv',C,['nucleus','A','c','u','input']);cc={r[1]:r for r in C}
for i in (74,82,86,90,94,98):out[f'c{i}'],out[f'uc{i}']=cc[i][2],cc[i][3]
mc=[r[2] for r in C if r[4]=='measured'];out['cn'],out['clo'],out['chi']=len(mc),min(mc),max(mc);out['cfit98']=c(98)[0];out['crms']=CRMS;out['brms']=BRMS
# blind test: only data up to A = 67 are used, and the heavier measured nuclei are predicted
h=B[(B[:,0]>=20)&(B[:,0]<=67)];h4=h[h[:,0]>=40];u23=lambda a:a**(2/3);zz=lambda a:(a-1)/a**(1/3)
bf=[(f_,np.polyfit(f_(q[:,0]),q[:,2],1)) for q in (h,h4) for f_ in (u23,zz)];ct=CT[CT[:,0]<=66];cb=np.polyfit(ct[:,0],ct[:,1],1);lw=np.mean([r[0]*r[1] for r in RUNG1 if r[0]<=66]);T=[]
for z in (37,39,41):
    a=2*z;v1=M26[z-1,z+1][0]-np.mean([np.polyval(q,f_(a)) for f_,q in bf])-np.polyval(cb,a);v2=(M26[z-1,z-1][0]+M26[z+1,z+1][0])/2+lw/a;T.append((nm(z,z),a,v1-M26[z,z][0],v2-M26[z,z][0],(v1+v2)/2-M26[z,z][0]))
save('blind test.csv',T,['nucleus','A','analog minus measured','ladder minus measured','mean minus measured']);out['blmax']=max(abs(r[4]) for r in T);out['blone']=max(max(abs(r[2]),abs(r[3])) for r in T);print(T)
F=[];test=[]
for z in range(31,50,2):
    an,la,am=analog(z),ladder(z),A26[z,z];wt=[1/an[1]**2,1/la[1]**2 if z!=49 else 0];mu=(wt[0]*an[0]+wt[1]*la[0])/sum(wt);um=max(1/math.sqrt(sum(wt)),0)
    F.append((nm(z,z),2*z,*an,*la,mu,um,am[0],am[1],'extrapolated' if am[2] else 'measured',QEC(z,mu),halflife(z,mu),halflife(z,am[0]),*(HALF.get(z,(np.nan,np.nan)))))
    if not am[2]:test.append(mu-am[0])
rt=float(np.sqrt(np.mean(np.square(test))));out['testn'],out['testrms'],out['testmax']=len(test),rt,float(max(np.abs(test)))
F=[(*r[:7],max(r[7],out['blone'] if r[1]==98 else out['blmax']),*r[8:]) for r in F]          # not smaller than the largest miss of the blind test
save('odd-odd N=Z masses.csv',F,['nucleus','A','analog','u_analog','ladder','u_ladder','adopted','u_adopted','AME2026','u_AME2026','AME2026 type','Q_EC adopted','T1/2 adopted (ms)','T1/2 AME2026 (ms)','T1/2 measured (ms)','u_T1/2'])
f={r[1]:r for r in F}
for i in (70,86,90,94,98):
    r=f[i];out.update({f'an{i}':r[2],f'uan{i}':r[3],f'la{i}':r[4],f'ula{i}':r[5],f'ad{i}':r[6],f'uad{i}':r[7],f'am{i}':r[8],f'uam{i}':r[9],f'sh{i}':(r[8]-r[6])/1e3,f'Q{i}':r[11]/1e3,f't{i}':r[12],f'tA{i}':r[13],f'tm{i}':r[14],f'utm{i}':r[15]})
from scipy.optimize import brentq
for z in (43,45,47,49):
    t,u=HALF[z];q=lambda x:brentq(lambda m:halflife(z,m)-x,M26[z-1,z+1][0]+6e3,M26[z-1,z+1][0]+2e4);out[f'mh{2*z}'],out[f'umh{2*z}']=q(t),(q(t-u)-q(t+u))/2
out['kap1'],out['kap2']=out['law']/2,float(np.mean([r[6] for r in TX if 60<=r[1]<=96]))
Y=[]
for z in range(30,51):
    for t in (1,2):
        n=z-t
        if (n,z) in M26 and (z,n) in A26 and z+n>=59:v=mirror(z,n);k=A26[z,n];Y.append((nm(z,n),z,n,*v,k[0],k[1],'extrapolated' if k[2] else 'measured'))
save('proton-rich masses from mirror nuclei.csv',Y,['nucleus','Z','N','mirror value','u','AME2026','u_AME2026','type']);yy={r[0]:r for r in Y}
for k in ('78Zr','82Mo','86Ru','90Pd','94Cd','98Sn','95Cd','97In','99Sn'):out['mi'+k],out['umi'+k],out['ma'+k]=yy[k][3],yy[k][4],yy[k][5]
me=[r[3]-r[5] for r in Y if r[7]=='measured'];ex=[r[3]-r[5] for r in Y if r[7]!='measured' and r[1]-r[2]==2 and r[1]%2==0];out['mirn'],out['mirrms'],out['mirexlo'],out['mirexhi'],out['mirexn']=len(me),float(np.sqrt(np.mean(np.square(me)))),min(ex),max(ex),len(ex)
# 7 last proton with last neutron: even-even and odd-odd
V=[]
for z in range(10,50):
    if z%2==0:
        v=value(dV(z,z),MIR);src='measured' if value(dV(z,z)) else 'mirror mass'
    else:
        t=dict(M26)
        for k in ((z,z-1),):
            if k not in t and (k[1],k[0]) in M26:t[k]=mirror(*k)
        if (z,z) not in t and z in (43,45,47,49):t[z,z]=(f[2*z][6],f[2*z][7])
        if (z,z) in t:t[z,z]=(t[z,z][0]+0*T1.get(z,0),t[z,z][1])
        v=value(dV1(z,z),t);src='measured' if value(dV1(z,z)) else 'mirror mass'
    if v:V.append((nm(z,z),2*z,'even-even' if z%2==0 else 'odd-odd',*v,src))
save('proton-neutron double difference.csv',V,['nucleus','A','type','dVpn','u','input']);vv={r[1]:r for r in V}
for i in (62,66,74,78,82,76,80,96):out[f'V{i}'],out[f'uV{i}']=vv[i][3]/1e3,vv[i][4]/1e3
# 8 mirror slopes
save('mirror slopes.csv',[(int(r[0]),int(r[1]),r[2],r[3],b(r[0])[0],r[2]-b(r[0])[0]) for r in B if r[0]>=20],['A','2T','b','u','smooth b','difference'])
# 9 alpha and proton capture energies at the waiting points
E=[]
for z in range(28,50,2):
    q=lambda k:M26.get(k) or mirror(*k)
    i=M26[z,z];p1=q((z+1,z)) if (z+1,z) in M26 or (z,z+1) in M26 else (np.nan,np.nan);p2=q((z+2,z)) if (z+2,z) in M26 or (z,z+2) in M26 else (np.nan,np.nan)
    E.append((nm(z,z),2*z,i[0]+MH-p1[0],math.hypot(i[1],p1[1]),'measured' if (z+1,z) in M26 else 'mirror',i[0]+2*MH-p2[0],math.hypot(i[1],p2[1]),'measured' if (z+2,z) in M26 else 'mirror',M26[z-2,z-2][0]+MA-i[0],math.hypot(M26[z-2,z-2][1],i[1])))
save('capture energies.csv',E,['waiting point','A','Sp(Z+1,N)','u','input','S2p(Z+2,N)','u2','input2','S_alpha','u_alpha']);ee={r[1]:r for r in E}
for i in (64,68,72,76,80,84):out[f'sp{i}'],out[f'usp{i}'],out[f's2p{i}'],out[f'us2p{i}']=ee[i][2]/1e3,ee[i][3]/1e3,ee[i][5]/1e3,ee[i][6]/1e3
out['sa84'],out['usa84']=ee[84][8]/1e3,ee[84][9]/1e3
# 10 shape of the cusp: A * dVpn along N-Z, mean of Z=30-46, and the part above N-Z=4 and 6
H=[];shape=lambda t,k:float(np.mean([value(dV(z,z+k),t)[0]*(2*z+k)/1e3 for z in range(30,48,2)]))
for n_,t in (('AME2026',MIR),*MODEL_ALL.items()):
    v=[shape(t,k) for k in (0,2,4,6)];g0=(v[2]+v[3])/2;H.append((n_,*v,v[0]-g0,v[1]-g0,v[0]-g0+2*(v[1]-g0)))
save('shape of the cusp.csv',H,['source','N-Z=0','N-Z=2','N-Z=4','N-Z=6','excess at 0','excess at 2','total excess (0, +2, -2)']);h={r[0]:r for r in H};out['cs0'],out['cs2'],out['cst']=h['AME2026'][5:8];out['cst_']={k:h[k][7] for k in MODEL_ALL};out['cs0_']={k:h[k][5] for k in MODEL_ALL}
# 11 all models: masses and filters
Z_=[]
for n_,t in MODEL_ALL.items():
    k=[i for i in M26 if 28<=i[0]<=50 and 0<=i[1]-i[0]<=4 and i in t];e=[i for i in k if i[0]==i[1] and i[0]%2==0];a=[i for i in range(30,50,2)]
    Z_.append((n_,float(np.sqrt(np.mean([(t[i][0]-M26[i][0])**2 for i in k])))/1e3,float(np.mean([t[i][0]-M26[i][0] for i in e]))/1e3,float(np.sqrt(np.mean([(value(da(z,z),t)[0]-value(da(z,z))[0])**2 for z in a])))/1e3,out['Wmodall'][n_],h[n_][7]/h['AME2026'][7],float(np.mean([value(rem(*i),t)[0] for i in FIVE[1:]]))/1e3,t[50,50][0]/1e3,'yes' if n_ in MODEL else 'no'))
save('all mass models.csv',Z_,['model','rms mass (MeV)','mean deviation at N=Z (MeV)','rms alpha gap (MeV)','A*W (MeV)','total cusp relative to AME2026','mean remainder (MeV)','mass excess of 100Sn (MeV)','newest version'])
(P/'results/numbers.json').write_text(json.dumps(out,indent=1,default=float),encoding='utf8')
for k in ('da40','da56','da80','da100','uda100','da100diag','damid','bump','d2nmin','pn56','rms','remm','rems','remmax','rem100Sn','urem100Sn','Sn','uSn','W1','W1s','W2','W2s','W2corr','Wpow','Wpowlo','Wpowhi','Wmod','Wexp6096','law','laws','dWn','dWm','dWlo','dWhi','pairgain','pglo','pghi','xmed','xlo','xhi','clo','chi','testn','testrms','testmax','brms','crms','mirn','mirrms','mirexlo','mirexhi'):print(k,out[k] if isinstance(out[k],dict) else round(out[k],3))
print(pd.DataFrame(F)[[0,2,3,4,5,6,7,8,9,12,13,14]].round(0).to_string());print(pd.DataFrame(V).round(0).to_string());print(pd.DataFrame(E).round(0).to_string());print(pd.DataFrame(TX).round(2).to_string())
