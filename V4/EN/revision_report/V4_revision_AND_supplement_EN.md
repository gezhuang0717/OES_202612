---
title: "OES V4 — critical revision record and scientific supplement"
author: "Prepared for Zhuang Ge"
date: "17 December 2026"
---

## Recommendation

**Major revision successfully implemented in V4; do not treat V4 as a discovery paper or as an automatically submission-approved manuscript.** It is a much more defensible finite-difference and benchmark paper. Before submission the author must confirm authorship, affiliation, target APS journal, acknowledgments, data policy and validation status; the remaining scientific gaps below determine the scope.

### Revision matrix

| V3 critical issue | V4 action | Status |
|---|---|---|
| A1: K–Abar correlation claimed independent | Exact even/odd covariance identity; unique odd-sequence circular rotation, 2500 trials, no physical p-value | Resolved interpretation |
| A2: pooled CD–Vpn correlation | Four parity strata and sign alignment on 1857 common entries | Resolved |
| A3: score denominator | Report zero, sample-mean and parity-mean baselines, absolute RMS/bias/median error and common support | Resolved descriptively |
| A4: physical filter isolation | Correct mass centers, polynomial counterexamples, frequency gain; no unique mechanism | Resolved wording/algebra |
| A5: covariance and dependence | Download official primary covariance, propagate only complete supported matrices, carry missing flags and upper bounds; closure block sensitivity | Partial: secondary/cross-edition covariance unresolved |
| A6: literature/model updates | Include Simpson 2026 TITAN plus AME Part I/II influences, BSkG5 publication citation; BSkG4 microscopic proxies | Partial: BSkG5 table not retrieved; newer models not benchmarked |
| B1: closures | True outside-window means, 28-test adjustment, adjacent-chain blocks, parity and complete-window sensitivities | Addressed for given data; spatial dependence remains |
| B2: candidates | Remove redundant 80Y representation, show signs, weighted mass drivers, no discovery/state assignments | Partial: old NUBASE source and cross-edition dependence persist |
| B3: prior pn literature and Wigner | Cite key primary studies; mixed differences and polynomial/Wigner leakage | Addressed in manuscript |
| B4: model support | 2591 common mass sample; 1614/1348 new-filter supports; edition-new sensitivity, not a held-out forecast | Partial: genuine blind/frozen model forecast absent |
| B4: unsupported sweeping assertions | Remove claims of all-chart negativity, uniqueness of Sb/Bi, automatic assignment, model discrepancies solely missing physics | Resolved by withdrawing claims |
| C: figures | Six recreated bilingual figure pairs, parity variances, sign-stratified correlation, zero/mean skill, closure intervals, Sb/Bi uncertainties and model curves, shared support | Replaced |
| C: pairing trend fit | Removed unsupported fit and causal interpretation rather than retaining weak extrapolation | Withdrawn |
| C: full chart maps | Historical versions preserved, new V4 focuses on tests for strongest claims | Scoped out, not claimed complete |
| C: data availability | Private pinned GitHub archive, checksum inventory, code, output supplement | Public DOI/permissions pending |
| C: publication style | Separate manuscript and clean REVTeX source; English intended for APS, Chinese scientific reference edition | Author review pending |

## Numerical supplement and file map

Every number in the revised paper is tied to a machine-readable table in V4/results. The full original V3 data and manuscripts are preserved unchanged under history/drive_originals_20261217, and the original referee report with independent audit under review/20261217_v3_independent_audit.

- parity_variance.csv: 1525 common neutron adjacent pairs, population-standard-deviation convention, exact Pearson covariance identity and rank coefficients.
- parity_rotation_diagnostic.csv: 2500 illustrative rotations, contiguous unique odd-N sequences grouped by Z, repeated pair indexes retained.
- pn_common.csv, pn_parity.csv: all 1857 matched locations and parity-class coefficients; signed alignment by (-1)^Z.
- model_scores.csv: model, axis, filter, mask, n, mean, SD, bias, RMS, median absolute residual, three denominator choices.
- edition_new_scores.csv: retrospective selection using original flags. Not a true forecast; data are partly shared with historical editions and calibration.
- closure_windows.csv: seven closures × four windows, location means, chain resampling, adjacent-pair resampling, 28-test adjusted percentile bounds, complete windows, equal-chain mean, parity means. Resampling seed 20261217.
- chart_reference.csv: all-chart and truly window-excluded mean.
- Sb_Bi_contrast.csv and Sb_Bi_covariance.csv: each isotope index, values, experimental diagonal error, arbitrary-covariance upper bound, model predictions, official coverage status.
- covariance_propagated.csv, covariance_coverage.csv, covariance_diagonal_check.csv: exact supported covariance, missing-entry flags, uncertainties and source comparison.
- candidate_mass_drivers.csv and candidates.csv: three unique flagged stencils, mass weights and old/new contributions.
- BSkG4_internal_proxies.csv and summary.json: proxy comparison, numerical summaries.
- official_mass_comparison.csv: 3723 matching keys from downloaded rounded official table vs archived unrounded table; no difference in extrapolation flags, max absolute mass-excess difference 0.000004 keV and sigma difference 0.000005 keV.
- analysis_log.txt, covariance_log.txt: executed numeric checks and coverage counts.

## Uncertainty: what was and was not established

The lower-triangle official file contains primary-nuclide covariances, not every secondary state. Full propagation succeeds when all matrix entries exist, units match, diagonals pass the consistency tolerance and the submatrix is numerically PSD. 3249/27602 rows pass; 24353 lack one or more entries. The reference mass errors are rounded for low-uncertainty cases; tolerances are documented in code. The exact full-to-diagonal ratio spans 0.0275–1.2266. No full coverage for the selected Sb/Bi stencils. The upper bound follows Cauchy–Schwarz: for any positive-semidefinite covariance with fixed marginal errors, the magnitude of each covariance is at most the product of those errors. It is not a measured error bar. Neither bootstrap intervals nor model residual RMS represents the covariance of every mass. For a cross-edition difference d, Sigma(d)=Sigma(2026)+Sigma(2020)-Sigma(2026,2020)-Sigma(2020,2026); the cross terms are unavailable.

## TITAN source provenance

AME2026 I (CPC 50, 120002) lists 137Sb–136Xe (24Be25) and 137Sb–137Cs (26Si.A), with primary influences rounded to 91% and 9%. AME2026 II (CPC 50, 120003) Table II lists 90.5% and 9.5%. Part I labels 138Sb–138Ba (26Si.A) secondary. Bibliography 2026Si.A gives R. Simpson, private communication to S. Naimi. Simpson et al. arXiv:2607.05647v1 (6 July 2026) reports -60037(20), -54379(68) keV and interprets even-Z shell/pairing structure; odd-Z analysis is challenging. Evaluation values incorporate these input results, so no independent confirmation. Other edition-screen mass drivers still require individual literature/assignment verification before any state-level assertion.

## Reproduction manual

From repository root, use Python 3.12:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r V4/analysis/requirements.txt
python V4/analysis/analyze_v4.py
python V4/analysis/covariance_v4.py
```

The first job independently rederives every non-R experimental kernel row and reconstructs parity, model, closure, contrast and edition analyses. Failure of an assertion stops execution. It writes results and all English/Chinese PDF/PNG figures. The second job requires the official AME2026 ZIP from source_verification, does not fill missing entries, validates diagonal scale and positive semidefiniteness, and writes the covariance tables. Initial computation is deterministic for the specified seed, subject to NumPy/SciPy version differences. Install Noto Sans CJK SC for Chinese figure rendering. The source files are read-only input; regenerate only the V4 outputs.

The manuscript MD files are canonical. The regular formats are generated from these, and the APS clean source is created by the document build script. See V4/README.md for compilation commands. Full original review remains in review/20261217_v3_independent_audit.

## Remaining publication gates

1. Obtain secondary-mass response/measurement influence matrix and independent verification of covariance propagation for the specific Sb/Bi stencils; do not claim exact errors meanwhile.
2. Retrieve and verify BSkG5 model table, check HFB-30/31/32 and compare parity-dependent blocking/deformation observables. BSkG5 DOI is 10.1016/j.physletb.2026.140590; access to supplementary data failed in this session. No fabricated numbers.
3. Replace NUBASE-derived old baselines with correct unrounded AME2016/2020 mass files and verify every candidate measurement source and state. No novel-isomer claim.
4. Predefine region windows and spatial/measurement-level resampling; evaluate genuinely withheld experimental data and model predictions frozen before those measurements. Prospective significance is not established.
5. For a PRL-level claim, require a genuinely new robust quantitative physical finding, ideally linked to new measurements or independent microscopic predictions. A PRC-style methods/benchmark article is a more defensible target today.
6. Confirm final author and affiliation, institutional review, reference metadata, acknowledgment/funding, target journal and public/embargoed DOI data archive before submitting. Private GitHub does not constitute public journal data access.

