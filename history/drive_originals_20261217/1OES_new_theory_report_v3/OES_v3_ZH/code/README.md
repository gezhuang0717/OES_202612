# OES filter toolkit (v2.0.0, 2026-12-17)

Exact same-parity curvature mass filters (Δ⁽³⁾, R, R^OES, K, Ā, G_OES, C, C_Δ) over the whole chart of nuclides, model comparison against WS3, HFB-26, FRDM-1995 and BSkG3, and a paper built in PDF, LaTeX, DOCX, HTML and Markdown from the same code.

```bash
bash scripts/build_paper.sh                                   # AME2020
bash scripts/build_paper.sh data/raw/nubase_1.mas26 AME2026   # once the AME2026 file is in data/raw/
```

| Where | What |
|---|---|
| `paper/build/` | `oes_paper.pdf`, `.tex`, `.docx`, `.html`, `.md` and `figures/` |
| `manual/` | `MANUAL.md` (plus `.pdf` and `.html`): code and plotting manual |
| `figures/` | 10 figures as vector PDF and 300 dpi PNG |
| `results/` | all numbers (`results.json`, `numbers.tex`, CSVs) and run/test logs |
| `VALIDATION_REPORT.md` | what was checked, how, and what was not |
| `CHANGELOG.md` | iterations and the decisions in each |

**Status.**

- Analysis on AME2020; AME2026 not yet run (host not reachable from the build environment).
- 9/9 algebra tests pass.
- Figures, PDF and DOCX were inspected visually.
- References marked in the paper as from memory still need checking before submission.
