# Figure 11 | 图 11

[English plate](K90_EN.pdf) · [中文图](K90_ZH.pdf) · [Print code](plate.py) · [Exact values and uncertainty columns](K.csv) · [Live studio screenshot](live_K.png)

![N=90 signed columns and sections](K90_EN.png)

## Reproduce the plots on the JYU site | 在 JYU 网站作图

Open the [JYU 3D studio](https://users.jyu.fi/~zgexy/lab/#nuclear-3d-studio) and expand the studio. Download one CSV below and paste the complete file into Local CSV / TXT. Press Apply local table. Set X to N for examples 1–5, or to **coordinate** for example 6. Set Y to Z, height and colour to value. For example 6 choose 3D histogram / value columns and Single cell value. Counting entries would give unit heights. The screenshot records the site's default palette. The print plate uses a symmetric blue–white–red scale and aligned sections. It was generated independently.

打开上方链接并展开三维工作区，将 CSV 的全部内容粘贴到本地表格编辑框后应用。示例 1–5 横轴选 N，示例 6 选 coordinate（N+1/2）。纵轴选 Z，高度与颜色均选 value。图 11 选择三维柱状图并使用单格数值，不能使用计数。网页默认配色见截图，论文图用独立脚本生成。

| Table | Rows | Observable |
|---|---:|---|
| [1](example1.csv) | 2151 | OES increment / 奇偶交错增量 |
| [2](example2.csv) | 2136 | AME2026 − LD9 / 液滴残差 |
| [3](example3.csv) | 1992 | AME2026 − AME2020 / 评估差值 |
| [4](example4.csv) | 326 | Parity region / 奇偶性区域 |
| [5](example5.csv) | 425 | Change in propagated uncertainty (%) / 不确定度变化率 |
| [6](example6.csv) | 130 | K (keV), manuscript Fig. 11 / 壳隙差 |

Blank sigma means no combined uncertainty assigned. A full treatment of correlated editions or fitted residuals needs their joint covariance. See the [definitions](../atlas/README.md). Table 6 uses unmodified AME2026. Table K.csv also gives available AMDC standard uncertainties. For Sm the diagonal uncertainties of 1.511 and 1.505 keV at 89.5 and 90.5 become 0.452 and 0.752 keV with AMDC covariance. The Ba substitution in Fig. 10 is a separate calculation.

sigma 为空表示未给出组合不确定度。跨版本之差及拟合残差需要联合协方差。示例 6 使用未替换的 AME2026 质量。K.csv 另列可用的 AMDC 传播不确定度，图 10 的质量替换单独处理。

## Verification | 复核

Run from the repository root with Python 3.12, NumPy, pandas, Matplotlib, Playwright and Chromium. Use Tectonic and Poppler for the submission check.

```sh
python OES3D/N90/plate.py
python OES3D/N90/export.py
python -m playwright install chromium
(cd OES3D/N90 && python test_jyu.py)
(cd Literature && python ../OES3D/N90/check_zip.py)
```

[Live checks](live.log) give the example number, mode, X, Y, height, point count, bin count and aggregation. The test used the deployed lab page with local CSV inputs and a test browser proxy. It did not modify the server. [Clean builds](packages.log) compare the extracted PDFs with the release text. The dedicated atlas page requires separate publication. The [incremental installer](../atlas/jyu.py) repairs the malformed module list in the standalone chart where present. Installation requires access to the JYU web root.

在线验证使用实验室网页导入本地 CSV，未修改服务器。日志列出示例、模式、坐标、点数、柱数与统计方式。独立图集页面需另行部署。

### Reading panel (b) | 图（b）的读法

Run `python OES3D/N90/plate.py` from the repository root with NumPy, pandas and Matplotlib. [gaps.csv](gaps.csv) gives the two empirical gaps behind every cell. Each column spans integer boundaries N and N+1. Its centre x=N+½ indexes the sum of two adjacent R values. In terms of shell gaps, 2K(x) is the gap at N minus that at N−1. For example, the column just right of 90 compares gaps at 90 and 89. Hatching masks 13 incomplete combinations. The code checks all 130 gap differences and diagonal standard uncertainties against the direct six-mass calculation within 0.000001 keV. This tolerance checks arithmetic, not measurement precision. Full covariance results where available are in K.csv.

每列位于整数 N 与 N+1 之间，中心坐标 x=N+½ 表示相邻两个 R 值之和的位置。2K(x) 等于 N 处的经验壳隙减去 N−1 处的壳隙。因此 90 右侧首列比较 90 和 89 处的壳隙。斜线表示缺少完整输入的 13 个组合。gaps.csv 给出全部 130 个格子对应的两项壳隙及对角近似下的标准不确定度。程序将结果与六质量公式逐项核对，数值容差为 0.000001 keV。完整协方差可用时的结果见 K.csv。
