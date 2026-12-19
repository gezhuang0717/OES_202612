# Liquid-drop mass fits • 2020 and 2026

## Matching the manuscript to [coefficients.csv](results/coefficients.csv)

| Manuscript | CSV model key | Pairing exponent |
|---|---|---|
| LD5 | Fixed | 0.5 by convention |
| LD9 | Curvature | 0.364956 selected by AME2020 block validation |
| Alternative five-term fit | LD5 | 0.446471 selected by AME2020 block validation |

Use AM26 for the 2592 calibration masses. The 146-nucleus prediction uses AM20 coefficients with no refitting. See [AME2026 exponent fits](exponent/README.md) for separate optimization of p on AME2026.

论文中的 LD5 对应 Fixed，LD9 对应 Curvature。CSV 中的 LD5 是另一个五项拟合，指数由 AME2020 分组交叉验证确定。AM26 用于训练集结果，146 个新增核的预测固定使用 AM20 参数。

[Report](LD_report.pdf) · [Manual](Manual.pdf) · [Complete package](../downloads/research/OES_Fits.zip) · [Scores](results/scores.csv) · [Coefficients](results/coefficients.csv) · [Free exponent](results/free_p.csv)

Both documents also ship as editable TeX, Markdown, HTML and Word. See the manual for source provenance, environment and tests. Run `bash run.sh` after installing the dependencies. Verify original files first with `sha256sum -c SHA256SUMS`.

The 2020-selected nine-term model scores 2.918 MeV RMS on 146 additional nuclei. Its AME2026 refit achieves 2.446 MeV, but odd-N OES increments worsen relative to the five-term reference. The 146-nucleus sample uses no external model-coverage restriction. This analysis leaves the paper and its original inputs unchanged.
