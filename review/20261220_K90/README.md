# Figure 11 and the two v3 reports

**20 December 2026** · [Figure with numbered cells](K90_centres.pdf) · [130 values and uncertainties](centres.csv) · [English and Chinese caption patch](Fig11.patch)

| Updated English report | PDF | TeX | Markdown | Word |
|---|---|---|---|---|
| Detailed technical report | [PDF](private_report_v3_en.pdf) | [TeX](private_report_v3_en.tex) | [MD](private_report_v3_en.md) | [DOCX](private_report_v3_en.docx) |
| Fact check | [PDF](factcheck_report_v3_en.pdf) | [TeX](factcheck_report_v3_en.tex) | [MD](factcheck_report_v3_en.md) | [DOCX](factcheck_report_v3_en.docx) |

![Signed columns, half-integer box centres and Ba and Sm sections](K90_centres.png)

At the cell centred at 90.5, the two residuals have indices 90 and 91. The gaps have indices 89 and 90. The six input masses span 87 through 92. The residual midpoint is 90.5 and the gap and mass midpoints are both 89.5. The previous captions incorrectly associate this box with the following gap pair.

**图 11 复核。** 横轴标记相邻两个残差的中点。中心为 90.5 的格子由中子数 90 和 91 处的残差相加得到，等于 90 和 89 处双中子壳隙之差的一半。六个输入质量覆盖 87 至 92，中点为 89.5。虚线位于两个格子的边界。原中英文图注均把壳隙区间向右错移了一个中子。修订图给出半整数刻度，格内为取整到 keV 的数值。原投稿包未改动。

## What changed

- In the [19 December manuscript](https://github.com/gezhuang0717/OES_202612/tree/e5b58e24ab327c5958cd2199029f6633ed4414db/Literature), see [EN definition](../../Literature/EN/OES_EN.tex#L253), [EN caption](../../Literature/EN/OES_EN.tex#L1287), [ZH definition](../../Literature/ZH/OES_ZH.tex#L254) and [ZH caption](../../Literature/ZH/OES_ZH.tex#L1283). The baseline PDFs show Fig. 11 on English p. 28 and Chinese p. 26. The submitted-source candidates in [downloads/submission](../../downloads/submission) share the caption defect. No journal submission is implied.
- The [replacement](K90_centres.pdf) keeps the plotted coordinate and data, prints all 130 central estimates rounded to keV, and labels the actual endpoints of the colour scale. The full values in [centres.csv](centres.csv) include gap endpoints, span, midpoint, diagonal uncertainty and available full uncertainty. Blank means incomplete covariance. [Neighbour test](shift_test.csv) gives the consequence of a literal reading of the old caption for 117 matched pairs.
- The longer [English v3 source](../../history/drive_originals_20261217/OES_v3_EN) matches the standalone archived PDFs and includes the filter comparison and thesis survey. This is the base of both updated reports. The shorter bilingual archive is preserved. The new front sections cover Fig. 11 of the later paper. The historical body retains its original numbering, fit choices, review status and citations. Two prose descriptions of K now include the half factor. The B7 fact-check table restores the original Markdown evidence lost when absolute-value bars were interpreted as cell delimiters. Display equations were reflowed for Word.
- The [baseline test record](checks.txt) covers the original figures and ZIPs. [Open citations](../../Literature/evidence/full_text/outstanding.csv) are outside this numerical check. No full v3 model refit or new literature clearance is claimed.

## Reproduction

Use a checkout containing this directory, the pinned scientific inputs above and the unmodified v3 archive. Run the commands here. Tested with Python 3.12.16, NumPy 2.3.5, pandas 2.2.3, Matplotlib 3.10.8, PyMuPDF 1.26.6, python-docx 1.2.0, Pandoc 3.1.11.1 and XeLaTeX with the original article classes, DejaVu, Latin Modern and TeX Live packages. The old vector figures and Markdown images are included in figures and figures2020. Build in a working copy because this regenerates files.

```bash
python audit.py
python shift_test.py
python plot.py
python verify_plate.py
python build.py
for file in private_report_v3_en.tex factcheck_report_v3_en.tex
do
  for pass in 1 2 3 4
  do
    xelatex -no-shell-escape -halt-on-error -interaction=nonstopmode "$file" || exit 1
  done
done
```

The audit checks for the known baseline error. If the manuscript has since changed, pass an absolute path to the baseline checkout as the first argument to audit.py and plot.py. The independent calculation uses the saved AME2026 mass table and the archived AMDC covariance blocks. It does not independently reconstruct the AMDC adjustment. The reports can also be compiled directly from their TeX files here.

## Manuscript handoff

The replacement and patch form a single candidate. In a separate manuscript working tree, check the patch with `git apply --check review/20261220_K90/Fig11.patch` from the repository root. Applying it changes only the two captions. For a submission build, pair that change with K90_centres.pdf as K90.pdf in both figure directories, update the plate generator before running any global rebuild, and check the subset Chinese fonts for the new characters. Rebuild and compare the paper PDFs, companion formats and ZIPs before submission. This review leaves those files untouched.
