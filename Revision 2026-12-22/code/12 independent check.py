"""Recalculate every filter value from the original tables with code that shares nothing with the plotting scripts.
Filters are built from separation energies and three-point values, not from stored weights; uncertainties come from
changing each mass by 1 keV. Compares: UQ/data/filters.csv, inputs/model_masses.csv, data for 3D figures/, data for published cases/.
Run:  python "12 independent check.py"       reads the zipped original model tables too. Writes ../results/independent check.txt"""
import csv,io,math,zipfile
from functools import partial
from pathlib import Path
B=Path(__file__).resolve().parents[1];R=B.parent;out=[];bad=0
def say(*a):s=' '.join(map(str,a));print(s);out.append(s)
def ame(f):
    t,u,x={},{},set()
    for l in open(R/'LD2026/input'/f,encoding='latin-1'):
        p=l[1:].rstrip('\n')
        try:n,z,a=int(l[4:9]),int(l[9:14]),int(l[14:19])
        except ValueError:continue
        if a!=n+z:continue
        m,s=l[28:42].strip(),l[42:54].strip()
        try:t[z,n],u[z,n]=float(m.replace('#','')),float(s.replace('#',''))
        except ValueError:continue
        if '#' in m+s:x.add((z,n))
    return t,u,x
A26,A20=ame('mass_1.mas26'),ame('mass_1.mas20');Mn,MH=A26[0][0,1],A26[0][1,0]
Z0=zipfile.ZipFile(R/'downloads/research/OES_Models.zip');raw=lambda f:Z0.read('analysis/data/raw/'+f).decode('latin-1').splitlines()
def ripl(f):                                   # Z A name flag [Mexp Err] Mth ...: the calculated mass is at characters 34-43
    t={}
    for l in raw(f):
        if l[:1]!='#' and l[33:43].strip():t[int(l[:4]),int(l[4:8])-int(l[:4])]=1000*float(l[33:43])
    return t
def bskg(f):
    t={}
    for l in raw(f):
        p=l.split()
        if p and p[0]!='#' and not l.startswith('#'):t[int(p[0]),int(p[1])]=1000*float(p[3])
    return t
MOD={'WS4':ripl('2014-WS4-RIPL4.dat'),'HFB-27':ripl('2013-HFB27-RIPL4.dat'),'FRDM-2012':ripl('2012-FRDM-RIPL4.dat'),'BSkG4':bskg('2025-BSkG4.txt')}
# ---- filters, written as in the text of the paper; m(z,n) is the mass excess, neutron direction
def S1(m,z,n):return m(z,n-1)-m(z,n)+Mn
def S2(m,z,n):return S1(m,z,n)+S1(m,z,n-1)
def D3(m,z,n):return (-1)**n*(S1(m,z,n)-S1(m,z,n+1))/2
def D4(m,z,n):return (D3(m,z,n)+D3(m,z,n-1))/2
def D5(m,z,n):return (D4(m,z,n)+D4(m,z,n+1))/2
def Rr(m,z,n):return S2(m,z,n)-(S2(m,z,n-1)+S2(m,z,n+1))/2
def Ro(m,z,n):return D3(m,z,n)-D3(m,z,n-2)
def gap(m,z,n):return S2(m,z,n)-S2(m,z,n+2)
def K(m,z,n):return (gap(m,z,n)-gap(m,z,n-1))/2
def Ab(m,z,n):return (Ro(m,z,n)+Ro(m,z,n+1))/2
def G(m,z,n):return Ab(m,z,n+2)-Ab(m,z,n)
def End(m,z,n):return D3(m,z,n+2)-D3(m,z,n-2)
def CD(m,z,n):return D3(m,z,n)-(D3(m,z-1,n)+D3(m,z+1,n))/2
def C(m,z,n):return CD(m,z,n)-CD(m,z,n-2)
def V1(m,z,n):return S1(m,z,n)-S1(m,z-1,n)
def Vpn(m,z,n):return (S2(m,z,n)-S2(m,z-2,n))/4
FN=dict(S1=S1,S2=S2,D3=D3,D4=D4,D5=D5,R=Rr,Roes=Ro,gap=gap,K=K,Abar=Ab,G=G,End=End,CD=CD,C=C,V1=V1,Vpn=Vpn)
def calc(f,axis,z,n,T,U=None,X=()):
    """value, uncertainty, extrapolated input used"""
    p=axis=='p';used=set();a,b=(n,z) if p else (z,n)
    def m(x,y,extra=None):
        k=(y,x) if p else (x,y);used.add(k);return T[k]+(1 if k==extra else 0)
    v=FN[f](m,a,b)
    if p:v+=(MH-Mn)*{'S1':1,'S2':2}.get(f,0)
    if U is None:return v,None,False
    s=0;x=False                                # masses that cancel exactly (weight zero) are not inputs
    for k in list(used):
        w=FN[f](partial(m,extra=k),a,b)+(0 if not p else (MH-Mn)*{'S1':1,'S2':2}.get(f,0))-v
        if abs(w)>1e-6:s+=(w*U[k])**2;x|=k in X
    return v,s**.5,x
def rows(f):return list(csv.DictReader(open(f,encoding='utf-8-sig')))
def cmp(name,pairs,tol):
    global bad
    w=max((abs(a-b) for a,b in pairs),default=0);ok=w<=tol;bad+=not ok;say('OK ' if ok else 'BAD',f'{name}: {len(pairs)} values, largest difference {w:.2g} keV')
# 1 filter table
r=rows(R/'UQ/data/filters.csv');v,u,ex,S=[],[],0,set()
for q in r:
    z,n=int(q['Z']),int(q['N']);a=calc(q['filter'],q['axis'],z,n,*A26);v.append((a[0],float(q['measured'])));u.append((a[1],float(q['diag'])));ex+=a[2];S.add((q['axis'],q['filter'],z,n))
cmp('UQ/data/filters.csv, values',v,2e-3);cmp('UQ/data/filters.csv, uncertainties',u,2e-3);say('   rows that use an extrapolated mass:',ex);bad+=ex>0
miss={}                                        # every position whose inputs are all measured must be in the table (Z>=8, N>=8)
for ax in 'np':
    for f in ('D3','gap','Roes','K','Abar','CD','G'):
        for z in range(8,111):
            for n in range(8,180):
                try:a=calc(f,ax,z,n,*A26)
                except KeyError:continue
                if not a[2] and (ax,f,z,n) not in S:miss.setdefault((ax,f),[]).append((z,n))
say('   positions with measured inputs that the table leaves out:',{k:(len(x),x[:4]) for k,x in miss.items()} or 'none')
# 2 model masses
t=rows(B/'inputs/model_masses.csv')
for k,T in MOD.items():
    have={(int(q['Z']),int(q['N'])):float(q[k]) for q in t if q[k]};cmp('model masses '+k,[(T.get(x,9e9),y) for x,y in have.items()],1e-3);w=[x for x in T if x[0]<=110 and x not in have];say('   missing in our table:',len(w),w[:3])
# 3 3D figures
import ast,re
src=(B/'code/2 plot 3D examples.py').read_text(encoding='utf8')
info={m[1]:(m[2],) for m in re.finditer(r"\b(S\d\d|K90)=dict\(f='(\w+)'",src)}
for f,(q,) in info.items():
    fn,ax=(q[:-1],'p') if q=='RoesP' else (q,'n');d=rows(B/f'data for 3D figures/{f}.csv');a,b,c,e=[],[],[],[];mm={k:[] for k in MOD};fl=0
    for x in d:
        z,n=int(x['Z']),int(x['N']);y=calc(fn,ax,z,n,*A26);a.append((y[0],float(x['AME2026_keV'])));b.append((y[1],float(x['sigma_diag_keV'])));fl+=y[2]
        if x['AME2020_keV']:
            y=calc(fn,ax,z,n,*A20);c.append((y[0],float(x['AME2020_keV'])));e.append((y[1],float(x['sigma2020_diag_keV'])));fl+=y[2]!=(x['AME2020_extrapolated']=='True')
        for k in MOD:
            g=x[k.replace('-','')+'_keV']
            if g:mm[k].append((calc(fn,ax,z,n,MOD[k])[0],float(g)))
    P=[(float(x['Z']),float(x['N']),float(x['plotted_keV'])) for x in d]
    cmp(f'{f} ({q}) AME2026',a,1e-3);cmp(f'{f} uncertainty',b,1e-3);cmp(f'{f} AME2020',c,1e-3);cmp(f'{f} AME2020 uncertainty',e,1e-3)
    for k in MOD:cmp(f'{f} {k}',mm[k],2e-3)
    pl={(z,n):y for z,n,y in P};dd=[]
    for x in d:
        z,n=int(x['Z']),int(x['N']);s=(2,0) if ax=='p' else (0,2);i,j=(z-s[0],n-s[1]),(z+s[0],n+s[1])
        if x['departure_keV'] and i in pl and j in pl:dd.append((pl[z,n]-(pl[i]+pl[j])/2,float(x['departure_keV'])))
        elif x['departure_keV']:fl+=1
    cmp(f'{f} local peak or dip',dd,2e-3)
    if fl:say('BAD',f,'flags wrong or departure without neighbours',fl);bad+=1
# 4 published cases
T={'AME2026':A26,'AME2020':A20,**{k:(v,) for k,v in MOD.items()}};nm={'S2n':'S2','oo':'V1'}
for f in ('S17','S18','S19','S20','S25','S26','S35'):
    d=rows(B/f'data for published cases/{f}.csv');a,b,fl=[],[],0
    for x in d:
        y=calc(nm.get(x['filter'],x['filter']),'n',int(x['Z']),int(x['N']),*T[x['table']]);a.append((y[0],float(x['value_keV'])));fl+=y[2]
        if y[1] is not None:b.append((y[1],float(x['sigma_diag_keV'])))
    cmp(f'{f} values',a,2e-3);cmp(f'{f} uncertainties',b,2e-3)
    if fl:say('   uses extrapolated input:',fl)
# 5 whole-chart figures: every cell
W=B/'data for the whole chart'
for f,q in (('S27',{'a':('gap','n'),'b':('gap','p')}),('S28',{'a':('gap','n'),'b':('Vpn','n')}),('S29',{'a':('D3','n'),'b':('Vpn','n')})):
    a,b,fl=[],[],0
    for x in rows(W/f'{f}.csv'):y=calc(*q[x['panel']],int(x['Z']),int(x['N']),*A26);a.append((y[0],float(x['value_keV'])));b.append((y[1],float(x['sigma_diag_keV'])));fl+=y[2]
    cmp(f'{f} values',a,2e-3);cmp(f'{f} uncertainties',b,2e-3);bad+=fl
a=[];n=0
for x in rows(W/'S30.csv'):
    k=int(x['Z']),int(x['N']);assert k not in A26[2]
    if x['panel']=='new':n+=1;bad+=k in A20[0] and k not in A20[2];continue
    assert k not in A20[2];d=A26[0][k]-A20[0][k];a+=[(d,float(x['change_keV'])),(d/A20[1][k],float(x['change_over_sigma2020'])),(A26[1][k]/A20[1][k],float(x['sigma_ratio']))]
cmp('S30 changes and ratios',a,2e-3)
a=[(calc('gap','n',int(x['Z']),int(x['N']),MOD[x['panel']])[0],float(x['model_keV'])) for x in rows(W/'S31.csv')];cmp('S31 model gaps',a,2e-3)
a,b=[],[]
for x in rows(W/'S32.csv'):y=calc('D3',{'a':'n','b':'p'}[x['panel']],int(x['Z']),int(x['N']),*A26);a.append((y[0],float(x['value_keV'])));b.append((y[1],float(x['sigma_diag_keV'])));bad+=y[2]
cmp('S32 values',a,2e-3);cmp('S32 uncertainties',b,2e-3)
a=[];Q={'gap':('gap','n',((0,-2),(0,0),(0,2))),'gap_p':('gap','p',((-2,0),(0,0),(2,0))),'Vpn':('Vpn','n',((0,0),(-2,0),(0,-2),(-2,-2)))}
for x in rows(W/'S33.csv'):
    f,ax,ks=Q[x['quantity']];z,n=int(x['at_Z']),int(x['at_N']);v=[calc(f,ax,z,n,m)[0] for m in MOD.values()];a+=[(v[i],float(x[k])) for i,k in enumerate(MOD)]+[(max(v)-min(v),float(x['plotted_keV']))]
    bad+=[(z+i,n+j) for i,j in ks if (z+i,n+j) not in A26[0] or (z+i,n+j) in A26[2]]!=[(int(x['Z']),int(x['N']))]      # exactly one mass is missing
cmp('S33 model values and differences',a,2e-3)
a=[]
for x in rows(W/'S34.csv'):z,n=int(x['Z']),int(x['N']);a+=[(calc('Vpn','n',z,n,*A26)[0],float(x['value_keV'])),(sum(calc('Vpn','n',z,n,m)[0] for m in MOD.values())/4,float(x['models_keV']))]
cmp('S34 values and model means',a,2e-3)
say('\nPROBLEMS:',bad);(B/'results/independent check.txt').write_text('\n'.join(out)+'\n',encoding='utf8')
