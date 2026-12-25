# 壳模型给出的 Gamow–Teller 强度

[论文](../README%20ZH.md) · [English](README.md) · **中文** · **[手册：安装、准备、运行、使用、修改](Manual%20ZH.md)**

论文由质量和半衰期提取的强度，在这里用开源程序 [KSHELL](https://github.com/GaffaSnobb/kshell)（[论文](https://doi.org/10.1016/j.cpc.2019.06.011)）计算。结果见论文第 X 节以及图 12、S8 和 S9。

## 结果

| 问题 | 答案 |
|---|---|
| ⁴⁶Cr、⁵⁰Fe、⁵⁴Ni 的有效 B(GT) | 用 KB3G 和通常的阻滞因子 q = 0.74 计算得 0.39、0.37、0.36；由质量和半衰期得 0.35、0.42、0.34。没有调整任何参数 |
| ⁴²Ti、⁵⁸Zn | 1.91 和 0.51，实测 1.31 和 0.39 ± 0.05 |
| ⁶²Ge、⁶⁶Se | 用 JUN45 得 1.08 和 0.76，实测 0.25 ± 0.03 和 0.49 ± 0.15。封闭的 ⁵⁶Ni 核芯不够好 |
| ¹⁰⁰Sn 的 B(GT) | 3.9 ± 0.4 = 计算比值 ¹⁰⁰Sn/⁹⁸Cd（1.35 ± 0.08）× ⁹⁸Cd 实测值（2.90 ± 0.22）。2019 年衰变实验：4.4（相差 0.5 倍标准差）；2012 年：9.3（相差 2.2 倍） |
| ¹⁰⁰Sn 的强度是否集中在一个态？ | 是，计算中占 99% |

## 文件

| 位置 | 内容 |
|---|---|
| [code/1 install KSHELL.sh](code/1%20install%20KSHELL.sh) | 下载并编译 KSHELL |
| [code/shell_model.py](code/shell_model.py) | 生成相互作用、分区和输入，运行 KSHELL，读取结果 |
| [code/2 run KSHELL.py](code/2%20run%20KSHELL.py) | 论文的全部计算，每个核一行 |
| [code/3 analyze and draw.py](code/3%20analyze%20and%20draw.py) | 由已保存的结果生成表格和图，不需要 KSHELL |
| [interactions](interactions) | 自制的表面 δ 相互作用 |
| [runs](runs) | 每次运行的输入、分区和缩短的输出 |
| [results/runs](results/runs) | 每次运行一个结果文件：能量、占据数、强度函数 |
| [Tz=-1 effective strength.csv](results/Tz%3D-1%20effective%20strength.csv) | 计算和实测的有效 B(GT) |
| [ratio of tin-100 to cadmium-98.csv](results/ratio%20of%20tin-100%20to%20cadmium-98.csv) | 每组相互作用的比值 |
| [N=50 strengths.csv](results/N%3D50%20strengths.csv)、[strength functions.csv](results/strength%20functions.csv) | 全部强度 |
| [checks.json](results/runs/checks.json) | 检验：Ikeda 求和规则、同位旋对称性、SU(4) 极限 |

## 能否改进？

限制不在 KSHELL 本身。按收益与工作量排序：

1. **⁵⁸Zn、⁶²Ge 和 ⁶⁶Se 用更大的空间：** 把 f7/2 与 p3/2、f5/2、p1/2、g9/2 放在一起，需要计算集群。它可以检验 ⁶²Ge 的小强度是否来自 ⁵⁶Ni 的激发。
2. **¹⁰⁰Sn 用现实相互作用：** 用开源程序 NuHamil 和 imsrg++ 计算，后者可写出 KSHELL 的文件。这样就不需要与 ⁹⁸Cd 的比值，也不需要阻滞因子。
3. **⁷⁰Kr 和 ⁷⁴Sr：** 形变核，态数太多，无法完整计算。可用蒙特卡罗壳模型或形变平均场加 QRPA。

详见[手册第 12 节](Manual%20ZH.md#12-局限与更好的选择)。

## 局限

表面 δ 相互作用是示意性的，因此只使用相邻核之比；其不确定度涵盖四组相互作用，不涵盖不同的模型空间。⁵⁰Fe、⁵⁴Ni、⁵⁸Zn 和 ⁶⁶Se 的空间经过截断（图 S9）。
