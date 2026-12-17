# V4.2 | Two-neutron residuals and OES increments
[English manuscript](EN/OES_V4_2_full_EN.pdf) · [中文论文](ZH/OES_V4_2_full_ZH.pdf)

Both language editions retain the V4.1 tables, derivations and figures. Three additional figures show the midpoint construction, controlled responses and isotope chains. The five hypotheses are framed as research questions. Original figure assets remain available for comparison.

Run python rn.py with Python 3.12, matplotlib, pandas, numpy and Noto Sans CJK JP. Input data/mass_1.mas26 is the archived AMDC unrounded AME2026 file. The script excludes extrapolated values and requires Z ≥ 8. Compare the four-mass support (2151) with the five-mass intersection (2141). CSV energies are in keV. The final two console lines give Z, signed endpoint difference, diagonal error and correlation bound. Synthetic panels assume an even origin. The three chains are illustrative. No independent microscopic inference follows from the sign change. Run plots.py to reproduce the three V4.1 replacements. Compile the TeX file inside each language folder using Tectonic.

运行 python rn.py 重建三个新增图及质量差分表。能量单位为 keV，末两行依次给出质子数、端点差、对角误差及相关性上界。四质量残差支持2151个位置，五质量直接对照支持2141个位置。各语言目录内用 Tectonic 编译。本文为工作稿。
