# Confidential independent pre-submission referee report
## Separating shell curvature from odd-even staggering with orthogonal mass filters: the nuclear chart in AME2026
Review of version 3, 17 December 2026 | Zhuang Ge

**Recommendation: major revision; do not submit v3 as written.** The filter algebra and implementation are demonstrably correct in the tested scope, but the strongest physical interpretations are not identifiable from those operators alone. Two correlation claims in the abstract are materially confounded by parity, and the model benchmark's denominator artificially compresses differences on positive-valued established indicators.

### Audit scope and acceptance
Read the 17-page manuscript, the 17-page fact-check and consulted the 77-page private technical report. Inspected the manuscript figure montage (pp. 7–15). Retrieved the raw AME2026 data and four model tables, original scripts and numerical exports from the user-supplied Drive folder. Independently parsed the AME2026 fixed-width data and model tables. 3,723 ground-state records, 2,687 non-extrapolated. All 42,375 non-R exported experimental records agree within 5.1e-8 keV (values and diagonal uncertainties, matching measured flags); all available model-filter records checked independently (41,379 each for WS4, HFB-27 and FRDM-2012; 41,197 for BSkG4), maximum value discrepancy 6.84e-11 keV. All 15 original identity tests passed. No source was changed. The provided data match the source-report mass and model hash prefixes. This was not an independent download of all official source bytes or a reconstruction of AME primary-nuclide covariances. Python 3.12.16; see scripts, outputs, requirements and SHA256SUMS.

## A. Critical submission blockers

### A1. The K–Abar anticorrelation is algebraically tied to parity variance (Sec. V E, Fig. 7, H4, abstract)
Write E and O for the even- and odd-parity R^OES values in each adjacent pair. Irrespective of stored parity, K=E−O and Abar=(E+O)/2. Thus Cov(K,Abar)=[Var(E)−Var(O)]/2 exactly, using the same sample and centering. The covariance of E and O cancels. Orthogonality in coefficient space is not physical independence. The negative Pearson coefficient follows automatically if odd-parity R^OES is more dispersed. In the exact experimental 1,525-position selection: sigma_E=118.326 keV, sigma_O=156.657 keV, Cov=−5270.126 keV², Pearson=−0.2852, Spearman=−0.3231. The covariance identity matches numerically to floating precision.

| Table | SD even (keV) | SD odd (keV) | Pearson K,Abar | Spearman K,Abar |
|---|---:|---:|---:|---:|
| AME2026 | 118.33 | 156.66 | −0.285 | −0.323 |
| WS4 | 145.61 | 105.98 | +0.308 | +0.438 |
| HFB-27 | 178.34 | 250.07 | −0.361 | −0.362 |
| FRDM-2012 | 151.07 | 136.44 | +0.102 | +0.020 |
| BSkG4 | 117.93 | 195.50 | −0.512 | −0.441 |

Illustrative independently shuffled parity partners (re-form K and Abar after shuffling) give mean Spearman −0.253 globally and −0.275 within isotopic chains (within-chain 2.5–97.5% interval −0.286 to −0.264), even after destroying their original pair correspondence; this is not a calibrated physical null because overlapping pairs and local autocorrelation are not preserved. The paper's chain shift of Abar instead breaks the exact sum/difference identity, thus a zero-centered null and "16 sigma" are not appropriate evidence for physical coupling. Correlation is a genuine descriptive property but not proof of shape–pairing coupling. Reanalyze parity-resolved variances and paired dependence using a parity-preserving block null built at the underlying mass/R^OES level. Test physical shape proxies (B(E2), charge radii, spectroscopic 2+ energies, deformation from EDF) and pairing fields/blocking from independent calculations. Use predeclared regions and correlated confidence intervals. Replace H4 with a hypothesis and identify which data could falsify it.

### A2. The C_delta–deltaVpn pooled zero correlation is a parity-cancellation artifact (Sec. IV C d)
Recomputing the conventional deltaVpn on precisely the 1,857 common clean positions recovers pooled Spearman +0.005714. But separate by (Z parity,N parity):

| Z | N | n | Spearman |
|---|---|---:|---:|
| even | even | 462 | +0.6951 |
| even | odd | 469 | +0.6838 |
| odd | even | 465 | −0.6819 |
| odd | odd | 461 | −0.6841 |

Multiplying C_delta,n by (−1)^Z before pooling gives rho=+0.6867. The zero pooled result must not be used to claim empirical independence or proof of a separate interaction. Replace Fig./table comparisons with parity-stratified correlation and partial association controlling A and asymmetry; distinguish mathematical annihilation of the bilinear surface aNZ from realistic pn terms. NOTE: correlations are descriptive and not evidence of causation. The same issue could affect model score baselines for a parity-changing indicator.

### A3. The explained-variance argument uses a zero baseline, not centered variance (Sec. III A c, IV D, Fig. 2c)
The quantity 1−MSE/mean(F_exp²) is a valid zero-reference skill score, not ordinary explained variance. D3, D5, delta2n, and deltaVpn have large nonzero means, making zero prediction a trivial weak baseline. For neutron D3, common support n=2340, mean=1065.3 keV, SD=462.5 keV. Compare 1−MSE/var(F_exp) on the same positions, which is mean-reference predictive R² (not guaranteed positive):
| Model | Zero-reference D3 | Mean-reference D3 | Zero-reference D5 | Mean-reference D5 |
|---|---:|---:|---:|---:|
| WS4 | 0.965 | 0.778 | 0.970 | 0.717 |
| HFB-27 | 0.897 | 0.348 | 0.918 | 0.232 |
| FRDM-2012 | 0.950 | 0.683 | 0.959 | 0.616 |
| BSkG4 | 0.916 | 0.473 | 0.925 | 0.295 |

Established indicators DO discriminate models. The new operators still offer complementary emphasis on local variations. Report zero- and mean-reference scores, RMSE, bias, robust absolute errors, and predictive skill relative to an A/I/parity baseline trained on previous AMEs, with common spatial support and held-out masses. On a common intersection of all five new filter types (n=1614 neutron, 1348 proton positions) the K-best and C-worst ordering survives here; this is a useful result to retain. Compare all filter types also using fixed common positions and parity-aware baseline, and do not infer missing physics solely from amplification of high-frequency model residuals.

### A4. "OES-free" and "curvature-free" are inaccurate non-identifiability claims (title, abstract, Sec. II E, Table I, Fig. 3)
K=(delta2n(N)−delta2n(N−1))/2 is a third difference of ME (curvature of S2n). It is not the conventional shell gap and responds to any cubic ME background. Abar rejects smooth mass backgrounds only through degree 3; quartic backgrounds leak. Explicit counterexamples for ME at N0 even, x=N−N0: K[x³]=12, K[x²(−1)^N]=8; Abar[x⁴]=−12; for N0 odd the parity-dependent values reverse appropriately. Abar=2g for a linear gap slope, not derivative magnitude g; GOES approximates 4 times the stagger-gap second derivative in the slow-amplitude convention. The filters' transfer functions identify rejection orders, not independent nuclear Hamiltonian components. Use "constant/linear-OES-rejecting shell-gap difference" and "low-order-background-suppressed OES increment" rather than absolute labels. The smooth/staggered decomposition is only a scale-separation approximation. Sharp closures, deformation, Wigner terms and variable OES leak across channels. The chosen index is centered at N+1/2 for the S2n residual but N−1/2 for the actual six-mass kernel; similarly R is centered at N−1, and G's mass center is N0+1/2. Define both labels and physical centering in every figure and table. If comparing loci of spectroscopic observables, use physical kernel center or explicitly justify alternative.

### A5. AME covariance and uncertainty are not adequately handled (Sec. II J, III A d, V F, VI)
The AMDC and ANL official AME2026 sites provide covariance.mas26, specifically primary-nuclide covariances. This is not automatically a full covariance matrix of every secondary nuclide. Obtain it and reconstruct transformations using the evaluation's influence information, where feasible. F=Wm, Sigma_F=W Sigma_m W^T; for two filters covariance=w_f^T Sigma_m w_g. A two-edition difference requires old/new cross covariance as well. Orthogonality at same position does not imply lag independence: w_K dot w_Abar at offset ±1 is ±1.75 (sign depends on convention). Consecutive filters share nuclides; C_delta and C use neighboring perpendicular chains, invalidating a simple independent-by-center-chain bootstrap as a universal solution. Use two-dimensional spatial or grouped mass-input resampling and paired comparison, and distinguish measurement uncertainty from variation among observed chains.

Independent reproduction of Sb C(85)=52.8155±10.614 keV and C(86)=115.124±37.383 keV (diagonal). Under an arbitrary unknown positive-semidefinite covariance consistent with marginal errors, sigma ≤ sum |w_i| sigma_i, giving bounds 26.27 and 67.22 keV respectively. At N=86 the nominal 3.08 sigma could be as low as 1.71 on this conservative bound: not the actual covariance, but a reason to calculate actual correlations. Table V recovery uncertainty should use combined C kernel (37.383 keV); not add two correlated CD uncertainties. Bi C(130)=136.189±5.938 keV; corresponding worst-case bound 10.126 keV. The Bi result is much stronger than the Sb recovery; report the difference in strength.

### A6. Directly relevant, current literature and model tables missing
Simpson et al., arXiv:2607.05647 (July 2026), already reports TITAN 137,138Sb, first measured mass of 138Sb, and analyzes the coupling of shell structure and pairing around 132Sn. This is a mandatory primary citation near Sec. V F and H3; describing its input only as privately communicated to AME is inadequate. Verify AME2026 Part II influence rows, reference code, and numerical agreement with the public measurement; distinguish the date/source of evaluator input from present publication status. Compare their even-Z HFB analysis and odd-Z difficulty directly to your C_delta profile and clarify what is additive. Do not claim independent confirmation of the experimental mass if using its evaluated result.

BSkG5 was published in Physics Letters B 879, 140590 (2026), DOI 10.1016/j.physletb.2026.140590; the paper explicitly lists supplementary Mass_Table_BSkG5.dat and Fission_Table_BSkG5.dat. Replace preprint-only citation and obtain the table, or explain a concrete retrieval/compatibility failure and remove "newest" language. Try published HFB-30/31/32 sources and show at least one current EDF comparison. BSkG4 has explicit deformation and pairing fields in the supplied table; leverage these for physical validation instead of interpreting K/Abar alone.

## B. Major analysis revisions

### B1. Post-closure results and telescoping identity (Sec. V C, Fig. 5, Table IV)
The means are correctly reproduced. M+3..M+6 is a pair of telescoping endpoint differences in complete chains, not four independent local observations; missing terms alter weighting. Report chain-balanced and point-balanced estimators, complete windows, parity-specific endpoint differences, and comparison to matched pre-closure regions. The N=28 lower 95% bound quoted as +1 keV is marginal: 20,000 independent resamples gave −0.12 keV; 1,000,000 resamples gave +0.126 keV; adjacent two-chain blocks gave −1.3 keV for one grouping/seed. This does not overturn positive mean, but the dichotomous significance claim is fragile. Five other closure means are positive with individual intervals under the tested windows, N=126 is window dependent. Account for family-wise uncertainty, prespecification, overlaps, and distinguish positivity for every window from significance for every window. Compare against smooth baseline and matched pre-shell samples. Establish which major closures are excluded and why.

The "rest of chart" calculation in run_analysis.py actually includes all clean A>=40 points, including post-closure windows. Independently reproduced n=2013, mean −34.8745 keV (neutron), n=1803, −4.6933 keV (proton). Removing M+3..6 windows gives n=1748, −47.4568 keV and n=1506, −22.5598 keV. Revise reference bands and test the contrast directly. Define all and parity-specific samples consistently. Pairing recovery is not inferred solely from the parity split of D3; even-odd mixing, polarization, changes in pairing and mean-field contributions remain plausible.

### B2. Candidate screen is exploratory (Sec. VI E, Table IX, abstract, H5)
Two of the three deduplicated filters do not depart from old systematics and models in the same direction. For 68Co Abar_p zsys=−2.507, model z's positive (+1.303 minimum abs); 80Y CD zsys=+2.210, model z's negative (1.019 minimum abs); 68As Cn zsys=+2.043 and all model z's positive (3.243 minimum abs). Abstract should explicitly say all four model residuals share a sign AMONG THEMSELVES, not necessarily sign of old-systematics departure. The three are distinct records, not independent statistical observations. Count all 1,632 tested rows, including approximately duplicated axes and overlapping mass kernels, and calibrate jointly. z_sys assumes independent editions; extrapolations are correlated with known anchors and not calibrated random draws, and model residual RMS is not a probabilistic predictive uncertainty. A look-elsewhere correction or empirical spatial null and held-out historical screening are necessary. The 47 values with |zsys|>2 and nine >3 are descriptive, not calibrated evidence. Provide driver mass lists with weights and per-mass changes, state provenance, contributions and local model residual distributions. Treat 68Co as state-assignment-related follow-up, not new physics. Demonstrate N−Z=2 enrichment over the specific denominator, rather than inferring isoscalar pairing from two selected values.

Example counterexample: ME=w|N−Z| (smooth away from the Wigner cusp) gives Cn=±w at N−Z=2 depending on parity; for odd Z and N the sign is positive. 68As is exactly such a center, and its extended stencil crosses N=Z. Thus the signal could be driven by mass-surface cusp without new isoscalar pairing. CD at distance 2 does not straddle the sign of a pure absolute-value cusp, but nonlinear isospin and mixed smooth terms may still contribute. Analyze aNZ, N²Z², Wigner cusp, parity-varying pairing, and mixed deformation surfaces.

### B3. C_delta is closely related to known unit-step pn mass relations, not a new independent observable
Define V_1(N,Z) = −[ME(N,Z)−ME(N−1,Z)−ME(N,Z−1)+ME(N−1,Z−1)]. Then C_delta,n = (−1)^N/4 times the forward mixed difference of V_1 evaluated on the four neighboring cells. It is a mixed derivative of a unit-step empirical pn interaction, not merely analogous to the step-two deltaVpn. Compare directly to Cheng, Zhao and Arima, PRC 91, 024314 (2015), Jensen et al. NPA 431, 393 (1984), Hove et al. PRC 88, 064329 (2013), and early odd-odd np interaction analyses. A smooth nonseparable N²Z² term produces a nonzero CD; cancellation of aNZ alone cannot establish immunity to smooth pn interaction. Ref. Hove explicitly describes the reduction of neutron OES by an odd-Z-specific term, so the phenomenon is not new. Present the nine-point local contrast and its same-parity change as useful operational definitions.

### B4. Other issues of inference and reproducibility
- The statement C_delta is negative "throughout the chart" is false literally: among clean odd-Z neutron results four of 1006 are positive, and among clean odd-N proton results two of 1004 are positive; means −307.76 and −307.23 keV. Use predominantly negative and show exceptions.
- "Only Sb and Bi" reach ~−400 keV is a comparison within four selected chains, not a demonstrated exhaustive classification. Examine all adjacent odd-proton chains with available coverage at doubly magic and singly magic cores, report counts, uncertainties, nulls and model predictions. Include directly comparable tellurium/tin mass triplets and individual contributions. H2's specific orbital and configuration-mixing interpretation needs shell-model calculation or spectroscopy; removal of residual interaction is not equivalent to removal of an entire pn Hamiltonian including monopole.
- Table II's common-sample caption inconsistent with code. N,Z≥8 non-extrapolated AME2026 masses = 2592. BSkG4 lacks 28O (Z=8,N=20), common intersection 2591. 308.65, 532.89, 613.65 keV are individual-sample WS4/HFB-27/FRDM RMS; on common intersection 307.00, 531.82, 612.90; BSkG4 remains 632.18 keV. Report n per model or common counts and values correctly. Establish unbound resonance handling.
- Contrast model predictions on genuinely held-out masses, not training-era mass fits alone. All filters use the same masses, correlated model errors and residuals. Use historical training-cutoff masks, new measurement holdout, spatial block confidence intervals, paired score differences. WS4+RBF could be assessed on a frozen out-of-sample predictor, clearly separated from in-sample interpolation.
- "All shortfalls are missing physics" not established: numerical blocking/convergence, configuration selection, fit trade-offs, mass-surface extrapolation, table coverage, model discrepancy and experimental covariance all matter.
- Revisit smooth pairing-law fit; separate parities, account for isospin/A covariance, fit selection and meaningful uncertainty in c, alpha, beta; avoid negative extrapolated gaps, report held-out fit comparisons to Hove/Jensen forms. Clarify that fitting log(|R|+1) is not direct fitting of rms or unbiased typical magnitude.
- Edition comparison is not independent validation because much data are shared. Use actual unrounded AME2016 and AME2020 files, not rounded NUBASE substitutes, particularly for old-sigma revision thresholds. Check source origin flags, inferred masses, isomers, ambiguous level assignments. In 162Tb case evaluation itself used mass-surface trends: a posteriori confirmation by a correlated mass-trend indicator is not independent proof of an assignment. The new edition revisions are an informative consistency screen, not automatic isomer identification. Provide pages, influence percentages, original measurement identifiers and assignments for all mass drivers. Verify 67Fe, 145Tb, 119Pd, 75Zn, 76Cu separately.
- The supplied fact-check is mainly consistency testing of computations, not an external scientific or inference validation; it cannot detect the parity confounds. The post-closure tests marked PASS check positive mean across windows, not simultaneous significance. Distinguish all test categories.

## C. Manuscript and figure revisions
Title: suggest “Parity-resolved finite-difference diagnostics of nuclear masses: AME2026 and global mass models.” Use restrained terms in abstract and text. Define all centers, parity convention and units (keV, increments per two nucleons vs derivatives). K is a shell-gap increment, not a shell gap; Abar an average increment, not a direct pairing-field observable.

Fig. 1/2: absolute gain and normalized gain; add low-frequency / staggering-frame analytic expansions for each operator, leakage on cubic/quartic and varying amplitude, and actual test surfaces including Wigner/deformation. Avoid visual implication of exact physical separation. 
Fig. 3: plot using a consistent declared coordinate convention, mark unmeasured/extrapolated vs absent vs invalid stencils separately; show clipping and uncertainty layer, add physical shell-region labels and zooms.
Fig. 4: show fitted ranges, residuals, fit uncertainty/covariance and data/model comparisons. Fig. 5: fix incorrect background bands, show true 95% bounds for parity differences, n/chains, complete-window comparison and parity-weighted estimand. 
Fig. 6: use centered and zero-reference scores; no clipping of confidence intervals; common support and residuals by region/parity. Include model predictions and uncertainties for C_delta itself, separate from C. 
Fig. 7: replace with parity variance comparison and parity-preserving null; do not use "−16 sigma" as physical evidence. Add independent shape/paired EDF diagnostics and parity-stratified association.
Fig. 8: show uncertainty bars on individual Sb/Bi points and recovery differences; overlay actual smooth/unpaired pn predictions and contrast matching. Mark isotope labels and source provenance. Define d, chain, count per closure distance. 
Fig. 9: use deduplicated filter IDs and independent mass-driver clusters, color state-reassignment vs truly newly measured; locate 80Y and 68As explicitly and show z and sign. 
Table I: include CD (9 masses, sum weights squared 2.25), not only C. Tables IV/V: use exact covariance-aware intervals and matched sample sizes. Table IX: list zsys explicitly, original model values and sign convention, exact candidate proof thresholds (80Y min |z|=1.019, not robust). 
Data availability: public or embargoed DOI archive on acceptance with code, exact original-source links, raw input checksums, generated tables, full supplement, dependency versions, instructions, manifest. The current Drive package is valuable, but the journal reader is not offered a stable DOI and the Supplemental Material repeatedly cited in the paper must actually accompany submission. Clearly separate internal report from supplemental evidence.

## D. Recommended structure for v4
1. Exact algebra, transfer function and rejection order, disambiguate physical centers and normalization.
2. Prior local mass-filter methods and exact operator relationships; explain what genuinely differs.
3. Data and covariance, static descriptive versus predictive inference, comparable masks and baseline.
4. Parity-resolved statistics, show variance identity and C_delta parity association.
5. Current mass-model structural benchmark with mean and zero reference scores, held-out tests.
6. Sb/Bi comparison including Simpson et al. and independent physical proxies; exploit newer tables.
7. Carefully labelled data-consistency screen across AME editions; candidate follow-up, no discovery claim.
8. Conclusion: robust descriptive diagnostics and specific falsifiable hypotheses, not unique separation of pairing, shell and proton-neutron interactions.

## E. External evidence checked
- AME2026 official files (including primary-nuclide covariance): https://www.anl.gov/phy/atomic-mass-data-resources and https://amdc.impcas.ac.cn/web/masseval.html
- AME2026 II, Huang et al., CPC 50, 120003: https://doi.org/10.1088/1674-1137/aebceb
- Simpson et al., Interplay between Nuclear Shell Structure and Pairing around Doubly Magic 132Sn: https://arxiv.org/abs/2607.05647
- Grams et al., published BSkG5: https://doi.org/10.1016/j.physletb.2026.140590
- Dobaczewski et al., PRC 63, 024308 (2001): https://doi.org/10.1103/PhysRevC.63.024308
- Hakala et al., PRL 109, 032501 (2012): https://doi.org/10.1103/PhysRevLett.109.032501
- Cheng, Zhao, Arima, PRC 91, 024314 (2015): https://doi.org/10.1103/PhysRevC.91.024314
- Hove, Jensen, Riisager, PRC 88, 064329 (2013): https://doi.org/10.1103/PhysRevC.88.064329 and https://arxiv.org/abs/1408.6166
- Vogel, Jonson, Hansen, PLB 139, 227 (1984): https://doi.org/10.1016/0370-2693(84)91068-2

Limitations: I did not reconstruct AME primary covariance or old/new cross-covariance, independently verify every individual AME Part II influence entry or all 69 bibliographic references, or run newer model tables. Current literature establishes public availability of the TITAN preprint and BSkG5 publication/data listing, not a successful independent BSkG5 table retrieval or electronic AME source checksum matching. The parity diagnostics are independently reproduced from the supplied data; the shuffled null is an illustrative demonstration, not calibrated physical significance. 
