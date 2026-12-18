# Nuclear mass filters | 核质量滤波器
 
See Literature/evidence/uncertainties.md, contrast.csv and chains_u.csv for shared-mass uncertainty propagation. See contrast_check.py for the calculation. 共用质量的不确定度传播详见上述说明与数据表。

## 2026-12-19

See Literature/evidence/sequence.md and equations.csv after extraction. Run bash three_passes.sh after compilation. The three audit logs are in logs/.

解压后见 Literature/evidence/sequence.md 和 equations.csv。三轮核验记录位于 logs 目录。

## Reproduce the 14 figures and both papers | 复现全部14幅图及中英文稿

One download contains the papers, figure generators, saved numerical inputs, original model tables, uncertainty analysis, and independent checks. The ZIP files inside are separate subject packages. No other research archive is needed. The latest manuscripts are Literature/EN/OES_EN.pdf and Literature/ZH/OES_ZH.pdf in the restored directory. The V45 and UQ papers are historical benchmarks.

下载一次即可取得论文、绘图程序、数值输入、模型表、不确定度分析及独立核查材料。内部各压缩包按主题组织，无需另行下载。恢复后以 Literature/EN 和 Literature/ZH 为当前定稿，V45、UQ 为历史基准。

### Linux, Python 3.12

Use Bash with zip, Poppler (pdftotext, pdfinfo, pdffonts, pdftocairo), Inkscape, Pandoc, Tectonic, DejaVu Sans and Noto CJK. On Debian or Ubuntu install fonts-noto-cjk and fonts-dejavu-core. Tectonic needs a TeX bundle, fetched on first use unless already cached. Run from this directory. The output folder restored must be new or empty.

在 Linux 下安装以上工具和字体。Tectonic 首次运行需下载或预先缓存 TeX 依赖包。请在当前目录执行下列命令，输出目录 restored 应为空或尚未创建。

```bash
python -m pip install -r requirements.txt
bash reproduce.sh
```

For verification and extraction alone use `python verify.py restored` with the standard library. If already extracted, use `cd restored && bash rebuild.sh`. With a warm TeX cache set `TECTONIC_OPTIONS=--only-cached`. For plots alone run `bash figures.sh && python gather.py && (cd Literature && python outline.py)` from the restored root on a fresh extraction. The full build also regenerates the TeX PDFs, Word, HTML, Markdown and submission archives. The drawing comparison uses PDF rendering at 144 dpi. PNG dimensions may differ from earlier preview images.

仅核验与解压时，运行 `python verify.py restored`。解压后运行 `cd restored && bash rebuild.sh`。原始输出图保存在 Literature/EN/figures 与 Literature/ZH/figures。脚本读取存档数据重绘全部图件，复核拟合和协方差。历史模型表是输入数据。早期预览 PNG 与新版 PNG 的像素尺寸可能不同。

### Reading the results | 结果与核查

- Literature/evidence/order.csv records all first references and caption pages. Literature/evidence/audit.log contains the manuscript tests.
- logs/embedded.txt verifies the drawing stream of every placed figure against the source PDF on its caption page. logs/figure_comparison.csv compares the submitted graphics with a clean regeneration. Compare another restored tree with `python compare.py /path/to/previous/root` in a working copy.
- check_zr.py tests all 72 affected mass-filter rows, their errors and extrapolation flags. The AME2026 inputs are documented in Literature/evidence/Zr80.md. The AME2026 private communication is identified by its published evaluation code 26Er.A.
- The seven complete paired covariance results and six bounded results are distinguished in OES3D/N90/Cov/chains.csv. Unknown covariances are not set to zero.
- 第II节先定义并推导分离能残差，再解释物理意义。式（5）给出定义，式（7）给出质量差分，式（9）联系三点指标。图1在其所含滤波器定义之后引入。
- ⁸⁰Zr 仅采用 AME2026 评价值。72 行相关结果已核验。图11中7条链的配对量具有完整协方差，另外6条链保留上下界。

### Data and notation | 数据与符号

- Fig. 2(c) uses 5000 joint chain draws for both scores. The whiskers describe resampling variability. See Literature/axes/fig2c.csv and bootstrap_scores.py in the same folder.
- Fig. 14 lists 60 fixed-Z chains. Literature/evidence/fig14_inputs.csv contains 360 mass inputs and weights. The corresponding fig14_chains_keV.csv gives measured and model results in keV. Blank full entries indicate unavailable covariance propagation.
- Table XXIII uses 5000 chain resamples for rms errors with fixed coefficients. The coefficient covariance uses 1000 refits. Run python history_check.py to verify both languages against the archived predictions.
- Fig. 12 and Tables XIX–XX use the AME2020 and AME2026 mass tables. NUBASE supplies spin and parity. Earlier exploratory v5/v6 JSON summaries are historical. The current edition comparison uses analysis/results/compare_2020_2026/screen.csv and analysis/edition_check.py. To regenerate the screen from analysis, run the following command.

    python -I scripts/compare_editions.py --old ../LD2026/input/mass_1.mas20 --new data/ame2026/mass_1.mas26 --old-label AME2020 --new-label AME2026 --theory-dir data/raw --out results/compare_2020_2026

图 14 每个点使用同一元素的六个同位素。输入表给出质量过剩、不确定度和权重，结果表中的空白表示缺少完整协方差。表 XXIII 采用固定系数的 5000 次整链重抽样，系数协方差另用 1000 次重新拟合计算。图 12 和表 XIX、XX 的质量来自两版 AME，自旋宇称来自两版 NUBASE。早期分析摘要仅供追溯。
