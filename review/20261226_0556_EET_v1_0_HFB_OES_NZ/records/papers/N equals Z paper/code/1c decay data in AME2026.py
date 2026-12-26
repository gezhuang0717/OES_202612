"""Decay energies near N = Z in the input data of AME2026, and what remains without decay data. Run after scripts 1 and 1b:  python "1c decay data in AME2026.py"
Input: inputs/decay energies in AME2026.csv, taken from Table I of W. J. Huang et al., Chin. Phys. C 50, 120002 (2026), open access. To make this table again from
the published PDF (needs the program pdftotext):  python "1c decay data in AME2026.py" Huang_2026_Chinese_Phys._C_50_120002.pdf
Labels of AME2026: 1, 2, 3 used; o superseded by the same group; U not used, too little weight; B, C conflict with other data; D replaced by the trend of the masses; F doubted.
Results: tables in ../data, numbers of the text in ../results/numbers decay.json."""
import json,re,subprocess,sys
from masses import *
IN=P/'inputs/decay energies in AME2026.csv';ZZ={e:i for i,e in enumerate(EL)};out={}
def extract(pdf):
    L=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True).stdout.split('\n');rx=re.compile(r'^\s*(\d{1,3}) ?([A-Z][a-z]?)([mnpqrx]?) ?\((β ?\+|ε|ϵ)\s?\)\s*(\d{1,3}) ?([A-Z][a-z]?)([mnpqrx]?)(?![a-z]| ?[(])');cur=None;o=[]
    for l in L:
        if '∗' in l[:12]:cur=None;continue
        m=rx.match(l)
        if m and m[2] in ZZ:cur=m;r=l[m.end():]
        elif re.match(r'^\s*\d{1,3} ?[A-Z][a-z]?[mnpqrxi]? ?[(−-]',l):cur=None;continue
        else:r=l
        if cur is None or not l.strip():continue
        ref=re.search(r'(\d{2}[A-Z][a-zA-Z](?:\.?[A-Z]|\d{2}|[A-Z0-9]{2}))\s*(?:∗|Z)?\s*$',r)
        if not ref:continue
        t=r[:ref.start()].replace('−','-').split();v=[x for x in t if re.fullmatch(r'-?\d+\.?\d*#?',x)]
        lab=next((x for x in t if re.fullmatch(r'[UBCDFRo–]|[1-9]',x) and x in 'UBCDFRo–'),None) or next((x for x in t[2:] if x in list('123456789')),'')
        A,z=int(cur[1]),ZZ[cur[2]]
        if len(v)>=2 and 38<=A<=106 and -4<=A-2*z<=4:o.append((f'{A}{cur[2]}{cur[3]}',f'{A}{cur[6]}{cur[7]}',bool(cur[3]),z,A-z,float(v[0]),float(v[1]),lab,ref[1]))
    return pd.DataFrame(o,columns=['parent','daughter','isomer decays','Z','N','decay energy (keV)','u','label','AME reference'])
if len(sys.argv)>1:IN.parent.mkdir(exist_ok=True);extract(sys.argv[1]).to_csv(IN,index=False,encoding='utf-8-sig')
t=pd.read_csv(IN,encoding='utf-8-sig',dtype={'label':str}).fillna({'label':''});t['A']=t.Z+t.N
PR=json.loads((P/'results/numbers.json').read_text(encoding='utf8'));PB=json.loads((P/'results/numbers beta.json').read_text(encoding='utf8'));pred={(z,z):(PR[f'ad{2*z}'],PR[f'uad{2*z}']) for z in (43,45,47,49)}
def compare(r):
    if r['isomer decays'] or r.daughter not in EXC and not r.daughter.endswith(EL[r.Z-1]):return (np.nan,)*3+('isomer',)
    p,d=(r.Z,r.N),(r.Z-1,r.N+1)
    if d not in M26:return (np.nan,)*3+('daughter not measured',)
    ex=EXC.get(r.daughter,0.)
    if p in M26:a=M26[p];s='measured mass'
    elif p in pred or (r.N,r.Z) in M26:a=pred.get(p) or mirror(*p);s='predicted mass'
    else:return (np.nan,)*3+('no mass',)
    q=a[0]-M26[d][0]-ex;return q,math.hypot(a[1],M26[d][1]),r['decay energy (keV)']-q,s
def isomers():
    e={}
    for l in (R/'LD2026/input/nubase_1.mas26').read_text(errors='replace').splitlines():
        m=re.match(r'^(\d{3}) (\d{3})([12])',l)
        if m and l[16]=='m':
            try:e[f'{int(m[1])}{EL[int(m[2])]}m']=float(l[42:54].replace('#',''))
            except (ValueError,IndexError):pass
    return e
EXC=isomers();c=t.apply(compare,axis=1,result_type='expand');t[['energy from masses (keV)','u from masses','difference (keV)','comparison']]=c
t['pull']=t['difference (keV)']/np.hypot(t.u,t['u from masses']);t.round(2).to_csv(P/'data/decay energies against masses.csv',index=False,encoding='utf-8-sig')
# statistics: only values that did not enter the mass itself and were not replaced by the same group; without 100Sn, whose adopted mass is itself a decay energy
s=t[(t.comparison=='measured mass')&(t.parent!='100Sn')&~t.label.isin(['1','2','3','4','5','R','–','o'])];n=lambda q:dict(n=len(q),median=float(q['difference (keV)'].median()),low=int((q.pull<-2).sum()),high=int((q.pull>2).sum()),chi2=float((q.pull**2).mean()))
G={'A<76':s[s.A<76],'76<=A<=90':s[(s.A>=76)&(s.A<=90)],'A>90':s[s.A>90]}
for k,q in G.items():out[k]=n(q)
i=s['difference (keV)'].idxmin();out['worst'],out['worstn']=float(-s.loc[i,'difference (keV)']),s.loc[i,'parent']
# decay energies measured with one silicon detector at RIKEN (Park et al. 2019), nuclei with a measured mass; the same detector gave the 2019 value of 100Sn
r=t[(t['AME reference']=='19Pa16')];m=r[r.comparison=='measured mass'];w=1/(m.u**2+m['u from masses']**2);out['rn'],out['rmean'],out['urmean'],out['rchi2']=len(m),float((w*m['difference (keV)']).sum()/w.sum()),float(w.sum()**-.5),float((m.pull**2).sum())
pp=r[r.comparison=='predicted mass'];out['pn'],out['pchi2']=len(pp),float((pp.pull**2).sum())
for _,q in pp.iterrows():
    a=A26[q.Z,q.N];d=M26[q.Z-1,q.N+1];e=q['decay energy (keV)'];out[f'Qm{q.A}'],out[f'uQm{q.A}'],out[f'Qp{q.A}'],out[f'pl{q.A}'],out[f'plA{q.A}']=e/1e3,q.u/1e3,q['energy from masses (keV)']/1e3,q.pull,(e-(a[0]-d[0]))/math.hypot(q.u,a[1])
out['pchi2A']=float(sum(out[f'plA{a}']**2 for a in pp.A))
# 70Br: Penning-trap value (rejected), Coulomb-energy estimate (adopted) and the two mass relations of this work
LEB=(-51425.6,14.9);o=pd.read_csv(P/'data/odd-odd N=Z masses.csv',encoding='utf-8-sig').set_index('A').loc[70];HB=78.9/1e3;d=M26[34,36][0]
out.update(an70=o.analog,uan70=o.u_analog,la70=o.ladder,ula70=o.u_ladder,ad70=o.adopted,uad70=o.u_adopted,ced70=A26[35,35][0],uced70=A26[35,35][1],leb70=LEB[0],uleb70=LEB[1])
out['Sleb'],out['Sced']=(2*FT/(rate(v-d,35,70)*HB) for v in (LEB[0],A26[35,35][0]));out['Dleb']=(LEB[0]-o.adopted)/math.hypot(LEB[1],o.u_adopted);out['Dced']=(A26[35,35][0]-o.adopted)/math.hypot(A26[35,35][1],o.u_adopted)
# what rests on 100Sn, the only even-even N=Z nucleus whose mass comes from a beta-decay endpoint
T=dict(M26);T[50,50]=(PB['mcomb']*1e3,PB['umcomb']*1e3);L=[]
for name,k in (('alpha gap 96Cd',da(48,48)),('alpha gap 100Sn',da(50,50)),('Wigner coefficient x A, 100Sn',filt((100,W(50)))),('remainder R, 100Sn',rem(50,50))):
    base=dict(MIR);alt=dict(MIR);alt[50,50]=T[50,50];
    a=value(k,base);b_=sum(w*alt[i][0] for i,w in k.items())
    if (52,52) in k:b_+=k[52,52]*(T[50,50][0]-M26[50,50][0])                # the mass of 104Te follows that of 100Sn through its alpha decay
    L.append((name,a[0]/1e3,a[1]/1e3,b_/1e3))
pd.DataFrame(L,columns=['quantity','with AME2026 (MeV)','u','with the mass from filters (MeV)']).round(3).to_csv(P/'data/what depends on 100Sn.csv',index=False,encoding='utf-8-sig')
out['da96A'],out['uda96A'],out['da96F']=L[0][1:];out['da100F']=L[1][3];out['W100F']=L[2][3];out['rem100F']=L[3][3]
# second conflict: 96Cd, multi-reflection spectrometer of ISOLTRAP (adopted) against that at RIKEN (label B), Table I: 96Cd-96Pd = 22162(17) micro-u against 22020(30)
sh=(22162-22020)*.93149410;out['sh96'],out['Sn96']=sh,PR['Sn']+sh/1e3;out['d94b']=PB['d94']-sh/2;out['W96s']=96*sh/1e3*W(48)[48,48]
# curvature of the A=70 triplet with either mass
s_=(M26[34,36][0]+M26[36,34][0])/2;us_=math.hypot(M26[34,36][1],M26[36,34][1])/2;out['c70t'],out['uc70t'],out['c70a'],out['uc70a']=s_-LEB[0],math.hypot(us_,LEB[1]),s_-A26[35,35][0],math.hypot(us_,A26[35,35][1])
# highest mass of 70Br allowed by its half-life (strength 2)
lo,hi=-53000.,-50000.
while hi-lo>.01:
    x=(lo+hi)/2
    if 2*FT/(rate(x-d,35,70)*HB)>2:lo=x
    else:hi=x
out['lim70']=lo
# why the replaced masses are too large: energy of the odd-odd nucleus above its even-even neighbors with the same N-Z, at N=Z and at N=Z+2
R0=[]
for a in range(58,100,4):
    z=a//2;e=[M26[z-1,z-1],M26[z+1,z+1]];g=A26[z,z];n2=[value(rung(q,q+2))[0] for q in (z-2,z) if value(rung(q,q+2))];pr=pred.get((z,z))
    if a==70:pr=(o.adopted,o.u_adopted)
    m0=(e[0][0]+e[1][0])/2;um=math.hypot(e[0][1],e[1][1])/2;t1=T1.get(z,0.) if not g[2] else 0.
    R0.append((a,g[0]-m0+t1,math.hypot(g[1],um),'replaced or extrapolated' if g[2] else 'measured',np.mean(n2) if len(n2)==2 else np.nan,pr[0]-m0 if pr else np.nan,math.hypot(pr[1],um) if pr else np.nan))
R0=pd.DataFrame(R0,columns=['A','T=1 state at N=Z, AME2026','u','type','mean of the odd-odd nuclei with N=Z+2','T=1 state, this work','u_this work']);R0.round(1).to_csv(P/'data/trend values against pairs.csv',index=False,encoding='utf-8-sig')
q=R0[R0.A>=86];v=q.iloc[:,1]-q.iloc[:,4];out['trd'],out['trdlo'],out['trdhi']=float(v.mean())/1e3,float(v.min())/1e3,float(v.max())/1e3;v=q.iloc[:,4]-q.iloc[:,5];out['prlo'],out['prhi']=float(v.min())/1e3,float(v.max())/1e3
v=R0[(R0.A>=62)&(R0.A<86)&(R0.type=='measured')];v=v.iloc[:,4]-v.iloc[:,1];out['melo'],out['mehi']=float(v.min())/1e3,float(v.max())/1e3
out['Qh98'],out['uQh98']=(PB['mb98']-M26[48,50][0])/1e3,PB['umb98']/1e3;out['plh98']=(out['Qm98']-out['Qh98'])/math.hypot(out['uQm98'],out['uQh98'])
# 100Sn: keep both decay energies instead of rejecting one
In=M26[49,51];sn=t[(t.parent=='100Sn')&t['AME reference'].isin(['12Hi07','19Lu08'])];w=1/sn.u**2;qm=float((w*sn['decay energy (keV)']).sum()/w.sum());uq=float(w.sum()**-.5);x2=float((w*(sn['decay energy (keV)']-qm)**2).sum());out.update(qSn=qm/1e3,uqSn=uq*math.sqrt(x2)/1e3,birge=math.sqrt(x2),mSn=(In[0]+qm)/1e3,umSn=uq*math.sqrt(x2)/1e3,QSnF=PB['mcomb']-In[0]/1e3,uQSnF=PB['umcomb'],n12=int((t['AME reference']=='12Hi07').sum()))
# table of the data near N = Z that AME2026 does not use
Q=lambda k,m:(m[0]-M26[k[0]-1,k[1]+1][0],math.hypot(m[1],M26[k[0]-1,k[1]+1][1]));N_=[('70Br',35,35,LEB[0]-d,LEB[1],'B',(o.adopted,o.u_adopted))]
for _,q in t[t.label.eq('D')|((t.parent=='100Sn')&t.label.eq('B'))].iterrows():N_.append((q.parent,q.Z,q.N,q['decay energy (keV)'],q.u,q.label,pred.get((q.Z,q.N)) or ((PB['mcomb']*1e3,PB['umcomb']*1e3) if q.Z==50 and q.N==50 else mirror(q.Z,q.N))))
T2=[(a_,z,n_,e,u,lab,*Q((z,n_),A26[z,n_][:2]),*Q((z,n_),m_)) for a_,z,n_,e,u,lab,m_ in N_];pd.DataFrame(T2,columns=['nucleus','Z','N','measured (keV)','u','label','AME2026 (keV)','u_AME2026','this work (keV)','u_this work']).round(1).to_csv(P/'data/decay energies not used by AME2026.csv',index=False,encoding='utf-8-sig')
u_=t[t.label.isin(['1','2','3','4','R','–'])];out['used']=sorted(set(u_.parent))
(P/'results/numbers decay.json').write_text(json.dumps(out,indent=1,default=float,ensure_ascii=False),encoding='utf8')
if __name__=='__main__':
    pd.set_option('display.width',250);print(R0.round(0).to_string());print(pd.DataFrame(T2).round(0).to_string());print(u_[['parent','decay energy (keV)','u','label','AME reference','difference (keV)']].to_string());print({k:(v if not isinstance(v,float) else round(v,3)) for k,v in out.items()})
