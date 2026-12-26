# HFB 核质量表与两篇论文的审阅和更正

**审阅版本 v1.0** · 2026-12-26 05:56 EET (UTC+02:00) · 03:56 UTC · [目录](README.md) · [文件清单](File_list.csv) · [恢复外部数据](RESTORE_ZH.md)

2026 年 12 月 26 日 · [English](README_EN.md) · [八页双语审阅指南](docs/HFB_OES_Review_EN_ZH.pdf) · [离线数值核对](quickcheck/HFB_check.html)

**更换网站原有的 HFB-17 输入，重算使用旧表的结果。两篇论文现用的 HFB-27 计算均可保留。** 本目录保存网站补丁和两篇论文的修订建议稿。原稿和网站记录均保留在原位置。网站未部署，未重新进行壳模型对角化。

## 建议作者依次核对

1. 用浏览器在本地打开离线页面。¹³²Sn 的中子 OES 增量，旧表、恢复后的 HFB-17、HFB-24、RIPL-4 HFB-27 分别为 1,231、1,370、1,225 和 1,075.5 keV。切换至 ¹⁰⁰Sn 质量过剩，变化应为 +1,627 keV。²⁵⁵Db 的 HFB-17 应为空。页面包含 15 个核素、29 种物理量。实验或理论缺项均保持为空。
2. 核对[来源审计](source/Provenance_ZH.md)和[原始文件清单](source/table_sources.json)。[12 月 25 日交接记录](https://github.com/gezhuang0717/OES_202612/blob/d7da0a7b610e316b661a9ac06f13584e1cd0ac9d/HANDOFF%20ZH.md)中实测样本 99.8% 的吻合率得到复现。进一步检查全部 9,985 行，发现 Z = 110 处模型发生变化。选用 O2scl 和 LISE++ 完全吻合的 8,388 个 BSk17 有效质量。保留另经三套分发表核查的 8,392 行 HFB-24。此次无法直接从 ULB 获取原表，HFB-24 原始文件哈希沿用旧网站记录。数值一致性不能证明历史拼接过程。
3. 对照 [OES 审阅报告](papers/OES/OES_review_ZH.md)和[含图建议稿](papers/OES/illustrated/OES_ZH_illustrated.pdf)，复核第 VI、VII 节和图 S33。保留受限样本的标准差比 1.403，并列出更严格选择下的 1.480。限定奇中子涨落的机制解释，区分谷深和两侧不对称性。实验选题同时比较模型极差和最小间距。100 keV 筛选只是示例。新增敏感性计算列在审阅报告中，与原论文存档结果分开。
4. 对照 [N ≈ Z 审阅报告](papers/NZ/NZ_review_ZH.md)和[含图建议稿](papers/NZ/validation/NZ_ZH_preview.pdf)，检查第 V C、X B 节两种不同的比值、α 衰变关联误差、图 S7 以及外推标识。¹⁰⁰Sn 的 −56.577 ± 0.113 MeV 以给定权重和误差独立为条件。论文取舍、署名、披露声明及公开范围由作者决定。
5. 后续发布前，核对[尚待查阅的原文](papers/OES/inputs/outstanding.csv)，检查全部版面，并重算旧 HFB-17 的历史下载结果或自存图件。论文所用 HFB-27 的 8,507 和 5,545 个有效输入与 RIPL-4 逐一相同。两篇论文的主比较均未使用 HFB-17 或 HFB-24。复现时须区分 RIPL-4 与网站另一个 8,386 行的取整版 HFB-27。

## 文件与更正范围

| 项目 | 文件及说明 |
|---|---|
| 基线 | [网站 15f76f5](https://github.com/gezhuang0717/gezhuang0717.github.io/tree/15f76f5cfd70edb64ba6af0d02d29468722a25f1) 和 [OES d7da0a7](https://github.com/gezhuang0717/OES_202612/tree/d7da0a7b610e316b661a9ac06f13584e1cd0ac9d)。records/original 存放网站原件。records/papers 保存两个补丁涉及的 25 个原文件，并记录 Git 对象编号。交接记录按原样留档。 |
| 网站 | [涉及 21 个路径的补丁](corrections/website.patch)和[前后哈希](corrections/website_changes.csv)。website 子集可离线生成模型，构建完整网站需要原仓库。更正来源、汇总数据、按需加载文件、提示、弹窗、CSV 导出和比较按钮。构建程序拒绝过期或调换的输入。浏览器检查元数据，在支持 Web Crypto 时还验证内容哈希。 |
| 示例 | 论文链图默认恢复为无 # 标记的 AME2026。“链图比较”显式加入 HFB-17 与 HFB-24。图 S31 标明 RIPL-4。图 S33 保留原极差图，另附 [911 行筛选结果](website/static/oes/paper/data/S33_precision.csv)。两套叠加模型均可选。交接记录提出的 18 个未来三维示例不属于这次更正范围。 |
| 论文 | [OES 12 个源文件](papers/OES/OES_sources.patch)和 [N ≈ Z 13 个源文件](papers/NZ/nz_source.patch)的补丁修改生成程序与原文。OES 建议稿中 44 项文字替换已复核，每版保留 48 张原图。早期文字预览有意省略图件。N ≈ Z 提供 21 张 PDF 图、TeX、字体、更正表格与检验记录。 |
| 数值表 | [身份核查](results/identity.csv)、[逐核素对照](results/mass_ledger.csv)、[变化统计](results/impact.csv)、[共同样本](results/measured_grid.csv)、[示例](results/examples.csv)、[边界诊断](results/drip.csv)、[JavaScript 对照](results/filter_reference.csv)。数值表能量单位均为 keV，空缺表示数据不可用。 |

## 物理约定与数值验证

固定 Z，采用中性原子的质量过剩。传统三点指标为 Δₙ⁽³⁾(N) = (−1)ᴺ [m(N+1) − 2m(N) + m(N−1)]/2。减去 N−2 处同奇偶性的三点指标，便得到增量。m(N−1) 的系数恰好抵消。应先合并重复质量，再判断缺失和传播误差。质子方向互换 Z 和 N。相邻增量配对的绘图中点为 N+½，而所需六个质量的中心为 N−½。analysis/impact.py 独立于网页程序定义了 29 种物理量。

变化定义为恢复后的 HFB-17 减去旧表。纯模型比较要求新旧都有预言。共同样本还要求所选 HFB-24 和无 # 的 AME2026 覆盖中心核素及所有非零系数的质量。论文四模型样本另有交集。均方根直接对差值平方平均后开方，不减均值。新旧数值之积严格小于零才计作变号。质量过剩有 1,862/2,592 项变化超过 100 keV，均方根为 362.320 keV。中子 OES 增量的均方根变化为 408.318 keV，638/2,136 项变号。¹³²Sn 的变化为 +139 keV，更正后比 AME2026 高 93.56 keV。制表容差不能代替理论不确定度。

示例给出两种实验误差。独立估计将加权标准差的平方求和后开方。部分 AMDC 方法对覆盖的核素使用 wᵀCw，对未覆盖项加入独立方差，把未知交叉项置零。需结合 covered 和 inputs 阅读，仍可能遗漏相关性。理论不确定度保持未知。实验值来自项目冻结的 AME 数据，未重新评价底层实验。

边界定义为最后一个正分离能，其后一个整数位置必须有非正值。中子发射固定 Z，质子发射固定 N。新旧均能确定边界的链中，Sₙ、S₂ₙ、Sₚ、S₂ₚ 分别有 23/63、37/77、28/132、33/145 条链的边界变化。结果依赖表格覆盖范围和奇偶性，仅用于模型对比，不能据此认定实验滴线。

## 复现步骤

解压后在根目录运行第一条命令，使用 Python 3.12 和 Git。完整数值复核还需 Node.js（测试版本 v24）、NumPy、h5py、pytest 和 SciPy。程序在临时目录中验证，请保持 Python 断言启用。

```bash
python verify.py
python restore_inputs.py
python -m pip install numpy==2.3.5 scipy==1.17.0 h5py==3.16.0 pytest
python verify.py --rerun
```

[SHA256.csv](SHA256.csv) 不含自身。验证包括文件完整性及三个补丁的正向应用和逐字节回退。离线复核运行 5 项来源测试、原始数值核对、生成文件复现、20 项 Python 和 2 项 Node 测试、数值变化表、16 个网页滤波量及两篇论文的独立核查。完整网站的 28 项 Python 和 65 项 JS 回归记录包含上述相应子集。JS 与 Python 对比 239,915 个有效值和 79,637 个预期缺项，容差 10⁻⁷ keV，最大偏差为 2.33 × 10⁻¹⁰ keV。N ≈ Z 使用 40 个存档壳模型输出通过 181 项核查。运行原论文全部流程仍需原项目。

在工作副本中重画图件及审阅指南，输出文件的元数据可能变化。[图件](figures/)含 SVG、PDF 和 480 dpi PNG。需 Noto Sans CJK SC、Matplotlib、pandas 和 fontTools。网页测试需要 Playwright 和 Chromium，PDF 渲染检查使用 PyMuPDF。

```bash
python analysis/plots.py
python quickcheck/build.py
python quickcheck/test_browser.py
python docs/guide.py
python tests/proofs.py
```

如需在本地构建完整网站，请在原网站指定提交的干净副本上使用对应 Congo 主题和 Hugo Extended 0.166。将 BUNDLE 设为本包解压目录的绝对路径，在该网站临时副本内执行下列命令。命令不发布网站。

```bash
git apply --check "$BUNDLE/corrections/website.patch"
git apply "$BUNDLE/corrections/website.patch"
python tools/make_mass_models.py
hugo --minify --configDir sites/congo --themesDir themes --destination public --baseURL https://gezhuang0717.github.io/
python tools/CoN_PT_install.py --build-tree --root public --base-url https://gezhuang0717.github.io/
python "$BUNDLE/tests/browser.py" public
python "$BUNDLE/tests/atlas.py" public
```

各浏览器脚本最后可另加 Chromium 路径。脚本仅读取本地文件。英文桌面版与 390 像素宽中文移动版测试包括多次切换模型、三个示例、CSV 导出、恢复默认和三个图集视图。其余两个网站的相关文件与基线一致，新增文件在原站均不存在，见[比对记录](corrections/peer_comparison.json)。未测试其余网站运行状态、JYU 在线版本、生产缓存、其他操作系统或部署。

详见 [OES 构建记录](papers/OES/illustrated/README.md)及 [N ≈ Z 构建记录](papers/NZ/validation/NZ_build.txt)。英文排版副本中图 11 的宽度减小了 0.15 个百分点，已消除两处纵向溢出。剩余间距及书签警告需校对。四份论文共 207 页及指南 8 页均已渲染，目视检查为抽查。投稿前需校对最终分页和待查原文。
