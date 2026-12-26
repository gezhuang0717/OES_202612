# Illustrated review copies | 含图评阅稿

[EN · Proposed paper](OES_EN_illustrated.pdf) · [中文 · 修订建议稿](OES_ZH_illustrated.pdf)

## English

These are local review copies of the 22 December OES revision at [OES_202612, commit d7da0a7](https://github.com/gezhuang0717/OES_202612/tree/d7da0a7b610e316b661a9ac06f13584e1cd0ac9d/Revision%202026-12-22). They retain the original date and authorship. The proposed changes address the inference from the lag correlation, the sample definition, the asymmetry of the closure valleys, S10, S32, S33, and main-text references to S33 and S34. No paper mass values or model predictions were changed. The new supporting numerical checks remain in the separate peer review. This is the main uncertainty notation only. These review copies await the author’s approval and have not been submitted to a journal.

**Source check.** The two TeX files are byte-identical to the proposed TeX previews. The 44 matched substitutions reproduce the 12-file source patch. The proposed texts contain the same decimal and uncertainty tokens in both languages under the project's comparison rule. The original illustrations were recovered from the pinned manuscript folders. Of the 48 illustrations per edition, 34 are shared, giving 62 distinct assets. Each asset retains the original PDF bytes. The digest manifest `figures.csv` maps both sets of filenames to the repository paths, Git blob identifiers and SHA-256 values. The zip stores one PDF per blob identifier.

**Offline build.** With Python 3, pdfLaTeX, XeLaTeX, REVTeX 4.2, xeCJK and Noto Serif/Sans CJK SC installed, run `python build.py`. Add EN or ZH to rebuild one language. The script constructs temporary language-specific figure directories, verifies all hashes, invokes the typesetter three times with shell escape disabled, and checks the TeX file recorder for all 48 original figures. The source change itself is independent of these three local typesetting adjustments.

1. With the installed version of the array package, the REVTeX table hook fails on paragraph columns. The build script disables the hook in the temporary copy and uses array’s own implementation.
2. The revised Chinese prose contains characters absent from the previous text. The local build uses the installed full Noto CJK SC fonts with regular Chinese glyphs for italics. For a submission on another computer, regenerate the repository font subset and check line breaks.
3. For English Fig. 11 on p. 30, the temporary build reduces the image width from 88% to 87.85% of the text width. The typeset height falls from 511.15628 to 510.28288 TeX points. This resolves both 0.75626 pt vertical overflows without changing the manuscript files, figure bytes, page dimensions or TeX warning thresholds.

Run `python inspect_pdf.py` with PyMuPDF to render every page at low resolution, test for blank pages and unresolved “??” references, and count top-level form XObjects. Per-language build logs and page tables record the results. These tests complement visual checks of sample pages. They do not independently validate every plotted datapoint or the author’s complete analysis pipeline.

## 中文

这是 [OES_202612 提交 d7da0a7](https://github.com/gezhuang0717/OES_202612/tree/d7da0a7b610e316b661a9ac06f13584e1cd0ac9d/Revision%202026-12-22) 所对应的 12 月 22 日版本的本地评阅稿，保留原作者与日期。建议修改涉及滞后相关的物理解释、样本定义、闭壳低谷两侧的不对称性、图 S10、S32、S33 及正文对 S33、S34 的引用。未改动原稿质量值或模型预言。补充数值检验单独列在评阅报告中。本次只构建一种主不确定度写法。该稿未经作者确认，也未投稿或上传网站。

**来源核对。** 两份 TeX 与预览文件逐字节一致。44 处替换对应 12 个源文件的修改补丁。按原项目规则检查，两种语言的小数及不确定度标记完全一致。原图取自上述固定提交的稿件目录。每个版本 48 张插图，共用 34 张，合计 62 个不同文件，均保留原始 PDF 字节。`figures.csv` 记录文件名、仓库路径、Git 文件对象编号和 SHA-256。压缩包按对象编号各保存一份。

**离线构建。** 安装 Python 3、pdfLaTeX、XeLaTeX、REVTeX 4.2、xeCJK 和 Noto Serif/Sans CJK SC 后运行 `python build.py`。加参数 EN 或 ZH 可单独重建相应版本。程序将所需图件还原到临时目录，验证哈希，以禁用 shell escape 的方式进行三轮排版，并根据 TeX 文件记录确认每版原有的 48 张图均被打开。下述三项本地排版适配不影响源文字补丁。

1. 当前 array 宏包与 REVTeX 的表格兼容钩子在段落列上发生冲突。在临时排版副本中停用此钩子，采用 array 自身的实现。
2. 新增中文包含旧稿未用到的汉字。本地采用完整 Noto CJK SC 字体，中文斜体使用常规字形。若在其他计算机准备投稿，应重新生成原项目字体子集并复核换行。
3. 英文第 30 页图 11 只在排版临时文件中从版芯宽度的 88% 缩至 87.85%，图高从 511.15628 降至 510.28288 TeX 磅。两处各 0.75626 磅的纵向溢出均消除。原稿、图件、页面尺寸与警告阈值不变。

安装 PyMuPDF 后可运行 `python inspect_pdf.py`，以低分辨率逐页渲染、检查空白页和未解析的“??”引用，并统计顶层图形对象。各语言的构建日志和逐页表记录结果。这些检查配合抽页目视核验，尚未逐点独立验证全部图中数据，也没有重新运行作者的全部分析流程。

## Verification | 验证结果

All 83 English and 76 Chinese pages rendered successfully. Each edition contains 48 top-level graphics, with zero missing characters, unresolved references or overflows. English retains 14 underfull boxes and Chinese eight. The English log includes float placement and PDF bookmark warnings. Check spacing and bookmarks before submission.

The English text extracted with PyMuPDF matches the earlier illustrated copy page for page. Of 83 grayscale page renders at scale 0.65, only p. 30 differs. The Chinese PDF is byte-identical to the previous copy. No Chinese rebuild was needed. See `EN_before.log`, `EN_build.log`, `EN_typesetting.log` and `layout_check.log`. The full last-pass TeX log replaces the local installation path with `<TEXLOCAL>`.

英文 83 页和中文 76 页全部通过渲染测试，每版含 48 个顶层图形对象，均无缺字、未解析引用或溢出。英文保留 14 处、中文保留 8 处排版过松提示。英文日志中仍有浮动体位置和 PDF 书签警告，投稿前应复核间距及书签。

PyMuPDF 从新旧含图英文稿逐页提取的文字完全一致。在 0.65 倍灰度渲染下，83 页中仅第 30 页发生变化。中文 PDF 未重新排版，与之前版本逐字节相同。参见 `EN_before.log`、`EN_build.log`、`EN_typesetting.log` 和 `layout_check.log`。最后一轮英文排版的完整日志将本地安装路径替换为 `<TEXLOCAL>`。


## Distribution PDFs / 归档 PDF

The GitHub PDFs use lossless PDF stream compression on seven large graphic objects per language. The [script](repack_pdf.py) checks decoded streams, text, link counts and grayscale page rasters against the precompression build. Run `python repack_pdf.py input_folder output_folder` with different existing directories. [Results](repack.log).

GitHub 版每种语言有七个大图形对象采用无损 PDF 流压缩。[程序](repack_pdf.py)逐项核对解码结果、文字、链接数量与逐页灰度渲染图。执行 `python repack_pdf.py input_folder output_folder`，输入与输出须为不同的已有目录。[检验记录](repack.log)。
