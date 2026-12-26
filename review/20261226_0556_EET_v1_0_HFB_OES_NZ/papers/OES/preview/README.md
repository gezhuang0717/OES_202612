# Review copies | 评阅稿

## English

The two proposed TeX files contain the full main-version text and original graphics references. The 44 textual substitutions use exactly the changes in the 12-file source patch. Original figures and fonts remain external dependencies. Retain the accompanying source patch as the editable correction. The preview does not regenerate the second uncertainty notation.

Run `python render.py /path/to/OES_202612` at commit `d7da0a7b610e316b661a9ac06f13584e1cd0ac9d` to recreate these files without modifying the checkout. The script confirms that reversing the proposed patch on all source changes restores the 12 exact original files. It applies the corresponding literal changes to the two already assembled TeX manuscripts. This avoids redoing figures or statistics. No scientific tables or equations are regenerated. The previews preserve all 48 original figure references and contain two new in-text references to S33 and S34 per language. The only removed decimal is the former 0.1 MeV claim. The 1,454 decimal and uncertainty tokens per language agree by the project's comparison rule.

The text-only PDFs are for reading wording, formulas, tables and captions. Every graphic is replaced by a labeled box, so pagination differs from a submission PDF. The separate `text_preview.py` applies this display change in a temporary directory, adds a title warning, uses system Noto CJK fonts and disables the REVTeX table compatibility hook to work with the installed array package. It runs pdfLaTeX and XeLaTeX three times with shell escape disabled. This display workaround leaves the proposed TeX and manuscript source patch unchanged. For a submission build, use the project's own toolchain and figures, rebuild the Chinese subset fonts to include 档 and 滞, and inspect the resulting pages. The later [illustrated build](../illustrated/README.md) is available separately. The full project pipeline was outside this text check.

## 中文

两个 TeX 文件包含主版本的完整文字及原图引用。44 处文字替换与 12 个源文件的修改补丁完全对应。原图及字体仍需使用原项目中的文件。后续修改以源文件补丁为准。本预览未重建另一种不确定度写法的版本。

在提交 `d7da0a7b610e316b661a9ac06f13584e1cd0ac9d` 上执行 `python render.py /path/to/OES_202612` 可复现预览，程序不会修改本地项目副本。它检查全部源替换经逆向应用补丁后能否按字节复原 12 个原始文件，再对两份已组装好的 TeX 原稿实施相同文字替换，无需重画图或重算统计量。科学数据表和方程均保持原样。每个版本保留原有 48 个图件引用，正文新增对 S33、S34 的引用各一处。仅删除原文关于 0.1 MeV 足以区分模型的笼统论断。按项目规则核对，中英文各 1,454 个小数及不确定度标记完全一致。

文字评阅版 PDF 供阅读正文、公式、表格和图注。所有图件均以注明名称的方框代替，分页与投稿稿件不同。`text_preview.py` 在临时目录实施上述显示调整、加入标题提示、采用系统 Noto CJK 字体，并关闭 REVTeX 表格兼容钩子以适应已安装的 array 宏包。程序关闭 shell escape，分别执行三轮 pdfLaTeX 和 XeLaTeX。显示调整没有改动上述 TeX 稿或源补丁。正式投稿前请使用项目原有工具链和图件，重新生成含“档”和“滞”的中文字体子集，检查完整稿件各页。后续另行完成了[双语含图评阅稿](../illustrated/README.md)。本项文字核查未运行原项目的完整流程。

## Validation | 验证

- EN 51 pages and ZH 44 pages. Each contains 48 explicit graphic omissions. Both title pages were visually inspected. The text contains the revised lag statement in both languages.
- Final logs show no missing glyphs, undefined citations or references, or overfull boxes. There were 14 EN and 8 ZH underfull warnings. The single Chinese “undefined” log match concerns an unavailable italic font shape. XeLaTeX substituted the normal face.
- 英文 51 页、中文 44 页，每版均明确标示 48 处图件省略。已目视核对两版首页并检查修改后的滞后相关表述。
- 最终日志均未发现字符缺失、引用未定义或内容超出版心。英中分别有 14 和 8 条排版间距较松的警告。中文日志中唯一的 undefined 指缺少斜体字形，由 XeLaTeX 以常规字体替代。
