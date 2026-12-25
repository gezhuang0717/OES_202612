"""Tables and figures from the saved shell-model runs. Run: python3 "3 analyze and draw.py"   (a few seconds, KSHELL is not needed)
Reads ../results/runs/*.json (script 2), the half-lives and masses of ../../data/beta strength in half-lives.csv and the measured B(GT) of ../../data.
Writes ../results/*.csv, ../../results/numbers shell model.json (numbers for the text) and Figs. 12, S8 and S9 in ../../figures."""
import json,sys,math,re,pathlib
import numpy as np,pandas as pd
sys.dont_write_bytecode=True;H=pathlib.Path(__file__).resolve().parent.parent;N=H.parent;sys.path.insert(0,str(N/'code'))
from masses import rate
import matplotlib as mpl;mpl.use('Agg');import matplotlib.pyplot as plt
INK,RED,BLU,ORA,TEA,VIO,GRY='#20262b','#c1121f','#1f63b5','#e08a00','#1b8a77','#7b2d8b','#8b9298'
mpl.rcParams.update({'font.family':'DejaVu Sans','font.size':7.6,'axes.titlesize':8,'axes.titlelocation':'left','legend.frameon':False,'legend.fontsize':6.2,'xtick.direction':'in','ytick.direction':'in','xtick.top':True,'ytick.right':True,'xtick.labelsize':7,'ytick.labelsize':7,'axes.linewidth':.8,'savefig.bbox':'tight','savefig.pad_inches':.03,'pdf.fonttype':42,'mathtext.fontset':'dejavusans'})
Q2=.74**2                                                                  # quenching of the squared matrix element, Martinez-Pinedo et al. 1996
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
best={}                                                                    # largest space calculated for each nucleus
for k in sorted(R):
    n=k.split()[0]
    if n in X.index:best.setdefault(n,[]).append(k)
def eff(r,n):
    q=X.loc[n,'Q_EC (MeV)']*1e3;z=int(X.loc[n,'Z']);a=z+int(X.loc[n,'N']);f0=rate(q,z,a);return sum(b*rate(q-1e3*e,z,a) for e,b in r['states'] if q-1e3*e>50)/f0
T=[];W=[]
for n in sorted(best,key=lambda s:int(re.match(r'\d+',s)[0])):
    for k in best[n]:
        r=R[k];x=X.loc[n];v=eff(r,n);low=min((e for e,b in r['states'] if b>.02),default=np.nan);win=sum(b for e,b in r['states'] if 1e3*e<x['Q_EC (MeV)']*1e3)
        T.append((n,k,r['input']['inter'],*r['dims'],r['total'],win,low,v,Q2*v,x['effective B(GT)'],x['uB+'],x['uB-'],v and x['effective B(GT)']/v))
        for e,b in r['states']:W.append((k,e,b))
save('Tz=-1 effective strength.csv',T,['nucleus','run','interaction','dimension parent','dimension daughter','total B(GT)','B(GT) below Q_EC','lowest 1+ relative to the analog state (MeV)','effective B(GT), bare','effective B(GT), quenched','effective B(GT), mass and half-life','u+','u-','measured / bare'])
save('strength functions.csv',W,['run','energy relative to the parent (MeV)','B(GT)'])
T=pd.DataFrame(T,columns=['n','run','inter','d1','d2','total','win','low','bare','q','x','up','um','ratio']);last=T.groupby('n',sort=False).last()
for n,r in last.iterrows():out['sm'+n]=r.q;out['smq'+n]=r.ratio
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
q=last.q/last.x
if {'46Cr','50Fe','54Ni'}<=set(q.index):out['smdev']=100*max(abs(q[n]-1) for n in ('46Cr','50Fe','54Ni'))
if '62Ge' in q.index:out['smf62']=q['62Ge']
z=S[(S.nucleus=='100Sn')&(S.t==2)];out['smfrac']=100*float((z.iloc[:,7]/z['total B(GT)']).mean());out['sm98']=float(S[(S.nucleus=='98Cd')&(S.t==2)]['total B(GT)'].mean());out['smit']=min(r['iterations'] for k,r in R.items() if ' t2' in k or ' g2' in k or ' t3' in k)
out={k:float(v) for k,v in out.items()};(N/'results/numbers shell model.json').write_text(json.dumps(out,indent=1));print(json.dumps(out,indent=0))
# ---------------------------------------------------------------- Fig. 12
f,ax=plt.subplots(1,3,figsize=(7.2,2.8),gridspec_kw=dict(width_ratios=[1.15,1.1,1],wspace=.33));a=ax[0];x=np.arange(len(last))
a.errorbar(x,last.x,[last.um,last.up],fmt='o',color=INK,ms=4.8,elinewidth=.9,capsize=1.6,zorder=5,label='mass and half-life');open_=[n for n in last.index if n=='70Kr']
for n in open_:i=list(last.index).index(n);a.plot(i,last.x[n],'o',color=INK,mfc='white',ms=4.8,zorder=6)
for g,co,mk,lb in (('kb3g.snt',BLU,'s','KB3G'),('jun45.snt',ORA,'D','JUN45')):
    i=[j for j in range(len(last)) if last.inter.iloc[j]==g];a.plot(i,last.q.iloc[i],mk+'--',color=co,mfc='white',ms=5,lw=.9,label=lb+r', $q=0.74$')
a.set_xticks(x,[sup(n) for n in last.index],rotation=90);a.set(ylabel=r'Effective $B$(GT)',xlim=(-.6,len(last)-.4),ylim=(0,max(1.75,1.55*last.q.max())));a.legend(loc='upper right');a.set_title(r'(a) $T_z=-1$ nuclei');a.tick_params(axis='x',length=0)
b=ax[1];t0,t2=(S[(S.A0==.25)&(S.A1==.25)&(S.t==t)] for t in (0,2))
for k,g,co,mk in (('100Sn',2,RED,'-'),('98Cd',2,BLU,'-')):
    q=f'{k} A0 0.25 A1 0.25 t{g}'
    if q in R:
        s=np.array(R[q]['states']);e=np.linspace(-1,14,1500);y=sum(w*.15/math.pi/((e-E)**2+.15**2) for E,w in s);b.plot(e-s[s[:,1].argmax(),0],y,color=co,lw=1.2,label=sup(k)+f", sum {R[q]['total']:.1f}")
b.set(xlim=(-1.5,5.5),xlabel='Energy above the main $1^+$ state (MeV)',ylabel=r'$B$(GT) per MeV, calculated');b.set_ylim(0);b.legend(loc='upper right');b.set_title('(b) Strength in one group')
c=ax[2];rows=[('2012',tin.loc['AME2026 (beta decay 2012)'],INK,'o',INK),('2019',tin.loc['beta decay 2019'],GRY,'o',GRY),('this mass',tin.loc['mean of the two mass estimates'],VIO,'D','white')]
for i,(n,q,co,mk,fc) in enumerate(rows):c.errorbar(i,q['B(GT)'],[[q['u-']],[q['u+']]],fmt=mk,color=co,mfc=fc,ms=5,elinewidth=1,capsize=1.8)
if 'BSn' in out:c.errorbar(3,out['BSn'],out['uBSn'],fmt='s',color=RED,mfc='white',ms=5,elinewidth=1,capsize=1.8);c.axhspan(out['BSn']-out['uBSn'],out['BSn']+out['uBSn'],color='#f8dfe0',lw=0,zorder=0)
c.axhspan(5.2,7.,color='#fbe6cf',lw=0,zorder=0);c.text(3.42,7.12,'band: ab initio',ha='right',va='bottom',fontsize=6.3,color='#a65b05');c.set_xticks(range(4),['decay\n2012','decay\n2019','mass of\nthis work','ratio to\n'+sup('98Cd')],fontsize=5.9);c.set(xlim=(-.5,3.5),ylim=(0,14),ylabel=r'$B$(GT) of '+sup('100Sn'));c.set_title(r'(c) Four values for '+sup('100Sn'));c.tick_params(axis='x',length=0)
fig(f,'12')
# ---------------------------------------------------------------- Fig. S8: strength functions of all T_z = -1 nuclei; Fig. S9: convergence
L=list(last.index);f,ax=plt.subplots(2,(len(L)+1)//2,figsize=(7.2,3.9),sharex=True,gridspec_kw=dict(wspace=.28,hspace=.24));ax=ax.ravel()
for i,n in enumerate(L):
    s=np.array(R[last.run[n]]['states']);q=X.loc[n,'Q_EC (MeV)'];a=ax[i];a.vlines(s[:,0],0,Q2*s[:,1],color=BLU if last.inter[n]=='kb3g.snt' else ORA,lw=1.4);a.axvspan(q,14,color='#eceef0',lw=0,zorder=0);a.axvline(0,color=INK,lw=.7,ls=(0,(4,2)));a.set(xlim=(-1,13));a.set_ylim(0,max(.05,1.18*Q2*s[:,1].max()));a.set_title(f'({"abcdefgh"[i]}) '+sup(n),pad=3)
for a in ax[len(L):]:a.axis('off')
for a in ax[(len(L)+1)//2:]:a.set_xlabel('$E-E_{\\rm analog}$ (MeV)')
for a in ax[len(L)-(len(L)+1)//2:(len(L)+1)//2]:a.tick_params(labelbottom=True);a.set_xlabel('$E-E_{\\rm analog}$ (MeV)')
for a in ax[::(len(L)+1)//2]:a.set_ylabel(r'$q^2B$(GT)')
fig(f,'S8')
f,ax=plt.subplots(1,2,figsize=(7.2,2.7),gridspec_kw=dict(wspace=.26));a=ax[0]
for n,co,mk in (('50Fe',BLU,'o'),('54Ni',TEA,'s'),('58Zn',VIO,'^')):
    g=T[T.n==n];t=[int(k[-1]) for k in g.run]
    if len(g):a.plot(t,g.q,mk+'-',color=co,mfc='white',ms=5,lw=1,label=sup(n)+', calculated');a.errorbar(4.5+.12*'os^'.index(mk),g.x.iloc[0],g.up.iloc[0],fmt=mk,color=co,ms=4.6,elinewidth=.8)
a.set(xlim=(.6,4.95),ylim=(0,1.3),xlabel='Particles allowed above $f_{7/2}$ in the parent',ylabel=r'Effective $B$(GT), $q=0.74$');a.set_xticks([1,2,3,4]);a.legend(loc='upper right');a.set_title('(a) Truncation (filled: mass and half-life)')
b=ax[1];g=P[P.strength=='total B(GT)'];lab=sorted({(p.A0,p.A1) for p in g.itertuples()})
for t,co,mk,dx in ((0,GRY,'o',-.08),(2,RED,'D',.08)):
    q=g[g.t==t];b.plot([lab.index((p.A0,p.A1))+dx for p in q.itertuples()],q['ratio 100Sn / 98Cd'],mk,color=co,mfc='white',ms=5,label=f'up to {t} particles above $g_{{9/2}}$')
b.set_xticks(range(len(lab)),[f'{x:.2f}\n{y:.2f}' for x,y in lab]);b.set(ylim=(1.1,1.45),xlim=(-.5,len(lab)-.5),xlabel='$A_0$ (upper) and $A_1$ (lower) in MeV',ylabel=r'$B$('+sup('100Sn')+r')/$B$('+sup('98Cd')+')');b.legend(loc='upper right');b.set_title('(b) Dependence on the interaction');fig(f,'S9')
