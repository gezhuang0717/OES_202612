---
title: "Supplemental Material: Parity-resolved finite-difference diagnostics of nuclear masses"
author: "Zhuang Ge"
---

## S1. Reproducible definitions

The main text defines neutron-direction mass kernels and proton counterparts. In all CSV files the stored index is the integer N for the neutron direction or Z for the proton direction. Mass excesses and propagated uncertainties are in keV.

| Diagnostic | Kernel offsets | Relative weights |
|---|---|---|
| D3 | -1, 0, 1 | s × (1,-2,1)/2 |
| Roes | -3,-2,0,1 | s × (-1,2,-2,1)/2 |
| K | -3,-2,-1,0,1,2 | (-1,1,2,-2,-1,1)/2 |
| Abar | -3,-2,-1,0,1,2 | s × (-1,3,-2,-2,3,-1)/4 |
| G | -3,-2,-1,0,1,2,3,4 | s × (1,-3,1,5,-5,-1,3,-1)/4 |
| CD | D3 × transverse (-1,0,+1) | transverse weights (-1/2,1,-1/2) |
| C | Roes × transverse (-1,0,+1) | transverse weights (-1/2,1,-1/2) |
| D4 | -2,-1,0,1 | s × (-1,3,-3,1)/4 |
| D5 | -2,-1,0,1,2 | -s × (1,-4,6,-4,1)/8 |

Here s is (-1) to the power of the stored integer index. For d2n (or d2p), the mass stencil uses offsets -2,0,+2 and weights 1,-2,1. For Vpn the four offsets in (Z,N) are (0,0), (0,-2), (-2,0), (-2,-2) with weights -1/4,+1/4,+1/4,-1/4.

## S2. Data and masks

All 3723 archived AME2026 unrounded mass records match the independently downloaded AMDC file byte-for-byte; 2687 have no extrapolation markers. Stencil completeness requires every nonzero-weight input, no extrapolated input for the measured mask, and all four model inputs for common-model support. The clean flag is reproduced from the archived selection. Exact masks and data are in the analysis source and result tables. All 42,375 exported non-R rows are independently recomputed. The model comparison uses Z≥8; the five-filter shared sets contain 1614 neutron and 1348 proton positions. The parity sample uses A≥40, original clean flags and distance greater than three from standard closures at the pair label. It comprises 1525 neutron pairs.

## S3. Uncertainty treatment

The official AME2026 primary covariance ZIP contains 1,112,286 lower-triangle records, with 1491 diagonals. Among matched nonextrapolated non-R filter rows, 3249 permit full covariance propagation and 24,353 have missing entries. Source mass units and nano-u squared conversion, consistency tolerance and positive-semidefinite check are implemented in covariance_v4.py. Missing covariances are not zero-filled. All selected Sb/Bi full stencil covariances remain unavailable; diagonal and worst-case uncertainty bounds are reported. The ratio full/diagonal over supported stencils has median 0.993 and central 90% 0.368–1.002. These are not bounds on the variation across nuclei.

## S4. Model and closure tables

Machine-readable CSVs accompany this supplemental material under V4/results. model_scores.csv records per-filter and common-five support, residual RMS, median absolute residual, bias, zero, centered and parity-centered scores. edition_new_scores.csv represents the evaluation-new subset, not a fully independent forecast. closure_windows.csv contains the 28 closure/window combinations, counts, chain means, percentile confidence intervals and adjacent-chain sensitivity. The primary offset window is +3 to +6. We use 30,000 chain resampling trials per window and retain complete-window and equal-chain summaries. The additional Bonferroni percentile quantiles have tail probability 0.05/56. The design is descriptive conditional on observed chains.

## S5. Transverse contrast and candidate records

pn_common.csv contains all 1857 paired CD/Vpn positions; pn_parity.csv records pooled and parity-class Spearman coefficients. Sb_Bi_contrast.csv and Sb_Bi_covariance.csv give all displayed experimental and model values, uncertainties, and official covariance status. candidates.csv and candidate_mass_drivers.csv preserve the retrospective screen, old and new mass contributions, original standardized residuals, and directional consistency. Shared inputs and cross-edition correlations preclude independent discovery significance.

## S6. Reproduction

From the repository root, install the pinned Python dependencies in a Python 3.12 environment. Run the following in sequence:

```bash
pip install -r V4/analysis/requirements.txt
python V4/analysis/verify_official_mass.py
python V4/analysis/analyze_v4.py
python V4/analysis/covariance_v4.py
```

All input tables are preserved in the archived source tree, with SHA-256 provenance. The scripts rebuild all numerical results and English/Chinese PDF/PNG figures. The official covariance and official rounded source used for checks are in V4/source_verification. Noto CJK fonts are required for Chinese labels. The manuscript and this supplement distinguish computed results, missing covariance, and retrospective versus prospective inference.
