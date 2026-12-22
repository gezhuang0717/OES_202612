"""Draw the 18 supplemental three-dimensional examples (S1-S14, S21-S24) from AME2026.
Every value is recomputed here from the mass table and compared with UQ/data/filters.csv.
Run:  python "2 plot 3D examples.py"          all figures
      python "2 plot 3D examples.py" S06      one figure
Output: ../figures/S01.pdf ... and ../data for 3D figures/S01.csv ...
How to change a figure: edit its line in CASES below (region, highlighted chains, colour width w, ticks)."""
import sys
from pathlib import Path
import numpy as np,pandas as pd,matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap,Normalize,AsinhNorm
from matplotlib.patches import Rectangle
H=Path(__file__).resolve().parent;R=H.parents[1];FIG=H.parent/'figures';DAT=H.parent/'data for 3D figures'
FIG.mkdir(exist_ok=True);DAT.mkdir(exist_ok=True)
EL='n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs'.split()
def masses(name):
    o={}
    for l in (R/'LD2026/input'/name).read_text(errors='replace').splitlines()[36:]:
        try:o[int(l[9:14]),int(l[4:9])]=(float(l[28:42].replace('#','.')),float(l[42:54].replace('#','.')),'#' in l[28:54])
        except ValueError:pass
    return o
M26,M20=masses('mass_1.mas26'),masses('mass_1.mas20')
_mm=pd.read_csv(H.parent/'inputs/model_masses.csv').set_index(['Z','N'])   # made by script 6
MOD={k:{i:(v,0.,False) for i,v in _mm[k].dropna().items()} for k in _mm}
# Kernels: {(dZ,dN):weight} acting on the mass excess. s=(-1)^N of the central nucleus.
def add(*terms):
    o={}
    for f,k,dz,dn in terms:
        for (a,b),w in k.items():o[a+dz,b+dn]=o.get((a+dz,b+dn),0)+f*w
    return {k:w for k,w in o.items() if abs(w)>1e-12}
def d3(s,ax='n'):return {((0,i) if ax=='n' else (i,0)):s*w for i,w in ((-1,.5),(0,-1),(1,.5))}
def kernel(f,Z,N):
    s=1-2*(N%2);p=1-2*(Z%2)
    roes=lambda t:add((1,d3(t),0,0),(-1,d3(t),0,-2))
    if f=='D3':return d3(s)
    if f=='Roes':return roes(s)
    if f=='RoesP':return add((1,d3(p,'p'),0,0),(-1,d3(p,'p'),-2,0))
    if f=='K':return add((s,roes(s),0,0),(-s,roes(-s),0,1))
    if f=='Abar':return add((.5,roes(s),0,0),(.5,roes(-s),0,1))
    if f=='G':return add((.5,roes(s),0,2),(.5,roes(-s),0,3),(-.5,roes(s),0,0),(-.5,roes(-s),0,1))
    if f=='gap':return {(0,-2):1,(0,0):-2,(0,2):1}
    if f=='CD':return add((1,d3(s),0,0),(-.5,d3(s),-1,0),(-.5,d3(s),1,0))
    if f=='Vpn':
        return {(0,0):-.25,(0,-2):.25,(-2,0):.25,(-2,-2):-.25}
def value(m,f,Z,N,extra=False):
    k=kernel(f,Z,N);x=[(w,m.get((Z+a,N+b))) for (a,b),w in k.items()]
    if any(v is None or (v[2] and not extra) for _,v in x):return np.nan,np.nan,False
    return sum(w*v[0] for w,v in x),sum((w*v[1])**2 for w,v in x)**.5,any(v[2] for _,v in x)
LAB={'D3':r'$\Delta^{(3)}_n$','Roes':r'$R^{\mathrm{OES}}_n$','RoesP':r'$R^{\mathrm{OES}}_p$','K':r'$K_n$','Abar':r'$\bar{A}_n$','G':r'$G_{\mathrm{OES}}$','gap':r'$\delta_{2n}$','CD':r'$C_{\Delta,n}$','Vpn':r'$\delta V_{pn}$'}
# id: filter, Z range, N range, two highlighted chains (Z, or N for RoesP), guide lines (closed shells), colour width (None = linear), sign
CASES=dict(
 S01=dict(f='D3',Z=(47,62),N=(74,92),pick=(50,58),guide=[82]),
 S02=dict(f='gap',Z=(16,27),N=(22,37),pick=(20,22),guide=[28,32]),
 S03=dict(f='Roes',Z=(30,43),N=(42,58),pick=(36,40),guide=[50],w=150),
 S04=dict(f='Roes',Z=(75,92),N=(116,136),pick=(80,82),guide=[126],w=150),
 S05=dict(f='K',Z=(35,47),N=(53,67),pick=(40,42),guide=[60]),
 S06=dict(f='Abar',Z=(54,68),N=(85,97),pick=(60,64),guide=[90]),
 S07=dict(f='CD',Z=(46,59),N=(72,90),pick=(51,53),guide=[82]),
 S08=dict(f='CD',Z=(77,91),N=(116,135),pick=(81,83),guide=[126]),
 S09=dict(f='Vpn',Z=(20,42),N=(20,46),pick=(32,33),guide=[],diag=True),
 S10=dict(f='Roes',Z=(20,42),N=(20,46),pick=(33,37),guide=[28],diag=True,w=200),
 S11=dict(f='CD',Z=(35,43),N=(34,48),pick=(39,40),guide=[],diag=True,compare=True),
 S12=dict(f='gap',Z=(47,63),N=(74,92),pick=(50,56),guide=[82],minus='LD9'),
 S13=dict(f='RoesP',Z=(74,90),N=(100,126),pick=(106,116),guide=[82],w=100),
 S14=dict(f='G',Z=(50,66),N=(82,94),pick=(56,62),guide=[],w=250),
 S21=dict(f='gap',Z=(9,20),N=(14,26),pick=(12,16),guide=[20]),
 S22=dict(f='gap',Z=(92,103),N=(143,158),pick=(98,100),guide=[152]),
 S23=dict(f='Vpn',Z=(77,91),N=(119,136),pick=(82,84),guide=[126]),
 S24=dict(f='D3',Z=(56,72),N=(88,110),pick=(62,63),guide=[]))
INK='#142e43';DIV=LinearSegmentedColormap.from_list('div',['#123b78','#1976b5','#70b8db','#f6f7f5','#f8b37c','#de552e','#981937'])
SEQ=LinearSegmentedColormap.from_list('seq',['#f1f6f4','#a9d3d6','#4fa3b5','#1d6b8f','#123b6b','#0c1f3f'])
mpl.rcParams.update({'font.size':7.5,'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','axes.labelcolor':INK,'text.color':INK,'xtick.color':INK,'ytick.color':INK,'axes.edgecolor':INK,'axes.linewidth':.6,'pdf.fonttype':42,'xtick.major.width':.6,'ytick.major.width':.6,'axes.labelsize':8})
filters=pd.read_csv(R/'UQ/data/filters.csv')
def table(c):
    f=c['f'];rows=[]
    for Z in range(c['Z'][0],c['Z'][1]+1):
        for N in range(c['N'][0],c['N'][1]+1):
            v,u,_=value(M26,f,Z,N)
            if v==v:
                o,uo,e=value(M20,f,Z,N,True);rows.append([Z,N,v,u,o,uo,e])
    d=pd.DataFrame(rows,columns=['Z','N','AME2026_keV','sigma_diag_keV','AME2020_keV','sigma2020_diag_keV','AME2020_extrapolated'])
    g=filters[(filters['filter']==('Roes' if f=='RoesP' else f))&(filters.axis==('p' if f=='RoesP' else 'pn' if f=='Vpn' else 'n'))]
    if not len(g):g=filters[filters['filter']==f]
    q=d.merge(g[['Z','N','measured','diag','LD9']],on=['Z','N'],how='left')
    assert q.measured.notna().all(),(f,q[q.measured.isna()])
    np.testing.assert_allclose(q.AME2026_keV,q.measured,atol=2e-3);np.testing.assert_allclose(q.sigma_diag_keV,q['diag'],atol=2e-3)
    d['LD9_keV']=q.LD9;d['plotted_keV']=d.AME2026_keV-(d.LD9_keV if c.get('minus') else 0)
    return d
def ticks(lo,hi,n=5):
    t=mpl.ticker.MaxNLocator(n,steps=[1,2,2.5,5,10]).tick_values(lo,hi);return [x for x in t if lo<=x<=hi]
def draw(name,c,check=None):
    d=table(c);f=c['f'];prot=f=='RoesP';half=.5 if f in('K','Abar') else 0
    d.insert(2,'x',(d.Z if prot else d.N)+half);d['y']=d.N if prot else d.Z
    d.to_csv(DAT/(name+'.csv'),index=False,float_format='%.6f')
    v=d.plotted_keV.to_numpy();lab=LAB[f]+(' $-$ LD9' if c.get('minus') else '')
    signed=v.min()<-.12*v.max()
    top=abs(v).max()
    norm=(AsinhNorm(c['w'],vmin=-top,vmax=top) if c.get('w') else Normalize(-top,top)) if signed else Normalize(0,top)
    cmap=DIV if signed else SEQ
    xl,yl=('$Z$','$N$') if prot else ('$N+1/2$' if half else '$N_0$' if f=='G' else '$N$','$Z$')
    x0,x1,y0,y1=d.x.min()-.5,d.x.max()+.5,d.y.min()-.5,d.y.max()+.5
    fig=plt.figure(figsize=(7.2,3.75))
    a=fig.add_axes([-.02,.385,.53,.615],projection='3d');a.set_proj_type('ortho');a.view_init(29,-59);a.set_box_aspect((1.25,1,.95),zoom=.93)
    for ax in (a.xaxis,a.yaxis,a.zaxis):
        ax.pane.fill=False;ax.pane.set_edgecolor('#c6d6dd');ax._axinfo['grid'].update(color='#dae3e9',linewidth=.45)
    lo,hi=min(0,v.min()),max(0,v.max())
    a.bar3d(d.x-.4,d.y-.4,np.minimum(v,0),.8,.8,abs(v),color=cmap(norm(v)),edgecolor='#425a6c',linewidth=.12,shade=False)
    pad=.04*(hi-lo);a.set(xlim=(x0,x1),ylim=(y0,y1),zlim=(lo-(pad if lo<0 else 0),hi+pad),zticks=ticks(lo,hi))
    a.xaxis.set_major_locator(mpl.ticker.MaxNLocator(5,integer=True));a.yaxis.set_major_locator(mpl.ticker.MaxNLocator(5,integer=True))
    a.tick_params(pad=-1.5,labelsize=7);a.set_xlabel(xl,labelpad=-3);a.set_ylabel(yl,labelpad=-3);a.set_zlabel(lab+' (keV)',labelpad=1)
    b=fig.add_axes([.565,.45,.42,.5]);b.set(xlim=(x0,x1),ylim=(y0,y1),ylabel=yl);b.set_xlabel(xl,labelpad=1,loc='right')
    for e in d.itertuples():b.add_patch(Rectangle((e.x-.5,e.y-.5),1,1,fc=cmap(norm(e.plotted_keV)),ec='white',lw=.4))
    b.xaxis.set_major_locator(mpl.ticker.MaxNLocator(7,integer=True));b.yaxis.set_major_locator(mpl.ticker.MaxNLocator(7,integer=True))
    for g in c['guide']:b.axvline(g,color=INK,ls=(0,(3,3)),lw=.7)
    if c.get('diag'):
        t=np.array([max(x0,y0),min(x1,y1)]);b.plot(t,t,color=INK,lw=.8)
        t=np.array([max(x0,y0+4),min(x1,y1+4)]);b.plot(t,t-4,color=INK,lw=.7,ls=(0,(1,1.5)))
    for z in c['pick']:
        q=d[d.y==z];b.add_patch(Rectangle((q.x.min()-.5,z-.5),q.x.max()-q.x.min()+1,1,ec=INK,fc='none',lw=.9))
    b.spines[['top','right']].set_visible(False)
    cb=fig.colorbar(mpl.cm.ScalarMappable(norm=norm,cmap=cmap),cax=fig.add_axes([.085,.345,.29,.014]),orientation='horizontal')
    if c.get('w'):
        r=[t for t in (100,500,2000) if t<top*.98];cb.set_ticks([-t for t in r[::-1]]+[0]+r);cb.ax.xaxis.set_major_formatter(mpl.ticker.StrMethodFormatter('{x:g}'));cb.ax.minorticks_off()
    else:cb.set_ticks(ticks(-top if signed else 0,top))
    cb.outline.set_linewidth(.4);cb.ax.tick_params(labelsize=7,pad=1,length=2)
    for j,z in enumerate(c['pick']):
        g=fig.add_axes([.085+.485*j,.115,.415,.165]);q=d[d.y==z].sort_values('x').set_index('x');q=q.reindex(np.arange(q.index.min(),q.index.max()+.1))
        for m in c['guide']:
            if q.index.min()-1<=m<=q.index.max()+1:g.axvline(m,ls='--',lw=.6,c='#65798c')
        if lo<0:g.axhline(0,c='#92a6b0',lw=.5)
        if not c.get('minus'):
            keep=q.sigma2020_diag_keV if c.get('compare') else q.sigma2020_diag_keV.where(q.AME2020_extrapolated==False)
            g.errorbar(q.index,q.AME2020_keV.where(keep.notna()),yerr=keep,color='#c2571f',ls=':' if c.get('compare') else '',marker='s',mfc='none',ms=5,mew=.7,lw=.9,elinewidth=.6,zorder=2)
            for k,s in (('WS4',dict(color='#2d7fb8',ls='--')),('BSkG4',dict(color='#3f8f5b',ls=':'))):
                w=[value(MOD[k],f,int(y),int(z))[0] if prot else value(MOD[k],f,z,int(y-half))[0] for y in q.index]
                g.plot(q.index,np.where(q.plotted_keV.notna(),w,np.nan),lw=.9,zorder=1,label=k,**s)
            if j==0:fig.legend(*g.get_legend_handles_labels(),loc='lower center',bbox_to_anchor=(.5,-.012),ncol=2,frameon=False,fontsize=7)
        if c.get('minus'):g.plot(q.index,q.AME2026_keV,color='#c2571f',ls='--',marker='s',mfc='white',ms=3,lw=.9)
        g.errorbar(q.index,q.plotted_keV,yerr=q.sigma_diag_keV,color=INK,lw=.9,capsize=1.5,elinewidth=.8,zorder=3)
        g.scatter(q.index,q.plotted_keV,c=q.plotted_keV,norm=norm,cmap=cmap,s=15,edgecolors=INK,lw=.5,zorder=4)
        g.margins(x=.03,y=.12);g.xaxis.set_major_locator(mpl.ticker.MaxNLocator(8,integer=True));g.yaxis.set_major_locator(mpl.ticker.MaxNLocator(4))
        g.set_xlabel(xl,labelpad=1.5);g.spines[['top','right']].set_visible(False)
        if j==0:g.set_ylabel(('(keV)' if c.get('minus') else lab+' (keV)'),labelpad=1,fontsize=7.5)
        g.set_title(f'$N={z}$' if prot else f'{EL[z]} ($Z={z}$)',loc='right',fontsize=8,pad=2)
    for t,x,y in (('a',.012,.945),('b',.515,.945),('c',.012,.305),('d',.515,.305)):fig.text(x,y,t,weight='bold',size=9.5)
    fig.savefig(FIG/(name+'.pdf'))
    if check:check(fig,name)
    plt.close(fig)
    return dict(figure=name,filter=f,n=len(d),min=v.min(),min_at=tuple(d.iloc[v.argmin()][['Z','N']].astype(int)),max=v.max(),max_at=tuple(d.iloc[v.argmax()][['Z','N']].astype(int)))
def main(names=(),check=None):
    s=pd.DataFrame([draw(k,c,check) for k,c in CASES.items() if not names or k in names]);print(s.to_string())
    if not names:s.to_csv(DAT/'summary.csv',index=False)
if __name__=='__main__':main(sys.argv[1:])
