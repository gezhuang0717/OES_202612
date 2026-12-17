---
title: "OES filter toolkit -- manual (version 3)"
subtitle: "Code, data, figures and documents of the paper on same-parity curvature filters"
date: "2026-12-17"
toc-title: "Contents"
---

# 1. What the toolkit does

The toolkit computes linear mass filters (exact finite-difference kernels on mass excesses) over the whole chart of
nuclides, compares them with mass models and between mass-evaluation editions, and produces every number, table and
figure of the paper, in English and in Chinese.

| Filter | Code name | Masses | Measures |
|---|---|---|---|
| Δ⁽³⁾ | `D3` | 3 | odd–even indicator (pairing + mean field) |
| R | `R` | 4 | curvature residual of S₂ₙ (central third difference) |
| R^OES | `Roes` | 4 | Δ⁽³⁾(N) − Δ⁽³⁾(N−2) |
| K | `K` | 5 | shell curvature, free of odd–even staggering; K = ½[δ₂ₙ(N) − δ₂ₙ(N−1)] |
| Ā | `Abar` | 5 | odd–even gradient, free of curvature |
| G_OES | `G` | 8 | curvature of Δ⁽³⁾ |
| C_Δ | `CD` | 9 | odd-nucleon quenching; = −¼(−1)^N δ²_N δ²_Z ME |
| C | `C` | 12 | odd-nucleon contrast of the gradient; C = C_Δ(N) − C_Δ(N−2) |

Every filter exists for neutrons (`axis="n"`, along isotopic chains) and protons (`axis="p"`, along isotonic chains).

# 2. Quick start

```bash
pip install --break-system-packages numpy scipy pandas matplotlib      # Python 3.9+
./scripts/run_all_v3.sh          # tests, analysis of AME2026 and AME2020, diagnostics, fact checks, edition comparisons
/tmp/render.sh                   # or: the two make_figures.py commands of Sec. 6 (English and Chinese figures)
python3 -I scripts/make_v3_macros.py --root . --out paper_v3/numbers_v3.tex --json results_ame2026/v3_facts.json
for L in en zh; do
  python3 -I scripts/make_tables.py    --results results_ame2026 --out paper_v3/tables_$L --lang $L
  python3 -I scripts/make_tables_v3.py --facts results_ame2026/v3_facts.json --out paper_v3/tables_$L --lang $L
done
cp results_ame2026/numbers.tex paper_v3/numbers.tex
./scripts/build_v3.sh en; ./scripts/build_v3.sh zh                  # paper: pdf, tex, docx, html, md
./scripts/build_reports_v3.sh en; ./scripts/build_reports_v3.sh zh  # fact-check report: same five formats
```

Everything takes about 15 minutes on two cores. Outputs go to `results*/`, `figures_v3*/`, `paper_v3/` and
`deliver_v3/<lang>/`. Run every Python script with `python3 -I` (isolated mode), from the toolkit root.

# 3. Data

| File | Content | Source |
|---|---|---|
| `data/ame2026/mass_1.mas26` | AME2026 masses, unrounded (primary) | AMDC, supplied by the author |
| `data/ame2026/nubase_1.mas26` | NUBASE2026 (rounded; used for the rounding test) | idem |
| `data/raw/2020_nubase_4.mas20.txt` | NUBASE2020, i.e. AME2020 ground states (rounded) | nucleardatapy 1.0.2 |
| `data/raw/2016_nubase2016.txt` | NUBASE2016, i.e. AME2016 ground states (rounded) | nucleardatapy 1.0.2 |
| `data/raw/2014-WS4-RIPL4.dat` | WS4 (without RBF correction) | RIPL-4, github.com/IAEA-NDS/RIPL-4, commit 9fab0be |
| `data/raw/2013-HFB27-RIPL4.dat` | HFB-27 | RIPL-4 |
| `data/raw/2012-FRDM-RIPL4.dat` | FRDM-2012 | RIPL-4 |
| `data/raw/2025-BSkG4.txt` | BSkG4 | nucleardatapy 1.0.2 |

SHA-256 hashes are in `data/README.md` and in the fact-check report. The model set is defined in one place,
`oes.data.THEORY_FILES`; to use another table, add it to `data/raw/` and to that dictionary (the reader recognises
RIPL-4 fixed-width files, nucleardatapy `Z N Mexp Mth ...` files and plain `Z N M` files from their header).
**Use the newest table of each model family**: the v3 set is WS4, HFB-27, FRDM-2012 and BSkG4. HFB-30–32 and BSkG5
are newer but were not obtainable offline; add them here when available and re-run everything.

## 3.1 A new mass evaluation

`oes.data.read_any(path)` recognises AME `mass_1` files (unrounded; preferred) and NUBASE files. For a new edition,
run `run_analysis.py --mass <file> --edition <name> --out <dir>`, then `compare_editions.py` against the previous
edition. Nothing else needs to change.

# 4. The package `oes`

## 4.1 `oes/data.py`

- `read_ame_mass1(path)`, `read_nubase(path)`, `read_any(path)` → `{(Z, N): Entry(me, sigma, extrapolated)}`
  (mass excess and uncertainty in keV; `extrapolated` is True for `#` values).
- `read_theory(path)` → same dictionary for a model table (sigma = 0).
- `THEORY_FILES`, `MAGIC`, `ME_NEUTRON`, `ME_HYDROGEN`.

## 4.2 `oes/filters.py`

- Kernel functions `k_D3, k_R, k_Roes, k_K, k_Abar, k_G, k_CD, k_C (Z, N, axis)` return
  `{(dZ, dN): weight}` on mass excesses; `FILTERS` maps the code names to them.
- `evaluate(table, Z, N, kernel, cov=None)` → `(value, sigma, measured)`; `sigma` is the exact propagation
  √(Σ w²σ²) (or wᵀCw with a covariance matrix `cov`); `measured` is False if any mass is extrapolated or missing.
- `kernel_norm2(kernel)` (Σw²), `frequency_response(kernel, k)`.

To add a filter: write `k_new(Z, N, axis)` returning its weights, add it to `FILTERS`, and add a test in
`tests/test_identities.py`. `run_analysis.py` then evaluates it everywhere.

## 4.3 `oes/stats.py`

`chain_bootstrap(values, groups, stat, n_boot, seed)` resamples whole chains (blocks) with replacement and returns
the statistic's distribution; `explained_variance(exp, model)`; `rms(x)`.

## 4.4 `oes/plotstyle.py` and `oes/layoutcheck.py`

- `use_style()`, `panel_label(ax, "(a)")`, `OKABE` colours, `MODEL_COLORS`, `chart_map(...)` (nuclide-chart maps).
- `nuclide_label(Z, N, filt, axis)` → e.g. `$^{66}$Fe $\bar A_n$`.
- `place_labels(ax, [(x, y, text), ...])`: collision-aware labels. Candidate positions on rings around each point
  are scored by the data markers and lines under the text, crossing of reference lines, leaving the axes, and
  overlap with the legend or other labels; up to ~2·10⁵ combinations are searched jointly. Call after
  `tight_layout`.
- `save(fig, stem)` writes `stem.pdf` and a 300-dpi `stem.png` and first runs `layoutcheck.audit(fig)`, which
  reports text–text overlaps (true rotated boxes), text over data, legends over data and fonts below 6 pt into
  `layout_report.json` next to the figure. A clean figure has an empty list. Exempt an artist with
  `artist.set_gid("layout-ok")`.

# 5. Analysis scripts and their outputs

| Script | Arguments | Writes |
|---|---|---|
| `run_analysis.py` | `--mass --theory-dir --out --edition` | `filters_long.csv` (every filter value, σ, measured flag, model values), `results.json`, `numbers.tex`, `post_closure.csv`, `model_rms.csv`, `anomalies_G.csv`, `chains.csv`, pairing-law fits with 95% bootstrap bands |
| `diag_KA.py` | `--results --raw --mass` | `diag_KA.json`: K–Ā tests (parity, A bins, transitional regions, chains, chain-shift null, synthetic control, models), Theil–Sen fit with 95% band, binned medians, noise-induced correlation |
| `factcheck.py` | `--results --raw [--mass]` | `factcheck.json`, `factcheck_log.txt`: 97 checks, ways A/B/C |
| `compare_editions.py` | `--old --old-label --new --new-label --theory-dir --out` | `mass_diff.csv`, `filter_diff.csv`, `screen.csv`, `summary.json`, `headline.json` |
| `make_v3_macros.py` | `--root --out --json` | `numbers_v3.tex` (LaTeX macros) and `v3_facts.json` |
| `make_tables.py`, `make_tables_v3.py` | `--lang en|zh` | LaTeX tables with identical numbers in both languages |
| `make_factcheck_report.py` | `--lang --aux --out` | fact-check report (Markdown) |
| `run_all_v3.sh` | – | runs the analysis chain for AME2026 and AME2020 in parallel |
| `build_v3.sh LANG`, `build_reports_v3.sh LANG` | `en` or `zh` | paper and report in PDF, TeX, DOCX, HTML, MD |

Definitions used by `compare_editions.py`: a mass is *revised* if it moved by > 3σ_old and ≥ 0.5 keV; a filter value
carries *new information* if it is clean in the new edition and not in the old one; its *old systematics* is the
old-edition value built from extrapolated masses; z_sys = (new − old)/√(σ_new² + σ_old²); a *candidate* has
|z_sys| > 2 and is missed by all four models in the same direction with min|z_m| > 1.

# 6. Figures

```bash
python3 -I scripts/make_figures.py --results results_ame2026 --out figures_v3    --lang en \
        --compare results/compare_2020_2026,results/compare_2016_2020 [--only fig9]
python3 -I scripts/make_figures.py --results results_ame2026 --out figures_v3_zh --lang zh \
        --compare results/compare_2020_2026,results/compare_2016_2020
```

All visible strings pass through `figure_text.T(s, lang)`; the Chinese dictionary is `figure_text.ZH`. Chinese
figures use Noto Sans CJK SC with DejaVu Sans fallback, and true minus signs.

| File | Paper (v3) | Content | Data |
|---|---|---|---|
| `fig1_kernels` | Fig. 1 | kernels (a) and frequency responses (b) | closed form |
| `fig2_maps_neutron`, `fig3_maps_proton` | Figs. 2, 3 | chart maps of R^OES, K, Ā, C | `filters_long.csv` |
| `fig6_pairing_law` | Fig. 4 | Δ⁽³⁾ vs A with fitted laws and 95% bootstrap bands | `filters_long.csv`, `results.json` |
| `fig4_post_closure` | Fig. 5 | post-closure means, parity split, models | `results.json` |
| `fig5_models` | Fig. 6 | explained variance; residual rms vs A | `results.json` |
| `fig9_K_vs_Abar` | Fig. 7 | K–Ā: hexbin, Theil–Sen fit + 95% band, binned medians; null tests; subsets and models | `diag_KA.json` |
| `fig10_odd_nucleon_quenching` | Fig. 8 | C_Δ vs distance past closure | `results.json` |
| `fig8_chains` | Fig. 9 | Δ⁽³⁾, R^OES, C above ¹³²Sn and ²⁰⁸Pb; off-scale values as edge triangles | `chains.csv` |
| `fig7_consensus` | Fig. 10 | windows missed by all four models | `anomalies_G.csv` |
| `fig11_editions_2020_2026`, `fig11_editions_2016_2020` | Figs. 11, 12 | edition comparison | `compare_*` |

Recipes:

- *Change a colour or a font size*: `oes/plotstyle.py` (`OKABE`, `MODEL_COLORS`, `use_style`). Keep fonts ≥ 6 pt;
  the audit flags smaller text.
- *Move a legend*: change `loc`/`bbox_to_anchor` in the figure's function; re-render and read `layout_report.json`.
- *Label points*: use `P.place_labels` instead of fixed offsets.
- *Add a fit*: compute the fit and its chain-bootstrap band in the analysis script (see `diag_KA.py`, `run_analysis.py`
  pairing law) and draw the band with `fill_between`; never draw a fitted line without its band.
- *Translate a new label*: add the English string and its Chinese form to `figure_text.ZH`.

# 7. Statistics conventions

Confidence intervals come from chain (block) bootstrap: 4000 replicas for means, 1000 for explained variances, 400 for
the Theil–Sen line and rank correlations, 200 for the pairing-law refits. Correlations are Spearman and slopes
Theil–Sen. Explained variance = 1 − ⟨(exp − model)²⟩/⟨exp²⟩. Model uncertainty in consensus tests = the model's
chart-wide rms residual of the filter.

# 8. Tests and checks

- `tests/test_identities.py`: 15 identities on synthetic and random mass surfaces (kernel definitions, R^OES =
  Δ⁽³⁾(N) − Δ⁽³⁾(N−2), K–Ā orthogonality, kernel norms, K = δ₂ₙ identity, Δ⁽⁵⁾, C_Δ mixed fourth difference and its
  n/p symmetry, reader tests).
- `factcheck.py`: ways A (independent parser and definitions), B (independent recomputation), C (external facts and
  robustness). Statuses PASS, FAIL, NOT ROBUST.
- `layout_report.json` in each figure folder: must be empty for every figure.

# 9. Troubleshooting

| Symptom | Cause and fix |
|---|---|
| Chinese characters as boxes in figures | install `fonts-noto-cjk`; CJK font must come first in `font.family` |
| pandoc garbles Chinese | run with `LC_ALL=C.UTF-8` (the build scripts do) |
| `Double subscript` in a table | use `make_tables_v3.fsym(filt, axis)` for symbols with subscripts |
| a check FAILs after new data | read `factcheck_log.txt`; a failed claim check means the paper's sentence must change with the data |
| model column read wrongly | check the table header; `read_theory` selects the format from it |

# 10. Provenance and versions

Version 3 (17 December 2026): AME2026 primary; newest model tables; edition comparison; fit bands; layout audit;
bilingual packages with identical content. See `CHANGELOG.md` for all changes and `deliver_v3/<lang>/factcheck/` for
the verification of every statement.
