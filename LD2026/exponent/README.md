# AME2026 pairing exponent

[Workbook](comparison.xlsx) · [Coefficients](parameters.csv) · [Filters](filters.csv) · [Reproduction](refit.py)

Run from LD2026 with OPENBLAS_NUM_THREADS=1 python exponent/refit.py after installing numpy, pandas, matplotlib, scipy and openpyxl. Keep the adjacent V45 and UQ directories. For the archive, run python verify.py restored first, then use restored/LD2026.

All six coefficient sets use the same 2592 AME2026 masses with equal weights. Reference uses p=1/2 for LD5 and AME2020 ten-block selection for LD9. CV26 selects p using ten contiguous proton-number blocks in AME2026. Profile26 minimizes the full AME2026 rms. Only the reference procedure fits separate coefficients on AME2020 for the 146-nucleus prediction. The frozen146 column reports that separate test. The blocked score used for selection is internal and has no independent test interpretation.

Coefficients, rms, the pairing amplitude at A=100 and its underlying coefficient are expressed in MeV. The exponent is dimensionless. Filter errors and changes from the reference are in keV. All uses every complete model stencil. Cov restricts to stencils with full experimental covariance coverage. Each paired interval uses 5000 whole-chain draws with fixed fits, grouping by Z for neutron filters and N otherwise. These intervals describe sample composition and exclude uncertainty in exponent selection. Monte Carlo standard errors can vary slightly with the resampling sequence. The script checks the reference residuals against UQ and the least-squares coefficients against QR.

## 中文

六组线性系数均由 AME2026 的 2592 个核等权拟合。参考方案的 LD5 固定 p=1/2，LD9 用 AME2020 分组交叉验证选择指数。CV26 用 AME2026 按质子数划分的十组交叉验证选取指数，profile26 直接最小化同一质量样本的均方根误差。146 个核的预测仅使用 AME2020 确定的参数。质量误差及系数单位为 MeV，指数无量纲，滤波误差及相对参考方案的变化单位为 keV。配对区间来自固定拟合下 5000 次整链重采样，不含指数选择的不确定度。
