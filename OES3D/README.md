# The N = 82 shell signature | N = 82 闭壳特征

[English PDF](shell_EN.pdf) · [中文 PDF](shell_ZH.pdf) · [Offline 3D viewer](https://github.com/gezhuang0717/OES_202612/raw/main/OES3D/index.html) · [Data](slice.csv) · [Python](plot.py)

![Neutron OES increment in five even-Z chains](shell_EN.png)

Download index.html and open locally in a WebGL-enabled browser. The buttons select the same-parity increment or the three-point indicator. The nine chains include 128 positions per quantity from the manuscript [filter table](../UQ/data/filters.csv). Rotate to separate overlapping peaks. Double-click Sn in the legend for the tin chain alone. Hover to compare diagonal and AMDC standard uncertainties. Missing covariance stays unavailable.

Panel a shows every second chain for clarity. Each horizontal baseline marks zero for its own Z. Read N along that baseline, with the pale guides at 74, 78, 82, 86 and 90. The vertical scale applies relative to each baseline. Lines guide the eye only within chains. Panel b gives unshifted tin values. Some uncertainty bars are smaller than the symbols.

At fixed Z the increment is Δ⁽³⁾(N) − Δ⁽³⁾(N−2). For tin the large value at 82 contributes positively at 82 and negatively at 84. The two extrema share masses and cannot be treated as independent evidence for two closures. A shell gap contributes to the indicator, so the peak cannot be assigned to pairing alone. The plotted uncertainties come from the mass weights after common terms cancel. Do not combine the two indicator errors in quadrature.

Interactive companion and visualization reference [Z. Ge, University of Jyväskylä, Chart of Nuclides and Periodic Table, 3D view](https://users.jyu.fi/~zgexy/CoN_PT/) (manuscript Ref. 86). The plots here are independent renderings from AME2026-derived values.

## 读图与复现

下载 index.html 后用支持 WebGL 的浏览器打开。切换两种滤波器，双击图例 Sn 可单独查看锡链。悬停显示对角近似与可用的 AMDC 标准不确定度。每个量有 128 个点，覆盖九条同位素链。静态图 a 为避免遮挡仅显示偶 Z 链，各链水平线为各自的零点，沿斜向网格读取中子数。图 b 显示锡链原值，部分误差棒小于符号。

锡链 N = 82 处的三点指标在 N = 82 和 84 的同奇偶性增量中分别取正、负系数。因此两个极值不能视为两次相互独立的闭壳证据。壳隙也影响三点指标，峰值不能完全归因于配对。共有质量项抵消后再传播不确定度。交互展示参考上方于韦斯屈莱大学核素图，图形由论文数据独立绘制。

From the repository root with Python 3.12 and Noto Sans CJK installed / 在仓库根目录执行

```sh
python -m pip install numpy pandas matplotlib plotly
python OES3D/plot.py
```

The script verifies the two-step identity wherever both three-point inputs lie in the slice. The first two increments use inputs outside the displayed window.
