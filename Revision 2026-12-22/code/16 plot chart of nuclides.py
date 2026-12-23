"""Whole chart of nuclides with magnified regions: Figs. S27-S34, shared by the English and Chinese paper.
S27 neutron and proton shell gaps minus the liquid drop LD9, S28 the same landscape in 3D together with the p-n interaction,
S29 pairing staggering and p-n interaction, S30 what AME2026 changed, S31 model errors of the neutron gap,
S32 neutron and proton pairing gaps with their dependence on neutron excess, S33 unmeasured masses that would separate the models, S34 p-n interaction minus LD9.
Run:  python "16 plot chart of nuclides.py"        all            python "16 plot chart of nuclides.py" S30    one figure
Inputs: LD2026/input/mass_1.mas26 and .mas20, ../../UQ/data/filters.csv (LD9 values), ../inputs/model_masses.csv.
Output: ../figures/S27.pdf ..., ../data for the whole chart/S27.csv ... (every cell), ../results/whole chart numbers.json (numbers quoted in the text).
To magnify another region edit the lists ZOOM: title, first and last N, first and last Z. Colors are in colors.py, shell lines in guides.py."""
import json,runpy,sys
from pathlib import Path
import numpy as np,pandas as pd,matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import AsinhNorm,LogNorm
H=Path(__file__).resolve().parent;sys.path.insert(0,str(H))
from restyle import closed
import guides
from colors import DIV,PAL
P=runpy.run_path(str(H/'2 plot 3D examples.py'));M26,M20,EL,value,MOD=(P[k] for k in('M26','M20','EL','value','MOD'))
B=H.parent;FIG=B/'figures';DAT=B/'data for the whole chart';DAT.mkdir(exist_ok=True);JS=B/'results/whole chart numbers.json'
GP={(-2,0):1,(0,0):-2,(2,0):1};nuc=lambda Z,N:f'$^{{{Z+N}}}${EL[Z]}'
def lin(m,k,Z,N):
    x=[(w,m.get((Z+a,N+b))) for (a,b),w in k.items()]
    if any(v is None or v[2] for _,v in x):return np.nan,np.nan
    return sum(w*v[0] for w,v in x),sum((w*v[1])**2 for w,v in x)**.5
def val(f,Z,N,m=M26):return lin(m,GP,Z,N) if f=='gap_p' else value(m,f,Z,N)[:2]
def table(f):
    """One quantity for every nuclide; for the gaps also the LD9 value of the checked filter table."""
    d=pd.DataFrame([(Z,N,*val(f,Z,N)) for Z,N in M26],columns=['Z','N','value_keV','sigma_diag_keV']).dropna().sort_values(['Z','N'],ignore_index=True)
    if f in('gap','gap_p'):
        g=pd.read_csv(B.parent/'UQ/data/filters.csv');g=g[(g['filter']=='gap')&(g.axis==('n' if f=='gap' else 'p'))].dropna(subset=['LD9'])
        d=d.merge(g[['Z','N','measured','LD9']],on=['Z','N']);np.testing.assert_allclose(d.value_keV,d.measured,atol=2e-3);d=d.drop(columns='measured').rename(columns={'LD9':'LD9_keV'});d['plotted_keV']=d.value_keV-d.LD9_keV
    else:d['plotted_keV']=d.value_keV
    return d
def grid(z,n,v):
    g=np.full((120,180),np.nan);g[np.asarray(z,int),np.asarray(n,int)]=v;return np.ma.masked_invalid(g)
E_=np.arange(181)-.5;EZ=np.arange(121)-.5
KNOWN=grid(*zip(*M26),1.);LIM={n:(min(Z for Z,N in M26 if N==n),max(Z for Z,N in M26 if N==n)) for n in(20,28,50,82,126)};LIZ={z:(min(N for Z,N in M26 if Z==z),max(N for Z,N in M26 if Z==z)) for z in(20,28,50,82)}
def cells(ax,g,cm,nm,edge=0,box=None):
    n0,n1,z0,z1=box or (0,179,0,119);c=(slice(z0,z1+1),slice(n0,n1+1));e,z=E_[n0:n1+2],EZ[z0:z1+2]
    ax.pcolormesh(e,z,KNOWN[c],cmap=mpl.colors.ListedColormap(['#dfe3e6']),zorder=1,rasterized=False,linewidth=0)
    return ax.pcolormesh(e,z,g[c],cmap=cm,norm=nm,zorder=2,linewidth=edge,edgecolor='white' if edge else 'face')
def closures(ax,size=6.4):
    """Closed shells: short dashed lines and numbers outside the chart, so that no cell is covered."""
    kw=dict(ls=guides.STYLE['C'],lw=.8,color='#4d545a',zorder=.6)
    for n,(a,b) in LIM.items():
        low=a<14;ax.plot([n,n],[max(a-6,1),a-.6],**kw);ax.plot([n,n],[b+.6,b+6],**kw);ax.text(n,b+6.8 if low else a-6.8,str(n),ha='center',va='bottom' if low else 'top',fontsize=size)
    for z,(a,b) in LIZ.items():
        ax.plot([a-(4.6 if a<18 else 7),a-.6],[z,z],**kw);ax.plot([b+.6,b+7],[z,z],**kw);ax.text(a-(5.2 if a<18 else 8),z,str(z),ha='right',va='center',fontsize=size)
SPOT=((.05,.655,.15,.26),(.25,.655,.15,.26),(.585,.085,.165,.29),(.79,.085,.165,.38))
def chart(fig,rect,g,cm,nm,zoom,letter,title,ticks,ext='both',unit='keV'):
    ax=fig.add_axes(rect);cells(ax,g,cm,nm);ax.set(xlim=(0,162),ylim=(0,112),ylabel='$Z$');ax.set_xlabel('$N$',labelpad=1);closed(ax);closures(ax)
    ax.text(0,1.02,f'({letter})',transform=ax.transAxes,fontsize=9,va='bottom');ax.set_title(title,fontsize=8,loc='center',pad=4)
    c=fig.colorbar(mpl.cm.ScalarMappable(norm=nm,cmap=cm),cax=fig.add_axes([rect[0]+rect[2]+.012,rect[1],.013,rect[3]]),extend=ext);c.set_ticks(ticks);c.ax.yaxis.set_major_formatter(mpl.ticker.StrMethodFormatter('{x:g}'));c.ax.minorticks_off();c.ax.tick_params(labelsize=7,length=2,pad=1.5);c.outline.set_linewidth(.5);c.ax.set_title(unit,fontsize=7,pad=8)
    for (t,n0,n1,z0,z1),s in zip(zoom,SPOT):
        q=ax.inset_axes(s,zorder=6);cells(q,g,cm,nm,.25,(n0,n1,z0,z1));q.set(xlim=(n0-.5,n1+.5),ylim=(z0-.5,z1+.5));closed(q);q.tick_params(labelsize=6,pad=1.5,length=2)
        for a in(q.xaxis,q.yaxis):a.set_major_locator(mpl.ticker.MaxNLocator(4,integer=True,min_n_ticks=3))
        X,up=-9,False
        for n,k,p,r in guides.marks('N',n0,n1,(z0,z1)):
            for x in(n-.5,n+.5):guides.line(q,x,k,None,'black',(p-.5,r+.5),True,4)
            f=(n-n0+.5)/(n1-n0+1);up=f-X<.17 and not up;X=f;top=1.02+(.065 if up else 0)        # close neighbors: second row
            q.text(n,top,guides.text(n,k),transform=q.get_xaxis_transform(),ha='center',va='bottom',fontsize=5.8)
        for z,k,p,r in guides.marks('Z',z0,z1,(n0,n1)):
            for y in(z-.5,z+.5):
                l=q.plot([p-.5,r+.5],[y,y],ls=guides.STYLE[k],lw=guides.WIDTH[k],color='black',zorder=4,scalex=False,scaley=False)[0];l.set_path_effects([guides.withStroke(linewidth=guides.WIDTH[k]+1.1,foreground='white')])
            q.text(1.02,z,str(z),transform=q.get_yaxis_transform(),ha='left',va='center',fontsize=5.8)
        q.text(.5,1.165,t,transform=q.transAxes,ha='center',va='bottom',fontsize=7)
        r=ax.indicate_inset_zoom(q,edgecolor='#00808c',alpha=1,lw=.8)
        for l in getattr(r,'connectors',r[1] if isinstance(r,tuple) else []) or []:l.set(lw=.5,color='#00808c',alpha=.6)
    return ax
def names(ax,q,step=6.2):
    """Write the nuclides q (with Z and N) beside the chart, on the nearer side, with thin leaders."""
    q=list(q);zs=lambda N:[Z for Z,n in M26 if n==N];up=sorted([r for r in q if max(zs(r.N))-r.Z<r.Z-min(zs(r.N))],key=lambda r:(r.Z,r.N));lo=sorted([r for r in q if r not in up],key=lambda r:r.Z)
    for s,L in((-1,up),(1,lo)):
        last=-99
        for r in L:
            ty=max(r.Z-s*(17 if s>0 else 20),last+step);last=ty
            ax.annotate(nuc(r.Z,r.N),(r.N,r.Z),(max(r.N+s*17,7),ty),fontsize=6.8,ha='left' if s>0 else 'right',va='center',arrowprops=dict(arrowstyle='-',lw=.6,color='#3b4247',shrinkA=1.5,shrinkB=0,relpos=(0 if s>0 else 1,.5)),zorder=7)
def done(fig,n,check):
    fig.savefig(FIG/f'{n}.pdf')
    if check:check(fig,n)
    plt.close(fig)
def save(n,**d):pd.concat([x.assign(panel=p) for p,x in d.items()]).to_csv(DAT/f'{n}.csv',index=False,float_format='%.4f')
def S27(check):
    a,b=table('gap'),table('gap_p');nm=AsinhNorm(300,vmin=-4000,vmax=4000);t=[-4000,-1000,-300,0,300,1000,4000];fig=plt.figure(figsize=(7.2,8.5))
    chart(fig,[.065,.545,.845,.42],grid(a.Z,a.N,a.plotted_keV),DIV,nm,[('K to Ni',26,42,17,30),('Kr to Mo',50,64,34,44),('Nd to Hf',88,110,58,74),('Cm to Rf',145,158,94,104)],'a',r'neutron shell gap $\delta_{2n}$ $-$ LD9',t)
    chart(fig,[.065,.045,.845,.42],grid(b.Z,b.N,b.plotted_keV),DIV,nm,[('O to Ca',12,28,8,22),('Se to Tc',44,60,33,45),('Ba to Dy',76,92,55,68),('Pu to Rf',145,158,94,104)],'b',r'proton shell gap $\delta_{2p}$ $-$ LD9',t)
    save('S27',a=a,b=b);h=a[a.Z>=8];cl=h.N.isin([28,50,82,126]);d=h[(h.plotted_keV<0)&(h.Z>=30)].nsmallest(8,'plotted_keV')
    done(fig,'S27',check);p=b[(b.Z==39)&(b.N==56)].iloc[0]
    g=lambda D,Z,N:D[(D.Z==Z)&(D.N==N)].iloc[0]
    q={}
    for k,D,Z,N in(('sn132',a,50,82),('pb208',a,82,126),('ni78',a,28,50),('ca52',a,20,32),('y98',a,39,59),('zr99',a,40,59),('pm150',a,61,89),('dy164',a,66,98),('fm252',a,100,152),('pSn132',b,50,82),('pPb208',b,82,126),('pZr90',b,40,50),('pY95',b,39,56),('pGd146',b,64,82),('pFm252',b,100,152),('pSi34',b,14,20)):
        r=D[(D.Z==Z)&(D.N==N)]
        if len(r):r=r.iloc[0];q[k]=(round(r.value_keV),round(max(r.sigma_diag_keV,1)),round(r.plotted_keV))
    return dict(n_gap=len(a),p_gap=len(b),closure_mean=round(h[cl].plotted_keV.mean()),deep=[(nuc(int(r.Z),int(r.N)),round(r.plotted_keV)) for r in d.itertuples()],spot=q,
        z64={int(N):(int(x.loc[x.plotted_keV.idxmax(),'Z']),round(x.plotted_keV.max())) for N,x in b[b.Z.between(60,68)&b.N.between(78,90)].groupby('N')},z40={int(N):(int(x.loc[x.plotted_keV.idxmax(),'Z']),round(x.plotted_keV.max())) for N,x in b[b.Z.between(36,44)&b.N.between(48,62)].groupby('N')},z82={int(N):round(x) for N,x in b[b.Z==82].set_index('N').plotted_keV.items() if N%4==0})
def S28(check):
    from matplotlib.colors import LightSource
    a=table('gap');v=table('Vpn');a=a[a.Z>=10];v=v[v.Z>=16];fig=plt.figure(figsize=(7.2,8.3))
    for y,d,cm,nm,zl,lab,t,l in((.50,a,DIV,AsinhNorm(300,vmin=-4000,vmax=4000),(-1500,5000),r'$\delta_{2n}$ $-$ LD9 (keV)','neutron shell gap','a'),(.0,v,PAL['Vpn'],LogNorm(100,1500),(0,2000),r'$\delta V_{pn}$ (keV)','proton-neutron interaction','b')):
        ax=fig.add_axes([-.02,y-.012,1.0,.53],projection='3d',computed_zorder=False);h=np.clip(d.plotted_keV,*zl);o=np.argsort(-(d.Z*1.5-d.N*.55).to_numpy());d,h=d.iloc[o],h.to_numpy()[o]
        ax.bar3d(d.N-.5,d.Z-.5,np.minimum(h,0),1,1,np.abs(h),color=cm(nm(np.clip(d.plotted_keV,nm.vmin,nm.vmax))),shade=True,lightsource=LightSource(225,50),linewidth=0,zsort='average',zorder=2)
        for n,(p,r) in list(LIM.items())[2:]:ax.plot([n,n],[p-9,p-1],[0,0],color='#4d545a',lw=.9,ls='--',zorder=3);ax.text(n,p-13,0,str(n),fontsize=7,ha='center',va='center',zorder=5)
        ax.set(xlim=(5,162),ylim=(5,108),zlim=zl,xlabel='$N$',ylabel='$Z$',zlabel=lab);ax.set_box_aspect((2.1,1.45,.75),zoom=1.0);ax.view_init(36,-62);ax.tick_params(labelsize=7,pad=0);ax.set_zticks([x for x in((0,2000,4000) if l=='a' else(0,500,1000,1500,2000))])
        for p in(ax.xaxis,ax.yaxis,ax.zaxis):p.pane.set_facecolor('white');p.pane.set_edgecolor('#c9ced2');p._axinfo['grid'].update(color='#e3e7ea',linewidth=.5)
        ax.zaxis.labelpad=4;fig.text(.03,y+.465,f'({l})',fontsize=9);fig.text(.075,y+.465,t,fontsize=8)
        c=fig.colorbar(mpl.cm.ScalarMappable(norm=nm,cmap=cm),cax=fig.add_axes([.10,y+.40,.24,.010]),orientation='horizontal',extend='both' if l=='a' else 'both');c.set_ticks([-4000,-300,0,300,4000] if l=='a' else[100,300,1000]);c.ax.xaxis.set_major_formatter(mpl.ticker.StrMethodFormatter('{x:g}'));c.ax.minorticks_off();c.ax.tick_params(labelsize=7,length=2,pad=1.5);c.outline.set_linewidth(.5)
    save('S28',a=a,b=v);done(fig,'S28',check);return dict(cut_gap=int((~a.plotted_keV.between(-1500,5000)).sum()),cut_vpn=int((~v.plotted_keV.between(0,2000)).sum()))
def S29(check):
    a,v=table('D3'),table('Vpn');a=a[a.Z>=2];fig=plt.figure(figsize=(7.2,8.5))
    chart(fig,[.065,.545,.845,.42],grid(a.Z,a.N,a.plotted_keV),PAL['D3'],LogNorm(300,4000),[('Ar to Ni',18,32,18,30),('Y to I',44,58,39,53),('Nd to Yb',88,104,58,71),('Pt to Ra',118,132,77,89)],'a',r'three-point staggering $\Delta^{(3)}_n$',[300,500,1000,2000,4000])
    chart(fig,[.065,.045,.845,.42],grid(v.Z,v.N,v.plotted_keV),PAL['Vpn'],LogNorm(100,1500),[('S to Br',16,36,16,36),('Cd to Ce',72,90,47,60),('Sm to Hf',84,110,61,73),('Pt to Ra',118,134,77,89)],'b',r'proton-neutron interaction $\delta V_{pn}$',[100,200,500,1000])
    save('S29',a=a,b=v);done(fig,'S29',check);g=lambda d,Z,N:(lambda r:(round(r.value_keV,1),round(r.sigma_diag_keV,1)))(d[(d.Z==Z)&(d.N==N)].iloc[0])
    nz=v[(v.N==v.Z)&(v.Z%2==0)&v.Z.between(16,40)];w=v[(v.N==v.Z+4)&(v.Z%2==0)&v.Z.between(16,40)]
    return dict(n_d3=len(a),n_vpn=len(v),lowest=[(nuc(int(r.Z),int(r.N)),round(r.value_keV,1),round(r.sigma_diag_keV,1)) for r in v.nsmallest(3,'value_keV').itertuples()],closure_d3={n:round(a[(a.N==n)&(a.Z>=n*.45)].value_keV.median()) for n in(28,50,82,126)},nz_even=round(nz.value_keV.mean()),nz_n=len(nz),nz4_even=round(w.value_keV.mean()),nz4_n=len(w),vpb=[g(v,82,126),g(v,82,128),g(v,84,126),g(v,84,128)],quad={k:(round(x.value_keV.mean()),len(x)) for k,x in(('below both',v[v.Z.between(77,82)&v.N.between(119,126)]),('above both',v[v.Z.between(83,88)&v.N.between(127,132)]),('Z below, N above',v[v.Z.between(77,82)&v.N.between(127,132)]),('Z above, N below',v[v.Z.between(83,88)&v.N.between(119,126)]))})
def S30(check):
    both=pd.DataFrame([(Z,N,v[0]-M20[(Z,N)][0],v[1],M20[(Z,N)][1]) for (Z,N),v in M26.items() if not v[2] and (Z,N) in M20 and not M20[(Z,N)][2]],columns=['Z','N','change_keV','sigma2026_keV','sigma2020_keV'])
    both=both[both.sigma2020_keV>0];both['change_over_sigma2020']=both.change_keV/both.sigma2020_keV;both['sigma_ratio']=both.sigma2026_keV/both.sigma2020_keV
    new=pd.DataFrame([(Z,N,v[0],v[1]) for (Z,N),v in M26.items() if not v[2] and ((Z,N) not in M20 or M20[(Z,N)][2])],columns=['Z','N','mass_excess_keV','sigma2026_keV'])
    fig=plt.figure(figsize=(7.2,8.5));r=both.sigma_ratio.clip(.01,100).where(both.sigma2026_keV>0)
    top=both[(both.change_over_sigma2020.abs()>6)&(both.Z>=20)];K=mpl.colors.ListedColormap(['black'])
    cr=mpl.colors.LinearSegmentedColormap.from_list('ratio',[(0,'#0b3c6f'),(.33,'#2b8cbe'),(.66,'#a8d5e2'),(.985,'#f7eba8'),(1,'#f7eba8')])
    for y,g,cm,nm,t,l,tk,u in((.545,both.change_over_sigma2020,DIV,AsinhNorm(1,vmin=-30,vmax=30),r'change of the mass excess divided by the AME2020 uncertainty','a',[-30,-10,-3,-1,0,1,3,10,30],''),(.045,r,cr,LogNorm(.01,1),r'AME2026 uncertainty divided by the AME2020 uncertainty','b',[.01,.03,.1,.3,1],'')):
        ax=chart(fig,[.065,y,.845,.42],grid(both.Z,both.N,g),cm,nm,[],l,t,tk,unit=u)
        ax.pcolormesh(E_,EZ,grid(new.Z,new.N,1.),cmap=K,zorder=3,linewidth=0);ax.legend(handles=[mpl.patches.Patch(fc='black',label='no measured mass in AME2020'),mpl.patches.Patch(fc='#dfe3e6',label='extrapolated or without uncertainty')],loc='upper left',frameon=False,fontsize=7,handlelength=1,handleheight=1)
        if l=='a':
            names(ax,top.itertuples())
    save('S30',both=both,new=new);done(fig,'S30',check);p=both.change_over_sigma2020.abs()
    f=lambda q:(nuc(int(q.Z),int(q.N)),round(q.change_keV,1),round(q.sigma2020_keV,1),round(q.change_over_sigma2020,1))
    bl=lambda a,b,c,d:(lambda q:(len(q),int((q.change_keV<0).sum()),round(q.change_keV.median(),1),round(q.change_over_sigma2020.median(),2)))(both[both.Z.between(a,b)&both.N.between(c,d)])
    return dict(both=len(both),new=len(new),region_rare_earth=bl(60,66,83,92),region_ni=bl(26,29,28,38),gt1=int((p>1).sum()),gt3=int((p>3).sum()),half=int((both.sigma_ratio<.5).sum()),tenth=int((both.sigma_ratio<.1).sum()),worse=int((both.sigma_ratio>1.05).sum()),top=[f(q) for q in both.reindex(p.sort_values(ascending=False).index).head(12).itertuples()],labelled=[nuc(q.Z,q.N) for q in top.itertuples()])
def S31(check):
    a=table('gap');a=a[a.Z>=8];fig=plt.figure(figsize=(7.2,6.3));nm=AsinhNorm(200,vmin=-3000,vmax=3000);o={};D={}
    for i,(k,m) in enumerate(MOD.items()):
        d=a[['Z','N','value_keV','sigma_diag_keV']].copy();d['model_keV']=[val('gap',Z,N,m)[0] for Z,N in zip(d.Z,d.N)];d=d.dropna();d['plotted_keV']=d.model_keV-d.value_keV;D[k]=d
        ax=fig.add_axes([.06+.45*(i%2),.565-.475*(i//2),.395,.385]);cells(ax,grid(d.Z,d.N,d.plotted_keV),DIV,nm);ax.set(xlim=(-7,162),ylim=(-3,112));closed(ax);closures(ax,6);ax.set_xlabel('$N$',labelpad=1)
        if i%2==0:ax.set_ylabel('$Z$')
        c=d.N.isin([28,50,82,126]);e=d.plotted_keV;s=lambda q:round((q**2).mean()**.5);w=d.N.between(58,61)&d.Z.between(37,42)|d.N.between(88,91)&d.Z.between(56,66)
        o[k]=dict(n=len(d),rms=s(e),closure=round(e[c].mean()),n_closure=int(c.sum()),closure_rms=s(e[c]),deformation=s(e[w]),n_deformation=int(w.sum()));ax.text(0,1.02,f'({"abcd"[i]})',transform=ax.transAxes,fontsize=9,va='bottom');ax.set_title(k,fontsize=8,pad=4);ax.text(.97,.05,f'rms {o[k]["rms"]} keV',transform=ax.transAxes,ha='right',fontsize=7)
    c=fig.colorbar(mpl.cm.ScalarMappable(norm=nm,cmap=DIV),cax=fig.add_axes([.925,.09,.014,.86]),extend='both');c.set_ticks([-3000,-1000,-300,-100,0,100,300,1000,3000]);c.ax.yaxis.set_major_formatter(mpl.ticker.StrMethodFormatter('{x:g}'));c.ax.minorticks_off();c.ax.tick_params(labelsize=6.5,length=2,pad=1,labelleft=False,labelright=True);c.outline.set_linewidth(.5);c.ax.set_title('keV',fontsize=7,pad=8)
    save('S31',**D);done(fig,'S31',check);return o
def S32(check):
    sg=lambda Z:.5 if Z%2==0 else -.5
    n=table('D3');n=n[(n.N%2==1)&(n.Z>=8)].copy()
    p=pd.DataFrame([(Z,N,*lin(M26,{(-1,0):sg(Z),(0,0):-2*sg(Z),(1,0):sg(Z)},Z,N)) for Z,N in M26 if Z%2==1 and Z>=8],columns=['Z','N','value_keV','sigma_diag_keV']).dropna().sort_values(['Z','N'],ignore_index=True)
    fig=plt.figure(figsize=(7.2,8.5));nm=LogNorm(400,3000);o={};rng=np.random.default_rng(20261223);near=[m+k for m in(8,20,28,50,82,126) for k in(-1,1)]
    for y,d,own,oth,l,t,yl in((.545,n,'N','Z','a',r'neutron pairing gap $\Delta^{(3)}_n$, odd $N$',r'$\Delta^{(3)}_n A^{1/3}$ (MeV)'),(.045,p,'Z','N','b',r'proton pairing gap $\Delta^{(3)}_p$, odd $Z$',r'$\Delta^{(3)}_p A^{1/3}$ (MeV)')):
        d['plotted_keV']=d.value_keV;A=d.Z+d.N;d['I']=(d.N-d.Z)/A;d['scaled_MeV']=d.value_keV*A**(1/3)/1000;d['in_fit']=(d.Z>=20)&(d.N>d.Z+2)&~d[own].isin(near)
        ax=chart(fig,[.065,y,.845,.42],grid(d.Z,d.N,d.value_keV),PAL['D3'],nm,[],l,t,[400,600,1000,2000,3000]);q=ax.inset_axes([.655,.12,.32,.40]);closed(q);q.tick_params(labelsize=6.5,length=2,pad=1.5)
        for r,(c,mk,lb) in enumerate((('#0072B2','o',f'even ${oth}$'),('#D55E00','^',f'odd ${oth}$'))):
            e=d[d.in_fit&(d[oth]%2==r)];q.plot(e.I,e.scaled_MeV,mk,ms=1.7,color=c,alpha=.45,mew=0,label=lb);fit=lambda e:np.linalg.lstsq(np.c_[np.ones(len(e)),-e.I**2],e.scaled_MeV,rcond=None)[0]
            f=fit(e);G=[g for _,g in e.groupby(own)];bs=np.array([fit(pd.concat([G[i] for i in rng.integers(0,len(G),len(G))])) for _ in range(1000)]).std(0,ddof=1);x=np.linspace(0,e.I.max(),80);q.plot(x,f[0]-f[1]*x**2,color=c,lw=1.6);k=('n' if own=='N' else 'p')+('even' if r==0 else 'odd')
            o[k]=dict(n=len(e),a=[round(f[0],2),round(max(bs[0],.01),2)],b=[round(f[1],1),round(bs[1],1)],mean=round(e.value_keV.mean()))
        q.set(ylim=(0,8.8),xlim=(0,.27));q.set_xlabel('$(N-Z)/A$',fontsize=7,labelpad=1);q.set_ylabel(yl,fontsize=7,labelpad=2);q.legend(frameon=False,fontsize=6.5,loc='upper right',ncol=2,handletextpad=.2,columnspacing=.8,markerscale=2,borderaxespad=.2)
    save('S32',a=n,b=p);done(fig,'S32',check);return dict(n_n=len(n),n_p=len(p),**o)
def S33(check):
    known={k for k,v in M26.items() if not v[2]};K={'gap':{(0,-2):1,(0,0):-2,(0,2):1},'gap_p':GP,'Vpn':{(0,0):-.25,(-2,0):.25,(0,-2):.25,(-2,-2):-.25}};R=[]
    for Z in range(8,112):
        for N in range(8,172):
            for f,k in K.items():
                miss=[x for x in((Z+a,N+b) for a,b in k) if x not in known]
                if len(miss)!=1 or miss[0] not in M26:continue
                v=[lin(m,k,Z,N)[0] for m in MOD.values()]
                if not np.isnan(v).any():R.append((*miss[0],f,Z,N,*v,max(v)-min(v)))
    r=pd.DataFrame(R,columns=['Z','N','quantity','at_Z','at_N',*MOD,'plotted_keV']);G=r.sort_values('plotted_keV',ascending=False);fig=plt.figure(figsize=(7.2,8.5));o={};D={}
    for y,w,l,t,nm,tk in((.545,['gap','gap_p'],'a',r'shell gaps $\delta_{2n}$ and $\delta_{2p}$',LogNorm(300,3000),[300,500,1000,2000,3000]),(.045,['Vpn'],'b',r'proton-neutron interaction $\delta V_{pn}$',LogNorm(50,500),[50,100,200,500])):
        d=G[G.quantity.isin(w)];D[l]=d.sort_values(['Z','N','quantity']);d=d.drop_duplicates(['Z','N']);ax=chart(fig,[.065,y,.845,.42],grid(d.Z,d.N,d.plotted_keV),PAL['D3'],nm,[],l,'largest difference between the four models: '+t,tk)
        ax.pcolormesh(E_,EZ,grid(*zip(*known),1.),cmap=mpl.colors.ListedColormap(['#b4bcc2']),zorder=1.5,linewidth=0)
        ax.legend(handles=[mpl.patches.Patch(fc='#b4bcc2',label='measured mass'),mpl.patches.Patch(fc='#dfe3e6',label='unmeasured, more than one mass missing')],loc='lower right',frameon=False,fontsize=7,handlelength=1,handleheight=1)
        top=d[d.Z>=28].head(14);names(ax,top.itertuples(),5.6);o[l]=dict(n=len(d),top=[(nuc(q.Z,q.N),q.quantity,nuc(q.at_Z,q.at_N),round(q.plotted_keV)) for q in top.itertuples()])
    for k,h in(('gap',(82,126)),('gap_p',(82,126))):o[k]=[(nuc(q.Z,q.N),nuc(q.at_Z,q.at_N),round(q.plotted_keV)) for q in G[(G.quantity==k)&(G.Z>=28)].head(10).itertuples()]
    save('S33',**D);done(fig,'S33',check);return o
def S34(check):
    v=table('Vpn');g=pd.read_csv(B.parent/'UQ/data/filters.csv');g=g[g['filter']=='Vpn'].dropna(subset=['LD9']);d=v.merge(g[['Z','N','measured','LD9']],on=['Z','N']);np.testing.assert_allclose(d.value_keV,d.measured,atol=2e-3)
    d=d[d.Z>=16].drop(columns='measured').rename(columns={'LD9':'LD9_keV'}).copy();d['plotted_keV']=d.value_keV-d.LD9_keV;d['models_keV']=[np.mean([val('Vpn',Z,N,m)[0] for m in MOD.values()]) for Z,N in zip(d.Z,d.N)];d['models_minus_LD9_keV']=d.models_keV-d.LD9_keV
    fig=plt.figure(figsize=(7.2,8.5));nm=AsinhNorm(50,vmin=-300,vmax=300);Q=[('Ca to Ni',22,44,20,31),('Kr to Tc',50,64,36,45),('Ba to Dy',84,98,56,67),('Pt to Ra',118,134,77,89)]
    for y,c,l,t in((.545,'plotted_keV','a',r'$\delta V_{pn}$ $-$ LD9, AME2026'),(.045,'models_minus_LD9_keV','b',r'$\delta V_{pn}$ $-$ LD9, mean of the four models')):chart(fig,[.065,y,.845,.42],grid(d.Z,d.N,d[c]),DIV,nm,Q,l,t,[-300,-100,-30,0,30,100,300])
    save('S34',a=d);done(fig,'S34',check);g=lambda Z,N:(lambda r:dict(exp=round(r.plotted_keV),model=round(r.models_minus_LD9_keV)))(d[(d.Z==Z)&(d.N==N)].iloc[0]);h=d[d.Z>=28]
    def peak(Z,a,b):
        q=d[(d.Z==Z)&d.N.between(a,b)];o={'AME2026':q.plotted_keV.to_numpy()}|{k:np.array([val('Vpn',Z,N,m)[0] for N in q.N])-q.LD9_keV.to_numpy() for k,m in MOD.items()}
        return {k:dict(N=int(q.N.iloc[v.argmax()]),height=round(v.max())) for k,v in o.items()}
    return dict(peak_Mo=peak(42,54,66),peak_Pr=peak(59,86,96),n=len(d),sd=round(h.plotted_keV.std()),sd_models=round(h.models_minus_LD9_keV.std()),r=round(np.corrcoef(h.plotted_keV,h.models_minus_LD9_keV)[0,1],2),sn132=g(50,82),pb208=g(82,126),mo101=g(42,59),pr150=g(59,91),n59=[(int(q.Z),round(q.plotted_keV),round(q.models_minus_LD9_keV)) for q in d[(d.N==59)&d.Z.between(36,46)].itertuples()],n91=[(int(q.Z),round(q.plotted_keV),round(q.models_minus_LD9_keV)) for q in d[(d.N==91)&d.Z.between(56,67)].itertuples()],n90=[(int(q.Z),round(q.plotted_keV),round(q.models_minus_LD9_keV)) for q in d[(d.N==90)&d.Z.between(56,67)].itertuples()])
def main(names=(),check=None):
    J=json.loads(JS.read_text(encoding='utf8')) if JS.exists() else {}
    for n in('S27','S28','S29','S30','S31','S32','S33','S34'):
        if not names or n in names:J[n]=globals()[n](check)
    JS.write_text(json.dumps(J,indent=1,ensure_ascii=False,default=int),encoding='utf8')
if __name__=='__main__':main(sys.argv[1:])
