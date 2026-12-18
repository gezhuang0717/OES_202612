from pathlib import Path
import numpy as np, pandas as pd, matplotlib.pyplot as plt
import plotly.graph_objects as go
P=Path(__file__).resolve().parent
url='https://users.jyu.fi/~zgexy/CoN_PT/'
d=pd.read_csv(P.parent/'UQ/data/filters.csv').query("axis=='n' and 48<=Z<=56 and 74<=N<=90 and filter in ['D3','Roes']").sort_values(['filter','Z','N'])
d.to_csv(P/'slice.csv',index=False)
names=dict(enumerate('Cd In Sn Sb Te I Xe Cs Ba'.split(),48))
def chain(k,z):
 return d[(d['filter']==k)&(d.Z==z)].set_index('N').reindex(range(74,91))
a,b=[chain(k,50) for k in ('D3','Roes')]
for z in names:
 u=chain('D3',z).measured
 np.testing.assert_allclose((u-u.shift(2)).iloc[2:],chain('Roes',z).measured.iloc[2:],atol=.00001)
ink='#142c40';blue='#126ca1';red='#ce4a27';gray='#62788b'
for lang in ['EN','ZH']:
 def t(e,c):return e if lang=='EN' else c
 plt.rcParams.update({'font.family':t('DejaVu Sans','Noto Sans CJK JP'),'font.size':10,'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'pdf.fonttype':42})
 f=plt.figure(figsize=(12,6.1))
 ax=f.add_axes([.02,.16,.56,.73]);ax.axis('off');ax.set(xlim=(69,94),ylim=(-2950,4900))
 f.text(.035,.925,t('a   Neutron OES increment (keV)','a   中子奇偶交错增量 (keV)'),weight='bold',size=14)
 for j,z in reversed(list(enumerate(range(48,57,2)))):
  x=np.arange(74,91)+j*.52;y=j*770
  ax.plot(x,x*0+y,color='#bccbd3',lw=.8)
  for n in [74,78,82,86,90]:
   ax.plot([n,n+2.08],[0,3080],lw=.5,color='#dfe6ea',zorder=-1)
  r=chain('Roes',z).measured.to_numpy()
  ax.plot(x,y+r,color='white',lw=5,zorder=20-3*j)
  ax.plot(x,y+r,color=ink if z==50 else gray,lw=2 if z==50 else 1.2,zorder=21-3*j)
  ax.scatter(x,y+r,c=np.where(r>0,red,blue),s=29 if z==50 else 15,edgecolor='white',lw=.5,zorder=22-3*j)
  ax.text(x[-1]+.3,y,str(z)+' '+names[z],va='center',weight='bold' if z==50 else 'normal')
 for v in [-2000,-1000,0,1000,2000]:
  ax.text(73.45,v,str(v),ha='right',va='center');ax.plot([73.7,74],[v,v],color=ink,lw=.8)
 ax.plot([74,74],[-2000,2000],color=ink,lw=.8)
 for n in range(74,91,2):ax.text(n,-2260,str(n),ha='center')
 ax.text(82,-2820,t('Neutron number, N','中子数 N'),ha='center')
 ax.text(92.6,3650,'Z',weight='bold')
 for i,(q,title,lims) in enumerate([(a,r'$\Delta_n^{(3)}$ (keV)',(300,2790)),(b,r'$R_n^{\mathrm{OES}}$ (keV)',(-2150,1690))]):
  g=f.add_axes([.675,.595-.365*i,.29,.26])
  g.set(xlim=(73.5,87.6),ylim=lims,xticks=range(74,88,2),ylabel=title)
  g.spines[['top','right']].set_visible(False)
  g.axvspan(81.68,82.32,color='#ebeff2');g.axhline(0,color=gray,lw=.7)
  g.errorbar(q.index,q.measured,yerr=q.diag,fmt='o-',color=ink,lw=1.3,ms=4,capsize=2)
  for n in ([82] if not i else [82,84]):
   v=q.measured[n];c=red if v>0 else blue
   g.scatter(n,v,s=38,color=c,zorder=5);g.annotate(f'{v:+.1f} ± {q.diag[n]:.1f}',(n,v),xytext=(-9,0),textcoords='offset points',ha='right',va='center',color=c,weight='bold')
  if i:g.set_xlabel(t('Neutron number, N','中子数 N'))
 f.text(.62,.925,t('b   Tin isotopes','b   锡同位素')+'   (Z = 50)',weight='bold',size=14)
 f.text(.035,.098,t('Positive','正值'),color=red,weight='bold');f.text(.12,.098,t('Negative','负值'),color=blue,weight='bold')
 f.text(.223,.098,r'$R_n^{\mathrm{OES}}(N)=\Delta_n^{(3)}(N)-\Delta_n^{(3)}(N-2)$',size=12)
 f.text(.035,.035,t('AME2026   •   Bars show ±1σ with diagonal propagation.   Interactive companion: JYU Chart of Nuclides and Periodic Table','AME2026   •   误差棒为对角近似下的 ±1σ。交互参考：于韦斯屈莱大学核素图与元素周期表')+'   '+url,color=gray,size=9,url=url)
 for ext in ['pdf','png']:f.savefig(P/f'shell_{lang}.{ext}',dpi=240)
 plt.close(f)
fig=go.Figure()
for k in ['Roes','D3']:
 for z,name in names.items():
  q=chain(k,z)
  info=[f'{name} · Z = {z}, N = {n}<br>{v.measured:+.3f} keV<br>σ diag = {v.diag:.3f} keV<br>σ AMDC = '+(f'{v.full:.3f} keV' if v.status=='full' else 'unavailable / 缺失') for n,v in q.iterrows()]
  fig.add_scatter3d(x=q.index,y=[z]*len(q),z=q.measured,mode='lines+markers',name=f'{z} {name}',visible=k=='Roes',line=dict(color=ink if z==50 else '#98a9b5',width=6 if z==50 else 2),marker=dict(color=q.measured,colorscale=[[0,blue],[.5,'#b3bfc5'],[1,red]],cmin=-1900 if k=='Roes' else -2600,cmax=1900 if k=='Roes' else 2600,size=5 if z==50 else 3),connectgaps=False,text=info,hovertemplate='%{text}<extra></extra>')
fig.update_layout(template='plotly_white',margin=dict(l=5,r=5,t=70,b=5),scene=dict(xaxis_title='N',yaxis_title='Z',zaxis_title='keV',camera=dict(eye=dict(x=.68,y=-1.94,z=.88)),aspectratio=dict(x=1.6,y=1,z=1)),updatemenus=[dict(type='buttons',direction='right',x=0,xanchor='left',y=1.12,buttons=[dict(label=lab,method='update',args=[dict(visible=[j//9==i for j in range(18)])]) for i,lab in enumerate(['OES increment / 奇偶交错增量','Δ⁽³⁾ / 三点公式'])])])
html=fig.to_html(full_html=False,include_plotlyjs=True,default_height='76vh',div_id='shell',config={'displaylogo':False,'responsive':True})
(P/'index.html').write_text(f'''<!doctype html><meta charset="utf-8"><title>AME2026 | N = 82</title><style>body{{font:16px sans-serif;color:{ink};max-width:1280px;margin:2% auto;padding:0 2%}}</style><h2>AME2026 · Neutron shell closure / 中子闭壳 N = 82</h2>Drag to rotate. Double-click Sn in the legend to isolate tin. Hover for uncertainties. <br>拖动旋转，双击图例中的 Sn 单独查看锡链，悬停查看不确定度。{html}<a href="{url}">Interactive companion · University of Jyväskylä Chart of Nuclides and Periodic Table</a> · Independent rendering / 独立绘图''')
