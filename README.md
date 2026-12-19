# OES nuclear-mass diagnostics (AME2026)

[OES_EN_submission.zip](downloads/submission/OES_EN_submission.zip) · [OES_ZH_submission.zip](downloads/submission/OES_ZH_submission.zip) · [Submission build checks](downloads/submission/verify.txt) · [Citation review](Literature/evidence/full_text/README.md)

Figure 14 now fits one column. Table XXIII identifies the fixed parameter sets by first-author surname. Both source ZIPs contain one root TeX file and 14 vector figures. The Chinese ZIP includes its local fonts. Use XeLaTeX or Tectonic. The [citation register](Literature/evidence/full_text/citation_review.csv) covers all 317 occurrences. Full-text verification remains incomplete.

图 14 改为单栏，表 XXIII 采用第一作者姓氏。中英文投稿包分别包含主 TeX 文件和 14 幅矢量图，中文包另含字体。引文核查表列出 317 处引文，部分原文仍待核实。

**[Complete reproducible ZIP · 中英文稿、全部数据与作图程序](https://github.com/gezhuang0717/OES_202612/archive/9cda04adcbac24f0b47f20f02270f98144ab0767.zip)** · [597-file manifest](downloads/research/files.csv) · [Instructions](downloads/research/) · [Clean replay](downloads/research/replay.log)

[Fig. 14 English](Literature/EN/figures/endpoint.pdf) · [图 14 中文](Literature/ZH/figures/endpoint.pdf) · [60 isotopic chains](Literature/evidence/fig14_chains_keV.csv) · [360 isotope inputs](Literature/evidence/fig14_inputs.csv) · [Table XIX](Literature/evidence/table_XIX.csv) · [Fig. 10 sources](Literature/evidence/mass_sources.csv) · [Ref. 100](https://users.jyu.fi/~zgexy/CoN_PT/)

The AME2020 to AME2026 comparison gives two distinct cases above the follow-up thresholds, ⁶⁸Co and ⁸⁰Y. The ⁶⁸As result (1.996) is shown for comparison. Both scores in Fig. 2(c) use 5000 paired chain draws. See [Table XX validation](screen_check.py), [Table XXIII validation](history_check.py) and [format checks](logs/cross_format.txt).

两版 AME 的比较中，⁶⁸Co 和 ⁸⁰Y 满足筛查判据，⁶⁸As 仅作对照。图 2(c) 两组评分采用相同的 5000 次整链重抽样。图 14 标出全部 60 条同位素链和所用中子数。

[Uncertainty propagation | 不确定度传播](Literature/evidence/uncertainties.md) · [3131 contrasts](Literature/evidence/contrast.csv) · [18 chains](Literature/evidence/chains_u.csv) · [Fig. 2 EN](Literature/EN/figures/figB_comparison.pdf) · [图 2 中文](Literature/ZH/figures/figB_comparison.pdf) · [Fig. 2(c) data](Literature/axes/fig2c.csv) · [Score checks](logs/scores.txt) · [Citation contexts](Literature/evidence/claims.csv)

[Equation order](Literature/evidence/equations.csv) · [Physics and sequence checks](Literature/evidence/sequence.md) · [Run 1](logs/pass-1.log) · [Run 2](logs/pass-2.log) · [Run 3](logs/pass-3.log)

Equation (8) gives the truncation error for the smooth component. Appendix A 2 derives the coefficients. 实际计算仍直接使用式（7）的质量差分。

The new edition uses the [AME2026 evaluation of ⁸⁰Zr](Literature/evidence/Zr80.md) and derives the mass filters before interpreting them. Both editions passed a clean rebuild of all 14 figures. [28 rendering comparisons](downloads/research/compare-clean.txt) · [Embedded PDF checks](logs/embedded.txt)

新版采用 AME2026 的 ⁸⁰Zr 评价值。第 II 节先定义并推导质量滤波器，再解释物理意义。解压完整包后运行 `bash reproduce.sh`。

## Latest final manuscripts | 最新定稿 · 2026-12-19

[English PDF](Literature/EN/OES_EN.pdf) · [中文 PDF](Literature/ZH/OES_ZH.pdf) · [EN submission](downloads/OES_bib_EN.zip) · [中文 Mac 版](downloads/OES_bib_ZH.zip) · [Mac instructions](Literature/ZH/MAC.md) · [All 14 checked figures](Literature/plates_ZH.jpg)

[Fig. 11(b) covariance comparison | 协方差比较](OES3D/N90/Cov/) · [Plot](OES3D/N90/Cov/comparison.png) · [13 chains](OES3D/N90/Cov/chains.csv) · [130 cells](OES3D/N90/Cov/cells.csv)

Covariance table on English p. 26 and Chinese p. 23. Seven complete paired results and six bounded uncertainties. 协方差表见英文第 26 页、中文第 23 页。七条链具备完整矩阵，六条链给出不确定度上下限。

[First mentions and caption pages | 图表首次引用与页码](Literature/evidence/order.csv) · [Verification log](Literature/evidence/audit.log)

The 100-reference editions compare the Zr transition, the Hg–Pb–Po proton gap and deformed shells near N = 152. [Updated evidence](Literature/evidence/sources.md) · [Fig. 11 paired columns](OES3D/N90/paired.csv) · [Reproduction script](OES3D/N90/paired.py)

中英文新版共 100 篇文献，增加了锆同位素形变、铅区质子壳隙及 N = 152 形变闭壳的比较。文献表已同步更新。图 11 新增两列相加后偶中子数壳隙的比较。

[Coordinate audit and score reproduction | 坐标与模型评分复核](Literature/axes/) · [All 14 English figures](Literature/plates_EN.jpg)

Fig. 11(b) · EN p. 28, 中文第 25 页 · [130 gap pairs and uncertainties / 壳隙及不确定度](OES3D/N90/gaps.csv) · [Plot and independent calculation / 作图与复核](OES3D/N90/plate.py)

[Fig. 11 and six tested JYU tables](OES3D/N90/) · [Live JYU studio](https://users.jyu.fi/~zgexy/lab/#nuclear-3d-studio) · [Analysis and build checks](Literature/README.md)

The current papers include 14 figures per edition (all earlier figures plus the N = 90 plate) and add matched-chain comparisons, whole-chain parity tests and Sb variance budgets. [Verification code](Literature/evidence/recheck.py) · [Results](Literature/evidence/recheck.txt)

中英文各含 14 幅图，保留原有 13 幅图并新增 N = 90 壳隙差分图，新增同链配对比较、整链奇偶检验和 Sb 方差分解。

[Independent AMDC, LD5, LD9 and 204Pt checks](Audit/README.md) · [Code](Audit/verify.py) · [Results](Audit/log.txt)

AME2026 assigns 204Pt to the October input 26Fe.C. The July preprint is a sensitivity test. Both editions use paired whole-chain filter uncertainties. 铂-204 采用十月评价输入，七月预印本仅用于敏感性分析。两种语言版本均已统一滤波误差的配对整链抽样。

The [Argonne AME2026 file](https://www.anl.gov/sites/www/files/2026-12/mass_1.mas26.txt) matches the header date (24 Oct 2026, 17:19) and the 204Pt mass excess (−18139.544 ± 9.688 keV) used here. The recent-mass examples leave the evaluation unchanged. [All 18 mass excesses and uncertainties](Literature/evidence/mass_sources.csv) match the three experimental tables. The 271 derived comparisons were independently recomputed with diagonal uncertainties. [Bilinear and odd–odd response checks](Literature/evidence/test_pn.py) cover 64,000 cases.

18 项质量过剩及不确定度均核对至原始实验表，独立复算 271 行结果。双线性质量项与奇奇核额外结合的符号通过 64,000 项精确检验。

Table IV now gives the fractional responses and defines the peak change, noise gain and nominal per-mass precision limit. The ranges compare eight synthetic sensitivities.

表 IV 保留非整数响应，定义峰值变化、噪声增益和单个质量的名义精度上限。所列范围来自八种滤波器的合成灵敏度比较。

**Start with the PDFs in `Literature/`.** Each source ZIP contains the corresponding TeX file, typeset PDF and all 14 vector figures.

**请优先阅读以下中英文定稿。** 每个压缩包均含对应的 TeX 源文件、排版 PDF 和 14 幅矢量图。

| Language | Paper | Source | Word | Web | Markdown | Source package |
|---|---|---|---|---|---|---|
| English | [PDF](Literature/EN/OES_EN.pdf) | [TEX](Literature/EN/OES_EN.tex) | [DOCX](Literature/EN/OES_EN.docx) | [HTML](Literature/EN/OES_EN.html) | [MD](Literature/EN/OES_EN.md) | [ZIP](downloads/OES_bib_EN.zip) |
| 中文 | [PDF](Literature/ZH/OES_ZH.pdf) | [TEX](Literature/ZH/OES_ZH.tex) | [DOCX](Literature/ZH/OES_ZH.docx) | [HTML](Literature/ZH/OES_ZH.html) | [MD](Literature/ZH/OES_ZH.md) | [ZIP](downloads/OES_bib_ZH.zip) |

Figure 10 shows all 44 HFB-27 predictions on aligned axes with the substituted Ba data. The English figure is on page 25 and the Chinese figure on page 24. 图 10 采用共用横坐标的上下分图，完整显示 HFB-27 的 44 个预言值及相应的钡同位素数据。

[Six interactive figures • EN & 中文 | 六组三维图](OES3D/atlas/) · [Offline viewer](https://github.com/gezhuang0717/OES_202612/raw/main/OES3D/atlas/index.html)

[3D neutron OES plots | 三维中子奇偶交错图](OES3D/) · [Bilingual citation checks | 双语文献核查](Literature/README.md)

[Manuscript snapshot · ce51929](https://github.com/gezhuang0717/OES_202612/commit/ce51929647dfa0c678df8473f079b2136ae8e7fc) · [Figure 10 EN](Literature/EN/figures/figJ7_recent.pdf) · [图 10 中文](Literature/ZH/figures/figJ7_recent.pdf) · [Figure 9 EN](Literature/EN/figures/figG6_odd_proton.pdf) · [图 9 中文](Literature/ZH/figures/figG6_odd_proton.pdf) · [86 sources](Literature/evidence/sources.md) · [156 citation uses](Literature/evidence/claims.csv) · [Validation and open checks](Literature/README.md)

These are the current author manuscripts. Full-text citation review remains incomplete. Earlier paper editions are preserved below with the analysis files.

以上为当前作者定稿，部分引文尚待全文核查。下方保留历次稿件及分析资料。

## Earlier manuscripts | 早期论文

[English paper](Submission/EN/OES_EN.pdf) · [中文论文](Submission/ZH/OES_ZH.pdf) · [EN source ZIP](downloads/OES_EN.zip) · [中文源文件](downloads/OES_ZH.zip) · [Reference inventory](Submission/evidence/references.csv) · [Methods and numerical checks](Submission/)


## Uncertainty edition | 不确定度版

[English paper](UQ/EN/OES_UQ_EN.pdf) · [中文论文](UQ/ZH/OES_UQ_ZH.pdf) · [Guide](UQ/EN/LD_guide_EN.pdf) · [中文报告](UQ/ZH/LD_guide_ZH.pdf) · [Fit errors](UQ/data/fit_metrics.csv) · [Filter errors](UQ/data/filters.csv) · [Paired intervals](UQ/data/paired.csv) · [Rebuild ZIP](downloads/OES_uncertainty.zip) · [Methods and limitations](UQ/)


## Refit the masses | 质量拟合与历史参数比较

[Complete ZIP](downloads/LD_fit_complete.zip) · [APS supplement](LD2026/comparison/Fit_EN.pdf) · [中文手册](LD2026/comparison/Fit_ZH.pdf) · [Four raw files](LD2026/input/) · [Reader and equations](LD2026/basis.py) · [Fit](LD2026/fit.py) · [Iterations](LD2026/results/iterations.csv) · [Historical test](LD2026/benchmark.py) · [Results](LD2026/results/benchmark.csv)

Paper LD5 = Fixed, LD9 = Curvature. The code label LD5 is a separate exponent trial. Run the five commands in the supplement from LD2026. AM20 sets the exponent, AM26 supplies the paper coefficients, NU20 and NU26 are separate ground-state checks. V45/compare.py consumes the saved fits.

正文五项对应 Fixed，九项对应 Curvature。代码中的 LD5 为另一指数试验。请在 LD2026 目录按手册执行五条命令。两版 NUBASE 分别重拟合，正文采用 AME2026 系数。

 
## V4.5 · APS bilingual OES paper | 奇偶交错与液滴模型

[English paper](V45/EN/OES_V45_EN.pdf) · [中文论文](V45/ZH/OES_V45_ZH.pdf) · [Methods](V45/EN/LD_guide_EN.pdf) · [中文手册](V45/ZH/LD_guide_ZH.pdf) · [All formats, data and code](V45/) · [Reproduction ZIP](downloads/OES_V45.zip)

[University of Jyväskylä chart](https://users.jyu.fi/~zgexy/CoN_PT/) · [中文核素图](https://users.jyu.fi/~zgexy/CoN_PT/zh.html) · [Filter calculator and plots](https://gezhuang0717.github.io/oes/)

Both manuscripts use the paired source editions and include Section XII, Eqs. (28)–(29), Tables XIX–XX and Figs. 11–12.


## V4.4 · APS manuscripts and liquid-drop analysis | 双语论文及液滴模型

[English paper](V44/EN/OES_V44_EN.pdf) · [中文论文](V44/ZH/OES_V44_ZH.pdf) · [Methods and fit history](V44/EN/LD_guide_EN.pdf) · [中文手册](V44/ZH/LD_guide_ZH.pdf) · [Data, all editable formats and code](V44/) · [Reproduction ZIP](downloads/OES_V44.zip)

The updated guides define each LD5 and LD9 coefficient, work through tin-132, and compare diagonal and AMDC uncertainties. The original reports below remain available.


Private research repository of Zhuang Ge: original V3 sources, critical audit, and V4 development.

## Liquid-drop fits · AME and NUBASE 2020–2026

[Report](LD2026/LD_report.pdf) · [Code and all formats](LD2026/) · [Manual](LD2026/Manual.pdf) · [Full reproduction ZIP](downloads/LD2026.zip)

## V4.3 · Six-mass endpoint differences across 60 chains

[Download bilingual ZIP](https://github.com/gezhuang0717/OES_202612_new_physics/raw/main/downloads/OES_V4_3_full.zip) · [English PDF](V4_3_full/EN/OES_V4_3_full_EN.pdf) · [中文 PDF](V4_3_full/ZH/OES_V4_3_full_ZH.pdf) · [Analysis and figures](V4_3_full/) · [Data](V4_3_full/data/endpoint.csv)

## V4.2 · Neutron residuals and OES increments

[Download bilingual ZIP](https://github.com/gezhuang0717/OES_202612_new_physics/raw/main/downloads/OES_V4_2_full.zip) · [English PDF](V4_2_full/EN/OES_V4_2_full_EN.pdf) · [中文 PDF](V4_2_full/ZH/OES_V4_2_full_ZH.pdf) · [Analysis and figures](V4_2_full/)

## Full-length V4.1 manuscript · 完整修订稿

[Download English and Chinese ZIP](https://github.com/gezhuang0717/OES_202612_new_physics/raw/main/downloads/OES_V4_1_Full_EN_ZH.zip) · [English PDF](V4_1_full/EN/OES_V4_1_full_EN.pdf) · [中文 PDF](V4_1_full/ZH/OES_V4_1_full_ZH.pdf) · [Sources, figures and data](V4_1_full/)

V4.1 is the full working draft. For the earlier short edition, run `python downloads/rebuild_v4.py` from the repository root. [Checksums](downloads/SHA256SUMS.txt)

## Earlier versions and audit

- [Original Drive file archive (17 December 2026)](history/drive_originals_20261217/): original path structure, English and Chinese versions, code, figures, manuals, numerical data and historical packages.
- [Complete Drive inventory](DRIVE_INVENTORY.csv): original Drive file IDs, paths, byte counts, SHA-256 and Git blob IDs.
- [Independent V3 audit](review/20261217_v3_independent_audit/README.md): self-contained original audit, scripts, checks and output.
- [Critical referee report](review/20261217_v3_independent_audit/CRITICAL_REFEREE_REPORT.md): key scientific issues and required revisions.
- **[V4 revision master index](V4/README.md)** — revised manuscript, bilingual reports, standalone APS sources, scientific supplement, figures, results, reproducibility scripts and official source verification.
- [English clean APS manuscript](V4/EN/APS_submission/OES_V4_APS_clean_EN.pdf) · [English manuscript files](V4/EN/paper/)
- [中文 REVTeX 参考稿](V4/ZH/APS_submission/OES_V4_APS_clean_ZH.pdf) · [中文论文全部格式](V4/ZH/paper/)
- [English revisions and supplement](V4/EN/revision_report/) · [中文修订与手册](V4/ZH/revision_report/)
- [English clean supplement](V4/EN/APS_submission/supplement/) · [中文补充材料](V4/ZH/APS_submission/supplement/)
- [V4 scientific validation](V4/VALIDATION.md) · [reproducibility and source verification](V4/analysis/)

Preserve the exact V3 sources. V4 is a new revision, not a replacement for the historical archive. No submission is authorized by this archive.

[Precision benchmarks / 精度依据](Literature/evidence/precision.md)
