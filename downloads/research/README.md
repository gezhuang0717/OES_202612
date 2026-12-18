# OES research packages | 研究数据与代码包

Manuscript revision [2281ecb](https://github.com/gezhuang0717/OES_202612/commit/2281ecb5ff679d013a66a6c0399ec68052655c04). Use Literature/EN and Literature/ZH for publication. Older UQ and V45 papers document the analysis history. 论文以 Literature 下的中英文版本为准。UQ 和 V45 保留历史计算过程。

[560 files](files.csv) · [SHA-256](SHA256SUMS) · [Verifier](verify.py) · [Clean replay](replay.log)

| Package | Contents / 内容 |
|---|---|
| [OES_Analysis.zip](https://github.com/gezhuang0717/OES_202612/raw/main/downloads/research/OES_Analysis.zip) | Analysis results, filter code and tests / 分析、滤波代码与测试 |
| [OES_Atlas.zip](https://github.com/gezhuang0717/OES_202612/raw/main/downloads/research/OES_Atlas.zip) | Interactive 3D plots, tables and code / 交互三维图、数据及代码 |
| [OES_Checks.zip](https://github.com/gezhuang0717/OES_202612/raw/main/downloads/research/OES_Checks.zip) | Bibliography, plot corrections, independent AMDC table, audit code and submission ZIPs / 引文、绘图修订、独立质量表、核查代码与投稿包 |
| [OES_Fits.zip](https://github.com/gezhuang0717/OES_202612/raw/main/downloads/research/OES_Fits.zip) | Liquid-drop inputs and fits / 液滴模型输入和拟合 |
| [OES_Models.zip](https://github.com/gezhuang0717/OES_202612/raw/main/downloads/research/OES_Models.zip) | AME, NUBASE, recent masses and four model tables / 质量评价、近期测量和四种模型 |
| [OES_N90.zip](https://github.com/gezhuang0717/OES_202612/raw/main/downloads/research/OES_N90.zip) | Fig. 11, covariance matrix, 130 cells, 13 chains and scripts / 图11、协方差矩阵、130个点、13条链与脚本 |
| [OES_Paper_EN.zip](https://github.com/gezhuang0717/OES_202612/raw/main/downloads/research/OES_Paper_EN.zip) | Current English manuscript and 14 PDF/PNG pairs / 英文定稿及14组图 |
| [OES_Paper_ZH.zip](https://github.com/gezhuang0717/OES_202612/raw/main/downloads/research/OES_Paper_ZH.zip) | Current Chinese manuscript, fonts and 14 PDF/PNG pairs / 中文定稿、字体及14组图 |
| [OES_Predictions.zip](https://github.com/gezhuang0717/OES_202612/raw/main/downloads/research/OES_Predictions.zip) | Filter values, fit errors, model predictions / 滤波结果、拟合误差及模型预言 |
| [OES_Uncertainty.zip](https://github.com/gezhuang0717/OES_202612/raw/main/downloads/research/OES_Uncertainty.zip) | Uncertainty analysis code, figures and earlier UQ paper / 不确定度代码、图与早期稿 |
| [OES_V45.zip](https://github.com/gezhuang0717/OES_202612/raw/main/downloads/research/OES_V45.zip) | Earlier V4.5 benchmark code, results and figures / 早期V4.5基准计算代码、结果及图 |

## Restore and check | 恢复与核验

From this directory run the following with Python 3.12. The verifier uses the standard library. Keep all eleven independent ZIPs together with files.csv, SHA256SUMS and verify.py. Individual archives open separately. Run analysis in a fresh copy since scripts rewrite outputs.

在此目录保留全部11个独立压缩包及清单和核验脚本。单个包可以直接解压。以下命令在新目录核验并恢复全部文件。分析脚本会重新写入结果，请在副本上运行。

```bash
python verify.py restored
cd restored
python -m pip install numpy scipy pandas matplotlib pillow pymupdf python-docx fonttools seaborn
export OPENBLAS_NUM_THREADS=1 MPLBACKEND=Agg
(cd Literature && bash evidence/three_checks.sh)
python Literature/axes/audit_coordinates.py
(cd analysis && python -I tests/test_identities.py && python -I tests/test_appendix.py)
(cd OES3D/N90 && python plate.py && python paired.py && python Cov/propagate.py && python Cov/check.py && python Cov/plot.py)
python Literature/evidence/recheck.py
python Audit/verify.py Audit/mass.mas26 OES3D/N90/Cov/covariance.zip
```

Install Poppler for pdftotext and pdfinfo. The two mass inputs differ in retained digits for four light nuclei. Use Audit/mass.mas26 for the external comparison and LD2026/input/mass_1.mas26 for calculations. Seven paired uncertainties use complete covariance data. Six have bounds.

请安装 Poppler。两个质量文件在四个轻核的保留位数上有差异。独立核查采用 Audit/mass.mas26，计算采用 LD2026/input/mass_1.mas26。七条链的配对量具有完整协方差，六条链给出上下界。

## Plot sources | 作图来源

- Figs. 1, 4, 10, 12–14 — analysis/run.sh, analysis/scripts, atlas.py and endpoint.py.
- Figs. 2, 3, 7 — Literature/axes/figures.py and audit_coordinates.py. To reproduce the final Fig. 3 headings run `cd Literature && python evidence/map_titles.py base` on a copy.
- Figs. 5, 6, 8, 9 — Literature/plots/redraw.py with analysis/results/ame2026.
- Fig. 11 — OES3D/N90/plate.py and Cov. Use the archived Literature figures for the exact submitted artwork. Font and renderer versions can change regenerated layouts.

原稿图件位于 Literature/EN/figures 和 Literature/ZH/figures。作图脚本与原始数据便于复核，字体和渲染环境可能改变排版。此次从干净解压目录重跑了上列核查和图11计算，未重新生成全部历史图件。
