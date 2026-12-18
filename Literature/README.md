# Nuclear mass filters | 核质量滤波器
 
[Uncertainties and provenance | 不确定度与来源](evidence/uncertainties.md) · [Nine-mass contrasts](evidence/contrast.csv) · [Chain uncertainties](evidence/chains_u.csv)

[Logical sequence and tests | 逻辑与核验](evidence/sequence.md) · [Equations | 公式](evidence/equations.csv)

[English PDF](EN/OES_EN.pdf) · [中文 PDF](ZH/OES_ZH.pdf) · [English source package](../downloads/OES_bib_EN.zip) · [中文源文件包](../downloads/OES_bib_ZH.zip)

[Figure and table order | 图表顺序](evidence/order.csv) · [Verification script](evidence/check_order.py)

Run `python Literature/evidence/check_order.py` from the repository root with Poppler installed. This checks first mentions, labels, PDF captions, citation order, and manuscript ZIP consistency. Reference numbers in historical releases refer to those editions. 核查包括正文首次引用、图表编号、文献顺序以及源文件压缩包的一致性。

[Source guide](evidence/sources.md) · [100 bibliographic records](evidence/sources.csv) · [BibTeX](evidence/references.bib) · [184 bilingual citation uses](evidence/claims.csv) · [Typesetting checks](evidence/audit.log) · [Filter checks](evidence/filter-check.txt)

## Matched chains and parity | 同链与奇偶性检验

[Python](evidence/recheck.py) · [Output](evidence/recheck.txt)

From the repository root run python Literature/evidence/recheck.py with NumPy and pandas. Each closure row lists the axis, closure, lower-window start relative to the closure, paired count, mean change in keV, ordinary and Bonferroni interval endpoints, and matched chain labels. The parity exchange uses one random swap per whole chain. The Sb fractions assume diagonal errors. The last rows are AME2026 benchmarks. The header date identifies the input file. Figure 10 compares separate GSI and JYFLTRAP replacements with this fixed baseline. TITAN is a cross-check.

在仓库根目录运行上述脚本。各行依次给出方向、闭壳点、下方窗口起始偏移、配对链数、平均变化（keV）、普通与联合区间端点及链编号。奇偶标签按整链交换。Sb 方差占比采用对角近似。末行给出 AME2026 基准，文件日期取自表头。图 10 单独比较 GSI 和 JYFLTRAP 替换结果，TITAN 用于交叉检验。

## Reading the evidence

Each row of the concordance identifies one reference in one citation group, with line numbers in both TeX files. Context excerpts may include adjacent claims. The scope field describes what each work contributes. A cited source does not establish the authors’ own sample counts, fitted coefficients, window choices or significance tests.

PDFs were located for 65 entries, including preprints and one scanned paper. Twenty-seven entries have abstract-level evidence, three have bibliographic records only (59, 83, 84), three have passage-level evidence (77, 96, 97), and two are web resources (99, 100). Ref. 96 uses an earlier passage check. Page terms are navigation aids. Access to a PDF does not imply every assertion has been verified. No third-party papers are redistributed.

[18 direct measurements, uncertainties and original PDF pages](evidence/mass_sources.csv) · [Exact two-dimensional filter test](evidence/test_pn.py) · [Test output](evidence/test_pn.log)

The five GSI inputs, six JYFLTRAP inputs and seven TITAN cross-checks match the experimental tables. The diagonal comparison is conditional on unknown shared-input covariances. The bilinear term is a contribution to mass excess. Reversing to positive binding energy reverses its sign.

## 核查范围

100 项中已找到 65 项的 PDF（含预印本及一份扫描件），27 项依据摘要，3 项仅核对书目（59、83、84），3 项依据原文片段（77、96、97），另有 2 项网络资源。第 96 项沿用此前的段落核查结果。取得 PDF 不能代替逐句核实。18 个近期质量过剩及标准不确定度均核对至原表。独立误差假定下的差异仅作参考。双线性项按质量过剩定义，改用正结合能时需改变符号。

[Independent AMDC, LD5, LD9 and 204Pt verification | 独立复核](../Audit/README.md)

## Reproduction | 复核

Run Tectonic with --keep-intermediates --keep-logs on OES_EN.tex inside EN and OES_ZH.tex inside ZH. From this directory use Python 3.12 to run companions.py (Pandoc), audit.py (Poppler), claims.py and pages.py (PyMuPDF and Pillow). Each language directory includes the PDF, TeX, HTML, Word, Markdown and 14 vector figures with PNG counterparts. The REVTeX PDFs define the layout.

[University of Jyväskylä chart](https://users.jyu.fi/~zgexy/lab/#nuclear-3d-studio). At Z = 50 and N = 83 the neutron OES increment is −443.479 ± 3.181 keV with diagonal error propagation. The separation-energy contrast has the opposite sign. The shared N = 82 input cancels before uncertainty propagation.

在相应语言目录中用 Tectonic 编译，再从本目录运行上述脚本。以排版后的 PDF 为准。锡链示例采用对角误差传播，共用的 N = 82 质量项在传播前抵消。

## Coverage | 数据覆盖

[AME2026 Part I, discussion of Fig. 2](https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120002.pdf#page=21) reports 142 newly known experimental masses and 1,442 reductions in uncertainty. The LD comparison uses a different selection. Run python Literature/evidence/coverage.py from the repository root. The change in table flags alone does not reproduce the evaluators’ count. The cause of the six-entry difference remains unresolved.

AME2026 评估组报告新增 142 个实验质量，另有 1442 个质量的不确定度减小。按质量表的非外推标志统计，新增 148 项，差异原因尚未确定。液滴拟合另要求中子数和质子数均至少为 8。

[3D shell-closure example | 三维闭壳示例](../OES3D/)

## Chinese PDF and macOS | 中文排版与图形

[Mac instructions](ZH/MAC.md) · [14 rendered plates](plates_ZH.jpg) · [Tectonic](plates.log) · [XeLaTeX](xeplates.log) · [Renderer check](cross.log)

Eleven original plots declared CFF fonts as TrueType. MuPDF lost glyphs even though Poppler displayed them. Original input PDFs remain in ZH/source_pdf. Run python outline.py from Literature with Inkscape and Poppler to rebuild the vector paths. For new source figures use a fresh copy of the input directory. The clean submission includes only the portable plates, local SC font subsets and their license. The subsets cover the current Chinese text. To add new characters run python subset_fonts.py inside ZH with Noto CJK collections and fontTools installed.

The 21-file Chinese package was extracted into a directory containing spaces and Chinese text and built by running bash build_mac.command with XeLaTeX on Linux. The build used the TeX Live engine, the local REVTeX and xeCJK package cache and the supplied regular and bold SC fonts. Native macOS, Preview and TeXShop were not run. The separate clean Tectonic build reproduced the submitted text. Plate logs give figure, source, page, location, dimensions and correlation of the rendered crop to its source. Cross.log reports source Poppler versus final Poppler, source Poppler versus final MuPDF, and final Poppler versus final MuPDF. Vector outlines preserve label shapes but labels inside those plots are no longer selectable as text.

中文包内含 14 张矢量图、简体中文常规与粗体字体子集、许可证、正文、参考 PDF、脚本和说明。11 张旧图存在字体类型不匹配，已改为矢量轮廓。轮廓文字不能逐字选择。原始图另存于 ZH/source_pdf。两种引擎均在 Linux 环境完成测试，未在 macOS 原机运行。


Run `cd OES3D/N90 && python paired.py` from the repository root to verify 130 rows and reproduce [13 even-neutron gap differences](../OES3D/N90/paired.csv). Uncertainties use diagonal mass variances after combining coefficients. 在仓库根目录执行上述命令，可复核 130 个格点并生成 13 条同位素链的偶中子数壳隙差。先合并质量系数，再按对角近似传播误差。

[Precision benchmarks / 精度依据](evidence/precision.md)
