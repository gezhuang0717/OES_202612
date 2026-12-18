# OES V4.4 | Liquid-drop benchmarks and AMDC uncertainties

[English article](EN/OES_V44_EN.pdf) · [中文论文](ZH/OES_V44_ZH.pdf) · [English guide](EN/LD_guide_EN.pdf) · [中文手册](ZH/LD_guide_ZH.pdf) · [Reproduction archive](../downloads/OES_V44.zip)

The new section starts in Sec. VII (EN) and Sec. VI (ZH). Tables X–XI and XV–XVI respectively link each coefficient to its signed energy term and compare every filter. Figure 15 (EN) and Fig. 18 (ZH) compare the paired uncertainty ratio and model errors. The two original V4.3 editions had different tables and narrative. Each retains its own content and numbering. The new material draws on one shared dataset. The Chinese edition uses REVTeX with xeCJK. Both are APS-style author drafts. Use the PDF and TeX for equation numbering and pagination. DOCX, Markdown and embedded HTML are reading and editing copies and reflow equations and floats.

中文稿第六节、英文稿第七节给出完整的五项与九项公式。中文表十五至十六、英文表十至十一列出系数、基函数、物理含义、锡132算例和误差比较。两个原稿的正文及图表数量不同，本次保留各自的细节。新增部分采用同一份计算结果。排版及公式编号以 PDF 和 TeX 为准。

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

The language-specific original.txt files are layout-adapted inputs to write.py, section.txt pairs matching paragraphs, refs.txt supplies the new references, and how.txt contains each language's operating notes. The original V4.3 source archive is unchanged. Check validation.txt for numerical checks. Revisit the prose and worked examples before changing datasets.
