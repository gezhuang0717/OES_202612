# 壳模型给出的 Gamow–Teller 强度

[论文](../README%20ZH.md) · [English](README.md) · **中文** · **[手册：安装、准备、运行、使用、修改](Manual%20ZH.md)**

论文由质量和半衰期提取的强度，在这里用开源程序 [KSHELL](https://github.com/GaffaSnobb/kshell)（[论文](https://doi.org/10.1016/j.cpc.2019.06.011)）计算。结果见论文第 X 节以及图 12、S8 和 S9。

## 从零到每一幅图

共五步。第 1–3 步需要 KSHELL；第 4、5 步不需要，因为全部结果都已保存在这里。

| 步骤 | 命令（在 `code` 文件夹中） | 时间 | 得到什么 |
|---|---|---|---|
| 0. 下载 | `git clone https://github.com/gezhuang0717/OES_202612.git`，然后 `cd "OES_202612/N equals Z paper/shell model/code"` | 2 分钟 | 本文件夹 |
| 1. 安装 KSHELL | `sh "1 install KSHELL.sh"`，然后 `export KSHELL_DIR=~/kshell` | 1 分钟 | 程序 `kshell.exe`（[手册第 2 节](Manual%20ZH.md)） |
| 2. 第一次计算 | `python3 "2 run KSHELL.py" "42Ti"` | 5 秒 | [results/runs/42Ti.json](results/runs/42Ti.json)：总 B(GT) = 6.00 |
| 3. 论文的全部计算 | `python3 "2 run KSHELL.py"` | 2 小时，2 个处理器，4 GB | 40 个结果文件，[连同输入和输出列在这里](All%20runs%20ZH.md) |
| 4. 表格和图 | `python3 "3 analyze and draw.py"` | 10 秒 | [results](results) 中的表格和图 12、S8、S9 |
| 5. 全部计算一览表 | `python3 "4 list all runs.py"` | 1 秒 | [All runs ZH.md](All%20runs%20ZH.md)、[all runs.csv](results/all%20runs.csv) |

输入文件怎样生成、每一行的含义、怎样计算别的核：见[手册](Manual%20ZH.md)第 4、5、9 节；物理原理见第 1 节。

## 图、程序、数据

| 图 | 内容 | 绘图程序 | 读取 | 重画 |
|---|---|---|---|---|
| [图 12](../figures/Fig%2012.png) | 带不确定度的理论值与实测强度；¹⁰⁰Sn 与衰变能 | [3 analyze and draw.py](code/3%20analyze%20and%20draw.py) | [theory with uncertainties.csv](results/theory%20with%20uncertainties.csv)、[strength functions.csv](results/strength%20functions.csv)、[ratio of tin-100 to cadmium-98.csv](results/ratio%20of%20tin-100%20to%20cadmium-98.csv) | `python3 "3 analyze and draw.py"` |
| [图 S8](../figures/Fig%20S8.png) | 七个核的计算强度函数 | 同上 | [strength functions.csv](results/strength%20functions.csv) | 同上 |
| [图 S9](../figures/Fig%20S9.png) | 截断、第二种相互作用和总不确定度 | 同上 | [Tz=-1 effective strength.csv](results/Tz%3D-1%20effective%20strength.csv)、[N=50 strengths.csv](results/N%3D50%20strengths.csv) | 同上 |

颜色、标题、坐标范围和阻滞因子的修改：见[手册第 10 节](Manual%20ZH.md)。

## 结果

| 问题 | 答案 |
|---|---|
| ⁴⁶Cr、⁵⁰Fe、⁵⁴Ni 的有效 B(GT) | 计算得 0.41 ± 0.02、0.38 ± 0.02、0.30 ± 0.06；由质量和半衰期得 0.35 ± 0.02、0.42 ± 0.02、0.34 ± 0.02。阻滞因子 q = 0.744 ± 0.015，没有调整任何参数 |
| ⁵⁸Zn | 计算 0.48 ± 0.14，实测 0.39 ± 0.05 |
| ⁴²Ti | 计算 2.04 ± 0.14，实测 1.31 ± 0.03。计算缺少 ⁴⁰Ca 的激发 |
| ⁶²Ge | 实测 0.25 ± 0.03。封闭 ⁵⁶Ni 核芯：1.09（JUN45）、0.71（GXPF1A）。f7/2 中最多一个空穴：0.33（GXPF1A，尚未收敛）。**⁵⁶Ni 的激发解释了大部分强度减小** |
| ⁶⁶Se | 0.77（JUN45）、0.63（GXPF1A，f7/2 封闭），实测 0.49 ± 0.15 |
| 理论不确定度 | 两种相互作用的差别、截断、阻滞因子、衰变能的 1σ：[表格](results/theory%20with%20uncertainties.csv)，图 S9 |
| ¹⁰⁰Sn 的 B(GT) | 3.9 ± 0.4 = 计算比值 ¹⁰⁰Sn/⁹⁸Cd（1.35 ± 0.08）× ⁹⁸Cd 实测值（2.90 ± 0.22）。2019 年衰变实验：4.4（相差 0.5 倍标准差）；2012 年：9.3（相差 2.2 倍） |
| ¹⁰⁰Sn 的强度是否集中在一个态？ | 是，计算中占 99% |

## 文件

| 位置 | 内容 |
|---|---|
| [code/1 install KSHELL.sh](code/1%20install%20KSHELL.sh) | 下载并编译 KSHELL |
| [code/shell_model.py](code/shell_model.py) | 生成相互作用、分区和输入，运行 KSHELL，读取结果 |
| [code/2 run KSHELL.py](code/2%20run%20KSHELL.py) | 论文的全部计算，每个核一行 |
| [code/3 analyze and draw.py](code/3%20analyze%20and%20draw.py) | 由已保存的结果生成表格和图，不需要 KSHELL |
| [code/4 list all runs.py](code/4%20list%20all%20runs.py) | 生成全部计算一览表：[All runs ZH.md](All%20runs%20ZH.md)、[all runs.csv](results/all%20runs.csv) |
| [interactions](interactions) | 自制的表面 δ 相互作用 |
| [runs](runs) | 每次运行的输入、分区和缩短的输出 |
| [results/runs](results/runs) | 每次运行一个结果文件：能量、占据数、强度函数 |
| [Tz=-1 effective strength.csv](results/Tz%3D-1%20effective%20strength.csv) | 计算和实测的有效 B(GT) |
| [ratio of tin-100 to cadmium-98.csv](results/ratio%20of%20tin-100%20to%20cadmium-98.csv) | 每组相互作用的比值 |
| [theory with uncertainties.csv](results/theory%20with%20uncertainties.csv) | 两种相互作用的平均值、不确定度的四个部分、实测值 |
| [N=50 strengths.csv](results/N%3D50%20strengths.csv)、[strength functions.csv](results/strength%20functions.csv) | 全部强度 |
| [checks.json](results/runs/checks.json) | 检验：Ikeda 求和规则、同位旋对称性、SU(4) 极限 |

## 能否改进？

限制不在 KSHELL 本身。按收益与工作量排序：

1. **⁵⁸Zn、⁶²Ge 和 ⁶⁶Se 用更大的空间：** 允许 f7/2 中有两个或更多空穴，并与 p3/2、f5/2、p1/2、g9/2 放在一起，需要计算集群。一个空穴已使 ⁶²Ge 从 0.71 降到 0.33，下一步可判断结果是否已经稳定。
2. **¹⁰⁰Sn 用现实相互作用：** 用开源程序 NuHamil 和 imsrg++ 计算，后者可写出 KSHELL 的文件。这样就不需要与 ⁹⁸Cd 的比值，也不需要阻滞因子。
3. **⁷⁰Kr 和 ⁷⁴Sr：** 形变核，态数太多，无法完整计算。可用蒙特卡罗壳模型或形变平均场加 QRPA。

详见[手册第 12 节](Manual%20ZH.md#12-局限与更好的选择)。

## 局限

表面 δ 相互作用是示意性的，因此只使用相邻核之比；其不确定度涵盖四组相互作用，不涵盖不同的模型空间。⁵⁰Fe、⁵⁴Ni、⁵⁸Zn、⁶²Ge（GXPF1A）和 ⁶⁶Se 的空间经过截断（图 S9）。⁶⁶Se 只计算了一个空间，因此没有截断误差。KSHELL 自带的 `jj44pna.snt` 不能用于这里：其质子部分与中子部分不同，不保持同位旋。
