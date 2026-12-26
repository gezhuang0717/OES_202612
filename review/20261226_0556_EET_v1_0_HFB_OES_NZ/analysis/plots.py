"""Generate the evidence figures from the audited tables without manual data entry."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import MultipleLocator
T=Path(__file__).resolve().parents[1]
F=T/'figures';F.mkdir(exist_ok=True)
from matplotlib import font_manager
from fontTools.ttLib import TTCollection
import tempfile
cache=tempfile.TemporaryDirectory()
tmp=cache.name
if tmp:
 for w in ['Regular','Bold']:
  source=Path('/usr/share/fonts/opentype/noto/NotoSansCJK-'+w+'.ttc')
  if source.exists():
   file=Path(tmp)/('sc'+w+'.otf')
   font=next(x for x in TTCollection(str(source),lazy=True).fonts if 'SC' in x['name'].getDebugName(1))
   font.save(file);font_manager.fontManager.addfont(file)
 # Font paths must survive until the final figure export.
plt.rcParams.update({'font.size':9,'font.family':['DejaVu Sans','Noto Sans CJK SC'],'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.8,'xtick.direction':'in','ytick.direction':'in','pdf.fonttype':42,'svg.fonttype':'path','axes.labelcolor':'#1a3446','text.color':'#1a3446','axes.edgecolor':'#264252','xtick.color':'#264252','ytick.color':'#264252'})
a=pd.read_csv(T/'results/mass_ledger.csv');g=pd.read_csv(T/'results/measured_grid.csv')
b=pd.read_csv(T/'results/impact.csv').set_index('quantity')
c=pd.read_csv(T/'source/controls/legacy_identification.csv')
stat=pd.read_csv(T/'website/static/oes/paper/data/S33_precision.csv')
for lang in ['EN','ZH']:
 plt.rcParams['pdf.fonttype']=3 if lang=='ZH' else 42
 def label(en,zh):return en if lang=='EN' else zh
 def save(f,key):
  for fmt in ['pdf','svg','png']:f.savefig(F/(key+'_'+lang+'.'+fmt),dpi=480,facecolor='white')
  plt.close(f)
 fig,ax=plt.subplots(1,2,figsize=(8,2.95),gridspec_kw={'width_ratios':[1.06,1]})
 fig.subplots_adjust(left=.086,right=.98,bottom=.18,top=.80,wspace=.31)
 for i,(k,l,col,mark) in enumerate([('HFB17_keV','HFB-17','#006e80','o'),('HFB24_keV','HFB-24','#de8231','s'),('HFB27_RIPL4_keV','HFB-27','#63448a','^')]):
  err=(a.old_keV-a[k]).abs()
  z=err.le(5).where(err.notna()).astype(float).groupby(a.Z).mean()
  mask=z.notna()
  ax[0].plot(z.index[mask],z[mask]*100,label=l,color=col,lw=1,marker=mark,markersize=2.5,markevery=4)
 ax[0].axvline(109.5,color='#5a6364',ls='--',lw=.8)
 ax[0].set(xlim=(6,126),ylim=(-6,106),xticks=[8,30,50,70,90,110,124],xlabel=label('Proton number Z','质子数 Z'),ylabel=label('Within 5 keV (%)','偏差在 5 keV 内 (%)'))
 ax[0].legend(loc='center left',ncol=1,frameon=False,fontsize=8)
 ax[0].set_title(label('(a)  Agreement by element','(a)  按元素比较吻合率'),loc='left',pad=10,fontsize=10,fontweight='bold')
 for lo,hi,col,l in [(8,109,'#de8231','HFB-24'),(110,124,'#63448a','HFB-27')]:
  u=c[c.Z.between(lo,hi)].legacy_minus_target_keV
  ax[1].hist(u,bins=np.arange(-5.5,6),density=True,histtype='step',color=col,label=l+f'  ({len(u):,})',lw=1.6)
 ax[1].legend(frameon=False,fontsize=8,loc='upper left',bbox_to_anchor=(.01,1.05))
 ax[1].set(xlim=(-5.8,5.8),ylim=(0,1.02),xlabel=label('Legacy − matched table (keV)','旧表 − 匹配表 (keV)'),ylabel=label('Fraction per 1 keV bin','每 1 keV 区间占比'))
 ax[1].set_title(label('(b)  Rounding residuals','(b)  舍入残差分布'),loc='left',pad=10,fontsize=10,fontweight='bold')
 save(fig,'identity')
 fig,ax=plt.subplots(1,2,figsize=(8,3.15),gridspec_kw={'width_ratios':[1.15,1]})
 fig.subplots_adjust(left=.093,right=.98,bottom=.18,top=.81,wspace=.28)
 y=g[(g.Z==50)&g.N.between(76,88)&(g.q=='oes_ro_n')].sort_values('N')
 for k,l,col,m,ls in [('AME26','AME2026','#192e43','o','-'),('old',label('Legacy','旧表'),'#d37422','s','--'),('HFB17','HFB-17','#007481','^','-')]:
  ax[0].plot(y.N,y[k],marker=m,mec=col,mfc='white' if k!='AME26' else col,color=col,lw=1.2,ms=4.2,ls=ls,label=l)
 ax[0].axhline(0,color='#9baeb8',lw=.6,zorder=0)
 ax[0].set(ylabel=label('OES increment (keV)','OES 增量 (keV)'),xlabel=label('Neutron number N','中子数 N'),xticks=range(76,89,2))
 ax[0].legend(frameon=False,fontsize=8,loc='upper left')
 ax[0].set_title(label('(a)  Tin isotopes, Z = 50','(a)  锡同位素，Z = 50'),loc='left',pad=10,fontsize=10,fontweight='bold')
 p=['ro','k','a','g','cd','c','t'];pos=np.arange(len(p))
 for off,side,col,name in [(-.16,'n','#007481',label('Neutron','中子')),(.16,'p','#8c588d',label('Proton','质子'))]:
  vals=[b.loc['oes_'+k+'_'+side,'rms_shift_keV'] for k in p]
  ax[1].barh(pos+off,vals,height=.29,color=col,label=name)
 ax[1].set_yticks(pos,['$R^{\\mathrm{OES}}$','$K$','$\\overline{A}$','$G_{\\mathrm{OES}}$','$C_\\Delta$','$C$','$T$'])
 ax[1].set_ylim(7.5,-.6);ax[1].set_xlim(0,540);ax[1].legend(loc='lower center',ncol=2,frameon=False,fontsize=8,borderpad=0)
 ax[1].set_xlabel(label('RMS shift (keV)','均方根变化 (keV)'))
 ax[1].set_title(label('(b)  Sensitivity to the correction','(b)  不同滤波量对更正的敏感性'),loc='left',pad=10,fontsize=10,fontweight='bold')
 save(fig,'impact')
 fig,axes=plt.subplots(1,2,figsize=(8,2.85))
 fig.subplots_adjust(left=.095,right=.98,bottom=.20,top=.82,wspace=.3)
 for i,(ax,pan) in enumerate(zip(axes,'ab')):
  s=stat[stat.panel==pan]
  for ok,col in [(0,'#7f909f'),(1,'#b34c16')]:
   v=s[s.passes_2u==ok]
   ax.scatter(v.spread_keV,v.nearest_keV/(2*v.u_at_100keV),s=7 if not ok else 13,color=col,alpha=.72 if not ok else .95,marker='o' if not ok else '^',edgecolors='none')
  ax.axhline(1,lw=.85,color='#092f48',ls='--')
  ax.set_yscale('symlog',linthresh=.1,linscale=.65)
  ax.set_yticks([0,.1,1,10],['0','0.1','1','10']);ax.set_ylim(-.009,13)
  ax.set(xscale='log',xlabel=label('Four-model range (keV)','四模型极差 (keV)'),ylabel=label('Closest separation / (2u)','最小间距 / (2u)'))
  ax.set_title([label('(a)  Shell gaps','(a)  壳隙'),label('(b)  Proton–neutron filter','(b)  质子中子滤波量')][i]+f'    {s.passes_2u.sum()} / {len(s)}',loc='left',pad=9,fontsize=10,fontweight='bold')
  print(pan,len(s),sum(s.nearest_keV==0))
 save(fig,'precision')
