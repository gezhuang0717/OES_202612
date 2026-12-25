# 用 KSHELL 做壳模型计算：使用手册

[English](Manual%20EN.md) · [文件夹说明](README%20ZH.md) · [论文](../README%20ZH.md)

本手册从零开始，一直到得出 Gamow–Teller 强度、表格和图。全部内容在 Linux（Ubuntu 24.04、gfortran 13、2 个处理器、15 GB 内存）上运行过。Windows 和 macOS 的步骤使用同样的命令，但没有在这里测试。

**目录：** [1 KSHELL 做什么](#1-kshell-做什么) · [2 安装](#2-安装) · [3 五分钟完成第一次计算](#3-五分钟完成第一次计算) · [4 需要哪些文件](#4-需要哪些文件) · [5 准备输入](#5-准备输入) · [6 运行](#6-运行) · [7 读取和使用结果](#7-读取和使用结果) · [8 重复论文中的结果](#8-重复论文中的结果) · [9 计算自己的核或相互作用](#9-计算自己的核或相互作用) · [10 修改图](#10-修改图) · [11 问题与解决办法](#11-问题与解决办法) · [12 局限与更好的选择](#12-局限与更好的选择)

## 1 KSHELL 做什么

原子核被看作惰性核芯加上少数轨道中的价核子。KSHELL 在给定 M 的全部允许的 Slater 行列式构成的基中写出哈密顿量，用 Lanczos 方法求最低的若干态。对 Gamow–Teller 衰变还多一步：把算符 στ 作用在母核基态上，以所得的态作为子核 Lanczos 计算的初始矢量。这样得到的 Lanczos 态给出精确的总强度以及正确的重心和宽度，约 100 次迭代后最低的几个态也已正确。

- 程序论文：N. Shimizu, T. Mizusaki, Y. Utsuno, Y. Tsunoda, Comput. Phys. Commun. 244, 372 (2019)，https://doi.org/10.1016/j.cpc.2019.06.011
- 所用源代码：https://github.com/GaffaSnobb/kshell ，2025 年 10 月 3 日的版本 41ea03a。许可证为 GPLv3（见其 README），因此没有复制到本仓库，由脚本 1 下载。

## 2 安装

**Linux（Ubuntu、Debian）**

```sh
sudo apt update
sudo apt install git gfortran make liblapack-dev libopenblas-dev python3 python3-numpy python3-scipy python3-pandas python3-matplotlib
cd "N equals Z paper/shell model/code"
sh "1 install KSHELL.sh" ~/kshell          # 下载并编译，约 1 分钟
export KSHELL_DIR=~/kshell                  # 写入 ~/.bashrc 即可长期有效
```

**Windows。** KSHELL 需要 Linux 环境。以管理员身份打开 PowerShell，输入 `wsl --install`，重启后从开始菜单打开“Ubuntu”，再按 Linux 的步骤操作。Windows 的文件位于 `/mnt/c/Users/<用户名>/`。

**macOS**

```sh
brew install gcc openblas git
export LIBS="-L$(brew --prefix openblas)/lib -lopenblas -lm"
sh "1 install KSHELL.sh" ~/kshell
export KSHELL_DIR=~/kshell
```

若想手动安装，脚本所做的就是：

```sh
git clone https://github.com/GaffaSnobb/kshell ~/kshell
cd ~/kshell/src
make FC=gfortran FFLAGS="-O3 -march=native -fopenmp -fallow-argument-mismatch" LIBS="-llapack -lblas -lm"
cp kshell.exe transit.exe count_dim.exe ../bin/
```

检查：`ls ~/kshell/bin/*.exe` 应列出 `kshell.exe`、`transit.exe` 和 `count_dim.exe`。后缀 .exe 只是名字，它们是 Linux 程序。

## 3 五分钟完成第一次计算

用 KB3G 相互作用手动计算 ⁴²Ti（⁴⁰Ca 之外两个质子）的 Gamow–Teller 强度：

```sh
mkdir ~/test42Ti; cd ~/test42Ti
cp $KSHELL_DIR/snt/kb3g.snt .
printf '0\n' | python3 $KSHELL_DIR/bin/gen_partition.py kb3g.snt parent.ptn 2 0 +      # 42Ti：2 个价质子，0 个价中子
printf '0\n' | python3 $KSHELL_DIR/bin/gen_partition.py kb3g.snt daughter.ptn 1 1 +    # 42Sc：1 个质子，1 个中子
cat > parent.input <<'END'
&input
  fn_int = "kb3g.snt"
  fn_ptn = "parent.ptn"
  fn_save_wave = "parent.wav"
  mtot = 0
  is_double_j = .true.
  n_eigen = 1
  maxiter = 300
  max_lanc_vec = 200
  hw_type = 2
&end
END
$KSHELL_DIR/bin/kshell.exe parent.input > parent.log
cat > GT.input <<'END'
&input
  fn_int = "kb3g.snt"
  fn_ptn = "daughter.ptn"
  fn_ptn_init = "parent.ptn"
  fn_load_wave = "parent.wav"
  op_type_init = "GT"
  mtot = 2
  is_double_j = .true.
  n_eigen = 10
  maxiter = 1
  max_lanc_vec = 60
  hw_type = 2
&end
END
$KSHELL_DIR/bin/kshell.exe GT.input > GT.log
grep "<H>" parent.log                    # 基态能量：-19.89198 MeV
grep "sum rule Sum" GT.log               # 总 B(GT)：6.00000 = 3(Z-N)，即 Ikeda 求和规则
grep "strength function" GT.log | tail   # 迭代次数、态、能量、B(GT)、占总强度的份额
```

用本文件夹的 Python 程序完成同样的计算：

```sh
cd "N equals Z paper/shell model/code"
python3 -c "from shell_model import *; print(gamow_teller('42Ti test','kb3g.snt',(20,20),22,20))"
```

## 4 需要哪些文件

| 文件 | 内容 | 来源 |
|---|---|---|
| `X.snt` | 相互作用：轨道列表、单粒子能、两体矩阵元 | 已发表的在 `$KSHELL_DIR/snt`；自制的由 [shell_model.py](code/shell_model.py) 中的 `write_sdi` 生成，存于 [interactions](interactions) |
| `X.ptn` | 分区：各轨道允许的占据数，即一个核的模型空间 | `gen_partition.py` |
| `X.input` | 一次运行的设置 | 手写，或由 shell_model.py 中的 `kshell()` 生成 |
| `X.wav` | 波函数（二进制，体积大） | KSHELL 写出，只供下一步使用，随后删除 |
| `X.log` | 文本形式的全部结果 | `kshell.exe` 的输出 |

.snt 文件的结构（KB3G 的前几行）：

```
4 4   20 20            质子和中子轨道数，核芯的 Z 和 N
1  0 3 7 -1            轨道编号，n，l，2j，2tz（-1 质子，+1 中子）：1 = 质子 0f7/2
...
8 0                    单体项的数目，方法
1 1   -8.6000          轨道，轨道，单粒子能（MeV）
...
518 1 42 -0.33333      两体项的数目，方法 1：按 (A/42)^(-1/3) 标度
1 1 1 1  0  -1.92      a b c d J  <ab;J|V|cd;J>（MeV）
```

本文使用的相互作用：KB3G（pf 壳，https://doi.org/10.1016/S0375-9474(01)00967-8 ）、GXPF1A（pf 壳，https://doi.org/10.1140/epjad/i2005-06-032-2 ）、JUN45（f5/2 p g9/2 壳，https://doi.org/10.1103/PhysRevC.80.064323 ），以及为 g9/2 d5/2 g7/2 d3/2 s1/2 自制的表面 δ 相互作用。

## 5 准备输入

**价核子数。** 减去核芯：用 KB3G 计算 ⁵⁸Zn 时，价质子为 30−20 = 10，价中子为 28−20 = 8。β⁺ 衰变的子核少一个质子、多一个中子。

**分区。** `gen_partition.py` 在屏幕上提问：

```
python3 $KSHELL_DIR/bin/gen_partition.py kb3g.snt out.ptn 10 8 +
   truncation scheme ?   0 = 不截断    1 = 粒子-空穴截断    2 = hw 截断
   （选 1 时）轨道编号，例如   2 3 4 6 7 8        f7/2 以上的全部轨道
              这些轨道中粒子数的下限和上限，例如   0 4
              空行结束
```

- 最后一个参数为宇称，`+` 或 `-`。
- 输出文件不能事先存在。
- 上限决定计算规模。本文件夹中的“t = 2”表示闭壳以上最多两个粒子。
- 子核的上限要比母核多 1（t+1），因为 στ 本身就能激发一个粒子，否则求和规则不成立。

**运行前先看规模：** `python3 $KSHELL_DIR/bin/count_dim.py kb3g.snt out.ptn`，看 `dim. 0`（2M = 0）一行。内存 = 维数 × 4 字节 × max_lanc_vec。

| 维数 | 内存（100 个矢量） | 60 次迭代的时间（2 个处理器） |
|---:|---:|---:|
| 10⁵ | 0.04 GB | 不到 1 分钟 |
| 10⁶ | 0.4 GB | 2–4 分钟 |
| 2 × 10⁶ | 0.8 GB | 3–8 分钟 |
| 6 × 10⁶ | 2.5 GB | 15 分钟 |
| 10⁸ | 40 GB | 小型计算机无法完成，需要计算集群 |

以上时间是一次只运行一个计算时测得的。在两个处理器上同时运行两个计算会慢许多倍。

**.input 文件中的设置**

| 名称 | 含义 | 本文取值 |
|---|---|---|
| `fn_int`、`fn_ptn` | 相互作用与分区 | |
| `fn_save_wave`、`fn_load_wave`、`fn_ptn_init` | 保存态；读入初态及其分区 | 先母核，后子核 |
| `mtot` | 基的 2M；当 `is_double_j = .true.` 时只求 J = M 的态 | 0⁺ 用 0，1⁺ 用 2 |
| `n_eigen` | 需要的态数 | 母核 1，子核 10 |
| `max_lanc_vec`、`maxiter` | 保留的 Lanczos 矢量数与重启次数 | 求收敛的态用 200 和 300；求强度函数用 60–100 和 1 |
| `op_type_init` | 作用在读入态上的算符 | `"GT"`；另有 `"E2"`、`"M1"` |
| `eff_charge`、`gl`、`gs` | 有效电荷和 g 因子，Gamow–Teller 计算不使用 | |
| `hw_type` | 谐振子长度，2 = 45A^(−1/3)−25A^(−2/3) | Gamow–Teller 计算不使用 |

求任意 J 的激发态：`is_double_j = .false.`，`mtot = 0`，`n_eigen = 10`。

## 6 运行

```sh
export OMP_NUM_THREADS=8            # 处理器数
export OMP_STACKSIZE=512m           # 不设时，大型计算可能以 "segmentation fault" 中断
$KSHELL_DIR/bin/kshell.exe parent.input > parent.log
```

后台运行长计算：`nohup $KSHELL_DIR/bin/kshell.exe parent.input > parent.log 2>&1 &`，用 `tail -f parent.log` 查看进度。

## 7 读取和使用结果

- **能量：** 含 `<H>` 的一行给出相对于核芯的能量（MeV），`J` 和 `T` 写作 2J/2 和 2T/2。相互作用不含库仑能。
- **占据数：** `<p Nj>` 和 `<n Nj>`，按轨道次序排列。
- **总强度：** `sum rule Sum_k B(GT…)`，即 \|⟨στ⟩\|²，不含阻滞因子，也不含 g_A²。
- **强度函数：** `strength function  迭代次数  态  能量  B(GT)  份额`。只用迭代次数最大的那些行。
- **相对于相似态的能量：** 1⁺ 态的能量减去母核的能量。相互作用保持同位旋，因此子核中相似态的能量等于母核的能量。这只在两者使用同一空间时成立。截断空间中子核多允许一个激发，相似态必须在子核空间中计算：取 `mtot = 0` 求最低的 J = 0 态（脚本 2 的函数 `analog`）。若省略这一步，⁵⁸Zn 的结果会差四倍。
- **半衰期：** 每个态的衰变率为 q² g_A² B(GT) f(Q−E) / 6144.5 s。速率函数 f 为 [../code/masses.py](../code/masses.py) 中的 `rate(Q, Z, A)`。[脚本 3](code/3%20analyze%20and%20draw.py) 完成这一步，给出可与质量和半衰期直接比较的有效 B(GT)。
- **阻滞：** 由于价空间有限，计算强度大于实测值。pf 壳取 q = 0.744 ± 0.015，q² = 0.55（https://doi.org/10.1103/PhysRevC.53.R2602 ）。
- **计算的不确定度：** 脚本 3 把四部分平方相加：两种相互作用在同一空间中差别的一半（KB3G 或 JUN45 与 GXPF1A 比较）、最后一步放宽截断引起的变化、q² 的 4%，以及衰变能改变 1σ 引起的变化。结果见 `results/theory with uncertainties.csv` 和图 S9。这些都是估计值。要增加第二种相互作用，可复制 `R` 中的一行，并在名称末尾加 ` gx`。
- **先检验相互作用：** 对 N ≈ Z 的核，质子部分与中子部分必须相同。`jj44pna.snt` 中两者不同（f5/2 为 −14.9 和 −9.2 MeV），得到的 ⁶²Ge 的 1⁺ 态高出 6 MeV。

## 8 重复论文中的结果

```sh
export KSHELL_DIR=~/kshell
cd "N equals Z paper/shell model/code"
python3 "2 run KSHELL.py"                    # 运行所有尚无结果的计算（约 2 小时）
python3 "2 run KSHELL.py" "42Ti" "62Ge"      # 只运行这些，即使已有结果
python3 "3 analyze and draw.py"              # 表格和图，几秒钟，不需要 KSHELL
python3 "4 list all runs.py"                 # 全部计算一览表，附输入和输出的链接
```

| 文件夹 | 内容 |
|---|---|
| [code](code) | 三个脚本和 `shell_model.py` |
| [interactions](interactions) | 自制的相互作用 |
| [runs](runs) | 每次运行的输入、分区和缩短的输出 |
| [results](results) | `results/runs` 中每次运行一个 JSON 文件；表格为 CSV |
| [../figures](../figures) | 图 12、S8 和 S9，PDF 和 PNG |

## 9 计算自己的核或相互作用

用现有相互作用计算另一个核：在[脚本 2](code/2%20run%20KSHELL.py) 的字典 `R` 中加一行，例如

```python
R['44V']=dict(inter='kb3g.snt',core=(20,20),Z=23,N=21)                                  # 完整空间
R['56Cu t3']=dict(inter='gxpf1a.snt',core=(20,20),Z=29,N=27,trunc=(P,0,3),trunc_d=(P,0,4))
```

母核基态必须是 0⁺。对其他自旋，在 `kshell` 中把 `mtot` 设为 2J，并对 J−1、J 和 J+1 各做一次子核计算。

改变表面 δ 相互作用的强度：`write_sdi('my.snt', A0=0.3, A1=0.25, esp=(-6.5, 0, 0.17, 2.2, 1.6))`。A0 和 A1 为 T = 0 和 T = 1 的强度（MeV）；`esp` 为 ¹⁰⁰Sn 处 g9/2、d5/2、g7/2、d3/2、s1/2 的单粒子能，程序会换算到核芯 ⁸⁰Zr。

使用其他研究组的相互作用：把 .snt 文件放入 `interactions`。NuShellX 格式的文件可用 `$KSHELL_DIR/bin/nushell2snt.py` 转换。

## 10 修改图

所有图都由[脚本 3](code/3%20analyze%20and%20draw.py) 绘制，它只读取已保存的结果。标题和轴名是 `set_title`、`xlabel`、`ylabel` 后面的文字；颜色在文件开头（`INK`、`RED` 等）；范围为 `xlim` 和 `ylim`；阻滞因子及其不确定度为 `Q1` 和 `uQ1`。图以 PDF 和 PNG 存入论文的 `figures` 文件夹（图 12、S8 和 S9）。

## 11 问题与解决办法

| 现象 | 原因 | 办法 |
|---|---|---|
| 编译时出现 `Rank mismatch` 或 `Type mismatch` | gfortran 10 或更新 | 在 FFLAGS 中保留 `-fallow-argument-mismatch` |
| `cannot find -llapack` | 缺少库 | 安装 `liblapack-dev libopenblas-dev` |
| 一开始就 `Segmentation fault` | 堆栈太小 | `export OMP_STACKSIZE=512m; ulimit -s unlimited` |
| `Illegal instruction` | 在另一台计算机上编译 | 重新编译，或 `ARCH= sh "1 install KSHELL.sh"` |
| gen_partition 停止或不提问 | 输出文件已存在 | 先删除该文件 |
| 无提示地被终止 | 内存不足 | 减小 `max_lanc_vec` 或截断上限 |
| 完整空间中总 B(GT) 小于 3(Z−N) | 子核截断过强 | 子核用 t+1 |
| 子核计算在 `Norm : 1E-09` 后停止 | 强度为零（例如 SU(4) 对称性） | 这就是结果，不是错误 |
| 最低 1⁺ 态的能量仍在变化 | 迭代次数不足 | `max_lanc_vec` 取 100–200 |

## 12 局限与更好的选择

- KSHELL 本身很快，也经过充分检验。最大的改进来自更大的计算机：它可用 MPI 在多个节点上运行，其说明给出的上限为数百亿个基矢。
- 表面 δ 相互作用是简单模型，适合计算相邻核之间的比值，不适合给出绝对能量。最有用的改进是采用 ¹⁰⁰Sn 附近空间的现实相互作用。可用开源程序计算：NuHamil（核力矩阵元，https://github.com/Takayuki-Miyagi/NuHamil-public ）和 imsrg++（价空间相互作用和 Gamow–Teller 算符，https://github.com/ragnarstroberg/imsrg ）。imsrg++ 写出的文件可由 KSHELL 读取，这时不再需要阻滞因子。
- 对 ⁷⁴Sr 等更重的 N = Z 附近核，空间太大，无法精确对角化。此时蒙特卡罗壳模型或形变平均场加 QRPA 更合适。
- 截断的结果应当外推：比较 t = 2、3、4，并以差别作为不确定度。
