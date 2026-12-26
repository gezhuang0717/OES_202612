# OES illustrated comparisons / OES 插图修订对照

26 December 2026 · review v1.1 · EET (UTC+02:00). Each title retains the manuscript date followed by a dated review legend.

| Files | Comparison | Purpose |
|---|---|---|
| EN/OES_arxiv_EN.pdf and .tex | 19 Dec arXiv v1 → 26 Dec proposal | Includes all of the author's intervening revisions |
| EN/OES_preedit_EN.pdf and .tex | 22 Dec English (25 Dec snapshot) → 26 Dec proposal | Only the present editorial changes |
| ZH/OES_preedit_ZH.pdf and .tex | 22 Dec Chinese (25 Dec snapshot) → 26 Dec proposal | 本次中文修订 |

Red marks removed text and blue marks additions. Hyperlinked citations and references use the paper's darker link colour. The v1 comparison uses the author's table-marking procedure from `Revision 2026-12-22/code/18 mark changes since arXiv version.py`, adapted in `arxiv.py`. Thirteen tables are marked, five of them new. Earlier numerical tables V, VI, VIII and IX appear in red at the end. Some long formulas use colour only. In each comparison, the graphics are the 48 revised original PDFs, with changes to captions marked. The graphics themselves are not superimposed. Read the separate source patches for exact TeX, including comments and preamble differences.

红色表示删除，蓝色表示新增，深蓝色链接沿用论文设置。第一份英文稿包括作者在 12 月 19 日至 22 日之间的修订。仅检查本轮修改时，请看两份 preedit 对照。与 v1 的比较沿用作者原来的表格标注程序，标记 13 张表，其中 5 张新增。原稿数值变化的表 V、VI、VIII、IX 以红字附于末尾。对照稿使用修订版的 48 张插图，标明图注修改，不叠加新旧图像。逐字核对源代码时请使用另附的补丁。12 月 20 日的中文稿属于配套译本，不作为 arXiv 原稿。

## Source records / 来源

The five files in `input/` reproduce the Git blobs in `sources.json` from gezhuang0717/OES_202612. The English v1 is the repository's archived arXiv source, identified by its original comparison script. A separate comparison with the [arXiv source package](https://arxiv.org/src/2612.31895v1) found byte-for-byte agreement in all 177,059 bytes. See [the comparison log](arxiv_verification.txt) and [the fourteen original figures alongside the revised versions](OES_figure_history.pdf). Run python compare_figures.py to reproduce these checks. The later English and Chinese manuscripts each differ from the pre-edit text on 17 physical lines.

五份输入文件对应 `sources.json` 记录的 Git 对象。英文 v1 是原项目比对程序明确指定的 arXiv 存档源文件。另从 arXiv 下载了 v1 源包，逐字节核实全部 177,059 字节一致。运行 python compare_figures.py 可复现，并查看 14 张原图的对照。相对 12 月 22 日版本，英中文稿各修改 17 个源文件行。

## Reproduction / 复现

Use Python 3, latexdiff 1.3.2 and latexrevise, pdfLaTeX, XeLaTeX, REVTeX 4.2, ulem, xeCJK and Noto Serif/Sans CJK SC. The original figures are stored once by Git blob in figure_sources.zip. If distributed separately, use the identical file from the earlier review's papers/OES/illustrated directory. Work from this directory.

```sh
python build.py --figures
python build.py
python inspect_pdf.py
```

The first command verifies and extracts EN/figures and ZH/figures for direct compilation. The second runs the complete comparison in a temporary directory, writing TeX, raw PDFs and logs into rebuilt/. The third checks the distributed PDFs with PyMuPDF. Optional lossless compression, as used for delivery, runs from rebuilt/ with `python ../repack.py EN/*.pdf ZH/*.pdf` and creates rebuilt/out/. PDF metadata can vary by machine and time.

The review copies apply a REVTeX array compatibility fix, a date legend, line-break allowances, and Noto CJK substitution for the original Chinese fonts. To fit changed captions the comparison copies alone use figure-width fractions 0.8785 for figJ7_recent in preedit and 0.848, 0.89 and 0.90 for figJ7_recent, figC_chains and K90 in the v1 comparison. The underlying PDF assets remain byte-identical. The Chinese tokenizer issued warnings. Accepting and declining the raw preedit markup with latexrevise recovers both complete source bodies in both languages after whitespace removal. This test precedes layout adjustments and excludes preambles. It does not apply to the arXiv comparison with its extra historical tables.

在本目录运行上述命令。第一条核验并解包图件，第二条在独立目录生成对照稿，第三条用 PyMuPDF 检查交付的 PDF。排版调整只涉及对照稿，包括 REVTeX 兼容处理、日期说明、换行、个别图片显示宽度和中文字体。原图内容不变。中文分词程序提示警告，已用 latexrevise 分别接受和拒绝本轮标记，去除空白后，英中文正文均完整还原为相应输入。该检验在排版调整前进行，不覆盖导言区或另附历史表格的 arXiv 对照。

[Figure index / 图片索引](figure_history.csv) · [Verification / 核验](validation.log) · [EN](EN/README.md) · [中文](ZH/README.md) · [Inputs / 输入](input/README.md)
