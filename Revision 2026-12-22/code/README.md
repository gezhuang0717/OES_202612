# Programs · 程序

Run every program in this folder, with quotation marks around the name. Install the packages once: `pip install -r requirements.txt`. Order for a full run: `sh "run all.sh"`. 请在本文件夹中运行程序，文件名加引号。

| Program · 程序 | Does | 作用 | Writes · 输出 |
|---|---|---|---|
| [1 statistics.py](1%20statistics.py) | All statistics: closures, parity ratio, liquid drop, ⁸⁰Y | 全部统计量：闭壳、奇偶比值、液滴、⁸⁰Y | results/ |
| [2 plot 3D examples.py](2%20plot%203D%20examples.py) | Figs. 12, S1–S14, S21–S24 | 图 12、S1–S14、S21–S24 | figures/, data for 3D figures/ |
| [3 plot figures 6 8 and S15.py](3%20plot%20figures%206%208%20and%20S15.py) | Figs. 6, 8, S15 | 图 6、8、S15 | figures/, data for main figures/ |
| [4 build manuscript.py](4%20build%20manuscript.py) | TeX files of the four manuscripts | 四份稿件的 TeX 文件 | manuscript/ |
| [5 check numbers.py](5%20check%20numbers.py) | 412 numbers in the text against the data | 正文 412 个数值与数据核对 | screen |
| [6 make model masses.py](6%20make%20model%20masses.py) | One table with the four models | 四个模型的合并质量表 | inputs/model_masses.csv |
| [7 plot published cases.py](7%20plot%20published%20cases.py) | Figs. S17–S20, S25, S26 | 图 S17–S20、S25、S26 | figures/, data for published cases/ |
| [16 plot chart of nuclides.py](16%20plot%20chart%20of%20nuclides.py) | Figs. S27–S34, whole chart with magnified regions | 图 S27–S34，整个核素图及放大区域 | figures/, data for the whole chart/ |
| [17 plot reading guide.py](17%20plot%20reading%20guide.py) | Fig. S35, the physics behind the filters | 图 S35，滤波器背后的物理 | figures/, data for published cases/ |
| [8 atlas file list and ZIPs.py](8%20atlas%20file%20list%20and%20ZIPs.py) | Figure atlas, file list, submission ZIPs | 图集、文件清单、投稿包 | Figure atlas.md, File list.csv |
| [9 draw other main figures.sh](9%20draw%20other%20main%20figures.sh) | Figs. 1–5, 7, 9–11, 13, S16 | 图 1–5、7、9–11、13、S16 | figures/, data for main figures/ |
| [18 mark changes since arXiv version.py](18%20mark%20changes%20since%20arXiv%20version.py) | All changes against arXiv:2612.31895v1, TeX and PDF | 相对 arXiv:2612.31895v1 的全部修改，TeX 和 PDF | manuscript/ |
| [10 build book.py](10%20build%20book.py) | Book of mass filters and step-by-step guide | 滤波量手册和逐步指南 | Book of mass filters/ |
| [11 calculate one filter.py](11%20calculate%20one%20filter.py) | One filter for one nucleus, every step shown | 逐步计算一个核的一个滤波量 | screen |
| [12 independent check.py](12%20independent%20check.py) | Recalculates 242,785 values from the original mass tables with separate code | 用独立代码由原始质量表重算 242785 个值 | results/independent check.txt |
| [13 check tables and captions.py](13%20check%20tables%20and%20captions.py) | Tables, captions, English against Chinese | 核对表格、图注及中英文一致性 | screen |
| [14 write READMEs.py](14%20write%20READMEs.py) | These front pages | 生成本页及各文件夹说明 | README files |
| [restyle.py](restyle.py) | Common look: closed frame, ticks inside | 统一样式：封闭边框、内刻度 | used by 2, 3, 7, 9, 10 |
| [15 check error bars.py](15%20check%20error%20bars.py) | Measures every error bar in the drawn figures: symmetric, inside the frame, equal to the data | 检查图中每根误差棒：对称、在图框内、与数据一致 | results/error bars.txt |
| [guides.py](guides.py) | Vertical guide lines of all figures: closed shells, gaps, onset of deformation | 全部图的竖直参考线：闭壳、壳隙、形变开始 | used by 2, 3, 4, 7, 10 and restyle.py |
| [colors.py](colors.py) | Color maps of all nuclide charts | 全部核素图的色标 | used by 2, 7, 10 and restyle.py |
| [run all.sh](run%20all.sh) | Everything in the right order, about 4 minutes | 按顺序运行全部，约 4 分钟 | all folders |
| [make Chinese font subset.py](make%20Chinese%20font%20subset.py) | Small Chinese fonts for the TeX files | 供 TeX 使用的中文字体子集 | manuscript/ZH/fonts |
| [requirements.txt](requirements.txt) | Python packages | Python 软件包 |  |

How to change titles, colours and ranges · 如何修改标题、颜色和范围: [Manual EN](../Manual%20EN.md) · [Manual ZH](../Manual%20ZH.md)

[Front page](../README.md) · [首页](../README%20ZH.md)
