from matplotlib.lines import Line2D
from matplotlib.patches import Patch
def key(f,name,zh,blue,red):
 def line(en,cn,c,m='',style='-',w=1.3,**kw):
  return Line2D([],[],label=cn if zh else en,color=c,marker=m,ls=style,lw=w,ms=4.5,**kw)
 even=line('Even $N$','偶数 $N$',blue,'o')
 odd=line('Odd $N$','奇数 $N$',red,'s','--')
 keys={
 'rn_geometry':[line('$S_{2n}$','$S_{2n}$',blue,'o'),line('Interpolation','线性插值','#233548',style='--'),line('Midpoint','中点',red,'o','None',mfc='white'),line('$R_n$','$R_n$',red,w=2.5),line(r'$\Delta_n^{(3)}$',r'$\Delta_n^{(3)}$',red,'s')],
 'rn_chains':[even,odd,line('Reference $N$','参考中子数','#98a5ad',style=':'),line('Diagonal error','对角误差','#233548','|','None',mew=2)],
 'rn_controls':[line(r'Residual $R_n$',r'残差 $R_n$',blue,'o'),line(r'Parity-adjusted $R_n^{\mathrm{OES}}$',r'奇偶修正 $R_n^{\mathrm{OES}}$',red,'s')],
 'closure_revised':[line('Mean','均值','#192733','o','None'),line('95% interval','95% 区间',blue,w=3),line('Adjusted interval','校正区间','#91b4ca'),line('Even','偶数',blue,'o','None'),line('Odd','奇数',red,'s','None')],
 'parity_revised':[line('AME2026 pairs','AME2026 相邻对',blue,'o','None'),Patch(color=blue,label='链内移位' if zh else 'Within-chain rotations'),line('Observed correlation','观测相关系数',red)],
 'recovery':[even,odd,line('Diagonal error','对角误差',blue,w=3),line('Upper bound','误差上界','#697886',w=1)]}
 h=keys[name]
 f.legend(handles=h,loc='outside upper center',ncols=len(h),frameon=False,fontsize=8.5,columnspacing=1.5,handletextpad=.55,handlelength=2,borderaxespad=.45)
