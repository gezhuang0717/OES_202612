# 交接说明：目前进展与如何继续

[English](HANDOFF.md) · **中文** · [首页](README%20ZH.md) · [给 AI 助手的规则与命令](AGENTS.md)

状态：2026 年 12 月 26 日（赫尔辛基时间）。全部内容都在 `main` 上（作者 12 月 25 日的规定：始终推送到 `main`，不同版本放在子文件夹中，不使用其他分支）。

## 各部分的状态

| 部分 | 状态 | 打开 |
|---|---|---|
| [OES 与 N ≈ Z 论文对照 v1.1](review/20261226_0717_EET_v1_1_OES_NZ_TeX_diffs/README_ZH.md) | 审阅对照，正文原稿保留。S9 排版修复单列。 | [arXiv v1 → 26 Dec](review/20261226_0717_EET_v1_1_OES_NZ_TeX_diffs/OES/EN/OES_arxiv_EN.pdf) · [OES ZIP](review/20261226_0717_EET_v1_1_OES_NZ_TeX_diffs/OES_TeX_v1_1.zip) · [N ≈ Z ZIP](review/20261226_0717_EET_v1_1_OES_NZ_TeX_diffs/NZ_TeX_v1_1.zip) · [待定事项](review/20261226_0717_EET_v1_1_OES_NZ_TeX_diffs/Decisions_ZH.md) |
| [HFB 来源及两篇论文审阅 v1.0](review/20261226_0556_EET_v1_0_HFB_OES_NZ/README_ZH.md) | 待作者审阅，原稿保留，网站未部署 | [OES](review/20261226_0556_EET_v1_0_HFB_OES_NZ/papers/OES/OES_review_ZH.md) · [N ≈ Z](review/20261226_0556_EET_v1_0_HFB_OES_NZ/papers/NZ/NZ_review_ZH.md) · [补丁](review/20261226_0556_EET_v1_0_HFB_OES_NZ/corrections/website.patch) · [读回核验](review/20261226_0556_EET_v1_0_HFB_OES_NZ/verification/README.md) |
| 质量滤波器论文（arXiv:2612.31895）修订版 | 已完成，等待作者决定 | [中文 PDF](Revision%202026-12-22/manuscript/ZH/OES_ZH.pdf) · [英文 PDF](Revision%202026-12-22/manuscript/EN/OES_EN.pdf) · [相对 arXiv 版的修改](Revision%202026-12-22/manuscript/Changes%20since%20arXiv%20version%20EN.pdf) · [首页](Revision%202026-12-22/README%20ZH.md) |
| 质量滤波器手册与逐步指南 | 已完成 | [手册](Revision%202026-12-22/Book%20of%20mass%20filters/Book%20of%20mass%20filters%20ZH.pdf) · [指南](Revision%202026-12-22/Book%20of%20mass%20filters/Step%20by%20step%20ZH.pdf) |
| N = Z 论文 | 完整初稿：12 + 9 幅图，12 节，68 篇参考文献；[壳模型部分](N%20equals%20Z%20paper/shell%20model/README%20ZH.md) | [中文 PDF](N%20equals%20Z%20paper/manuscript/ZH/NZ_ZH.pdf) · [英文 PDF](N%20equals%20Z%20paper/manuscript/EN/NZ_EN.pdf) · [图集](N%20equals%20Z%20paper/Figure%20atlas%20ZH.md) · [首页](N%20equals%20Z%20paper/README%20ZH.md) |
| 网站：18 个新的三维示例 | 已写好说明，尚未开始 | [说明](Revision%202026-12-22/Website%20brief.md) |

## N = Z 论文的主要结果

| 结果 | 章节 | 数据表 |
|---|---|---|
| 不含 Wigner 尖点的 α 能隙：⁵⁶Ni 5.31，¹⁰⁰Sn 9.1 ± 0.3，⁸⁰Zr 0.32 ± 0.02 MeV | III | [CSV](N%20equals%20Z%20paper/data/gaps%20along%20N%3DZ.csv) |
| 五个核的双闭壳等于旁侧两条脊之和，偏差在 0.35 MeV 以内，比液滴模型多 1.1 ± 0.3 MeV | III | [CSV](N%20equals%20Z%20paper/data/additivity.csv) |
| Wigner 系数直到 ⁹⁶Cd 都为 47/A MeV | IV | [CSV](N%20equals%20Z%20paper/data/Wigner%20coefficient.csv) |
| Wigner 尖点只限于 N = Z，HFB-27 和 BSkG4 使其弥散；比较六种模型 | IV | [CSV](N%20equals%20Z%20paper/data/all%20mass%20models.csv) |
| ⁸⁶Tc、⁹⁰Rh、⁹⁴Ag、⁹⁸In 比 AME2026 多束缚 0.6–1.4 MeV | VI | [CSV](N%20equals%20Z%20paper/data/odd-odd%20N%3DZ%20masses.csv) |
| 对这些质量而言，⁸⁶Tc 和 ⁹⁸In 的半衰期过长，原因不明 | VII | [CSV](N%20equals%20Z%20paper/data/masses%20from%20half-lives.csv) |
| ¹⁰⁰Sn：−56.58 ± 0.11 MeV，B(GT) = 4.8 ± 0.7 | VIII | [CSV](N%20equals%20Z%20paper/data/tin-100.csv) |
| 被舍弃的 ⁹⁰Rh、⁹⁴Ag、⁹⁸In 衰变能与同位旋对称性一致 | IX | [CSV](N%20equals%20Z%20paper/data/decay%20energies%20not%20used%20by%20AME2026.csv) |
| 壳模型：⁴⁶Cr、⁵⁰Fe、⁵⁴Ni 的强度相差不超过 16% 和 2σ，理论值带不确定度；⁶²Ge 的小强度主要来自 ⁵⁶Ni 的激发；¹⁰⁰Sn 的 B(GT) = 3.9 ± 0.4 | X | [CSV](N%20equals%20Z%20paper/shell%20model/results/Tz%3D-1%20effective%20strength.csv) |

## 需要作者决定的事项

1. N = Z 论文：范围是否合适，是否增加合作作者？目前只有一位作者。
2. 质量滤波器论文：AI 使用声明（由作者添加），摘要和目录的长度。
3. 仓库现在是公开的，是否应当如此？其中还有工作笔记、审读报告和一份文件清单。
4. 每完成一步就推送到 `main`。

## 可以开始的下一步

**A. BSkG5。** BSkG 系列最新的质量模型已发表（Phys. Lett. B 879, 140590，https://doi.org/10.1016/j.physletb.2026.140590 ），但这里无法取得数据表。拿到论文补充材料中的表后：在 [mass models.csv](N%20equals%20Z%20paper/inputs/mass%20models.csv) 中加一列，并在 `masses.py` 的 `MODEL` 和程序 2 的 `MOD` 中取代 BSkG4。

**B. 壳模型，更大的空间。** 已有[第一批结果](N%20equals%20Z%20paper/shell%20model/README%20ZH.md)。下一步：对 ⁶²Ge 允许 f7/2 中有两个空穴（GXPF1A，`62Ge t8 gx`），对 ⁶⁶Se 允许一个，然后再加入 g9/2（需要计算集群）；对 ¹⁰⁰Sn，用 NuHamil 和 imsrg++ 得到现实相互作用。尚未做：分别在有和没有 T = 0 对关联时计算结合能，再代入论文的滤波器（T = 0 项是否在 ⁵⁸Cu 和 ⁷⁸Y 处消失？）。

**E. 网站数据。** [12 月 26 日核查 v1.0](review/20261226_0556_EET_v1_0_HFB_OES_NZ/source/Provenance_ZH.md) 复现了 2,588/2,592 个已评价非外推核素在 15 keV 内与 HFB-24 吻合。旧表按 5 keV 容差逐项比较，Z = 8–109 的 8,281 项与 HFB-24 吻合，Z = 110–124 的 1,704 项与 RIPL-4 HFB-27 吻合。不可将整张旧表改名。已恢复 8,388 个有效 HFB-17 质量，²⁵⁵Db 保持空缺。两篇论文现用 HFB-27 均通过逐项核对。待作者决定是否采纳网站补丁及两篇论文的更正，重算使用旧表的历史导出。网站未改动。

**C. 质量滤波器论文的小问题**
- 在正文中加一句话引到图 S33 和 S34。
- 有十篇参考文献的原文段落尚未读过：[列表](Literature/evidence/full_text/outstanding.csv)。
- 程序只在 Linux 上运行过，尚需在 Windows 和 macOS 上测试。

**D. 更多物理**：17 个想法，各附已知数值和下一步，[中文](N%20equals%20Z%20paper/Further%20ideas%20ZH.md) · [English](N%20equals%20Z%20paper/Further%20ideas%20EN.md)。

## 用 AI 继续

让它能够访问本仓库，然后发送：

> 请先阅读 `main` 上的 AGENTS.md 和 HANDOFF.md，然后执行第……步。推送到 `main`；每完成一步，运行检查、更新两个交接文件并推送，再把链接发给我。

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
| 2026-12-26 07:17 EET | 论文对照 v1.1。7 份标记稿，12 对双向源文件核验。S9 修复未并入 v1.0。 | [OES 与 N ≈ Z 论文对照 v1.1](review/20261226_0717_EET_v1_1_OES_NZ_TeX_diffs/README_ZH.md) |
| 12 月 26 日 05:56 EET | HFB 与论文审阅 v1.0 开始归档。三个补丁均可逆，保留两篇原稿。待复核 N ≈ Z 比值 2.96–3.19、α 衰变关联误差和 OES 图 S33 的实验筛选条件。 | [版本记录](review/20261226_0556_EET_v1_0_HFB_OES_NZ/RELEASE.md) |
| 12 月 25 日 | N = Z 论文：核对所列的 16 条建议，更换符号，采用六个系列的最新质量模型并比较 14 种模型，使用实测 T = 2 态，对 ¹⁰⁰Sn 作三种估计，列出质量的来源，用 KSHELL 作壳模型计算并编写手册。两篇论文：三维图改为从后向前绘制 | main |
| 12 月 25 日（稍后） | 带不确定度的壳模型：每个核都用第二种相互作用（GXPF1A）计算，空间更大，⁶²Ge 允许 f7/2 中有一个空穴，¹⁰⁰Sn 图中加入 Q_EC 误差带；重画图 12 和 S9；标注改为“this work”；166 项检查，0 个问题 | main |
| 12 月 25 日（晚） | 首页：全部版本一览表，最新在前，附 PDF、文件清单和图集（中英文） | main |
| 12 月 25 日（晚） | 质量模型：每个系列只用现有的最新表格（WS4、FRDM-2012、BSkG4、HFB-27、HFB-D1M、KTUY05）；八个旧版本移到单独的输入文件，不再使用。待办：HFB-31/32 和 BSkG5 的表格 | main |
| 12 月 25 日（晚） | 壳模型“从零开始”：五步表、图–程序–数据对照表、全部 40 次计算一览（附输入和输出链接，脚本 4）、首页链接。全新下载测试通过：安装 33 秒，⁴²Ti 和 ⁴⁶Cr 完全重现，全部表格一致 | main |
| 12 月 24 日 22:50 | AGENTS.md、中英文交接说明、首页链接 | 8f2db3a |
| 12 月 24 日 22:42 | N = Z 论文：AME2026 采用或舍弃的衰变能、不使用衰变数据的结果（第 IX 节、图 11、表 II）；133 项检查 | 9cecb12 |
| 12 月 24 日 18:42 | N = Z 论文：β 衰变、Gamow–Teller 强度、⁹⁴Ag、¹⁰⁰Sn；预言值改用空心符号 | 4258397 |
| 12 月 24 日 14:47 | N = Z 论文：第一版，含图、数据、程序和手册 | 8261634 |
| 12 月 24 日 12:38 | 质量滤波器论文：摘要同时给出两个离散度比值 | 4d1b2ed |
| 12 月 24 日 03:51 | 标出相对 arXiv 版的修改 | 81d1da9 |
| 12 月 23 日 | 整个核素图的图 S27–S35、物理解释、误差棒、参考线、手册扩充 | [修改说明](Revision%202026-12-22/What%20changed.md) |
| 12 月 22 日 | 修订质量滤波器论文、三维示例、已发表实例、四个模型、手册 | [修改说明](Revision%202026-12-22/What%20changed.md) |
| 更早 | 12 月 17–20 日的版本 | [旧版本](Older%20versions.md) |
