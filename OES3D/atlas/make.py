"""Generate the six paper examples from unmodified repository inputs."""
from pathlib import Path
import numpy as np,pandas as pd,matplotlib as mpl,matplotlib.pyplot as plt
from matplotlib.colors import AsinhNorm
from matplotlib.ticker import MaxNLocator
import json,hashlib
from plotly.offline import get_plotlyjs
P=Path(__file__).resolve().parent
R=P.parents[1]
src=R/'UQ/data/filters.csv'
df=pd.read_csv(src).query("axis=='n'")
r=df.query("filter=='Roes'").copy()
def masses(y):
 m={}
 for s in (R/f'LD2026/input/mass_1.mas{y}').read_bytes().splitlines()[36:]:
  if s.strip() and b'#' not in s[28:54]:m[int(s[9:14]),int(s[4:9])]=[float(s[28:42]),float(s[42:54])]
 return m
def calc(m,z,n,k=False):
 w={1:.5,0:-1,-2:1,-3:-.5}
 if k:w={i:w.get(i,0)+w.get(i-1,0) for i in range(-3,3)}
 try:
  a,e=np.array([m[z,n+i] for i in w]).T
  return ((1 if k else (-1)**int(n))*np.dot(a,list(w.values())),np.linalg.norm(e*list(w.values())))
 except KeyError:return np.nan,np.nan
old,new=masses(20),masses(26)
k=df.query("filter=='K' and 54<=Z<=66 and 86<=N<=96").copy()
for d,flag in [(r,False),(k,True)]:
 v=np.array([calc(new,z,n,flag) for z,n in zip(d.Z,d.N)])
 np.testing.assert_allclose(v,d[['measured','diag']],atol=1e-5)
r[['AME20','u20']]=[calc(old,z,n) for z,n in zip(r.Z,r.N)]
r['res']=r.measured-r.LD9
r['change']=r.measured-r.AME20
r['pct']=100*(r.ratio-1)
assert len(r)==2151 and r.pct.count()==425
print(r[['measured','res','change','pct']].describe(),k.measured.describe())
print(r.loc[r.change.abs().idxmax(),['Z','N','change']])
print(k[k.Z==56][['N','measured','diag']])
# Each 2D section is a projection of the same rows as the corresponding 3D view.
titles=[
['Shell signatures across the nuclear chart','核素图上的闭壳特征'],
['Structure beyond the nine-term liquid drop','九项液滴模型之外的局域结构'],
['Changes between mass evaluations','两次质量评估之间的变化'],
['Neutron parity along isotopic chains','同位素链上的中子数奇偶性'],
['How mass correlations change precision','质量关联对精度的影响'],
['Local shell-gap changes near N = 90','N = 90 附近的局域壳隙变化']]
caps=[
['The opposite tin extrema at N = 82 and 84 share the same three-point peak. They are correlated.','锡链 N = 82 和 84 的反向极值来自同一个三点指标峰，二者相关。'],
['Subtracting LD9 leaves a sharp tin signal. The residual includes shell effects and other model deficiencies.','扣除 LD9 后锡链仍有尖峰。残差包含壳效应和模型未能描述的其他贡献。'],
['Only common four-mass combinations enter. Shared inputs prevent a direct significance test of the shifts.','仅比较两版共有的四质量组合。由于输入相关，不能直接由差值判断显著性。'],
['The two sequences sample different neutron numbers. Their separation alone cannot establish a pairing effect.','两组序列对应不同中子数。仅凭分离程度不能确定配对效应。'],
['Only 425 of 2,151 positions have full AMDC coverage. A negative value means a smaller propagated uncertainty.','2151 个位置中仅 425 个具有完整 AMDC 协方差。负值表示传播后的不确定度减小。'],
['The Ba minimum at 90.5 marks rapid local change. Deformation requires independent spectroscopic evidence.','钡链在 90.5 处的极小值表示局域快速变化。确认形变还需要独立的谱学证据。']]
cases=[('measured',50,'Sn','Rᴼᴱˢ'),('res',50,'Sn','R − LD9'),('change',65,'Tb','2026 − 2020'),('measured',50,'Sn','Rᴼᴱˢ'),('pct',52,'Te','100 (σ AMDC / σ diag − 1)'),('measured',56,'Ba','K')]
colors=['#144778','#2885b4','#badcea','#f3f2ed','#f5c99e','#df693f','#90233a']
cm=mpl.colors.LinearSegmentedColormap.from_list('ink',colors)
ink='#183449';blue='#1376a1';red='#c34324'
web=[];rows=[]
for i,(key,z,sym,label) in enumerate(cases):
 d=(k if i==5 else r).dropna(subset=[key]).copy()
 if i==3:d=d.query("44<=Z<=60 and 68<=N<=96").copy()
 d['x']=d.N+(.5 if i==5 else 0);d['value']=d[key]
 d=d.sort_values(['Z','x'])
 unit='%' if i==4 else 'keV';xn='N + ½' if i==5 else 'N'
 c=d[d.Z==z];v=d.value.to_numpy()
 lim=max(abs(v));w=[70,70,2,70,1,50][i];norm=AsinhNorm(w,vmin=-lim,vmax=lim)
 marks=[90] if i==5 else [82] if i==3 else [50,82,126]
 d['example']=i+1
 rows.append(d[['example','Z','N','x','value','measured','diag','full','LD9','LD9_fit_SE','AME20','u20','status']] if i!=5 else d[['example','Z','N','x','value','measured','diag','full','status']])
 web.append(dict(t=titles[i],c=caps[i],label=label,unit=unit,x=xn,z=z,sym=sym,w=w,marks=marks,data=json.loads(d.reindex(columns=['x','Z','value','measured','diag','full','LD9','AME20','u20']).to_json(orient='values',double_precision=10))))
 for lang,L in enumerate(['EN','ZH'] if not __import__('os').getenv('WEB_ONLY') else []):
  def t(a,b):return [a,b][lang]
  mpl.rcParams.update({'font.family':t('DejaVu Sans','Noto Sans CJK JP'),'font.size':9,'text.color':ink,'axes.labelcolor':ink,'xtick.color':ink,'ytick.color':ink,'axes.edgecolor':'#718593','pdf.fonttype':42,'axes.linewidth':.7})
  f=plt.figure(figsize=(12,6.6))
  f.text(.04,.937,titles[i][lang],size=17,weight='bold')
  f.text(.957,.942,'AME2026   /   %02d'%(i+1),ha='right',size=10,color='#526c7c')
  f.text(.04,.864,'a    '+label.replace('Rᴼᴱˢ',r'$R_n^{\mathrm{OES}}$')+'  ('+unit+')',weight='bold',size=12)
  f.text(.54,.864,'b    '+t('Chart projection','核素图投影'),weight='bold',size=12)
  f.text(.54,.469,'c    '+sym+'    Z = '+str(z),weight='bold',size=12)
  a=f.add_axes([.01,.176,.49,.665],projection='3d',computed_zorder=False)
  a.set_proj_type('ortho');a.view_init(27,-59);a.set_box_aspect((1.5,1,1),zoom=.94)
  for axis in (a.xaxis,a.yaxis,a.zaxis):
   axis.pane.fill=False;axis.pane.set_edgecolor('#d4e0e5');axis._axinfo['grid'].update(color='#e2e9eb',linewidth=.5)
   axis.set_major_locator(MaxNLocator(5))
  low,high=v.min()-.12*np.ptp(v),v.max()+.13*np.ptp(v)
  a.set(zlim=(low,high),xlabel=xn,ylabel='Z');a.tick_params(labelsize=8,pad=1)
  # Project onto displaced planes, join only observed neighbours, or draw signed bars.
  if i==0:
   for xx,yy,zz in [(d.x,d.Z,np.full(len(d),low)),(d.x,np.full(len(d),d.Z.min()-6),v),(np.full(len(d),d.x.min()-7),d.Z,v)]:
    a.scatter(xx,yy,zz,c=v,cmap=cm,norm=norm,s=3,linewidths=0,alpha=.27,depthshade=False,zorder=0)
  if i in (1,3):
   from mpl_toolkits.mplot3d.art3d import Line3DCollection
   pts={(x,y):h for x,y,h in zip(d.x,d.Z,v)}
   for dx,dy in ([(1,0),(0,1)] if i==1 else [(2,0)]):
    seg=[[(x,y,h),(x+dx,y+dy,pts[x+dx,y+dy])] for (x,y),h in pts.items() if (x+dx,y+dy) in pts]
    a.add_collection3d(Line3DCollection(seg,colors=[(blue if int(q[0][0])%2==0 else red) if i==3 else ink for q in seg],alpha=.68 if i==3 else .22,linewidths=.65 if i==3 else .32),autolim=False)
  if i==2:
   jj=np.abs(v)>=50
   a.plot(d.x[jj],d.Z[jj],v[jj],ls='none',marker='o',ms=4,mfc='none',mec=ink,mew=.5)
  if i==5:
   a.bar3d(d.x-.32,d.Z-.32,np.minimum(0,v),.64,.64,np.abs(v),color=cm(norm(v)),edgecolor='#425a6c',linewidth=.16,shade=True)
  else:a.scatter(d.x,d.Z,v,c=v,cmap=cm,norm=norm,s=14 if len(d)<500 else 5,linewidths=.12,edgecolors='#708a99',depthshade=False)
  for m in marks:a.plot([m,m],[d.Z.min(),d.Z.max()],[low]*2,color='#97a8af',ls='--',lw=.8)
  if i in (1,3):a.set(xlim=(d.x.min()-1,d.x.max()+1),ylim=(d.Z.min()-1,d.Z.max()+1))
  a.scatter(c.x,c.Z,c.value,s=22,facecolors='none',edgecolors=ink,lw=.8,zorder=6)
  b=f.add_axes([.60,.56,.355,.27]);g=f.add_axes([.60,.169,.355,.255])
  for ax in [b,g]:
   ax.spines[['top','right']].set_visible(False);ax.tick_params(length=3);ax.xaxis.set_major_locator(MaxNLocator(7,integer=True))
  b.scatter(d.x,d.Z,c=v,cmap=cm,norm=norm,s=30 if i==5 else 7 if i==3 else 3.2,marker='s',linewidths=.12,edgecolors='#9aa9ae')
  b.set_ylabel('Z');b.set_xlabel(xn,loc='right',labelpad=-2);b.axhline(z,c=ink,lw=.7,ls=':')
  for m in marks:
   b.axvline(m,color='#5a7383',lw=.7,ls='--')
   if c.x.min()<=m<=c.x.max():g.axvline(m,color='#91a5af',lw=.8,ls='--')
  g.axhline(0,color='#99acb5',lw=.6)
  def line(y,color,name,err=None,mask=None,step=1,marker='o'):
   q=c if mask is None else c[mask];q=q.set_index('x').reindex(np.arange(q.x.min(),q.x.max()+.1,step))
   g.errorbar(q.index,q[y],yerr=q[err] if err else None,fmt=marker+'-',lw=1.15,ms=3.5,c=color,label=name,capsize=1.6)
  if i==3:
   line('value',blue,t('Even N','偶 N'),'diag',c.N%2==0,2);line('value',red,t('Odd N','奇 N'),'diag',c.N%2==1,2,'s')
  elif i==1:
   line('measured',blue,'AME2026','diag');line('LD9',red,'LD9',marker='s')
  elif i==2:
   line('measured',blue,'AME2026','diag');line('AME20',red,'AME2020','u20',marker='s')
  else:line('value',blue,sym,None if i==4 else 'diag')
  if i in (1,2,3):g.legend(loc='lower right',bbox_to_anchor=(1,1.008),ncol=2,frameon=False,fontsize=8,borderaxespad=0)
  g.set_xlabel(xn);g.set_ylabel(unit);g.margins(y=.14,x=.045)
  cb=f.colorbar(mpl.cm.ScalarMappable(norm=norm,cmap=cm),cax=f.add_axes([.063,.182,.415,.017]),orientation='horizontal')
  ticks=[[-3000,-500,-100,0,100,500,3000],[-500,-50,-5,0,5,50,500],[-90,-10,-1,0,1,10,90],[-500,-200,-50,0,50,200,500]][1 if i==2 else 2 if i==4 else 3 if i==5 else 0]
  cb.set_ticks([v for v in ticks if abs(v)<=lim]);cb.ax.xaxis.set_major_formatter(mpl.ticker.StrMethodFormatter("{x:g}"));cb.ax.minorticks_off();cb.ax.tick_params(labelsize=8)
  details=[t('Faint copies project the data onto the three coordinate planes.','淡色点为三个坐标面上的投影。'),t('Mesh edges join adjacent data only.','网格仅连接相邻数据。'),t('Additional rings mark changes of at least 50 keV in magnitude.','另用圆圈标出绝对变化至少为 50 keV 的位置。'),t('Blue and red lines join even and odd N separately.','蓝、红线分别连接偶、奇中子数。'),t('Gaps indicate unavailable covariance or masses.','空缺表示协方差或质量不可用。'),t('Columns extend from zero to the observed value.','各柱从零延伸至观测值。')][i]
  f.text(.04,.055,details,size=8.5,color='#536e80')
  f.text(.04,.087,caps[i][lang],size=10)
  f.text(.04,.027,t('The dotted line denotes the selected chain. Colour uses an asinh scale. ','点线标记所选同位素链，颜色采用反双曲正弦标度。')+t('Panel c shows ±1σ from diagonal mass errors where applicable.','图 c 中适用时显示质量对角误差传播得到的 ±1σ。')+'   n = '+str(len(d)),size=8.5,color='#536e80')
  for ext in ['png','pdf']:f.savefig(P/f'fig{i+1}_{L}.{ext}',dpi=210)
  plt.close(f)
pd.concat(rows).to_csv(P/'values.csv',index=False)
(P/'index.html').write_text((P/'viewer.html.in').read_text().replace('DATA_HERE',json.dumps(web,ensure_ascii=False)).replace('PLOTLY_HERE',get_plotlyjs()))
