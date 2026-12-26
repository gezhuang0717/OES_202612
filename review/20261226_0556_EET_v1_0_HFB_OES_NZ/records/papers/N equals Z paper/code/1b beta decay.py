"""Beta decay near N = Z, second part of the analysis. Run after script 1:  python "1b beta decay.py"
Results: tables in ../data and all numbers of the text in ../results/numbers beta.json. Input: AME2026 masses, NUBASE2026 half-lives and the published
Gamow-Teller data listed below (each with its source). Random numbers have a fixed seed, so a second run gives the same values.
 A  strength seen in the half-life, S = 2*FT/(f t), and its lower limit |N-Z| or 2 (Fermi strength)
 B  masses and mass limits from half-lives
 C  T = 0 term at A = 94 from the measured 7+ state of 94Ag
 D  energies of Gamow-Teller states, blind test and mass of 100Sn
 E  B(GT) of 100Sn as a function of its mass, combined value, hindrance along N = 50
 F  smallest Gamow-Teller strength of even-even N = Z nuclei
 G  Fermi and Gamow-Teller strengths of 62Ge and 70Kr with the new masses
 H  shell gap at N = 50 with both masses of 100Sn"""
import json
from scipy.optimize import brentq
from masses import *
out={};rng=np.random.default_rng(20261224);D=P/'data';NM=json.loads((P/'results/numbers.json').read_text(encoding='utf8'))
nm=lambda z,n:f'{z+n}{EL[z]}'
def save(n,r,c):pd.DataFrame(r,columns=c).round(5).to_csv(D/n,index=False,encoding='utf-8-sig')
def spread(fn,*par,n=600):
    """Median and 68% interval of fn for independent normal errors; par = (value, sd), ..."""
    x=[np.full(n,v) if not s else rng.normal(v,s,n) for v,s in par];y=np.array([fn(*q) for q in zip(*x)]);a,b_,c_=np.percentile(y,[15.865,50,84.135]);return b_,c_-b_,b_-a
GA2=1.2754**2
# half-lives of ground states and of the 0+ T=1 states, NUBASE2026
UN={'s':1,'ms':1e-3,'us':1e-6,'m':60,'h':3600,'d':86400};HL={}
for l in (R/'LD2026/input/nubase_1.mas26').read_text(errors='replace').splitlines():
    if l.startswith('#') or not l[:3].strip().isdigit() or l[7]!='0':continue
    try:HL[int(l[4:7]),int(l[:3])-int(l[4:7])]=(float(l[69:78])*UN[l[78:80].strip()],float(l[81:88].strip() or 0)*UN[l[78:80].strip()])          # limits and estimates (#) fail here and are left out
    except (ValueError,KeyError):pass
# ---------------------------------------------------------------- A strength in the half-life
SFT=.01                                                               # 1%: scatter of the superallowed ft values and radiative corrections
def strength(z,n,mass=None,eias=0.):
    p=mass or A26[z,n][:2];d=A26[z-1,n+1];t,ut=HL[z,n];q=p[0]-d[0]-eias;uq=math.hypot(p[1],d[1])
    v,u,l=spread(lambda q_,t_:2*FT/(rate(q_,z,z+n)*max(t_,t/20)),(q,uq),(t,ut));return v,math.hypot(u,SFT*v),math.hypot(l,SFT*v),q/1e3,uq/1e3
S=[];PRED={(z,z):(NM[f'ad{2*z}'],NM[f'uad{2*z}']) for z in (43,45,47,49)}
for tz2 in (1,0,2):
    for z in range(20,51):
        n=z-tz2
        if (z,n) not in HL or (z,n) not in A26 or (z-1,n+1) not in A26 or (tz2==0 and z%2==0) or (tz2==2 and z%2):continue
        if HL[z,n][0]<1e-3 or (z,n)==(29,29):continue                  # proton emitters; the ground state of 58Cu has T=0
        fl=2 if tz2!=1 else 1;ei=202.99 if (z,n)==(30,28) else 0.      # analog state of 58Zn in 58Cu
        a=A26[z,n];w=strength(z,n,None,ei);S.append((nm(z,n),z,n,-tz2/2,fl,*w,HL[z,n][0]*1e3,HL[z,n][1]*1e3,'extrapolated' if a[2] or A26[z-1,n+1][2] else 'measured',(w[0]-fl)/GA2,w[1]/GA2,w[2]/GA2))          # 70Kr: measured, but its daughter 70Br is extrapolated
        if a[2]:
            k=PRED.get((z,n)) or (mirror(z,n) if (n,z) in M26 else None)
            if k:w=strength(z,n,k,ei);S.append((nm(z,n),z,n,-tz2/2,fl,*w,HL[z,n][0]*1e3,HL[z,n][1]*1e3,'this work',(w[0]-fl)/GA2,w[1]/GA2,w[2]/GA2))
save('beta strength in half-lives.csv',S,['nucleus','Z','N','Tz','Fermi strength','S','u+','u-','Q_EC (MeV)','u_Q','T1/2 (ms)','u_T','mass','effective B(GT)','uB+','uB-'])
s_={(r[0],r[12]):r for r in S}
for n in ('38Ca','42Ti','46Cr','50Fe','54Ni','58Zn','62Ge','66Se','74Sr','41Sc','59Zn','63Ge','67Se','71Kr','75Sr','77Y','78Y','82Nb'):
    if (n,'measured') in s_:r=s_[n,'measured'];out['S'+n],out['uS'+n]=r[5],max(r[6],r[7]);out['G'+n],out['uG'+n]=r[13],max(r[14],r[15])
for n in ('70Kr','70Br'):
    for t in ('measured','extrapolated'):
        if (n,t) in s_:r=s_[n,t];out['S'+n],out['uS'+n]=r[5],max(r[6],r[7]);out['G'+n],out['uG'+n]=r[13],max(r[14],r[15])
for n in ('86Tc','90Rh','94Ag','98In'):
    for t,k in (('extrapolated','SA'),('this work','SW')):r=s_[n,t];out[k+n[:2]],out['u'+k+n[:2]]=r[5],max(r[6],r[7])
q=[r for r in S if r[12]=='measured'];out['Sn_all']=len(q);out['Sbelow']=sum(r[5]+2*r[6]<r[4] for r in q);out['Smirlo'],out['Smirhi']=min(r[5] for r in q if r[3]==-.5 and r[1]>=30),max(r[5] for r in q if r[3]==-.5 and r[1]>=30)
# ---------------------------------------------------------------- B masses from half-lives
MB=[]
for z in (39,41,43,45,47,49):
    t,u=HL[z,z];d=M26[z-1,z+1];m_=lambda x:brentq(lambda e:FT/rate(e,z,2*z)-x,5e3,18e3)+d[0]
    v=m_(t);e=math.sqrt(((m_(t-u)-m_(t+u))/2)**2+d[1]**2+(m_(t/1.01)-v)**2);MB.append((nm(z,z),2*z,'equality',v,e,v+1.645*e));out[f'mb{2*z}'],out[f'umb{2*z}']=v,e
    k=(z,z) in M26 and M26[z,z] or PRED[z,z];out[f'tb{2*z}']=FT*1e3/rate(k[0]-d[0],z,2*z);out[f'utb{2*z}']=abs(FT*1e3/rate(k[0]+k[1]-d[0],z,2*z)-FT*1e3/rate(k[0]-k[1]-d[0],z,2*z))/2
    out[f'db{2*z}']=(v-k[0])/math.hypot(e,k[1])
for z,n,fl in ((46,45,1),(48,47,1),(49,48,1),(50,49,1)):
    t,u=HL[z,n];d=M26[z-1,n+1];x=t-1.645*u;q=brentq(lambda e:2*FT/(rate(e,z,z+n)*x)-fl,2e3,2.2e4);MB.append((nm(z,n),z+n,'upper limit',np.nan,np.nan,d[0]+q+1.645*d[1]))
save('masses from half-lives.csv',MB,['nucleus','A','type','mass excess (keV)','u','upper limit 95% (keV)'])
for r in MB:
    if r[2]!='equality':out['lim'+r[0]]=r[5]
# Coulomb trend of the decay energies of the T=1 states, second-order polynomial in A^(2/3)
CQ=np.array([(2*z,(M26[z,z][0]+T1[z]-M26[z-1,z+1][0])/1e3) for z in range(29,43,2) if (z,z) in M26 and z in T1]);kq=np.polyfit(CQ[:,0]**(2/3),CQ[:,1],2)
for a in (86,90,94,98):out[f'qc{a}']=float(np.polyval(kq,a**(2/3)))
# ---------------------------------------------------------------- C 94Ag: 7+ mass of arXiv:2611.34355
m7=(-52496.,math.hypot(28,30));p,q=M26[46,46],M26[48,48];L7=m7[0]-(p[0]+q[0])/2;uL=math.sqrt(m7[1]**2+(p[1]**2+q[1]**2)/4)
P2=lambda z:value(rung(z,z+2));k=[P2(45),P2(47)];mP=(k[0][0]+k[1][0])/2;uP=math.hypot(k[0][1],k[1][1])/2
W94=NM['W2']/94*1e3                                                    # Wigner coefficient, mean of 80Zr to 96Cd
out.update(L94=L7,uL94=uL,P94=mP,uP94=uP,d94=L7-mP,ud94=math.hypot(uL,uP),W94=W94,dW94=(L7-mP)/W94,udW94=math.hypot(uL,uP)/W94,ex94=m7[0]-NM['ad94'],uex94=math.hypot(m7[1],NM['uad94']))
# ---------------------------------------------------------------- D energies of Gamow-Teller states
# nucleus, Z, N, B(GT), u, centroid E_X (MeV) in the daughter: Batist et al., Eur. Phys. J. A 46, 45 (2010), Table; energies of the strength seen in beta decay
BAT=[('108Sn',50,58,1.33,.05,.73),('106Sn',50,56,2.12,.20,1.12),('105Sn',50,55,2.63,.35,3.76),('104Sn',50,54,2.7,.3,1.40),('103Sn',50,53,3.4,.5,4.11),('102Sn',50,52,4.2,.8,1.78),('106In',49,57,1.4,.3,5.43),('105In',49,56,1.7,.2,3.35),('104In',49,55,2.1,.3,5.94),('103In',49,54,2.4,.3,3.81),('102In',49,53,4.7,1.,6.41),('100In',49,51,3.9,.9,6.54),('102Cd',48,54,1.55,.16,.91),('100Cd',48,52,2.29,.26,1.23),('98Cd',48,50,2.90,.22,1.85),('100Ag',47,53,1.7,.2,5.72),('98Ag',47,51,2.7,.4,6.05),('97Ag',47,50,2.97,.40,4.21),('98Pd',46,52,1.22,.12,.68),('96Pd',46,50,2.12,.16,1.26),('94Ru',44,50,1.05,.15,.74)]
def row(z,n):
    a=z+n;return [1,(n-z)/a,(z-1)/a**(1/3)-49/100**(1/3),(z%2),(n%2)]
G=[]
for t,z,n,b_,u,ex in BAT:
    if (z,n) in M26 and (z-1,n+1) in M26:q=(M26[z,n][0]-M26[z-1,n+1][0])/1e3;G.append((t,z,n,b_,u,ex,q,math.hypot(M26[z,n][1],M26[z-1,n+1][1])/1e3,ex-q))
Gd=pd.DataFrame(G,columns=['nucleus','Z','N','B(GT)','u','E_X (MeV)','Q_EC (MeV)','u_Q','E_GT']);I=(Gd.N-Gd.Z)/(Gd.N+Gd.Z)
def fit(sel):
    X=np.array([row(z,n) for z,n in zip(Gd.Z[sel],Gd.N[sel])]);y=Gd.E_GT[sel].values;k,*_=np.linalg.lstsq(X,y,rcond=None);r=y-X@k;s=math.sqrt((r@r)/(len(y)-X.shape[1]));C=np.linalg.inv(X.T@X)
    def pre(z,n):x=np.array(row(z,n));return float(x@k),float(s*math.sqrt(1+x@C@x))
    return k,s,pre
k,s,pre=fit(np.ones(len(Gd),bool));out['gtk']=[float(x) for x in k];out['gtn'],out['gtrms']=len(Gd),s;out['egt'],out['uegt']=-pre(50,50)[0],pre(50,50)[1]
Gd['fit']=[pre(z,n)[0] for z,n in zip(Gd.Z,Gd.N)]
VAR=[out['egt']]
for sel in ((Gd.Z%2==0)&(Gd.N%2==0),I<.065,Gd.Z>=48,Gd.N<=54):
    X=np.array([row(z,n) for z,n in zip(Gd.Z[sel],Gd.N[sel])]);c=[j for j in range(5) if j<3 or X[:,j].std()>0];kk=np.linalg.lstsq(X[:,c],Gd.E_GT[sel].values,rcond=None)[0];VAR.append(-float(np.array(row(50,50))[c]@kk))
out['egtlo'],out['egthi']=min(VAR),max(VAR);out['uegt']=math.hypot(out['uegt'],float(np.std(VAR)))
far=(I>=.035).values;kb,sb,pb=fit(far);BT=[(Gd.nucleus[i],Gd.E_GT[i],*pb(Gd.Z[i],Gd.N[i])) for i in range(len(Gd)) if not far[i]];out['btn'],out['btmax'],out['btrms']=len(BT),max(abs(r[1]-r[2]) for r in BT),float(np.sqrt(np.mean([(r[1]-r[2])**2 for r in BT])));out['btfit']=int(far.sum())
Gd['blind prediction']=[dict((r[0],r[2]) for r in BT).get(n,np.nan) for n in Gd.nucleus];Gd.round(4).to_csv(D/'Gamow-Teller energies.csv',index=False,encoding='utf-8-sig')
In=M26[49,51];E1,uE1=2.76,.03           # 1+ state of 100In: gamma cascade of Lubos et al. (2019) with 30(30) keV for the unseen transition
out['mgt']=In[0]/1e3+E1+out['egt'];out['umgt']=math.sqrt((In[1]/1e3)**2+uE1**2+out['uegt']**2)
# ---------------------------------------------------------------- E B(GT) of 100Sn
T100=HL[50,50];qec=lambda m:m*1e3-In[0]
def bgt(m,t=T100[0]):return KGT/(rate(qec(m)-E1*1e3,50,100)*t)
w=[1/NM['uSn']**2,1/out['umgt']**2];out['mcomb'],out['umcomb']=(w[0]*NM['Sn']+w[1]*out['mgt'])/sum(w),1/math.sqrt(sum(w));out['Dcomb']=(out['mcomb']-NM['SnAME'])/math.hypot(out['umcomb'],NM['uSnAME'])
EST=[('AME2026 (beta decay 2012)',NM['SnAME'],NM['uSnAME']),('beta decay 2019',In[0]/1e3+7.69,.16),('additivity',NM['Sn'],NM['uSn']),('Gamow-Teller energies',out['mgt'],out['umgt']),('mean of the two mass estimates',out['mcomb'],out['umcomb'])];SN=[]
for t,v,u in EST:x=spread(bgt,(v,u),T100);SN.append((t,v,u,(qec(v)-E1*1e3)/1e3-1.022,*x,160/9/x[0]))
save('tin-100.csv',SN,['source','mass excess (MeV)','u','positron endpoint (MeV)','B(GT)','u+','u-','hindrance'])
for r,k in zip(SN,('A','L','X','G','C')):out['B'+k],out['uB'+k+'p'],out['uB'+k+'m'],out['uB'+k],out['h'+k]=r[4],r[5],r[6],max(r[5],r[6]),r[7]
out['bsp']=160/9;out['bx']=[[float(x),float(bgt(x))] for x in np.arange(-57.8,-55.99,.05)]
H5=[]
for n,z in (('94Ru',44),('96Pd',46),('98Cd',48)):r=Gd[Gd.nucleus==n].iloc[0];sp=160/9*(z-40)/10;H5.append((n,z,sp,r['B(GT)'],r.u,sp/r['B(GT)']));out['h'+n]=sp/r['B(GT)']
save('hindrance at N=50.csv',H5+[('100Sn',50,160/9,out['BC'],out['uBC'],out['hC'])],['nucleus','Z','extreme single-particle B(GT)','B(GT)','u','hindrance'])
# ---------------------------------------------------------------- F smallest Gamow-Teller strength of even-even N=Z nuclei
MI=[]
for z in range(32,52,2):
    if (z,z) not in HL:continue
    p,d=M26[z,z],A26[z-1,z+1];x=spread(lambda q_,t_:KGT/(rate(q_,z,2*z)*t_),((p[0]-d[0]),math.hypot(p[1],d[1])),HL[z,z]);MI.append((nm(z,z),2*z,(p[0]-d[0])/1e3,math.hypot(p[1],d[1])/1e3,HL[z,z][0],HL[z,z][1],*x))
save('smallest Gamow-Teller strength.csv',MI,['nucleus','A','Q_EC (MeV)','u_Q','T1/2 (s)','u_T','smallest B(GT)','u+','u-'])
for r in MI:out[f'min{r[1]}'],out[f'umin{r[1]}'],out[f'Qee{r[1]}']=r[6],max(r[7],r[8]),r[2]
# ---------------------------------------------------------------- G 62Ge and 70Kr
g=lambda p,d:((A26[p][0]-A26[d][0]),math.hypot(A26[p][1],A26[d][1]))
q62,q70=g((32,30),(31,31)),g((36,34),(35,35));t62,t70=(.0735,.0001),(.04519,.00014);RR=[]
for n,z,a,q,t,ex,br,ub,kind in (('62Ge',32,62,q62,t62,0,.853,.003,'F'),('62Ge',32,62,q62,t62,571.3,.034,.001,'GT'),('70Kr',36,70,q70,t70,0,.73,.03,'F'),('70Kr',36,70,q70,t70,933.5,.018,.002,'GT'),('70Kr',36,70,q70,t70,1119.8,.078,.004,'GT'),('70Kr',36,70,q70,t70,2305.5,.052,.003,'GT'),('70Kr (Q of the publication)',36,70,(10325.,201.),t70,0,.73,.03,'F'),('70Kr (Q of the publication)',36,70,(10325.,201.),t70,1119.8,.078,.004,'GT')):
    x=spread(lambda q_,t_,b_:(6144.5 if kind=='F' else KGT)*b_/(rate(q_-ex,z,a)*t_),q,t,(br,ub));RR.append((n,ex,kind,q[0]/1e3,q[1]/1e3,br,ub,*x))
save('strengths of 62Ge and 70Kr.csv',RR,['decay','level (keV)','type','Q_EC (MeV)','u_Q','feeding','u','strength','u+','u-'])
for r,k in zip(RR,('F62','G62','F70','G70a','G70b','G70c','F70old','G70old')):out[k],out['u'+k]=r[7],max(r[8],r[9])
out['Q62'],out['uQ62'],out['Q70'],out['uQ70']=q62[0]/1e3,q62[1]/1e3,q70[0]/1e3,q70[1]/1e3
# ---------------------------------------------------------------- H shell gap at N=50 for both masses
gp=lambda z,t=M26:t[z,50][0]-2*t[z,52][0]+t[z,54][0]
gg=[(z,gp(z)/1e3) for z in range(42,50,2)];out['gapfit']=float(np.polyval(np.polyfit([q[0] for q in gg],[q[1] for q in gg],1),50));t=dict(M26);out['gapA']=gp(50)/1e3
t[50,50]=(out['mcomb']*1e3,0);out['gapC']=gp(50,t)/1e3;out['gapjump']=out['gapC']-gg[-1][1];out['gapCd']=gg[-1][1]
save('gap above N=50.csv',[(nm(z,50),z,v) for z,v in gg]+[('100Sn with AME2026',50,out['gapA']),('100Sn with the mean estimate',50,out['gapC'])],['nucleus','Z','ME(N=50)-2ME(52)+ME(54) (MeV)'])
(P/'results/numbers beta.json').write_text(json.dumps(out,indent=1,default=float),encoding='utf8')
if __name__=='__main__':
    pd.set_option('display.width',220)
    print(pd.DataFrame(S)[[0,3,4,5,6,7,8,9,12,13,14]].round(3).to_string());print(pd.DataFrame(MB).round(1).to_string());print(Gd.round(3).to_string());print(BT)
    print(pd.DataFrame(SN).round(3).to_string());print(H5);print(pd.DataFrame(MI).round(3).to_string());print(pd.DataFrame(RR).round(3).to_string());print({k:(round(float(v),4) if not isinstance(v,list) else '...') for k,v in out.items()})
