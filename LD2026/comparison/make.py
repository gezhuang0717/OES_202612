from pathlib import Path
import subprocess as sp
import pandas as pd
d=pd.read_csv('../results/benchmark.csv')
u=pd.read_csv('../results/uncertainties.csv')
for lang in ['EN','ZH']:
 def t(a,b):return a if lang=='EN' else b
 title=t('From evaluated masses to liquid-drop coefficients','从评价质量到液滴模型系数')
 f='Fit_'+lang
 lines=[]
 def add(a,b=None):lines.append(a if b is None else t(a,b))
 add('# Calibration and data lineage','# 拟合与数据来源')
 add('The OES paper uses AM26 for its final coefficients. AM20 sets the nine-term exponent. NU20 and NU26 repeat the fits separately on NUBASE ground states. The evaluations share mass information, so pooling them would count nuclei twice. The archived files have been rerun locally. Their identity with a later live release has not been checked.','OES 正文采用 AM26 的最终系数。九项模型的指数由 AM20 选定。NU20 和 NU26 分别用 NUBASE 基态质量重新拟合。两套评价共享质量信息，合并会重复计数。本次复算使用归档文件，尚未逐字节核对在线最新版。')
 add('AM20 = mass_1.mas20 · NU20 = 2020_nubase_4.mas20.txt\n\nAM26 = mass_1.mas26 · NU26 = nubase_1.mas26')
 add('In basis.py, read selects state digit 0 for NUBASE. Exclude missing masses, any estimate marker (#) in mass or uncertainty, and nuclei with either N or Z below 8. The 2020 count falls from 3558 to 2550 to 2457. For 2026 it falls from 3723 to 2687 to 2592. Compare audit20.csv and audit26.csv by proton number Z and neutron number N. The maximum absolute AME–NUBASE mass-excess differences after cuts are 4.978 and 4.994 keV.','basis.py 的 read 只取 NUBASE 状态码 0。剔除质量缺失、质量或不确定度带估计标志（#）以及质子数 Z 或中子数 N 小于 8 的记录。2020 年样本从 3558 减至 2550，再减至 2457。2026 年从 3723 减至 2687，再减至 2592。按 Z、N 查阅 audit20.csv 和 audit26.csv。筛选后两版 AME 与 NUBASE 的质量过剩最大绝对差分别为 4.978 和 4.994 keV。')
 add(r'$$B_i=(Z\Delta_H+N\Delta_n-\Delta_i)/1000.$$')
 add('Each mass excess is in keV from the same file. The atomic binding proxy B in MeV retains electronic binding effects. For tin-132, AM26 gives 50 × 7288.971083 + 82 × 8071.31807 + 76546.541 keV, or 1102.843177 MeV. LD9 gives 1091.909 MeV. The residual is about −10.934 MeV near a double shell closure.','质量过剩均取自同一文件，单位为 keV。由原子质量换算的结合能 B 以 MeV 表示，保留电子结合能效应。以锡 132 为例，AM26 给出 50 × 7288.971083 + 82 × 8071.31807 + 76546.541 keV，即 1102.843177 MeV。LD9 给出 1091.909 MeV，在双幻数处残差约为 −10.934 MeV。')
 add('# What is fitted','# 拟合变量与求解')
 add(r'$$A=N+Z,\quad I=(N-Z)/A,\quad q=[(-1)^N+(-1)^Z]/2.$$')
 add(r'$$\begin{aligned}B_5(p)&=a_v A-a_s A^{2/3}-a_c Z(Z-1)A^{-1/3}\\ &\quad-a_a AI^2+a_p q A^{-p},\\ B_9(p)&=B_5(p)+a_{ss} A^{2/3}I^2-a_W|I|\\ &\quad+a_d Z^2/A-a_k A^{1/3}.\end{aligned}$$')
 add('Every term is refitted jointly within its model. The first five represent bulk saturation, missing surface neighbors, Coulomb repulsion, neutron–proton imbalance and pairing. The extensions describe surface asymmetry, the cusp near equal N and Z, a finite charge distribution and curvature. The negative fitted curvature coefficient adds binding in this convention.','各模型的全部系数同时求解。前五项描述体内饱和、表面近邻减少、库仑排斥、中子与质子不平衡及配对。新增项描述表面对称能、N 等于 Z 附近的尖点、电荷分布有限尺寸及曲率。按此符号约定，负曲率系数增加结合能。')
 add(r'$$\hat a(p)=\arg\min_a\sum_i[(X(p)a)_i-B_i]^2.$$')
 add('Each row of X contains the signed factors multiplying the coefficients. At fixed p, solve uses unweighted least squares in one linear solve. For LD5 select Fixed with p = 0.5. The code label LD5 is a different trial with p = 0.44647148. For LD9 select Curvature. Its nine linear coefficients are conditional on an extra tuned exponent.','矩阵 X 每一行由各系数所乘的带符号因子构成。固定 p 后，solve 一次求解等权线性最小二乘。正文 LD5 对应 Fixed，p = 0.5。代码中的 LD5 为另一试验，p = 0.44647148。正文 LD9 对应 Curvature，含九个线性系数，另有一个经调优的指数。')
 add('fit.py splits sorted AM20 proton numbers into ten contiguous blocks. For each of six bases it evaluates 21 exponents from 0 to 1 in steps of 0.05, then refines by bounded scalar minimization. Each fold fits nine blocks and predicts the tenth. Pool all held-out squared errors before taking the RMS. iterations.csv records 220 evaluations including the fixed check. The minimum gives p = 0.36495604 and 2.663 MeV. Frozen AM20 coefficients score 2.918 MeV on 146 additional nuclei. The overlap is 2446 nuclei and 11 leave the cuts.','fit.py 将 AM20 的质子数排序后分为十个连续区间。对六套基函数分别以 0.05 为步长扫描 0 到 1 的 21 个指数，再进行有界一维最小化。每轮用九组拟合并预测余下一组。合并全部留出残差后计算均方根。iterations.csv 含固定指数检查在内共 220 次评估。最优指数为 0.36495604，均方根为 2.663 MeV。冻结 AM20 系数后，在新增的 146 个核上得到 2.918 MeV。两版共有 2446 个核，另有 11 个核退出样本。')
 add('# Historical comparison','# 历史参数与同样本检验')
 add('R denotes G. Röpke, T denotes P. Teixeira-Dias, and G denotes G. Royer and C. Gautier [1–3]. R and T are teaching examples. G uses Eq. (7) with pairing from Eq. (5) and omits the shell correction solely for this test. Their reported 1.17 MeV includes shells on 1522 nuclei. The following RMS values are our calculations.','R、T、G 依次对应文献 [1–3]。前两组为教学示例。G 取 Royer 与 Gautier 的式（7）及式（5）的配对项，仅为本次检验移去壳修正。原文的 1.17 MeV 包含壳修正，样本为 1522 个核。下列均方根均为本次计算。')
 def table(head,rows):
  add('$$\\begin{array}{l'+'r'*(len(head)-1)+'}'+'&'.join(head)+r'\\\hline '+r'\\ '.join('&'.join(row) for row in rows)+r'\end{array}$$')
 x=d[d.source=='AM26']
 table(['','a_v','a_s','a_c','a_a','a_p','p'],[[l]+[str(round(v,5 if v<1 else 4)) for v in [r.volume,r.surface,r.coulomb,r.symmetry,r.pair,r.p]] for l,r in zip('RTG59',x.itertuples())])
 add('Coefficients in MeV, p dimensionless. Rows 5 and 9 are AM26 fits. Compare the absolute pairing contribution P at A = 100 for even–even nuclei. Columns 20 and 26 give mass RMS in MeV on each AME sample. The final column gives the AM26 RMS in keV of half the second neutron difference of residuals at 1185 odd centers with both neighbors.','系数单位 MeV，p 无量纲。第 5、9 行代表 AM26 的两套模型。P 为质量数 100 的偶偶核配对能，单位 MeV。20 和 26 列为两版 AME 全样本质量均方根误差，单位 MeV。末列为 AM26 中 1185 个左右邻核齐全的奇中子中心上，残差沿中子数二阶差分的一半的均方根，单位 keV。')
 table(['','P','20','26',r'D_3'],[[l,f'{r.pairing_A100_MeV:.3f}',f'{a:.3f}',f'{r.rms_MeV:.3f}',f'{r.odd_D3_keV:.2f}'] for l,r,a in zip('RTG59',x.itertuples(),d[d.source=='AM20'].rms_MeV)])
 add('The historical coefficients stay fixed. Rows 5 and 9 are refitted per edition and have an in-sample advantage. The local three-point error decreases less than the global error. This test does not measure the change between neighboring OES values.','历史参数固定。模型 5 和 9 针对各版重新拟合，具有样本内优势。局域三点误差降幅小于全局误差降幅。此检验与相邻奇偶交错值的增量检验不同。')
 add('# Coefficient stability and execution','# 系数稳定性与执行步骤')
 table(['','5','9'],[[k]+[next((f'{r.value:.4f}\\pm{r.SE:.4f}' for r in u.itertuples() if r.model==m and r.source=='AM26' and r.term==term),r'\cdots') for m in ['Fixed','Curvature']] for k,term in zip(['v','s','c','a','p','ss','W','d','k'],x.columns[8:])])
 add('AM26 values and standard errors in MeV use 1000 resamples of whole isotope chains at fixed p. uncertainties.csv gives percentile intervals. The scaled LD9 condition number is 1331. Interpret correlated coefficients jointly. Filter uncertainties from AMDC are propagated separately.','AM26 系数及标准误单位为 MeV，在固定 p 下按整条同位素链重采样 1000 次。uncertainties.csv 给出百分位区间。LD9 列归一化后的条件数为 1331，须联合解释相关参数。AMDC 质量协方差另用于滤波器误差传播。')
 add('In LD2026 use Python 3.12. Run the following in order.','在 LD2026 目录下使用 Python 3.12，按顺序运行。')
 add('~~~\npython -m pip install -r requirements.txt\npython fit.py\npython profile_fit.py\npython validate.py\npython benchmark.py\n~~~')
 add('profile_fit.py explores free exponents for each full sample, outside prediction scoring. validate.py checks 42 fits, 24 profiles and 21 prediction sets. benchmark.py checks eight solutions by pivoted QR and writes results/benchmark.csv. Compare results/coefficients.csv with V45/data/coefficients.csv before running compare.py and verify.py from V45. A mismatch calls for checking inputs, package versions and model labels before updating the paper.','profile_fit.py 对各完整样本扫描自由指数，结果不用于预测评分。validate.py 检查 42 次拟合、24 条指数剖面及 21 组预测。benchmark.py 用列主元 QR 核对八组解并生成 results/benchmark.csv。先比对 results/coefficients.csv 和 V45/data/coefficients.csv，再到 V45 运行 compare.py 和 verify.py。如有差异，更新论文前应检查输入、依赖版本与模型标签。')
 add('# Sources','# 文献')
 for i,(name,url) in enumerate([('G. Röpke, Karpacz lectures II (2021), slide 5','https://events.ift.uni.wroc.pl/event/68/sessions/27/attachments/110/170/Roepke_II.pdf'),('P. Teixeira-Dias, PH2510, Royal Holloway, p. 1','https://www.pp.rhul.ac.uk/~ptd/TEACHING/PH2510/nuclear-2-d.pdf'),('G. Royer and C. Gautier, nucl-th/0608064, Eqs. (5), (7)','https://arxiv.org/pdf/nucl-th/0608064'),('AMDC, AME and NUBASE. See input headers for edition citations','https://www-nds.iaea.org/amdc/')],1):add(f'[{i}] [{name}]({url})')
 Path(f+'.md').write_text('# '+title+'\n\n'+'\n\n'.join(lines))
 for ext in ['docx','html']:
  sp.run(['pandoc',f+'.md','-s','-o',f+'.'+ext]+(['--mathml','-M','pagetitle='+title] if ext=='html' else []),check=True)
 body=sp.check_output(['pandoc','-t','latex'],input='\n\n'.join(lines),text=True)
 Path(f+'.tex').write_text(r'\documentclass[aps,prc,reprint,amsmath,amssymb]{revtex4-2}'+'\n'+t('',r'\usepackage{xeCJK}\setCJKmainfont{Noto Serif CJK SC}')+r'\usepackage[colorlinks,urlcolor=blue]{hyperref}\begin{document}\title{'+title+r'}\author{Zhuang Ge}\maketitle \setlength{\arraycolsep}{1.9pt}'+body+r'\end{document}')
