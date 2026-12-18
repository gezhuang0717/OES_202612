# Neutron mass filters | 中子质量滤波器

[All six English figures](OES_3D_EN.pdf) · [六图中文版](OES_3D_ZH.pdf)

[Download the self-contained interactive viewer](https://github.com/gezhuang0717/OES_202612/raw/main/OES3D/atlas/index.html) · [Data](values.csv) · [Python](make.py) · [Viewer source](viewer.html.in) · [JYU installer](jyu.py)

| Example | Entries | English | 中文 | Default view |
|---|---:|---|---|---|
| 1 · Shells / 闭壳 | 2151 | [PDF](fig1_EN.pdf) | [PDF](fig1_ZH.pdf) | Three projections |
| 2 · LD9 / 液滴残差 | 2136 | [PDF](fig2_EN.pdf) | [PDF](fig2_ZH.pdf) | Neighbour mesh |
| 3 · AME updates / 版本差 | 1992 | [PDF](fig3_EN.pdf) | [PDF](fig3_ZH.pdf) | Scatter |
| 4 · Parity / 奇偶性 | 326 | [PDF](fig4_EN.pdf) | [PDF](fig4_ZH.pdf) | Same-parity chains |
| 5 · AMDC / 协方差 | 425 | [PDF](fig5_EN.pdf) | [PDF](fig5_ZH.pdf) | Scatter |
| 6 · Ba and rare earths / 钡及稀土区 | 130 | [PDF](fig6_EN.pdf) | [PDF](fig6_ZH.pdf) | Signed columns |

![Six English plates](preview.jpg)

## Reproduce the paper examples | 复现示例

Open index.html locally with WebGL enabled. Choose a numbered tab and a 3D style. Rotate panel a, click a nucleus in a or b or select Z, and inspect c. Hover over the data for diagonal and available full uncertainties. CSV exports the complete current example. PNG exports the three panels. On a server, Share view records the filter, style, Z and language. Rotation is local. For the sixth example append `?fig=6&lang=zh&Z=56&view=columns` to the page URL. The paper PDFs retain their original figure numbering. These are supplementary visualizations.

本地打开 index.html，选择示例、三维样式与质子数。拖动图 a 旋转，点击图 a 或 b 的核素查看图 c。悬停查看误差。CSV 导出该示例的全部核素，PNG 导出三个面板。在线分享链接保留示例、形态、质子数和语言，旋转角度仅在本地有效。图集独立于原稿编号。

The [University of Jyväskylä Chart of Nuclides and Periodic Table](https://users.jyu.fi/~zgexy/CoN_PT/) is the visualization reference. The calculations use the [paper data](../../UQ/data/filters.csv). No mass is inferred from a plotted pixel. Empty cells remain empty. A projected copy is never counted as another nuclide. Colour uses asinh(value / w), with w = 70, 70, 2, 70 keV, 1 percentage point and 50 keV, respectively. All heights and section ordinates remain linear. Rings identify the initial chain, with additional rings in static figure 3 at |change| ≥ 50 keV. That threshold aids visibility and carries no statistical meaning.

交互展示参考于韦斯屈莱大学核素图。数值取自论文数据，缺值不插补。投影不计为额外核素。颜色采用反双曲正弦标度，高度与剖面纵轴保持线性。图 3 的 50 keV 标记仅便于观察，不代表显著性阈值。

## Definitions and interpretation | 定义与解释

For mass excess M in keV and fixed Z, set D(N) = [M(N+1) − 2M(N) + 2M(N−2) − M(N−3)]/2. Then R = (−1)^N D(N) and K(N+½) = D(N) + D(N+1). The latter is half the first difference of the two-neutron shell gap in the paper convention. For weights w applied to distinct input masses, variance is wᵀCw. Combine coefficients before squaring. Diagonal errors set off-diagonal entries to zero. The AMDC comparison uses only complete covariance coverage.

固定 Z，M 为质量过剩，单位 keV。D 是上述四质量线性组合，R 为同奇偶性三点指标之差，K 为相邻两个 D 的和，横坐标取半整数。先合并重复质量的权重，再用 wᵀCw 计算方差。对角近似忽略非对角项，完整协方差比较仅使用覆盖充分的核素。

1. **Shells.** The same Δ³ peak enters R(82) and R(84) with opposite signs in Sn. The guides mark neutron numbers 50, 82 and 126. 锡链同一个三点指标峰以相反符号进入两个增量，不能把两个极值当成两次独立闭壳。
2. **LD9.** Panels a and b show R(AME2026) − R(LD9) where the full LD9 stencil exists. Panel c compares the terms. The model was fitted to the evaluation. A residual is not an independent prediction error. LD9 取自同版质量拟合，残差同时含壳结构与其他模型偏差。
3. **Editions.** The difference is R(2026) − R(2020) on identical positions. Tb at N = 80 changes by −544.675 keV. Panel c displays the two diagonal uncertainties separately. Inter-edition covariance is unknown. 两版共享实验输入，不能直接把两版误差平方相加作为差值方差。
4. **Parity.** 44 ≤ Z ≤ 60, 68 ≤ N ≤ 96. Two-neutron steps within each parity avoid a false zigzag. These traces alone cannot reproduce a full chain permutation test. 同奇偶性按中子数步长 2 连线，图形不能代替整链置换检验。
5. **Precision.** The plotted percentage is 100(σfull/σdiag − 1). The median ratio is 0.9923. At Z = 52, N = 73 the standard uncertainties are 0.0752 and 2.0055 keV. This is uncertainty cancellation, not a shift in the mass. 负值表示不确定度减小，缺失协方差不按零处理。
6. **K.** 54 ≤ Z ≤ 66 and 86.5 ≤ N+½ ≤ 96.5. The Ba result −191.626 ± 8.425 keV at 90.5 uses unmodified AME2026. Do not mix it with the recent-mass substitution in manuscript Fig. 10. 钡链采用原始 AME2026，未替换为近期测量。局域质量变化不足以单独证明形变。

## Build and verification | 构建与核查

From the repository root use Python 3.12 and Noto Sans CJK. The script checks the AME2026 central values and diagonal uncertainties against the paper table before rendering. LD9 and full AMDC columns are imported. Their independent checks are in [Audit](../../Audit/README.md).

```sh
python -m pip install numpy pandas matplotlib plotly playwright
python -m playwright install chromium
python OES3D/atlas/make.py
python OES3D/atlas/test_viewer.py
python OES3D/atlas/test_modes.py
```

[Browser checks](browser.log) · [Style checks](modes.log) · [Input and viewer hashes](SHA256SUMS)

## JYU incremental update | JYU 增量更新

On the JYU account save [jyu.py](jyu.py) and the viewer index.html in the same working directory outside the web root. The preview locates CoN_PT/index.html. Use --root if the server has multiple webroots. The apply command writes the viewer and inserts six language-specific links immediately above the 3D Studio, backs up modified pages outside the webroot and checks decoded HTTPS bytes. A verification failure restores the previous files. If compressed HTML siblings exist, use the website deployment workflow. The raw viewer is approximately 5.5 MB. No other dataset is required.

在 JYU 账户的非公开目录保存脚本与查看器，先预览再应用。安装器备份旧文件，在三维工具上方加入六个入口，并通过 HTTPS 核对；失败时回滚。若存在预压缩的对应文件，使用网站构建流程。

```sh
python3 jyu.py --source index.html
python3 jyu.py --source index.html --apply
```

Combine plates with Poppler from this directory using `for l in EN ZH; do pdfunite fig*_$l.pdf OES_3D_$l.pdf; done`.
