# OES filter toolkit and paper — version 3 (English package)

17 December 2026 · primary data AME2026 · models WS4, HFB-27, FRDM-2012, BSkG4 · the Chinese package (`OES_v3_ZH.zip`) has identical content.

## Contents

| Folder | What | Formats |
|---|---|---|
| `paper/` | the paper *Same-parity curvature filters of two-nucleon separation energies* (23 pages, 12 figures, 15 tables) | PDF, TeX, DOCX, HTML, MD + `figures/` |
| `factcheck/` | fact-check report: every statement, figure, table, data file and citation with its verification | PDF, TeX, DOCX, HTML, MD |
| `private_report/` | private technical report (for the author only): the complete paper plus all principles, derivations, every check listing, layout audit, full diagnostics, both edition comparisons in full, all AME2020 figures, every numerical macro and the software manual | PDF, TeX, DOCX, HTML, MD + `figures/`, `figures2020/` |
| `manual/` | software manual (code, data, figures, how to change and rebuild) | PDF, TeX, DOCX, HTML, MD |
| `figures/` | all figures as PDF (vector) and 300-dpi PNG: `ame2026/` (paper) and `ame2020/` (comparison) | PDF, PNG |
| `results/` | machine-readable results: AME2026, AME2020, both edition comparisons | JSON, CSV, TeX macros |
| `code/` | the toolkit (`oes/`, `scripts/`, `tests/`, `check/`, `data/`) to regenerate everything | Python, shell |

## Main results (AME2026)

1. R_n^OES(N) = Δ⁽³⁾(N) − Δ⁽³⁾(N−2) exactly. New identities: K = ½[δ₂ₙ(N) − δ₂ₙ(N−1)], Δ⁽⁵⁾ = ¼[Δ⁽³⁾(N−1) + 2Δ⁽³⁾(N) + Δ⁽³⁾(N+1)], and C_Δ = −¼(−1)^N δ²_N δ²_Z ME, so C_Δ,n = (−1)^(N+Z) C_Δ,p.
2. Δ⁽³⁾ rises beyond six of seven closures (95%, robust to the averaging window); after N = 126 the sign depends on the window.
3. For every model the shell curvature K is reproduced best and the odd-nucleon contrast C worst; HFB-27, FRDM-2012 and BSkG4 do worse than zero for C.
4. K and Ā are weakly but robustly anticorrelated: Spearman −0.32 (95%: −0.39 to −0.26), with a fit band and binned medians; mass noise contributes −0.02.
5. The odd-proton quench next to ¹³²Sn and ²⁰⁸Pb (about −400 keV) recovers within a few neutrons, now measured in Sb (¹³⁷,¹³⁸Sb in AME2026) as in Bi.
6. Across AME2016 → 2020 → 2026, the largest filter changes come from ground-state/isomer assignments (¹⁶²Tb, ¹⁴⁵Tb, ⁶⁷Fe, ⁷⁵Zn, ¹¹⁹Pd). The AME2020 rare-earth signal was the ¹⁶²Tb assignment. Two of three remaining candidates lie at N − Z = 2.

## Verification

- 96/97 fact checks pass on AME2026 and on AME2020. The one NOT ROBUST item (N = 126) is reported as such.
- 15/15 identity tests pass.
- The 24 paper figures (English and Chinese) and the 22 AME2020 comparison figures report 0 layout issues.
- The four model tables reproduce their published accuracies on the same 2457 AME2020 masses.

## Rebuild

See `manual/` §2. In short: `code/scripts/run_all_v3.sh`, then `make_figures.py`, `make_v3_macros.py`, `make_tables*.py`, `build_v3.sh en|zh`, `build_reports_v3.sh en|zh`, `build_private_v3.sh en|zh`.
