# 手册：从下载到每个数值和每幅图

[首页](README%20ZH.md) · [English](Manual%20EN.md)

## 1. 安装

| 程序 | 用途 | Windows | macOS / Linux |
|---|---|---|---|
| Python 3.10 或更新 | 全部脚本 | [python.org](https://www.python.org/downloads/) | [python.org](https://www.python.org/downloads/) 或包管理器 |
| TeX Live | 论文 | [tug.org/texlive](https://tug.org/texlive/) | [MacTeX](https://tug.org/mactex/) 或包管理器 |
| 字体 Noto Serif CJK | 仅用于重新生成中文论文的字体 | — | `fonts-noto-cjk` |
| pandoc | 仅程序 6 | [pandoc.org](https://pandoc.org/installing.html) | [pandoc.org](https://pandoc.org/installing.html) |

```
git clone https://github.com/gezhuang0717/OES_202612.git
cd OES_202612
git checkout claude/nz-paper-2026-12-25   # 该分支合并到 main 后不需要这一行
cd "N equals Z paper/code"
pip install -r requirements.txt
```

脚本需要相邻的文件夹 `LD2026` 和 `Revision 2026-12-22`，因此要克隆整个仓库。脚本在 Linux 上运行过。在 Windows 上请逐条运行下面八条命令，不用 `run all.sh`。程序 3 按 Linux 路径查找中文字体；在其他系统上可直接编译已生成的 `NZ_ZH.tex`，字体就在 `fonts` 文件夹里。

## 2. 运行

| 命令 | 读取 | 写出 |
|---|---|---|
| `python "1 analysis.py"` | AME2026、NUBASE2026、`inputs/mass models.csv`（14 种模型） | `data` 中的全部表格，`results/numbers.json` |
| `python "1b beta decay.py"` | AME2026、NUBASE2026、程序 1 的结果 | `data` 中的九个表格，`results/numbers beta.json` |
| `python "1c decay data in AME2026.py"` | `inputs/decay energies in AME2026.csv`、程序 1 和 1b 的结果 | `data` 中的四个表格，`results/numbers decay.json` |
| `python "2 draw figures.py"` | `data`、`results` | `figures/Fig 1` 至 `Fig 11`、`Fig S1` 至 `Fig S7`，PDF 和 PNG |
| `python "3 build manuscript.py"` | `text`、`results`、`figures` | `manuscript` 中的四份论文 |
| `python "4 check numbers.py"` | 原始 AME2026 表 | `results/check.txt` |
| `python "5 first look at further ideas.py"` | AME2026 | 两个表 `data/idea ...csv` |
| `python "6 atlas file list and ZIPs.py"` | 以上全部 | 图集、文件清单、ZIP |

其他脚本都导入 `masses.py`，它读取质量表并定义滤波器。程序 4 不使用它，而是用结合能和 α 衰变能重新计算同样的量，因此 `masses.py` 中的错误会被发现。

手动编译论文：在 `manuscript/EN` 中运行三次 `pdflatex NZ_EN.tex`，在 `manuscript/ZH` 中运行三次 `xelatex NZ_ZH.tex`。

## 3. 自己计算一个滤波量

以 ⁵⁶Ni（Z = N = 28）的 α 能隙为例，AME2026 质量过剩的单位为 keV：

```python
from masses import *
M26[30,30], M26[26,26], M26[28,28]     # 60Zn、52Fe、56Ni：（数值，不确定度）
value(da(28,28))                       # (5312..., ...) keV
```

手算：δα = ME(⁶⁰Zn) + ME(⁵²Fe) − 2 ME(⁵⁶Ni)。

| 函数 | 物理量 | 单位 |
|---|---|---|
| `d2n(z,n)`、`d2p(z,n)` | 双中子能隙、双质子能隙 | keV |
| `da(z,n)` | α 能隙，不含 Wigner 尖点 | keV |
| `rem(z,n)` | 双闭壳的剩余量 | keV |
| `dV(z,n)`、`dV1(z,n)` | 双重差分 δVpn，偶–偶核与奇–奇核 | keV |
| `W(z)` | N = Z 处的 Wigner 系数 | keV |
| `rung(z,n)`、`dterm(z)` | 奇–奇核相对于相邻核的能量；T = 0 项 | keV |
| `mirror(z,n)`、`analog(z)`、`ladder(z)` | 预言质量 | keV |
| `halflife(z,m)` | 质量为 m 时的超允许衰变半衰期 | ms |
| `rate(Q,z,a)` | 正电子衰变与电子俘获的速率函数 f；Q 以 keV 为单位，z 为母核质子数 | — |

**由质量和半衰期求强度。** 以 ⁶²Ge 为例，T½ = 73.5 ms，衰变到相似态（⁶²Ga 基态）：

```python
Q=M26[32,30][0]-M26[31,31][0]          # 9697.6 keV
S=2*FT/(rate(Q,32,62)*0.0735)          # 2.40；Fermi 强度为 2
(S-2)/1.2754**2                        # 0.25，有效 B(GT)
```

结果低于 2（镜像核低于 1）表示质量或半衰期有误。对到激发态的跃迁，从 Q 中减去激发能，并用半衰期除以分支比：B(GT) = KGT·分支比/(f·T½)。

`value(滤波器, MODEL['WS4'])` 给出模型中的同一个量，`MODEL` 含有图中画出的六种模型：WS4、HFB-27、FRDM-2012、BSkG4、HFB-D1M 和 KTUY05；`MODEL_ALL` 含有全部 14 种。添加模型时，在 `inputs/mass models.csv` 中加一列（质量过剩，keV），并把名称加入 `masses.py` 的 `MODEL_ALL`；若要画出，再加入 `MODEL` 和程序 2 的 `MOD`。

### AME2026 采用了哪些衰变能？

`inputs/decay energies in AME2026.csv` 收录 AME2026 第一部分表 I 中 38 ≤ A ≤ 106、−4 ≤ N − Z ≤ 4 的 184 个 β⁺ 衰变能和电子俘获能。`label` 一列的含义与原表相同：

| 标记 | 含义 |
|---|---|
| 1、2、3 … | 参与平差 |
| U | 权重过小，未采用 |
| o | 已被同一研究组的新结果取代 |
| B、C | 舍弃，与其他数据冲突 |
| D | 舍弃，质量改用由相邻核走势得到的估计值 |
| F | 舍弃，精度可疑 |

`data/decay energies against masses.csv` 把每个数值与采用质量之差作比较。若要从已发表的 PDF 重新读取该表（需要程序 `pdftotext`）：`python "1c decay data in AME2026.py" <Chin. Phys. C 50, 120002 的 PDF>`。若想查看改用另一个 ¹⁰⁰Sn 质量后的变化，修改程序 1c 中的 `T[50,50]=...` 一行，结果写入 `data/what depends on 100Sn.csv`。

## 4. 增加一个滤波器

滤波器是一个字典，每个核对应一个权重。在 `masses.py` 中加一行：

```python
def my_filter(z,n):return {(z+2,n):1,(z,n):-2,(z-2,n):1}
```

使用前先检验它对 Wigner 尖点的响应：`value(my_filter(40,40),{(z,n):(abs(n-z),0) for z in range(30,52) for n in range(30,52)})`。结果为 0 表示尖点被消去。

## 5. 修改图

每幅图是 `2 draw figures.py` 中的一个函数：`f1` 至 `f11` 和 `s1` 至 `s7`。图 12、S8 和 S9 由 [shell model/code/3 analyze and draw.py](shell%20model/code/3%20analyze%20and%20draw.py) 绘制。`python "2 draw figures.py" 5 S2` 只重画图 5 和图 S2。

| 要修改 | 位置 |
|---|---|
| 颜色、字体、边框、图例 | 开头的 `STYLE` 部分 |
| 标题、坐标轴名称、范围 | 函数中的 `set_title`、`xlabel=`、`ylabel=`、`xlim=`、`ylim=` |
| 实测或预言 | `ame(...,True)` 或 `mfc='white'` 给出空心符号。规则：实心为实测，空心为预言、外推或模型 |
| 幻数线 | `shell(ax,(28,40,56,100))` |
| 核素标签 | `note(...)` 前面的元组：Z、A 和以点为单位的偏移 |
| 模型及其颜色 | 字典 `MOD` |
| 三维墙面 | 函数 `walls`：从后向前绘制，后面的线不会穿过前面的墙；`view=(24,-62)` 为视线方向，`LITE` 为颜色 |
| 图注 | `text/paper_EN.tex` 和 `text/paper_ZH.tex`，然后运行程序 3 |

## 6. 修改文字

修改 `text` 中的文件。数值写成 `[[da56:2]]`（保留 2 位小数）或 `[[da100:uda100:1]]`（数值和不确定度），名称见 `results/numbers.json`、`results/numbers beta.json` 和 `results/numbers decay.json`。程序 3 填入数值，因此文字与数据不会不一致。参考文献按引用顺序排列。

## 7. 使用其他质量

临时替换一个数值：`t=dict(M26);t[50,50]=(-56488,160);value(da(50,50),t)`。若使用新的质量表，把 AME 格式的文件放入 `LD2026/input`，并修改 `masses.py` 中 `A26,A20=...` 一行的文件名。
