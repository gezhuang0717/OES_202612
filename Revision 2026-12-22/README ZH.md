# 奇偶交错质量滤波论文：2026 年 12 月 22–23 日修订稿

[English](README.md) · **中文**

论文的全部内容都在本文件夹：稿件、每幅图及其数据和程序、统计结果、推导全部滤波量的手册，以及完整复现指南。质量取自 AME2026。

## 我想……

| 目的 | 打开 |
|---|---|
| 阅读论文 | [论文 PDF](manuscript/ZH/OES_ZH.pdf) |
| 查看修改 | [What changed.md](What%20changed.md) · [相对 arXiv 版的修改，PDF（英文）](manuscript/Changes%20since%20arXiv%20version%20EN.pdf) · [TEX](manuscript/Changes%20since%20arXiv%20version%20EN.tex) · [相对 12 月 20 日稿的修改，PDF（英文）](manuscript/Changes%20since%2020%20December%20EN.pdf) |
| 浏览全部图 | [图集](Figure%20atlas.md) |
| 理解某个滤波量 | [质量滤波量手册](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20ZH.pdf) |
| 重画一幅图或全部重做 | [逐步复现指南](Book%20of%20mass%20filters/Step%20by%20step%20ZH.pdf) |
| 修改一幅图 | [使用手册](Manual%20ZH.md) |
| 获取某幅图的数据 | 见下方图表 |
| 投稿 | [ZIP](manuscript/OES_ZH_submission.zip) |
| 查找任一文件 | [File list.csv](File%20list.csv) |
| 阅读第二篇论文：N = Z 附近的核 | [沿 N = Z 的原子核质量](../N%20equals%20Z%20paper/README%20ZH.md) |

## 文档

| 文档 | 文件 |
|---|---|
| 论文主版本，1093.2 ± 4.1 | [PDF](manuscript/ZH/OES_ZH.pdf) · [TEX](manuscript/ZH/OES_ZH.tex) · [ZIP](manuscript/OES_ZH_submission.zip) |
| 论文第二版本，1093.2(41) | [PDF](manuscript/ZH/OES_ZH_parentheses.pdf) · [TEX](manuscript/ZH/OES_ZH_parentheses.tex) · [ZIP](manuscript/OES_ZH_parentheses_submission.zip) |
| 质量滤波量手册 | [PDF](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20ZH.pdf) · [DOCX](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20ZH.docx) · [HTML](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20ZH.html) · [MD](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20ZH.md) · [TEX](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20ZH.tex) |
| 逐步复现指南 | [PDF](Book%20of%20mass%20filters/Step%20by%20step%20ZH.pdf) · [DOCX](Book%20of%20mass%20filters/Step%20by%20step%20ZH.docx) · [HTML](Book%20of%20mass%20filters/Step%20by%20step%20ZH.html) · [MD](Book%20of%20mass%20filters/Step%20by%20step%20ZH.md) · [TEX](Book%20of%20mass%20filters/Step%20by%20step%20ZH.tex) |
| 图和文字的修改手册 | [MD](Manual%20ZH.md) |

## 程序用法

下载仓库、安装软件包并进入代码文件夹（Windows、macOS 和 Linux 的详细步骤见逐步复现指南）：

```
git clone --depth 1 --branch claude/revision-2026-12-22 https://github.com/gezhuang0717/OES_202612.git
cd OES_202612
pip install -r "Revision 2026-12-22/code/requirements.txt"
cd "Revision 2026-12-22/code"
```

| 目的 | 输入 |
|---|---|
| 计算一个滤波量，如 ¹³²Sn 的 K | `python "11 calculate one filter.py" K 50 82` |
| 重画一幅图，如 S6 | `python "2 plot 3D examples.py" S06` |
| 检验全部数值 | `python "12 independent check.py"` |
| 全部重做 | `sh "run all.sh"` |

## 图：图片、数据、程序

在 `code` 文件夹中运行程序。程序 2 和 7 后加方括号中的名称可只画该图。

| 图 | 内容 | 图片 | 数据 | 程序 |
|---|---|---|---|---|
| 1 | 滤波量的权重和频率响应 | [PDF](manuscript/ZH/figures/fig1_kernels.pdf) · [PNG](figure%20previews/Figure%201.png) | [CSV](data%20for%20main%20figures/fig1_kernels.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 2 | 与常用指标的比较；模型评分 | [PDF](manuscript/ZH/figures/figB_comparison.pdf) · [PNG](figure%20previews/Figure%202.png) | [CSV](data%20for%20main%20figures/figB_comparison.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 3 | 核素图上的四个滤波量 | [PDF](manuscript/ZH/figures/fig2_maps_neutron.pdf) · [PNG](figure%20previews/Figure%203.png) | [CSV](data%20for%20main%20figures/fig2_maps_neutron.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 4 | 六个区域，各三条链，AME2026 | [PDF](manuscript/ZH/figures/figC_chains.pdf) · [PNG](figure%20previews/Figure%204.png) | [CSV](data%20for%20main%20figures/figC_chains.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 5 | 六条链与四个模型 | [PDF](manuscript/ZH/figures/figC_models.pdf) · [PNG](figure%20previews/Figure%205.png) | [CSV](data%20for%20main%20figures/figC_models.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 6 | 壳闭合附近的奇偶交错 | [PDF](manuscript/ZH/figures/figD6_closures.pdf) · [PNG](figure%20previews/Figure%206.png) | [CSV](data%20for%20main%20figures/figD6_closures.csv) | [3](code/3%20plot%20figures%206%208%20and%20S15.py) |
| 7 | 跨越闭壳的变化 T_n，60 条链 | [PDF](manuscript/ZH/figures/endpoint.pdf) · [PNG](figure%20previews/Figure%207.png) | [CSV](data%20for%20main%20figures/endpoint.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 8 | 偶 N 与奇 N 的离散不同 | [PDF](manuscript/ZH/figures/figE6_parity.pdf) · [PNG](figure%20previews/Figure%208.png) | [CSV](data%20for%20main%20figures/figE6_parity.csv) | [3](code/3%20plot%20figures%206%208%20and%20S15.py) |
| 9 | 奇质子对比与 δVpn | [PDF](manuscript/ZH/figures/figF6_pn.pdf) · [PNG](figure%20previews/Figure%209.png) | [CSV](data%20for%20main%20figures/figF6_pn.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 10 | ⁵⁶Ni、¹³²Sn、²⁰⁸Pb 附近的奇质子对比 | [PDF](manuscript/ZH/figures/figG6_odd_proton.pdf) · [PNG](figure%20previews/Figure%2010.png) | [CSV](data%20for%20main%20figures/figG6_odd_proton.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 11 | 近期质量测量的影响 | [PDF](manuscript/ZH/figures/figJ7_recent.pdf) · [PNG](figure%20previews/Figure%2011.png) | [CSV](data%20for%20main%20figures/figJ7_recent.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 12 | N = 90 附近壳隙的变化 [K90] | [PDF](manuscript/ZH/figures/K90.pdf) · [PNG](figure%20previews/Figure%2012.png) | [CSV](data%20for%203D%20figures/K90.csv) | [2](code/2%20plot%203D%20examples.py) |
| 13 | AME2020 至 AME2026 的最大变化 | [PDF](manuscript/ZH/figures/figI6_screen.pdf) · [PNG](figure%20previews/Figure%2013.png) | [CSV](data%20for%20main%20figures/figI6_screen.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| S1 | N = 82 附近的 Δ³ [S01] | [PDF](manuscript/ZH/figures/S01.pdf) · [PNG](figure%20previews/Figure%20S1.png) | [CSV](data%20for%203D%20figures/S01.csv) | [2](code/2%20plot%203D%20examples.py) |
| S2 | 壳隙，S 至 Co（N = 28、32） [S02] | [PDF](manuscript/ZH/figures/S02.pdf) · [PNG](figure%20previews/Figure%20S2.png) | [CSV](data%20for%203D%20figures/S02.csv) | [2](code/2%20plot%203D%20examples.py) |
| S3 | N = 50 附近的交错增量 [S03] | [PDF](manuscript/ZH/figures/S03.pdf) · [PNG](figure%20previews/Figure%20S3.png) | [CSV](data%20for%203D%20figures/S03.csv) | [2](code/2%20plot%203D%20examples.py) |
| S4 | N = 126 附近的交错增量 [S04] | [PDF](manuscript/ZH/figures/S04.pdf) · [PNG](figure%20previews/Figure%20S4.png) | [CSV](data%20for%203D%20figures/S04.csv) | [2](code/2%20plot%203D%20examples.py) |
| S5 | N = 60 附近的 K [S05] | [PDF](manuscript/ZH/figures/S05.pdf) · [PNG](figure%20previews/Figure%20S5.png) | [CSV](data%20for%203D%20figures/S05.csv) | [2](code/2%20plot%203D%20examples.py) |
| S6 | N = 90 附近的平均增量 Ā [S06] | [PDF](manuscript/ZH/figures/S06.pdf) · [PNG](figure%20previews/Figure%20S6.png) | [CSV](data%20for%203D%20figures/S06.csv) | [2](code/2%20plot%203D%20examples.py) |
| S7 | ¹³²Sn 附近的奇质子对比 [S07] | [PDF](manuscript/ZH/figures/S07.pdf) · [PNG](figure%20previews/Figure%20S7.png) | [CSV](data%20for%203D%20figures/S07.csv) | [2](code/2%20plot%203D%20examples.py) |
| S8 | ²⁰⁸Pb 附近的奇质子对比 [S08] | [PDF](manuscript/ZH/figures/S08.pdf) · [PNG](figure%20previews/Figure%20S8.png) | [CSV](data%20for%203D%20figures/S08.csv) | [2](code/2%20plot%203D%20examples.py) |
| S9 | N = Z 附近的 δVpn [S09] | [PDF](manuscript/ZH/figures/S09.pdf) · [PNG](figure%20previews/Figure%20S9.png) | [CSV](data%20for%203D%20figures/S09.csv) | [2](code/2%20plot%203D%20examples.py) |
| S10 | N = Z 附近的交错增量 [S10] | [PDF](manuscript/ZH/figures/S10.pdf) · [PNG](figure%20previews/Figure%20S10.png) | [CSV](data%20for%203D%20figures/S10.csv) | [2](code/2%20plot%203D%20examples.py) |
| S11 | 两版 AME 中的 ⁸⁰Y [S11] | [PDF](manuscript/ZH/figures/S11.pdf) · [PNG](figure%20previews/Figure%20S11.png) | [CSV](data%20for%203D%20figures/S11.csv) | [2](code/2%20plot%203D%20examples.py) |
| S12 | 壳隙减液滴 LD9 [S12] | [PDF](manuscript/ZH/figures/S12.pdf) · [PNG](figure%20previews/Figure%20S12.png) | [CSV](data%20for%203D%20figures/S12.csv) | [2](code/2%20plot%203D%20examples.py) |
| S13 | Z = 82 附近的质子交错增量 [S13] | [PDF](manuscript/ZH/figures/S13.pdf) · [PNG](figure%20previews/Figure%20S13.png) | [CSV](data%20for%203D%20figures/S13.csv) | [2](code/2%20plot%203D%20examples.py) |
| S14 | N = 82 以上的曲率 G [S14] | [PDF](manuscript/ZH/figures/S14.pdf) · [PNG](figure%20previews/Figure%20S14.png) | [CSV](data%20for%203D%20figures/S14.csv) | [2](code/2%20plot%203D%20examples.py) |
| S15 | 奇偶比值与 N − Z 下限 | [PDF](manuscript/ZH/figures/S15.pdf) · [PNG](figure%20previews/Figure%20S15.png) | [CSV](data%20for%20main%20figures/S15.csv) | [3](code/3%20plot%20figures%206%208%20and%20S15.py) |
| S16 | AME2026 不确定度与液滴误差 | [PDF](manuscript/ZH/figures/LD_cov.pdf) · [PNG](figure%20previews/Figure%20S16.png) | [CSV](data%20for%20main%20figures/LD_cov.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| S17 | 九个中子数处的壳隙 [S17] | [PDF](manuscript/ZH/figures/S17.pdf) · [PNG](figure%20previews/Figure%20S17.png) | [CSV](data%20for%20published%20cases/S17.csv) | [7](code/7%20plot%20published%20cases.py) |
| S18 | 已发表实例中的 δVpn [S18] | [PDF](manuscript/ZH/figures/S18.pdf) · [PNG](figure%20previews/Figure%20S18.png) | [CSV](data%20for%20published%20cases/S18.csv) | [7](code/7%20plot%20published%20cases.py) |
| S19 | 形变开始，N = 60 和 90 [S19] | [PDF](manuscript/ZH/figures/S19.pdf) · [PNG](figure%20previews/Figure%20S19.png) | [CSV](data%20for%20published%20cases/S19.csv) | [7](code/7%20plot%20published%20cases.py) |
| S20 | 已发表实例中的 Δ³ [S20] | [PDF](manuscript/ZH/figures/S20.pdf) · [PNG](figure%20previews/Figure%20S20.png) | [CSV](data%20for%20published%20cases/S20.csv) | [7](code/7%20plot%20published%20cases.py) |
| S21 | 反转岛，N = 20 [S21] | [PDF](manuscript/ZH/figures/S21.pdf) · [PNG](figure%20previews/Figure%20S21.png) | [CSV](data%20for%203D%20figures/S21.csv) | [2](code/2%20plot%203D%20examples.py) |
| S22 | 形变壳隙 N = 152 [S22] | [PDF](manuscript/ZH/figures/S22.pdf) · [PNG](figure%20previews/Figure%20S22.png) | [CSV](data%20for%203D%20figures/S22.csv) | [2](code/2%20plot%203D%20examples.py) |
| S23 | ²⁰⁸Pb 附近的 δVpn [S23] | [PDF](manuscript/ZH/figures/S23.pdf) · [PNG](figure%20previews/Figure%20S23.png) | [CSV](data%20for%203D%20figures/S23.csv) | [2](code/2%20plot%203D%20examples.py) |
| S24 | 稀土区的 Δ³ [S24] | [PDF](manuscript/ZH/figures/S24.pdf) · [PNG](figure%20previews/Figure%20S24.png) | [CSV](data%20for%203D%20figures/S24.csv) | [2](code/2%20plot%203D%20examples.py) |
| S25 | 四个模型逐链比较 [S25] | [PDF](manuscript/ZH/figures/S25.pdf) · [PNG](figure%20previews/Figure%20S25.png) | [CSV](data%20for%20published%20cases/S25.csv) | [7](code/7%20plot%20published%20cases.py) |
| S26 | 模型误差热图 [S26] | [PDF](manuscript/ZH/figures/S26.pdf) · [PNG](figure%20previews/Figure%20S26.png) | [CSV](data%20for%20published%20cases/S26.csv) | [7](code/7%20plot%20published%20cases.py) |
| S27 | 整个核素图：中子和质子壳隙 | [PDF](manuscript/ZH/figures/S27.pdf) · [PNG](figure%20previews/Figure%20S27.png) | [CSV](data%20for%20the%20whole%20chart/S27.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S28 | 整个核素图的三维图：壳隙和 δVpn | [PDF](manuscript/ZH/figures/S28.pdf) · [PNG](figure%20previews/Figure%20S28.png) | [CSV](data%20for%20the%20whole%20chart/S28.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S29 | 整个核素图：Δ³ 和 δVpn | [PDF](manuscript/ZH/figures/S29.pdf) · [PNG](figure%20previews/Figure%20S29.png) | [CSV](data%20for%20the%20whole%20chart/S29.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S30 | 整个核素图：AME2020 至 AME2026 | [PDF](manuscript/ZH/figures/S30.pdf) · [PNG](figure%20previews/Figure%20S30.png) | [CSV](data%20for%20the%20whole%20chart/S30.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S31 | 整个核素图：四个模型的误差 | [PDF](manuscript/ZH/figures/S31.pdf) · [PNG](figure%20previews/Figure%20S31.png) | [CSV](data%20for%20the%20whole%20chart/S31.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S32 | 整个核素图：中子和质子配对能隙 | [PDF](manuscript/ZH/figures/S32.pdf) · [PNG](figure%20previews/Figure%20S32.png) | [CSV](data%20for%20the%20whole%20chart/S32.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S33 | 整个核素图：最能区分模型的未测质量 | [PDF](manuscript/ZH/figures/S33.pdf) · [PNG](figure%20previews/Figure%20S33.png) | [CSV](data%20for%20the%20whole%20chart/S33.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S34 | 整个核素图：δVpn 减液滴，数据与模型 | [PDF](manuscript/ZH/figures/S34.pdf) · [PNG](figure%20previews/Figure%20S34.png) | [CSV](data%20for%20the%20whole%20chart/S34.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S35 | 从这里开始：滤波器背后的四种效应 | [PDF](manuscript/ZH/figures/S35.pdf) · [PNG](figure%20previews/Figure%20S35.png) | [CSV](data%20for%20published%20cases/S35.csv) | [17](code/17%20plot%20reading%20guide.py) |

## 程序

| 程序 | 作用 | 输出 |
|---|---|---|
| [1 statistics.py](code/1%20statistics.py) | 全部统计量：闭壳、奇偶比值、液滴、⁸⁰Y | results/ |
| [2 plot 3D examples.py](code/2%20plot%203D%20examples.py) | 图 12、S1–S14、S21–S24 | figures/, data for 3D figures/ |
| [3 plot figures 6 8 and S15.py](code/3%20plot%20figures%206%208%20and%20S15.py) | 图 6、8、S15 | figures/, data for main figures/ |
| [4 build manuscript.py](code/4%20build%20manuscript.py) | 四份稿件的 TeX 文件 | manuscript/ |
| [5 check numbers.py](code/5%20check%20numbers.py) | 正文 412 个数值与数据核对 | 屏幕 |
| [6 make model masses.py](code/6%20make%20model%20masses.py) | 四个模型的合并质量表 | inputs/model_masses.csv |
| [7 plot published cases.py](code/7%20plot%20published%20cases.py) | 图 S17–S20、S25、S26 | figures/, data for published cases/ |
| [16 plot chart of nuclides.py](code/16%20plot%20chart%20of%20nuclides.py) | 图 S27–S34，整个核素图及放大区域 | figures/, data for the whole chart/ |
| [17 plot reading guide.py](code/17%20plot%20reading%20guide.py) | 图 S35，滤波器背后的物理 | figures/, data for published cases/ |
| [8 atlas file list and ZIPs.py](code/8%20atlas%20file%20list%20and%20ZIPs.py) | 图集、文件清单、投稿包 | Figure atlas.md, File list.csv |
| [9 draw other main figures.sh](code/9%20draw%20other%20main%20figures.sh) | 图 1–5、7、9–11、13、S16 | figures/, data for main figures/ |
| [18 mark changes since arXiv version.py](code/18%20mark%20changes%20since%20arXiv%20version.py) | 相对 arXiv:2612.31895v1 的全部修改，TeX 和 PDF | manuscript/ |
| [10 build book.py](code/10%20build%20book.py) | 滤波量手册和逐步指南 | Book of mass filters/ |
| [11 calculate one filter.py](code/11%20calculate%20one%20filter.py) | 逐步计算一个核的一个滤波量 | 屏幕 |
| [12 independent check.py](code/12%20independent%20check.py) | 用独立代码由原始质量表重算 242785 个值 | results/independent check.txt |
| [13 check tables and captions.py](code/13%20check%20tables%20and%20captions.py) | 核对表格、图注及中英文一致性 | 屏幕 |
| [14 write READMEs.py](code/14%20write%20READMEs.py) | 生成本页及各文件夹说明 | README files |
| [restyle.py](code/restyle.py) | 统一样式：封闭边框、内刻度 | used by 2, 3, 7, 9, 10 |
| [15 check error bars.py](code/15%20check%20error%20bars.py) | 检查图中每根误差棒：对称、在图框内、与数据一致 | results/error bars.txt |
| [guides.py](code/guides.py) | 全部图的竖直参考线：闭壳、壳隙、形变开始 | used by 2, 3, 4, 7, 10 and restyle.py |
| [colors.py](code/colors.py) | 全部核素图的色标 | used by 2, 7, 10 and restyle.py |
| [run all.sh](code/run%20all.sh) | 按顺序运行全部，约 4 分钟 | all folders |

## 文件夹

每个文件夹都有说明其中文件的 README。

| 文件夹 | 内容 |
|---|---|
| [manuscript](manuscript/README.md) | 论文：PDF、TeX、投稿包、修改标记 |
| [Book of mass filters](Book%20of%20mass%20filters/README.md) | 推导手册和逐步指南 |
| [code](code/README.md) | 全部程序 |
| [figures](figures/README.md) | 全部图的 PDF，中英文 |
| [figure previews](figure%20previews/README.md) | 同一批图的 PNG |
| [data for main figures](data%20for%20main%20figures/README.md) | 图 1–11、13、S15、S16 的绘图数据 |
| [data for 3D figures](data%20for%203D%20figures/README.md) | 图 12、S1–S14、S21–S24 的绘图数据 |
| [data for published cases](data%20for%20published%20cases/README.md) | 图 S17–S20、S25、S26、S35 的绘图数据 |
| [data for the whole chart](data%20for%20the%20whole%20chart/README.md) | 图 S27–S34 的绘图数据，含每个核素 |
| [inputs](inputs/README.md) | 程序所用输入表 |
| [results](results/README.md) | 统计和检验结果 |
| [text](text/README.md) | 论文、手册和指南的文字 |

## 检验

- 图中全部滤波值、不确定度和模型值均用独立代码由原始质量表重算：242785 个值，除舍入外无差异（[报告](results/independent%20check.txt)）。
- 正文 412 个、表格和图注 542 个数值与数据一致；中英文数值相同。
- 手册中的公式通过 76 项检验（[清单](Book%20of%20mass%20filters/checks.txt)）。
- ⁸⁰Zr 仅采用 AME2026。

## 尚待处理

- AI 使用声明由作者自行添加；摘要和目录是否缩短，以后决定。
- 10 篇文献（13 处引用）的原文尚未查阅：[清单](../Literature/evidence/full_text/outstanding.csv)。
- 网站上 18 个新例子的三维页面：[说明](Website%20brief.md)。
