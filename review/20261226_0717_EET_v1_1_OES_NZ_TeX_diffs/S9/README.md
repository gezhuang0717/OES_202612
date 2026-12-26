# N ≈ Z · Fig. S9(e) · Optional label correction v1.0 / 可选横坐标标签修正

**26 Dec 2026, 07:13 EET (UTC+02:00)** · [English and Chinese proofs / 中英文校样](NZ_S9_EN_ZH_proof.pdf) · [Replacement figure / 替换图件](figures/Fig_S9.pdf) · [Generator patch / 绘图程序补丁](NZ_S9_label.patch)

## English

The review v1.0 regenerated Fig. S9(e) with the right end of the horizontal axis label outside the PDF boundary. The last visible text is “in M”. The original 25 December figure has the full unit. This separate correction restores “in MeV” in the review layout for both languages. It leaves the arXiv material, 25 December sources and review v1.0 untouched.

The [review baseline](https://github.com/gezhuang0717/OES_202612/tree/main/review/20261226_0556_EET_v1_0_HFB_OES_NZ/papers/NZ) is the target. For a test build, copy its `preview` directory to a new working directory and use [Fig_S9.pdf](figures/Fig_S9.pdf) there under `figures/`. Both TeX files use that same asset. Run pdfLaTeX on NZ_EN.tex and XeLaTeX on NZ_ZH.tex three times each. No TeX edit is required.

For regeneration, start from a disposable copy of the complete repository at d7da0a7 with the review's N ≈ Z source corrections applied. The additional patch changes just the horizontal label anchor of panel (e) from 0.50 to 0.34 of the axis width. Run the following in that copy, with the path to this directory substituted for PATCH_DIR. The drawing script also regenerates other figures and tables. Take only the S9 PDF for this correction.

```bash
git apply --check PATCH_DIR/NZ_S9_label.patch
git apply PATCH_DIR/NZ_S9_label.patch
python "N equals Z paper/shell model/code/3 analyze and draw.py"
```

The generated file is `N equals Z paper/figures/Fig S9.pdf`. The manuscript uses the filename `Fig_S9.pdf`. PDF metadata may vary on regeneration. To repeat the tests against the provided corrected figure, run this command from this directory. The first path contains `preview/` and `validation/`. The second contains both rebuilt PDFs. The output proof must be a new file.

```bash
python verify.py REVIEW_NZ_DIR --rebuilt REBUILT_DIR --proof new-proof.pdf
```

**Verification.** Both editions compiled in isolated directories. The corrected label is visible on English page 25 and Chinese page 23. The page size and 259 vector drawings of Fig. S9 match the reviewed figure exactly. At 216 dpi only the horizontal label region changed. The right edge of the text moved from 10.03 points outside to 3.45 points inside. See [validation.txt](validation.txt) for SHA-256 values in review and corrected order. The test addresses layout, with no new shell-model computation or validation of the physical inputs.

Tested with Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, Matplotlib 3.10.8, PyMuPDF 1.26.6 and TeX Live 2025/dev.

## 中文

评阅稿 v1.0 重新生成图 S9(e) 时，横坐标标签的右端超出 PDF 页面边界，单位只显示为 “in M”。12 月 25 日的原图单位完整。这份独立补丁将中英文评阅稿的单位恢复为 “in MeV”。原稿和评阅稿均未被覆盖。

测试时，请复制上方链接中评阅稿的 `preview` 目录，在副本的 `figures/` 下使用本目录提供的 `Fig_S9.pdf`。中英文 TeX 共用该图，无须修改正文。分别对 NZ_EN.tex 和 NZ_ZH.tex 运行三遍 pdfLaTeX 和 XeLaTeX。

如要从绘图程序重建，请在完整仓库 d7da0a7 的一次性副本中先应用评阅稿的 N ≈ Z 源码修正，再运行上文第一组命令，将 PATCH_DIR 换成本目录路径。附加补丁只把图 (e) 横坐标标签的水平锚点从轴宽的 0.50 改为 0.34。程序还会重新生成其他图表，此项修正只取 `N equals Z paper/figures/Fig S9.pdf`，在排版副本中命名为 `Fig_S9.pdf`。每次生成的 PDF 元数据可能不同。

复核时在本目录运行第二组命令。REVIEW_NZ_DIR 含原评阅稿的 `preview/` 和 `validation/` 两个目录，REBUILT_DIR 含重新编译的两份 PDF。请给输出校样指定新文件名。

**验证结果**　中英文均已在独立副本中编译。英文第 25 页、中文第 23 页的单位均显示完整。图 S9 的页面尺寸和 259 个矢量绘图对象保持一致。按 216 dpi 比较，只有横坐标标签区域的像素发生变化。文字从右侧越界 10.03 点变为距右边界 3.45 点。验证文件中的两个 SHA-256 值依次对应原评阅图和修正图。本次只验证排版，未重新运行壳模型计算或复核物理输入。
