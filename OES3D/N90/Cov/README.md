# Fig. 11(b) · Paired neutron gaps | 双中子壳隙差

![Diagonal, full and bounded standard uncertainties](comparison.png)

The plotted uncertainty belongs to D = δ₂ₙ(90) − δ₂ₙ(88) = 2[K(89.5) + K(90.5)]. Open markers use tabulated standard uncertainties, filled markers use the full AMDC matrix, and orange bars bound the possible standard uncertainty. Horizontal offsets separate symbols. These bars are not confidence intervals for D.

[13 chains](chains.csv) · [130 cells](cells.csv) · [Available covariance entries](blocks.csv) · [Vector plot](comparison.pdf)

From this directory use Python 3.12 with NumPy and Matplotlib.

```bash
python -m pip install numpy matplotlib
python propagate.py
python check.py
python plot.py
```

[AMDC covariance.zip](https://amdc.impcas.ac.cn/masstables/Ame2026/covariance.zip) downloads on first run. For offline use place that archive beside propagate.py. Its extracted SHA-256 is checked against the prior repository audit. Inputs are [mass excesses](../../../LD2026/input/mass_1.mas26), [K](../K.csv) and [paired results](../paired.csv). Ground-state ID = 10000 A + 10 Z. Multiply nano-u² by (0.00093149410242)² for keV². Blocks store the available upper triangle within each filter, not cross-chain correlations.

Weights −1,3,−3,1 at neutron numbers 86,88,90,92 give D. Full variance is wᵀCw. Diagonal variance uses the rounded mass-table uncertainties. Missing_N lists absent neutron numbers. Blank full and ratio fields denote insufficient coverage. known_cross_terms_keV2 excludes the diagonal of the known submatrix. rho_K is the correlation of the two K values only when all seven masses have covariance.

For incomplete cases retain the known block as one weighted vector of length √(wᵀCw) on the available subset. Add one vector per absent mass of length |wᵢ|uᵢ. The largest possible resultant is the sum of lengths and the smallest is twice the longest minus the sum, floored at zero. These limits assume only positive semidefiniteness and fixed marginal uncertainties. No unreported correlations are set to zero.

## 中文说明

在本目录依次运行以上命令。首次运行自动下载 AMDC 协方差压缩包并核对解压后文件的哈希值。离线时请先将该压缩包放在本目录。质量表及对照数据使用仓库内的相对路径。

图中空心点为对角近似，实心点为完整协方差结果，橙色线段为标准不确定度的可行范围，并非壳隙差的置信区间。先消去奇中子数质量，再按 −1、3、−3、1 合并四个偶中子数核的质量过剩。13 条链中 7 条可完整传播，余下 6 条保留已知协方差块，用三角不等式和反三角不等式约束缺失部分。空白表示数据不足。表中能量单位为 keV，协方差为 keV²。检查程序仅用 Python 标准库即可离线核对七个完整结果。
