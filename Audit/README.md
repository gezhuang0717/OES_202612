# AMDC covariance, LD fits and the 204Pt ground state

[Fit coefficients and standard errors](fit.csv) · [Filter statistics](filters.csv) · [Paired standard errors and intervals](paired.csv) · [Run record](log.txt) · [Python](verify.py)

## Which 204Pt input belongs in the baseline?

[AME I, Table I, p. 320](https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120002.pdf#page=320) assigns the ground-state input to 26Fe.C. [AME II, p. 468](https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120003.pdf#page=468) identifies 2026Fe.C as an October communication from D. Freire-Fernández. The October 24 release gives −18139.544 ± 9.688 keV. Multiplying −19473.6 ± 10.4 micro-u by 0.93149410242 keV per micro-u gives −18139.54355 ± 9.68754 keV, agreeing within rounding. NUBASE gives −18140 ± 10 keV for state 0. The first isomer lies 1995.1 ± 0.7 keV above it.

[July preprint v1, Supplementary Table 3, p. 26](https://arxiv.org/pdf/2607.10894v1#page=26) gives −18023.27 ± 6.92 keV. The records distinguish the October input from the July value. They do not give a calibration history or cross-covariance. For preprint minus evaluation the change is +116.274 keV and its variance in squared keV is 6.92² + 9.688² − 2ρ(6.92)(9.688). With unknown ρ, 11.906 keV is only the zero-correlation scale. The two values must not be averaged as independent measurements. Figure 10 uses the July result solely for a sensitivity calculation.

## Reproduce from the repository root

Use Python 3.12 with numpy, scipy and pandas. Download the [AMDC files](https://amdc.impcas.ac.cn/web/masseval.html) without changing the existing inputs.

```bash
curl -fLO https://amdc.impcas.ac.cn/masstables/Ame2026/mass.mas26
curl -fLO https://amdc.impcas.ac.cn/masstables/Ame2026/covariance.zip
OPENBLAS_NUM_THREADS=1 python Audit/verify.py mass.mas26 covariance.zip
```

The full covariance file must match SHA-256 445210bd7ee925160a4167276de00af3aea59a383d8634ec5a203458055a43c0 after extraction. The downloaded mass file has SHA-256 31b5d160f0680dc1df4eafa36f01bfcb7777d5144a7e37321244b42c330b2f39. The local mass_1.mas26 retains extra digits for 1H, 2H, 3H and 3He. All other mass excesses, uncertainties and flags agree. NUBASE checks ground-state membership. The response is the atomic binding proxy in MeV, computed from neutral H, neutron and atomic mass excesses.

The test uses pivoted QR and ten contiguous proton-number blocks. LD5 denotes the row named Fixed in the historical tables, LD9 denotes Curvature. The row named LD5 in those files uses an independently optimized pairing exponent. A separate Brent search finds p ≈ 0.364955. Subsequent comparisons use the archived 0.364956041789 to match published rounding. Coefficients and their 1000 whole-chain refit standard errors are checked against the archived values. The separate fixed-residual draws measure sample composition. The log shows both an independent sample and a replay of the archived draws. The replay determines the mass rms uncertainties in the paper.

The script reconstructs the matrix from 1,112,286 entries and computes uncertainties from eigenvectors and eigenvalues for every complete window. The diagonal check allows the larger of 0.001 keV and 2% for rounding. Missing entries remain undefined. All 57,662 rows use the original centre list from UQ/data/filters.csv. Neutron OES centres are also enumerated independently. The 425 complete cases include one outside the LD domain. The median paired ratio and the ratio of medians summarize different distributions.

The revised comparison uses 5000 paired draws of entire chains for fixed filter residuals. Use the Roes draws for R because their squared residuals coincide. For mass rms use the replay SE values. This reconciles small Monte Carlo differences among older tables. Units in filters.csv and paired.csv are keV except counts and ratios. In paired.csv low and high bound the central 95% of LD9 minus LD5. Parameter uncertainty, sample composition and experimental uncertainty are separate quantities.

## 中文复核说明

在仓库根目录执行上述命令。AME 第一篇第 320 页将基态输入标为 26Fe.C，第二篇第 468 页列出十月私人通信。将 −19473.6 ± 10.4 微原子质量单位换算后得到 −18139.544 ± 9.688 keV。七月预印本与评价值相差 +116.274 keV。公开资料没有说明实验修订的具体原因，交叉协方差也未知。11.906 keV 仅为零相关假设下的参考尺度。图 10 保留替换检验，基准采用十月评价值。

独立计算采用列主元 QR 分解和十组连续质子数交叉验证。历史文件中的 Fixed 对应正文 LD5，Curvature 对应 LD9。系数标准误差采用整链重拟合 1000 次。质量均方根误差采用固定残差整链重采样 1000 次，滤波均方根误差统一采用 5000 次整链配对抽样。两种模型使用相同的链样本。读取完整协方差矩阵后，用特征分解传播实验不确定度，缺项保持未定义。独立枚举得到 2151 个中子交错增量，其中 425 个协方差完整，424 个同时满足液滴拟合范围。逐核比值中位数为 0.9923。上述抽样误差与质量测量误差分别报告。
