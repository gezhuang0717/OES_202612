# N≈Z manuscript comparisons · 稿件逐项比对

**2026-12-26 07:17 EET (UTC+02:00) · review v1.1 · manuscript snapshot v1.0**

Choose the 25 December comparison to isolate the 26 December review. The 24 December comparison also includes the author's intervening changes. No separate N≈Z arXiv baseline has been authenticated. The arXiv citation in the text refers to the OES paper.

要单独审阅 12 月 26 日的修改，请打开以 12 月 25 日为基准的文件。以 12 月 24 日为基准的文件还包括作者此前的修改。未核实独立的 N≈Z 论文 arXiv 底稿。原文中有关 arXiv 的 Ge2026 引文指向 OES 论文。

| Source in gezhuang0717/OES_202612 · 版本 | Commit | Files · 文件 |
|---|---|---|
| 24 Dec · earliest recovered repository draft · 最早可追溯的仓库稿 | `8261634bbcdb0b5f0298ab4a2499e475bfb38c94` | `N equals Z paper/manuscript/{EN,ZH}/NZ_{EN,ZH}.tex` |
| 25 Dec · immediate pre-review text · 审阅前稿 | `d7da0a7b610e316b661a9ac06f13584e1cd0ac9d` | Same paths · 同上 |
| 26 Dec · review candidate · 待审稿 | `b568879d0c32c50bedf63aaca45ecee1b07009e0` | `review/20261226_0556_EET_v1_0_HFB_OES_NZ/papers/NZ/preview/NZ_{EN,ZH}.tex` |

### Reading the comparisons · 阅读方法

Red marks removed text and blue marks inserted text. Black typically indicates unchanged text. The original manuscript dates are retained. The colored line in the abstract identifies the comparison dates. In the 24 December comparisons, older references can point to the renumbered figures of the new paper. Use the originals for historical numbering. The deleted reference to the old remainder symbol Ξ uses its original equation number 5. The old Kimura entry is shown in red immediately above Hou. Its new position is shown in blue under the original key, avoiding a duplicate citation key.

红色表示删除，蓝色表示新增，黑色通常表示保留。文稿原有日期不变，摘要上方注明比对日期。以 12 月 24 日为基准时，旧文中的图号可能随新稿重新编号。历史编号请以原稿为准。旧剩余量 Ξ 的引文保留原式号 5。原 Kimura 条目以红色列在 Hou 条目上方，移至后文的 Kimura 条目用蓝色标出并保留原引用键，避免重复定义。

- **24 Dec → 26 Dec.** The appendix pairs all 13 historical figures with their successors. Figure 8 became Figure 9. The 25 December manuscript had already introduced Figures 8 and 10–12 and Supplemental Figures S6–S9.
- **25 Dec → 26 Dec.** All 21 PDFs were regenerated with Matplotlib 3.10.8 in place of 3.11.2. The 19 figures other than S7 and S9 have identical extracted text after whitespace normalization and equal vector drawing counts. This check does not establish pixel or numerical identity. S7 marks the center with an open diamond and adds “AME + mirror”. The regenerated S9(e) clips the end of “MeV”. Both original and reviewed panels are reproduced unchanged in the appendix. The crop requires repair before publication.

- **12 月 24 日 → 26 日。** 附页将原稿全部 13 张图与新图逐一对应。原图 8 改为图 9。图 8、10–12 及补图 S6–S9 在 12 月 25 日文稿中已经加入。
- **12 月 25 日 → 26 日。** 全部 21 张 PDF 图由 Matplotlib 3.11.2 改用 3.10.8 重新生成。除 S7 与 S9 外，19 张图去除空白后的文字和矢量绘图对象数量一致。此检查不能证明像素或数值完全相同。S7 中央点改为空心菱形，图例新增“AME + mirror”。重新生成的 S9(e) 横轴单位 MeV 末尾被裁切。附页保留原图和审阅稿图像，正式提交前需修复裁切问题。

### Build and checks · 编译与检查

Keep the four asset directories alongside the TeX files. Use REVTeX 4.2 and a TeX Live installation with Latin Modern, XeCJK, hyperref, microtype, booktabs and enumitem. The supplied NZ Review SC fonts are renamed Noto Serif CJK SC subsets covering the compared texts. See `fonts/OFL.txt`. Run from this directory.

四个资源目录须与 TeX 文件放在同一级。使用 REVTeX 4.2 及含上述宏包的 TeX Live 环境。随附的 NZ Review SC 字体是为本次比对制作并重命名的 Noto Serif CJK SC 子集，许可见 `fonts/OFL.txt`。请在本目录下运行。

```bash
set -e
for source in NZ_*.tex; do
  engine=pdflatex
  case "$source" in NZ_ZH*) engine=xelatex ;; esac
  for pass in 1 2 3; do
    "$engine" -no-shell-escape -interaction=nonstopmode -halt-on-error "$source"
  done
done
```

Generated with latexdiff 1.3.2 using CFONT, COLOR, FLOATSAFE, whole-equation markup and unmarked graphics. The PDFs use the reviewed figure set, with historical originals in the appendix. Color and math-mode commands were adjusted for REVTeX, and a comparison key and appendix were added. Before those presentation edits, latexrevise acceptance reproduced the four target manuscript bodies after normalizing comments, white space and short fraction syntax. The inverse check matched both 25 December bodies under the same normalization. For 24 December, the inverse check additionally normalized deleted display wrappers and labels. These visual redlines are reading aids. Use the original snapshots or exact patches to recover source files.

采用 latexdiff 1.3.2 生成，选用 CFONT、COLOR、FLOATSAFE、整式标记和不标记图片。正文采用待审稿图件，附页补入历史原图。为兼容 REVTeX，调整了颜色与数学模式命令，并添加图例和比对附页。在上述排版调整前，使用 latexrevise 接受全部修改，按统一规则处理注释、空白与简写分数后，四份文件的正文均与待审稿一致。拒绝全部修改后，两份 12 月 25 日正文也一致。12 月 24 日的反向检查还统一处理了已删除公式的环境和标签。彩色比对稿仅供阅读，恢复原文件请使用原始快照或精确补丁。
