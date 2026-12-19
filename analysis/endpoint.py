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
u=pd.read_csv(root.parent/'UQ/data/filters.csv')
u=u[u['filter']=='End'].rename(columns={'N':'M'})
t=t.merge(u,on=['M','Z'],suffixes=('','_check'),validate='1:1')
assert len(t)==60 and t.full.count()==6
for k,v in [('net','measured'),('diag','diag_check'),('bound','bound_check')]:
 np.testing.assert_allclose(t[k],t[v],atol=1e-6)
symbols={int(a[9:14]):a[20:23].strip() for a in (root/'data/mass_1.mas26').read_text('latin1').splitlines()[36:]}
t['element']=t.Z.map(symbols)
inputs=[]
for a in t.itertuples():
 for i,v in zip([-3,-2,-1,1,2,3],w):
  n=a.M+i
  inputs.append([a.M,a.Z,a.element,n,a.Z+n,str(a.Z+n)+a.element,v,*m[a.Z,n]])
out=root.parent/'Literature/evidence'
pd.DataFrame(inputs,columns='M Z element N A nuclide weight ME_keV u_keV'.split()).to_csv(out/'fig14_inputs.csv',index=False)
t[['M','Z','element','measured','diag','bound','full','LD5','LD5_fit_SE','LD9','LD9_fit_SE']].to_csv(out/'fig14_chains_keV.csv',index=False)
for lang in ['EN','ZH']:
 zh=lang=='ZH';plt.rcParams.update({'font.family':'Noto Sans CJK JP' if zh else 'DejaVu Sans','font.size':7.0,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.65,'pdf.fonttype':3 if zh else 42})
 def save(name):
  for ext in ['pdf','png']:f.savefig(root/lang/'figures'/(name+'.'+ext),dpi=300,bbox_inches='tight',pad_inches=.022)
  plt.close(f)
 f,ax=plt.subplots(4,1,figsize=(3.52,5.92))
 f.subplots_adjust(top=.90,bottom=.055,left=.167,right=.98,hspace=.89)
 for j,(c,b) in enumerate(zip([28,50,82,126],ax.flat)):
  h=t[t.M==c];b.axhline(0,color='#737e87',lw=.8);b.grid(axis='y',color='#e3e9ee',lw=.5)
  for p,col,mk,ls in [(0,blue,'o','-'),(1,red,'s','--')]:
   u=h[h.Z%2==p].set_index('Z');u=u.reindex(range(u.index.min(),u.index.max()+1,2))
   b.errorbar(u.index,u.net,yerr=u['bound'],fmt='none',ecolor='#89949b',lw=1,capsize=2)
   b.errorbar(u.index,u.net,yerr=u.diag,color=col,fmt=mk+ls,ms=2.85,lw=.75,elinewidth=1.95)
  b.set_title('('+chr(97+j)+f')   $M={c}$     $n={len(h)}$',loc='left',size=7.1)
  for k,o,col,mk in [('LD5',-.236,'#704999','^'),('LD9',.236,'#15755a','v')]:
   b.errorbar(h.Z+o,h[k],yerr=h[k+'_fit_SE'],fmt=mk,ms=2.7,mfc='white',color=col,lw=.85,capsize=.9,zorder=4)
  b.set_title(f'N = {c-3}–{c-1}, {c+1}–{c+3}',loc='right',size=7.1)
  b.set_xticks(h.Z,[str(z)+('\n\n' if c==82 and z%2==0 else '\n')+symbols[z] for z in h.Z],fontsize=6.4)
  b.tick_params(axis='x',length=2,pad=2)
  b.set_ylabel(r'$T_n$ (keV)',labelpad=1.4);b.tick_params(axis='y',pad=1,length=2,labelsize=6.4);b.margins(y=.15,x=.045)
  b.yaxis.set_major_locator(plt.MaxNLocator(4))
 f.legend(handles=[Line2D([],[],color=blue,marker='o',label='偶数 Z' if zh else 'Even Z'),Line2D([],[],color=red,ls='--',marker='s',label='奇数 Z' if zh else 'Odd Z'),Line2D([],[],color='k',lw=2.5,label='对角误差' if zh else 'Diagonal error'),Line2D([],[],color='#89949b',lw=1,label='误差上界' if zh else 'Upper bound'),Line2D([],[],color="#704999",marker="^",mfc="white",ls="",label="LD5"),Line2D([],[],color="#15755a",marker="v",mfc="white",ls="",label="LD9")],ncols=3,fontsize=7,markerscale=.7,labelspacing=.28,loc="upper center",columnspacing=1.1,handlelength=1.5,frameon=False)
 save('endpoint')
