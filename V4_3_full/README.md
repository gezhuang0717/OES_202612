# V4.3 | Two-neutron residuals and OES increments
[English manuscript](EN/OES_V4_3_full_EN.pdf) · [中文论文](ZH/OES_V4_3_full_ZH.pdf)

Both language editions retain the V4.1 tables, derivations and figures. Three additional figures show the midpoint construction, controlled responses and isotope chains. The five hypotheses are framed as research questions. Original figure assets remain available for comparison.

Run python rn.py with Python 3.12, matplotlib, pandas, numpy and Noto Sans CJK JP. Input data/mass_1.mas26 is the archived AMDC unrounded AME2026 file. The script excludes extrapolated values and requires Z ≥ 8. Compare the four-mass support (2151) with the five-mass intersection (2141). CSV energies are in keV. The final two console lines give Z, signed endpoint difference, diagonal error and correlation bound. Synthetic panels assume an even origin. The three chains are illustrative. No independent microscopic inference follows from the sign change. Run plots.py to reproduce the three V4.1 replacements. Compile the TeX file inside each language folder using Tectonic.

运行 python rn.py 重建三个新增图及质量差分表。能量单位为 keV，末两行依次给出质子数、端点差、对角误差及相关性上界。四质量残差支持2151个位置，五质量直接对照支持2141个位置。各语言目录内用 Tectonic 编译。本文为工作稿。

## V4.3
Run python extend.py after rn.py. Input filters_long.csv is the original V3 English AME2026 results table. The script checks the six-mass result against the sum of two OES increments within 0.00001 keV at every paired position, prints matched model errors and rebuilds endpoint.csv and both chart maps. M is neutron closure, net is the signed endpoint difference, diag assumes independent masses, bound is the sum of absolute weighted uncertainties. Model columns give predictions in keV. For two distinct chains subtract net, combine diag in quadrature and sum bound. The ZIP includes all active PDF figures and the new PNGs. Earlier artwork remains in the repository.

运行 python extend.py 重建端点差与核素图。输入来自第三版英文稿 AME2026 结果表。M 为中子闭壳数，net 为端点差，diag 为独立误差估计，bound 为标准不确定度上界。模型列为预测值，单位均为 keV。两条链作差时，对角误差按平方和开方，上界相加。
