# Changelog

## 3.0.0 -- 2026-12-17
- Primary data: AME2026 (`mass_1.mas26`, unrounded); AME2020 and AME2016 for comparison (`compare_editions.py`).
- Models: newest table of each family -- WS4, HFB-27, FRDM-2012 (RIPL-4), BSkG4 (nucleardatapy); format-detecting reader;
  independent reader in `factcheck.py`; accuracies validated against published values.
- New identities and tests: K = (delta2n(N) - delta2n(N-1))/2; Delta5 = smoothed Delta3; C_Delta = -(1/4)(-1)^N d2_N d2_Z ME and
  C_Delta,n = (-1)^(N+Z) C_Delta,p (15 identity tests).
- Fits always with uncertainty: Theil-Sen line with 95% chain-bootstrap band and binned medians (Fig. K-Abar); pairing-law
  curves with 95% bootstrap bands; noise-induced K-Abar correlation computed from the real mass errors.
- Edition comparison: revisions need > 3 sigma_old and >= 0.5 keV; screen drivers listed; candidates de-duplicated with the
  C_Delta identity; 162Tb, 145Tb, 67Fe, 75Zn, 119Pd revisions traced to AME2026 state-assignment notes.
- Figures: automatic layout audit (`oes/layoutcheck.py`) on every save; collision-aware labels (`place_labels`);
  off-scale points as edge markers; fonts >= 6 pt; English and Chinese figures; AME2020 comparison figures.
- Documents in two identical-content packages (EN, ZH), each in PDF, TeX, DOCX, HTML, MD: paper, fact-check report,
  private technical report, manual. Build scripts: `build_v3.sh`, `build_reports_v3.sh`, `build_private_v3.sh`.
- Corrections of v2 statements: "every closure" -> six of seven; orthogonality/noise statement made exact; "none above 2 sigma"
  no longer holds with the newest models (5 windows, all straddling closures); AME2016->2020 rare-earth signal re-interpreted
  (162Tb assignment); Satula spelling; edition stability stated per closure.

# Changelog — iterations

## v2.0.0 (2026-12-17, afternoon)

### Iteration 1: code restructure
- Moved the single-file scripts into the `oes` package: data readers, a generic 2-D kernel engine, statistics and plot style.
- Every filter is now a kernel dict, so values, uncertainties and "measured-only" flags come from one function.
- Added `read_ame_mass1` and `read_any` so AME2026 drops in.

### Iteration 2: new analyses
- Frequency responses of all kernels, with the closed forms |H_D| = 4 sin²(k/2) and |H_R| = 4|sin k| sin²(k/2).
- Taylor expansion: R is the central 3rd-derivative stencil at N−1, with correction term ¼ ME⁽⁵⁾.
- Sum rule Σ R^OES(N+2k) = Δ⁽³⁾(N+2m) − Δ⁽³⁾(N).
- Orthogonality of the K and Ā kernels, proved and tested.
- Chain (block) bootstrap for every interval, replacing the ad-hoc "×2" correlation factor of v1.
- Parity split of the post-closure rise:
  - odd-dominated after N = 28 and 126;
  - even-dominated after N = 50;
  - both parities after N = 82 and after the proton closures.
- Model hierarchy over K, G, R^OES, Ā and C, with bootstrap explained variance. C is worse than zero for 3 of the 4 models.
- Smooth pairing law fitted separately for odd and even parity. It explains the mean neutron gradient but has the wrong sign along isotonic chains.
- K–Ā anticorrelation. Pearson proved fragile (outliers near N ≈ 20), so Spearman and Theil–Sen are reported instead; both are stable.
- Odd-nucleon quenching C_Δ and the identity C = C_Δ(N) − C_Δ(N−2). Sb (N = 83, 84) and Bi (N = 127) quench to about −400 keV, against −236 keV for the chart average at d = 1; Bi then recovers by about 300 keV within 5 neutrons.

### Iteration 3: figures (three review passes)
- Pass 1:
  - Moved the legends off the data in Fig. 1.
  - Removed colliding magic-number labels on the maps.
  - Drew half-integer filters on a shifted grid, including the proton maps.
- Pass 2:
  - Fig. 4: experiment is drawn in greys so it no longer shares a colour with a model.
  - Fig. 5: extended the axis so C is no longer clipped, and moved the notes and legends.
  - Fig. 8: dropped the meaningless error bars of extrapolated points.
  - Fig. 7: lightened the base layer.
- Pass 3:
  - Fig. 9: fixed the zero slope caused by Pearson/OLS outliers; it now uses Theil–Sen with a 95% interval.
  - Shortened the Fig. 7 title.
  - All figures are vector PDF plus 300 dpi PNG.

### Iteration 4: paper (four passes)
- All numbers come from macros and all tables are generated. Three overstatements were found against the data and corrected:
  - the difficulty ranking holds only at its two ends;
  - BSkG3 is an exception in the A = 100–129 range;
  - Y returns to the chart average past N = 50 rather than staying quenched.
- Split two over-wide equations and tightened two wide tables.
- DOCX, HTML and Markdown:
  - references, citations and figure/table numbers are resolved from the LaTeX `.aux`;
  - equation numbers are written as visible text in DOCX;
  - HTML uses MathML with embedded figures and works offline.
- Rendered the DOCX through LibreOffice (with the maths module) to check the equations visually.

## v1.0 (2026-12-17, morning)
- First chart-wide R and R^OES survey on AME2020, written as a Claude Docs paper.
