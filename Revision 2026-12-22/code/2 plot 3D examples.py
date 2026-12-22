"""Draw the 18 supplemental three-dimensional examples (S1-S14, S21-S24) from AME2026.
Every value is recomputed here from the mass table and compared with UQ/data/filters.csv.
Run:  python "2 plot 3D examples.py"          all figures
      python "2 plot 3D examples.py" S06      one figure
Output: ../figures/S01.pdf ... and ../data for 3D figures/S01.csv ...
Every figure shows the same quantity in several styles: (a) columns, (b) one ridge per chain, (c) map with the
critical points named, (d) local peak or dip: value minus the mean of the two same-parity neighbours, (e,f) two chains with the four mass
models, (g,h) model minus AME2026.
How to change a figure: edit its line in CASES below (region, highlighted chains, colour width w, ticks).
Colours: PAL (one palette per quantity), DIV (signed values), DEP (departure map), MODEL (the four models)."""
import sys
from pathlib import Path
import numpy as np,pandas as pd,matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap,Normalize,AsinhNorm
from matplotlib.patches import Rectangle
from mpl_toolkits.mplot3d.art3d import Poly3DCollection,Line3DCollection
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
 S24=dict(f='D3',Z=(56,72),N=(88,110),pick=(62,63),guide=[]),
 K90=dict(f='K',Z=(54,66),N=(86,96),pick=(56,62),guide=[90]))      # main-text Fig. 12, English and Chinese
sys.path.insert(0,str(Path(__file__).resolve().parent))
from restyle import closed
INK='black';DIV=LinearSegmentedColormap.from_list('div',['#123b78','#1976b5','#70b8db','#f6f7f5','#f8b37c','#de552e','#981937'])
PAL={'D3':['#fff4d6','#fdcf6f','#f58b3a','#d13b55','#7b2382','#2c1258'],'gap':['#fbf7cf','#cfe07a','#6dbb6c','#1f8f83','#1d5a7a','#2b2355'],'Vpn':['#fdf0e8','#fbc0a4','#f0707f','#b9328d','#5c1b7c','#280f45']}
PAL={k:LinearSegmentedColormap.from_list(k,v) for k,v in PAL.items()}
DEP=LinearSegmentedColormap.from_list('dep',['#4a1470','#9a5bb0','#d9c1e0','#f7f7f5','#bfe0b8','#4da35a','#0d4f25'])
MODEL={'WS4':('#0072B2',(0,(4,1.5)),'^'),'HFB-27':('#D55E00',(0,(1,1.2)),'v'),'FRDM-2012':('#009E73','-.','D'),'BSkG4':('#CC79A7',(0,(6,1.5,1,1.5)),'P')}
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
    T={(z,n):w for z,n,w in zip(d.Z,d.N,d.AME2026_keV)};ax=(2,0) if f=='RoesP' else (0,2)
    d['LD9_keV']=q.LD9;d['plotted_keV']=d.AME2026_keV-(d.LD9_keV if c.get('minus') else 0)
    T={(z,n):w for z,n,w in zip(d.Z,d.N,d.plotted_keV)};d['departure_keV']=[w-(T.get((z-ax[0],n-ax[1]),np.nan)+T.get((z+ax[0],n+ax[1]),np.nan))/2 for (z,n),w in T.items()]
    return d
def ticks(lo,hi,n=5):
    t=mpl.ticker.MaxNLocator(n,steps=[1,2,2.5,5,10]).tick_values(lo,hi);return [x for x in t if lo<=x<=hi]
def critical(d,c,n=4):
    """Positions that stand out most: largest departure from the neighbours, or largest value near N=Z, kept apart from each other."""
    k=(d.plotted_keV if c.get('diag') else d.departure_keV).abs().fillna(0);o=[]
    for i in k.sort_values(ascending=False).index:
        if all(abs(d.x[i]-d.x[j])>2 or abs(d.y[i]-d.y[j])>max(3,.28*(d.y.max()-d.y.min())) for j in o):o.append(i)
        if len(o)==n:break
    return o
TEXT={'EN':('local peak or dip','model $-$ exp.'),'ZH':('局域峰或谷','模型 $-$ 实验')}
def draw(name,c,check=None,lang='EN'):
    plt.rcParams['font.family']=['Noto Sans CJK SC','DejaVu Sans'] if lang=='ZH' else 'DejaVu Sans';plt.rcParams['axes.unicode_minus']=False if lang=='ZH' else True
    d=table(c);f=c['f'];prot=f=='RoesP';half=.5 if f in('K','Abar') else 0
    d.insert(2,'x',(d.Z if prot else d.N)+half);d['y']=d.N if prot else d.Z
    for k in MODEL:d[k.replace('-','')+'_keV']=[value(MOD[k],f,z,n)[0] for z,n in zip(d.Z,d.N)]
    crit=critical(d,c);d['named_in_map']=d.index.isin(crit);d.to_csv(DAT/(name+'.csv'),index=False,float_format='%.6f')
    v=d.plotted_keV.to_numpy();lab=LAB[f]+(' $-$ LD9' if c.get('minus') else '');signed=v.min()<-.12*v.max();top=abs(v).max()
    if signed:norm,cmap=(AsinhNorm(c['w'],vmin=-top,vmax=top) if c.get('w') else Normalize(-top,top)),DIV
    else:norm,cmap=Normalize(*np.percentile(v,[2,98])),PAL[f]
    xl,yl=('$Z$','$N$') if prot else ('$N+1/2$' if half else '$N_0$' if f=='G' else '$N$','$Z$')
    x0,x1,y0,y1=d.x.min()-.5,d.x.max()+.5,d.y.min()-.5,d.y.max()+.5;lo,hi=min(0,v.min()),max(0,v.max());pad=.04*(hi-lo)
    fig=plt.figure(figsize=(7.2,7.9));I=lambda n:mpl.ticker.MaxNLocator(n,integer=True)
    for k,left in enumerate((-.02,.475)):          # (a) columns, (b) ridges
        a=fig.add_axes([left,.688,.53,.312],projection='3d');a.set_proj_type('ortho');a.view_init(29,-59) if k==0 else a.view_init(34,-68);a.set_box_aspect((1.25,1,.95),zoom=.93)
        for ax in (a.xaxis,a.yaxis,a.zaxis):ax.pane.fill=False;ax.pane.set_edgecolor('#d5dadd');ax._axinfo['grid'].update(color='#e4e7e9',linewidth=.45)
        if k==0:a.bar3d(d.x-.4,d.y-.4,np.minimum(v,0),.8,.8,abs(v),color=cmap(norm(v)),edgecolor='#4a4a4a',linewidth=.12,shade=False)
        else:
            a.computed_zorder=False                   # drawn from back to front, so that near chains cover far ones
            for o,z in enumerate(sorted(d.y.unique(),reverse=True)):
                q=d[d.y==z].sort_values('x');main=z in c['pick']
                for _,g in q.groupby((q.x.diff()!=1).cumsum()):
                    if len(g)<2:continue
                    P=[(g.x.iloc[0],z,0),*zip(g.x,g.y,g.plotted_keV),(g.x.iloc[-1],z,0)]
                    a.add_collection3d(Poly3DCollection([P],fc='#ffd98f' if main else '#fbfbfa',ec='none',alpha=.92 if main else .8,zorder=10+2*o))
                    S=np.array(list(zip(g.x,g.y,g.plotted_keV)));seg=np.stack([S[:-1],S[1:]],1)
                    a.add_collection3d(Line3DCollection(seg,colors=cmap(norm((S[:-1,2]+S[1:,2])/2)) if not main else [INK]*len(seg),lw=1.5 if main else 1.1,zorder=11+2*o))
        a.set(xlim=(x0,x1),ylim=(y0,y1),zlim=(lo-(pad if lo<0 else 0),hi+pad),zticks=ticks(lo,hi))
        a.xaxis.set_major_locator(I(5));a.yaxis.set_major_locator(I(5));a.tick_params(pad=-1.5,labelsize=7);a.set_xlabel(xl,labelpad=-3);a.set_ylabel(yl,labelpad=-3);a.set_zlabel(lab+' (keV)',labelpad=1)
    w=d.departure_keV.abs().max();dn=AsinhNorm(.1*w,vmin=-w,vmax=w)
    for k,(left,col,nm,cm,t) in enumerate(((.075,'plotted_keV',norm,cmap,lab+' (keV)'),(.565,'departure_keV',dn,DEP,TEXT[lang][0]))):   # (c) values, (d) departures
        b=fig.add_axes([left,.415,.355,.25]);b.set(xlim=(x0,x1),ylim=(y0,y1),ylabel=yl);b.set_xlabel(xl,labelpad=1)
        for e in d.itertuples():
            q=getattr(e,col);b.add_patch(Rectangle((e.x-.5,e.y-.5),1,1,fc=cm(nm(q)) if q==q else '#e3e5e7',ec='white',lw=.35))
        b.xaxis.set_major_locator(I(7));b.yaxis.set_major_locator(I(7));closed(b)
        for g in c['guide']:b.axvline(g,color=INK,ls=(0,(3,3)),lw=.7)
        if c.get('diag'):
            for s,ls in ((0,'-'),(4,(0,(1,1.5)))):q=np.array([max(x0,y0+s),min(x1,y1+s)]);b.plot(q,q-s,color=INK,lw=.75,ls=ls)
        for z in c['pick']:q=d[d.y==z];b.add_patch(Rectangle((q.x.min()-.5,z-.5),q.x.max()-q.x.min()+1,1,ec=INK,fc='none',lw=.9))
        for i in crit:b.add_patch(Rectangle((d.x[i]-.5,d.y[i]-.5),1,1,ec='#00c2d1',fc='none',lw=1.5,zorder=5))
        if k==0:                                    # names in the empty corners: left column of text outside the data
            for r,i in enumerate(sorted(crit,key=lambda i:-d.y[i])):
                nuc=f"$^{{{int(d.Z[i]+d.N[i])}}}${EL[int(d.Z[i])]}" if not (half or f=='G') else f"{EL[int(d.Z[i])]}, {d.x[i]:g}"
                b.annotate(nuc,(d.x[i],d.y[i]),xytext=(9 if d.x[i]<x0+2 else -7 if d.x[i]>x1-2 else 0,8 if d.y[i]<y1-2 else -8),textcoords='offset points',ha='center',va='center',fontsize=7,zorder=7,bbox=dict(boxstyle='round,pad=.12',fc='white',ec='#00c2d1',lw=.6,alpha=.93))
        cb=fig.colorbar(mpl.cm.ScalarMappable(norm=nm,cmap=cm),cax=fig.add_axes([left+.365,.415,.011,.25]),extend='both' if k==0 and not signed else 'neither')
        if isinstance(nm,AsinhNorm):
            m=nm.vmax;q=[x for x in (20,50,100,200,500,1000,2000,5000) if .06*m<x<.97*m][::2][-3:];cb.set_ticks([-x for x in q[::-1]]+[0]+q);cb.ax.yaxis.set_major_formatter(mpl.ticker.StrMethodFormatter('{x:g}'));cb.ax.minorticks_off()
        else:cb.ax.yaxis.set_major_locator(mpl.ticker.MaxNLocator(5))
        cb.outline.set_linewidth(.4);cb.ax.tick_params(labelsize=7,pad=1,length=2);cb.ax.set_title('keV',fontsize=7,pad=3);b.set_title(t.replace(' (keV)',''),loc='left',fontsize=8,pad=3)
    for j,z in enumerate(c['pick']):                # (e,f) chains, (g,h) model minus AME2026
        q=d[d.y==z].sort_values('x').set_index('x');q=q.reindex(np.arange(q.index.min(),q.index.max()+.1))
        g=fig.add_axes([.085+.49*j,.212,.415,.145]);h=fig.add_axes([.085+.49*j,.078,.415,.115],sharex=g)
        for u in (g,h):
            for m in c['guide']:
                if q.index.min()-1<=m<=q.index.max()+1:u.axvline(m,ls='--',lw=.6,c='#8a8f94')
            closed(u)
        if lo<0:g.axhline(0,c='#b5babd',lw=.5)
        h.axhline(0,c=INK,lw=.8);h.fill_between(q.index,-q.sigma_diag_keV,q.sigma_diag_keV,color='#9aa0a6',alpha=.5,lw=0)
        sub=q.LD9_keV if c.get('minus') else 0
        old=(q.AME2020_keV-sub) if c.get('compare') else (q.AME2020_keV-sub).where(q.AME2020_extrapolated==False)
        g.errorbar(q.index,old,yerr=q.sigma2020_diag_keV.where(old.notna()),color='#6f757a',ls=':' if c.get('compare') else '',marker='s',mfc='none',ms=5,mew=.7,lw=.9,elinewidth=.6,zorder=2,label='AME2020')
        for k,(col,ls,mk) in MODEL.items():
            w=q[k.replace('-','')+'_keV'];g.plot(q.index,w-sub,lw=.95,color=col,ls=ls,zorder=3,label=k);h.plot(q.index,w-q.AME2026_keV,lw=.8,color=col,ls=ls,marker=mk,ms=2.6,mew=0,zorder=3)
        g.errorbar(q.index,q.plotted_keV,yerr=q.sigma_diag_keV,color='black',lw=1.2,capsize=1.5,elinewidth=.8,marker='o',ms=3.2,zorder=4,label='AME2026')
        n=q.index[q.named_in_map==True];g.plot(n,q.plotted_keV[n],ls='',marker='o',ms=6.5,mfc='none',mec='#00a7b5',mew=1.4,zorder=5)
        g.margins(x=.03,y=.1);h.margins(y=.1);g.xaxis.set_major_locator(I(8));g.yaxis.set_major_locator(mpl.ticker.MaxNLocator(4));h.yaxis.set_major_locator(mpl.ticker.MaxNLocator(4));g.tick_params(labelbottom=False);h.set_xlabel(xl,labelpad=1.5)
        if j==0:g.set_ylabel(lab+(' (keV)' if not c.get('minus') else ''),labelpad=1,fontsize=7.5);h.set_ylabel(TEXT[lang][1],labelpad=1,fontsize=7);H=g.get_legend_handles_labels()
        g.set_title(f'$N={z}$' if prot else f'{EL[z]} ($Z={z}$)',loc='right',fontsize=8,pad=2)
    o=[H[1].index(k) for k in ('AME2026','AME2020',*MODEL)];fig.legend([H[0][i] for i in o],[H[1][i] for i in o],loc='lower center',bbox_to_anchor=(.5,-.006),ncol=6,frameon=False,fontsize=7.5)
    for t,x,y in (('a',.012,.975),('b',.515,.975),('c',.012,.668),('d',.512,.668),('e',.03,.361),('f',.527,.361),('g',.03,.196),('h',.527,.196)):fig.text(x,y,f'({t})',size=9)
    fig.savefig(FIG/(name+(f'_{lang}' if name=='K90' else '')+'.pdf'))
    if check:check(fig,name)
    plt.close(fig)
    return dict(figure=name,filter=f,n=len(d),min=v.min(),min_at=tuple(d.iloc[v.argmin()][['Z','N']].astype(int)),max=v.max(),max_at=tuple(d.iloc[v.argmax()][['Z','N']].astype(int)))
def main(names=(),check=None):
    s=pd.DataFrame([draw(k,c,check) for k,c in CASES.items() if not names or k in names])
    if not names or 'K90' in names:draw('K90',CASES['K90'],check,'ZH');print(s.to_string())
    if not names:s.to_csv(DAT/'summary.csv',index=False)
if __name__=='__main__':main(sys.argv[1:])
