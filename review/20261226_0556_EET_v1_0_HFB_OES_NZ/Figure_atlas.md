# Audit figures / 核查图集

[English and Chinese plotting script / 中英文绘图程序](analysis/plots.py) · [Numerical calculation / 数值计算](analysis/impact.py) · [OES graphic checksums / OES 图件清单](papers/OES/illustrated/figures.csv) · [N ≈ Z figures / N ≈ Z 图件](papers/NZ/preview/figures/)

| Comparison / 比较 | EN | 中文 | Input / 数据 |
|---|---|---|---|
| Identity by Z and rounding residuals / 逐元素吻合率与舍入残差 | [PDF](figures/identity_EN.pdf) | [PDF](figures/identity_ZH.pdf) | [Masses](results/mass_ledger.csv) · [β₂](source/controls/legacy_identification.csv) |
| Tin increments and filter shifts / 锡同位素与滤波量变化 | [PDF](figures/impact_EN.pdf) | [PDF](figures/impact_ZH.pdf) | [Grid](results/measured_grid.csv) · [RMS](results/impact.csv) |
| S33 closest pair and range / 最小间距与极差 | [PDF](figures/precision_EN.pdf) | [PDF](figures/precision_ZH.pdf) | [Cells](website/static/oes/paper/data/S33_precision.csv) · [Calculation](papers/OES/review_checks.py) |

See the [guide](docs/HFB_OES_Review_EN_ZH.pdf) for bilingual captions, assumptions and example numbers. The [figure folder](figures/) also contains SVG and 480 dpi PNG files. 双语图注、假设和示例数值见[指南](docs/HFB_OES_Review_EN_ZH.pdf)，[图件目录](figures/)另含 SVG 和 480 dpi PNG。
