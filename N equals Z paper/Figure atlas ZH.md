# 图集：沿 N = Z 的原子核质量

[首页](README%20ZH.md) · [English](Figure%20atlas%20EN.md)

每幅图都由 [code/2 draw figures.py](code/2%20draw%20figures.py)；命令 `python "2 draw figures.py" 5` 只重画图 5。

## 图 1: 八个滤波器的权重与响应

![图 1](figures/Fig%201.png)

本文使用的滤波器。(a)–(h) 各质量的权重，中心核位于 $(N_0,Z_0)$，虚线为 $N=Z$，红色和蓝色方格分别表示正、负权重。(i) 滤波器置于 $N=Z$ 时，对左侧所列各项一个单位的响应。第一行为零表示 Wigner 尖点精确相消。最后一行为 $A=80$ 处液滴模型的平滑部分（MeV），采用文献 \[Ge2026\] 的参数，不含对称能、对能和 Wigner 项。

数据：无；权重在 code/masses.py 中定义 · [PDF](figures/Fig%201.pdf) · 函数 `f1()`

## 图 2: N = Z 处的三种能隙

![图 2](figures/Fig%202.png)

\(a\) 由 AME2026 得到的偶–偶 $N=Z$ 核的双中子能隙（圆）、双质子能隙（方块）和 $\alpha$ 能隙（菱形）。虚线曲线为取 $W=47/A$ MeV 时 Wigner 能对 $\delta_{2n}$ 和 $\delta_{2p}$ 的贡献 $4W$。竖直虚线标出 $A=28$、40、56 和 100。在灰色区域内，两种通常能隙中至少有一种需要尚未测量的丰质子核质量。(b) 左柱：两种通常能隙之和；右柱：式 (4) 中的质子–中子相互作用。二者之差即 $\alpha$ 能隙（MeV），标在柱顶。多数不确定度小于符号。

数据：[gaps along N=Z.csv](data/gaps%20along%20N%3DZ.csv) · [PDF](figures/Fig%202.pdf) · 函数 `f2()`

## 图 3: α 能隙：分布图、墙图与核链

![图 3](figures/Fig%203.png)

偶–偶核的 $\alpha$ 能隙。(a) 分布图。斜虚线为 $N=Z$，水平和竖直虚线对应 $Z$ 或 $N=8$、14、20、28 和 50。黑框标出正文讨论的交叉点，紫框标出 $^{80}$Zr。色标在零附近为线性，其外为对数。(b) 同样的数值沿 $N-Z$ 不变的方向以墙面形式表示。(c) $N-Z$ 不变的核链。竖直虚线标出 $Z=28$ 和 50，点线为 $N=Z$ 处的平滑液滴值。(d) 两个闭壳之间的放大图。阴影带包含 $^{76}$Sr 和 $^{80}$Zr，超出图框的峰属于 $N=50$。小于符号的误差棒不可见。

数据：[alpha gap map.csv](data/alpha%20gap%20map.csv), [gaps along N=Z.csv](data/gaps%20along%20N%3DZ.csv) · [PDF](figures/Fig%203.pdf) · 函数 `f3()`

## 图 4: 双闭壳是否等于两部分之和

![图 4](figures/Fig%204.png)

\(a\) 双幻核的 $\alpha$ 能隙与其旁侧质子脊和中子脊之和的比较。虚线表示二者相等，色带为 $\pm0.35$ MeV。(b) 式 (5) 的剩余量 $R_\alpha$：AME2026（实心圆）与六种质量模型（空心符号）。虚线和色带的含义与 (a) 相同。红色短线为平滑液滴模型的数值，即没有壳闭合时的数值；红线到圆点的距离就是双闭壳增加的结合能。模型数据表从 $Z=8$ 开始，不含 $^{16}$O 的全部相邻核；HFB-D1M 缺少 $^{100}$Sn 的一个相邻核。$^{80}$Zr 用于对照。未见误差棒处，其大小小于符号。

数据：[additivity.csv](data/additivity.csv) · [PDF](figures/Fig%204.pdf) · 函数 `f4()`

## 图 5: 直到 96Cd 的 Wigner 系数

![图 5](figures/Fig%205.png)

\(a\) 式 (6) 的 Wigner 系数乘以 $A$。圆点只用实测质量，空心菱形使用一个由镜像核得到的质量，用线连接的空心符号为质量模型。橙线为 $47$ MeV \[Satula1997\]，色带为 $20\leq A\leq76$ 实测值的平均值和标准差。(b) 偶–偶（圆）和奇–奇（方块）$N=Z$ 核的质子–中子双重差分。空心符号含有一个预言质量。点线 $\kappa/A$ 由 $T(T+1)$ 得到，$\kappa=76$ MeV。竖直虚线标出 $A=28$、40、56 和 100。

数据：[Wigner coefficient.csv](data/Wigner%20coefficient.csv), [proton-neutron double difference.csv](data/proton-neutron%20double%20difference.csv) · [PDF](figures/Fig%205.pdf) · 函数 `f5()`

## 图 6: 质子-中子对与同位旋阶梯

![图 6](figures/Fig%206.png)

\(a\) 奇–奇核相对于 $N-Z$ 相同的相邻偶–偶核平均值的能量：$N=Z$ 处的 $T=1$ 态（圆）和 $T=0$ 态（菱形），以及 $N=Z+2$ 处的基态（方块）。曲线和色带为 $152/A$ MeV 以及 $46\leq A\leq82$ 数据的离散。(b) 式 (8) 的 $T=0$ 项 $d$，以 $W$ 为单位。虚线为 SU(4) 的数值 1，点线为文献 \[Satula1997\] 引用的较早估计 0.56，红色柱为新结果。$^{94}$Ag 的数值使用 $7^+$ 态 \[Virtanen2026\]，并给出误差棒。(c) $N=Z$ 处 $T=2$ 态与 $T=1$ 态激发能之比。水平线分别为 $T^2$、$T(T+1)$ 和 $T(T+4)$ 的比值。实心圆只用实测能量。空心圆的 $T=2$ 能量由相似核得到；当 $A\geq68$ 时，除 $A=76$ 和 80 外，$T=1$ 能量取自 (a) 中的曲线。其误差棒主要来自各点共有的不确定度。(a) 和 (c) 中的竖直虚线标出 $A=28$、40 和 56。

数据：[isospin rungs.csv](data/isospin%20rungs.csv), [pair staggering at constant N-Z.csv](data/pair%20staggering%20at%20constant%20N-Z.csv), [isospin parameter x.csv](data/isospin%20parameter%20x.csv) · [PDF](figures/Fig%206.pdf) · 函数 `f6()`

## 图 7: 同位旋对称性、预言质量与半衰期

![图 7](figures/Fig%207.png)

\(a\) $T=1$ 三重态的曲率 $c$。圆点为实测值，空心方块至少含有一个 AME2026 外推值。虚线为对 $A\geq26$ 实测三重态的线性拟合。(b) 奇–奇 $N=Z$ 核的质量相对于本文采用的预言值。空心三角形分别表示两种方法，空心方块为 AME2026 外推值。阴影区内没有实测质量。(c) 超允许 Fermi 衰变的半衰期：实测值（圆点）、用本文预言质量计算的值（空心菱形）以及用 AME2026 外推质量计算的值（空心方块）。(c) 中没有误差棒的符号为计算值，或其不确定度小于符号。

数据：[triplet curvature.csv](data/triplet%20curvature.csv), [odd-odd N=Z masses.csv](data/odd-odd%20N%3DZ%20masses.csv) · [PDF](figures/Fig%207.pdf) · 函数 `f7()`

## 图 8: 由质量和半衰期得到的强度

![图 8](figures/Fig%208.png)

由质量和半衰期得到的跃迁强度，式 (12)。(a) 母态为 $0^+$、$T=1$ 的奇–奇 $N=Z$ 核。虚线为 Fermi 强度 2。在灰色区域内，实测半衰期长于所假定质量允许的数值。$A\geq86$ 处，同一核的符号为清晰起见左右错开。(b) 超出 Fermi 强度 $B_{\rm F}$ 的部分除以 $g_A^2$。空心符号含有外推质量（$^{70}$Kr，因其子核 $^{70}$Br）或本文由镜像核预言的质量（$A\geq91$）。不确定度大于 0.5 的核未画出。竖直虚线标出 $A=40$ 和 56。

数据：[beta strength in half-lives.csv](data/beta%20strength%20in%20half-lives.csv), [masses from half-lives.csv](data/masses%20from%20half-lives.csv) · [PDF](figures/Fig%208.pdf) · 函数 `f8()`

## 图 9: 100Sn 的质量与 N = Z 附近的测量现状

![图 9](figures/Fig%209.png)

\(a\) $^{100}$Sn 的质量过剩。AME2026 的数值对应文献 \[Hinke2012\] 的 $\beta$ 衰变能。第二个点由文献 \[Lubos2019\] 的衰变能和文献 \[Mougeot2021\] 的 $^{100}$In 质量得到。空心菱形为本文由与其他双闭壳核的比较、由 Gamow–Teller 能量得到的估计及二者的平均（色带），下方六个空心符号为质量模型。(b) $N=Z$ 附近的核。绿色标尺为 AME2026 实测质量的不确定度，橙色格为本文由同位旋对称性预言的核，红框标出表 I 中的奇–奇 $N=Z$ 核。

数据：[tin-100.csv](data/tin-100.csv), [proton-rich masses from mirror nuclei.csv](data/proton-rich%20masses%20from%20mirror%20nuclei.csv), [odd-odd N=Z masses.csv](data/odd-odd%20N%3DZ%20masses.csv) · [PDF](figures/Fig%209.pdf) · 函数 `f9()`

## 图 10: 100Sn 附近的 Gamow-Teller 衰变

![图 10](figures/Fig%2010.png)

$^{100}$Sn 附近的 Gamow–Teller 衰变。(a) 从 Ru 到 Sn 的 21 个核按式 (14) 得到的能量，已减去拟合中的库仑部分和奇粒子部分。虚线为拟合。叉号为不使用这五个核时拟合的预言。空心菱形为对 $^{100}$Sn 的预言。左右错开的灰色符号由文献 \[Hinke2012\]（2012）和 \[Lubos2019\]（2019）实测的端点能量得到。(b) 取 $T_{1/2}=1.17$ s 时 $^{100}$Sn 的 $B$(GT) 随其质量的变化（曲线）。水平误差棒为质量的不确定度，竖直误差棒由其导出。色带为文献 \[Gysbers2019\] 的从头计算范围。(c) 偶–偶 $N=50$ 核的单粒子强度与 $B$(GT) 之比。

数据：[Gamow-Teller energies.csv](data/Gamow-Teller%20energies.csv), [tin-100.csv](data/tin-100.csv), [hindrance at N=50.csv](data/hindrance%20at%20N%3D50.csv) · [PDF](figures/Fig%2010.pdf) · 函数 `f10()`

## 图 11: AME2026 中的衰变能：采用与舍弃

![图 11](figures/Fig%2011.png)

AME2026 中的衰变能。(a) $|N-Z|\leq4$ 的核：实测 $\beta^+$ 衰变能和电子俘获能减去由采用质量得到的能量。标记 B、C、D、F 的含义见正文。灰色区内实测能量系统性偏低。已被同一研究组取代的数值和不确定度大于 0.7 MeV 的数值未画出。(b) 文献 \[Park2019\] 和 \[Lubos2019\] 的衰变能（圆点和菱形）与 AME2026 的采用值（方块），均相对于由实测质量（左）或由本文预言质量（中、右）得到的能量。色带为左侧五个核的加权平均。(c) 奇–奇核相对于具有相同 $N-Z$ 的偶–偶近邻平均值的能量。圆点为 $N=Z$ 处实测的 $T=1$ 态；由线段连接的方块为 $N=Z+2$ 处的基态，取 $A\pm2$ 的平均；虚线为 $152/A$ MeV。(d) $^{70}$Br 的质量。虚线为半衰期允许的最大质量，此处式 (12) 的强度 $B_{\rm eff}$ 等于 2。空心符号含有估计或预言的质量。

数据：[decay energies against masses.csv](data/decay%20energies%20against%20masses.csv), [decay energies not used by AME2026.csv](data/decay%20energies%20not%20used%20by%20AME2026.csv), [trend values against pairs.csv](data/trend%20values%20against%20pairs.csv), [what depends on 100Sn.csv](data/what%20depends%20on%20100Sn.csv) · [PDF](figures/Fig%2011.pdf) · 函数 `f11()`

## 图 12: 壳模型中的 Gamow-Teller 强度

![图 12](figures/Fig%2012.png)

壳模型中的 Gamow–Teller 强度。(a) $T_z=-1$ 核的有效 $B$(GT)。圆点：由质量和半衰期得到的数值，与图 8(b) 相同。空心符号：用 KB3G（方块）、JUN45（菱形）和 GXPF1A（三角）计算的数值，阻滞因子 $q=0.744$。红线和红色方框：计算的平均值及其总不确定度（附录 A）。(b) 计算得到的 $^{100}$Sn 和 $^{98}$Cd 强度函数，未计入阻滞，以 0.3 MeV 的宽度画出，能量从强度最大的 $1^+$ 态算起。(c) 曲线为在实测半衰期下每个衰变能所对应的 $^{100}$Sn 的 $B$(GT)。竖线与竖直色带：文献 \[Hinke2012\]（2012，实线）和 \[Lubos2019\]（2019，虚线）以及本文质量（点线）给出的衰变能及其 $1\sigma$ 不确定度。水平线与色带：$^{98}$Cd 的实测强度乘以计算比值，带 $1\sigma$ 不确定度；方块标出与之对应的衰变能。

数据：[theory with uncertainties.csv](shell%20model/results/theory%20with%20uncertainties.csv), [Tz=-1 effective strength.csv](shell%20model/results/Tz%3D-1%20effective%20strength.csv), [ratio of tin-100 to cadmium-98.csv](shell%20model/results/ratio%20of%20tin-100%20to%20cadmium-98.csv), [strength functions.csv](shell%20model/results/strength%20functions.csv), [tin-100.csv](data/tin-100.csv) · [PDF](figures/Fig%2012.pdf) · [程序](shell%20model/code/3%20analyze%20and%20draw.py)

## 图 S1: 含尖点与不含尖点时的同一批核

![图 S1](figures/Fig%20S1.png)

用两种滤波器观察同一批核。每面墙为一条 $N-Z$ 不变的偶–偶核链。(a) 双重差分 $\delta V_{pn}$ 在 $N=Z$（红色）处几乎是 $N-Z=2$ 处的两倍，这一台阶就是 Wigner 尖点。(b) 在 $\alpha$ 能隙中，$N=Z$ 核链与其他核链之间没有台阶，只有 $Z$ 或 $N=28$ 和 50 的闭壳突出。从 $^{80}$Zr 到 $^{100}$Sn，(a) 中 $N=Z$ 处每个核使用一个由镜像核得到的质量。

数据：[proton-neutron double difference.csv](data/proton-neutron%20double%20difference.csv), [alpha gap map.csv](data/alpha%20gap%20map.csv) · [PDF](figures/Fig%20S1.pdf) · 函数 `s1()`

## 图 S2: 库仑斜率与 N < Z 的核

![图 S2](figures/Fig%20S2.png)

\(a\) 实测镜像核对的库仑斜率 $b(A)$ 减去平滑拟合。色带为数据的离散。竖直虚线标出 $A=40$ 和 56，最后一个质子在此进入新的壳层，斜率发生跳变。(b) $N<Z$ 核的 AME2026 质量过剩减去由镜像核得到的数值，误差棒合成了两者的不确定度。实测核（实心）在零附近分布。$A=78$ 至 92 的外推核（空心）大多低于零，即 AME2026 给出的束缚强于同位旋对称性的预期。

数据：[mirror slopes.csv](data/mirror%20slopes.csv), [proton-rich masses from mirror nuclei.csv](data/proton-rich%20masses%20from%20mirror%20nuclei.csv) · [PDF](figures/Fig%20S2.pdf) · 函数 `s2()`

## 图 S3: 质子俘获与 α 分离能

![图 S3](figures/Fig%20S3.png)

\(a\) 决定 $N=Z$ 等待点质子俘获的分离能：多一个质子的核的 $S_p$（圆）和多两个质子的核的 $S_{2p}$（菱形）。空心符号含有由镜像核得到的质量。水平线以下，被俘获的质子不受束缚。(b) $N=Z$ 核的 $\alpha$ 分离能。较小的数值（如 $^{72}$Kr 和 $^{84}$Mo）有利于 $(p,\alpha)$ 和 $(\gamma,\alpha)$ 反应。未显示的不确定度小于符号。

数据：[capture energies.csv](data/capture%20energies.csv) · [PDF](figures/Fig%20S3.pdf) · 函数 `s3()`

## 图 S4: α 能隙：模型减 AME2026，三维

![图 S4](figures/Fig%20S4.png)

六种质量模型的 $\alpha$ 能隙与 AME2026 之差（MeV），核链从 $N-Z=0$（红色）到 8（紫色）。灰线为零。超出 $\pm3$ MeV 的数值画在边界处。各分图的均方根值对应图中全部核。

数据：[alpha gap map.csv](data/alpha%20gap%20map.csv) · [PDF](figures/Fig%20S4.pdf) · 函数 `s4()`

## 图 S5: 奇-奇核能量三维图；各模型的 α 能隙

![图 S5](figures/Fig%20S5.png)

\(a\) 奇–奇核基态相对于相邻偶–偶核的能量 $P$，见式 (7)，从 $N-Z=0$（前）到 6（后）。从 $A=62$ 起，$N=Z$ 处的柱低于相邻核链，因为质子与中子形成 $T=1$ 对。(b) AME2026 和六种质量模型在 $N=Z$ 处的 $\alpha$ 能隙。竖直虚线标出 $A=28$、40、56 和 100。

数据：[pair staggering at constant N-Z.csv](data/pair%20staggering%20at%20constant%20N-Z.csv), [gaps along N=Z.csv](data/gaps%20along%20N%3DZ.csv) · [PDF](figures/Fig%20S5.pdf) · 函数 `s5()`

## 图 S6: Fermi 强度、B(GT) 下限与 N = 50 能隙

![图 S6](figures/Fig%20S6.png)

\(a\) $^{62}$Ge 和 $^{70}$Kr 相似跃迁的 Fermi 强度：已发表的数值（方块） \[Orrigo2021,Vitez2022\] 和用 AME2026 质量得到的数值（圆点）。虚线为预期值 2。空心符号含有外推质量。(b) 与质量和半衰期相容的偶–偶 $N=Z$ 核的最小 Gamow–Teller 强度；若全部强度都位于子核基态，它即为总强度。(c) 能隙 $\ME(Z,50)-2\,\ME(Z,52)+\ME(Z,54)$。虚线为对 $Z=42$–48 的拟合。Sn 处的两个符号只在 $^{100}$Sn 的质量上不同。

数据：[strengths of 62Ge and 70Kr.csv](data/strengths%20of%2062Ge%20and%2070Kr.csv), [smallest Gamow-Teller strength.csv](data/smallest%20Gamow-Teller%20strength.csv), [gap above N=50.csv](data/gap%20above%20N%3D50.csv) · [PDF](figures/Fig%20S6.pdf) · 函数 `s6()`

## 图 S7: Wigner 尖点的形状；14 种质量模型

![图 S7](figures/Fig%20S7.png)

\(a\) 偶–偶核的双重差分 $\delta V_{pn}$ 乘以 $A$ 后随 $N-Z$ 的变化。每个点为 $Z=30$–46 各核的平均值。实心圆为 AME2026 数值。由于丰质子核的质量尚未测量，$N<Z$ 的数值（空心圆）取自 $N>Z$ 数值的镜像。空心符号为质量模型。(b) 十四种质量模型，按与 $Z,N\geq8$ 全部实测质量的均方根偏差排序。各列依次为：均方根偏差（MeV）、$N=Z$ 处的平均偏差（模型减实验，MeV）、$N=Z$ 处 $\delta_\alpha$ 的均方根偏差（MeV）、Wigner 系数 $A\,W$（MeV，$A=60$–96 的平均，数据为 46）、尖点总强度相对于 AME2026 的比值（1 表示完整），以及 $^{100}$Sn 的质量过剩（MeV，本文为 $-56.6$）。颜色越深，偏离数据越远。星号标出图中画出的六种模型。

数据：[shape of the cusp.csv](data/shape%20of%20the%20cusp.csv), [all mass models.csv](data/all%20mass%20models.csv) · [PDF](figures/Fig%20S7.pdf) · 函数 `s7()`

## 图 S8: 计算的强度函数，T_z = -1

![图 S8](figures/Fig%20S8.png)

计算得到的 $T_z=-1$ 核的 Gamow–Teller 强度函数，已乘以 $q^2=0.744^2$。蓝色：KB3G；橙色：JUN45。每条线为一个 Lanczos 态，只有最低的几个态已经收敛，较高的态代表强度分布。零处的虚线为相似态。灰色区高于到相似态的衰变能，$\beta$ 衰变不能到达。

数据：[strength functions.csv](shell%20model/results/strength%20functions.csv) · [PDF](figures/Fig%20S8.pdf) · [程序](shell%20model/code/3%20analyze%20and%20draw.py)

## 图 S9: 壳模型：不确定度

![图 S9](figures/Fig%20S9.png)

壳模型计算的不确定度。(a)–(d) 用 KB3G（方块）、GXPF1A（三角）和 JUN45（菱形）在不同截断下计算的有效 $B$(GT)，其误差棒包括阻滞因子和衰变能的 $1\sigma$ 不确定度。红色：平均值和总不确定度。黑线与灰色带：由质量和半衰期得到的数值及其 $1\sigma$ 不确定度，其中包括衰变能的贡献。(d) 中六个粒子对应封闭的 $f_{7/2}$ 壳，七个粒子对应最多一个空穴。(e) 对四组表面 $\delta$ 相互作用强度计算的 $^{100}$Sn 与 $^{98}$Cd 强度之比：总强度（菱形）和 1.5 MeV 以内的主要部分（圆）。红线与红色带：正文采用的平均值和不确定度。虚线：满壳。

数据：[theory with uncertainties.csv](shell%20model/results/theory%20with%20uncertainties.csv), [Tz=-1 effective strength.csv](shell%20model/results/Tz%3D-1%20effective%20strength.csv), [N=50 strengths.csv](shell%20model/results/N%3D50%20strengths.csv) · [PDF](figures/Fig%20S9.pdf) · [程序](shell%20model/code/3%20analyze%20and%20draw.py)
