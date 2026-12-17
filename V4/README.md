# OES V4 — parity-resolved finite-difference diagnostics

## Start here (2026-12-17)

This is the revised research paper after independent V3 review. The previous data and actual original manuscripts are preserved unchanged in the original archive. V4 replaces unsupported causal/discovery assertions with finite-difference diagnostics, parity-aware analysis, common-support benchmark and covariance coverage. No submission is made.

| Content | English | 中文 |
|---|---|---|
| Manuscript, all five formats | [paper](EN/paper/) | [论文](ZH/paper/) |
| Clean APS source, PDF and editable companions | [APS submission folder](EN/APS_submission/) | [中文 REVTeX 参考稿](ZH/APS_submission/) |
| Clean scientific supplemental material | [Supplement](EN/APS_submission/supplement/) | [补充材料](ZH/APS_submission/supplement/) |
| Critical revision disposition and reproducibility manual | [Report](EN/revision_report/) | [审查修订与手册](ZH/revision_report/) |
| Publication figures (PDF/PNG) | [Figures](figures/EN/) | [图](figures/ZH/) |

The English clean manuscript uses real REVTeX 4.2 PRC reprint formatting, compiled with Tectonic. Chinese is a translated scientific reference edition, not the language intended for APS submission. The regular PDFs were rendered from the editable Word versions; TeX and Markdown contain the same scientific content. The clean APS PDF is typeset from the clean .tex source. Clean supplements do not include confidential criticism. The revision report records unresolved scientific limitations.

## Research data and execution

* [analysis](analysis/): Python 3.12 environment requirements, independent mass verification, numerical analysis/plotting, official covariance propagation, document build.
* [results](results/): CSV tables plus logs, summary and coverage. Results are in keV where indicated; no missing covariance is set to zero.
* [source_verification](source_verification/): provenance, official covariance archive and independently retrieved rounded mass table.
* [original Drive archive](../history/drive_originals_20261217/): complete original files, exact original paths and data.
* [prior audit and report](../review/20261217_v3_independent_audit/): independent numerical verification and full critical referee report in five formats.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r V4/analysis/requirements.txt
python V4/analysis/verify_official_mass.py
python V4/analysis/analyze_v4.py
python V4/analysis/covariance_v4.py
```

For document generation, install Pandoc, lxml, Noto CJK fonts, LibreOffice and Tectonic (or a full TeX Live installation with REVTeX and XeLaTeX). Run `python V4/analysis/build_documents.py` from the root to rebuild HTML/DOCX/TeX/clean Markdown. Compile from each APS submission folder, for example:

```bash
cd V4/EN/APS_submission
tectonic --keep-logs OES_V4_APS_clean_EN.tex
```

For Chinese use `tectonic --keep-logs OES_V4_APS_clean_ZH.tex` in the corresponding folder with the specified Noto CJK system font. Use LibreOffice `--headless --convert-to pdf --outdir . *.docx` from each regular manuscript, supplement, revision-report or referee-report folder. The actual compilation reports and validation are recorded in [validation](VALIDATION.md).

The final publication recommendation is PRC-style methods/benchmark, subject to author review and remaining evidence. A public DOI archive, BSkG5 benchmark, genuinely held-out predictions, secondary/cross-edition covariance and individual assignment verification remain open. No unique physical decomposition or new-physics discovery is asserted.
