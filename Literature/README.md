# Nuclear mass filters | 核质量滤波器

[English PDF](EN/OES_EN.pdf) · [中文 PDF](ZH/OES_ZH.pdf) · [English source package](../downloads/OES_bib_EN.zip) · [中文源文件包](../downloads/OES_bib_ZH.zip)

[Source guide](evidence/sources.md) · [86 bibliographic records](evidence/sources.csv) · [BibTeX](evidence/references.bib) · [153 bilingual citation uses](evidence/claims.csv) · [Typesetting checks](evidence/audit.log) · [Filter checks](evidence/filter-check.txt)

## Matched chains and parity | 同链与奇偶性检验

[Python](evidence/recheck.py) · [Output](evidence/recheck.txt)

From the repository root run python Literature/evidence/recheck.py with NumPy and pandas. Each closure row lists the axis, closure, lower-window start relative to the closure, paired count, mean change in keV, ordinary and Bonferroni interval endpoints, and matched chain labels. The parity exchange uses one random swap per whole chain. The Sb fractions assume diagonal errors. The last rows are AME2026 benchmarks. The header date identifies the input file. Figure 10 compares separate GSI and JYFLTRAP replacements with this fixed baseline. TITAN is a cross-check.

在仓库根目录运行上述脚本。各行依次给出方向、闭壳点、下方窗口起始偏移、配对链数、平均变化（keV）、普通与联合区间端点及链编号。奇偶标签按整链交换。Sb 方差占比采用对角近似。末行给出 AME2026 基准，文件日期取自表头。图 10 单独比较 GSI 和 JYFLTRAP 替换结果，TITAN 用于交叉检验。

## Reading the evidence

Each row of the concordance identifies one reference in one citation group, with line numbers in both TeX files. Context excerpts may include adjacent claims. The scope field describes what each work contributes. A cited source does not establish the authors’ own sample counts, fitted coefficients, window choices or significance tests.

48 source texts were available, including preprints, 4 more works were checked at specific passages, 26 at abstract level including the AMDC index check, and 2 as web resources. For 45, 67, 69, 70, 77 and 78 only bibliographic or catalogue evidence was obtained. Full passage verification is still open for these and abstract-only claims. PDF search hits in sources.csv are navigation aids, not proof of support. No third-party papers are redistributed.

## 核查范围

引文表按每次引用逐条列出中英文源文件行号、上下文和文献适用范围。48 项可取得全文（含预印本），4 项核对了特定段落，26 项以摘要为依据，另有 2 项网站资源。第 45、67、69、70、77、78 项仅核对了书目信息。摘要及目录不能代替原文逐句核查。检索页码仅供定位。本文的统计结果须依据计算数据检验。

## Reproduction | 复核

Run Tectonic with --keep-intermediates --keep-logs on OES_EN.tex inside EN and OES_ZH.tex inside ZH. From this directory use Python 3.12 to run companions.py (Pandoc), audit.py (Poppler), claims.py and pages.py (PyMuPDF and Pillow). Each language directory includes the PDF, TeX, HTML, Word, Markdown and 13 vector figures with PNG counterparts. The REVTeX PDFs define the layout.

[University of Jyväskylä chart](https://users.jyu.fi/~zgexy/CoN_PT/). At Z = 50 and N = 83 the neutron OES increment is −443.479 ± 3.181 keV with diagonal error propagation. The separation-energy contrast has the opposite sign. The shared N = 82 input cancels before uncertainty propagation.

在相应语言目录中用 Tectonic 编译，再从本目录运行上述脚本。以排版后的 PDF 为准。锡链示例采用对角误差传播，共用的 N = 82 质量项在传播前抵消。
