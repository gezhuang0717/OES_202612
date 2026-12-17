from pathlib import Path
import matplotlib.pyplot as plt,numpy as np,pandas as pd
from scipy.stats import spearmanr
root=Path(__file__).parent
def read(n):return pd.read_csv(root/'data'/(n+'.csv'))
g=read('pairs');r=read('parity_rotation_diagnostic').spearman
h=read('closure_windows').query('lo==3 and hi==6');q=read('Sb_Bi_contrast').query("filter=='C'")
blue='#165B85';red='#B74420';ink='#192733'
for l in ['EN','ZH']:
 zh=l=='ZH'
 plt.rcParams.update({'font.family':'Noto Sans CJK JP' if zh else 'DejaVu Sans','font.size':8.5,'axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':3 if zh else 42,'axes.edgecolor':ink,'axes.linewidth':.7,'text.color':ink,'axes.labelcolor':ink,'xtick.direction':'out','ytick.direction':'out'})
 def save(name):
  for ext in ['pdf','png']:f.savefig(root/l/'figures'/(name+'.'+ext),dpi=360,bbox_inches='tight',pad_inches=.05)
  plt.close(f)
 def pair(t,u):
  global f
  f,ax=plt.subplots(1,2,figsize=(7.05,2.85),layout='constrained')
  for a,s in zip(ax,[t,u]):
   a.set_title(s,loc='left',size=9.5,pad=8);a.grid(axis='y',color='#dfe6ea',lw=.55);a.set_axisbelow(True)
  return ax
 a,b=pair('(a)  链重采样区间' if zh else '(a)  Chain bootstrap intervals','(b)  奇偶分组均值' if zh else '(b)  Parity-resolved means')
 y=np.arange(7)[::-1]
 for ax in [a,b]:
  ax.set_yticks(y,[('N' if x.axis=='n' else 'Z')+' = '+str(x.closure) for x in h.itertuples()]);ax.axvline(0,color='#89949c',lw=.8);ax.set_ylim(-.6,7.15);ax.set_xlabel(r'$\langle R^{\mathrm{OES}}\rangle$ (keV)')
 for lo,hi,c,w in [('lo_bonf28','hi_bonf28','#91b4ca',1.3),('lo95','hi95',blue,3)]:a.hlines(y,h[lo],h[hi],color=c,lw=w)
 a.scatter(h.mean_keV,y,color=ink,s=16,zorder=4)
 a.text(.21,.94,'95%  /  28项校正' if zh else '95%  /  adjusted for 28 tests',transform=a.transAxes,fontsize=7.6)
 b.hlines(y,h.even_mean,h.odd_mean,color='#88959e')
 for v,m,c,lab in [(h.odd_mean,'o',red,'奇数' if zh else 'Odd'),(h.even_mean,'s',blue,'偶数' if zh else 'Even')]:b.scatter(v,y,s=24,marker=m,color=c,label=lab,zorder=3)
 b.legend(loc='upper left',ncol=2,frameon=False,fontsize=8,borderpad=0);save('closure_revised')
 a,b=pair('(a)  相邻对' if zh else '(a)  Adjacent pairs   ($n=1525$)','(b)  链内循环移位' if zh else '(b)  Within-chain rotations')
 a.scatter(g.K,g.Abar,s=4,color=blue,alpha=.32,linewidths=0);a.axvline(0,c='#89949c',lw=.5);a.axhline(0,c='#89949c',lw=.5);a.set_xlabel(r'$K_n$ (keV)');a.set_ylabel(r'$\overline{A}_n$ (keV)')
 b.hist(r,bins=32,color=blue);v=spearmanr(g.K,g.Abar).statistic;b.axvline(v,c=red,lw=1.6);b.set_xlim(-.333,-.24);b.set_xticks([-.32,-.30,-.28,-.26,-.24]);b.text(.14,.92,r'$\rho_s=-0.323$',transform=b.transAxes,color=red);b.set_xlabel(r'$\rho_s$');b.set_ylabel('次数' if zh else 'Rotations');save('parity_revised')
 a,b=pair('(a)  Sb   ($N=82+d$)','(b)  Bi   ($N=126+d$)')
 for ax,z in zip([a,b],[51,83]):
  t=q[q.Z==z];ax.axhline(0,c=ink,lw=.8);ax.set_ylim(-430,235);ax.set_xticks(t.d);ax.set_xlabel('闭壳层距离 $d$' if zh else 'Neutrons beyond closure, $d$');ax.set_ylabel(r'$C_n$ (keV)')
  for e,w,c in [(t.sigma_max_keV,1,'#697886'),(t.sigma_diag_keV,3,blue)]:ax.errorbar(t.d,t.value_keV,yerr=e,fmt='none',ecolor=c,elinewidth=w,capsize=3)
  for odd,m,c in [(0,'o',blue),(1,'s',red)]:
   u=t[t.d%2==odd];ax.plot(u.d,u.value_keV,marker=m,c=c,lw=1,ms=4)
 save('recovery')
