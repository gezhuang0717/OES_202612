# Plot coordinates and model scores | 绘图坐标和模型评分

[Coordinate checks](check.log) · [40 score comparisons](recomputed.csv) · [English plates](../plates_EN.jpg) · [Chinese plates](../plates_ZH.jpg) · [Mac build](../ZH/MAC.md)

The counts N, Z and A = N + Z are integers. The filter label x is a separate quantity. The difference between the midpoint used for a filter and the center of the mass interval matters when comparing with spectroscopy.

| Figure | Coordinate and test |
|---|---|
| 1 | Integer shifts of the mass argument. The Fourier variable and kernel coefficients are continuous. |
| 2 | In b, x = N for Δ³ and δ₂ₙ and x = N + ½ for K and Ā. In c, Δ⁴ is included so the graphic and model table contain the same ten quantities. Group headings classify the observables by their role. CΔ is an established combination. |
| 3 | Panels a,d use N. Panels b,c use N + ½. The gray background uses the same offset as the colored cells. Guides and secondary labels coincide at integer magic numbers. Colour saturation alone limits the plotted scale. See chart.csv for untruncated values. |
| 4–6 | Chain indices and distances from shell closures are integers. Decimal ticks in the separation-energy panels are MeV. |
| 7–8 | Standard deviations, ratios, rank correlations and energies admit fractional values. The Chinese label in 7a describes the parity of N, distinct from spatial parity. |
| 9 | N minus the closed-shell neutron number is an integer. |
| 10 | Horizontal offsets of upper-panel symbols aid visibility only. Panels e and f use the half-step coordinate. |
| 11 | At x = 90.5, the two residuals have N = 90 and 91. Their combined six input masses span N = 87 through 92, centered at 89.5. The guide at N = 90 lies between the adjacent points. |
| 12–14 | Standardized deviations and uncertainty ratios have continuous scales. The last figure uses integer Z. |

核素的中子数、质子数和质量数均为整数。图 2（b）用同一横轴显示整数和半整数坐标。图 3（b、c）、图 10（e、f）和图 11 采用半整数滤波坐标。图 3 的灰色底图与数据格使用相同偏移，幻数线通过整数坐标。图 7（a）按中子数奇偶性分类，与核态的空间宇称不同。图 11 的 90.5 是滤波坐标，对应两个相邻残差的标签 90 和 91，六个输入质量的中点则为 89.5。

## Reproduction | 复核

Run from Literature with Python 3.12, NumPy, pandas, Matplotlib, DejaVu Sans and Noto Sans CJK. For the portable Chinese figures run outline.py with Inkscape and Poppler. Original analysis inputs are preserved in this directory.

```sh
python axes/audit_coordinates.py
python axes/figures.py en
python axes/figures.py zh
cp axes/EN/figB_comparison.* axes/EN/fig2_maps_neutron.* EN/figures/
cp axes/ZH/*.png ZH/figures/
cp axes/ZH/*.pdf ZH/source_pdf/
python outline.py
python ../OES3D/N90/check_zip.py
```

The score check recomputes 1 − MSE / Var(data) and 1 − MSE / mean(data²) from the published analysis rows. Small differences from the stored scores reflect rounding of the archived inputs. The coordinate check does not refit mass models. It counts 1,676 positions with all ten filters. The 8,004 map rows are filter values, not distinct nuclei. The diagram and score checks are separate from a complete literature or independent theory review.

模型评分按共同样本重算。原始存档精度造成微小舍入差。坐标核对不重新拟合质量模型。8004 为滤波值总数，同一核素可贡献多个值。十个滤波器共有 1676 个位置。

### Figure 2(c) | 图 2(c)

[Plotted values](fig2c.csv) · [Verification](../../check_scores.py)

The left bar (sample-mean reference) and right circle (zero reference) share 5000 whole-chain draws. Black and colored whiskers give the corresponding 95% percentile intervals. The reference mean is recalculated in each draw. These intervals describe variation among chains at fixed model predictions. See [bootstrap_scores.py](bootstrap_scores.py).

左柱（样本均值基准）和右侧空心圆（零基准）共用 5000 次整链重抽样。黑色和彩色误差棒分别表示两种评分的 95% 百分位区间。每次重算均值，模型预言固定。
