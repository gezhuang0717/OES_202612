---
title: "逐步复现全部图表与数值"
subtitle: "从 GitHub 下载到论文成稿，适用于 Windows、macOS 和 Linux"
date: "2026 年 12 月 22 日"
lang: zh
---

# 可以得到什么

完成全部步骤后，电脑会由 AME2026 质量表重新计算滤波量、全部统计量、论文的 39 幅图（中英文）、绘图数据 CSV、滤波量手册和论文 PDF。每一步都写明应看到的结果，可在任何一步停下。

| 我想…… | 阅读 |
|---|---|
| 查看一个核的一个滤波量 | 第 1–3 步，再看第 4 步 |
| 重画一幅图 | 第 1–3 步，再看第 6 步 |
| 修改标题、颜色或范围 | 第 7 步 |
| 全部重做 | 第 1–10 步 |
| 理解公式 | [质量滤波量手册](Book%20of%20mass%20filters%20ZH.pdf) |

# 第 1 步：安装程序

**画图必需：** Git 和 Python 3.11 或更新版本。
**仅生成 PDF 需要：** TeX Live（或 MacTeX）、pandoc 和 poppler。

**Windows**

1. 从 <https://git-scm.com> 安装 Git，保留默认选项，同时会装好 *Git Bash*。
2. 从 <https://www.python.org> 安装 Python，在第一页勾选 **Add python.exe to PATH**。
3. 需要生成 PDF 时，从 <https://tug.org/texlive/> 安装 TeX Live，从 <https://pandoc.org> 安装 pandoc。
4. 要运行以 `.sh` 结尾的脚本，先装一次 Ubuntu：以管理员身份打开 PowerShell，输入 `wsl --install`，然后重启。在 Ubuntu 中使用本指南的 Linux 命令。

**macOS**

```
brew install git python pandoc poppler
brew install --cask mactex font-noto-sans-cjk-sc
```

**Linux（Ubuntu、Debian）以及 Windows 中的 Ubuntu**

```
sudo apt install git python3 python3-venv unzip
sudo apt install pandoc poppler-utils fonts-noto-cjk
sudo apt install texlive-publishers texlive-xetex
sudo apt install texlive-lang-chinese texlive-latex-extra
```

# 第 2 步：下载仓库

在工作文件夹中打开终端（Windows 用 *Git Bash*）。

```
git clone --depth 1 --branch claude/revision-2026-12-22 \
  https://github.com/gezhuang0717/OES_202612.git
cd OES_202612
```

仓库是私有的，GitHub 会要求登录。约需 1.3 GB 磁盘空间。

**应看到**文件夹 `Revision 2026-12-22`、`LD2026`、`UQ` 等。脚本从多个文件夹读取输入，因此请保持整个仓库完整。

| 输入 | 文件 |
|---|---|
| AME2026 质量 | `LD2026/input/mass_1.mas26` |
| AME2020 质量 | `LD2026/input/mass_1.mas20` |
| 液滴拟合 LD5、LD9、不确定度和滤波量总表 | `UQ/data/` |
| WS4、HFB-27、FRDM-2012、BSkG4 质量合并表 | `Revision 2026-12-22/inputs/model_masses.csv` |
| 模型原始质量表 | `downloads/research/OES_Models.zip` |

# 第 3 步：准备 Python

虚拟环境可使本项目的软件包与其他项目分开。

**Windows（Git Bash）**

```
python -m venv oes_python
source oes_python/Scripts/activate
pip install -r "Revision 2026-12-22/code/requirements.txt"
```

**macOS 和 Linux**

```
python3 -m venv oes_python
source oes_python/bin/activate
pip install -r "Revision 2026-12-22/code/requirements.txt"
```

然后进入代码文件夹，以下命令都在此处输入。

```
cd "Revision 2026-12-22/code"
```

文件名含空格，必须加引号。重新打开终端后，要再次执行 `source …` 一行。若找不到 `python`，改用 `python3`。

# 第 4 步：计算一个滤波量

```
python "11 calculate one filter.py" K 50 82
```

**应看到**六个质量及其权重，最后一行中 AME2026 为 `1719.9`，不确定度 `3.5`，其后为 AME2020 和四个模型。计算整条链时给出两个中子数：

```
python "11 calculate one filter.py" gap 20 28 34
```

输入 `python "11 calculate one filter.py" list` 可列出全部滤波量名称。

# 第 5 步：重新计算统计量

```
python "1 statistics.py"
```

得到闭壳、奇偶对比和液滴各节的数值，写入 `results/`。随机数种子固定，每次所得区间相同。

**滤波量总表的来源。** `UQ/data/filters.csv` 含全部滤波值及不确定度。`10 build book.py` 直接由 AME2026 质量表重新计算中子滤波量，并与该文件比较。若要连同更早的步骤（液滴拟合和协方差）一起重做，依次运行

```
cd ../../LD2026
python fit.py
python profile_fit.py
cd ../UQ
python analysis.py
python paired.py
cd "../Revision 2026-12-22/code"
```

这会覆盖 `LD2026/results` 和 `UQ/data` 中的文件。要恢复原文件，输入 `git checkout -- ../../LD2026 ../../UQ`。

# 第 6 步：画图

| 图 | 命令 |
|---|---|
| S1–S14、S21–S24 和图 12 | `python "2 plot 3D examples.py"` |
| 只画其中一幅，如 S6 | `python "2 plot 3D examples.py" S06` |
| 图 12 | `python "2 plot 3D examples.py" K90` |
| 图 6、8 和 S15 | `python "3 plot figures 6 8 and S15.py"` |
| S17–S20、S25、S26 | `python "7 plot published cases.py"` |
| S27–S34 | `python "16 plot chart of nuclides.py"` |
| S35 | `python "17 plot reading guide.py"` |
| 只画 S18 | `python "7 plot published cases.py" S18` |
| 图 1–5、7、9–11、13 和 S16 | `sh "9 draw other main figures.sh"` |

脚本 9 需要 Unix 终端：macOS、Linux 或 Windows 中的 Ubuntu。其余脚本在各系统都能运行。

**应看到** `../figures/` 中生成新的 PDF。绘图数值在 `../data for 3D figures/`、`../data for published cases/` 和 `../data for main figures/`，每幅图一个 CSV。`Figure atlas.md` 列出每幅图的图注、脚本和数据文件。

**用 Excel 或 Origin 画同一幅图**：打开 CSV，以 `N` 为横轴、`AME2026_keV` 为纵轴，`sigma_diag_keV` 作误差棒。各列含义见 `Manual ZH.md`。

# 第 7 步：修改图

1. 用文本编辑器（如 VS Code 或 IDLE）打开脚本。
2. 找到该图。脚本 2 中每幅图是 `CASES` 的一行；脚本 7 中每幅图是一个函数，`S17()` 至 `S26()`。脚本 16 中 `chart(` 后的列表设定放大区域：标题、N 的首末值、Z 的首末值。
3. 按需修改：

| 修改内容 | 位置 |
|---|---|
| $Z$、$N$ 范围 | 脚本 2 的 `Z=(a,b)`、`N=(a,b)` |
| (e)、(f) 中的两条链 | 脚本 2 的 `pick` |
| 模型颜色 | 脚本 2 的 `MODEL` |
| 色图 | `colors.py` 中的 `PAL`、`DIV`、`DEP`，用于全部核素图 |
| 坐标轴名称和标题 | `set_xlabel`、`set_ylabel`、`set_title` |
| 三维图视角 | `view_init(仰角, 方位角)` |
| 尺寸 | `figsize`，单位英寸 |
| 文件格式 | `savefig` 中文件名的后缀，如 `.png` 或 `.svg` |

4. 保存后运行第 6 步的命令。若结果不对，用 `git checkout -- "2 plot 3D examples.py"` 恢复原脚本。

**练习：画一个新区域。** 复制 `CASES` 中 S06 一行，改名为 `S30`，设置自己的范围，然后运行 `python "2 plot 3D examples.py" S30`。

# 第 8 步：生成论文

```
sh "run all.sh" tex
```

该命令把 `../text/` 中的文字和表格写入 TeX，并编译四个 PDF：中英文各有 ± 版和括号版。也可在任何系统上手动操作：

```
python "4 build manuscript.py"
cd ../manuscript/EN
pdflatex OES_EN
pdflatex OES_EN
pdflatex OES_EN
cd ../ZH
xelatex OES_ZH
xelatex OES_ZH
xelatex OES_ZH
cd ../../code
```

若运行脚本 4 后缺少个别汉字，输入 `git checkout -- ../manuscript/ZH/fonts` 后重新编译。

# 第 9 步：检查

```
python "5 check numbers.py"
```

**应看到**已检查的数值个数，以及问题数 `0`。该脚本把正文和图注中的数值与计算结果逐一比较。输入 `git status` 可查看哪些文件与下载时不同。PDF 含有日期，总会不同；CSV 应当相同，或仅末位不同。

# 第 10 步：一次完成全部

```
sh "run all.sh"
```

在双核 Linux 电脑上，全部约需 4 分钟。图和论文于 2026 年 12 月 22 日在空文件夹中重新下载后测试：39 幅图，核对 412 个数值，问题数 0。macOS 和 Windows 未经测试。

# 遇到问题时

| 提示 | 解决办法 |
|---|---|
| `No module named …` | 虚拟环境未启用，重新执行第 3 步的 `source …`。 |
| `can't open file` | 所在文件夹不对，或文件名未加引号。 |
| `No such file … mass_1.mas26` | 仓库不完整，请重新完整克隆。 |
| Windows 上出现 `UnicodeDecodeError` 或 `UnicodeEncodeError` | 在 Git Bash 中输入 `export PYTHONUTF8=1`，再重复命令。 |
| 图中汉字显示为方框 | 安装 Noto Sans CJK（第 1 步），再删除 matplotlib 缓存文件夹，其位置由 `python -c "import matplotlib;print(matplotlib.get_cachedir())"` 给出。 |
| `revtex4-2.cls not found` | 安装 `texlive-publishers`，或在 TeX Live 管理器中安装 `revtex`。 |
| `sh: command not found` | 使用 Git Bash 或 Ubuntu，不要用 Windows 命令提示符。 |

# 全部脚本

| 脚本 | 用途 |
|---|---|
| 1 statistics.py | 统计量和表格 |
| 2 plot 3D examples.py | 三维图和图 12 |
| 3 plot figures 6 8 and S15.py | 闭壳、奇偶对比、液滴 |
| 4 build manuscript.py | 由文字和表格生成 TeX |
| 5 check numbers.py | 核对正文数值与数据 |
| 6 make model masses.py | 由模型原始文件生成合并表 |
| 7 plot published cases.py | 已发表实例和模型比较 |
| 8 atlas file list and ZIPs.py | 图集、文件清单、投稿包 |
| 9 draw other main figures.sh | 其余正文图 |
| 10 build book.py | 本指南和手册，并检验全部公式 |
| 11 calculate one filter.py | 逐步计算一个滤波量 |
| run all.sh | 脚本 1–5 和 7–10 |
