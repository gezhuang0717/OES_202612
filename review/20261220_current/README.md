# OES technical report and fact check

**20 December 2026** · [Manuscript reviewed](https://github.com/gezhuang0717/OES_202612/tree/e5b58e24ab327c5958cd2199029f6633ed4414db/Literature) · [Figure 11](figures/K90.pdf) · [Exact values and uncertainties](../20261220_K90/centres.csv) · [English and Chinese caption patch](caption_only.patch)

| English edition | PDF | TeX | Markdown | Word |
|---|---|---|---|---|
| Private technical report, 51 PDF pages | [PDF](private_report_current_en.pdf) | [TeX](private_report_current_en.tex) | [MD](private_report_current_en.md) | [DOCX](private_report_current_en.docx) |
| Fact check, 9 PDF pages | [PDF](factcheck_report_current_en.pdf) | [TeX](factcheck_report_current_en.tex) | [MD](factcheck_report_current_en.md) | [DOCX](factcheck_report_current_en.docx) |

Use these reports for the 19 December manuscript. The technical report opens with three pages of findings, followed by the full English scientific text with 14 figures, 23 tables and 100 references. The fact check covers both language versions. The [v3 editions](../20261220_K90/README.md) serve as historical records only.

## Reading Figure 11

The box at 90.5 sums the residuals at 90 and 91. It measures half the change in two-neutron gap from 89 to 90. The dashed line at 90 is a cell boundary. Both original captions place the gap interval one neutron too high. The values and the ±520 keV colour scale pass the independent check. Both neutron and proton numbers are integers. The horizontal label is the midpoint of two residual indices. Hatching indicates missing inputs.

![Figure 11 with original artwork and sections for Ba and Sm](figures/K90.png)

The [new submission files](../../downloads/submission/20261220_caption_only/README.md) keep every original figure. Only the Figure 11 caption changed. The historical numbered plate and its earlier proposed patch are superseded. The [values](../20261220_K90/centres.csv) and [displacement test](../20261220_K90/shift_test.csv) still apply.

中英文稿仅更新图 11 的图注，保留原图。中子数和质子数均为整数。90.5 是残差指标 90 和 91 的中点，对应双中子壳隙从 89 到 90 变化量的一半。旧版标数字的图及配套图注不用于投稿。

## Verification records

- [Independent calculations](results.txt) and [29 filter groups](filter_checks.csv) cover 57,662 overlapping observations. The largest absolute deviation in the two models’ reported rms values is below 0.000001 keV.
- [Matched closure windows](closure_checks.csv) and [exponent fits](exponents.csv) separate chain resampling, fitted errors and transfer to the 146 additional nuclei. See also the [original bootstrap log](../../downloads/research/replay.log), [model fits](../../LD2026/README.md) and [exponent study](../../LD2026/exponent/README.md).
- [Coverage](../../coverage148/README.md) records 148 additions, against 142 in the evaluation prose. The analysis retains 146 after the neutron and proton cuts and 145 for the common four-model comparison. The origin of the difference of six remains unresolved.
- [Citation register](citation_checks.csv) maps all 318 uses in each language to the [source review](../../Literature/evidence/full_text/README.md). Thirteen uses of ten references still require original passages. One further occurrence has partial support. Matching a key and line number does not verify its scientific claim.
- [Layout checks](validation.txt) cover every PDF page and the LibreOffice rendering of both Word files. [SHA-256 checksums](SHA256SUMS) cover reports, scripts, records and the original Figure 11 PDF. [Git blob IDs](figure_blobs.txt) identify all 28 figure files.

## Reproduction

Use a checkout containing this review. The calculation reads the pinned manuscript, input masses and evidence tables from the repository. The source conversion expects the original Figure 11 caption and the companion English DOCX and Markdown files. The calculation scripts do not change the manuscript. Run the following in this directory before editing the sources.

```bash
set -e
sha256sum -c SHA256SUMS
python -m pip install numpy pandas scipy python-docx pymupdf
OPENBLAS_NUM_THREADS=1 python recalculate.py > replay.txt
python verify_twice.py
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

The second numerical check uses decimal arithmetic and compares two independent definitions of K. It also checks the submission archives against the originals. The original source register still flags 13 uses for full-text review. The [Bollen abstract](https://pubmed.ncbi.nlm.nih.gov/16712152/) and [Fu abstract](https://pubmed.ncbi.nlm.nih.gov/42628046/) support the specific precision and instrument examples. The earlier report generation scripts in the v3 folder are historical.
