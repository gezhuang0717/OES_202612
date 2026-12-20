# Submission manuscripts · 投稿稿件

[EN PDF](OES_EN.pdf) · [EN TeX](OES_EN.tex) · [EN ZIP](OES_EN_submission.zip) · [中文 PDF](OES_ZH.pdf) · [中文 TeX](OES_ZH.tex) · [中文 ZIP](OES_ZH_submission.zip)

[Full before and after text · 中英文图注修改前后全文](CHANGES.md)

Each ZIP contains the manuscript, PDF and all 14 original figures. The Chinese ZIP includes the fonts. Changes relative to 2fcd2e6 are confined to captions 1–10 and 12–14. Figure 11 retains the earlier correction. The plot coordinate 90.5 labels residuals at 90 and 91. The corresponding gap indices are 89 and 90. All nuclear counts are integers.

每个压缩包包含稿件、PDF 和全部 14 幅原图，中文版另含字体。相对 2fcd2e6，仅修改图 1–10、12–14 的图注，保留图 11 已修订的图注。横坐标 90.5 表示 90 和 91 处残差的中点，对应的两个壳隙在 89 和 90 处。核素的中子数和质子数均为整数。

## Verification · 核查

Run `python downloads/submission/20261220_all_figures/verify.py` from the full repository with NumPy and pandas. Extract each submission ZIP and run `tectonic OES_EN.tex` or `tectonic OES_ZH.tex` in its own directory. Independent clean builds reproduced all 37 EN and 33 ZH pages at 108 dpi. The final logs had no missing characters, unresolved references or overfull boxes. REVTeX invokes BibTeX despite the inline bibliography. The intermediate BibTeX warnings do not indicate missing references in the final PDF.

在完整仓库中用上述命令运行核查脚本，需安装 NumPy 和 pandas。分别解压两个投稿包，在各自目录用 Tectonic 编译。独立重编后，英文 37 页、中文 33 页以 108 dpi 渲染逐页一致。最终日志未见缺字、未解析引用或排版溢出。参考文献已写入正文源文件，REVTeX 调用 BibTeX 产生中间警告，最终 PDF 的引用均已解析。

| Figure 图 | Numerical checks | 数值核查 |
|---|---|---|
| 3 | All 8,004 values agree with the AME2026 calculation to within 0.000001 keV. Beyond the color limits in (a–d) are 175/33/191/74 cells. | 全部 8004 个数值与 AME2026 重算结果之差均小于 0.000001 keV。各图超出色标范围的单元依次为 175、33、191、74 个。 |
| 7 | At limits of 5, 10, 20, 50 and 100 keV, 366, 625, 979, 1351 and 1484 pairs remain, out of 1525. | 不确定度上限依次取 5、10、20、50、100 keV，1525 对中分别保留 366、625、979、1351、1484 对。 |
| 8 | All 1857 horizontal values are positive and within 100–5000 keV. | 1857 个横坐标均为正，位于 100–5000 keV 内。 |
| 12 | All 12 signed mass shifts agree at the displayed precision. | 12 个质量变化的符号及取整结果全部一致。 |
| 14 | Verified 360 inputs and 60 weighted sums across four closures. | 核对四个闭壳的 360 个输入和 60 个加权和。 |

The review covered axes, units, labels and definitions in both editions. These tests do not regenerate the artwork, refit every model or repeat every uncertainty analysis.

本次逐图核对中英文版坐标、单位、标记和定义。未重绘原图，未重新拟合所有模型或重复全部不确定度分析。
