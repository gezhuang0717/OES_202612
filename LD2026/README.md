# Liquid-drop mass fits • 2020 and 2026

## Uncertainty edition | 不确定度版

[English paper](../UQ/EN/OES_UQ_EN.pdf) · [中文论文](../UQ/ZH/OES_UQ_ZH.pdf) · [Guide](../UQ/EN/LD_guide_EN.pdf) · [中文报告](../UQ/ZH/LD_guide_ZH.pdf) · [Fit errors](../UQ/data/fit_metrics.csv) · [Filter errors](../UQ/data/filters.csv) · [Paired intervals](../UQ/data/paired.csv) · [Rebuild ZIP](../downloads/OES_uncertainty.zip) · [Methods and limitations](../UQ/)


## Refit the masses | 质量拟合与历史参数比较

[Complete ZIP](../downloads/LD_fit_complete.zip) · [APS supplement](../LD2026/comparison/Fit_EN.pdf) · [中文手册](../LD2026/comparison/Fit_ZH.pdf) · [Four raw files](../LD2026/input/) · [Reader and equations](../LD2026/basis.py) · [Fit](../LD2026/fit.py) · [Iterations](../LD2026/results/iterations.csv) · [Historical test](../LD2026/benchmark.py) · [Results](../LD2026/results/benchmark.csv)

Paper LD5 = Fixed, LD9 = Curvature. The code label LD5 is a separate exponent trial. Run the five commands in the supplement from LD2026. AM20 sets the exponent, AM26 supplies the paper coefficients, NU20 and NU26 are separate ground-state checks. V45/compare.py consumes the saved fits.

正文五项对应 Fixed，九项对应 Curvature。代码中的 LD5 为另一指数试验。请在 LD2026 目录按手册执行五条命令。两版 NUBASE 分别重拟合，正文采用 AME2026 系数。

 
## V4.5 · APS bilingual OES paper | 奇偶交错与液滴模型

[English paper](../V45/EN/OES_V45_EN.pdf) · [中文论文](../V45/ZH/OES_V45_ZH.pdf) · [Methods](../V45/EN/LD_guide_EN.pdf) · [中文手册](../V45/ZH/LD_guide_ZH.pdf) · [All formats, data and code](../V45/) · [Reproduction ZIP](../downloads/OES_V45.zip)

[University of Jyväskylä chart](https://users.jyu.fi/~zgexy/CoN_PT/) · [中文核素图](https://users.jyu.fi/~zgexy/CoN_PT/zh.html) · [Filter calculator and plots](https://gezhuang0717.github.io/oes/)

Both manuscripts use the paired source editions and include Section XII, Eqs. (28)–(29), Tables XIX–XX and Figs. 11–12.


## V4.4 · APS manuscripts and liquid-drop analysis | 双语论文及液滴模型

[English paper](../V44/EN/OES_V44_EN.pdf) · [中文论文](../V44/ZH/OES_V44_ZH.pdf) · [Methods and fit history](../V44/EN/LD_guide_EN.pdf) · [中文手册](../V44/ZH/LD_guide_ZH.pdf) · [Data, all editable formats and code](../V44/) · [Reproduction ZIP](../downloads/OES_V44.zip)

The updated guides define each LD5 and LD9 coefficient, work through tin-132, and compare diagonal and AMDC uncertainties. The original reports below remain available.


[Report](LD_report.pdf) · [Manual](Manual.pdf) · [Complete package](../downloads/LD2026.zip) · [Scores](results/scores.csv) · [Coefficients](results/coefficients.csv) · [Free exponent](results/free_p.csv)

Both documents also ship as editable TeX, Markdown, HTML and Word. See the manual for source provenance, environment and tests. Run `bash run.sh` after installing the dependencies. Verify original files first with `sha256sum -c SHA256SUMS`.

The 2020-selected nine-term model scores 2.918 MeV RMS on 146 additional nuclei. Its AME2026 refit achieves 2.446 MeV, but odd-N OES increments worsen relative to the five-term reference. The 146-nucleus sample uses no external model-coverage restriction. This analysis leaves the paper and its original inputs unchanged.
