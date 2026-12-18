# OES uncertainty edition | 奇偶交错与拟合不确定度

[English paper](EN/OES_UQ_EN.pdf) · [中文论文](ZH/OES_UQ_ZH.pdf) · [Guide](EN/LD_guide_EN.pdf) · [中文报告](ZH/LD_guide_ZH.pdf) · [Rebuild ZIP](../downloads/OES_uncertainty.zip)

Tables XIX–XXI cover term errors, the 29 filter comparisons and historical sets. The paired test uses 5000 whole-chain bootstrap draws. The difference is LD9 minus LD5. Negative favors LD9. An interval crossing zero leaves the direction uncertain. Multiple comparisons are unadjusted. No independent measurement is implied by a NUBASE cross-check.

## Data dictionary | 数据说明

- [fit_metrics.csv](data/fit_metrics.csv) contains all 42 coefficient sets in MeV with conditional SE, residual RMS, mean absolute error and signed bias with chain SE. Fixed is the paper LD5, Curvature is LD9. LD5 in this CSV is a different free-exponent trial. AM and NU mean AME and NUBASE. common20 and common26 use the same 2446 nuclei. Condition numbers and counts are diagnostics. No uncertainty is assigned to conventions, literature constants or exact counts.
- [scores.csv](data/scores.csv) gives AME2020 validation scores and 146 extra nuclei. p_min/max and CV_min/max omit one scoring block from an existing grid. Training folds are unchanged. These are sensitivity ranges. SE for coefficients and predictions holds p and model choice fixed. Separate free-p exploratory profiles in LD2026 are outside this calculation.
- [predictions.csv](data/predictions.csv) gives mass excess and its uncertainty in keV. B, Bfit, resid, B_diag_MeV and Bfit_SE_MeV are in MeV. The diagonal conversion includes H and neutron uncertainties. For front, source indicates the training edition, targets are AME2026. Residual means model minus data.
- [filters.csv](data/filters.csv) uses keV. measured has experimental standard uncertainties diag and full and a worst-case bound. Blank full indicates unavailable accepted covariance, blank LD indicates incomplete domain. ratio and normalized deviations are dimensionless diagnostics. LD5_fit_SE and LD9_fit_SE use the covariance of the fitted coefficients after combining all stencil weights. A fit SE describes the precision of the fitted mean. It excludes omitted physics. Experimental and fit errors share data. No independent quadrature sum is justified for the residual.
- [summary.csv](data/summary.csv) summarizes 1000-draw chain SE for fixed-model RMS on the full LD domain and its intersection with accepted AMDC coverage. Ratio percentiles describe observed variation. [paired.csv](data/paired.csv) gives paired 5000-draw SE and 95% marginal percentile intervals on differences. Use the paired differences directly. Small differences in marginal SE between tables reflect separate draws. Mixed filters use central Z. Proton filters use central N. Overlapping inputs across groups can leave residual dependence. Sparse subsets require caution.
- [Sn132.csv](data/Sn132.csv) gives individual term errors. The sum uses the full coefficient covariance. [history.csv](data/history.csv) gives mass and local RMS errors with 5000 draws. The Royer–Gautier shell correction is deliberately omitted. Published coefficients have no assigned SE here. See [source comparison](../LD2026/comparison/Fit_EN.pdf).
- Older manuscript figures, external mass model outputs, correlations, regional skill estimates and descriptive summaries retain original uncertainty coverage. An absent uncertainty is unknown. This release adds LD uncertainty and does not infer a complete experimental covariance matrix or a joint residual prediction interval.

## Reproduce

From the repository root or extracted ZIP use Python 3.12, Bash, Tectonic, Pandoc, Poppler and the fonts specified by the V45 sources. The ZIP includes inputs and scripts to regenerate the output tables and editable editions. To repeat the original fit first, run fit.py inside LD2026. For the standard uncertainty run use

~~~bash
python -m pip install -r LD2026/requirements.txt
cd UQ
export OPENBLAS_NUM_THREADS=1
python analysis.py
python paired.py
bash build.sh
python validate.py
~~~

analysis.py refits 1000 samples per calibration and checks the six stored covariance matrices. It reads the published operator definitions in V45/compare.py. paired.py evaluates fixed residuals and historical sets. edit.py builds the paired TeX sources. companions.py converts typeset sources. validate.py adds MAE and bias SE and checks outputs. PDF and TeX govern layout. Word, HTML and Markdown reflow.

## 中文复现说明

解压后在根目录按上方命令执行。正文表十九至二十一分别列出各项误差、29 组滤波器比较及历史参数。fit_metrics.csv 的 Fixed 对应正文五项，Curvature 对应九项。代码 LD5 是另一自由指数试验。指数范围来自逐次删除一个验证组后重新评分，不能当作置信区间。模型选择与指数均固定时，按整条同位素链重拟合 1000 次，得到参数协方差。质量过剩及其误差用 keV，结合能和拟合标准误用 MeV。front 行使用 AME2020 拟合和 AME2026 新增核检验。

filters.csv 中 diag、full 是实验标准不确定度，bound 是最坏情况上界。LD5_fit_SE 和 LD9_fit_SE 是拟合均值的标准误，单位均为 keV。空白代表缺失。模型偏差、实验误差和参数误差需区分。拟合与实验共享数据，不能独立平方相加。summary.csv 为固定模型的整链抽样结果。paired.csv 用同一批链配对抽样 5000 次，差值为九项减五项，区间为未作多重校正的 95% 百分位区间。中子和混合滤波器按中心质子数分组，质子滤波器按中心中子数分组。跨链共享质量可能保留相关性。旧图、外部模型、部分相关系数和区域统计量沿用原稿，未提供的误差不可视为零。
