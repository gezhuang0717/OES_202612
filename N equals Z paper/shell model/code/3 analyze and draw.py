"""Tables and figures from the saved shell-model runs. Run: python3 "3 analyze and draw.py"   (a few seconds, KSHELL is not needed)
Reads ../results/runs/*.json (script 2), the half-lives and masses of ../../data/beta strength in half-lives.csv and the measured B(GT) of ../../data.
Writes ../results/*.csv, ../../results/numbers shell model.json (numbers for the text) and Figs. 12, S8 and S9 in ../../figures."""
import json,sys,math,re,pathlib
import numpy as np,pandas as pd
sys.dont_write_bytecode=True;H=pathlib.Path(__file__).resolve().parent.parent;N=H.parent;sys.path.insert(0,str(N/'code'))
from masses import rate,M26
from scipy.optimize import brentq
from matplotlib.patches import Rectangle
import matplotlib as mpl;mpl.use('Agg');import matplotlib.pyplot as plt
INK,RED,BLU,ORA,TEA,VIO,GRY='#20262b','#c1121f','#1f63b5','#e08a00','#1b8a77','#7b2d8b','#8b9298'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':7.6,'axes.titlesize':8,'axes.titlelocation':'left','legend.frameon':False,'legend.fontsize':6.2,'xtick.direction':'in','ytick.direction':'in','xtick.top':True,'ytick.right':True,'xtick.labelsize':7,'ytick.labelsize':7,'axes.linewidth':.8,'savefig.bbox':'tight','savefig.pad_inches':.03,'pdf.fonttype':42,'mathtext.fontset':'dejavusans'})
Q1,uQ1=.744,.015;Q2=Q1**2                                                  # quenching factor in the pf shell, Martinez-Pinedo et al. 1996
R={f.stem:json.loads(f.read_text()) for f in (H/'results/runs').glob('*.json') if f.stem!='checks'}
for r in R.values():
    if not r['states'] and r['total']:r['states']=[(0.,r['total'])]                                        # the whole strength lies in one state (closed shell)
    if 'analog' in r:r['states']=[(e+r['E']-r['analog'],b) for e,b in r['states']]              # energies relative to the analog state in the same space
sup=lambda n:(lambda m:f'$^{{{m[1]}}}${m[2]}')(re.match(r'(\d+)(\w+)',n));out={}
def save(n,rows,cols):pd.DataFrame(rows,columns=cols).to_csv(H/'results'/n,index=False,encoding='utf-8-sig',float_format='%.5f')
def fig(f,n):
    for x in ('pdf','png'):f.savefig(N/'figures'/f'Fig {n}.{x}',dpi=220)
    plt.close(f);print('Fig',n)
# ---------------------------------------------------------------- A  T_z = -1: effective B(GT) from mass and half-life against KSHELL
X=pd.read_csv(N/'data/beta strength in half-lives.csv',encoding='utf-8-sig');X=X[(X.Tz==-1)].drop_duplicates('nucleus').set_index('nucleus')
def eff(r,n,dq=0.):
    """Effective B(GT) without quenching: each 1+ state weighted with its rate function relative to the analog state. dq: change of the decay energy (keV)."""
    q=X.loc[n,'Q_EC (MeV)']*1e3+dq;z=int(X.loc[n,'Z']);a=z+int(X.loc[n,'N']);return sum(b*rate(q-1e3*e,z,a) for e,b in r['states'] if q-1e3*e>50)/rate(q,z,a)
NAME={'kb3g.snt':'KB3G','gxpf1a.snt':'GXPF1A','jun45.snt':'JUN45'};T=[];W=[]
for k,r in R.items():
    n=k.split()[0]
    if n not in X.index:continue
    x=X.loc[n];v=eff(r,n);uq=abs(eff(r,n,1e3*x['u_Q'])-eff(r,n,-1e3*x['u_Q']))/2;m=re.search(r' [tg](\d)',k)
    T.append((n,k,NAME[r['input']['inter']],int(m[1]) if m else 9,*r['dims'],r['total'],sum(b for e,b in r['states'] if e<x['Q_EC (MeV)']),min((e for e,b in r['states'] if b>.02),default=np.nan),v,Q2*v,Q2*uq,2*uQ1/Q1*Q2*v,x['effective B(GT)'],x['uB+'],x['uB-']))
    W+=[(k,e,b) for e,b in r['states']]
T=pd.DataFrame(T,columns=['nucleus','run','interaction','particles allowed above the shell (9: all)','dimension parent','dimension daughter','total B(GT)','B(GT) below Q_EC','lowest 1+ relative to the analog state (MeV)','effective B(GT), bare','effective B(GT), quenched','u from Q','u from quenching','effective B(GT), mass and half-life','u+','u-'])
T['A']=[int(re.match(r'\d+',n)[0]) for n in T.nucleus];T=T.sort_values(['A','interaction','particles allowed above the shell (9: all)']).drop(columns='A').reset_index(drop=True);T.to_csv(H/'results/Tz=-1 effective strength.csv',index=False,encoding='utf-8-sig',float_format='%.5f')
save('strength functions.csv',W,['run','energy relative to the analog state (MeV)','B(GT)'])
T.columns=['n','run','inter','t','d1','d2','total','win','low','bare','q','uQ','uq','x','up','um'];MAIN=('KB3G','JUN45');L=list(dict.fromkeys(T.n));F=[]
for n in L:
    g=T[T.n==n];a=g[g.inter.isin(MAIN)].sort_values('t');b=g[~g.inter.isin(MAIN)].sort_values('t');v0=a.q.iloc[-1];v1=b.q.iloc[-1];w=a[a.t==b.t.iloc[-1]];d=(v1-(w.q.iloc[0] if len(w) else v0))/2;v=v0+d   # the two interactions are compared in the same space
    ui=abs(d);z=a if len(a)>1 else b;ut=abs(z.q.iloc[-1]-z.q.iloc[-2]) if len(z)>1 else 0.;s=v/v0;uQ,uq=a.uQ.iloc[-1]*s,a.uq.iloc[-1]*s;u=math.sqrt(ui**2+ut**2+uQ**2+uq**2);F.append((n,v0,v1,v,u,ui,ut,uq,uQ,a.x.iloc[0],a.up.iloc[0],a.um.iloc[0]))
F=pd.DataFrame(F,columns=['nucleus','KB3G or JUN45','GXPF1A','mean','u total','u interaction','u truncation','u quenching','u Q value','mass and half-life','u+','u-']);F.to_csv(H/'results/theory with uncertainties.csv',index=False,encoding='utf-8-sig',float_format='%.4f');F=F.set_index('nucleus');print(F.round(3).to_string())
for n,r in F.iterrows():out['sm'+n],out['usm'+n],out['sa'+n],out['sb'+n]=r['mean'],r['u total'],r.iloc[0],r.iloc[1];out['sz'+n]=(r['mean']-r['mass and half-life'])/math.hypot(r['u total'],r['u-'] if r['mean']<r['mass and half-life'] else r['u+'])
# ---------------------------------------------------------------- B  N = 50: ratio of 100Sn to 98Cd
hin=pd.read_csv(N/'data/hindrance at N=50.csv',encoding='utf-8-sig').set_index('nucleus');tin=pd.read_csv(N/'data/tin-100.csv',encoding='utf-8-sig').set_index('source')
S=[]
for k,r in R.items():
    m=re.match(r'(\w+) A0 ([\d.]+) A1 ([\d.]+) t(\d)',k)
    if not m:continue
    e0=max(r['states'],key=lambda s:s[1])[0];main=sum(b for e,b in r['states'] if abs(e-e0)<1.5);S.append((m[1],float(m[2]),float(m[3]),int(m[4]),*r['dims'],r['total'],main,e0,r['total']/{'94Ru':64/9,'96Pd':96/9,'98Cd':128/9,'100Sn':160/9}[m[1]]))
S=pd.DataFrame(S,columns=['nucleus','A0','A1','t','dimension parent','dimension daughter','total B(GT)','B(GT) within 1.5 MeV of the main peak','main peak (MeV)','total / single-particle value']).sort_values(['A0','A1','t','nucleus']);S.to_csv(H/'results/N=50 strengths.csv',index=False,encoding='utf-8-sig',float_format='%.5f')
P=[]
for (a,b,t),g in S.groupby(['A0','A1','t']):
    g=g.set_index('nucleus')
    if {'100Sn','98Cd'}<=set(g.index):
        for c in ('total B(GT)','B(GT) within 1.5 MeV of the main peak'):P.append((a,b,t,c,g.loc['100Sn',c]/g.loc['98Cd',c]))
P=pd.DataFrame(P,columns=['A0','A1','t','strength','ratio 100Sn / 98Cd']);bcd,ucd=hin.loc['98Cd','B(GT)'],hin.loc['98Cd','u'];P['B(GT) of 100Sn from the ratio']=P.iloc[:,4]*bcd;P.to_csv(H/'results/ratio of tin-100 to cadmium-98.csv',index=False,encoding='utf-8-sig',float_format='%.5f')
c=P[P.t==2]['ratio 100Sn / 98Cd']
if len(c):
    r,u=float(c.mean()),float(c.std(ddof=1)) if len(c)>1 else .1;u=max(u,float(np.ptp(c))/2);out.update(ratSn=r,uratSn=u,BSn=r*bcd,uBSn=math.hypot(u*bcd,r*ucd),ratlo=float(c.min()),rathiSn=float(c.max()))
    for k,s in (('2012','AME2026 (beta decay 2012)'),('2019','beta decay 2019'),('me','mean of the two mass estimates')):
        q=tin.loc[s];out['sB'+k]=(q['B(GT)']-out['BSn'])/math.hypot(q['u-'],out['uBSn'])
out['smdev']=100*max(abs(F.loc[n,'mean']/F.loc[n,'mass and half-life']-1) for n in ('46Cr','50Fe','54Ni'));out['smf62'],out['smg62']=(F.loc['62Ge'].iloc[j]/F.loc['62Ge','mass and half-life'] for j in (0,1));out['smc62']=float(T[T.run=='62Ge t6 gx'].q.iloc[0])
# decay energy of 100Sn that belongs to the calculated strength
BQ=lambda q:6144.5/1.2754**2/(rate(1e3*q-2760.,50,100)*1.17);v,lo,hi=(brentq(lambda q:BQ(q)-x,5.5,9.5) for x in (out['BSn'],out['BSn']+out['uBSn'],out['BSn']-out['uBSn']));out['QSn'],out['uQSn']=v,(hi-lo)/2;out['MSn'],out['uMSn']=v+M26[49,51][0]/1e3,(hi-lo)/2
z=S[(S.nucleus=='100Sn')&(S.t==2)];out['smfrac']=100*float((z.iloc[:,7]/z['total B(GT)']).mean());out['sm98']=float(S[(S.nucleus=='98Cd')&(S.t==2)]['total B(GT)'].mean());out['smit']=min(r['iterations'] for k,r in R.items() if re.search(r' (t[2-9]|g2)',k))
out={k:float(v) for k,v in out.items()};(N/'results/numbers shell model.json').write_text(json.dumps(out,indent=1));print(json.dumps(out,indent=0))
# ---------------------------------------------------------------- Fig. 12
def box(a,x,v,u,co,w=.36):a.add_patch(Rectangle((x-w,v-u),2*w,2*u,fc=co,alpha=.30,ec='none',zorder=1));a.plot([x-w,x+w],[v,v],color=co,lw=1.3,zorder=2)
f,ax=plt.subplots(1,3,figsize=(7.2,3.),gridspec_kw=dict(width_ratios=[1.25,.95,1.15],wspace=.34));a=ax[0]
for i,(n,r) in enumerate(F.iterrows()):
    pf=int(re.match(r'\d+',n)[0])<60;box(a,i,r['mean'],r['u total'],RED);a.plot(i-.22,r.iloc[0],'s' if pf else 'D',color=BLU if pf else ORA,mfc='white',ms=3.8,mew=.9,zorder=4);a.plot(i+.22,r.iloc[1],'^',color=TEA,mfc='white',ms=4.2,mew=.9,zorder=4);a.errorbar(i,r['mass and half-life'],[[r['u-']],[r['u+']]],fmt='o',color=INK,ms=4.2,elinewidth=1,capsize=1.8,zorder=6)
a.plot([],[],'o',color=INK,ms=4.2,label='mass and half-life');a.plot([],[],color=RED,lw=5,alpha=.35,solid_capstyle='butt',label='shell model, total error')
for mk,co,l in (('s',BLU,'KB3G'),('D',ORA,'JUN45'),('^',TEA,'GXPF1A')):a.plot([],[],mk,color=co,mfc='white',ms=4,label=l)
a.set_xticks(range(len(F)),[sup(n) for n in F.index],rotation=90);a.set(ylabel=r'Effective $B$(GT)',xlim=(-.6,len(F)-.4),ylim=(0,2.9));a.legend(loc='upper right',ncol=1,labelspacing=.3,handletextpad=1.,handlelength=1.4);a.set_title(r'(a) $T_z=-1$ nuclei');a.tick_params(axis='x',length=0)
b=ax[1]
for k,co in (('100Sn',RED),('98Cd',BLU)):
    q=f'{k} A0 0.25 A1 0.25 t2';s=np.array(R[q]['states']);e=np.linspace(-1.5,5.5,1500);y=sum(w*.15/math.pi/((e+s[s[:,1].argmax(),0]-E)**2+.15**2) for E,w in s);b.plot(e,y,color=co,lw=1.2,label=sup(k)+f", sum {R[q]['total']:.1f}");b.fill_between(e,0,y,color=co,alpha=.12,lw=0)
b.set(xlim=(-1.5,5.5),xlabel='Energy above main $1^+$ state (MeV)',ylabel=r'$B$(GT) per MeV, calculated');b.set_ylim(0,41);b.legend(loc='upper right');b.set_title('(b) One strong state')
c=ax[2];qq=np.linspace(6.55,8.35,200);c.plot(qq,[BQ(x) for x in qq],color=INK,lw=1.2,zorder=5);sn=M26[49,51][0]/1e3
for lab,s,co,ls in (('2012','AME2026 (beta decay 2012)',BLU,'-'),('2019','beta decay 2019',ORA,'--'),('this work','mean of the two mass estimates',VIO,(0,(1,1.2)))):
    r=tin.loc[s];q=r.iloc[0]-sn;u=r.iloc[1];c.axvspan(q-u,q+u,color=co,alpha=.16,lw=0,zorder=0);c.axvline(q,color=co,lw=1,ls=ls,zorder=1);c.plot(q,BQ(q),'o' if lab!='this work' else 'D',color=co,mfc=co if lab!='this work' else 'white',ms=4.6,zorder=7)
c.axhspan(out['BSn']-out['uBSn'],out['BSn']+out['uBSn'],color=RED,alpha=.22,lw=0,zorder=2);c.axhline(out['BSn'],color=RED,lw=1.1,zorder=3);c.errorbar(out['QSn'],out['BSn'],xerr=out['uQSn'],fmt='s',color=RED,mfc='white',ms=4.8,elinewidth=1.1,capsize=2,zorder=8)
q12,q19,qm=(tin.loc[s].iloc[0]-sn for s in ('AME2026 (beta decay 2012)','beta decay 2019','mean of the two mass estimates'))
c.text(q12-.02,16.9,'2012',ha='right',va='top',color=BLU,fontsize=6.6);c.text(q19+.02,16.9,'2019',ha='left',va='top',color='#a65b05',fontsize=6.6);c.text(qm-.02,16.9,'this\nwork',ha='right',va='top',color=VIO,fontsize=6.6);c.text(6.6,out['BSn']-out['uBSn']-.25,'shell model',ha='left',va='top',color=RED,fontsize=6.6)
c.set(xlim=(6.55,8.35),ylim=(0,17.5),xlabel=r'$Q_{\rm EC}$ of $^{100}$Sn (MeV)',ylabel=r'$B$(GT) of $^{100}$Sn');c.set_title(r'(c) $^{100}$Sn');fig(f,'12')
# ---------------------------------------------------------------- Fig. S8: strength functions
last={n:T[(T.n==n)&T.inter.isin(MAIN)].sort_values('t').iloc[-1] for n in L};f,ax=plt.subplots(2,(len(L)+1)//2,figsize=(7.2,3.9),sharex=True,gridspec_kw=dict(wspace=.28,hspace=.24));ax=ax.ravel()
for i,n in enumerate(L):
    s=np.array(R[last[n].run]['states']);q=X.loc[n,'Q_EC (MeV)'];a=ax[i];a.vlines(s[:,0],0,Q2*s[:,1],color=BLU if last[n].inter=='KB3G' else ORA,lw=1.4);a.axvspan(q,14,color='#eceef0',lw=0,zorder=0);a.axvline(0,color=INK,lw=.7,ls=(0,(4,2)));a.set(xlim=(-1,13));a.set_ylim(0,max(.05,1.18*Q2*s[:,1].max()));a.set_title(f'({"abcdefgh"[i]}) '+sup(n),pad=3)
for a in ax[len(L):]:a.axis('off')
for a in [*ax[(len(L)+1)//2:],*ax[len(L)-(len(L)+1)//2:(len(L)+1)//2]]:a.tick_params(labelbottom=True);a.set_xlabel(r'$E-E_{\rm analog}$ (MeV)')
for a in ax[::(len(L)+1)//2]:a.set_ylabel(r'$q^2B$(GT)')
fig(f,'S8')
# ---------------------------------------------------------------- Fig. S9: truncation, interaction, uncertainties
f,ax=plt.subplots(1,5,figsize=(7.4,2.75),gridspec_kw=dict(wspace=.12,width_ratios=[1.05,1.05,1.25,.85,1.45]))
for a,n,l in zip(ax,('50Fe','54Ni','58Zn','62Ge'),'abcd'):
    r=F.loc[n];a.axhspan(r['mass and half-life']-r['u-'],r['mass and half-life']+r['u+'],color='#c9ced2',lw=0,zorder=0,label='mass, half-life');a.axhline(r['mass and half-life'],color=INK,lw=.9,zorder=1)
    for m,co,mk in (('KB3G',BLU,'s'),('GXPF1A',TEA,'^'),('JUN45',ORA,'D')):
        g=T[(T.n==n)&(T.inter==m)]
        if not len(g):continue
        a.errorbar(g.t.clip(upper=6 if m=='JUN45' else 9)+{'KB3G':0,'GXPF1A':.12 if n!='62Ge' else 0,'JUN45':0}[m],g.q,np.hypot(g.uQ,g.uq),fmt=mk+('-' if len(g)>1 else ''),color=co,mfc='white',ms=4.6,lw=1,elinewidth=1,capsize=1.8,zorder=5,label=m)
    t0,t1={'58Zn':(2,5),'62Ge':(6,7)}.get(n,(1,3));x=t1+1.15;box(a,x,r['mean'],r['u total'],RED,.32);a.plot([],[],color=RED,lw=5,alpha=.35,solid_capstyle='butt',label='mean, total error')
    a.set(xlim=(t0-.5,t1+1.7),ylim=(0,1.4));a.set_xticks([*range(t0,t1+1),x],[*map(str,range(t0,t1+1)),'mean']);a.set_title(f'({l}) '+sup(n));a.tick_params(axis='x',length=2)
    if a is not ax[0]:a.set_yticklabels([])
ax[0].set_ylabel(r'Effective $B$(GT)');ax[2].set_xlabel('Particles allowed above $f_{7/2}$ in the parent',x=.1);h=dict(zip(*ax[0].get_legend_handles_labels()[::-1]));h.update(zip(*ax[3].get_legend_handles_labels()[::-1]));ax[2].legend(h.values(),h.keys(),loc='upper right',labelspacing=.35,handlelength=1.5,fontsize=5.9,borderaxespad=.3)
b=ax[4];p=b.get_position();b.set_position([p.x0+.05,p.y0,p.width-.02,p.height]);lab=sorted({(q.A0,q.A1) for q in P.itertuples()});b.axhspan(out['ratSn']-out['uratSn'],out['ratSn']+out['uratSn'],color=RED,alpha=.16,lw=0);b.axhline(out['ratSn'],color=RED,lw=1);b.axhline(1.25,color=GRY,lw=1,ls=(0,(4,2)));b.text(3.45,1.243,'filled shells, 1.25',ha='right',va='top',fontsize=6.1,color='#50575c')
for st,mk,co,l in (('total B(GT)','D',RED,'total strength'),('B(GT) within 1.5 MeV of the main peak','o',VIO,'main group')):
    g=P[(P.t==2)&(P.strength==st)];b.plot([lab.index((q.A0,q.A1)) for q in g.itertuples()],g['ratio 100Sn / 98Cd'],mk,color=co,mfc='white',ms=4.8,label=l)
b.set_xticks(range(len(lab)),[f'{x:.2f}\n{y:.2f}' for x,y in lab],fontsize=6.3);b.set(ylim=(1.18,1.56),xlim=(-.5,3.5),xlabel='$A_0$ (upper), $A_1$ (lower) in MeV');b.legend(loc='upper left',labelspacing=.3);b.set_title('(e) '+sup('100Sn')+' / '+sup('98Cd'));fig(f,'S9')
