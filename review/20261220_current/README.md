# OES technical report and fact check

**20 December 2026** · [Manuscript reviewed](https://github.com/gezhuang0717/OES_202612/tree/e5b58e24ab327c5958cd2199029f6633ed4414db/Literature) · [Figure 11](figures/K90.pdf) · [Exact values and uncertainties](../20261220_K90/centres.csv) · [English and Chinese caption patch](../20261220_K90/Fig11.patch)

| English edition | PDF | TeX | Markdown | Word |
|---|---|---|---|---|
| Private technical report, 51 PDF pages | [PDF](private_report_current_en.pdf) | [TeX](private_report_current_en.tex) | [MD](private_report_current_en.md) | [DOCX](private_report_current_en.docx) |
| Fact check, 9 PDF pages | [PDF](factcheck_report_current_en.pdf) | [TeX](factcheck_report_current_en.tex) | [MD](factcheck_report_current_en.md) | [DOCX](factcheck_report_current_en.docx) |

Use these reports for the 19 December manuscript. The technical report opens with three pages of findings, followed by the full English scientific text with 14 figures, 23 tables and 100 references. The fact check covers both language versions. The [v3 editions](../20261220_K90/README.md) serve as historical records only.

## Reading Figure 11

The box at 90.5 sums the residuals at 90 and 91. It measures half the change in two-neutron gap from 89 to 90. The dashed line at 90 is a cell boundary. Both original captions place the gap interval one neutron too high. The values and the ±520 keV colour scale pass the independent check. The new plate labels each cell to the nearest keV. Hatching indicates missing inputs.

![Figure 11 with explicit cell centres, signed values and sections for Ba and Sm](figures/K90.png)

The technical report contains the corrected plate and caption. The original manuscripts and [submission packages](../../downloads/submission) are unchanged. Apply the caption and plate together before producing new submission files. See the [original vector and covariance audit](../20261220_K90/README.md) and [one-column displacement test](../20261220_K90/shift_test.csv).

本次以 12 月 19 日的中英文论文为准。图 11 中，90.5 是残差指标 90 和 91 的中点，格内数值为双中子壳隙从 89 到 90 变化量的一半。130 个有效格点及 ±520 keV 色标均通过复算。技术报告已更正图注并标出格内数值。原论文和投稿压缩包保持原样，投稿前需同步替换图及中英文图注。旧版 v3 仅供追溯。

## Verification records

- [Independent calculations](results.txt) and [29 filter groups](filter_checks.csv) cover 57,662 overlapping observations. The largest absolute deviation in the two models’ reported rms values is below 0.000001 keV.
- [Matched closure windows](closure_checks.csv) and [exponent fits](exponents.csv) separate chain resampling, fitted errors and transfer to the 146 additional nuclei. See also the [original bootstrap log](../../downloads/research/replay.log), [model fits](../../LD2026/README.md) and [exponent study](../../LD2026/exponent/README.md).
- [Coverage](../../coverage148/README.md) records 148 additions, against 142 in the evaluation prose. The analysis retains 146 after the neutron and proton cuts and 145 for the common four-model comparison. The origin of the difference of six remains unresolved.
- [Citation register](citation_checks.csv) maps all 318 uses in each language to the [source review](../../Literature/evidence/full_text/README.md). Thirteen uses of ten references still require original passages. One further occurrence has partial support. Matching a key and line number does not verify its scientific claim.
- [Layout checks](validation.txt) cover every PDF page and the LibreOffice rendering of both Word files. [SHA-256 checksums](SHA256SUMS) cover reports, scripts, records and the new plate. [Git blob IDs](figure_blobs.txt) identify all 28 figure files.

## Reproduction

Use a checkout containing this review. The calculation reads the pinned manuscript, input masses and evidence tables from the repository. The source conversion expects the original Figure 11 caption and the companion English DOCX and Markdown files. The calculation scripts do not change the manuscript. Run the following in this directory before editing the sources.

```bash
set -e
sha256sum -c SHA256SUMS
python -m pip install numpy pandas scipy python-docx pymupdf
OPENBLAS_NUM_THREADS=1 python recalculate.py > replay.txt
python parts.py
python compose.py
python word.py
python factcheck.py
for file in private_report_current_en.tex factcheck_report_current_en.tex
do
  for pass in 1 2 3
  do
    xelatex -no-shell-escape -halt-on-error -interaction=nonstopmode "$file"
  done
done
```

The build also uses Pandoc and XeLaTeX with the LaTeX extra packages and Latin Modern fonts. For a PDF-only build use the final loop with the supplied TeX files, technical_review.tex and figures directory. Binary metadata and last-digit rounding may differ after rebuilding. The text interprets the pinned calculation and must be reviewed if inputs change.

For a separate replay of the cell calculations, use audit.py, shift_test.py, plot.py and verify_plate.py in the [Figure 11 directory](../20261220_K90/README.md). The build.py in that directory belongs to v3. It plays no role in this edition.
