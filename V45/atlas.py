from pathlib import Path
import numpy as np,pandas as pd,matplotlib.pyplot as plt
s=pd.read_csv('data/summary.csv')
labels=dict(D3=r'\Delta^{(3)}',D4=r'\Delta^{(4)}',D5=r'\Delta^{(5)}',R='R',Roes=r'R^{\mathrm{OES}}',gap=r'\delta_2',K='K',Abar=r'\bar A',G=r'G_{\mathrm{OES}}',C='C',CD=r'C_\Delta',Vpn=r'\delta V_{pn}',V1=r'V_{1p1n}',End='T_n',S1='S_1',S2='S_2')
for lang in ['EN','ZH']:
 def tr(a,b):return a if lang=='EN' else b
 plt.rcParams.update({'font.family':tr('DejaVu Sans','Noto Sans CJK JP'),'font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.unicode_minus':False})
 fig,axs=plt.subplots(1,3,figsize=(10,5.1),layout='constrained',gridspec_kw={'width_ratios':[1.4,1,1]})
 for j,axis in enumerate(['n','p']):
  d=s.query('axis==@axis').set_index('filter')
  d=d.loc[[k for k in labels if k in d.index]]
  yy=np.arange(len(d))+.27*j
  color=['#135b84','#ba491a'][j]
  axs[0].hlines(yy,d.q05,d.q95,color=color,lw=1.5)
  axs[0].scatter(d['median'],yy,c=color,s=15,marker=['o','s'][j],label=tr(['Neutron / mixed','Proton'][j],['中子或混合','质子'][j]))
  for a,x,y in [(axs[1],d.rms5,d.rms9),(axs[2],d.matched5,d.matched9)]:
   a.scatter(100*(y/x-1),yy,c=color,s=19,marker=['o','s'][j])
 for j,a in enumerate(axs):
  a.set_ylim(15.7,-.6);a.set_yticks(range(16),['$'+v+'$' for v in labels.values()] if not j else [])
  a.axvline(0 if j else 1,c='#303f51',lw=.8,ls='--',zorder=-1)
  a.grid(axis='y',alpha=.16)
  a.set_xlabel(tr('RMS change (%)','均方根变化 (%)') if j else r'$\sigma_{\rm AMDC}/\sigma_{\rm diag}$')
  a.set_title(tr(['(a) Uncertainty ratio','(b) All LD cases','(c) AMDC subset'][j],['(a) 不确定度比值','(b) 液滴模型全部样本','(c) 协方差完整子集'][j]),loc='left',size=10)
 axs[0].legend(loc='lower left',bbox_to_anchor=(0,1.08),ncol=2,frameon=False,fontsize=8)
 for ext in ['pdf','png']:fig.savefig(f'{lang}/figures/LD_cov.'+ext,dpi=300,bbox_inches='tight')
 plt.close(fig)
