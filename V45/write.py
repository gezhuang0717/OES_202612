from pathlib import Path
import pandas as pd,numpy as np,re
df=pd.read_csv('data/summary.csv')
co=pd.read_csv('data/coefficients.csv').query("source=='AM26'").set_index('model')
b=co.loc['Curvature'];u=co.loc['Fixed']
A=132;Z=50;I=32/A
x=[A,-A**(2/3),-Z*(Z-1)/A**(1/3),-A*I**2,A**(-b.p),A**(2/3)*I**2,-abs(I),Z**2/A,-A**(1/3)]
keys='volume surface coulomb symmetry pair surface_sym wigner diffuse curvature'.split()
val=np.array(x)*b[keys].values
pd.DataFrame(dict(term=keys,basis=x,a9=b[keys].values,MeV=val)).to_csv('data/Sn132.csv',index=False)
sym=['v','s','c','a','p','ss','W','d','k']
basis=[r'A',r'-A^{2/3}',r'-Z(Z-1)A^{-1/3}',r'-AI^2',r'P A^{-p}',r'A^{2/3}I^2',r'-|I|',r'Z^2/A',r'-A^{1/3}']
terms=['Volume: saturation of short-range binding','Surface: fewer neighbours at the boundary','Coulomb: proton-pair repulsion','Bulk symmetry: neutron--proton imbalance','Pairing: extra even--even binding','Surface symmetry: finite-size reduction of cost','Wigner: cusp at equal neutron and proton numbers','Charge correction: finite diffuseness','Curvature: next power in the size expansion']
cn=['体积项：短程核力导致平均结合能趋于饱和','表面项：表面核子的近邻较少','库仑项：质子对之间的静电排斥','体对称项：中子数与质子数不平衡的能量代价','配对项：偶偶核的额外结合','表面对称项：有限尺寸减小不对称能代价','维格纳项：中子数与质子数相等处的尖点','库仑修正项：有限电荷弥散度的有效修正','曲率项：核尺寸展开的下一阶']
labels=dict(D3=r'\Delta^{(3)}',D4=r'\Delta^{(4)}',D5=r'\Delta^{(5)}',R='R',Roes=r'R^{\mathrm{OES}}',gap=r'\delta_2',K='K',Abar=r'\bar A',G=r'G_{\mathrm{OES}}',C='C',CD=r'C_\Delta',Vpn=r'\delta V_{pn}',V1=r'V_{1p1n}',End='T_n',S1='S_1',S2='S_2')
for lang in ['EN','ZH']:
 zh=lang=='ZH'
 def t(a,b):return b if zh else a
 def row(*args):return ' & '.join(args)+r'\\'+'\n'
 params=''
 for j,key in enumerate(keys):
  params+=row('$a_{'+sym[j]+'}$','$'+basis[j]+'$',t(terms[j],cn[j]),f'{u[key]:.6f}' if j<5 else '---',f'{b[key]:.6f}','$%+.3f$'%val[j])
 params+=row('$p$','---',t('Pairing exponent','配对指数'),'0.500000','0.364956','---')
 table=r'''\begin{table*}[tb]
\centering\footnotesize\setlength{\tabcolsep}{3.2pt}
\caption{'''+t(r'''AME2026 filter comparison in keV. Axis $n$ varies neutron number and $p$ varies proton number. Mixed operators appear once. $S_1,S_2$ remove one or two nucleons and $\delta_2$ denotes the two-nucleon gap. $L$ counts measured rows with central $Z\geq8$, $H$ those with complete AMDC entries. The next columns give median diagonal and covariance uncertainties on $H$, then the median paired ratio $r=u_c/u_d$. $J$ requires all nuclear inputs to have $Z,N\geq8$. $Q$ counts the intersection of $J$ and $H$. $E_i$ is the unweighted rms of LD$i$ minus data over the indicated set.''',r'''AME2026 滤波器比较，能量单位为 keV。$n$、$p$ 分别表示沿中子数、质子数方向，混合差分只列一次。$S_1,S_2$ 分别为单、双核子分离能，$\delta_2$ 为双核子壳隙。$L$ 为中心核 $Z\geq8$ 的实验行数，$H$ 为其中 AMDC 矩阵完整的行数。随后三列为 $H$ 上对角与完整标准不确定度的中位数及逐核比值 $r=u_c/u_d$ 的中位数。$J$ 要求全部参与差分的原子核满足 $Z,N\geq8$。$Q$ 为 $J$ 与 $H$ 的交集大小。$E_i$ 为相应集合内 LD$i$ 与实验差值的非加权均方根。''')+r'''}\label{covall}
\begin{tabular}{clrrrrrrrrrrr}\toprule
 & $F$ & $L$ & $H$ & $u_d$ & $u_c$ & $r$ & $J$ & $E_5(J)$ & $E_9(J)$ & $Q$ & $E_5(Q)$ & $E_9(Q)$\\\midrule
'''
 for ax in 'np':
  if ax=='p':table+=r'\midrule'+'\n'
  for name in labels:
   for a in df[(df.axis==ax)&(df['filter']==name)].itertuples():
    table+=row('pn' if name in ['V1','Vpn'] else ax,'$'+labels[name]+'$',str(a.total),str(a.covered),'%.2f'%a.med_diag,'%.2f'%a.med_full,'%.3f'%a.median,str(a.ld_n),'%.1f'%a.rms5,'%.1f'%a.rms9,str(a.ld_covered),'%.1f'%a.matched5,'%.1f'%a.matched9)
 table+=r'\bottomrule\end{tabular}\end{table*}'
 section='\n'.join(l.split('||')[-1 if zh else 0] for l in Path('section.txt').read_text().splitlines()).replace('PARAMETERS',params).replace('TABLE',table)
 refs=Path('refs.txt').read_text()
 src=Path(lang+'/original.txt').read_text()
 src=src.replace('AR PL KaitiM GB','Noto Serif CJK SC').replace(r'\date{\today}',t(r'\date{18 December 2026}',r'\date{2026 年 12 月 18 日}'))
 src=src.replace('同宇称','同奇偶性').replace('宇称分辨','按核子数奇偶性分辨').replace('宇称','奇偶性').replace('自旋奇偶性','自旋宇称')
 src=src.replace('The filter covariances are diagonal, and a cross-edition','The main survey uses diagonal mass errors. Section~\\ref{ldsec} adds complete AMDC propagation where available. Cross-edition').replace('滤波器协方差为对角形式，且跨版本协方差','主体统计使用质量误差的对角近似。第~\\ref{ldsec}~节另对完整的 AMDC 子矩阵作误差传播。跨版本协方差')
 src=src.replace('resolving 50~keV local structure requires mass','a nominal two-standard-deviation response to a single 50~keV mass shift requires equal mass').replace('分辨 50~keV 的局域结构需要','以两倍标准差识别单核 50~keV 的质量偏移需要')
 src=src.replace('The earlier 3249','The earlier 3249')
 if not zh:src=src.replace(r'\big[\ME(N{+}1)-2\ME(N)+\ME(N{-}1)\big]',r'[\ME(N{+}1)-2\ME(N)+\ME(N{-}1)]')
 src=src.replace(r'(-1)^N[A_N-A_{N+1}+\tfrac{1}{2}(A_{N-1}-A_{N+2})]',r'\tfrac{(-1)^N}{2}[A_N-A_{N+1}+A_{N-1}-A_{N+2}]')
 start=src.rfind(r'\section{',0,src.index(r'\label{sec:discussion}'))
 src=src[:start]+'\\clearpage\n'+section+'\n\n'+src[start:]
 abstract=t('Moving from LD5 to LD9 reduces the mass rms error from 3.178 to 2.446 MeV, yet the odd-neutron increment error increases from 222 to 268 keV. Complete mass covariances permit paired uncertainty estimates for 425 of the 2151 neutron residuals.','从五项到九项液滴模型，质量均方根误差由 3.178 降至 2.446 MeV，奇中子数位置的增量误差却由 222 增至 268 keV。2151 个中子残差中，425 个具备完整的质量协方差。')
 src=src.replace(r'\end{abstract}',abstract+'\n'+r'\end{abstract}').replace(r'\end{thebibliography}',refs+r'\end{thebibliography}')
 pos=src.index('\n',src.index(t(r'\section{Conclusions',r'\section{结论}')))+1
 src=src[:pos]+t(r'The two liquid-drop references in Sec.~\ref{ldsec} show why mass and local errors must be reported separately. At fixed inputs, covariance changes the uncertainty of a filter. Selecting only complete matrices also changes the nuclei being compared.',r'第~\ref{ldsec}~节的两种液滴参考模型表明，应分别报告整体质量误差与局部差分误差。给定输入时，协方差改变滤波器的不确定度；仅选用协方差完整的数据还会改变所比较的核素范围。')+'\n\n'+src[pos:]
 src=src.replace(r'\title{',r'\title{',1).replace(r'\date{',t(r'\author{Zhuang Ge}',r'\author{葛壮（Zhuang Ge）}')+'\n'+r'\date{',1)
 from links import link
 src=link(src,zh)
 Path(lang+'/OES_V45_'+lang+'.tex').write_text(src)
 pre=src[:src.index(r'\begin{document}')].split('% Auto-generated')[0]
 tr=pd.read_csv('data/scores.csv').set_index('model')
 trials=''.join(row(t1,*['%.4f'%q for q in tr.loc[t2,['p','CV','front_rms','front_MAE']]]) for t1,t2 in zip(['LD5','Free five','Z2','Surface','Wigner','Extended','Curvature'],['Fixed','LD5','Z2','Surface','Wigner','Extended','Curvature']))
 old=pd.read_csv('data/coefficients.csv').query("source=='AM20'").set_index('model')
 er=pd.read_csv('data/uncertainties.csv').query("source=='AM26'").pivot(index='model',columns='term',values='SE')
 terms2=''.join(row('$a_{'+sym[j]+'}$',*['%.5f'%a if np.isfinite(a) else '---' for a in [old.loc['Fixed',k],old.loc['Curvature',k],er.loc['Fixed',k],er.loc['Curvature',k]]]) for j,k in enumerate(keys))
 guide=pre+r'\graphicspath{{figures/}}\begin{document}'+'\n'+r'\title{'+t('Liquid-drop terms and AMDC mass uncertainties','液滴模型各项的物理意义与 AMDC 质量不确定度')+'}\n'+r'\date{18 December 2026}\maketitle'+'\n'+section+'\n'+Path(lang+'/how.txt').read_text()+'\n'+r'\begin{thebibliography}{9}'+'\n'+refs+r'\end{thebibliography}\end{document}'
 guide=guide.replace('TRIALS',trials).replace('TERMS',terms2)
 guide=link(guide,zh,True)
 Path(lang+'/LD_guide_'+lang+'.tex').write_text(guide)
