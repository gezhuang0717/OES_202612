# OES V4.5 | Liquid-drop benchmarks and AMDC uncertainties

## Uncertainty edition | 不确定度版

[English paper](../UQ/EN/OES_UQ_EN.pdf) · [中文论文](../UQ/ZH/OES_UQ_ZH.pdf) · [Guide](../UQ/EN/LD_guide_EN.pdf) · [中文报告](../UQ/ZH/LD_guide_ZH.pdf) · [Fit errors](../UQ/data/fit_metrics.csv) · [Filter errors](../UQ/data/filters.csv) · [Paired intervals](../UQ/data/paired.csv) · [Rebuild ZIP](../downloads/OES_uncertainty.zip) · [Methods and limitations](../UQ/)


## Refit the masses | 质量拟合与历史参数比较

[Complete ZIP](../downloads/LD_fit_complete.zip) · [APS supplement](../LD2026/comparison/Fit_EN.pdf) · [中文手册](../LD2026/comparison/Fit_ZH.pdf) · [Four raw files](../LD2026/input/) · [Reader and equations](../LD2026/basis.py) · [Fit](../LD2026/fit.py) · [Iterations](../LD2026/results/iterations.csv) · [Historical test](../LD2026/benchmark.py) · [Results](../LD2026/results/benchmark.csv)

Paper LD5 = Fixed, LD9 = Curvature. The code label LD5 is a separate exponent trial. Run the five commands in the supplement from LD2026. AM20 sets the exponent, AM26 supplies the paper coefficients, NU20 and NU26 are separate ground-state checks. V45/compare.py consumes the saved fits.

正文五项对应 Fixed，九项对应 Curvature。代码中的 LD5 为另一指数试验。请在 LD2026 目录按手册执行五条命令。两版 NUBASE 分别重拟合，正文采用 AME2026 系数。


[JYU chart](https://users.jyu.fi/~zgexy/CoN_PT/) · [于韦斯屈莱大学核素图](https://users.jyu.fi/~zgexy/CoN_PT/zh.html) · [OES calculator and plots](https://gezhuang0717.github.io/oes/)
[English article](EN/OES_V45_EN.pdf) · [中文论文](ZH/OES_V45_ZH.pdf) · [English guide](EN/LD_guide_EN.pdf) · [中文手册](ZH/LD_guide_ZH.pdf) · [Reproduction archive](../downloads/OES_V45.zip)

This edition integrates the paired manuscripts from OES_final_ALL.zip (SHA-256 5f778f7e415c07d5764f4f1f34a77136ad99a5b3907c7ab283b800f7a6a2fc8f). Both papers use APS REVTeX 4.2 PRC reprint style. Section XII gives Eqs. (28) and (29), Table XIX with all terms and the 132Sn calculation, Table XX with matched uncertainties, Fig. 11 comparing the models, and Fig. 12 covering 60 endpoints. The section starts on page 23 in English and page 22 in Chinese. Use PDF and TeX for pagination, cross-references and equations. HTML, Word and Markdown are reflowed editing copies.

本版以新上传的中英文配对稿为底本。两版第十二节、式（28）和（29）、表十九和二十、图十一和十二逐一对应。中文稿第 22 页为完整公式和参数定义，第 23 页为系数和各滤波器的协方差对照。原稿中的核子数奇偶性与核态空间宇称分开表述。此前以 GitHub 版本为底本的稿件另存于 [V44](../V44/)。

## Inputs and comparison

- [29 filter and axis comparisons](data/summary.csv) and [57,662 evaluations in keV](data/filters.csv). R and Roes share support. Proton and neutron contrasts can be related by sign. Rows are dependent.
- [Tin-132 term contributions](data/Sn132.csv), [coefficients](data/coefficients.csv), [calibration project](../LD2026/). Use Fixed and Curvature rows of AM26. The older calibration label LD5 denotes a free-exponent trial, distinct from Fixed.
- [Covariance subset](data/cov_nu2.csv) stores AMDC IDs and the original squared nano-u values. Derived from covariance.mas26, SHA-256 445210bd7ee925160a4167276de00af3aea59a383d8634ec5a203458055a43c0, archived in the 102Tc research workspace. The official data provider is the [Atomic Mass Data Center](https://www-nds.iaea.org/amdc/). The original lower triangle has 1,112,286 entries. Only required pairs are distributed here. This snapshot was checked against the V4.3 primary coverage numbers. No missing entry is imputed.
- The paired comparison uses AME2026 experimental covariance. No AME2020 covariance or cross-edition correlations are assumed. The calibration coefficients are fixed and no generalized least-squares refit is implied. The 2020 and 2026 calibration histories and bootstrap parameter covariance are separate.
- For each row, measured, LD5, LD9 are central values. diag, full and bound are diagonal, complete and worst-case uncertainties. ratio is full divided by diag. The four abs columns are absolute model deviations divided by experimental uncertainty, dimensionless descriptive diagnostics. Empty LD values mark inputs outside the fit domain. Empty full values mark unavailable covariance. In summary.csv, total and covered refer to the central Z cut. med_diag, med_full and paired ratio quantiles all use covered. ld_n requires every nuclear input in the LD domain. ld_covered is its intersection with covered. matched5 and matched9 are RMS on that intersection. No correlated errors are used as model weights.

## Reproduction | 复现步骤

Use Python 3.12, Tectonic, Noto Serif/Sans CJK SC and JP, Poppler and Pandoc. With Bash in this directory run

~~~bash
python -m pip install -r requirements.txt
python compare.py
python verify.py
python atlas.py
bash build.sh
~~~

For the independent V4.3 comparison add the original data/filters_long.csv path as the first argument of verify.py. Pass the original covariance.mas26 path to compare.py to rebuild the sparse covariance file. The distribution includes the numerical inputs needed for the default run. The archive includes the PDF and TeX, plotting assets and scripts. Editable companion formats are also available individually under EN and ZH. The original source is [V4.3](https://github.com/gezhuang0717/OES_202612/raw/9894914e098d7841b3ca6b01e427aecea41a93c9/downloads/OES_V4_3_full.zip). Earlier plots and analysis remain in that project. The integrated manuscript corrects the missing factor of one half in the amplitude expansion of K.

在当前目录按上述顺序运行。compare.py 重建逐核结果及汇总表，verify.py 检查恒等式与样本，atlas.py 绘制双语图，build.sh 生成文章、手册及可编辑版本。compare.py 可另加原始 covariance.mas26 路径重建稀疏表。验证旧稿时可在 verify.py 后附原版 filters_long.csv 路径。实验协方差仅用于 AME2026 滤波器误差传播。空白表示缺项，不代表零。拟合系数的自助抽样协方差与实验质量协方差分开保存。

## Files used to build the paper

The two original.txt files are the exact submitted TeX sources. The generator inserts the same science section in each, corrects the missing half in the K decomposition, and uses the existing V4.3 author identification. section.txt holds paired paragraphs, refs.txt the additional references, how.txt the operating notes. The original source manuscripts are retained for comparison. Numerical provenance of the endpoint figure is in [V4.3](../V4_3_full/) and data/endpoint.csv. All 10 original figures per edition are retained. The validation log includes checks against the previous 31,159 rows. The supplied private reports and unrelated files are excluded.
