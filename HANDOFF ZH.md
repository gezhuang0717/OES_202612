# 交接说明：目前进展与如何继续

[English](HANDOFF.md) · **中文** · [首页](README%20ZH.md) · [给 AI 助手的规则与命令](AGENTS.md)

状态：2026 年 12 月 24 日 22:50（赫尔辛基时间）。分支：[claude/revision-2026-12-22](https://github.com/gezhuang0717/OES_202612/tree/claude/revision-2026-12-22)。`main` 没有改动。

## 各部分的状态

| 部分 | 状态 | 打开 |
|---|---|---|
| 质量滤波器论文（arXiv:2612.31895）修订版 | 已完成，等待作者决定 | [中文 PDF](Revision%202026-12-22/manuscript/ZH/OES_ZH.pdf) · [英文 PDF](Revision%202026-12-22/manuscript/EN/OES_EN.pdf) · [相对 arXiv 版的修改](Revision%202026-12-22/manuscript/Changes%20since%20arXiv%20version%20EN.pdf) · [首页](Revision%202026-12-22/README%20ZH.md) |
| 质量滤波器手册与逐步指南 | 已完成 | [手册](Revision%202026-12-22/Book%20of%20mass%20filters/Book%20of%20mass%20filters%20ZH.pdf) · [指南](Revision%202026-12-22/Book%20of%20mass%20filters/Step%20by%20step%20ZH.pdf) |
| N = Z 论文 | 完整初稿：11 + 6 幅图，11 节，54 篇参考文献 | [中文 PDF](N%20equals%20Z%20paper/manuscript/ZH/NZ_ZH.pdf) · [英文 PDF](N%20equals%20Z%20paper/manuscript/EN/NZ_EN.pdf) · [图集](N%20equals%20Z%20paper/Figure%20atlas%20ZH.md) · [首页](N%20equals%20Z%20paper/README%20ZH.md) |
| 网站：18 个新的三维示例 | 已写好说明，尚未开始 | [说明](Revision%202026-12-22/Website%20brief.md) |

## N = Z 论文的主要结果

| 结果 | 章节 | 数据表 |
|---|---|---|
| 不含 Wigner 尖点的 α 能隙：⁵⁶Ni 5.31，¹⁰⁰Sn 9.1 ± 0.3，⁸⁰Zr 0.32 ± 0.02 MeV | III | [CSV](N%20equals%20Z%20paper/data/gaps%20along%20N%3DZ.csv) |
| 五个核的双闭壳等于两部分之和，偏差在 0.35 MeV 以内 | III | [CSV](N%20equals%20Z%20paper/data/additivity.csv) |
| Wigner 系数直到 ⁹⁶Cd 都为 47/A MeV | IV | [CSV](N%20equals%20Z%20paper/data/Wigner%20coefficient.csv) |
| ⁸⁶Tc、⁹⁰Rh、⁹⁴Ag、⁹⁸In 比 AME2026 多束缚 0.6–1.4 MeV | VI | [CSV](N%20equals%20Z%20paper/data/odd-odd%20N%3DZ%20masses.csv) |
| 对这些质量而言，⁸⁶Tc 和 ⁹⁸In 的半衰期过长，原因不明 | VII | [CSV](N%20equals%20Z%20paper/data/masses%20from%20half-lives.csv) |
| ¹⁰⁰Sn：−56.54 ± 0.11 MeV，B(GT) = 4.6 ± 0.6 | VIII | [CSV](N%20equals%20Z%20paper/data/tin-100.csv) |
| 被舍弃的 ⁹⁰Rh、⁹⁴Ag、⁹⁸In 衰变能与同位旋对称性一致 | IX | [CSV](N%20equals%20Z%20paper/data/decay%20energies%20not%20used%20by%20AME2026.csv) |

## 需要作者决定的事项

1. N = Z 论文：范围是否合适，是否增加合作作者？目前只有一位作者。
2. 质量滤波器论文：AI 使用声明（由作者添加），摘要和目录的长度。
3. N = Z 论文能否使用未发表的材料？目前完全没有使用。
4. 合并到 `main`：只在作者同意后进行。

## 可以开始的下一步

**A. 在 N = Z 论文中加入更多质量模型**（12 月 24 日提出，随后被作者暂停；开始前请先询问）
- 网站的公开仓库中有 14 个模型：[static/data/massmodels](https://github.com/gezhuang0717/gezhuang0717.github.io/tree/main/static/data/massmodels)，包括 FRDM（两个版本）、HFB-14、17、21、24、25、26、27、HFB-D1M、BSkG3、KTUY05、WS4、WS4+RBF。每行为 Z、N、质量过剩（keV）、β₂。来源见 [SOURCES.md](https://github.com/gezhuang0717/gezhuang0717.github.io/blob/main/tools/data/massmodels/SOURCES.md)。
- 论文现用四个模型，取自 [model_masses.csv](Revision%202026-12-22/inputs/model_masses.csv)。可在该表中增加列，或在 `masses.py` 中读取 JSON 文件，再扩充程序 2 的字典 `MOD`，比较 α 能隙、Wigner 系数、Ξ 和 ¹⁰⁰Sn 的质量。在补充材料中列表比在一个分图里画 14 条线更清楚。

**B. 壳模型计算**（12 月 24 日提出，随后被作者暂停；开始前请先询问）
- [KSHELL](https://doi.org/10.1016/j.cpc.2019.06.011) 是开源程序（GPLv3）：[github.com/GaffaSnobb/kshell](https://github.com/GaffaSnobb/kshell)，自带 usda、usdb、kb3g、gxpf1a、jun45、jj44pna、sn100pn 等相互作用，需要 gfortran 和 LAPACK。目前只下载，没有编译，也没有任何结果。
- 问题一：分别在有和没有 T = 0 对关联时计算 N ≈ Z 核的结合能，再代入论文的滤波器。T = 0 项是否在 ⁵⁸Cu 和 ⁷⁸Y 处消失？
- 问题二：从 ⁶²Ge 到 ⁷⁴Sr 的低能 B(GT) 是否增大到四倍？
- 先从笔记本电脑即可计算的 sd 壳和 pf 壳开始，并与已发表的能量比较。⁸⁰Zr 附近的核需要截断或计算集群。

**C. 质量滤波器论文的小问题**
- 在正文中加一句话引到图 S33 和 S34。
- 有十篇参考文献的原文段落尚未读过：[列表](Literature/evidence/full_text/outstanding.csv)。
- 程序只在 Linux 上运行过，尚需在 Windows 和 macOS 上测试。

**D. 更多物理**：17 个想法，各附已知数值和下一步，[中文](N%20equals%20Z%20paper/Further%20ideas%20ZH.md) · [English](N%20equals%20Z%20paper/Further%20ideas%20EN.md)。

## 用 AI 继续

让它能够访问本仓库，然后发送：

> 请先阅读分支 claude/revision-2026-12-22 上的 AGENTS.md 和 HANDOFF.md，然后执行第……步。只在该分支上工作；每完成一步，运行检查、更新两个交接文件并推送，再把链接发给我。

## 自己动手继续

| 我想 | 这样做 |
|---|---|
| 阅读 N = Z 论文 | [PDF](N%20equals%20Z%20paper/manuscript/ZH/NZ_ZH.pdf) |
| 修改图或句子 | [手册第 5、6 节](N%20equals%20Z%20paper/Manual%20ZH.md) |
| 自己计算一个滤波器 | [手册第 3 节](N%20equals%20Z%20paper/Manual%20ZH.md) |
| 全部重做一遍 | `sh "N equals Z paper/code/run all.sh"` |
| 投稿 | [N = Z 论文 ZIP](N%20equals%20Z%20paper/manuscript/EN/NZ_EN_submission.zip) · [质量滤波器论文 ZIP](Revision%202026-12-22/manuscript/OES_EN_submission.zip) |

## 工作记录

最新的在最前面，时间为赫尔辛基时间。

| 日期 | 完成的工作 | 提交 |
|---|---|---|
| 12 月 24 日 22:50 | AGENTS.md、中英文交接说明、首页链接 | 本次提交 |
| 12 月 24 日 22:42 | N = Z 论文：AME2026 采用或舍弃的衰变能、不使用衰变数据的结果（第 IX 节、图 11、表 II）；133 项检查 | 9cecb12 |
| 12 月 24 日 18:42 | N = Z 论文：β 衰变、Gamow–Teller 强度、⁹⁴Ag、¹⁰⁰Sn；预言值改用空心符号 | 4258397 |
| 12 月 24 日 14:47 | N = Z 论文：第一版，含图、数据、程序和手册 | 8261634 |
| 12 月 24 日 12:38 | 质量滤波器论文：摘要同时给出两个离散度比值 | 4d1b2ed |
| 12 月 24 日 03:51 | 标出相对 arXiv 版的修改 | 81d1da9 |
| 12 月 23 日 | 整个核素图的图 S27–S35、物理解释、误差棒、参考线、手册扩充 | [修改说明](Revision%202026-12-22/What%20changed.md) |
| 12 月 22 日 | 修订质量滤波器论文、三维示例、已发表实例、四个模型、手册 | [修改说明](Revision%202026-12-22/What%20changed.md) |
| 更早 | 12 月 17–20 日的版本 | [旧版本](Older%20versions.md) |
