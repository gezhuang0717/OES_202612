# 从评价质量到液滴模型系数

# 拟合与数据来源

OES 正文采用 AM26 的最终系数。九项模型的指数由 AM20 选定。NU20 和 NU26 分别用 NUBASE 基态质量重新拟合。两套评价共享质量信息，合并会重复计数。本次复算使用归档文件，尚未逐字节核对在线最新版。

AM20 = mass_1.mas20 · NU20 = 2020_nubase_4.mas20.txt

AM26 = mass_1.mas26 · NU26 = nubase_1.mas26

basis.py 的 read 只取 NUBASE 状态码 0。剔除质量缺失、质量或不确定度带估计标志（#）以及质子数 Z 或中子数 N 小于 8 的记录。2020 年样本从 3558 减至 2550，再减至 2457。2026 年从 3723 减至 2687，再减至 2592。按 Z、N 查阅 audit20.csv 和 audit26.csv。筛选后两版 AME 与 NUBASE 的质量过剩最大绝对差分别为 4.978 和 4.994 keV。

$$B_i=(Z\Delta_H+N\Delta_n-\Delta_i)/1000.$$

质量过剩均取自同一文件，单位为 keV。由原子质量换算的结合能 B 以 MeV 表示，保留电子结合能效应。以锡 132 为例，AM26 给出 50 × 7288.971083 + 82 × 8071.31807 + 76546.541 keV，即 1102.843177 MeV。LD9 给出 1091.909 MeV，在双幻数处残差约为 −10.934 MeV。

# 拟合变量与求解

$$A=N+Z,\quad I=(N-Z)/A,\quad q=[(-1)^N+(-1)^Z]/2.$$

$$\begin{aligned}B_5(p)&=a_v A-a_s A^{2/3}-a_c Z(Z-1)A^{-1/3}\\ &\quad-a_a AI^2+a_p q A^{-p},\\ B_9(p)&=B_5(p)+a_{ss} A^{2/3}I^2-a_W|I|\\ &\quad+a_d Z^2/A-a_k A^{1/3}.\end{aligned}$$

各模型的全部系数同时求解。前五项描述体内饱和、表面近邻减少、库仑排斥、中子与质子不平衡及配对。新增项描述表面对称能、N 等于 Z 附近的尖点、电荷分布有限尺寸及曲率。按此符号约定，负曲率系数增加结合能。

$$\hat a(p)=\arg\min_a\sum_i[(X(p)a)_i-B_i]^2.$$

矩阵 X 每一行由各系数所乘的带符号因子构成。固定 p 后，solve 一次求解等权线性最小二乘。正文 LD5 对应 Fixed，p = 0.5。代码中的 LD5 为另一试验，p = 0.44647148。正文 LD9 对应 Curvature，含九个线性系数，另有一个经调优的指数。

fit.py 将 AM20 的质子数排序后分为十个连续区间。对六套基函数分别以 0.05 为步长扫描 0 到 1 的 21 个指数，再进行有界一维最小化。每轮用九组拟合并预测余下一组。合并全部留出残差后计算均方根。iterations.csv 含固定指数检查在内共 220 次评估。最优指数为 0.36495604，均方根为 2.663 MeV。冻结 AM20 系数后，在新增的 146 个核上得到 2.918 MeV。两版共有 2446 个核，另有 11 个核退出样本。

# 历史参数与同样本检验

R、T、G 依次对应文献 [1–3]。前两组为教学示例。G 取 Royer 与 Gautier 的式（7）及式（5）的配对项，仅为本次检验移去壳修正。原文的 1.17 MeV 包含壳修正，样本为 1522 个核。下列均方根均为本次计算。

$$\begin{array}{lrrrrrr}&a_v&a_s&a_c&a_a&a_p&p\\\hline R&15.75&17.8&0.711&23.7&11.18&0.5\\ T&15.5&16.8&0.72&23.0&34.0&0.75\\ G&15.7827&17.9042&0.72404&23.7193&11.0&0.5\\ 5&15.4931&17.1006&0.70066&22.7064&12.0416&0.5\\ 9&16.3682&23.7303&0.7403&31.8756&6.372&0.36496\end{array}$$

系数单位 MeV，p 无量纲。第 5、9 行代表 AM26 的两套模型。P 为质量数 100 的偶偶核配对能，单位 MeV。20 和 26 列为两版 AME 全样本质量均方根误差，单位 MeV。末列为 AM26 中 1185 个左右邻核齐全的奇中子中心上，残差沿中子数二阶差分的一半的均方根，单位 keV。

$$\begin{array}{lrrrr}&P&20&26&D_3\\\hline R&1.118&7.407&7.387&340.21\\ T&1.075&9.134&9.221&443.74\\ G&1.100&3.870&4.029&340.44\\ 5&1.204&3.078&3.178&354.92\\ 9&1.187&2.417&2.446&333.31\end{array}$$

历史参数固定。模型 5 和 9 针对各版重新拟合，具有样本内优势。局域三点误差降幅小于全局误差降幅。此检验与相邻奇偶交错值的增量检验不同。

# 系数稳定性与执行步骤

$$\begin{array}{lrr}&5&9\\\hline v&15.4931\pm0.0621&16.3682\pm0.2494\\ s&17.1006\pm0.1947&23.7303\pm1.5761\\ c&0.7007\pm0.0042&0.7403\pm0.0103\\ a&22.7064\pm0.1814&31.8756\pm0.9335\\ p&12.0416\pm1.8170&6.3720\pm0.7525\\ ss&\cdots&57.0777\pm4.7954\\ W&\cdots&55.3993\pm7.8947\\ d&\cdots&1.4081\pm0.1621\\ k&\cdots&-9.5710\pm2.6183\end{array}$$

AM26 系数及标准误单位为 MeV，在固定 p 下按整条同位素链重采样 1000 次。uncertainties.csv 给出百分位区间。LD9 列归一化后的条件数为 1331，须联合解释相关参数。AMDC 质量协方差另用于滤波器误差传播。

在 LD2026 目录下使用 Python 3.12，按顺序运行。

~~~
python -m pip install -r requirements.txt
python fit.py
python profile_fit.py
python validate.py
python benchmark.py
~~~

profile_fit.py 对各完整样本扫描自由指数，结果不用于预测评分。validate.py 检查 42 次拟合、24 条指数剖面及 21 组预测。benchmark.py 用列主元 QR 核对八组解并生成 results/benchmark.csv。先比对 results/coefficients.csv 和 V45/data/coefficients.csv，再到 V45 运行 compare.py 和 verify.py。如有差异，更新论文前应检查输入、依赖版本与模型标签。

# 文献

[1] [G. Röpke, Karpacz lectures II (2021), slide 5](https://events.ift.uni.wroc.pl/event/68/sessions/27/attachments/110/170/Roepke_II.pdf)

[2] [P. Teixeira-Dias, PH2510, Royal Holloway, p. 1](https://www.pp.rhul.ac.uk/~ptd/TEACHING/PH2510/nuclear-2-d.pdf)

[3] [G. Royer and C. Gautier, nucl-th/0608064, Eqs. (5), (7)](https://arxiv.org/pdf/nucl-th/0608064)

[4] [AMDC, AME and NUBASE. See input headers for edition citations](https://www-nds.iaea.org/amdc/)