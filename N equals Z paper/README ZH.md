# 沿 N = Z 的原子核质量

[English](README.md) · **中文**

这是一篇关于 N ≈ Z 原子核的独立论文，讨论额外结合能中有多少来自 Wigner 能，多少来自质子–中子对，多少来自双幻性。所有数值都取自 AME2026 的实测质量，⁸⁰Zr 只用 AME2026 的数值。

## 先看这些

| 文档 | 中文 | English |
|---|---|---|
| 论文，1.2 ± 0.3 | [PDF](manuscript/ZH/NZ_ZH.pdf) · [TeX](manuscript/ZH/NZ_ZH.tex) · [ZIP](manuscript/ZH/NZ_ZH_submission.zip) | [PDF](manuscript/EN/NZ_EN.pdf) · [TeX](manuscript/EN/NZ_EN.tex) · [ZIP](manuscript/EN/NZ_EN_submission.zip) |
| 论文，1.2(3) | [PDF](manuscript/ZH/NZ_ZH_parentheses.pdf) · [TeX](manuscript/ZH/NZ_ZH_parentheses.tex) · [ZIP](manuscript/ZH/NZ_ZH_parentheses_submission.zip) | [PDF](manuscript/EN/NZ_EN_parentheses.pdf) · [TeX](manuscript/EN/NZ_EN_parentheses.tex) · [ZIP](manuscript/EN/NZ_EN_parentheses_submission.zip) |
| 全部 13 幅图及图注、数据和程序 | [图集](Figure%20atlas%20ZH.md) | [Figure atlas](Figure%20atlas%20EN.md) |
| 如何重复和修改全部内容 | [手册](Manual%20ZH.md) | [Manual](Manual%20EN.md) |
| N = Z 附近的更多物理 | [更多想法](Further%20ideas%20ZH.md) | [Further ideas](Further%20ideas%20EN.md) |
| 每个文件的说明与链接 | [文件清单](File%20list.csv) | 同一文件 |

## 主要结果

| 结果 | 数值 | 依据 |
|---|---|---|
| N = Z 处不含 Wigner 尖点的 α 能隙 | ⁵⁶Ni 5.31 MeV，¹⁰⁰Sn 9.1 ± 0.3 MeV，⁸⁰Zr 仅 0.32 ± 0.02 MeV | 实测质量 |
| 双闭壳是否等于质子部分与中子部分之和 | ¹⁶O、²⁸Si、⁴⁸Ca、⁵⁶Ni、²⁰⁸Pb 在 0.35 MeV 以内成立；⁴⁰Ca 和 ³⁴Si 不成立 | 实测质量 |
| Wigner 系数 | 直到 ⁹⁶Cd 都是 47/A MeV；HFB-27 和 BSkG4 不到一半 | A = 76 以上每个核用一个镜像质量 |
| T = 1 质子–中子对 | 能量 152/A MeV，核子对未被拆散 | 实测质量 |
| T = 0 凝聚 | 直到 A = 82 没有迹象 | 实测质量 |
| ⁸⁶Tc、⁹⁰Rh、⁹⁴Ag、⁹⁸In 的预言质量 | 比 AME2026 外推值多束缚 0.6–1.4 MeV | 预言，两种方法（⁹⁸In 为一种） |
| ¹⁰⁰Sn | 若其闭壳可以相加，则约为 −56.5 MeV | 初步迹象，1.9 倍标准差 |
| ¹²⁶Pd | 在 ¹³²Sn 处作同一检验时唯一缺少的质量 | 建议测量 |

## 局限

- 双闭壳的相加规则只依据五个核，⁴⁰Ca 和 ³⁴Si 不遵循该规则。
- ⁸⁶Tc 和 ⁹⁸In 的计算半衰期仍短于实测值。
- A = 79 以上 N < Z 核的质量是由镜像核得到的预言，每单位 N − Z 的不确定度约为 0.1 MeV。
- 论文中没有写入人工智能使用声明，留给作者自己添加。

## 文件夹

| 文件夹 | 内容 |
|---|---|
| [manuscript](manuscript) | 完成的中英文论文 |
| [text](text) | 源文字；数值以占位符表示，由程序 3 填入 |
| [figures](figures) | 13 幅图，PDF 和 PNG |
| [data](data) | 每个量一个表，第一行为列名 |
| [results](results) | [numbers.json](results/numbers.json)：文中引用的全部数值；[check.txt](results/check.txt)：独立检查的结果 |
| [code](code) | 程序 1 到 6，由 [run all.sh](code/run%20all.sh) 依次运行 |

关于全部质量滤波器的配套论文在 [Revision 2026-12-22](../Revision%202026-12-22/README%20ZH.md)。
