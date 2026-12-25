"""All figures. Run: python "2 draw figures.py"         every figure
              python "2 draw figures.py" 3 S2     only these
Reads the tables in ../data (made by scripts 1, 1b and 1c) and writes ../figures/Fig 1.pdf ... Fig S6.pdf with a PNG preview of each.
Rule for all figures: a filled symbol is a measured value; an open symbol contains a predicted, extrapolated or mirror-derived mass or is a model.
Colors, markers and sizes are set in the block STYLE. Titles, labels and ranges stand in the function of each figure."""
import json,sys
from masses import *
import matplotlib as mpl;mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap,AsinhNorm,LogNorm
from matplotlib.patches import Rectangle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
# STYLE
INK='#1d252b';RED,BLU,TEA,ORA,VIO,GRY='#b2182b','#2166ac','#1b8a7a','#e08214','#762a83','#7f878d'
MOD={'WS4':('#0072B2',(0,(4,1.5)),'^'),'HFB-27':('#D55E00',(0,(1,1.2)),'v'),'FRDM-2012':('#009E73','-.','D'),'BSkG4':('#CC79A7',(0,(6,1.5,1,1.5)),'P'),'HFB-D1M':('#8c6d31',(0,(3,1,1,1,1,1)),'s'),'KTUY05':('#5e4fa2',(0,(7,2)),'<')}
DIV=LinearSegmentedColormap.from_list('div',list(zip((0,.17,.35,.475,.5,.525,.65,.83,1),['#123b78','#1976b5','#70b8db','#b4d9ea','#f7eba8','#fbcf9d','#f29a5c','#d8492a','#8c1535'])))
mpl.rcParams.update({'font.size':7.5,'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','axes.labelcolor':INK,'text.color':INK,'xtick.color':INK,'ytick.color':INK,'axes.edgecolor':INK,'axes.linewidth':.7,
 'axes.labelsize':8,'axes.titlesize':8,'axes.titlelocation':'left','legend.fontsize':6.8,'legend.frameon':True,'legend.facecolor':'white','legend.edgecolor':'none','legend.framealpha':1,'legend.borderpad':.25,'legend.borderaxespad':.35,'xtick.direction':'in','ytick.direction':'in','xtick.top':True,'ytick.right':True,'xtick.labelsize':7,'ytick.labelsize':7,'pdf.fonttype':42,'errorbar.capsize':1.6,'lines.linewidth':1.0,'lines.markersize':4})
F=P/'figures';rd=lambda n:pd.read_csv(P/'data'/n,encoding='utf-8-sig');K=json.loads((P/'results/numbers.json').read_text(encoding='utf8'));K.update(json.loads((P/'results/numbers beta.json').read_text(encoding='utf8')));K.update(json.loads((P/'results/numbers decay.json').read_text(encoding='utf8')))
def save(fig,n):
    fig.savefig(F/f'Fig {n}.pdf',bbox_inches='tight',pad_inches=.03,metadata={'CreationDate':None});fig.savefig(F/f'Fig {n}.png',dpi=190,bbox_inches='tight',pad_inches=.03);plt.close(fig);print('Fig',n)
def sup(z,a):return rf'$^{{{a}}}${EL[z]}'
def shell(ax,xs,color='#4d545a'):
    for x in xs:ax.axvline(x,ls=(0,(4,2.2)),lw=.7,color=color,zorder=.4)
def ame(ax,x,y,u,c=INK,m='o',lab=None,open_=False,**k):
    return ax.errorbar(x,y,u,fmt=m,color=c,mfc='white' if open_ else c,mec=c,lw=0,elinewidth=.8,ms=k.pop('ms',4),label=lab,zorder=k.pop('zorder',5),**k)
def note(ax,x,y,s,dx=0,dy=5,c=INK,ha='center',size=6.6,**k):ax.annotate(s,(x,y),xytext=(dx,dy),textcoords='offset points',ha=ha,va='center',fontsize=size,color=c,zorder=9,**k)
def walls(ax,chains,zlim,xlim=(22,54),base=None,alpha=.9,kmax=8,xt=(28,40,50),zt=None,title='',view=(24,-62),box=(1.25,1,.85),zoom=1.08,tx=.02):
    """chains: list of (N-Z, x values, z values, color). The viewer looks from the side of large N-Z, so the chain with the smallest N-Z is drawn first."""
    ax.computed_zorder=False;lo,hi=zlim;b0=lo if base is None else base
    for i,(k,x,y,co) in enumerate(sorted(chains,key=lambda q:q[0])):
        x=np.asarray(x,float);y=np.clip(np.asarray(y,float),lo,hi);z=10+3*i
        if base is not None:ax.plot([x[0],x[-1]],[k,k],[b0,b0],color=GRY,lw=.5,zorder=z)
        ax.add_collection3d(Poly3DCollection([[(x[0],k,b0),*zip(x,[k]*len(x),y),(x[-1],k,b0)]],fc=mpl.colors.to_rgb(co)+(alpha,),ec='none',zorder=z+1));ax.plot(x,[k]*len(x),y,color=tuple(.72*v for v in mpl.colors.to_rgb(co)),lw=1.15,zorder=z+2)
    ax.set(xlim=xlim,ylim=(kmax+.6,-.6),zlim=zlim);ax.set_yticks(range(0,kmax+1,2));ax.set_xticks(xt)
    if zt is not None:ax.set_zticks(zt)
    ax.set_xlabel('$Z$',labelpad=-9);ax.set_ylabel('$N-Z$',labelpad=-9);ax.tick_params(pad=-3.5,labelsize=6.3);ax.view_init(*view);ax.set_box_aspect(box,zoom=zoom);ax.set_title(title,y=1.0,x=tx)
    for w in (ax.xaxis,ax.yaxis,ax.zaxis):w.pane.set_facecolor((.965,.97,.975,1));w._axinfo['grid'].update(color='#c9ced2',linewidth=.4)
LITE=['#e2707c','#f3b75f','#62b9aa','#6da3d6','#ad86bd']            # fill colors of the walls, N-Z = 0 to 8
def f1():
    fig=plt.figure(figsize=(7.2,5.3));gs=fig.add_gridspec(2,1,height_ratios=[2.15,1.5],hspace=.24);g=gs[0].subgridspec(2,4,wspace=.09,hspace=.32)
    A=[(r'(a) $\delta_{2n}$',d2n(0,0)),(r'(b) $\delta_{2p}$',d2p(0,0)),(r'(c) $\delta_{\alpha}$',da(0,0)),(r'(d) $R_\alpha$',rem(0,0)),(r'(e) $\delta V_{pn}$',dV(0,0)),(r'(f) $W$',W(0)),(r'(g) $\Lambda_T$',rung(1,1)),(r'(h) $d$',dterm(1))]
    for i,(t,k) in enumerate(A):
        ax=fig.add_subplot(g[i//4,i%4]);off=1 if i>5 else 0;ax.plot([-6,6],[-6,6],color=RED,lw=.9,ls=(0,(3,2)),zorder=1)
        for (z,n),w in k.items():
            z-=off;n-=off;ax.add_patch(Rectangle((n-.5,z-.5),1,1,fc=DIV(.5+.5*np.sign(w)*(abs(w)/2)**.5),ec=INK,lw=.6,zorder=2));s=('−' if w<0 else '')+{1:'1',2:'2',.5:'½',.25:'¼',.125:'⅛',.375:'⅜'}[abs(w)];ax.text(n,z,s,ha='center',va='center',fontsize=5.8 if w>0 or w<-.9 else 4.7,color='white' if abs(w)>.9 else INK,zorder=3)
        ax.set(xlim=(-5.6,5.6),ylim=(-5.1,4.1),aspect='equal');ax.set_title(t,pad=2.5);ax.set_xticks([-4,-2,0,2,4]);ax.set_yticks([-4,-2,0,2,4]);ax.tick_params(length=2,labelsize=6)
        if i%4:ax.set_yticklabels([])
        else:ax.set_ylabel(r'$Z-Z_0$',fontsize=7,labelpad=0)
        if i>3:ax.set_xlabel(r'$N-N_0$',fontsize=7,labelpad=1)
        else:ax.set_xticklabels([])
    ax=fig.add_subplot(gs[1]);z0=n0=40;S=lambda f:{(z,n):(f(z,n),0) for z in range(30,52) for n in range(30,52)}
    H=[(r'$W\,|N-Z|$',S(lambda z,n:abs(n-z))),(r'$d\,\delta_{NZ}\,\pi_{pn}$',S(lambda z,n:float(n==z and z%2))),('neutron gap\nat $N_0$',S(lambda z,n:max(0,n-n0)/2)),('proton gap\nat $Z_0$',S(lambda z,n:max(0,z-z0)/2)),(r'symmetry $T_z^2$',S(lambda z,n:((n-z)/2)**2)),('pairing\n(odd $N$ or $Z$)',S(lambda z,n:n%2+z%2)),('liquid drop,\nsmooth (MeV)',{k:(-(23.730*-1*sum(k)**(2/3)-.7403*k[0]*(k[0]-1)/sum(k)**(1/3)+1.408*k[0]**2/sum(k)+9.571*sum(k)**(1/3)),0) for k in S(lambda z,n:0)})]
    Rw=[(r'$\delta_{2n}$',d2n(40,40)),(r'$\delta_{2p}$',d2p(40,40)),(r'$\delta_{\alpha}$',da(40,40)),(r'$R_\alpha$',rem(40,40)),(r'$\delta V_{pn}$',dV(40,40)),(r'$W$',W(40)),(r'$\Lambda_T$',rung(41,41)),(r'$d$',dterm(41))]
    T=np.array([[value(k,t)[0] for _,k in Rw] for _,t in H])
    for i in range(len(H)):
        for j in range(len(Rw)):
            w=0. if abs(T[i,j])<5e-10 else T[i,j];ax.add_patch(Rectangle((j,-i-1),1,1,fc='#f1f2f3' if w==0 else DIV(.5+.5*np.sign(w)*min(1,(abs(w)/8)**.45)),ec='white',lw=1.2));s='0' if w==0 else (f'{w:.2f}' if i==6 else f'{w:g}');ax.text(j+.5,-i-.5,s.replace('-','−'),ha='center',va='center',fontsize=7,color='white' if abs(w)>3 else INK,fontweight='bold' if w==0 else None)
    ax.set(xlim=(0,len(Rw)),ylim=(-len(H),0));ax.set_xticks(np.arange(len(Rw))+.5,[r for r,_ in Rw],fontsize=8);ax.set_yticks(-np.arange(len(H))-.5,[h for h,_ in H],fontsize=6.6);ax.tick_params(length=0,top=False,right=False);ax.set_title('(i) Response of each filter to one unit of each term at $N=Z$',pad=3)
    return fig
def f2():
    g=rd('gaps along N=Z.csv');fig,ax=plt.subplots(1,2,figsize=(7.2,2.75),gridspec_kw=dict(width_ratios=[1.55,1],wspace=.2));a=ax[0];s=g[g.A>=20]
    x=np.linspace(20,104,200);a.fill_between([78.4,104],-6,14,color='#eceef0',zorder=0,lw=0);a.plot(x,4*47/x,color=BLU,lw=1.1,ls=(0,(6,2)),label=r'$4W$, $W=47/A$ MeV',zorder=2);a.axhline(0,color=GRY,lw=.6)
    for c,u,co,m,l,d in (('d2n','u_d2n',BLU,'o',r'$\delta_{2n}$',-.35),('d2p','u_d2p',TEA,'s',r'$\delta_{2p}$',.35)):a.plot(s.A+d,s[c]/1e3,color=co,lw=.7,zorder=3);ame(a,s.A+d,s[c]/1e3,s[u]/1e3,co,m,l,ms=3.8)
    a.plot(s.A,s['d_alpha']/1e3,color=RED,lw=.8,zorder=3);ame(a,s.A,s['d_alpha']/1e3,s['u_d_alpha']/1e3,RED,'D',r'$\delta_{\alpha}$',ms=4)
    shell(a,(28,40,56,100));a.set(xlim=(18,106),ylim=(-5.2,13.8),xlabel='Mass number $A$ ($N=Z$)',ylabel='Gap (MeV)');a.set_title('(a) Three gaps at $N=Z$');a.legend(ncol=2,loc='upper right',bbox_to_anchor=(.955,1.0),columnspacing=1.1,handlelength=2.3,frameon=True,facecolor='white',edgecolor='none',framealpha=.95)
    for z,A,dx,dy in ((14,28,-9,7),(20,40,9,7),(28,56,-13,-5),(40,80,0,9),(50,100,-14,0)):y=float(s.d_alpha[s.A==A].iloc[0])/1e3;note(a,A,y,sup(z,A),dx,dy,RED)
    a.text(79.4,-3.6,'no value yet for\n'+r'$\delta_{2n}$ and $\delta_{2p}$',ha='left',va='center',fontsize=6.4,color='#50575c',linespacing=1.3)
    b=ax[1];Q=[(z,2*z) for z in (20,24,28,30,32,34,36)];X=np.arange(len(Q))
    for i,(z,A) in enumerate(Q):
        n,p,q=(value(f(z,z))[0]/1e3 for f in (d2n,d2p,da));b.bar(i-.2,n,.36,color=BLU,ec=INK,lw=.4,label=r'$\delta_{2n}$' if i==0 else None);b.bar(i-.2,p,.36,bottom=n,color=TEA,ec=INK,lw=.4,label=r'$\delta_{2p}$' if i==0 else None)
        b.bar(i+.2,n+p-q,.36,color='#f3c69a',ec=INK,lw=.4,hatch='////',label=r'$4(\delta V_{pn}+\delta V_{pn}^{\prime})$' if i==0 else None);b.annotate(f'{q:.1f}'.replace('-','−'),(i,max(n+p,n+p-q)),xytext=(0,5),textcoords='offset points',ha='center',fontsize=6.6,color=RED,fontweight='bold')
    b.set_xticks(X,[sup(z,A) for z,A in Q]);b.set(ylim=(0,25),ylabel='Energy (MeV)');b.set_title(r'(b) $\delta_\alpha=\delta_{2n}+\delta_{2p}-4(\delta V_{pn}+\delta V_{pn}^{\prime})$');b.legend(loc='upper right',ncol=3,columnspacing=.9,handlelength=1.4);b.tick_params(axis='x',length=0)
    return fig
def f3():
    m=rd('alpha gap map.csv');m=m[(m.N<=70)&(m.Z<=56)];nr=AsinhNorm(linear_width=.7,vmin=-9.5,vmax=9.5)
    fig=plt.figure(figsize=(7.2,6.1));gs=fig.add_gridspec(2,2,height_ratios=[1.12,1],width_ratios=[1.35,1],hspace=.27,wspace=.30);a=fig.add_subplot(gs[0,0])
    for r in m.itertuples():a.add_patch(Rectangle((r.N-1,r.Z-1),2,2,fc=DIV(nr(r.d_alpha/1e3)),ec='white',lw=.3))
    a.plot([7,57],[7,57],color=INK,lw=.8,ls=(0,(3,2)))
    for v in (8,14,20,28,50):
        q=m[m.Z==v];a.plot([q.N.min()-1.6,q.N.max()+1.6],[v,v],color=INK,lw=.5,ls=(0,(4,2.2)),zorder=3);q=m[m.N==v];a.plot([v,v],[q.Z.min()-1.6,q.Z.max()+1.6],color=INK,lw=.5,ls=(0,(4,2.2)),zorder=3)
    for z,n,c in ((8,8,INK),(14,14,INK),(20,20,INK),(20,28,INK),(28,28,INK),(50,50,INK),(40,40,VIO)):a.add_patch(Rectangle((n-1,z-1),2,2,fill=False,ec=c,lw=1.5,zorder=6))
    for z,n,A,dx,dy in ((28,28,56,-14,8),(40,40,80,-15,7),(50,50,100,-15,7),(20,28,48,14,-10),(20,20,40,-14,7)):a.annotate(sup(z,A),(n,z),xytext=(dx,dy),textcoords='offset points',ha='center',va='center',fontsize=7,color=VIO if z==40 else INK,zorder=7)
    a.set(xlim=(6,71),ylim=(6,57.5),xlabel='Neutron number $N$',ylabel='Proton number $Z$');a.set_title(r'(a) $\delta_\alpha$ from AME2026, even–even nuclei');cb=fig.colorbar(mpl.cm.ScalarMappable(nr,DIV),ax=a,pad=.015,fraction=.045);cb.set_ticks([-9,-3,-1,0,1,3,9],labels=['−9','−3','−1','0','1','3','9']);cb.ax.minorticks_off();cb.set_label(r'$\delta_\alpha$ (MeV)',labelpad=1);cb.ax.tick_params(length=2)
    b=fig.add_subplot(gs[0,1],projection='3d');C=[RED,ORA,TEA,BLU,VIO]
    walls(b,[(k,q.Z,q.d_alpha/1e3,LITE[i]) for i,k in enumerate((0,2,4,6,8)) for q in [m[(m.N-m.Z==k)&(m.Z>=22)].sort_values('Z')]],(-2.2,9.5),zoom=1.12,title=r'(b) $\delta_\alpha$ (MeV) at constant $N-Z$',tx=.17)
    s=gs[1,:].subgridspec(1,2,wspace=.17,width_ratios=[1.25,1]);d=fig.add_subplot(s[0]);e=fig.add_subplot(s[1])
    for i,(k,mk) in enumerate(((0,'D'),(2,'o'),(4,'s'),(6,'^'))):
        q=m[(m.N-m.Z==k)&(m.Z>=22)].sort_values('Z')
        for ax in (d,e):ax.plot(q.Z,q.d_alpha/1e3,color=C[i],lw=.8,zorder=3);ame(ax,q.Z,q.d_alpha/1e3,q.u/1e3,C[i],mk,f'$N-Z={k}$',ms=4 if k==0 else 3.4,zorder=6-i)
    g=rd('gaps along N=Z.csv');d.plot(g.A/2,g['d_alpha liquid drop']/1e3,color=INK,lw=.9,ls=(0,(1,1.4)),label='liquid drop, $N=Z$');shell(d,(28,50));d.axhline(0,color=GRY,lw=.6);d.set(xlim=(21,54),ylim=(-3,10.2),xlabel='Proton number $Z$',ylabel=r'$\delta_\alpha$ (MeV)');d.legend(loc='upper center',ncol=1,bbox_to_anchor=(.5,.99));d.set_title('(c) Chains of constant $N-Z$')
    e.axhline(0,color=GRY,lw=.6);e.axvspan(37,41,color='#efe6f3',zorder=0,lw=0);e.set(xlim=(29,49),ylim=(-1.15,1.3),xlabel='Proton number $Z$');e.set_title('(d) The same between the closures');e.text(39,1.13,r'$^{76}$Sr, $^{80}$Zr',ha='center',fontsize=6.8,color=VIO)
    return fig
def f4():
    t=rd('additivity.csv').set_index('nucleus');O=['16O','28Si','40Ca','48Ca','56Ni','100Sn','208Pb'];Zs=dict(zip(O,(8,14,20,20,28,50,82)));fig,ax=plt.subplots(1,2,figsize=(7.2,3.3),gridspec_kw=dict(width_ratios=[1,1.2],wspace=.24));a=ax[0]
    lab=lambda k:r'$^{208}$Pb' if k=='208Pb' else sup(Zs[k],int(''.join(c for c in k if c.isdigit())));a.plot([-3,10.5],[-3,10.5],color=INK,lw=.8,ls=(0,(4,2)));a.fill_between([-3,10.5],[-3.35,10.15],[-2.65,10.85],color='#dfe9e6',lw=0,zorder=0)
    for k in O:
        r=t.loc[k];c=ORA if k=='40Ca' else (RED if k=='100Sn' else TEA);s=(r['proton ridge']+r['neutron ridge'])/1e3;ame(a,[s],[r.d_alpha/1e3],[r.u/1e3],c,'o' if k!='100Sn' else 'D',ms=5.5);note(a,s,r.d_alpha/1e3,lab(k),*{'16O':(12,-6),'28Si':(-13,6),'40Ca':(0,10),'48Ca':(13,-6),'56Ni':(-13,6),'100Sn':(-15,5),'208Pb':(14,-6)}[k],c=c)
    a.set(xlim=(-2,10.4),ylim=(-.5,10.4),xlabel='Proton ridge + neutron ridge (MeV)',ylabel=r'$\delta_\alpha$ of the doubly magic nucleus (MeV)');a.set_title('(a) Is a double closure the sum of two?')
    b=ax[1];b.axvspan(-.35,.35,color='#dfe9e6',lw=0,zorder=0);b.axvline(0,color=INK,lw=.7,ls=(0,(4,2)));S=['208Pb','100Sn','80Zr','56Ni','48Ca','40Ca','28Si','16O'];Zs['80Zr']=40
    for i,k in enumerate(S):
        r=t.loc[k];b.errorbar(r.R_alpha/1e3,i,xerr=r.u_R/1e3,fmt='o',color=INK,ms=5,elinewidth=1,zorder=6,label='AME2026' if i==0 else None);b.plot([r['liquid drop']/1e3]*2,[i-.42,i+.42],color=RED,lw=1.6,zorder=4,label='liquid drop' if i==0 else None)
        for j,(n,(c,_,mk)) in enumerate(MOD.items()):b.plot(r[n]/1e3,i+(j-2.5)*.14,mk,color=c,mfc='white',ms=3.8,mew=.9,label=n if i==0 else None,zorder=5)
        if i%2:b.axhspan(i-.5,i+.5,color='#f6f7f8',zorder=-1,lw=0)
    b.set_yticks(range(len(S)),[lab(k) for k in S]);b.set(xlim=(-2.5,3.1),ylim=(-.6,len(S)-.4),xlabel=r'Remainder $R_\alpha$ (MeV)');b.legend(loc='center right',fontsize=6.2,labelspacing=.3,bbox_to_anchor=(1.0,.27),handletextpad=.3,frameon=True,facecolor='white',edgecolor='none',framealpha=.9);b.set_title(r'(b) Remainder: data, models, liquid drop');b.tick_params(axis='y',length=0);return fig
def f5():
    w=rd('Wigner coefficient.csv');w=w[w.A>=20];v=rd('proton-neutron double difference.csv');fig,ax=plt.subplots(1,2,figsize=(7.2,3.2),gridspec_kw=dict(width_ratios=[1.4,1],wspace=.19));a=ax[0]
    a.axhspan(K['W1']-K['W1s'],K['W1']+K['W1s'],color='#fbe6cf',lw=0,zorder=0);a.axhline(47,color=ORA,lw=1.1,zorder=1);a.annotate('47',(1,47),xycoords=('axes fraction','data'),xytext=(2,0),textcoords='offset points',va='center',color='#a65b05',fontsize=7)
    for n,(c,ls,mk) in MOD.items():a.plot(w.A,w['A*W '+n],color=c,ls=ls,lw=1.1,marker=mk,ms=3,mfc='white',mew=.8,label=n,zorder=3)
    s=w[w['proton-rich mass']=='measured'];o=w[w['proton-rich mass']!='measured'];ame(a,s.A,s['A*W (MeV)'],s['u(A*W)'],INK,'o','AME2026',ms=4.8);ame(a,o.A,o['A*W (MeV)'],o['u(A*W)'],RED,'D','with one mirror mass',True,ms=4.8);shell(a,(28,40,56,100))
    for z,A,dx,dy in ((28,56,11,5),(40,80,-9,13),(48,96,-1,15)):y=float(w['A*W (MeV)'][w.A==A].iloc[0]);note(a,A,y,sup(z,A),dx,dy,RED if A>78 else INK)
    a.set(xlim=(17,103),ylim=(-22,112),xlabel='Mass number $A$ ($N=Z$)',ylabel=r'$A\,W(A)$ (MeV)');a.set_title('(a) Wigner coefficient');a.legend(ncol=4,loc='upper left',columnspacing=.7,handlelength=2.1,fontsize=6.3,handletextpad=.5,borderaxespad=.3)
    b=ax[1]
    for t,c,m in (('even-even',BLU,'o'),('odd-odd',ORA,'s')):
        q=v[v.type==t];b.plot(q.A,q.dVpn/1e3,color=c,lw=.8,zorder=2);p=q[q.input=='measured'];r=q[q.input!='measured'];ame(b,p.A,p.dVpn/1e3,p.u/1e3,c,m,t.replace('-','–'));ame(b,r.A,r.dVpn/1e3,r.u/1e3,c,m,None,True)
    ame(b,[],[],[],GRY,'o','with predicted mass',True);x=np.linspace(20,100,99);b.plot(x,K['kap1']/x+0*x,color=BLU,lw=1,ls=(0,(1,1.3)),label=r'$\kappa/A$, $\kappa=76$ MeV');shell(b,(28,40,56,100));b.set(xlim=(18,102),ylim=(0,5.4),xlabel='Mass number $A$ ($N=Z$)',ylabel=r'$\delta V_{pn}$ (MeV)');b.set_title(r'(b) $p$–$n$ double differences');b.legend(loc='upper right',ncol=2,columnspacing=.7,fontsize=6.3,handletextpad=.4,handlelength=1.7,borderaxespad=.3);return fig
def f6():
    l=rd('isospin rungs.csv');s=rd('pair staggering at constant N-Z.csv');t=rd('isospin parameter x.csv');fig,ax=plt.subplots(1,3,figsize=(7.2,2.75),gridspec_kw=dict(width_ratios=[1.35,1,1.05],wspace=.32));a=ax[0];x=np.linspace(24,100,200)
    a.fill_between(x,(K['law']-K['laws'])/x,(K['law']+K['laws'])/x,color='#f6d5d8',lw=0,zorder=0);a.plot(x,K['law']/x,color=RED,lw=1,label=r'$152/A$ MeV');q=s[s['N-Z']==2];a.plot(q.A,q.P/1e3,color=GRY,lw=.8);ame(a,q.A,q.P/1e3,q.u/1e3,GRY,'s',r'$P_2$, odd–odd $N=Z+2$',ms=3.3,zorder=3)
    p=l[l.Lambda1.notna()];ame(a,p.A,p.Lambda1/1e3,p.u/1e3,RED,'o',r'$\Lambda_1$, $T=1$ state');p=l[l.Lambda0.notna()&(l.A!=70)];ame(a,p.A,p.Lambda0/1e3,p.u/1e3,BLU,'D',r'$\Lambda_0$, $T=0$ state');ame(a,[94],[K['L94']/1e3],[K['uL94']/1e3],BLU,'D');note(a,94,K['L94']/1e3,sup(47,94),0,9,BLU)
    for z,A,k,dx,dy,c in ((29,58,'Lambda0',-6,-17,BLU),(39,78,'Lambda1',-9,-13,RED),(41,82,'Lambda1',6,-14,RED)):note(a,A,float(l[k][l.A==A].iloc[0])/1e3,sup(z,A),dx,dy,c)
    shell(a,(28,40,56));a.set(xlim=(24,102),ylim=(1.0,8.1),xlabel='Mass number $A$',ylabel='Energy above even–even neighbors (MeV)');a.yaxis.label.set_size(7);a.legend(loc='upper right',frameon=True,facecolor='white',edgecolor='none',framealpha=1,fontsize=6.4,borderpad=.2);a.set_title('(a) Cost of an odd proton and neutron')
    b=ax[1];p=l[l['d/W'].notna()][['A','d/W']];p.loc[len(l)]=[94,K['dW94']];p=p.astype({'A':int});c=[RED if A in (78,82,94) else BLU for A in p.A];b.bar(range(len(p)),p['d/W'],color=c,ec=INK,lw=.5,width=.68);b.axhline(1,color=INK,lw=.8,ls=(0,(4,2)));b.axhline(.56,color=ORA,lw=.9,ls=(0,(1,1.3)));b.set_xticks(range(len(p)),[sup(A//2,A) for A in p.A],rotation=90,fontsize=6.6);b.errorbar([len(p)-1],[K['dW94']],[K['udW94']],fmt='none',ecolor=INK,elinewidth=.9);b.set(ylim=(0,1.35),ylabel=r'$d/W$',xlim=(-.6,len(p)-.4));b.set_title(r'(b) $T=0$: $d/W$');b.tick_params(axis='x',length=0);b.text(1,1.03,'SU(4)',ha='center',fontsize=6.4);b.text(8.5,.59,'0.56',ha='center',fontsize=6.4,color='#a65b05')
    d=ax[2];d.axhline(3,color=INK,lw=.9);d.axhline(4,color=GRY,lw=.8,ls=(0,(1,1.3)));d.axhline(2.4,color=GRY,lw=.8,ls=(0,(5,1.5)));m=(t['T=1 rung']=='measured')&(t['T=2 state']=='measured');d.plot(t.A,t.ratio,color=VIO,lw=.8,zorder=2);ame(d,t.A[m],t.ratio[m],None,VIO,'o','both measured',ms=4.5);ame(d,t.A[~m],t.ratio[~m],t['u(ratio)'][~m],VIO,'o','from analog nucleus',True,ms=4.5);shell(d,(28,40,56));d.legend(loc='upper left',bbox_to_anchor=(.33,.885),fontsize=6.1,handletextpad=.2,borderpad=.15)
    d.text(97.5,2.83,'$T(T+1)$',ha='right',fontsize=6.4);d.text(97.5,4.06,'$T^2$, no Wigner term',ha='right',fontsize=6.4,color='#50575c');d.text(97.5,2.26,'$T(T+4)$, SU(4)',ha='right',fontsize=6.6,color='#50575c');d.set(xlim=(25,99),ylim=(2.1,4.35),xlabel='Mass number $A$',ylabel=r'$E_{T=2}\,/\,E_{T=1}$');d.set_title('(c) Isospin ladder');return fig
def f7():
    c_=rd('triplet curvature.csv');o=rd('odd-odd N=Z masses.csv');fig,ax=plt.subplots(1,3,figsize=(7.2,2.75),gridspec_kw=dict(width_ratios=[1.05,1.2,1],wspace=.4));a=ax[0];m=c_[c_.input=='measured'];e=c_[(c_.input!='measured')];x=np.linspace(26,99,50)
    a.axhline(0,color=GRY,lw=.7);a.plot(x,np.polyval(np.polyfit(CT[:,0],CT[:,1],1),x)/1e3,color=INK,lw=.9,ls=(0,(4,2)));ame(a,m.A,m.c/1e3,m.u/1e3,INK,'o','measured');ame(a,e.A,e.c/1e3,e.u/1e3,ORA,'s','with extrapolated values',True);a.set(xlim=(6,102),ylim=(-1.85,1.25),xlabel='Mass number $A$ of the triplet',ylabel=r'Curvature $c$ (MeV)');a.legend(loc='upper left',fontsize=6.2,handletextpad=.4);a.set_title('(a) $T=1$ triplets')
    b=ax[1];X=np.arange(len(o));lab=[sup(int(A)//2,int(A)) for A in o.A];b.axvspan(5.5,9.6,color='#eceef0',lw=0,zorder=0);b.axhline(0,color=GRY,lw=.7);b.errorbar(X-.15,(o.analog-o.adopted)/1e3,o.u_analog/1e3,fmt='^',color=TEA,mfc='white',ms=4,elinewidth=.8,label='from analog nucleus');b.errorbar(X+.15,(o.ladder-o.adopted)/1e3,o.u_ladder/1e3,fmt='v',color=VIO,mfc='white',ms=4,elinewidth=.8,label=r'from $\Lambda_1=152/A$')
    q=o['AME2026 type']=='measured';b.errorbar(X[q],(o.AME2026-o.adopted)[q]/1e3,o.u_AME2026[q]/1e3,fmt='o',color=INK,ms=4,elinewidth=.8,label='AME2026 measured');b.errorbar(X[~q],(o.AME2026-o.adopted)[~q]/1e3,o.u_AME2026[~q]/1e3,fmt='s',color=ORA,mfc='white',ms=4,elinewidth=.8,label='AME2026 extrapolated');b.set_xticks(X,lab,rotation=90,fontsize=6.6);b.set(xlim=(-.6,9.6),ylim=(-.75,2.55),ylabel='Mass minus adopted prediction (MeV)');b.yaxis.label.set_size(7);b.legend(loc='upper left');b.set_title('(b) Odd–odd $N=Z$ nuclei');b.tick_params(axis='x',length=0)
    d=ax[2];h=o[o['T1/2 measured (ms)'].notna()];X=np.arange(len(h));d.errorbar(X-.2,h['T1/2 measured (ms)'],h['u_T1/2'],fmt='o',color=INK,ms=4.5,label='measured');d.plot(X,h['T1/2 adopted (ms)'],'D',color=RED,mfc='white',ms=4.5,label='this work');q=h['AME2026 type']!='measured';d.plot(X[q]+.2,h['T1/2 AME2026 (ms)'][q],'s',color=ORA,mfc='white',ms=4.5,label='AME2026 extrapolated');d.set_xticks(X,[sup(int(A)//2,int(A)) for A in h.A],rotation=90,fontsize=6.6);d.set(ylim=(0,78),xlim=(-.6,len(h)-.4),ylabel='Half-life (ms)');d.legend(loc='upper right',fontsize=6.2,handletextpad=.4,borderaxespad=.3);d.set_title('(c) Superallowed decay');d.tick_params(axis='x',length=0);return fig
def f9():
    fig,ax=plt.subplots(1,2,figsize=(7.2,2.9),gridspec_kw=dict(width_ratios=[1,1.25],wspace=.42));a=ax[0]
    L=[('AME2026',K['SnAME'],K['uSnAME'],INK,'o'),(r'$^{100}$In + $Q$ of Ref. [HINKE]',-57.148,.240,GRY,'o'),(r'$^{100}$In + $Q$ of Ref. [LUBOS]',-56.488,.160,GRY,'o'),('double closures (3 estimates)',K['Sn'],K['uSn'],RED,'D'),('Gamow–Teller energies',K['mgt'],K['umgt'],TEA,'D'),('mean of the two estimates',K['mcomb'],K['umcomb'],VIO,'D')]
    L=[l for i,l in enumerate(L) if i!=1];L[0]=(r'AME2026 ($\beta$ decay 2012)',*L[0][1:]);L[1]=(r'$\beta$ decay 2019',*L[1][1:]);L+=[(k,v,0,MOD[k][0],MOD[k][2]) for k,v in K['SnM'].items()];a.axvspan(K['mcomb']-K['umcomb'],K['mcomb']+K['umcomb'],color='#e6dcec',lw=0)
    for i,(t,v,u,c,m) in enumerate(L):a.errorbar(v,-i,xerr=u or None,fmt=m,color=c,ms=5,mfc=c if m=='o' else 'white',elinewidth=1)
    a.set_yticks(-np.arange(len(L)),[l[0] for l in L],fontsize=6.8);a.set(xlabel=r'Mass excess of $^{100}$Sn (MeV)',ylim=(-len(L)+.4,.6),xlim=(-58.15,-55.9));a.tick_params(axis='y',length=0);a.set_title(r'(a) How much is $^{100}$Sn bound?')
    b=ax[1];Zr=range(30,53);nr=LogNorm(.4,500);cm=LinearSegmentedColormap.from_list('u',['#e4f0ea','#8cc9b5','#2f8f83','#1d4f6b']);pr=rd('odd-odd N=Z masses.csv').set_index('A')
    for z in Zr:
        for k in range(-2,5):
            v=A26.get((z,z+k))
            if not v:continue
            if not v[2]:b.add_patch(Rectangle((z-.5,k-.5),1,1,fc=cm(nr(max(v[1],.4))),ec='white',lw=.5))
            else:
                t='#f6b26b' if (k==0 and z in (43,45,47,49)) or (k<0 and (z+k,z) in M26) else '#eceef0';b.add_patch(Rectangle((z-.5,k-.5),1,1,fc=t,ec='white',lw=.5,hatch=None))
    for z in (43,45,47,49):b.add_patch(Rectangle((z-.5,-.5),1,1,fill=False,ec=RED,lw=1.4,zorder=5));b.text(z,0,EL[z],ha='center',va='center',fontsize=5.8,color=RED,fontweight='bold',zorder=6)
    b.set_xticks(range(30,53,2));t=b.secondary_xaxis('top');t.set_xticks(range(30,53,2),[EL[z] for z in range(30,53,2)]);t.tick_params(length=2,labelsize=6.4,pad=1);b.legend(handles=[Rectangle((0,0),1,1,fc='#f6b26b',ec='white'),Rectangle((0,0),1,1,fc='#eceef0',ec='#b9bfc4')],labels=['predicted in this work','not measured'],loc='upper center',bbox_to_anchor=(.5,-.17),ncol=2,handlelength=1.1,columnspacing=1.5)
    b.axhline(-.5,color=INK,lw=.5);b.axhline(.5,color=INK,lw=.5);b.set(xlim=(29.5,52.5),ylim=(-2.5,4.5),ylabel='$N-Z$');b.set_xlabel('Proton number $Z$',labelpad=1);b.set_title('(b) What is measured near $N=Z$',pad=13);cb=fig.colorbar(mpl.cm.ScalarMappable(nr,cm),ax=b,pad=.015,fraction=.045,ticks=[1,10,100]);cb.ax.set_yticklabels(['1','10','100']);cb.set_label('AME2026 uncertainty (keV)',labelpad=1);return fig
def f8():
    t=rd('beta strength in half-lives.csv');t['A']=t.Z+t.N;fig,ax=plt.subplots(1,2,figsize=(7.2,3.0),gridspec_kw=dict(wspace=.2,width_ratios=[1,1.1]));a=ax[0];q=t[(t.Tz==0)&(t.A>=60)];a.axhspan(0,2,color='#f3f4f5',lw=0,zorder=0);a.axhline(2,color=INK,lw=.9,ls=(0,(4,2)))
    for m,c,mk,l,o,dx in (('measured',INK,'o','mass measured',False,0),('extrapolated',ORA,'s','mass extrapolated in AME2026',True,-.45),('this work',RED,'D','mass predicted in this work',True,.45)):p=q[q.mass==m];ame(a,p.A+dx,p.S,[p['u-'],p['u+']],c,mk,l,o,ms=4.6)
    for z,A,dx,dy in ((39,78,0,17),(41,82,0,-17),(43,86,0,16),(45,90,0,24),(47,94,0,14),(49,98,2,17)):p=q[(q.A==A)&(q.mass!='extrapolated')].iloc[0];note(a,A,p.S,sup(z,A),dx,dy,INK if A<84 else RED)
    a.text(61,1.05,'below the line:\nhalf-life too long\nor mass too large',fontsize=6.6,color='#50575c',va='center');a.set(xlim=(59,101),ylim=(.6,3.05),xlabel='Mass number $A$ (odd–odd, $N=Z$)',ylabel=r'Strength in the half-life $B_{\rm eff}=2\,\mathcal{F}/ft$');a.legend(loc='upper left');a.set_title('(a) Superallowed Fermi decays')
    b=ax[1];b.axhline(0,color=GRY,lw=.7)
    for tz,c,mk,l in ((-1,BLU,'s','even–even, $T_z=-1$'),(-.5,TEA,'o','odd $A$, $T_z=-1/2$')):
        p=t[(t.Tz==tz)&(t.mass=='measured')&(t['uB+']<.5)&(t.A>=41 if tz==-.5 else t.A>0)];b.plot(p.A,p['effective B(GT)'],color=c,lw=.8,zorder=2);ame(b,p.A,p['effective B(GT)'],[p['uB-'],p['uB+']],c,mk,l);p=t[(t.Tz==tz)&(t.mass!='measured')&(t['uB+']<.5)];p=p[(p.mass=='this work')|(p.nucleus=='70Kr')];ame(b,p.A,p['effective B(GT)'],[p['uB-'],p['uB+']],c,mk,None,True)
    ame(b,[],[],[],GRY,'o','with predicted or extrapolated mass',True);G=t[t.mass=='measured'].set_index('nucleus')['effective B(GT)']
    for n,z,A,dx,dy,c in (('42Ti',22,42,13,0,BLU),('74Sr',38,74,-14,0,BLU),('41Sc',21,41,14,3,TEA),('67Se',34,67,0,-9,TEA),('58Zn',30,58,8,11,BLU)):note(b,A,G[n],sup(z,A),dx,dy,c,bbox=dict(fc='white',ec='none',pad=.4))
    shell(b,(40,56));b.set(xlim=(36,101),ylim=(-.12,1.82),xlabel='Mass number $A$ of the parent',ylabel=r'Effective $B$(GT) $=(B_{\rm eff}-B_{\rm F})/g_A^2$');b.legend(loc='upper right');b.set_title('(b) Gamow–Teller part');return fig
def f10():
    g=rd('Gamow-Teller energies.csv');k=K['gtk'];fig,ax=plt.subplots(1,3,figsize=(7.2,2.85),gridspec_kw=dict(wspace=.34,width_ratios=[1.12,1.12,.8]));a=ax[0];I=(g.N-g.Z)/(g.N+g.Z);C=(g.Z-1)/(g.N+g.Z)**(1/3)-49/100**(1/3);y=g.E_GT-k[2]*C-k[3]*(g.Z%2)-k[4]*(g.N%2);x=np.array([-.004,.078]);a.plot(x,k[0]+k[1]*x,color=INK,lw=.9,ls=(0,(4,2)))
    ty=[('even–even',(g.Z%2==0)&(g.N%2==0),BLU,'o'),('odd $A$',(g.Z+g.N)%2==1,TEA,'s'),('odd–odd',(g.Z%2==1)&(g.N%2==1),ORA,'^')]
    for l,m,c,mk in ty:ame(a,I[m],y[m],None,c,mk,l,ms=4)
    q=g['blind prediction'].notna();off=k[2]*C+k[3]*(g.Z%2)+k[4]*(g.N%2);a.plot(I[q]+.0012,(g['blind prediction']-off)[q],'x',color=INK,ms=3.6,mew=.9,label='blind prediction');ame(a,[0],[-K['egt']],[K['uegt']],RED,'D',r'$^{100}$Sn predicted',True,ms=5.2,zorder=7);ame(a,[.0035],[-4.93],[.15],GRY,'o',ms=4.4);ame(a,[.0035],[-4.31],[.20],GRY,'v',ms=4.4);a.text(.0068,-4.98,'2019',fontsize=6.4,color='#50575c',va='center');a.text(.0068,-4.31,'2012',fontsize=6.4,color='#50575c',va='center')
    a.set(xlim=(-.004,.079),ylim=(-5.35,-.6),xlabel='$(N-Z)/A$',ylabel='Reduced $E_{\\rm GT}$ (MeV)');a.legend(loc='upper left',fontsize=6.2,handletextpad=.3);a.set_title('(a) Gamow–Teller energies')
    b=ax[1];t=rd('tin-100.csv');v=np.array(K['bx']);b.axhspan(5.2,7.0,color='#fbe6cf',lw=0,zorder=0);b.text(-57.72,6.1,'ab initio 5.2–7.0',fontsize=6.4,color='#a65b05',va='center');b.plot(v[:,0],v[:,1],color=INK,lw=1.1,zorder=2)
    for i,(l,c,mk,o) in enumerate((('AME2026',INK,'o',False),(r'$\beta$ decay 2019',GRY,'o',False),('additivity',RED,'D',True),('Gamow–Teller energies',TEA,'D',True),('mean of the two',VIO,'D',True))):
        if i in (2,3):continue
        r=t.iloc[i];b.errorbar(r.iloc[1],r['B(GT)'],[[r['u-']],[r['u+']]],r.u,fmt=mk,color=c,mfc='white' if o else c,ms=5,elinewidth=.8,label=l,zorder=6)
    b.set(xlim=(-57.8,-56.05),ylim=(2,14.5),xlabel=r'Mass excess of $^{100}$Sn (MeV)',ylabel=r'$B$(GT) of $^{100}$Sn');b.legend(loc='upper right',fontsize=6.4);b.set_title('(b) Strength from the mass')
    d=ax[2];h=rd('hindrance at N=50.csv');q=h[h.Z<50];ame(d,q.Z,q.hindrance,q.hindrance*q.u/q['B(GT)'],INK,'o','measured',ms=4.6)
    r=t.iloc[4];ame(d,[50.12],[r.hindrance],[[r.hindrance-160/9/(r['B(GT)']+r['u+'])],[160/9/(r['B(GT)']-r['u-'])-r.hindrance]],VIO,'D','this work',True,ms=5);r=t.iloc[0];ame(d,[49.88],[r.hindrance],[[r.hindrance-160/9/(r['B(GT)']+r['u+'])],[160/9/(r['B(GT)']-r['u-'])-r.hindrance]],GRY,'s','AME2026',ms=4.4)
    d.set_xticks([44,46,48,50],[sup(44,94),sup(46,96),sup(48,98),sup(50,100)],fontsize=6.6);d.set(xlim=(43,51),ylim=(1,8.4),ylabel=r'Hindrance $B_{\rm sp}/B$(GT)');d.legend(loc='upper right',fontsize=6.4,handletextpad=.3);d.set_title('(c) $N=50$');return fig
def f11():
    t=rd('decay energies against masses.csv');t['A']=t.Z+t.N;s=t[(t.comparison=='measured mass')&(t['isomer decays']==False)&(t.parent!='100Sn')&(t.label!='o')&(np.hypot(t.u,t['u from masses'])<700)];fig,ax=plt.subplots(2,2,figsize=(7.2,5.3),gridspec_kw=dict(wspace=.27,hspace=.36,width_ratios=[1.08,1]));a=ax[0,0]
    a.axvspan(75.5,90.5,color='#eef0f1',lw=0,zorder=0);a.axhline(0,color=GRY,lw=.7)
    for l,m,c,mk,ms in (('not used, too little weight',s.label=='U',TEA,'o',3),('rejected (B, C, D, F)',s.label.isin(list('BCDF')),RED,'s',3.2),('used for the mass',~s.label.isin(list('UBCDF')),INK,'D',3)):q=s[m];ame(a,q.A,q['difference (keV)']/1e3,np.hypot(q.u,q['u from masses'])/1e3,c,mk,l,ms=ms)
    for n,x,dx,dy in (('80Y',-2.21,-13,0),('84Nb',-3.03,3,15),('88Tc',-3.22,14,-3)):note(a,int(n[:2]),x,sup(EL.index(n[2:]),int(n[:2])),dx,dy,RED)
    a.set(xlim=(37,107),ylim=(-3.95,1.75),xlabel='Mass number $A$ of the parent',ylabel='Decay energy: measured\nminus from masses (MeV)');a.legend(loc='lower left',fontsize=6,handletextpad=.2);a.set_title('(a) Test against measured masses')
    b=ax[0,1];r=t[t['AME reference']=='19Pa16'].reset_index(drop=True);m=r[r.comparison=='measured mass'];q=r[r.comparison=='predicted mass'];X=np.arange(len(m));Y=np.arange(len(q))+len(m)+.5;b.axhline(0,color=GRY,lw=.7);b.axhspan((K['rmean']-K['urmean'])/1e3,(K['rmean']+K['urmean'])/1e3,xmax=(len(m)-.2)/(len(m)+len(q)+2.2),color='#d9ece8',lw=0,zorder=.2);b.axvline(len(m)-.25,color=GRY,lw=.6);b.axvline(len(m)+len(q)+.25,color=GRY,lw=.6)
    ame(b,X,m['difference (keV)']/1e3,np.hypot(m.u,m['u from masses'])/1e3,TEA,'o','measured mass',ms=4.4);ame(b,Y-.13,q['difference (keV)']/1e3,np.hypot(q.u,q['u from masses'])/1e3,RED,'D','mass predicted in this work',True,ms=4.4);v=[(A26[i.Z,i.N][0]-M26[i.Z-1,i.N+1][0]-i['energy from masses (keV)'])/1e3 for _,i in q.iterrows()];ame(b,Y+.2,v,[A26[i.Z,i.N][1]/1e3 for _,i in q.iterrows()],ORA,'s','value adopted in AME2026',True,ms=4.2)
    z=len(m)+len(q)+1;ame(b,[z-.13],[7.690-K['QSnF']],[math.hypot(.160,K['uQSnF'])],RED,'D',None,True,ms=4.4);ame(b,[z+.2],[7.030-K['QSnF']],[math.hypot(.240,K['uQSnF'])],ORA,'s',None,True,ms=4.2);n_=[sup(i.Z,i.Z+i.N) for i in (*m.itertuples(),*q.itertuples())]+[sup(50,100)];b.set_xticks([*X,*Y,z],n_,rotation=90,fontsize=6.6);b.tick_params(axis='x',length=0);b.set(xlim=(-.6,z+.7),ylim=(-1.65,4.1),ylabel='Decay energy minus energy\nfrom masses (MeV)');b.legend(loc='upper left',fontsize=6.3,handletextpad=.3);b.set_title('(b) Experiments at RIKEN, 2019')
    d=ax[1,0];R=rd('trend values against pairs.csv');n2='mean of the odd-odd nuclei with N=Z+2';d.plot(R.A,R[n2]/1e3,color=BLU,lw=.9,marker='s',ms=3.8,label='odd–odd, $N=Z+2$');x=np.linspace(57,99,60);d.plot(x,LAW[0]/x/1e3,color=INK,lw=.9,ls=(0,(4,2)),zorder=2);q=R[R.type=='measured'];ame(d,q.A,q.iloc[:,1]/1e3,q.u/1e3,INK,'o','measured, $N=Z$');q=R[R['T=1 state, this work'].notna()];ame(d,q.A-.35,q['T=1 state, this work']/1e3,q['u_this work']/1e3,RED,'D','this work, $N=Z$',True,ms=4.4);q=R[R.type!='measured'];ame(d,q.A+.35,q.iloc[:,1]/1e3,q.u/1e3,ORA,'s','AME2026, estimated',True,ms=4.4)
    d.set(xlim=(56,101),ylim=(1.35,4.35),xlabel='Mass number $A$',ylabel='Energy above the mean of the\neven–even neighbors (MeV)');d.legend(loc='upper left',ncol=2,fontsize=6.2,handletextpad=.3,columnspacing=.9);d.set_title('(c) Why the replaced masses are too large')
    e=ax[1,1];L=[('Penning trap 2009, rejected',K['leb70'],K['uleb70'],INK,'o',False),('AME2026, from Coulomb energies',K['ced70'],K['uced70'],ORA,'s',True),('this work, from the analog nucleus',K['an70'],K['uan70'],TEA,'^',True),(r'this work, from $\Lambda_1=152/A$',K['la70'],K['ula70'],VIO,'v',True)]
    e.axvspan(K['lim70']/1e3,-51,color='#eef0f1',lw=0,zorder=0);e.axvline(K['lim70']/1e3,color=INK,lw=.9,ls=(0,(4,2)))
    for i,(l,v,u,c,mk,o) in enumerate(L):e.errorbar(v/1e3,-i,xerr=u/1e3,fmt=mk,color=c,mfc='white' if o else c,ms=5,elinewidth=1);e.text(-52.13,-i+.27,l,fontsize=6.7,color=c,va='center',bbox=dict(fc='white',ec='none',pad=.6),zorder=6)
    note(e,K['leb70']/1e3,0,f"$B_{{\\rm eff}}={K['Sleb']:.2f}$",0,11,INK);note(e,K['ced70']/1e3,-1,f"$B_{{\\rm eff}}={K['Sced']:.2f}$",32,0,'#a65b05');e.text(-51.5,-2.5,'half-life too long\nfor these masses',fontsize=6.6,color='#50575c',ha='center',va='center');e.set_yticks([]);e.set(xlim=(-52.15,-51.3),ylim=(-3.5,.6),xlabel='Mass excess of $^{70}$Br (MeV)');e.set_title('(d) $^{70}$Br');return fig
def s1():
    fig=plt.figure(figsize=(7.2,3.3));ks=(0,2,4,6,8)
    for j,(f,t,lo,hi) in enumerate(((lambda z,k:value(dV(z,z+k),MIR if k==0 else M26),r'(a) $\delta V_{pn}$ (MeV): the Wigner cusp',0,1.8),(lambda z,k:value(da(z,z+k)),r'(b) $\delta_\alpha$ (MeV): no cusp',-2.2,9.5))):
        ax=fig.add_subplot(1,2,j+1,projection='3d');data=[]
        for i,k in enumerate(ks):q=[(z,f(z,k)[0]/1e3) for z in range(28,53,2) if f(z,k)];data.append((k,[a for a,_ in q],[b_ for _,b_ in q],LITE[i]))
        walls(ax,data,(lo,hi),(28,54),zt=[0,.5,1,1.5] if j==0 else [0,3,6,9],title=t,zoom=1.05)
    fig.subplots_adjust(wspace=.05,left=.0,right=.98);return fig
def s2():
    r=rd('mirror slopes.csv');p=rd('proton-rich masses from mirror nuclei.csv');fig,ax=plt.subplots(1,2,figsize=(7.2,2.7),gridspec_kw=dict(wspace=.24));a=ax[0];a.axhline(0,color=GRY,lw=.7);a.axhspan(-BRMS,BRMS,color='#e6ecef',lw=0,zorder=0)
    for t,c,m,l in ((1,TEA,'o',r'$T=1/2$ mirror pairs'),(2,ORA,'s',r'$T=1$ mirror pairs')):q=r[r['2T']==t];ame(a,q.A,q.difference,q.u,c,m,l,ms=3.6)
    shell(a,(40,56));a.set(xlim=(19,81),ylim=(-330,360),xlabel='Mass number $A$',ylabel='Slope minus smooth fit (keV)');a.legend(loc='upper right',ncol=2,fontsize=6.3,columnspacing=.8,handletextpad=.4);a.set_title('(a) Coulomb slope $b(A)$')
    b=ax[1];b.axhline(0,color=GRY,lw=.7);q=p[p.type=='measured'];A=p.Z+p.N;b.errorbar(A[q.index],(q.AME2026-q['mirror value'])/1e3,np.hypot(q.u,q.u_AME2026)/1e3,fmt='o',color=INK,ms=3.6,elinewidth=.8,label='measured');q=p[p.type!='measured'];b.errorbar(A[q.index],(q.AME2026-q['mirror value'])/1e3,np.hypot(q.u,q.u_AME2026)/1e3,fmt='s',color=ORA,mfc='white',ms=3.6,elinewidth=.8,label='extrapolated in AME2026');b.set(xlim=(58,101),ylim=(-1.75,1.75),xlabel='Mass number $A$',ylabel='AME2026 minus mirror value (MeV)');b.legend(loc='upper left',ncol=2,fontsize=6.3,columnspacing=.8,handletextpad=.4);b.set_title('(b) Nuclei with $N<Z$');return fig
def s3():
    e=rd('capture energies.csv');fig,ax=plt.subplots(1,2,figsize=(7.2,2.7),gridspec_kw=dict(wspace=.22));a=ax[0];a.axhline(0,color=GRY,lw=.7)
    for c,u,i,co,m,l in (('Sp(Z+1,N)','u','input',BLU,'o',r'$S_p$ after one proton'),('S2p(Z+2,N)','u2','input2',RED,'D',r'$S_{2p}$ after two protons')):
        a.plot(e.A,e[c]/1e3,color=co,lw=.8);q=e[e[i]=='measured'];ame(a,q.A,q[c]/1e3,q[u]/1e3,co,m,l);q=e[e[i]!='measured'];ame(a,q.A,q[c]/1e3,q[u]/1e3,co,m,None,True)
    ame(a,[],[],[],GRY,'o','with mirror mass',True);a.set(xlim=(54,98),ylim=(-1.8,3.6),xlabel='Mass number of the $N=Z$ waiting point',ylabel='Separation energy (MeV)');a.legend(loc='upper right');a.set_title('(a) Proton capture at $N=Z$')
    b=ax[1];q=e;b.plot(q.A,q.S_alpha/1e3,color=TEA,lw=.8);ame(b,q.A,q.S_alpha/1e3,q.u_alpha/1e3,TEA,'s');note(b,84,float(q.S_alpha[q.A==84].iloc[0])/1e3,sup(42,84),0,-9,TEA);note(b,56,8.0,sup(28,56),14,0,TEA);b.set(xlim=(54,98),ylim=(1.5,8.6),xlabel='Mass number $A$ ($N=Z$)',ylabel=r'$S_\alpha$ (MeV)');b.set_title(r'(b) $\alpha$ separation energy');return fig
def s4():
    m=rd('alpha gap map.csv');fig=plt.figure(figsize=(7.2,7.6))
    for j,n in enumerate(MOD):
        ax=fig.add_subplot(3,2,j+1,projection='3d');q=m[(m.Z>=22)&(m.N-m.Z<=8)&m[n].notna()];data=[(k,list(p.Z),list((p[n]-p.d_alpha)/1e3),LITE[i]) for i,k in enumerate((0,2,4,6,8)) for p in [q[q.N-q.Z==k].sort_values('Z')]]
        walls(ax,data,(-3,3),base=0.,view=(20,-62),box=(1.25,1,.8),title=f'({"abcdef"[j]}) {n}, rms {np.sqrt(np.mean((q[n]-q.d_alpha)**2))/1e3:.2f} MeV')
    fig.subplots_adjust(wspace=.03,hspace=.12,left=0,right=.98);return fig
def s5():
    s=rd('pair staggering at constant N-Z.csv');o=rd('gaps along N=Z.csv');fig=plt.figure(figsize=(7.2,3.1));ax=fig.add_subplot(1,2,1,projection='3d',computed_zorder=False);C={0:'#ef8a8f',2:'#f9c98a',4:'#8fd0c4',6:'#9cc3ea'}
    for k in (6,4,2,0):q=s[(s['N-Z']==k)&(s.A>=44)];ax.bar3d(q.A-1,np.full(len(q),k)-.35,0,1.9,.7,q.P/1e3,color=C[k],ec=INK,lw=.3,alpha=1,shade=False,zorder=10-k)
    ax.set(xlim=(44,102),ylim=(-1,7),zlim=(0,3.8));ax.set_xlabel('$A$',labelpad=-8);ax.set_ylabel('$N-Z$',labelpad=-9);ax.set_yticks([0,2,4,6]);ax.tick_params(pad=-3.5,labelsize=6.3);ax.view_init(24,-58);ax.set_box_aspect((1.4,1,.8),zoom=1.05);ax.set_title('(a) Odd–odd staggering $P$ (MeV)',y=1.,x=.02)
    for w in (ax.xaxis,ax.yaxis,ax.zaxis):w.pane.set_facecolor((.965,.97,.975,1));w._axinfo['grid'].update(color='#c9ced2',linewidth=.4)
    b=fig.add_axes([.58,.15,.4,.73]);q=o[o.A>=20];b.axhline(0,color=GRY,lw=.7)
    for n,(c,ls,mk) in MOD.items():b.plot(q.A,q['d_alpha '+n]/1e3,color=c,ls=ls,marker=mk,ms=3,mfc='white',mew=.8,lw=1,label=n)
    ame(b,q.A,q.d_alpha/1e3,q.u_d_alpha/1e3,INK,'o','AME2026');shell(b,(28,40,56,100));b.set(xlim=(18,106),ylim=(-6,13.5),xlabel='Mass number $A$ ($N=Z$)',ylabel=r'$\delta_\alpha$ (MeV)');b.legend(loc='upper center',ncol=2,bbox_to_anchor=(.58,1),fontsize=5.9,columnspacing=.8,handlelength=2);b.set_title(r'(b) $\delta_\alpha$ at $N=Z$ and the models');return fig
def s6():
    t=rd('strengths of 62Ge and 70Kr.csv');m=rd('smallest Gamow-Teller strength.csv');g=rd('gap above N=50.csv');fig,ax=plt.subplots(1,3,figsize=(7.2,2.7),gridspec_kw=dict(wspace=.34,width_ratios=[.8,1.1,1]));a=ax[0];a.axhline(2,color=INK,lw=.8,ls=(0,(4,2)))
    ame(a,[-.12,.88],[1.5,2.23],[.1,.24],ORA,'s','published',True);r=t.iloc[0];ame(a,[.12],[r.strength],[[r['u-']],[r['u+']]],INK,'o','AME2026');r=t.iloc[2];ame(a,[1.12],[r.strength],[[r['u-']],[r['u+']]],INK,'o',None,True)
    a.set_xticks([0,1],[sup(32,62),sup(36,70)]);a.set(xlim=(-.5,1.5),ylim=(1.2,3.0),ylabel=r'Fermi strength $B$(F)');a.legend(loc='upper left',fontsize=6.3);a.set_title('(a) $T_z=-1$')
    b=ax[1];b.plot(m.A,m['smallest B(GT)'],color=TEA,lw=.8);ame(b,m.A,m['smallest B(GT)'],[m['u-'],m['u+']],TEA,'o')
    for i in (2,6,9):note(b,m.A[i],m['smallest B(GT)'][i],sup(m.A[i]//2,m.A[i]),-2 if i<9 else -15,23 if i==6 else (9 if i<9 else 0),TEA)
    b.set(xlim=(61,103),ylim=(0,.85),xlabel='Mass number $A$ ($N=Z$, even–even)',ylabel=r'Smallest possible $B$(GT)');b.set_title('(b) Lower limit')
    d=ax[2];q=g[g.Z<50];d.plot(q.Z,q.iloc[:,2],color=BLU,lw=.8);ame(d,q.Z,q.iloc[:,2],None,BLU,'o','measured');x=np.array([42,50]);d.plot(x,np.polyval(np.polyfit(q.Z,q.iloc[:,2],1),x),color=BLU,lw=.8,ls=(0,(4,2)));ame(d,[49.85],[K['gapA']],[K['uSnAME']],INK,'s','AME2026 mass',ms=4.4);ame(d,[50.15],[K['gapC']],[K['umcomb']],VIO,'D','mass of this work',True,ms=4.8);d.set_xticks([42,44,46,48,50],['Mo','Ru','Pd','Cd','Sn']);d.set(xlim=(41.3,50.9),ylim=(.4,2.2),ylabel='Shifted gap at $N=50$ (MeV)');d.legend(loc='upper left',fontsize=6.3);d.set_title('(c) Trend of the $N=50$ gap');return fig
def s7():
    h=rd('shape of the cusp.csv').set_index('source');t=rd('all mass models.csv');fig,ax=plt.subplots(1,2,figsize=(7.2,3.5),gridspec_kw=dict(wspace=.36,width_ratios=[1,1.15]));a=ax[0];x=[-6,-4,-2,0,2,4,6]
    for n,(c,ls,mk) in MOD.items():v=list(h.loc[n].iloc[:4]);a.plot(x,v[:0:-1]+v,color=c,ls=ls,marker=mk,ms=3.4,mfc='white',mew=.8,lw=1,label=n)
    v=list(h.loc['AME2026'].iloc[:4]);a.plot(x,v[:0:-1]+v,color=INK,lw=1.2,zorder=6);a.plot(x[3:],v,'o',color=INK,ms=4.8,zorder=7,label='AME2026');a.plot(x[:3],v[:0:-1],'o',color=INK,mfc='white',ms=4.8,zorder=7);a.set(xlim=(-6.6,6.6),ylim=(30,136),xlabel='$N-Z$',ylabel=r'$A\,\delta V_{pn}$ (MeV), mean of $Z=30$–46');a.set_xticks(x);a.legend(loc='upper left',ncol=3,fontsize=6,columnspacing=.7,handletextpad=.4,handlelength=1.8,borderaxespad=.3);a.set_title('(a) Shape of the cusp')
    b=ax[1];o=t.sort_values('rms mass (MeV)').reset_index(drop=True);n=len(o);cols=[('rms mass (MeV)','rms\nmass','{:.2f}',0,1.4),('mean deviation at N=Z (MeV)','mean at\n$N=Z$','{:+.2f}',0,1.4),('rms alpha gap (MeV)',r'rms $\delta_\alpha$','{:.2f}',0,1.4),('A*W (MeV)',r'$A\,W$','{:.0f}',K['Wexp6096'],45),('total cusp relative to AME2026','total\ncusp','{:.2f}',1,.8),('mass excess of 100Sn (MeV)',sup(50,100),'{:.1f}',K['mcomb'],1.5)]
    for i,r in o.iterrows():
        for j,(k,_,f_,ref,sc) in enumerate(cols):w=min(1,abs(r[k]-ref)/sc);b.add_patch(Rectangle((j,n-1-i),1,1,fc=(1-.18*w,1-.50*w,1-.62*w),ec='white',lw=1));b.text(j+.5,n-.5-i,f_.format(r[k]).replace('-','−'),ha='center',va='center',fontsize=6.3)
    b.set(xlim=(0,len(cols)),ylim=(0,n));b.set_xticks(np.arange(len(cols))+.5,[q[1] for q in cols],fontsize=6.4);b.set_yticks(n-.5-np.arange(n),[m_+(' *' if m_ in MOD else '') for m_ in o.model],fontsize=6.6);b.tick_params(length=0,top=False,right=False);b.set_title('(b) 14 mass models');return fig
ALL={'1':f1,'2':f2,'3':f3,'4':f4,'5':f5,'6':f6,'7':f7,'8':f8,'9':f9,'10':f10,'11':f11,'S1':s1,'S2':s2,'S3':s3,'S4':s4,'S5':s5,'S6':s6,'S7':s7}
if __name__=='__main__':
    for n in (sys.argv[1:] or ALL):save(ALL[n](),n)
