# 沿 N = Z 的原子核质量

[English](README.md) · **中文**

这是一篇关于 N ≈ Z 原子核的独立论文，讨论额外结合能中有多少来自 Wigner 能，多少来自质子–中子对，多少来自双幻性。论文还用半衰期检验质量，并提取 Fermi 和 Gamow–Teller 强度。所有数值都取自 AME2026 的实测质量，⁸⁰Zr 只用 AME2026 的数值。

## 先看这些

| 文档 | 中文 | English |
|---|---|---|
| 论文，1.2 ± 0.3 | [PDF](manuscript/ZH/NZ_ZH.pdf) · [TeX](manuscript/ZH/NZ_ZH.tex) · [ZIP](manuscript/ZH/NZ_ZH_submission.zip) | [PDF](manuscript/EN/NZ_EN.pdf) · [TeX](manuscript/EN/NZ_EN.tex) · [ZIP](manuscript/EN/NZ_EN_submission.zip) |
| 论文，1.2(3) | [PDF](manuscript/ZH/NZ_ZH_parentheses.pdf) · [TeX](manuscript/ZH/NZ_ZH_parentheses.tex) · [ZIP](manuscript/ZH/NZ_ZH_parentheses_submission.zip) | [PDF](manuscript/EN/NZ_EN_parentheses.pdf) · [TeX](manuscript/EN/NZ_EN_parentheses.tex) · [ZIP](manuscript/EN/NZ_EN_parentheses_submission.zip) |
| 全部 21 幅图及图注、数据和程序 | [图集](Figure%20atlas%20ZH.md) | [Figure atlas](Figure%20atlas%20EN.md) |
| 如何重复和修改全部内容 | [手册](Manual%20ZH.md) | [Manual](Manual%20EN.md) |
| 用 KSHELL 做壳模型计算：安装、运行、使用 | [手册](shell%20model/Manual%20ZH.md) · [首页](shell%20model/README%20ZH.md) | [Manual](shell%20model/Manual%20EN.md) · [front page](shell%20model/README.md) |
| 检索和阅读了哪些论文 | [文献](Literature%20ZH.md) | [Literature](Literature%20EN.md) |
| N = Z 附近的更多物理 | [更多想法](Further%20ideas%20ZH.md) | [Further ideas](Further%20ideas%20EN.md) |
| 状态、下一步、供继续工作的人和 AI 使用的规则 | [交接说明](../HANDOFF%20ZH.md) · [AI 规则](../AGENTS.md) | [Handoff](../HANDOFF.md) |
| 每个文件的说明与链接 | [文件清单](File%20list.csv) | 同一文件 |

## 主要结果

| 结果 | 数值 | 依据 |
|---|---|---|
| N = Z 处不含 Wigner 尖点的 α 能隙 | ⁵⁶Ni 5.31 MeV，¹⁰⁰Sn 9.1 ± 0.3 MeV，⁸⁰Zr 仅 0.32 ± 0.02 MeV | 实测质量 |
| 双闭壳是否等于质子部分与中子部分之和 | ¹⁶O、²⁸Si、⁴⁸Ca、⁵⁶Ni、²⁰⁸Pb 与旁侧两条脊之和在 0.35 MeV 以内相等，即比平滑液滴模型多 1.1 ± 0.3 MeV；⁴⁰Ca 和 ³⁴Si 不成立 | 实测质量 |
| 同位旋阶梯 T = 0、1、2 | A = 60–96 的比值为 3.09（T(T+1) 为 3）；奇质量核为 2.58 ± 0.16（T(T+1) 为 2.67） | T = 2 态到 A = 60 均已实测 |
| Wigner 系数 | 直到 ⁹⁶Cd 都是 47/A MeV | A = 76 以上每个核用一个镜像质量 |
| Wigner 尖点的形状 | 数据中只限于 N = Z；HFB-27 和 BSkG4 含有全部强度，但分散到相邻的核上；比较六种模型，均为各系列现有的最新表格 | [表格](data/all%20mass%20models.csv) |
| T = 1 质子–中子对 | 能量 152/A MeV，核子对未被拆散 | 实测质量 |
| T = 0 凝聚 | 直到 A = 94 没有迹象（⁹⁴Ag 的 7⁺ 态：d/W = 0.61 ± 0.09） | 实测质量 |
| ⁸⁶Tc、⁹⁰Rh、⁹⁴Ag、⁹⁸In 的预言质量 | 比 AME2026 外推值多束缚 0.6–1.4 MeV | 预言，两种方法（⁹⁸In 为一种） |
| 超允许衰变 | ⁷⁸Y 和 ⁸²Nb 用实测质量得到强度 2.02 ± 0.20 和 1.75 ± 0.20（预期为 2）；⁹⁰Rh 和 ⁹⁴Ag 与预言质量一致 | 精度受半衰期限制 |
| ⁸⁶Tc 和 ⁹⁸In | 对预言质量而言半衰期过长；⁹⁸In 折合质量差 0.68 MeV | 尚未解决的矛盾 |
| T_z = −1 的低能 Gamow–Teller 强度 | ⁶²Ge 为 0.25 ± 0.03，⁷⁴Sr 为 1.03 ± 0.24 | 3.2 倍标准差，主要依据 ⁷⁴Sr 的半衰期 |
| ¹⁰⁰Sn，与其他双闭壳核比较 | −56.71 ± 0.26 MeV（三种估计） | 假定 ¹⁰⁰Sn 与 ⁵⁶Ni 行为相同 |
| ¹⁰⁰Sn，21 个邻近核的 Gamow–Teller 能量 | −56.55 ± 0.13 MeV；二者平均为 −56.58 ± 0.11 MeV，B(GT) = 4.8 ± 0.7 | 与 AME2026（−57.15 ± 0.24 MeV）相差 2.2 倍标准差；N = 50 能隙支持 AME2026 |
| AME2026 中的 β 衰变能 | A = 76–90：38 个数值中 18 个偏低，没有偏高的，中位数 −0.38 MeV；AME2026 均未采用 | 用实测质量检验 |
| 被舍弃的 ⁹⁰Rh、⁹⁴Ag、⁹⁸In 衰变能 | 与同位旋对称性一致（相差 0.9、1.2 和 0.3 倍标准差）；改用的数值把它们当作普通奇–奇核 | 实测误差 0.4–1.3 MeV |
| ⁷⁰Br | 两个质量关系支持舍弃 2009 年的彭宁阱质量（相差 5 倍标准差） | 需要新的测量 |
| 完全不用衰变能 | 只有 δα(⁹⁶Cd) 和 ¹⁰⁰Sn 处的三个数值改变 | [表格](data/what%20depends%20on%20100Sn.csv) |
| ¹²⁶Pd | 在 ¹³²Sn 处作同一检验时唯一缺少的质量 | 建议测量 |

在所有图中，实心符号为实测值；空心符号含有预言、外推或由镜像核得到的质量，或表示模型。

## 局限

- 双闭壳的规则是经验规律，只依据五个核，⁴⁰Ca 和 ³⁴Si 不遵循该规则。
- ⁸⁶Tc（37 ms）和 ⁹⁸In（23 ms）的计算半衰期短于实测值（55 和 30 ms），原因不明。
- ⁷⁰Br 的实测质量被 AME2026 舍弃，改用估计值；⁷⁰Kr 的强度依赖于它。
- 对 ¹⁰⁰Sn，假定全部强度由单个 1⁺ 态携带。
- A = 79 以上 N < Z 核的质量是由镜像核得到的预言，每单位 N − Z 的不确定度约为 0.1 MeV。
- 论文中没有写入人工智能使用声明，留给作者自己添加。

## 文件夹

| 文件夹 | 内容 |
|---|---|
| [manuscript](manuscript) | 完成的中英文论文 |
| [text](text) | 源文字；数值以占位符表示，由程序 3 填入 |
| [figures](figures) | 21 幅图，PDF 和 PNG |
| [data](data) | 每个量一个表，第一行为列名 |
| [inputs](inputs) | [六种质量模型](inputs/mass%20models.csv)及其[来源](inputs/mass%20models%20sources.csv)；N = Z 附近的 184 个 β⁺ 衰变能和电子俘获能及其标记，取自 AME2026 第一部分的表 I |
| [results](results) | [numbers.json](results/numbers.json)、[numbers beta.json](results/numbers%20beta.json) 和 [numbers decay.json](results/numbers%20decay.json)：文中引用的全部数值；[check.txt](results/check.txt)：独立检查的结果 |
| [shell model](shell%20model/README%20ZH.md) | 用 KSHELL 计算 Gamow–Teller 强度：脚本、输入、结果、[手册](shell%20model/Manual%20ZH.md) |
| [code](code) | 程序 1、1b、1c 和 2 到 6，由 [run all.sh](code/run%20all.sh) 依次运行 |

关于全部质量滤波器的配套论文在 [Revision 2026-12-22](../Revision%202026-12-22/README%20ZH.md)。
