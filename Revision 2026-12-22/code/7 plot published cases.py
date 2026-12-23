"""Published physics cases recomputed with AME2026: Figs. S17-S20, S25 and S26, shared by the English and Chinese paper.
S17 shell gaps, S18 proton-neutron double differences, S19 onset of deformation, S20 pairing and shape changes,
S25 deformation and p-n interaction against the four models, S26 model errors of all cases as a heat map.
Run:  python "7 plot published cases.py"        all six
      python "7 plot published cases.py" S18    one figure
Inputs: LD2026/input/mass_1.mas26 and .mas20, ../inputs/model_masses.csv (made by script 6).
Output: ../figures/S17.pdf ... and ../data for published cases/S17.csv ... (every plotted point).
To change a figure edit its function; chains and ranges are the lists at the top of each function."""
import runpy,sys
from pathlib import Path
import numpy as np,pandas as pd,matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
H=Path(__file__).resolve().parent;sys.path.insert(0,str(H))
from restyle import paren,closed;import guides
P=runpy.run_path(str(H/'2 plot 3D examples.py'))
M26,M20,EL,INK,value,MOD,MODEL,DEP=(P[k] for k in ('M26','M20','EL','INK','value','MOD','MODEL','DEP'))
FIG=H.parent/'figures';DAT=H.parent/'data for published cases';DAT.mkdir(exist_ok=True)
TAB={'AME2026':M26,'AME2020':M20,**{k:MOD[k] for k in MODEL}}
OLD,ST='#6f757a',{k:dict(color=c,ls=l) for k,(c,l,_) in MODEL.items()}
mpl.rcParams['axes.titlesize']=8
def linear(m,k,Z,N):
    x=[(w,m.get((Z+a,N+b))) for (a,b),w in k.items()]
    if any(v is None or v[2] for _,v in x):return np.nan,np.nan
    return sum(w*v[0] for w,v in x),sum((w*v[1])**2 for w,v in x)**.5
KER={'oo':{(0,0):-1,(0,-1):1,(-1,0):1,(-1,-1):-1},'S2n':{(0,-2):1,(0,0):-1}}
def val(m,f,Z,N):
    if f in KER:
        v,u=linear(m,KER[f],Z,N);return (v+2*8071.31806 if f=='S2n' else v),u
    return value(m,f,Z,N)[:2]
class Rec(list):
    def get(s,panel,f,pts,t):
        o=np.array([val(TAB[t],f,Z,N) for Z,N in pts],float).reshape(-1,2)
        s.extend((panel,f,t,Z,N,*r) for (Z,N),r in zip(pts,o) if r[0]==r[0]);return o[:,0],o[:,1]
    def save(s,n):pd.DataFrame(s,columns='panel filter table Z N value_keV sigma_diag_keV'.split()).to_csv(DAT/f'{n}.csv',index=False,float_format='%.4f')
def full(ax,R,p,f,pts,x,models=True):
    """AME2026 filled, AME2020 open, four models as lines (drawn only next to measured positions)."""
    v,u=R.get(p,f,pts,'AME2026');ok=np.isfinite(v)
    if models:
        for k in ST:
            w,_=R.get(p,f,pts,k);w=np.where(ok,w,np.nan);ax.plot(x,w,lw=1,**ST[k],zorder=1)
    o,e=R.get(p,f,pts,'AME2020');ax.errorbar(x,o,e,color=OLD,ls='',marker='s',mfc='none',ms=4.6,mew=.7,elinewidth=.6,zorder=2)
    ax.errorbar(x,v,u,color='black',ls='-',lw=1.2,marker='o',ms=2.8,elinewidth=.8,capsize=1.2,zorder=3);return v
def tidy(ax,n=6):
    closed(ax);ax.xaxis.set_major_locator(mpl.ticker.MaxNLocator(n,integer=True));ax.yaxis.set_major_locator(mpl.ticker.MaxNLocator(5));ax.tick_params(labelsize=7);ax.margins(x=.05,y=.09)
def key(fig,y,extra=()):
    L=mpl.lines.Line2D;h=[L([],[],color='black',marker='o',ms=2.8,lw=1.2,label='AME2026'),L([],[],color=OLD,marker='s',mfc='none',ls='',ms=4.6,mew=.7,label='AME2020')]+[L([],[],lw=1,label=k,**s) for k,s in ST.items()]
    fig.legend(handles=h+list(extra),loc='upper center',bbox_to_anchor=(.5,y),ncol=7,frameon=False,fontsize=7.5)
def letter(ax,t):ax.text(0,1.03,f'({t})',transform=ax.transAxes,size=8,ha='left',va='bottom')
CH=[('#0072B2','o'),('#E69F00','s'),('#009E73','^'),('#D55E00','D'),('#CC79A7','v'),('#000000','P'),('#56B4E9','X')]
def chains(ax,R,p,f,Zs,Ns,odd=None,lab=True):
    """One line per element, AME2026 only; names in the legend."""
    for (c,k),Z in zip(CH,Zs):
        n=[N for N in Ns if odd is None or N%2==odd];v,u=R.get(p,f,[(Z,N) for N in n],'AME2026')
        ax.errorbar(n,v,u,color=c,marker=k,ms=3,lw=.9,elinewidth=.7,label=EL[Z] if lab else None)
def done(fig,R,n,check):
    guides.labels(fig);R.save(n.split('_')[0]);fig.savefig(FIG/f'{n}.pdf')
    if check:check(fig,n)
    plt.close(fig)
def S17(check):
    R=Rec();fig,a=plt.subplots(3,3,figsize=(7.2,6.2));fig.subplots_adjust(.075,.065,.99,.925,.24,.42)
    C=[(20,10,24),(28,16,31),(32,18,29),(34,20,29),(40,24,39),(50,30,50),(82,48,71),(126,78,91),(152,94,106)]
    for ax,(N,lo,hi),t in zip(a.flat,C,'abcdefghi'):
        z=np.arange(lo,hi+1);full(ax,R,t,'gap',[(Z,N) for Z in z],z);tidy(ax);ax.set_title(f'$N={N}$',loc='right',pad=2);letter(ax,t)
        guides.draw(ax,'Z',lo-.4,hi+.4,N)
    for ax in a[2]:ax.set_xlabel('$Z$',labelpad=1)
    for ax in a[:,0]:ax.set_ylabel(r'$\delta_{2n}$ (keV)',labelpad=2)
    key(fig,.995);done(fig,R,'S17',check)
def S18(check):
    R=Rec();fig,a=plt.subplots(2,2,figsize=(7.2,5));fig.subplots_adjust(.08,.085,.99,.915,.2,.36)
    ax=a[0,0]
    for z,f in ((np.arange(20,41,2),'Vpn'),(np.arange(21,40,2),'oo')):full(ax,R,'a',f,[(Z,Z) for Z in z],2*z)
    ax.text(64,560,'even–even',ha='center',fontsize=7.5);ax.text(70,3450,'odd–odd, one step',ha='center',fontsize=7.5);ax.set_ylim(350,4000)
    ax=a[0,1];z=np.arange(20,41)
    for q,mk,nm in ((0,'o','even–even'),(1,'D','odd–odd')):
        s=z[z%2==q];v,u=R.get('b','Vpn',[(Z,Z) for Z in s],'AME2026');ax.errorbar(2*s,v,u,color=INK if q==0 else '#D55E00',marker=mk,ms=3,lw=.9,elinewidth=.7,label=nm)
    ax.legend(frameon=False,fontsize=7.5)
    for ax in a[0]:ax.set_xlabel('$A$ at $N=Z$',labelpad=1);guides.line(ax,56,'C','N=Z=28')
    for ax,p,Zs,Ns,g in ((a[1,0],'c',(48,49,50,51,52,54),range(76,90),82),(a[1,1],'d',(80,81,82,83,84,86),range(120,134),126)):
        chains(ax,R,p,'Vpn',Zs,Ns);guides.draw(ax,'N',Ns[0],Ns[-1],(Zs[0],Zs[-1]));ax.set_xlabel('$N$',labelpad=1);ax.legend(frameon=False,fontsize=7,ncol=1,loc='upper left',handlelength=1.4,labelspacing=.25)
    a[1,0].set_xlim(72.5,89.8);a[1,1].set_xlim(116.5,133.8)
    for x,t in zip(a.flat,'abcd'):tidy_x=x.get_xlim();tidy(x);letter(x,t);x.set_xlim(tidy_x)
    for x in a[:,0]:x.set_ylabel(r'$\delta V_{pn}$ (keV)',labelpad=2)
    key(fig,.995);done(fig,R,'S18',check)
def S19(check):
    R=Rec();fig,a=plt.subplots(3,2,figsize=(7.2,6.4),sharex='col');fig.subplots_adjust(.085,.065,.985,.965,.2,.12)
    for j,(Zs,Ns,g) in enumerate((((36,37,38,40,42,44),range(54,67),60),((54,56,58,60,62,64,66),range(84,99),90))):
        for i,f in enumerate(('S2n','gap','D3')):
            ax=a[i,j];p='abcdef'[2*i+j];chains(ax,R,p,f,Zs,Ns);guides.draw(ax,'N',Ns[0],Ns[-1],(Zs[0],Zs[-1]));tidy(ax,7);letter(ax,p)
            if f=='gap':ax.axhline(0,c='#9fb0ba',lw=.5,zorder=0)
        a[0,j].legend(frameon=False,fontsize=7,ncol=4,loc='upper right',handlelength=1.4,columnspacing=1,labelspacing=.25);lo,hi=a[0,j].get_ylim();a[0,j].set_ylim(lo,hi+.2*(hi-lo));a[2,j].set_xlabel('$N$',labelpad=1)
    for x,l in zip(a[:,0],(r'$S_{2n}$ (keV)',r'$\delta_{2n}$ (keV)',r'$\Delta^{(3)}_n$ (keV)')):x.set_ylabel(l,labelpad=2)
    done(fig,R,'S19',check)
def S20(check):
    R=Rec();fig,a=plt.subplots(3,3,figsize=(7.2,6.2));fig.subplots_adjust(.08,.065,.99,.925,.24,.42)
    C=[(60,90,100),(62,90,102),(64,90,104),(47,48,60),(49,48,60),(50,49,60),(78,96,114),(80,96,114),(82,96,114)]
    for ax,(Z,lo,hi),t in zip(a.flat,C,'abcdefghi'):
        n=np.arange(lo,hi+1);full(ax,R,t,'D3',[(Z,N) for N in n],n);guides.draw(ax,'N',lo,hi,Z);tidy(ax);ax.set_title(f'{EL[Z]} ($Z={Z}$)',loc='right',pad=2);letter(ax,t)
    for ax in a[2]:ax.set_xlabel('$N$',labelpad=1)
    for ax in a[:,0]:ax.set_ylabel(r'$\Delta^{(3)}_n$ (keV)',labelpad=2)
    key(fig,.995);done(fig,R,'S20',check)
def S25(check):
    R=Rec();fig,a=plt.subplots(4,4,figsize=(7.2,7.6));fig.subplots_adjust(.08,.05,.99,.94,.33,.42)
    C=[('gap',Z,54,65,60) for Z in (36,38,40,42)]+[('gap',Z,84,97,90) for Z in (56,60,62,64)]+[('Vpn',Z,76,90,82) for Z in (50,51,52,54)]+[('Vpn',Z,120,133,126) for Z in (81,82,83,84)]
    for ax,(f,Z,lo,hi,g),t in zip(a.flat,C,'abcdefghijklmnop'):
        n=np.arange(lo,hi+1);full(ax,R,t,f,[(Z,N) for N in n],n);tidy(ax,4);guides.draw(ax,'N',lo,hi,Z);ax.set_title(f'{EL[Z]} ($Z={Z}$)',loc='right',pad=2);letter(ax,t)
        if f=='gap':ax.axhline(0,c='#b5babd',lw=.5,zorder=0)
    for ax in a[3]:ax.set_xlabel('$N$',labelpad=1)
    for ax,l in zip(a[:,0],(r'$\delta_{2n}$ (keV)',)*2+(r'$\delta V_{pn}$ (keV)',)*2):ax.set_ylabel(l,labelpad=2)
    key(fig,.995);done(fig,R,'S25',check)
def S26(check,style='pm'):
    """Heat map: rows are cases (filter, Z, N), columns the measured value and model minus AME2026.
    style 'pm' writes 1093.2 ± 4.1 (S26.pdf), 'paren' writes 1093.2(41) (S26_parentheses.pdf)."""
    C=[('gap',12,20),('gap',18,28),('gap',20,32),('gap',20,34),('gap',28,40),('gap',32,50),('gap',48,82),('gap',50,82),('gap',82,126),('gap',100,152),('gap',102,152),
       ('gap',36,59),('gap',40,59),('gap',62,89),('oo',33,33),('oo',37,37),('oo',39,39),('Vpn',36,36),('Vpn',50,82),('Vpn',82,126),('Vpn',84,128),('D3',62,97),('D3',50,51),('D3',80,103),('D3',50,82)]
    R=Rec();nm={'gap':r'$\delta_{2n}$','oo':r'$\delta V_{pn}^{\rm oo}$','Vpn':r'$\delta V_{pn}$','D3':r'$\Delta^{(3)}_n$'};K=list(MODEL)
    E=np.array([R.get('a',f,[(Z,N)],'AME2026') for f,Z,N in C])[:,:,0]   # value and uncertainty
    M=np.array([[R.get('a',f,[(Z,N)],k)[0][0] for k in K] for f,Z,N in C])-E[:,:1]
    fig=plt.figure(figsize=(7.2,6.8));ax=fig.add_axes([.34,.105,.40,.84]);n=mpl.colors.AsinhNorm(200,vmin=-2000,vmax=2000);cm=P['DIV'];ax.imshow(M,cmap=cm,norm=n,aspect='auto')
    for i in range(len(C)):
        for j in range(4):
            c=cm(n(M[i,j]));ax.text(j,i,f'{M[i,j]:+.0f}'.replace('-','\u2212'),ha='center',va='center',fontsize=7.5,color='white' if np.dot(c[:3],[.299,.587,.114])<.5 else 'black')
        f,Z,N=C[i];ax.text(-2.48,i,nm[f],ha='right',va='center',fontsize=7.5);ax.text(-2.38,i,f'$^{{{Z+N}}}${EL[Z]}',ha='left',va='center',fontsize=7.5);ax.text(-.6,i,(f'{E[i,0]:.1f} ± {E[i,1]:.1f}' if style=='pm' else paren(f'{E[i,0]:.1f}',f'{E[i,1]:.1f}')).replace('-','\u2212'),ha='right',va='center',fontsize=7.5)
    ax.text(-.6,-.75,'AME2026',ha='right',va='bottom',fontsize=7.5);ax.set_xticks(range(4),K);ax.xaxis.tick_top();ax.set_yticks([]);ax.tick_params(length=0);ax.spines[:].set_visible(False)
    for i in (10.5,13.5,20.5):ax.axhline(i,color='white',lw=4)
    ax.set_xticks(np.arange(-.5,4),minor=True);ax.set_yticks(np.arange(-.5,len(C)),minor=True);ax.grid(which='minor',color='white',lw=1);ax.tick_params(which='minor',length=0)
    b=fig.add_axes([.785,.105,.20,.84],sharey=ax);rm=np.abs(M);y=np.arange(len(C))                     # size of the errors relative to the measured value
    for j,k in enumerate(K):b.plot(rm[:,j],y,ls='',marker=MODEL[k][2],color=MODEL[k][0],ms=4.4,mew=0,label=k,zorder=3,clip_on=False)
    b.set_xscale('log');b.set_xlim(.4,6000);b.set_xticks([1,10,100,1000],['1','10','100','1000']);b.xaxis.set_minor_locator(mpl.ticker.LogLocator(subs=range(2,10)));b.xaxis.set_minor_formatter(mpl.ticker.NullFormatter())
    assert rm.min()>.5 and rm.max()<6000
    for i in y:b.axhline(i,color='#d5dadd',lw=.5,zorder=0)
    b.axvline(100,color='#6f757a',lw=.8,ls='--',zorder=1);b.set_ylim(len(C)-.5,-.5);b.tick_params(left=False,labelleft=False);closed(b);b.tick_params(which='both',left=False,right=False);b.set_xlabel('|model $-$ exp.| (keV)',labelpad=1);b.legend(loc='lower center',bbox_to_anchor=(.45,1.0),ncol=2,fontsize=7,frameon=False,handletextpad=.1,columnspacing=.6)
    fig.text(.08,.962,'(a)',size=9);fig.text(.745,.962,'(b)',size=9);cb=fig.colorbar(mpl.cm.ScalarMappable(norm=n,cmap=cm),cax=fig.add_axes([.34,.062,.40,.012]),orientation='horizontal',extend='both');cb.set_ticks([-2000,-500,-100,0,100,500,2000]);cb.ax.xaxis.set_major_formatter(mpl.ticker.StrMethodFormatter('{x:g}'));cb.ax.minorticks_off();cb.ax.tick_params(labelsize=7,length=2,pad=1.5);cb.outline.set_linewidth(.5);cb.set_label('model $-$ exp. (keV)',labelpad=1);done(fig,R,'S26' if style=='pm' else 'S26_parentheses',check)
    if style=='pm':S26(check,'paren')
def main(names=(),check=None):
    for n,f in (('S17',S17),('S18',S18),('S19',S19),('S20',S20),('S25',S25),('S26',S26)):
        if not names or n in names:f(check)
if __name__=='__main__':main(sys.argv[1:])
