# 本次修订的复现与修改

**初次使用请先看[逐步复现指南](Book%20of%20mass%20filters/Step%20by%20step%20ZH.pdf)。** 公式推导见[质量滤波量手册](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20ZH.pdf)。

## 环境
Python 3.10 或更高版本，含 numpy、pandas、scipy、matplotlib 和 fonttools；TeX Live，含 REVTeX 4.2 和 xeCJK。程序会读取 `LD2026/input` 和 `UQ/data`，请克隆整个仓库。

## 全部重做
- Linux 或 macOS：`sh "Revision 2026-12-22/code/run all.sh"`，加参数 `tex` 则只重建稿件。
- Windows：在 `Revision 2026-12-22\code` 打开终端，按编号依次运行，例如 `python "1 statistics.py"`。然后在 `manuscript\EN` 运行三次 `pdflatex OES_EN`，在 `manuscript\ZH` 运行三次 `xelatex OES_ZH`。程序 4 会还原旧的中文字体文件，其中缺少少数新增汉字，因此运行后请从 GitHub 重新取回 `manuscript/ZH/fonts` 中的两个文件，或在装有 fonts-noto-cjk 的 Linux 上运行 `make Chinese font subset.py`。

| 程序 | 作用 | 输出 |
|---|---|---|
| 1 statistics.py | 奇偶性对比、壳闭合、T_n、液滴评分、80Y | results/ |
| 2 plot 3D examples.py | 图 12（K90）、S1–S14 和 S21–S24，由 AME2026 质量表重算并与 UQ/data/filters.csv 核对 | figures/、data for 3D figures/ |
| 3 plot figures 6 8 and S15.py | 图 6、8、S15（图 6、8 有中英文版） | figures/ |
| 4 build manuscript.py | 将 text/ 和表格并入 12 月 20 日的 TeX | manuscript/ |
| 5 check numbers.py | 核对正文和图注数字与数据文件 | 屏幕 |
| 6 make model masses.py 文件夹 | 从 downloads/research/OES_Models.zip 的原始表汇总 WS4、HFB-27、FRDM-2012、BSkG4（仅增加模型时需要） | inputs/model_masses.csv |
| 7 plot published cases.py | 图 S17–S20、S25（四个模型逐链比较）和 S26（模型误差热图） | figures/、data for published cases/ |
| 16 plot chart of nuclides.py | 图 S27–S34：整个核素图及放大区域、三维图、AME2020 至 AME2026 的变化、模型误差、配对能隙、最有用的未测质量、δVpn 减液滴。改变放大区域时修改 `(标题, 首 N, 末 N, 首 Z, 末 Z)` | figures/、data for the whole chart/ |
| 17 plot reading guide.py | 图 S35：实测链与能级示意图。全部图的解释位于 `text/physics.py`，在该处修改后运行脚本 4 和 8 | figures/、data for published cases/ |
| 8 atlas file list and ZIPs.py | 编译 PDF 后生成图集、文件清单和投稿包 | Figure atlas.md、figure previews/、File list.csv、ZIP |
| 9 draw other main figures.sh | 图 1–5、7、9–11、13 和 S16：在临时副本中运行原有程序并套用统一样式（需 Unix shell，Windows 用 Git Bash 或 WSL；中文图需 Noto Sans CJK） | figures/、data for main figures/ |
| 10 build book.py | 检验全部滤波量公式，并由 `text/book_*.md` 和 `text/steps_*.md` 生成手册与逐步指南（需要 pandoc 和 xelatex） | Book of mass filters/ |
| 11 calculate one filter.py 滤波量 Z N | 列出一个滤波量的每个质量、权重和乘积 | 屏幕 |
| 12 independent check.py | 用独立代码由原始质量表重算全部滤波值 | results/independent check.txt |
| 13 check tables and captions.py | 核对表格、图注及中英文一致性 | 屏幕 |
| 14 write READMEs.py | 生成首页和各文件夹说明 | README 文件 |
| restyle.py | 统一边框：封闭、黑色、内刻度，并输出旧程序的绘图数据 | 供程序 2、3、7、9、10 调用 |

## 修改方法
- **正文**：修改 `text/` 中的文件（`_EN`、`_ZH`），再运行程序 4。`edits.py` 为单处替换。程序 4 会覆盖 `manuscript/` 中的 TeX。
- **三维图的核区、链和参考线**：修改程序 2 中 `CASES` 的对应行。`Z`、`N` 为范围，`pick` 为两条链，`w` 为 arsinh 色标宽度（keV），省略则为线性色标。
- **三维图中的多种样式**：(a) 柱状图，(b) 脊线图，(c) 标出关键点的核素图，(d) 局域峰或谷 = 数值(N) − ½[数值(N−2) + 数值(N+2)]，(e,f) 含四个模型的链图，(g,h) 模型减 AME2026。均在程序 2 的 `draw()` 中绘制，每段注释标有字母，删去一段即去掉一种样式。`critical(d,c,n=4)` 设定命名点的个数。
- **竖直参考线**：全部图由 `guides.py` 规定。表 `N` 和 `Z` 每项为数值、类型（C 闭壳，G 壳隙，D 形变，P 已提出，M 壳层中点）和适用的元素范围。增删一项后重新运行绘图程序，图注中三维图的句子随之更新。
- **视角、尺寸、颜色**：程序 2 中 (a) 的 `view_init(29,-59)` 和 (b) 的 `view_init(34,-68)`、`figsize`、`PAL`（每种物理量一种色标：`D3`、`gap`、`Vpn`）、`DIV`（有正负的量）、`DEP`（局域峰谷图），三者均在 `colors.py` 中，以及 `MODEL`（四个模型的颜色、线型和标记，程序 7 也使用）。
- **图 6、8 的标签**：程序 3 中的 `T('...')` 和字典 `ZH`。
- **S1–S14、S21–S24 图注**：`text/supplement.py`。**附录 S4（S17–S20）正文和图注**：`text/cases_EN.tex`、`cases_ZH.tex`。
- **附录 S4 的数字**由程序填入。`@{S17,a,gap,12,20}` 表示图 S17、分图 a、滤波量 gap、Z = 12、N = 20、AME2026；末尾加 `,AME2020`、`,WS4` 或 `,BSkG4` 可换表。`@{S21,12,19}` 读取三维数据文件（Z, N）。
- **图 S17–S20**：程序 7 中的函数 `S17()` 至 `S20()`。S17 的列表 `C` 为（N，起始 Z，终止 Z），S20 为（Z，起始 N，终止 N）；S18 和 S19 修改元素和范围元组。`ST` 为模型及线型，`CH` 为链的颜色和标记，`set_xlabel`、`set_ylabel`、`set_title` 为标签，`figsize` 为尺寸，`fig.savefig` 为格式。
- **增加模型**：在 inputs/model_masses.csv 中加入一列（程序 6），并在程序 2 的 `MODEL` 中加一行，两个程序即会绘出。
- **正文图**：保持原有样式。全部图的边框和刻度见 `restyle.py` 的 `closed()`；颜色、标签、范围和内容见 `Figure atlas.md` 所列原程序，修改后运行程序 9。图 12 为程序 2 中的 `K90`。
- **手册实例**：`text/examples.py`。`map` 为区域，`chains` 为一维曲线，`cases` 为文字；`<K,62,89>` 自动插入数值和不确定度。修改后运行程序 10。
- **全部图注中对线条、阴影带和符号的说明**：`text/lines.py`。
- **两种不确定度写法**：`OES_EN.tex` 和 `OES_ZH.tex` 为主版本，写作 1093.2 ± 4.1。`OES_EN_parentheses.tex` 和 `OES_ZH_parentheses.tex` 将 AME 数值写作 1093.2(41)，不确定度不小于 10 keV 时取整数，如 3824(12)。两者均由程序 4 从同一文本生成，请勿直接修改第二版。拟合结果保留 ±，见列表 `FITS`。模型数值不带不确定度。
- **N−Z 条件**：程序 1 中的 `CUT=4`，之后需更新正文。

## 三维数据文件的列
`Z, N`；`x, y` 为绘图坐标（K 和奇偶平均量取 x = N+1/2）；`AME2026_keV`、`sigma_diag_keV`；`AME2020_keV`、`sigma2020_diag_keV`、`AME2020_extrapolated`；`LD9_keV`；`plotted_keV`；`departure_keV`（与两个同奇偶性近邻平均值之差）；`WS4_keV`、`HFB27_keV`、`FRDM2012_keV`、`BSkG4_keV`；`named_in_map`。单位均为 keV，不确定度为对角传播的一倍标准差。

## 正文图数据文件的列
`panel` 分图；`title`；`kind`（线、点、柱、误差棒）；`series`；`label`；`x`、`y`；`x_end`、`y_end` 为误差棒另一端或柱的对角。

## 已发表实例数据文件的列
`panel` 分图；`filter`（gap = δ2n，Vpn = 两步 δVpn，oo = 奇奇核一步 δVpn，S2n，D3 = Δ³）；`table` 质量表；`Z`、`N`；`value_keV`；`sigma_diag_keV`（模型为 0）。含外推输入的位置不列入。

## 在 JYU 网站上绘制同样的图
打开 https://users.jyu.fi/~zgexy/CoN_PT/ ，在着色菜单（核素图）或物理量菜单（同位素链）中选择滤波器，选择 AME 实验输入，点击 CSV。现成三维视图：https://users.jyu.fi/~zgexy/oes/atlas.html
