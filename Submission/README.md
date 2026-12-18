# Parity-resolved nuclear mass filters | 按核子数奇偶性分辨的原子核质量滤波器

[English manuscript](EN/OES_EN.pdf) · [中文论文](ZH/OES_ZH.pdf) · [English TeX and figures](../downloads/OES_EN.zip) · [中文源文件及插图](../downloads/OES_ZH.zip)

The two source archives contain the respective manuscript, PDF and all 12 vector figures. Compile OES_EN.tex or OES_ZH.tex inside its folder with Tectonic and REVTeX 4.2. Chinese typesetting uses xeCJK and Noto CJK fonts. Word, HTML and Markdown are reflowed reading copies. The APS PDFs and TeX govern equations, references and layout.

Section II introduces eight quantities by physical question, sign and limitation. Table I gives the stencil sizes and sums of squared weights. The Sn example demonstrates why the shared mass cancels. Sections III and X distinguish changes in evaluation coverage from direct evidence of measurement dates. Table XXI separates fixed historical parameters from refits. The conclusion above N = 126 is sensitive to the window.

## Numerical record

[Main filter values with uncertainties](../UQ/data/filters.csv) · [Calibration](../LD2026/) · [Paired comparisons](../UQ/data/paired.csv) · [Checks of 74 original calculations](evidence/recalculation.csv) · [Synthetic responses](evidence/v6_synthetic.csv) · [Kernel comparisons](evidence/filter_comparison.json) · [Proton maps](evidence/proton.pdf) · [Reference inventory](evidence/references.csv)

From this folder run python check_filters.py with the environment in LD2026/requirements.txt. The independent computation uses the two referenced sibling folders V45 and UQ. It rebuilds 57662 central values, diagonal errors and bounds, including the 10461 accepted AMDC cases. Only the keys with complete covariance receive full errors. The evidence files record the original calculation checks and the fresh comparison, including the scope of each. The 74 checks were rerun from the supplied analysis using the original input tables. They do not independently establish every interpretation or reference.

The source of the text is the paired UQ edition. To regenerate from the repository root, enter Submission and run bash build.sh followed by python audit.py. Requires Python 3.12, Pandoc, Poppler, Tectonic and the fonts specified in the sources. The structural check covers cross-references, bibliography calls, table numbers, displayed equations and contact details. It does not certify external URLs or every source attribution. Prior to submission review author details, declarations and the external literature. No journal submission has been made.

## 中文说明

两份源文件压缩包分别包含对应语言的正文、PDF 和全部 12 幅矢量图。请在解压目录内编译。第二节按物理问题说明八个观测量的名称、符号及适用范围。表一给出核素数与权重平方和。锡同位素实例说明共享质量对误差传播的影响。评价数据新增覆盖不等同于确定首次测量日期。表二十一区分固定文献参数和重新拟合的参数。中子数 126 以上的恢复趋势对窗口选择敏感。

在本目录运行 python check_filters.py 可复核 57662 行中心值、对角标准不确定度和保守上界，并复核 10461 行完整协方差传播结果。运行 bash build.sh 和 python audit.py 可从仓库中的双语底稿重建并检查论文。结构检查不代表已独立核实每篇文献的全部内容。尚未向期刊投稿。
