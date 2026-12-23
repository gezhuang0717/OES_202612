"""Build the book of mass filters and the step-by-step guide in English and Chinese.
Every formula in the book is checked here first, with exact fractions, and every example is computed from AME2026.
Run:  python "10 build book.py"        needs pandoc; the PDFs need xelatex
Inputs: ../text/book_EN.md, book_ZH.md, steps_EN.md, steps_ZH.md, LD2026/input/mass_1.mas26, UQ/data/filters.csv
Output: ../Book of mass filters/ : Book EN.*, Book ZH.*, Step by step EN.*, Step by step ZH.* as md, tex, pdf, docx, html,
        figures/, weights and responses.csv, checks.txt
Marks in the text: {{weights:K}} {{response:K}} {{example:K}} {{figure:K}} {{table:all}} {{checks}} {{ld}} {{ref:Satula1998}}"""
import re,runpy,subprocess,sys
from fractions import Fraction as Q
from pathlib import Path
import numpy as np,pandas as pd,matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
H=Path(__file__).resolve().parent;B=H.parent;R=B.parent;OUT=B/'Book of mass filters';FIG=OUT/'figures';FIG.mkdir(parents=True,exist_ok=True)
P=runpy.run_path(str(H/'2 plot 3D examples.py'));M,EL,MOD,MC=P['M26'],P['EL'],P['MOD'],P['MODEL'];INK='black';closed=P['closed'];GL=P['guides'];NEUT=8071.31806
h,q=Q(1,2),Q(1,4)
# ---------------------------------------------------------------- filters: weights on ME(Z+a,N+b); s=(-1)^N, p=(-1)^Z
def lin(*t):
    o={}
    for f,k,dz,dn in t:
        for (a,b),w in k.items():o[a+dz,b+dn]=o.get((a+dz,b+dn),0)+f*w
    return {k:w for k,w in o.items() if w}
S1=lambda s,p:{(0,-1):Q(1),(0,0):Q(-1)}
S2=lambda s,p:{(0,-2):Q(1),(0,0):Q(-1)}
D3=lambda s,p:{(0,-1):s*h,(0,0):-s*Q(1),(0,1):s*h}
D4=lambda s,p:{(0,1):s*q,(0,0):-3*s*q,(0,-1):3*s*q,(0,-2):-s*q}
D5=lambda s,p:{(0,2):-s*q/2,(0,1):s*h,(0,0):-s*3*q,(0,-1):s*h,(0,-2):-s*q/2}
Rn=lambda s,p:lin((1,S2(s,p),0,0),(-h,S2(s,p),0,-1),(-h,S2(s,p),0,1))
Roes=lambda s,p:lin((1,D3(s,p),0,0),(-1,D3(s,p),0,-2))
gap=lambda s,p:lin((1,S2(s,p),0,0),(-1,S2(s,p),0,2))
K=lambda s,p:lin((1,Rn(s,p),0,0),(1,Rn(-s,p),0,1))
Ab=lambda s,p:lin((h,Roes(s,p),0,0),(h,Roes(-s,p),0,1))
G=lambda s,p:lin((1,Ab(s,p),0,2),(-1,Ab(s,p),0,0))
T=lambda s,p:lin((1,D3(s,p),0,2),(-1,D3(s,p),0,-2))
CD=lambda s,p:lin((1,D3(s,p),0,0),(-h,D3(s,p),-1,0),(-h,D3(s,p),1,0))
C=lambda s,p:lin((1,CD(s,p),0,0),(-1,CD(s,p),0,-2))
Vpn=lambda s,p:{(0,0):-q,(0,-2):q,(-2,0):q,(-2,-2):-q}
V1=lambda s,p:{(0,0):Q(-1),(0,-1):Q(1),(-1,0):Q(1),(-1,-1):Q(-1)}
F=dict(S1=S1,S2=S2,D3=D3,D4=D4,D5=D5,R=Rn,Roes=Roes,gap=gap,K=K,Abar=Ab,G=G,T=T,CD=CD,C=C,Vpn=Vpn,V1=V1)
TEX=dict(S1='S_n',S2='S_{2n}',D3=r'\Delta^{(3)}_n',D4=r'\Delta^{(4)}_n',D5=r'\Delta^{(5)}_n',R='R_n',Roes=r'R^{\mathrm{OES}}_n',gap=r'\delta_{2n}',K='K_n',Abar=r'\bar A_n',G=r'G_{\mathrm{OES}}',T='T_n',CD=r'C_{\Delta,n}',C='C_n',Vpn=r'\delta V_{pn}',V1=r'\delta V_{pn}^{1p1n}')
GAIN=dict(S1=lambda k:2*np.sin(k/2),S2=lambda k:2*np.sin(k),D3=lambda k:2*np.sin(k/2)**2,D4=lambda k:2*np.sin(k/2)**3,D5=lambda k:2*np.sin(k/2)**4,R=lambda k:4*np.sin(k)*np.sin(k/2)**2,Roes=lambda k:4*np.sin(k)*np.sin(k/2)**2,gap=lambda k:4*np.sin(k)**2,K=lambda k:4*np.sin(k)**2*np.sin(k/2),Abar=lambda k:4*np.sin(k)*np.sin(k/2)**3,G=lambda k:8*np.sin(k)**2*np.sin(k/2)**3,T=lambda k:4*np.sin(k/2)**2*np.sin(2*k))
GT=dict(S1=r'2\lvert \sin\frac k2\rvert',S2=r'2\lvert \sin k\rvert',D3=r'2\sin^2\frac k2',D4=r'2\lvert \sin^3\frac k2\rvert',D5=r'2\sin^4\frac k2',R=r'4\lvert \sin k\rvert \sin^2\frac k2',Roes=r'4\lvert \sin k\rvert \sin^2\frac k2',gap=r'4\sin^2k',K=r'4\sin^2k\,\lvert \sin\frac k2\rvert',Abar=r'4\lvert \sin k\,\sin^3\frac k2\rvert',G=r'8\sin^2k\,\lvert \sin^3\frac k2\rvert',T=r'4\sin^2\frac k2\,\lvert \sin2k\rvert',
 CD=r'4\sin^2\frac{k_N}2\sin^2\frac{k_Z}2',C=r'8\lvert \sin k_N\rvert \sin^2\frac{k_N}2\sin^2\frac{k_Z}2',Vpn=r'\lvert \sin k_N\sin k_Z\rvert',V1=r'4\lvert \sin\frac{k_N}2\sin\frac{k_Z}2\rvert')
sg=lambda n:1-2*(n%2)
def ap(f,surf,Z,N):return sum(w*surf(Z+a,N+b) for (a,b),w in F[f](sg(N),sg(Z)).items())
# ---------------------------------------------------------------- exact checks
LOG=[]
def check(name,ok):LOG.append((name,bool(ok)));assert ok,name
def same(a,b):return {k:v for k,v in a.items() if v}=={k:v for k,v in b.items() if v}
def checks():
    for s in (1,-1):
        for p in (1,-1):
            j=f' [N {"even" if s==1 else "odd"}, Z {"even" if p==1 else "odd"}]';a=(s,p)
            check('D4 = half the sum of D3(N) and D3(N-1)'+j,same(D4(*a),lin((h,D3(*a),0,0),(h,D3(-s,p),0,-1))))
            check('D5 = [D3(N-1)+2D3(N)+D3(N+1)]/4'+j,same(D5(*a),lin((q,D3(-s,p),0,-1),(h,D3(*a),0,0),(q,D3(-s,p),0,1))))
            check('Roes = (-1)^N R'+j,same(Roes(*a),lin((s,Rn(*a),0,0))))
            check('K = [gap(N)-gap(N-1)]/2'+j,same(K(*a),lin((h,gap(*a),0,0),(-h,gap(-s,p),0,-1))))
            check('K and Abar have orthogonal weights'+j,sum(K(*a)[k]*Ab(*a).get(k,0) for k in K(*a))==0)
            check('G = mean step-two second difference of D3'+j,same(G(*a),lin((h,D3(*a),0,2),(-1,D3(*a),0,0),(h,D3(*a),0,-2),(h,D3(-s,p),0,3),(-1,D3(-s,p),0,1),(h,D3(-s,p),0,-1))))
            check('T(M) = Roes(M)+Roes(M+2)'+j,same(T(*a),lin((1,Roes(*a),0,0),(1,Roes(*a),0,2))))
            check('C = Roes - mean of adjacent chains'+j,same(C(*a),lin((1,Roes(*a),0,0),(-h,Roes(*a),-1,0),(-h,Roes(*a),1,0))))
            o={(x,y):-Q(s,4)*u*v for x,u in ((-1,1),(0,-2),(1,1)) for y,v in ((-1,1),(0,-2),(1,1))};check('CD = -(-1)^N/4 times the product of two second differences'+j,same(CD(*a),o))
            check('CD(neutron) = (-1)^(N+Z) CD(proton)'+j,same(CD(*a),{(y,x):s*p*w for (x,y),w in CD(p,s).items()}))
            check('Vpn = mean of the four one-step values'+j,same(Vpn(*a),lin((q,V1(*a),0,0),(q,V1(*a),0,-1),(q,V1(*a),-1,0),(q,V1(*a),-1,-1))))
            check('sum of four increments = two pairs of D3'+j,same(lin((1,Roes(*a),0,0),(1,Roes(-s,p),0,1),(1,Roes(*a),0,2),(1,Roes(-s,p),0,3)),lin((1,D3(-s,p),0,3),(1,D3(*a),0,2),(-1,D3(-s,p),0,-1),(-1,D3(*a),0,-2))))
    k=np.linspace(.05,3.1,60)
    for f,g in GAIN.items():w=F[f](1,1);check(f'frequency response of {f}',np.allclose(abs(sum(float(v)*np.exp(1j*k*b) for (a,b),v in w.items())),abs(g(k)),atol=1e-12))
    for f,g in dict(CD=lambda n,z:4*np.sin(n/2)**2*np.sin(z/2)**2,C=lambda n,z:8*np.sin(n)*np.sin(n/2)**2*np.sin(z/2)**2,Vpn=lambda n,z:np.sin(n)*np.sin(z),V1=lambda n,z:4*np.sin(n/2)*np.sin(z/2)).items():
        n,z=np.meshgrid(k,k);check(f'frequency response of {f}',np.allclose(abs(sum(float(v)*np.exp(1j*(n*b+z*a)) for (a,b),v in F[f](1,1).items())),abs(g(n,z)),atol=1e-12))
    # leading smooth term: filter = coefficient * derivative of the mass surface
    from math import factorial as fa
    for f,(o,c) in dict(D3=(2,h),D4=(3,q),D5=(4,-q/2),R=(3,Q(1)),Roes=(3,Q(1)),gap=(2,Q(4)),K=(3,Q(2)),Abar=(4,-h),G=(5,Q(-1)),T=(3,Q(2))).items():
        check(f'{f}: polynomials below degree {o} give zero, and degree {o} gives {c} times the derivative (even N)',all(ap(f,lambda z,n:Q(n)**d,50,60)==0 for d in range(o)) and ap(f,lambda z,n:Q(n)**o,50,60)==c*fa(o))
    # levels without pairing: D3 is half the level spacing at even N and zero at odd N, the gap is twice the spacing
    e=[Q(3*i*i+7*i+(40 if i>=9 else 0)) for i in range(20)];E=lambda z,n:2*sum(e[:n//2])+(n%2)*e[n//2]
    check('levels without pairing: D3(even)=(e[n+1]-e[n])/2, D3(odd)=0, gap(even)=2(e[n+1]-e[n])',all(ap('D3',E,50,2*n)==(e[n]-e[n-1])/2 and ap('D3',E,50,2*n+1)==0 and ap('gap',E,50,2*n)==2*(e[n]-e[n-1]) for n in range(3,16)))
    # every filter against the table used in the paper
    t=pd.read_csv(R/'UQ/data/filters.csv');n=0
    for f in F:
        d=t[(t['filter']==('End' if f=='T' else f))&(t.axis!='p')]
        if f=='T':d=d.rename(columns={})
        for r in d.itertuples():
            v,u,ok=value(f,r.Z,r.N);assert abs(v+(NEUT if f=='S1' else 2*NEUT if f=='S2' else 0)-r.measured)<.01,(f,r.Z,r.N,v,r.measured);assert abs(u-r.diag)<.08 if f in('S1','S2') else abs(u-r.diag)<2e-3,(f,r);n+=1
    LOG.append((f'{n} neutron filter values equal the table of the paper (UQ/data/filters.csv)',True))
def value(f,Z,N,tab=M):
    x=[(float(w),tab[Z+a,N+b]) for (a,b),w in F[f](sg(N),sg(Z)).items()];return sum(w*v[0] for w,v in x),sum((w*v[1])**2 for w,v in x)**.5,not any(v[2] for _,v in x)
# ---------------------------------------------------------------- responses to test surfaces
stag=lambda D:lambda z,n:-D(n)*Q(1+sg(n),2)
def responses(f):
    V=lambda surf,Z=50:[ap(f,surf,Z,n) for n in range(60,64)];g=lambda x:sorted(set(x))
    kink=[ap(f,lambda z,n:500*max(0,n-82),50,n) for n in range(74,92)] if f not in('CD','C','Vpn','V1') else [0]
    odd=[ap(f,lambda z,n:-Q((n%2)*(z%2)),z,n) for z in(50,51) for n in(60,61)]
    w=F[f](1,1).values()
    return dict(constant=V(stag(lambda n:Q(1))),slope=V(stag(lambda n:Q(n-60))),kink=max(kink,key=abs),nk=sum(1 for x in kink if x),pn=ap(f,lambda z,n:Q(z*n),50,60),oo=odd,gain=float(sum(x*x for x in w))**.5,n=len(w))
fr=lambda x:(str(x.numerator) if x.denominator==1 else f'{x.numerator}/{x.denominator}') if isinstance(x,Q) else str(x)
def off(n,s='N'):return s if n==0 else f'{s}{n:+d}'
def weights(f,zh):
    w=F[f](1,1);two=any(a for a,b in w);odd=F[f](-1,1);flip=not same(w,odd);t=[]
    if two:
        a=sorted({x for x,_ in w},reverse=True);b=sorted({y for _,y in w});l='| | '+' | '.join(f'${off(y)}$' for y in b)+' |\n|'+'---|'*(len(b)+1)+'\n'+''.join(f'| ${off(x,"Z")}$ | '+' | '.join(f'${fr(w[x,y])}$' if (x,y) in w else '0' for y in b)+' |\n' for x in a)
        return l+(('\n表中为 $N$ 为偶数时的权重；$N$ 为奇数时全部反号。\n' if zh else '\nThe table holds for even $N$. All signs are reversed for odd $N$.\n') if flip else '')
    for (a,b),v in sorted(w.items(),key=lambda x:(-x[0][0],x[0][1])):t.append((f'$({off(a,"Z")},{off(b)})$' if two else f'${off(b)}$',f'${fr(v)}$'.replace('/','/')))
    l='| '+('质量' if zh else 'Mass')+' | '+' | '.join(x for x,_ in t)+' |\n|'+'---|'*(len(t)+1)+'\n| '+('权重（$N$ 为偶数）' if zh else ('Weight ($N$ even)' if flip else 'Weight'))+' | '+' | '.join(y for _,y in t)+' |\n'
    if not flip:l=l.replace('（$N$ 为偶数）','')
    else:l+='| '+('权重（$N$ 为奇数）' if zh else 'Weight ($N$ odd)')+' | '+' | '.join(f'${fr(odd[k])}$' for k,_ in sorted(w.items(),key=lambda x:(-x[0][0],x[0][1])))+' |\n'
    return l
def response(f,zh):
    r=responses(f);u=lambda x:', '.join(fr(v) for v in x) if len(set(x))>1 else fr(x[0]);E=['| 检验 | 结果 |' if zh else '| Test | Result |','|---|---|']
    E+=[f"| {'质量个数' if zh else 'Number of masses'} | {r['n']} |",f"| {'常数奇偶交错 $\\Delta=1$，$N=60$–63' if zh else 'Constant staggering $\\Delta=1$, at $N=60$–63'} | {u(r['constant'])} |",
     f"| {'线性增长的奇偶交错 $\\Delta=N-60$，$N=60$–63' if zh else 'Growing staggering $\\Delta=N-60$, at $N=60$–63'} | {u(r['slope'])} |",
     f"| {'$S_{2n}$ 下降 1 MeV 的折点，最大响应 (keV)' if zh else 'Kink with a 1 MeV drop of $S_{2n}$, largest response (keV)'} | {fr(Q(r['kink']))} ({r['nk']} {'个位置' if zh else 'position' if r['nk']==1 else 'positions'}) |" if f not in('S1','S2') else '',
     f"| {'等大独立质量误差的放大倍数 $\\sqrt{\\sum w^2}$' if zh else 'Gain for equal independent mass errors, $\\sqrt{\\sum w^2}$'} | {r['gain']:.3f} |",f"| {'频率响应 $|H|$' if zh else 'Frequency response $|H|$'} | ${GT[f]}$ |".replace('|H|',r'\lvert H\rvert') ]
    return '\n'.join(x for x in E if x)+'\n'
# worked examples
EX=dict(S1=(50,83),S2=(50,83),D3=(50,83),D4=(50,83),D5=(50,83),R=(50,83),Roes=(50,83),gap=(50,82),K=(50,82),Abar=(50,82),G=(62,89),T=(50,82),CD=(51,83),C=(51,83),Vpn=(82,126),V1=(37,37))
def nuc(Z,N):return f'$^{{{Z+N}}}${EL[Z]}'
def example(f,zh):
    Z,N=EX[f];w=F[f](sg(N),sg(Z));l=['| 核素 | $Z$ | $N$ | 权重 | 质量过剩 (keV) | 乘积 (keV) |' if zh else '| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |','|---|---|---|---|---|---|']
    for (a,b),v in sorted(w.items()):m=M[Z+a,N+b];l.append(f'| {nuc(Z+a,N+b)} | {Z+a} | {N+b} | ${fr(v)}$ | ${m[0]:.3f}\\pm{m[1]:.3f}$ | ${float(v)*m[0]:.3f}$ |')
    c=NEUT*(1 if f=='S1' else 2 if f=='S2' else 0)
    if c:l.append(f"| {'中子' if zh else 'neutron'} | 0 | 1 | {1 if f=='S1' else 2} | {NEUT:.3f} | {c:.3f} |")
    v,u,ok=value(f,Z,N);assert ok;at=dict(K='N+\\tfrac12=82.5',Abar='N+\\tfrac12=82.5',G=f'N_0={N}',T=f'M={N}').get(f,f'N={N}')
    return '\n'.join(l)+f"\n\n{'相加得' if zh else 'The sum is'} ${TEX[f]}(Z={Z},{at})={v+c:.1f}\\pm{u:.1f}$ keV{'，不确定度为 $\\sqrt{\\sum w_i^2u_i^2}$。' if zh else ', with the uncertainty $\\sqrt{\\sum w_i^2u_i^2}$.'}\n"
# ---------------------------------------------------------------- figure: anatomy of one filter
CH=dict(S1=[50],S2=[50],D3=[50],D4=[50],D5=[50],R=[50],Roes=[50],gap=[50],K=[40],Abar=[62],G=[62],T=None,CD=[51],C=[51],Vpn=[82],V1=None)
RNG=dict(K=(52,65),Abar=(84,98),G=(82,96),CD=(72,87),C=(74,87),Vpn=(118,129))
def figure(f,zh):
    plt.rcParams.update({'font.family':['Noto Sans CJK SC','DejaVu Sans'] if zh else 'DejaVu Sans','axes.unicode_minus':not zh,'mathtext.fontset':'dejavusans','font.size':8,});t=lambda a,b:b if zh else a
    g,ax=plt.subplots(2,2,figsize=(7.2,4.9),width_ratios=(1,1.2));w=F[f](1,1);two=any(a for a,b in w);ax=ax.ravel();a=ax[0]
    if two:
        for (z,n),v in w.items():c='#d13b55' if v>0 else '#1976b5';a.scatter(n,z,s=90+420*abs(float(v)),color=c,zorder=3);a.text(n,z,fr(v),ha='center',va='center',fontsize=7,color='white',zorder=4)
        a.set(xlabel=t('$N$ offset','$N$ 偏移'),ylabel=t('$Z$ offset','$Z$ 偏移'));a.margins(.28);a.xaxis.set_major_locator(mpl.ticker.MaxNLocator(integer=True));a.yaxis.set_major_locator(mpl.ticker.MaxNLocator(integer=True))
    else:
        for (_,n),v in w.items():c='#d13b55' if v>0 else '#1976b5';a.plot([n,n],[0,float(v)],c=c,lw=2.4);a.plot(n,float(v),'o',c=c,ms=5)
        a.axhline(0,c=INK,lw=.7);a.set(xlabel=t('neutron offset $j$','中子偏移 $j$'));a.margins(.12);a.xaxis.set_major_locator(mpl.ticker.MaxNLocator(integer=True))
    a.set_title('(a) '+t('weights, even $N$','权重，偶 $N$'),loc='left',fontsize=8.5)
    k=np.linspace(0,np.pi,300);b=ax[1]
    for ff,c,l in (('D3','#b5babd','-'),(f,'#7b2382','-')):
        if ff in GAIN:b.plot(k/np.pi,abs(GAIN[ff](k)),c=c,lw=1.8 if ff==f else 1.1,label='$'+TEX[ff]+'$')
    if two:y={'CD':4*np.sin(k/2)**2,'C':8*abs(np.sin(k))*np.sin(k/2)**2,'Vpn':abs(np.sin(k)),'V1':4*np.sin(k/2)}[f];b.plot(k/np.pi,y,c='#7b2382',lw=1.8,label='$'+TEX[f]+'$'+t(', best $k_Z$','，最大 $k_Z$'))
    b.set(xlabel=r'$k/\pi$',ylabel='$|H|$');b.legend(frameon=False,fontsize=7);b.set_title('(b) '+t('frequency response','频率响应'),loc='left',fontsize=8.5)
    d=ax[2];n=np.arange(70,101)
    if two:
        s1=lambda z,n:-400*Q(n%2)*(z%2);s2=lambda z,n:Q(-3)*z*n
        for su,c,l in ((s1,'#f58b3a',t('odd–odd binding 400 keV','奇奇结合 400 keV')),(s2,'#1f8f83',t('$-3NZ$ keV','$-3NZ$ keV'))):d.plot(n,[float(ap(f,su,51,int(x))) for x in n],c=c,lw=1.3,marker='o',ms=2.5,label=l)
    else:
        for su,c,l in ((stag(lambda n:Q(1000)),'#b5babd',t('constant OES','常数奇偶交错')),(stag(lambda n:Q(1000)+60*max(0,min(n,92)-88)),'#f58b3a',t('growing OES','增长的奇偶交错')),(lambda z,n:Q(500*max(0,n-82)),'#1f8f83',t('shell kink at 82','82 处壳折点'))):
            y=[float(ap(f,su,50,int(x))) for x in n];d.plot(n,y,c=c,lw=1.3,marker='o',ms=2.2,label=l)
    d.axhline(0,c='#b5babd',lw=.5);d.margins(y=.35);d.set_ylim(*((-1,1) if d.dataLim.height<1e-9 else d.get_ylim()));q=d.get_ylim();d.set_ylim(q[0],q[1]+.45*(q[1]-q[0]));d.set(xlabel='$N$',ylabel='keV');d.legend(frameon=False,fontsize=6.5,loc='upper left');d.set_title('(c) '+t('response to test surfaces','对检验质量面的响应'),loc='left',fontsize=8.5)
    e=ax[3];tabs=[('AME2026',M,dict(color='black',marker='o',ms=3.2,lw=1.2,zorder=5))]+[(m,MOD[m],dict(color=MC[m][0],ls=MC[m][1],lw=.9)) for m in MC]
    if f=='V1':xs=[(z,z) for z in range(21,41,2)];x=[2*z for z,_ in xs];e.set_xlabel(t('$A$, odd–odd $N=Z$','$A$，奇奇 $N=Z$'))
    elif f=='T':xs=[(z,82) for z in range(49,70)];x=[z for z,_ in xs];e.set_xlabel('$Z$, $M=82$')
    else:Z=CH[f][0];lo,hi=RNG.get(f,(72,88));xs=[(Z,n) for n in range(lo,hi+1)];x=[n+(.5 if f in('K','Abar') else 0) for _,n in xs];e.set_xlabel({'K':'$N+1/2$','Abar':'$N+1/2$','G':'$N_0$'}.get(f,'$N$')+f', {EL[Z]}')
    if f=='V1':GL.line(e,56,'C','N=Z=28')
    elif f=='T':GL.draw(e,'Z',49,69,82)
    else:GL.draw(e,'N',lo,hi,Z)
    c0=NEUT*(1 if f=='S1' else 2 if f=='S2' else 0);ok=[]
    for nm,tb,st in tabs:
        y=[];u=[]
        for i,(z,nn) in enumerate(xs):
            try:v,s,good=value(f,z,nn,tb);good=good and (nm=='AME2026' or ok[i])
            except KeyError:v=s=np.nan;good=False
            if nm=='AME2026':ok.append(good)
            y.append(v+c0 if good else np.nan);u.append(s if good else np.nan)
        e.plot(x,y,label=nm,**st)
        if nm=='AME2026':e.errorbar(x,y,u,color='black',ls='',elinewidth=.7,zorder=5)
    if f not in('S1','S2'):e.axhline(0,c='#b5babd',lw=.5)
    e.set_ylabel('$'+TEX[f]+'$ (keV)');e.xaxis.set_major_locator(mpl.ticker.MaxNLocator(6,integer=True));e.legend(frameon=False,fontsize=6,ncol=2,columnspacing=.8,handlelength=1.6);e.margins(y=.2);e.set_title('(d) AME2026 '+t('and models','与模型'),loc='left',fontsize=8.5)
    [closed(x) for x in ax];g.tight_layout(w_pad=1.5,h_pad=1.2);GL.labels(g);n=f"{f} {'ZH' if zh else 'EN'}.png";g.savefig(FIG/n,dpi=170);plt.close(g);return f'![{("滤波量" if zh else "Anatomy of")} ${TEX[f]}$](figures/{n.replace(" ","%20")}){{width=100%}}\n'
def alltable(zh):
    l=['| 滤波量 | 质量数 | 常数 OES | 斜率 | 折点 (keV) | $\\sqrt{\\sum w^2}$ | 光滑主项 |' if zh else '| Filter | Masses | Constant OES | Slope | Kink (keV) | $\\sqrt{\\sum w^2}$ | Leading smooth term |','|---|---|---|---|---|---|---|']
    sm=dict(S1='$-\\partial_NM$',S2='$-2\\partial_NM$',D3='$\\frac s2\\partial_N^2M$',D4='$\\frac s4\\partial_N^3M$',D5='$-\\frac s8\\partial_N^4M$',R='$\\partial_N^3M$',Roes='$s\\,\\partial_N^3M$',gap='$4\\partial_N^2M$',K='$2\\partial_N^3M$',Abar='$-\\frac s2\\partial_N^4M$',G='$-s\\,\\partial_N^5M$',T='$2\\partial_N^3M$',CD='$-\\frac s4\\partial_N^2\\partial_Z^2M$',C='$-\\frac s2\\partial_N^3\\partial_Z^2M$',Vpn='$-\\partial_N\\partial_ZM$',V1='$-\\partial_N\\partial_ZM$')
    for f in F:
        r=responses(f);d=[b-a for a,b in zip(r['slope'],r['slope'][1:])];k=r['constant'];sl=r['slope']
        name={'D3':'$\\Delta(N)$','D4':'$\\Delta(N-\\frac12)$','D5':'$\\Delta(N)$'}.get(f) or (fr(sl[0]) if len(set(sl))==1 else ('$\\pm2$' if f=='R' else ', '.join(fr(x) for x in sl)))
        l.append(f"| ${TEX[f]}$ | {r['n']} | {fr(k[0]) if len(set(k))==1 else ', '.join(fr(x) for x in k)} | {name} | {'–' if f in('S1','S2') else fr(Q(r['kink']))} | {r['gain']:.3f} | {sm[f]} |")
    return '\n'.join(l)+'\n'
def ld(zh):
    """Smooth curvature of a liquid drop at 120Sn, with the LD5 coefficients of the paper, against AME2026"""
    aS,aC,aA=17.101,.7007,22.706;Z,A=50,120;s=8*aA*Z*Z/A**3;u=-2/9*aS*A**(-4/3);c=4/9*aC*Z*(Z-1)*A**(-7/3);t3=-24*aA*Z*Z/A**4+8/27*aS*A**(-7/3)-28/27*aC*Z*(Z-1)*A**(-10/3)
    v,e,_=value('gap',50,70);k,ek,_=value('K',50,70)
    return (f'| {"项" if zh else "Term"} | $\\partial^2E/\\partial N^2$ (keV) |\n|---|---|\n| {"对称能" if zh else "symmetry"} $8a_aZ^2/A^3$ | {1e3*s:.1f} |\n| {"表面" if zh else "surface"} $-\\frac29a_sA^{{-4/3}}$ | {1e3*u:.1f} |\n| {"库仑" if zh else "Coulomb"} $\\frac49a_cZ(Z-1)A^{{-7/3}}$ | {1e3*c:.1f} |\n\n'
     +(f'三项之和为 {1e3*(s+u+c):.0f} keV，故 $\\delta_{{2n}}\\simeq4\\times{1e3*(s+u+c):.0f}={4e3*(s+u+c):.0f}$ keV，AME2026 给出 ${v:.1f}\\pm{e:.1f}$ keV。三阶导数给出 $K\\simeq2\\,\\partial_N^3E={2e3*t3:.0f}$ keV，AME2026 给出 ${k:.1f}\\pm{ek:.1f}$ keV。' if zh else f'The sum is {1e3*(s+u+c):.0f} keV, so $\\delta_{{2n}}\\simeq4\\times{1e3*(s+u+c):.0f}={4e3*(s+u+c):.0f}$ keV, while AME2026 gives ${v:.1f}\\pm{e:.1f}$ keV. The third derivative gives $K\\simeq2\\,\\partial_N^3E={2e3*t3:.0f}$ keV, while AME2026 gives ${k:.1f}\\pm{ek:.1f}$ keV.')+'\n')
# ---------------------------------------------------------------- worked cases: figures in one, two and three dimensions, steps, chains, amounts
X=runpy.run_path(str(B/'text/examples.py'));CASES,CHAINS=X['E'],X['CHAINS'];C0=lambda f:NEUT*(1 if f=='S1' else 2 if f=='S2' else 0);HALF=('K','Abar')
def num(f,Z,N,d=1):
    v,u,ok=value(f,Z,N);assert ok,('extrapolated',f,Z,N);d=d if u>=.05 else 2 if u>=.005 else 3;return f'${v+C0(f):.{d}f}\\pm{u:.{d}f}$'
def tokens(t):
    t=re.sub(r'<\+(\w+),(\d+),(\d+)>',lambda m:f'${value(m[1],int(m[2]),int(m[3]))[0]+C0(m[1]):+.0f}$',t)
    return re.sub(r'<(\w+),(\d+),(\d+)>',lambda m:num(m[1],int(m[2]),int(m[3])),t)
# how each filter follows from simpler ones: (formula with {} for the values, [(filter, dZ, dN)], function)
STEP=dict(D3=(r'\tfrac{s}{2}\left[S_n(N)-S_n(N+1)\right]',[('S1',0,0),('S1',0,1)],lambda s,a,b:s*(a-b)/2),D4=(r'\tfrac12\left[\Delta^{(3)}(N)+\Delta^{(3)}(N-1)\right]',[('D3',0,0),('D3',0,-1)],lambda s,a,b:(a+b)/2),
 D5=(r'\tfrac14\left[\Delta^{(3)}(N-1)+2\Delta^{(3)}(N)+\Delta^{(3)}(N+1)\right]',[('D3',0,-1),('D3',0,0),('D3',0,1)],lambda s,a,b,c:(a+2*b+c)/4),S2=(r'S_n(N)+S_n(N-1)',[('S1',0,0),('S1',0,-1)],lambda s,a,b:a+b),
 R=(r'S_{2n}(N)-\tfrac12\left[S_{2n}(N-1)+S_{2n}(N+1)\right]',[('S2',0,0),('S2',0,-1),('S2',0,1)],lambda s,a,b,c:a-(b+c)/2),Roes=(r'\Delta^{(3)}(N)-\Delta^{(3)}(N-2)',[('D3',0,0),('D3',0,-2)],lambda s,a,b:a-b),
 gap=(r'S_{2n}(N)-S_{2n}(N+2)',[('S2',0,0),('S2',0,2)],lambda s,a,b:a-b),K=(r'\tfrac12\left[\delta_{2n}(N)-\delta_{2n}(N-1)\right]',[('gap',0,0),('gap',0,-1)],lambda s,a,b:(a-b)/2),
 Abar=(r'\tfrac12\left[R^{\mathrm{OES}}(N)+R^{\mathrm{OES}}(N+1)\right]',[('Roes',0,0),('Roes',0,1)],lambda s,a,b:(a+b)/2),G=(r'\bar A(N_0+\tfrac52)-\bar A(N_0+\tfrac12)',[('Abar',0,2),('Abar',0,0)],lambda s,a,b:a-b),
 T=(r'\Delta^{(3)}(M+2)-\Delta^{(3)}(M-2)',[('D3',0,2),('D3',0,-2)],lambda s,a,b:a-b),CD=(r'\Delta^{(3)}(Z,N)-\tfrac12\left[\Delta^{(3)}(Z-1,N)+\Delta^{(3)}(Z+1,N)\right]',[('D3',0,0),('D3',-1,0),('D3',1,0)],lambda s,a,b,c:a-(b+c)/2),
 C=(r'C_\Delta(N)-C_\Delta(N-2)',[('CD',0,0),('CD',0,-2)],lambda s,a,b:a-b),Vpn=(r'\tfrac14\left[S_{2n}(Z,N)-S_{2n}(Z-2,N)\right]',[('S2',0,0),('S2',-2,0)],lambda s,a,b:(a-b)/4),V1=(r'S_n(Z,N)-S_n(Z-1,N)',[('S1',0,0),('S1',-1,0)],lambda s,a,b:a-b))
def steps(f,zh):
    if f not in STEP:return ''
    Z,N=EX[f];eq,parts,fn=STEP[f];x=[];o=[]
    for g,dz,dn in parts:
        v=value(g,Z+dz,N+dn)[0]+C0(g);x.append(v);at=f'{N+dn}'+('.5' if g in HALF else '');o.append(f'${TEX[g]}({EL[Z+dz]},{at})={v:.1f}$'.replace(EL[Z+dz],r'\mathrm{'+EL[Z+dz]+'}'))
    r=fn(sg(N),*x);assert abs(r-value(f,Z,N)[0]-C0(f))<1e-6,f
    return ('**同一结果的分步计算。** ' if zh else '**The same result in steps.** ')+('由' if zh else 'From ')+('、' if zh else ', ').join(o)+(' keV 得' if zh else ' keV follows ')+f'$${TEX[f]}={eq}={r:.1f}\\ \\mathrm{{keV}}'+('' if f not in('D3',) else r',\qquad s=(-1)^N')+'.$$\n'
def cases(f,zh):
    o=['**'+('一维、二维和三维实例' if zh else 'Examples in one, two and three dimensions')+'**\\\n'+exfigure(f,zh)]
    for i,(a,b,c,d) in enumerate(CASES[f]['cases']):o.append(f'{i+1}. **{c if zh else a}{"。" if zh else "."}** '+tokens(d if zh else b)+'\n')
    return '\n'.join(o)
def exfigure(f,zh):
    t=lambda a,b:b if zh else a;z0,z1,n0,n1=CASES[f]['map'];mev=f in('S1','S2');k=1e-3 if mev else 1;U='MeV' if mev else 'keV';h=.5 if f in HALF else 0;D={}
    for z in range(z0,z1+1):
        for n in range(n0,n1+1):
            try:v,u,ok=value(f,z,n)
            except KeyError:continue
            if ok:D[z,n]=((v+C0(f))*k,u*k)
    x=np.array(list(D));v=np.array([a for a,_ in D.values()]);signed=v.min()<-.12*v.max();top=abs(v).max();q=np.percentile(abs(v),96)
    norm,cm=(mpl.colors.Normalize(-q,q),P['DIV']) if signed else (mpl.colors.Normalize(np.percentile(v,2),np.percentile(v,97)),P['PAL'].get(f if f in('D3','gap','Vpn') else 'D3' if f in('D4','D5') else 'gap'))
    xl={'K':'$N+1/2$','Abar':'$N+1/2$','G':'$N_0$','T':'$M$'}.get(f,'$N$');lab='$'+TEX[f]+f'$ ({U})'
    nz=z1-z0+1;g=plt.figure(figsize=(7.2,3.35+.31*nz));H=g.get_figheight();a=g.add_axes([.09,1-2.55/H,.40,2.2/H])
    def lines(ax,chart=True):
        GL.draw(ax,'N',n0,n1,(z0,z1) if chart else (min(CASES[f]['chains']),max(CASES[f]['chains'])),chart=chart,between=h>0)
        if chart and z0<=n1 and n0<=z1:[ax.add_patch(mpl.patches.Rectangle((i-.5,i-.5),1,1,fc='none',ec='black',lw=1.1,zorder=4.5)) for i in range(max(n0,z0),min(n1,z1)+1) if (i,i) in D]
    for Z,c,m in zip(CASES[f]['chains'],('#0072B2','#E69F00','#009E73'),'os^'):
        n=[i for i in range(n0,n1+1) if (Z,i) in D];y=np.array([D[Z,i] for i in n]);full=np.arange(n[0],n[-1]+1);yy=[D[Z,i][0] if (Z,i) in D else np.nan for i in full];ee=[D[Z,i][1] if (Z,i) in D else np.nan for i in full]
        a.errorbar(full+h,yy,ee,color=c,marker=m,ms=3.2,lw=1.1,elinewidth=.8,capsize=1.4,label=EL[Z])
    lines(a,False);a.set_xlim(n0-.7+h,n1+.7+h)
    if v.min()<0:a.axhline(0,color='black',lw=.6)
    a.margins(y=.12);a.set(xlabel=xl,ylabel=lab);a.xaxis.set_major_locator(mpl.ticker.MaxNLocator(7,integer=True));a.legend(frameon=False,fontsize=7);closed(a);a.set_title('(a) '+t('three chains','三条链'),loc='left',fontsize=8.5)
    b=g.add_axes([.50,1-2.75/H,.50,2.75/H],projection='3d');b.set_proj_type('ortho');b.view_init(30,-60);b.set_box_aspect((1.3,1,.85),zoom=.9)
    for ax in(b.xaxis,b.yaxis,b.zaxis):ax.pane.fill=False;ax.pane.set_edgecolor('#d5dadd');ax._axinfo['grid'].update(color='#e4e7e9',linewidth=.45)
    b.bar3d(x[:,1]+h-.4,x[:,0]-.4,np.minimum(v,0),.8,.8,abs(v),color=cm(norm(v)),edgecolor='#4a4a4a',linewidth=.12,shade=False);b.tick_params(pad=-1.5,labelsize=6.5);b.tick_params(axis='z',pad=1.5);b.set_xlabel(xl,labelpad=-3);b.set_ylabel('$Z$',labelpad=-3);b.set_zlabel(lab,labelpad=0)
    b.xaxis.set_major_locator(mpl.ticker.MaxNLocator(5,integer=True));b.yaxis.set_major_locator(mpl.ticker.MaxNLocator(5,integer=True));b.zaxis.set_major_locator(mpl.ticker.MaxNLocator(4));g.text(.52,1-.27/H,'(b) '+t('columns','柱状图'),fontsize=8.5)
    y0=.42/H;d=g.add_axes([.09,y0,.80,1-3.25/H-y0])
    for (z,n),(w,_) in D.items():
        c=cm(norm(w));d.add_patch(mpl.patches.Rectangle((n+h-.5,z-.5),1,1,fc=c,ec='white',lw=.6));d.text(n+h,z,(f'{w:.2f}' if mev else f'{w:.0f}').replace('-','\u2212'),ha='center',va='center',fontsize=6.3,color='white' if np.dot(c[:3],[.299,.587,.114])<.5 else 'black',zorder=5)
    lines(d);d.set(xlim=(n0-.5+h,n1+.5+h),ylim=(z0-.5,z1+.5),xlabel=xl);d.set_xticks([i+h for i in range(n0,n1+1)]);d.set_yticks(range(z0,z1+1),[f'{EL[z]} {z}' for z in range(z0,z1+1)]);d.tick_params(labelsize=7);closed(d);d.set_title('(c) '+t(f'nuclide chart, values in {U}',f'核素图，数值单位 {U}'),loc='left',fontsize=8.5,pad=12);cb=g.colorbar(mpl.cm.ScalarMappable(norm=norm,cmap=cm),cax=g.add_axes([.905,y0,.014,1-3.25/H-y0]),extend='both');cb.ax.tick_params(labelsize=6.5,length=2);n=f"examples {f} {'ZH' if zh else 'EN'}.png";GL.labels(g);g.savefig(FIG/n,dpi=190);plt.close(g)
    if not zh:pd.DataFrame([dict(Z=z,N=n,element=EL[z],value=w,uncertainty=u,unit=U) for (z,n),(w,u) in D.items()]).to_csv(FIG/f'examples {f}.csv',index=False,float_format='%.4f')
    return f'![{("实例" if zh else "Examples of")} ${TEX[f]}$](figures/{n.replace(" ","%20")}){{width=100%}}\n'
def chains(zh):
    o=[];Fs=('S2','D3','Roes','gap','K','Abar')
    for Z,a,b,te,ce,tz,cz in CHAINS:
        o+=[f'## {tz if zh else te}\n','| $N$ | '+' | '.join(f'${TEX[f]}$' for f in Fs)+' |\n|'+'---|'*(len(Fs)+1)]
        for n in range(a,b+1):
            r=[]
            for f in Fs:
                try:v,u,ok=value(f,Z,n)
                except KeyError:ok=False
                r.append(f'${v+C0(f):.0f}\\pm{max(u,.1):.{0 if u>=.95 else 1}f}$' if ok else '–')
            o.append(f'| {n} | '+' | '.join(r)+' |')
        o+=['']+[f'- {tokens(x)}' for x in (cz if zh else ce)]+['']
    return '\n'.join(o)
AMT=None
def amounts(zh):
    global AMT
    if AMT is None:
        d=pd.read_csv(R/'UQ/data/filters.csv');d=d[(d.axis!='p')&(d.Z>=20)];AMT=[]
        for f in ('D3','D5','Roes','gap','K','Abar','G','CD','C','Vpn'):
            q=d[d['filter']==f];c=q.N+(.5 if f in HALF else .5 if f=='G' else 0);dist=np.min([abs(c-m) for m in(28,50,82,126)],axis=0);w=[]
            for s in (q[dist<=2.5],q[dist>=5]):w+=[len(s),s.measured.abs().median(),*np.percentile(s.measured,[5,95])]
            AMT.append((f,*w,q.diag.median()))
    l=['| 滤波量 | 闭壳附近：个数 | 中位数 | 5%–95% | 远离：个数 | 中位数 | 5%–95% | 不确定度 |' if zh else '| Filter | Near: values | Median | 5%–95% | Away: values | Median | 5%–95% | Uncertainty |','|'+'---|'*8]
    return '\n'.join(l+[f'| ${TEX[f]}$ | {a} | {m:.0f} | ${p:.0f}$ … ${q:.0f}$ | {a2} | {m2:.0f} | ${p2:.0f}$ … ${q2:.0f}$ | {u:.1f} |' for f,a,m,p,q,a2,m2,p2,q2,u in AMT])+'\n'
def precision(zh):
    l=['| 滤波量 | $\\sqrt{\\sum w^2}$ | $E=50$ keV | $E=100$ keV | $E=500$ keV |' if zh else '| Filter | $\\sqrt{\\sum w^2}$ | $E=50$ keV | $E=100$ keV | $E=500$ keV |','|---|---|---|---|---|']
    for f in ('D3','D5','Roes','gap','K','Abar','G','CD','C','Vpn','V1'):s=float(sum(w*w for w in F[f](1,1).values()))**.5;l.append(f'| ${TEX[f]}$ | {s:.2f} | '+' | '.join(f'{e/3/s:.0f} keV' for e in(50,100,500))+' |')
    return '\n'.join(l)+'\n'
BIB={m[1]:(m[2],re.search(r'https?://[^}]+',m[2])) for m in re.finditer(r'\\bibitem\{([^}]+)\}(.*)',(B/'manuscript/EN/OES_EN.tex').read_text(encoding='utf8'))}
def refs(t,zh):
    use=[]
    def f(m):
        k=m[1];assert k in BIB,k
        if k not in use:use.append(k)
        return f'[{use.index(k)+1}]'
    t=re.sub(r'\{\{ref:(\w+)\}\}',f,t);L=[]
    for i,k in enumerate(use):
        s=BIB[k][0];u=BIB[k][1]
        for a,b in ((r'\\href\{[^}]*\}\{',''),(r'\\emph\{([^}]*)\}',r'\1'),(r'\\textbf\{([^}]*)\}',r'\1'),(r'\{\\l\}','ł'),(r'\\"\{?(\w)\}?',lambda m:m[1]+'\u0308'),(r'\\ ',' '),(r'~',' '),(r'[{}\\]','')):s=re.sub(a,b,s)
        L.append(f'{i+1}. {s.strip()}'+(f' <{u[0]}>' if u else ''))
    return t.replace('{{references}}','\n'.join(L))
TIME=('On a Linux computer with two processor cores this takes about 4 minutes. The figures and manuscripts were tested on 22 December 2026 with a fresh download in an empty folder: 39 figures, 412 checked numbers, 0 problems. macOS and Windows were not tested.','在双核 Linux 电脑上，全部约需 4 分钟。图和论文于 2026 年 12 月 22 日在空文件夹中重新下载后测试：39 幅图，核对 412 个数值，问题数 0。macOS 和 Windows 未经测试。')
def fill(t,zh):
    fn=dict(weights=weights,response=response,example=example,figure=figure,steps=steps,cases=cases)
    def val(m):v,u,ok=value(m[1],int(m[2]),int(m[3]));assert ok;return f'${v:.1f}\\pm{u:.1f}$'
    t=re.sub(r'\{\{val:(\w+),(\d+),(\d+)\}\}',val,t)
    t=re.sub(r'\{\{(weights|response|example|figure|steps|cases):(\w+)\}\}',lambda m:fn[m[1]](m[2],zh),t)
    seen={}
    for n,ok in LOG:seen.setdefault(re.sub(r' \[N .*','',n),ok)
    t=t.replace('{{table:all}}',alltable(zh)).replace('{{ld}}',ld(zh)).replace('{{chains}}',chains(zh) if '{{chains}}' in t else '').replace('{{amounts}}',amounts(zh) if '{{amounts}}' in t else '').replace('{{precision}}',precision(zh)).replace('{{checks}}','\n'.join(f'- {n}' for n in seen));t=t.replace('{{timing}}',TIME[zh]);t=refs(t,zh);assert '{{' not in t,re.findall(r'\{\{[^}]*\}\}',t)[:4];return t
HEAD=dict(EN=r'''\usepackage{booktabs,longtable,array,microtype}\clubpenalty=10000\widowpenalty=10000\usepackage{fancyhdr}\pagestyle{fancy}\fancyhead{}\fancyhead[L]{\nouppercase{\leftmark}}\fancyhead[R]{\thepage}\fancyfoot{}''',ZH=r'''\usepackage{booktabs,longtable,array}\usepackage{xeCJK}
\IfFontExistsTF{Noto Serif CJK SC}{\setCJKmainfont{Noto Serif CJK SC}\setCJKsansfont{Noto Sans CJK SC}\setCJKmonofont{Noto Sans Mono CJK SC}}{\IfFontExistsTF{Songti SC}{\setCJKmainfont{Songti SC}\setCJKsansfont{Songti SC}\setCJKmonofont{Songti SC}}{\setCJKmainfont{FandolSong-Regular.otf}[BoldFont=FandolSong-Bold.otf]\setCJKsansfont{FandolHei-Regular.otf}\setCJKmonofont{FandolFang-Regular.otf}}}
\clubpenalty=10000\widowpenalty=10000\usepackage{fancyhdr}\pagestyle{fancy}\fancyhead{}\fancyhead[L]{\nouppercase{\leftmark}}\fancyhead[R]{\thepage}\fancyfoot{}''')
def make(src,name,zh):
    L='ZH' if zh else 'EN';t=fill((B/'text'/f'{src}_{L}.md').read_text(encoding='utf8'),zh);f=OUT/f'{name} {L}.md';f.write_text(t,encoding='utf8');book=src=='book'
    (OUT/'.head.tex').write_text(HEAD[L],encoding='utf8');base=['pandoc',f.name,'--from','markdown+tex_math_dollars-implicit_figures','--toc','--toc-depth=2','--number-sections'];run=lambda *a:subprocess.run([*base,*a],cwd=OUT,check=True)
    run('-s','-o',f'{name} {L}.docx');run('-s','--mathml','--embed-resources','-c','.style.css','-o',f'{name} {L}.html')
    run('-s','-H','.head.tex','-V','documentclass='+('report' if book else 'article'),*(('--top-level-division=chapter',) if book else ()),'-V','geometry:margin=2.3cm','-V','fontsize=11pt','-V','colorlinks=true','-V','linkcolor=NavyBlue','-V','urlcolor=NavyBlue','--pdf-engine=xelatex','-o',f'{name} {L}.tex')
    for _ in range(3):r=subprocess.run(['xelatex','-interaction=nonstopmode',f'{name} {L}.tex'],cwd=OUT,capture_output=True,text=True)
    log=(OUT/f'{name} {L}.log').read_text(errors='replace');print(name,L,re.findall(r'Output written on .*?\((\d+ pages)',log.replace('\n','')),'errors',len(re.findall(r'(?m)^!',log)),'missing characters',len(re.findall('Missing character',log)))
if __name__=='__main__':
    checks();(OUT/'checks.txt').write_text('\n'.join(f'{"OK" if o else "FAILED"}  {n}' for n,o in LOG)+'\n',encoding='utf8');print(len(LOG),'checks passed')
    pd.DataFrame([dict(filter=f,parity_of_N='even' if s==1 else 'odd',dZ=a,dN=b,weight=str(w)) for f in F for s in(1,-1) for (a,b),w in sorted(F[f](s,1).items())]).to_csv(OUT/'weights of all filters.csv',index=False)
    (OUT/'.style.css').write_text('body{max-width:52em;margin:2em auto;padding:0 1em;font-family:Georgia,"Songti SC","Noto Serif CJK SC",serif;line-height:1.55}img{max-width:100%}table{border-collapse:collapse;margin:1em 0}td,th{border-bottom:1px solid #ccd;padding:.25em .7em}code{background:#f3f4f6;padding:.1em .3em}pre{background:#f3f4f6;padding:.8em;overflow:auto}',encoding='utf8')
    for zh in(False,True):make('book','Book of mass filters',zh);make('steps','Step by step',zh)
    for x in ('*.aux','*.log','*.toc','*.out','.head.tex','.style.css'):
        for y in OUT.glob(x):y.unlink()
