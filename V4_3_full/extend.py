"""Run from any directory. AME mass excess, residuals and errors in keV."""
from pathlib import Path
import numpy as np,pandas as pd,matplotlib.pyplot as plt
from matplotlib.lines import Line2D
root=Path(__file__).parent
d=pd.read_csv(root/'data/filters_long.csv')
mods=['WS4','HFB-27','FRDM-2012','BSkG4']
m={}
for s in (root/'data/mass_1.mas26').read_text(encoding='latin1').splitlines()[36:]:
 if '#' not in s[28:54]:m[int(s[9:14]),int(s[4:9])]=[float(s[28:42]),float(s[42:54])]
r=d[(d.axis=='n')&d.clean&(d.filt=='Roes')].set_index(['Z','N'])
w=np.array([-.5,1,-.5,.5,-1,.5]);rows=[]
for c in [28,50,82,126]:
 for z in range(8,119):
  if not all((z,c+i) in m for i in [-3,-2,-1,1,2,3]):continue
  y,e=np.array([m[z,c+i] for i in [-3,-2,-1,1,2,3]]).T
  both=all((z,i) in r.index for i in [c,c+2])
  a,b=[r.loc[z,i] for i in (c,c+2)] if both else (None,None)
  if both:assert abs(a.value+b.value-w@y)<1e-5
  rows.append([c,z,w@y,np.linalg.norm(w*e),abs(w)@e,both,*([a[k]+b[k] for k in mods] if both else [np.nan]*4)])
t=pd.DataFrame(rows,columns=['M','Z','net','diag','bound','paired',*mods]);t.to_csv(root/'data/endpoint.csv',index=False)
print(t.groupby('M').net.agg(['size','median','min','max']));print(t[abs(t.Z-t.M.map({28:20,50:28,82:50,126:82}))<=2].round(2).to_string(index=False))
g=t.dropna();print(len(g),np.sqrt(((g[mods].sub(g.net,axis=0))**2).mean()),np.sqrt((g.net**2).mean()))
print('unpaired',len(t)-sum(t.paired))
blue='#165B85';red='#B74420'
for lang in ['EN','ZH']:
 zh=lang=='ZH';plt.rcParams.update({'font.family':'Noto Sans CJK JP' if zh else 'DejaVu Sans','font.size':8.3,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.65,'pdf.fonttype':3 if zh else 42})
 def save(name):
  for ext in ['pdf','png']:f.savefig(root/lang/'figures'/(name+'.'+ext),dpi=300,bbox_inches='tight',pad_inches=.05)
  plt.close(f)
 f,ax=plt.subplots(2,2,figsize=(7.1,4.7),layout='constrained')
 for j,(c,b) in enumerate(zip([28,50,82,126],ax.flat)):
  h=t[t.M==c];b.axhline(0,color='#737e87',lw=.8);b.grid(axis='y',color='#e3e9ee',lw=.5)
  for p,col,mk,ls in [(0,blue,'o','-'),(1,red,'s','--')]:
   u=h[h.Z%2==p].set_index('Z');u=u.reindex(range(u.index.min(),u.index.max()+1,2))
   b.errorbar(u.index,u.net,yerr=u['bound'],fmt='none',ecolor='#89949b',lw=1,capsize=2)
   b.errorbar(u.index,u.net,yerr=u.diag,color=col,fmt=mk+ls,ms=3.5,lw=1,elinewidth=2.5)
  b.set_title('('+chr(97+j)+f')   $M={c}$     $n={len(h)}$',loc='left',size=9)
  b.xaxis.set_major_locator(plt.MaxNLocator(6,integer=True))
  b.set_ylabel(r'$T_n$ (keV)');b.set_xlabel('质子数 $Z$' if zh else 'Proton number $Z$');b.margins(y=.16)
 f.legend(handles=[Line2D([],[],color=blue,marker='o',label='偶数 Z' if zh else 'Even Z'),Line2D([],[],color=red,ls='--',marker='s',label='奇数 Z' if zh else 'Odd Z'),Line2D([],[],color='k',lw=2.5,label='对角误差' if zh else 'Diagonal error'),Line2D([],[],color='#89949b',lw=1,label='误差上界' if zh else 'Upper bound')],ncols=4,loc='outside upper center',frameon=False)
 save('endpoint')
 for axis in ['n','p']:
  f,ax=plt.subplots(2,2,figsize=(7.15,5.25),layout='constrained',sharex=True,sharey=True)
  for j,(k,b,lim,lab) in enumerate(zip(['Roes','K','Abar','C'],ax.flat,[600,1500,400,400],[r'R^{\rm OES}',r'K',r'\bar A','C'])):
   h=d[(d.axis==axis)&(d.filt==k)];u=h[h.clean];a=np.full((120,185),np.nan);a[u.Z,u.N]=u.value
   bg=np.full_like(a,np.nan)
   for z,n in m:bg[z,n]=1
   b.imshow(bg,origin='lower',cmap='Greys',vmin=0,vmax=3,interpolation='none')
   im=b.imshow(a,origin='lower',cmap='RdBu_r',vmin=-lim,vmax=lim,interpolation='none')
   for c in [28,50,82,126]:
    if axis=='n':b.axvline(c,ls=':',lw=.6,color='#555')
    elif c<100:b.axhline(c,ls=':',lw=.6,color='#555')
   b.set_title('('+chr(97+j)+')  $'+lab+'_{'+axis+'}$     '+str(len(u))+(' 个位置' if zh else ' positions'),loc='left',size=9)
   f.colorbar(im,ax=b,shrink=.8,extend='both',ticks=[-lim,0,lim],label='keV')
   if j>=2:b.set_xlabel('中子数 N' if zh else 'Neutron number N')
   if j%2==0:b.set_ylabel('质子数 Z' if zh else 'Proton number Z')
  save('chart_'+axis)
