# OES 与 N ≈ Z 论文对照 v1.1

**2026 年 12 月 26 日，赫尔辛基 07:17:59 EET / 05:17:59 UTC** · [English](README.md) · [待作者决定](Decisions_ZH.md) · [文件清单](File_list.csv)

要看本轮修改，请选择 12 月 25 日快照。更早的基准包含作者此前的改动。**红色为删除，蓝色为新增。** 本版对照的是[审阅稿 v1.0](https://github.com/gezhuang0717/OES_202612/tree/b568879d0c32c50bedf63aaca45ecee1b07009e0/review/20261226_0556_EET_v1_0_HFB_OES_NZ)。原稿、模板和审阅稿均已保留。图 S9 的修正样张单列，待作者决定。

| 论文与基准 | 标记稿 PDF | 标记稿 TeX | 原文、新文及理由 |
|---|---|---|---|
| OES 12 月 25 日快照，扉页日期 22 日 | [76 页](OES/ZH/OES_preedit_ZH.pdf) | [TeX](OES/ZH/OES_preedit_ZH.tex) | [17 处逐行对照](comparison/OES_changes_ZH.md) |
| OES 英文 arXiv v1 | [88 页](OES/EN/OES_arxiv_EN.pdf) | [TeX](OES/EN/OES_arxiv_EN.tex) | [英文完整差异](comparison/OES_arXiv_v1_to_OES_review_26Dec_EN.diff) |
| N ≈ Z 12 月 25 日第二稿 | [25 页](NZ/NZ_ZH_vs_20261225.pdf) | [TeX](NZ/NZ_ZH_vs_20261225.tex) | [替换 23 行，新增 2 行](comparison/NZ_changes_ZH.md) |
| N ≈ Z 12 月 24 日第一稿 | [36 页](NZ/NZ_ZH_vs_20261224.pdf) | [TeX](NZ/NZ_ZH_vs_20261224.tex) | [完整差异](comparison/NZ_draft1_24Dec_to_NZ_review_26Dec_ZH.diff) |

[OES 源码包](OES_TeX_v1_1.zip) · [N ≈ Z 源码包](NZ_TeX_v1_1.zip) · [12 月 20 日中文配套稿至审阅稿](comparison/OES_companion_20Dec_to_OES_review_26Dec_ZH.diff) · [全部差异](comparison/README.md) · [中英文 84 项记录](comparison/changes.csv) · [原文快照](sources/README.md)

## 区分此前改动和本轮修订

**截至 12 月 25 日的改动。** 从 arXiv 直接下载的 v1 英文 TeX 与仓库存档逐字节相同，共 177,059 字节。[OES](comparison/OES_arXiv_v1_to_OES_preedit_25Dec_EN.diff) 的 140、128、164 keV 保持不变，同时区间从 [79,197]、[84,173]、[86,238] 变为配对 Student 区间 [55,226]、[69,187]、[54,273]。1,480 对的 1.40 [1.23,1.60] 已在审阅前加入。1,525 对的结果仍为 1.32，v1 上限为 1.61，后稿 S2 为 1.60。增加低谷与奇奇双差公式，光滑结合参考移至 S3。[图件](OES/OES_figure_history.pdf) 从 14 张增至 48 张。旧图在 144 dpi 下都存在渲染差别，其中可包括字体与排版差异。表格由 23 增至 28，参考文献由 100 增至 112。

[N ≈ Z](comparison/NZ_draft1_24Dec_to_NZ_preedit_25Dec_ZH.diff) 在 24 至 25 日间扩充了衰变速率、Gamow–Teller 能量、质量评价和壳模型分析。正文从 9 节增至 12 节，图从 13 张增至 21 张，表格从 1 增至 3，参考文献从 36 增至 68。未核实该文独立 arXiv 版本，采用 24 日仓库稿作早期基准。

**本轮审阅。** 中英文各修改 OES 17 行、N ≈ Z 23 行，后者另增加两条 RIPL-4 文献至 70 条。与审阅前稿逐字节比较，独立陈列公式、正文表格环境和插图调用保持不变。修订集中在行内公式的解释、参考文献、表述、数值和图注。E₂/E₁ 范围改为 2.96–3.19。另更正 ¹⁰⁰Sn 灵敏度表。两篇论文的 HFB-27 输入都没有用到网站的混合表，未向正文替换 HFB-17 或 HFB-24。

## 图件和复现

[OES 版本图件与哈希](OES/figure_history.csv) · [N ≈ Z 图件核对](NZ/figure_checks.csv) · [S9 单位校样](S9/NZ_S9_EN_ZH_proof.pdf) · [S9 补丁](S9/NZ_S9_label.patch)

历史对照保留 v1.0 生成的 S9(e) 单位裁切。单独修复只移动标签，259 个矢量绘图对象不变。[S7](NZ/figures/Fig_S7.pdf) 说明镜像输入。OES 每种语言的 48 张原图不变，修订图注。标记稿调整了分页、中文字体及部分图片的显示宽度。[独立诊断与待定事项](Decisions_ZH.md) 与文稿实际改动分列。

下载所需源码包，使用 Python 3.10 以上和 Git 运行 **python comparison/check.py**。程序核对输入版本并双向应用各个差异文件。若需修改源模板，请在[原仓库提交](https://github.com/gezhuang0717/OES_202612/tree/d7da0a7b610e316b661a9ac06f13584e1cd0ac9d) 的临时副本上应用源码补丁。原稿日期保留。精确恢复请使用差异文件，标记 PDF 供阅读。参见 [OES 编译指南](OES/README.md)、[N ≈ Z 编译指南](NZ/README.md)、[OES 核验](OES/validation.log)、[N ≈ Z 核验](NZ/CHECKS.md)、[补丁结果](comparison/patch_checks.csv)、[归档验证](verification.txt) 与 [校验和](SHA256SUMS_MASTER)。未重新开展实验评价或壳模型对角化。
