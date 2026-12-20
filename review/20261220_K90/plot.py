"""Generate the candidate plate using the independently reconstructed values."""
from audit import P, T, plt, cmap, norm, np, mpl
from matplotlib.patches import Rectangle
ink='#142e43'
plt.rcParams.update({'font.size':11,'font.family':'DejaVu Sans','mathtext.fontset':'dejavusans','axes.labelcolor':ink,'text.color':ink,'xtick.color':ink,'ytick.color':ink,'axes.edgecolor':ink,'axes.linewidth':.8,'pdf.fonttype':42})
f=plt.figure(figsize=(11.6,6.85))
a=f.add_axes([-.046,.363,.51,.63],projection='3d')
a.set_proj_type('ortho');a.view_init(27,-60);a.set_box_aspect((1.12,1,1.12),zoom=1.02)
for ax in (a.xaxis,a.yaxis,a.zaxis):
 ax.pane.fill=False;ax.pane.set_edgecolor('#c6d6dd');ax._axinfo['grid'].update(color='#dae3e9',linewidth=.58)
v=T.K_keV.to_numpy()
a.bar3d(T.x-.39,T.Z-.39,np.minimum(v,0),.78,.78,abs(v),color=cmap(norm(v)),edgecolor='#425a6c',linewidth=.25,shade=False)
xt=np.arange(86.5,97,2)
a.set(xlim=(86,97),ylim=(53.5,66.5),zlim=(-560,560),xticks=xt,yticks=[54,58,62,66],zticks=[-500,-250,0,250,500])
a.tick_params(pad=0,labelsize=9);a.set_xlabel(r'$x=N+1/2$',labelpad=1);a.set_ylabel('$Z$',labelpad=1);a.set_zlabel('$K$ (keV)',labelpad=3)
b=f.add_axes([.484,.407,.505,.529])
b.set(xlim=(86,97),ylim=(53.5,66.5),xticks=np.arange(86.5,97,1),yticks=np.arange(54,67),ylabel='$Z$')
b.tick_params(labelsize=9.5,length=2.8)
b.set_xlabel(r'$x=N+1/2$',labelpad=3)
for n in range(86,97):
 for z in range(54,67):
  q=T[(T.N==n)&(T.Z==z)]
  if q.empty:
   b.add_patch(Rectangle((n,z-.5),1,1,fc='#f6f7fa',ec='#bac5cf',hatch='///',lw=.4))
   continue
  v=q.K_keV.iloc[0];fc=cmap(norm(v))
  b.add_patch(Rectangle((n,z-.5),1,1,fc=fc,ec='white',lw=.7))
  lum=np.dot(np.where(np.array(fc[:3])<=.04045,np.array(fc[:3])/12.92,((np.array(fc[:3])+.055)/1.055)**2.4),[.2126,.7152,.0722])
  b.text(n+.5,z,format(v,'.0f').replace('-','−'),ha='center',va='center',fontsize=9.5,c='white' if lum<.2 else '#091a29')
for z in [56,62]:
 ns=T[T.Z==z].N.to_numpy()
 b.add_patch(Rectangle((ns.min()+.02,z-.48),len(ns)-.04,.96,ec=ink,fc='none',lw=1))
b.axvline(90,color=ink,ls=(0,(3,3)),lw=1)
b.spines[['top','right']].set_visible(False)
cb=f.colorbar(mpl.cm.ScalarMappable(norm=norm,cmap=cmap),cax=f.add_axes([.055,.306,.32,.017]),orientation='horizontal',ticks=[-520,-260,0,260,520])
cb.ax.tick_params(labelsize=9,pad=1)
cb.ax.text(1.065,.5,'$K$ (keV)',transform=cb.ax.transAxes,va='center',fontsize=10)
for j,(z,sym) in enumerate([(56,'Ba'),(62,'Sm')]):
 g=f.add_axes([.071+.49*j,.08,.423,.177]);q=T[T.Z==z]
 g.axvline(90,ls='--',lw=.9,c='#65798c');g.axhline(0,c='#92a6b0',lw=.7)
 g.set(xlim=(86,97),ylim=(-350,350),xticks=xt,yticks=[-250,0,250])
 g.set_xticks(np.arange(87.5,97,2),minor=True)
 g.errorbar(q.x,q.K_keV,yerr=q.diagonal_keV,color=ink,lw=1.15,capsize=2,elinewidth=1.1,zorder=3)
 g.scatter(q.x,q.K_keV,c=q.K_keV,norm=norm,cmap=cmap,s=31,edgecolors=ink,lw=.6,zorder=4)
 g.set_xlabel('$x=N+1/2$',labelpad=0);g.set_ylabel('$K$ (keV)',labelpad=2)
 g.spines[['top','right']].set_visible(False)
 g.text(.974,.815,sym+'  ($Z='+str(z)+'$)',transform=g.transAxes,ha='right',weight='bold')
for label,x,y in [('a',.012,.949),('b',.453,.949),('c',.012,.26),('d',.5,.26)]:f.text(x,y,label,weight='bold',size=14)
f.savefig(P/'K90_centres.pdf',metadata={'CreationDate':None})
f.savefig(P/'K90_centres.png',dpi=450)
