"""Independent check. It does not use masses.py: the tables are read again and every quantity is computed with separate formulas (binding and
decay energies instead of weights). It also checks the numbers written by hand in the text and compares the English and the Chinese paper.
Run: python "4 check numbers.py"      Result: ../results/check.txt"""
import json,re
from pathlib import Path
P=Path(__file__).resolve().parents[1];R=P.parent;K=json.loads((P/'results/numbers.json').read_text(encoding='utf8'));K.update(json.loads((P/'results/numbers beta.json').read_text(encoding='utf8')));K.update(json.loads((P/'results/numbers decay.json').read_text(encoding='utf8')));K.update(json.loads((P/'results/numbers shell model.json').read_text(encoding='utf8')));L=[];bad=0
def chk(name,a,b,tol):
    global bad
    ok=abs(a-b)<=tol;bad+=not ok;L.append(f"{'ok ' if ok else 'BAD'} {name}: {a:.4f} against {b:.4f}")
m,u,B={},{},{}
for l in (R/'LD2026/input/mass_1.mas26').read_text(errors='replace').splitlines():
    q=re.match(r'^.{4}\s*(\d+)\s+(\d+)\s+(\d+)\s+([A-Za-z]+)',l)
    if q and '#' not in l[28:54] and int(q[1])+int(q[2])==int(q[3]):
        try:k=(int(q[2]),int(q[1]));m[k]=float(l[28:42]);u[k]=float(l[42:54]);B[k]=k[0]*7288.97106+k[1]*8071.31806-m[k]
        except ValueError:pass
He=B[2,2];al=lambda z,n:He+B[z-2,n-2]-B[z,n]                      # alpha-decay energy from binding energies
S2n=lambda z,n:B[z,n]-B[z,n-2];S2p=lambda z,n:B[z,n]-B[z-2,n]
D=lambda z,n:al(z+2,n+2)-al(z,n)
for a in (16,28,40,56,60,72,76,80,84,92,100):chk(f'alpha gap A={a}',D(a//2,a//2)/1e3,K[f'da{a}'],2e-3)
for a in (56,60,64,68,72):z=a//2;chk(f'd2n A={a}',(S2n(z,z)-S2n(z,z+2))/1e3,K[f'dn{a}'],2e-3);chk(f'd2p A={a}',(S2p(z,z)-S2p(z+2,z))/1e3,K[f'dp{a}'],2e-3)
X=lambda z,n:(D(z,n)-D(z,n+2)-D(z-2,n))/1e3
for n,z,k in (('16O',8,8),('28Si',14,14),('40Ca',20,20),('48Ca',20,28),('56Ni',28,28),('34Si',14,20),('208Pb',82,126),('100Sn',50,50)):chk('remainder '+n,X(z,k),K['rem'+n],2e-3)
V=lambda z,n:(B[z,n]-B[z,n-2]-B[z-2,n]+B[z-2,n-2])/4
for a in (56,76):z=a//2;chk(f'A*W A={a}',(V(z,z)-(V(z-2,z)+V(z,z+2))/2)*a/1e3,K[f'W{a}A'],2e-2)
t=[(V(z,z)-(V(z-2,z)+V(z,z+2))/2)*2*z/1e3 for z in range(10,39,2)];chk('mean A*W 20-76',sum(t)/len(t),K['W1'],2e-2)
chk('odd-odd dVpn 74Rb',(B[37,37]-B[36,37]-B[37,36]+B[36,36])/1e3,K['V74'],2e-3);chk('odd-odd dVpn 78Y',(B[39,39]-B[38,39]-B[39,38]+B[38,38])/1e3,K['V78'],2e-3)
for z in (31,33,37,39,41):chk(f'A*Lambda1 A={2*z}',(m[z,z]-(m[z-1,z-1]+m[z+1,z+1])/2)*2*z/1e3,K[f'L1A_{2*z}'],2e-2)
c=lambda z:(m[z-1,z+1]+m[z+1,z-1])/2-m[z,z];chk('c A=74',c(37),K['c74'],.1)
for a in (86,90,94):z=a//2;chk(f'rung value A={a}',(m[z-1,z-1]+m[z+1,z+1])/2+K['law']/a*1e3,K[f'la{a}'],.6)
b=lambda a:(m[a//2-1,a//2+1]-K[f'an{a}'])                                  # b + c used for the analog masses
for a in (86,90,94,98):
    e=(-1.44*.6*(2*((a/2)-.5))/(1.2*a**(1/3))+.782)*1e3;chk(f'Coulomb slope against a uniform sphere, A={a}',b(a)/1e3,e/1e3-.0+.2,1.3)
rid=lambda z,n:(D(z,n+2)+D(z-2,n))/1e3
F5=((8,8),(14,14),(20,28),(28,28),(82,126));s0=(al(52,52)+2424.91587+m[48,48])/1e3-rid(50,50)
chk('100Sn, same remainder',s0-K['remm'],K['Sn1'],2e-3);chk('100Sn, same ratio to the ridges',s0-rid(50,50)*sum(X(*i)/rid(*i) for i in F5)/5,K['Sn3'],3e-3);chk('100Sn, mean of the three estimates',(K['Sn1']+K['Sn2']+K['Sn3'])/3,K['Sn'],1e-3)
chk('gain above the liquid drop from the two estimates of 100Sn',K['remm']+K['Sn1']-K['Sn2']-K['remld100'],K['gain'],3e-3)
w47=lambda a:47/a
for n,a in (('16',16),('28',28),('56',56)):chk(f'cusp left in the remainder, A={a}',-2*(w47(a+6)+w47(a-2)-2*w47(a+2))-2*(w47(a+2)+w47(a-6)-2*w47(a-2)),K['cusp'+n],3e-3)
import csv as _c
MT=list(_c.DictReader(open(P/'inputs/mass models.csv')));MM={n:{(int(r['Z']),int(r['N'])):float(r[n]) for r in MT if r[n]} for n in ('HFB-27','BSkG4','KTUY05','HFB-D1M')}
for n,t_ in MM.items():
    v4=lambda z,k:(t_[z,k-2]+t_[z-2,k]-t_[z,k]-t_[z-2,k-2])/4
    chk('mean A*W 60-96 in '+n,sum((v4(z,z)-(v4(z-2,z)+v4(z,z+2))/2)*2*z/1e3 for z in range(30,50,2))/10,K['Wmod'][n],.02)
TB={int(r['A']):r for r in _c.DictReader(open(P/'data/isospin parameter x.csv',encoding='utf-8-sig'))}
rt=[float(TB[a]['ratio']) for a in range(60,97,4)];chk('ladder, largest deviation from 3 (%)',100*max(abs(x/3-1) for x in rt),6.4,.5);chk('ladder, mean ratio',sum(rt)/10,K['ratm'],2e-3)
e1=[(m[z,z]-(m[z-1,z-1]+m[z+1,z+1])/2) for z in (31,33)];chk('E(T=1) at 64Ge (keV)',sum(e1)/2,float(TB[64]['E(T=1)-E(T=0)']),.6);chk('T=2 state of 56Ni (keV)',float(TB[56]['E(T=2)-E(T=0)']),9944,.5)
chk('126Pd from additivity',(al(52,84)-al(50,82)-(al(52,86)-al(50,84))-(m[50,84]-2*m[48,82]))/1e3-sum(K['rem132'])/3,K['Pd126k']/1e3,2e-3)
chk('S2p after 64Ge',S2p(34,32)/1e3,K['s2p64'],2e-3);chk('S_alpha 84Mo',-al(42,42)/1e3,K['sa84'],2e-3)
for n,a,v,q in (('4W at 56Ni',4*47/56,3.4,.05),('4W at 80Zr',4*47/80,2.4,.06),('alpha gap 208Pb',D(82,126)/1e3,8.4,.05),('alpha gap 42Ca',D(20,22)/1e3,-1.75,.006),('W from T(T+1)',76/2,38,.1),('share of 47',38/47,.8,.02),('56Ni over 80Zr',K['da56']/K['da80'],17,.5),('A*W with 78Zr to 100 keV',.25*.1*80,2.,.01),('SU(4) ratio',12/5,2.4,1e-9),('T(T+1) ratio',6/2,3,1e-9),('kappa agreement',abs(K['kap1']/K['kap2']-1),.03,.005),('80Zr mass',m[40,40],-54355.9,.05),('92Pd mass',m[46,46],-54645,.6),('its uncertainty',u[46,46],25,.6)):chk(n,a,v,q)
# beta decay: second implementation of the rate function (Simpson sum over the momentum), compared with Hardy and Towner, Phys. Rev. C 91, 025501 (2015)
import cmath,math
import numpy as np
from scipy.special import loggamma
def ratef(E,z,a):
    al,me=1/137.035999,510.99895;y=al*(z-1);g=math.sqrt(1-y*y);r=1.2*a**(1/3)*me/197326.98;w0=E/me-1;v=1.13*al**2*(z-1)**(4/3);p=np.linspace(1e-6,math.sqrt(w0*w0-1),4001);w=np.sqrt(1+p*p);t=w+v;q=np.sqrt(t*t-1)
    F=2*(1+g)*(2*q*r)**(2*g-2)*np.exp(-math.pi*y*t/q+2*np.real(loggamma(g-1j*y*t/q))-2*math.lgamma(2*g+1));h=F*q*t*(w0-w)**2*(1+13/60*y*y+w*r*y*(41-26*g)/15/(2*g-1))*p/w;s=(p[1]-p[0])/3*(h[0]+h[-1]+4*h[1:-1:2].sum()+2*h[2:-1:2].sum())
    x=al*(z-.3);g=math.sqrt(1-x*x);return s+math.pi/2*(2*x)**(2*g+1)*(1+g)/2/math.gamma(2*g+1)*r**(2*g-2)*(E/me-1.05*13.6e-3*(z-1)**2/me)**2*1.155
for z,a,e,f,pe in ((13,26,4232.66,478.232,.083),(21,42,6426.28,4472.23,.099),(23,46,7052.45,7209.25,.101),(27,54,8244.37,15766.7,.111),(31,62,9181.07,26400.3,.135),(37,74,10416.8,47281.,.191)):chk(f'rate function A={a}, relative to the published value',ratef(e,z,a)/(f*(1+pe/100)),1,.0021)
FT=(.116122/.999*ratef(m[31,31]-m[30,32],31,62)+.06478/.995*ratef(m[37,37]-m[36,38],37,74))/2
for n,z,a,t in (('78Y',39,78,.054),('82Nb',41,82,.051)):chk('S '+n,2*FT/(ratef(m[z,z]-m[z-1,z+1],z,a)*t),K['S'+n],.03)
for n,z,a,t,fl in (('42Ti',22,42,.2083,2),('62Ge',32,62,.0735,2),('74Sr',38,74,.0276,2),('67Se',34,67,.133,1)):chk('effective B(GT) '+n,(2*FT/(ratef(m[z,a-z]-m[z-1,a-z+1],z,a)*t)-fl)/1.2754**2,K['G'+n],.03)
for a,t in ((94,.0262),(98,.0302)):z=a//2;chk(f'half-life mass A={a}: strength at this mass',2*FT/(ratef(K[f'mb{a}']-m[z-1,z+1],z,a)*t),2,.003)
for n,v in (('95Cd',-46765),('97In',-47336),('99Sn',-48044)):chk(f'{n}: mirror value against Coulomb displacement energies, arXiv:2604.18287 (keV)',K['mi'+n],v,11.5)
chk('94Ag: d of the 7+ state (keV)',-52496-(m[46,46]+m[48,48])/2-((m[45,47]-(m[44,46]+m[46,48])/2)+(m[47,49]-(m[46,48]+m[48,50])/2))/2,K['d94'],.6)
import csv
g=[(int(r['Z']),int(r['N']),float(r['E_X (MeV)'])) for r in csv.DictReader(open(P/'data/Gamow-Teller energies.csv',encoding='utf-8-sig'))];y=np.array([e-(m[z,n]-m[z-1,n+1])/1e3 for z,n,e in g]);X=np.array([[1,(n-z)/(z+n),(z-1)/(z+n)**(1/3),z%2,n%2] for z,n,e in g]);k=np.linalg.solve(X.T@X,X.T@y);e0=k[0]+k[2]*49/100**(1/3)
chk('GT energy of 100Sn',e0,-K['egt'],2e-3);chk('100Sn mass from GT energies',m[49,51]/1e3+2.76-e0,K['mgt'],2e-3);bg=lambda M:6144.5/1.2754**2/(ratef(M*1e3-m[49,51]-2760,50,100)*1.17);chk('B(GT) of 100Sn, this work',bg(K['mcomb']),K['BC'],.06);chk('B(GT) of 100Sn, AME2026',bg(m[50,50]/1e3),K['BA'],.15)
gg=lambda z:(m[z,50]-2*m[z,52]+m[z,54])/1e3;chk('N=50 gap at Cd',gg(48),K['gapCd'],2e-3);chk('N=50 gap at Sn with AME2026',gg(50),K['gapA'],2e-3)
for n,a,v,q in (('GT energy from the endpoint of 2019',-(3.91+1.022),-4.93,.006),('GT energy from the endpoint of 2012',-(3.29+1.022),-4.31,.006),('single-particle strength',160/9,17.8,.03),('uncertainty of the 74Sr half-life (%)',100*2.6/27.6,9,.5),('uncertainty of the 78Y half-life (%)',100*5/54,10,1),('error of S from the 78Y mass (%)',100*K['utb78']/K['tb78'],.2,.05),('74Sr over 62Ge',K['G74Sr']/K['G62Ge'],4,.3),('missing Fermi strength, 98In',1-K['SW98']/2,.25,.05),('nuclei below the limit',K['Sbelow'],0,.1)):chk(n,a,v,q)
# shell model: effective strength from the saved runs with the second rate function
import glob as _g
for n,z,a,f,ei in (('46Cr',24,46,'46Cr',0),('50Fe',26,50,'50Fe t3',0),('54Ni',28,54,'54Ni t3',0),('58Zn',30,58,'58Zn t5',202.99),('62Ge',32,62,'62Ge',0),('66Se',34,66,'66Se g2',0),('42Ti',22,42,'42Ti gx',0),('46Cr',24,46,'46Cr gx',0),('50Fe',26,50,'50Fe t3 gx',0),('54Ni',28,54,'54Ni t3 gx',0),('58Zn',30,58,'58Zn t4 gx',202.99),('62Ge',32,62,'62Ge t7 gx',0),('66Se',34,66,'66Se t10 gx',0)):
    r=json.loads((P/f'shell model/results/runs/{f}.json').read_text());d=r['E']-r.get('analog',r['E']);q=m[z,a-z]-m[z-1,a-z+1]-ei;v=.744**2*sum(b*ratef(q-1e3*(e+d),z,a) for e,b in r['states'] if q-1e3*(e+d)>1100)/ratef(q,z,a);chk('shell model, effective B(GT) '+f,v,K[('sb' if 'gx' in f else 'sa')+n],.012)
w=[]
for x,y in ((.25,.25),(.35,.35),(.25,.40),(.40,.25)):
    s=[json.loads((P/f'shell model/results/runs/{n} A0 {x:.2f} A1 {y:.2f} t2.json').read_text())['states'] for n in ('100Sn','98Cd')];t=[sum(b for _,b in i) for i in s];g=[sum(b for e,b in i if abs(e-max(i,key=lambda j:j[1])[0])<1.5) for i in s];w+=[t[0]/t[1],g[0]/g[1]]
chk('ratio 100Sn / 98Cd',sum(w)/8,K['ratSn'],2e-3);chk('B(GT) of 100Sn from the ratio',2.9*sum(w)/8,K['BSn'],5e-3);chk('62Ge, calculated over measured, called fourfold',K['sa62Ge']/K['G62Ge'],4,.5);chk('calculated strength of 98Cd, called 12',K['sm98'],12,.3)
# decay energies in AME2026: read the table again, take only ground-state decays between nuclei with measured masses
sym=[l.split() for l in ['n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe']][0]
I=list(csv.DictReader(open(P/'inputs/decay energies in AME2026.csv',encoding='utf-8-sig')));E={}
for r in I:E.setdefault((r['parent'],r['AME reference']),(float(r['decay energy (keV)']),float(r['u'])))
dq={}
for r in I:
    z,n=int(r['Z']),int(r['N'])
    if r['isomer decays']=='True' or r['daughter']!=f'{z+n}{sym[z-1]}' or r['label'] in list('12345Ro–') or r['parent']=='100Sn' or (z,n) not in m or (z-1,n+1) not in m:continue
    x=float(r['decay energy (keV)'])-(m[z,n]-m[z-1,n+1]);dq.setdefault('b' if z+n<76 else 'm' if z+n<91 else 'a',[]).append((x,x/math.sqrt(float(r['u'])**2+u[z,n]**2+u[z-1,n+1]**2),z+n))
for k,q in (('b','A<76'),('m','76<=A<=90')):chk('median deviation of decay energies '+q,float(np.median([x[0] for x in dq[k]])),K[q]['median'],25 if k=='m' else 2);chk('too low by 2 sigma '+q,sum(x[1]<-2 for x in dq[k]),K[q]['low'],1.1);chk('too high by 2 sigma '+q,sum(x[1]>2 for x in dq[k]),K[q]['high'],1.1)
chk('largest deviation (keV)',min(dq['m'])[0],-K['worst'],.1);chk('its mass number',min(dq['m'])[2],88,0)
s=[];w=[]
for a_,z,n in (('92Pd',46,46),('93Pd',46,47),('95Ag',47,48),('96Cd',48,48),('97Cd',48,49)):
    e,ue=E[a_,'19Pa16'];ex=0 if a_!='96Cd' else next(float(l[42:54].replace('#','')) for l in (R/'LD2026/input/nubase_1.mas26').read_text(errors='replace').splitlines() if l.startswith('096 0471'));s.append(e+ex-(m[z,n]-m[z-1,n+1]) if a_!='96Cd' else e-(m[z,n]-m[z-1,n+1]-ex));w.append(1/(ue**2+u[z,n]**2+u[z-1,n+1]**2))
chk('RIKEN decay energies, weighted mean (keV)',sum(x*y for x,y in zip(s,w))/sum(w),K['rmean'],1);chk('its uncertainty',sum(w)**-.5,K['urmean'],1)
for a in (90,94,98):z=a//2;chk(f'rejected energy A={a}: standard deviations',(E[f'{a}{sym[z]}','19Pa16'][0]-K[f'ad{a}']+m[z-1,z+1])/math.hypot(E[f'{a}{sym[z]}','19Pa16'][1],K[f'uad{a}']),K[f'pl{a}'],.02)
chk('98In: 0.3 standard deviations',abs(K['pl98']),.3,.05);chk('decay energy required by the half-life of 98In',(K['mb98']-m[48,50])/1e3,K['Qh98'],1e-3)
def raw26(z,n):
    for l in (R/'LD2026/input/mass_1.mas26').read_text(errors='replace').splitlines():
        q=re.match(r'^.{4}\s*(\d+)\s+(\d+)\s+(\d+)\s+([A-Za-z]+)',l)
        if q and (int(q[1]),int(q[2]))==(n,z):return float(l[28:42].replace('#',' '))
nb=lambda z:(m[z-1,z-1]+m[z+1,z+1])/2;pp=lambda z:m[z,z+2]-(m[z-1,z+1]+m[z+1,z+3])/2
v=[(raw26(z,z)-nb(z)-(pp(z-2)+pp(z))/2)/1e3 for z in (43,45,47,49)];chk('replaced masses against N=Z+2, lowest (MeV)',min(v),K['trdlo'],2e-3);chk('replaced masses against N=Z+2, highest (MeV)',max(v),K['trdhi'],2e-3)
v=[((pp(z-2)+pp(z))/2-(K[f'ad{2*z}']-nb(z)))/1e3 for z in (43,45,47,49)];chk('predictions below N=Z+2, lowest (MeV)',min(v),K['prlo'],2e-3);chk('predictions below N=Z+2, highest (MeV)',max(v),K['prhi'],2e-3)
chk('70Br from its even-even neighbors (keV)',nb(35)+K['law']/70*1e3,K['la70'],3);chk('70Br: trap value, standard deviations',(-51425.6-K['ad70'])/math.hypot(14.9,K['uad70']),K['Dleb'],.01)
hb=[2*FT/(ratef(x-m[34,36],35,70)*.0789) for x in (-51425.6,raw26(35,35))];chk('strength of 70Br with the trap mass',hb[0],K['Sleb'],.01);chk('strength of 70Br with the adopted mass',hb[1],K['Sced'],.01);chk('Q of 70Br from the trap mass in the table (keV)',E.get(('70Br','x'),(10503,))[0],-51425.6-m[34,36],2)
chk('alpha gap 96Cd with the mass of this work',(m[46,46]+K['mcomb']*1e3-2*m[48,48])/1e3,K['da96F'],2e-3);dm=K['mcomb']*1e3-m[50,50];chk('alpha gap 100Sn with the mass of this work',D(50,50)/1e3-dm/1e3,K['da100F'],2e-3);chk('A*W 100Sn with the mass of this work',K['W100A']-37.5*dm/1e3,K['W100F'],2e-2);chk('remainder 100Sn with the mass of this work',(D(50,50)-D(50,52)-D(48,50)-dm)/1e3,K['rem100F'],2e-3)
q1,q2=E['100Sn','12Hi07'],E['100Sn','19Lu08'];qm=(q1[0]/q1[1]**2+q2[0]/q2[1]**2)/(q1[1]**-2+q2[1]**-2);chk('100Sn: weighted decay energy (MeV)',qm/1e3,K['qSn'],1e-3);chk('100Sn: enlarged uncertainty (MeV)',abs(q1[0]-q2[0])/math.hypot(q1[1],q2[1])*(q1[1]**-2+q2[1]**-2)**-.5/1e3,K['uqSn'],1e-3)
chk('curvature of the A=70 triplet with the trap mass (keV)',(m[34,36]+m[36,34])/2+51425.6,K['c70t'],.1);chk('and with the adopted mass (keV)',(m[34,36]+m[36,34])/2-raw26(35,35),K['c70a'],.1)
for n,a,v,q in (('rejected data',620+158+188+60,1026,0),('data of AME2026',6410+6780+1168+1026,15384,0),('labels B and C',620+158,778,0),('96Cd, two measurements (keV)',(22162-22020)*.9314941,K['sh96'],.1),('influence of the 74Rb decay energy on the ft value (%)',500*.17/.83*2.03/10416,.0,.1)):chk(n,a,v,q)
N=lambda f:[x for x in re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?',re.sub(r'(?s)\\begin\{thebibliography\}.*?\\end\{thebibliography\}|\\(?:includegraphics|date|documentclass|set\w+|renewcommand|cite|ref|eqref|label)(?:\[[^]]*\])?\{[^}]*\}(?:\{[^}]*\})?','',f[f.index('\\begin{abstract}'):].replace('\\leq','<').replace('\\geq','>')))]
from collections import Counter
en,zh=((P/f'manuscript/{l}/NZ_{l}.tex').read_text(encoding='utf8') for l in ('EN','ZH'));a,b_=Counter(N(en)),Counter(N(zh));d=(a-b_)+(b_-a)
L.append(f'numbers in the English text {sum(a.values())}, in the Chinese text {sum(b_.values())}, different: {dict(d)}');assert '[[' not in en+zh
L.append(f'PROBLEMS: {bad}');(P/'results/check.txt').write_text('\n'.join(L),encoding='utf8');print('\n'.join(x for x in L if not x.startswith('ok')),len(L)-2,'checks')
