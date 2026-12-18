"""Vector plate. Recompute the half-step K stencil from AME2026."""
from pathlib import Path
import numpy as np,pandas as pd,matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap,Normalize
from matplotlib.patches import Rectangle
from matplotlib import cm
P=Path(__file__).resolve().parent
R=P.parents[1]
d=pd.read_csv(R/'UQ/data/filters.csv').query("axis=='n' and filter=='K' and 54<=Z<=66 and 86<=N<=96").sort_values(['Z','N'])
mass={(int(s[9:14]),int(s[4:9])):(float(s[28:42]),float(s[42:54])) for s in (R/'LD2026/input/mass_1.mas26').read_bytes().splitlines()[36:] if s.strip() and b'#' not in s[28:54]}
w=np.array([-.5,.5,1,-1,-.5,.5])
assert len(d)==130
for p in d.itertuples():
 m,u=np.array([mass[p.Z,p.N+i] for i in range(-3,3)]).T
 np.testing.assert_allclose([w@m,np.linalg.norm(w*u)],[p.measured,p.diag],atol=1e-6)
d['x']=d.N+.5
d[['Z','N','x','measured','diag','full','status']].to_csv(P/'K.csv',index=False)
ink='#142e43';cmap=LinearSegmentedColormap.from_list('K',['#123b78','#1976b5','#70b8db','#f6f7f5','#f8b37c','#de552e','#981937'])
norm=Normalize(-520,520)
for L in ['EN','ZH']:
 plt.rcParams.update({'font.size':10.5,'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','axes.labelcolor':ink,'text.color':ink,'xtick.color':ink,'ytick.color':ink,'axes.edgecolor':ink,'axes.linewidth':.8,'pdf.fonttype':42})
 f=plt.figure(figsize=(10.4,6.45))
 a=f.add_axes([-.03,.366,.54,.608],projection='3d')
 a.set_proj_type('ortho');a.view_init(27,-60);a.set_box_aspect((1.12,1,1.12),zoom=1.02)
 for ax in (a.xaxis,a.yaxis,a.zaxis):
  ax.pane.fill=False;ax.pane.set_edgecolor('#c6d6dd');ax._axinfo['grid'].update(color='#dae3e9',linewidth=.58)
 v=d.measured.to_numpy()
 a.bar3d(d.x-.39,d.Z-.39,np.minimum(v,0),.78,.78,abs(v),color=cmap(norm(v)),edgecolor='#425a6c',linewidth=.25,shade=False)
 a.set(xlim=(86,97),ylim=(53.5,66.5),zlim=(-560,560),xticks=[86,88,90,92,94,96],yticks=[54,58,62,66],zticks=[-500,-250,0,250,500])
 a.tick_params(pad=0,labelsize=9);a.set_xlabel(r'$N+1/2$',labelpad=1);a.set_ylabel('$Z$',labelpad=1);a.set_zlabel('$K$ (keV)',labelpad=3)
 b=f.add_axes([.555,.406,.428,.534])
 b.set(xlim=(86,97),ylim=(53.5,66.5),xticks=np.arange(86,97,2),yticks=np.arange(54,67,2),ylabel='$Z$')
 b.set_xlabel(r'$N+1/2$',labelpad=1)
 assert not d.duplicated(['Z','N']).any()
 missing={(n,z) for n in range(86,97) for z in range(54,67)}-set(zip(d.N,d.Z))
 assert len(missing)==13
 for n,z in sorted(missing):
  b.add_patch(Rectangle((n,z-.5),1,1,fc='#f6f7fa',ec='#bac5cf',hatch='///',lw=.4))
 for e in d.itertuples():b.add_patch(Rectangle((e.N,e.Z-.5),1,1,fc=cmap(norm(e.measured)),ec='white',lw=.8))
 for z in [56,62]:
  ns=d[d.Z==z].N.to_numpy()
  assert (np.diff(ns)==1).all()
  b.add_patch(Rectangle((ns.min()+.02,z-.48),len(ns)-.04,.96,ec=ink,fc='none',lw=1))
 b.set_xticks(np.arange(87,98,2),minor=True)
 b.axvline(90,color=ink,ls=(0,(3,3)),lw=1)
 for side in ['top','right']:b.spines[side].set_visible(False)
 cb=f.colorbar(cm.ScalarMappable(norm=norm,cmap=cmap),cax=f.add_axes([.087,.31,.324,.016]),orientation='horizontal',ticks=[-500,-250,0,250,500]);cb.ax.tick_params(labelsize=9,pad=1)
 for j,(z,sym) in enumerate([(56,'Ba'),(62,'Sm')]):
  g=f.add_axes([.081+.479*j,.08,.423,.185]);q=d[d.Z==z]
  g.axvline(90,ls='--',lw=.85,c='#65798c');g.axhline(0,c='#92a6b0',lw=.7)
  g.set(xlim=(86,97),ylim=(-350,350),xticks=np.arange(86,97,2),yticks=[-250,0,250])
  g.errorbar(q.x,q.measured,yerr=q.diag,color=ink,lw=1.15,capsize=2,elinewidth=1.1,zorder=3)
  g.scatter(q.x,q.measured,c=q.measured,norm=norm,cmap=cmap,s=31,edgecolors=ink,lw=.6,zorder=4)
  g.set_xlabel('$N+1/2$',labelpad=0);g.set_ylabel('$K$ (keV)',labelpad=2)
  g.spines[['top','right']].set_visible(False)
  g.text(.965,.83,sym+'  ($Z='+str(z)+'$)',transform=g.transAxes,ha='right',weight='bold')
 for label,x,y in [('a',.017,.941),('b',.506,.941),('c',.017,.265),('d',.507,.265)]:f.text(x,y,label,weight='bold',size=14)
 for ext in ['png','pdf']:f.savefig(P/('K90_'+L+'.'+ext),dpi=300)
 plt.close(f)

# Independent reconstruction from two successive empirical gaps.
# The odd and even mass triplets are disjoint. Only diagonal errors are used here.
rows=[]
for p in d.itertuples():
 gaps=[]
 for n in (p.N-1,p.N):
  values,errors=np.array([mass[p.Z,n+i] for i in (-2,0,2)]).T
  weights=np.array([1.,-2.,1.])
  gaps.extend([weights@values,np.linalg.norm(weights*errors)])
 prev,sprev,current,scurrent=gaps
 k=(current-prev)/2
 sk=np.hypot(sprev,scurrent)/2
 np.testing.assert_allclose([k,sk],[p.measured,p.diag],rtol=0,atol=1e-6)
 rows.append([p.Z,p.N,p.x,*gaps,k,sk])
pd.DataFrame(rows,columns=['Z','N','x','gap_Nminus1_keV','sigma_prev_diag_keV','gap_N_keV','sigma_current_diag_keV','K_keV','sigma_K_diag_keV']).to_csv(P/'gaps.csv',index=False,float_format='%.9f')
