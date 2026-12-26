# OES manuscript | Independent scientific review

**Recommendation — retain the measured effects and narrow the causal claims before submission.** The current four-model results reproduce without either disputed website table. The highest-priority revisions concern the interpretation of odd-neutron fluctuations, the definition of the shell exclusion, and the difference between model spread and experimental discrimination.

[Manuscript at the reviewed revision](https://github.com/gezhuang0717/OES_202612/blob/d7da0a7b610e316b661a9ac06f13584e1cd0ac9d/Revision%202026-12-22/manuscript/EN/OES_EN.tex) · [arXiv v1](https://arxiv.org/abs/2612.31895v1) · [Chinese review](OES_review_ZH.md)

The revision dated 22 December 2026 differs from arXiv v1. The v1 abstract reports a 1.32 ratio on 1,525 pairs and narrower simultaneous closure intervals. The revision adds a restricted 1,480-pair analysis and uses Student intervals for the matched chains. Cite the revision when quoting 1.40. The packaged patch edits 12 source files in both languages and keeps original numerical results. The new sensitivity studies below are review analyses, separate from the manuscript.

## 1. Model provenance and reproducibility

The introduction names HFB-27 and cites [Goriely, Chamel and Pearson, Phys. Rev. C 88, 061302(R) (2013)](https://doi.org/10.1103/PhysRevC.88.061302). Scripts 6 and 12 identify the file as `2013-HFB27-RIPL4.dat` in `downloads/research/OES_Models.zip`. Script 6 reads the theoretical mass excess in MeV and multiplies by 1,000. The checked model CSV contains WS4, HFB-27, FRDM-2012 and BSkG4. No HFB-17 or HFB-24 column enters these results. I independently compared the numerical column against both website HFB-27 distributions. All 8,507 entries match the [RIPL-4 table](https://github.com/IAEA-NDS/RIPL-4/blob/ef97ec77008f2728da708221abfacf4ad01ef08a/masses/mass-hfb27.dat) as represented in the website JSON, exactly the subset with Z≤110 of 10,175 rows. The other 1,668 entries all have Z>110. Preserve the existing physics citation and specify this distribution and cut in Sec. III. Matching the table alone does not establish the history of the star in HFB-27*.

All 8,386 rounded ULB-format entries overlap, 831 exactly. The mass difference has RMS 2.944 keV and maximum magnitude 5 keV, consistent with the 10 keV rounding step. For ¹³²Sn the RIPL and ULB values are −76,198 and −76,200 keV. Substituting ULB would remove 4 of the 2,135 common neutron increments. The 2,131 overlapping increments differ by 4.774 keV RMS and as much as 14.5 keV. For paper examples use the RIPL-4 distribution. See [the full distribution comparison](checks/HFB27_distribution.csv).

I used the archived AME2026 unrounded atomic mass-excess table, rejecting every input flagged #. This gives 2,687 evaluated masses and 2,592 with both coordinates at least eight. The conventional three-point indicator and increment in Sec. II are

\[
\Delta_n^{(3)}(N)=\tfrac12(-1)^N(m_{N+1}-2m_N+m_{N-1}),\qquad
R_n^{\rm OES}=\Delta_n^{(3)}(N)-\Delta_n^{(3)}(N-2).
\]

The shared mass at N−1 cancels. At ¹³³Sn the result is −443.479 keV. At ¹³⁴Sb the transverse contrast is −396.8 keV versus +440.0 keV in the archive's HFB-27 column. The sign of this discrepancy survives the website correction. I reproduced 1,002 negative contrasts among 1,006 evaluated odd-Z values, 2,151 neutron increments, the 10 model-comparison sample sizes, and the joint mask of 1,676 positions.

| Common sample | WS4 | HFB-27 | FRDM-2012 | BSkG4 |
|---|---:|---:|---:|---:|
| Mass RMSE, 2,591 masses, keV | 307.00 | 531.82 | 612.90 | 632.18 |
| Increment RMSE, 2,135 points, keV | 203.46 | 365.68 | 249.37 | 298.26 |
| Increment score relative to measured mean | 0.590 | −0.325 | 0.384 | 0.119 |
| Odd/even increment SD, 1,480 pairs | 0.666 | 1.329 | 1.029 | 1.591 |

WS4 leads the ten global point estimates on both masks, yet reverses the parity hierarchy. This is a useful distinction between predictive error on a fixed sample and reproduction of a physical pattern. The masks in the tables are different by design. Label all counts next to each metric. Calibration overlap limits predictive interpretation.

## 2. Three revisions affecting the central argument

**Sec. VI, Fig. 6 and abstract.** For a matched chain let F be minus the lower mirrored mean and R the upper mean. F+R measures valley depth. F−R tests whether the lower side contributes more. I recalculated both from individual chains, verifying the telescope identity. Intervals below are two-sided Student intervals with the same Bonferroni allocation of 0.05/7 for each separate family. They assume independent chain means and do not account for common mass-network errors.

| Neutron closure | Chains | F+R, keV [simultaneous interval] | F−R, keV [simultaneous interval] |
|---|---:|---:|---:|
| 50 | 9 | 140.4 [54.5, 226.2] | 23.3 [−82.5, 129.2] |
| 82 | 11 | 128.1 [69.5, 186.7] | 55.1 [−2.8, 113.0] |
| 126 | 9 | 163.8 [54.3, 273.2] | 110.7 [28.2, 193.2] |

Each valley is robust. Among these three cases only N=126 resolves the asymmetry at this allocation. Qualify 58%, 72% and 84% as sample estimates. The separate one-sided windows in Fig. 6(c) use different chains and cannot answer the paired question. At Z=82 the five matched values give a narrow interval, but even a uniform sign has a minimum two-sided exact sign probability of 2/32. Show both checks.

**Sec. VII, Fig. 8 and discussion H2.** The archived 1,525 coordinates are reproduced exactly by requiring complete evaluated and four-model inputs, Z+N≥40, and |N+½−M|>3 for each closure 8, 20, 28, 50, 82 and 126, where N is the lower pair index. This is a reconstructed rule for this table. It need not be the only equivalent selection. The plotted midpoint is N+½. The six input masses span N−3 to N+2, centered on N−½. The restricted analysis also requires N−Z≥4.

| Selection | Pairs | Odd/even SD | 95% resampling interval | Odd lag correlation |
|---|---:|---:|---:|---:|
| All archived pairs | 1,525 | 1.324 | [1.075, 1.606] | −0.052 |
| Restricted as in revision | 1,480 | 1.403 | [1.221, 1.598] | −0.125 |
| Also drop every pair touching a magic N | 1,418 | 1.480 | [1.317, 1.653] | −0.138 |
| Apply same distance to mass midpoint instead | 1,471 | 1.458 | [1.301, 1.628] | −0.138 |

I resampled entire Z chains 20,000 times, preserving overlapping increments. A different seed and number of resamples explain small percentile changes from the manuscript. The 62 windows touching a magic N alter the magnitude, yet removing them strengthens the hierarchy. Add this check to S15. The exclusion of N=Z was motivated by large observed values. Retain the unrestricted estimate beside it and use a prespecified selection in the next evaluation.

The odd-lag estimate is −0.12484 for 711 distinct lag pairs. If odd energies q are independent, identically distributed and the sole driver, consecutive differences share a term with opposite sign, giving covariance −Var(q) and variance 2Var(q). Their correlation is −½. The measured interval [−0.22, −0.01] in the paper disfavors this limiting case. It does not identify a unique cause. For example, with an independent additive white term of variance v, the correlation becomes −Var(q)/(2Var(q)+v). A ratio v/Var(q) near 6 reproduces the observed lag in isolation. This example does not fit the joint parity moments. A correlated curvature term or heterogeneous trends can change the lag as well. Fit the full covariance of even and odd increments at lags 0, 2 and 4, including shared mass errors, before inferring an odd-neutron correlation length. Avoid mixing a nonstationary random walk with the stationary variance formula. See the separate mean-field and pairing contributions discussed by [Satuła et al.](https://doi.org/10.1103/PhysRevLett.81.3599) and the [microscopic comparison of mass indicators](https://doi.org/10.1103/PhysRevC.65.014311).

**Appendix S4, Fig. S33 and reading guide.** The displayed quantity is the maximum range of four filter predictions. A large range can coexist with a nearly degenerate pair. I verified the 1,320 archived rows and retained the maximum range for each missing mass in each panel. For an illustrative screen, use the closest separation d, independent-input uncertainty floor u₀ from known masses, and a new 100 keV standard uncertainty with filter coefficient w. Require d>2√(u₀²+w²·100²) in keV.

| Missing mass → completed observable | Range | Closest pair | u₀ | Combined u | Pass |
|---|---:|---:|---:|---:|---|
| ⁸²Mo → ⁸⁴Mo gap | 2431.0 | 371.0 | 44.8 | 109.6 | Yes |
| ⁷⁸Zr → ⁸⁰Zr gap | 2350.0 | 375.5 | 3.3 | 100.1 | Yes |
| ²⁰⁶Pt → ²⁰⁴Pt gap | 2182.3 | 46.0 | 31.7 | 104.9 | No |
| ²⁰⁷Au → ²⁰⁵Au gap | 2195.1 | 69.0 | 28.1 | 103.9 | No |
| ¹³⁵In → ¹³⁷Sb δVpn | 352.25 | 20.75 | 10.38 | 27.07 | No |

Only 64/563 gap cells and 9/348 δVpn cells pass. At 298 and 228 cells respectively even perfect precision on the new mass would fail this screen if the other uncertainties stayed fixed. The ¹³⁵In case is borderline at zero new uncertainty. For ²⁰⁷Au the new uncertainty needs to be below about 20 keV in this approximation. This is a planning sensitivity, not a significance test or a model-selection probability. Covariance and model discrepancies can change the ordering. A measurement can still discriminate extreme predictions or constrain several filters. Add a second panel for closest-pair separation and publish the selected stencil and limiting masses.

## 3. Additional checks and editorial priorities

- **Sec. X.** The draft properly labels the 30 model score intervals marginal. I added a simultaneous sensitivity test using 20,000 common resamples across all filters. Each draw uses the same Z multiplicities for all masks. The 95th percentile of the maximum centered absolute change divided by its fixed bootstrap standard error sets the band. With 100 individual Z groups all 30 lower limits exceed zero. With 52 blocks starting at Z=8 and incrementing by two, 27 do. The three sensitive WS4 comparisons with FRDM-2012 are Δ⁽⁴⁾, Δ⁽⁵⁾ and CΔ with lower bounds −0.00013, −0.01164 and −0.00655. The first is particularly sensitive to simulation error. Keep the point ranking. Avoid a simultaneous superiority claim. Adjacent blocks only approximate interchain dependence.
- **S32.** The original 1,000 draws group neutron indicators by N and proton indicators by Z as the caption says. Changing to the coordinate held fixed by the mass differences preserves shared inputs. For even spectator number the neutron slope error changes from 3.70 to 4.84 MeV and the proton error from 5.84 to 3.80 MeV with 20,000 alternative draws. The fitted slopes 49.28 and 41.21 MeV are unchanged. Report the clustering sensitivity and fitted a,b correlation. A pooled dependence on neutron excess does not establish a causal trend at fixed A.
- **S10 and guide.** Distinguish four contributing masses from the five neutron indices spanned. A cusp can produce a large signal without isolating its microscopic origin. S33 and S34 gain a main-text reference in the proposed source edits.
- **Citations and covariance.** The repository's outstanding list has 13 uses of 10 references. Verify the original passages especially for Cakirli2005 and Brenner2006 before assigning orbital mechanisms. The complete covariance fraction is 425/2,151 (19.8%) as reported. Its median correction of 0.992 does not validate diagonal propagation on the remainder. Show sensitivity to bounds and coverage by region.

## 4. Reproduction and limits

Run `python review_checks.py` offline in this directory with Python 3.10+, NumPy and SciPy. Tested with Python 3.12.16, NumPy 2.3.5 and SciPy 1.17.0. Do not disable assertions. The script verifies SHA-256, computes the eight CSV tables in `checks/`, and does not import the paper's programs. Run `python test_sources.py /path/to/OES_202612` to validate the patch against a pinned checkout without changing the checkout. The test copies 12 files to a temporary directory, verifies Git blob identities, applies the patch, parses Python, checks TeX delimiters and key phrases, and reverses the patch byte for byte. `git apply --check /path/to/OES_sources.patch` also works from the repository root. The patch changes source text, without rebuilding generated files.

| File in inputs/ | Original path in reviewed commit |
|---|---|
| mass.mas26 | LD2026/input/mass_1.mas26 |
| models.csv | Revision 2026-12-22/inputs/model_masses.csv |
| pairs.csv | Literature/axes/v5_parity_pairs.csv |
| S33.csv | Revision 2026-12-22/data for the whole chart/S33.csv |

Website reference inputs are the unchanged `tools/data/massmodels/hfb27.txt` and `static/data/ripl4-hfb27.json` snapshots from website commit `15f76f5cfd70edb64ba6af0d02d29468722a25f1`. Both exact hashes are checked by the script.

Commit `d7da0a7b610e316b661a9ac06f13584e1cd0ac9d`. The inputs are unchanged project records. This archive leaves the active sources untouched. See [the bilingual previews](preview/README.md) for the proposed TeX and text-only PDFs. The [illustrated proofs](illustrated/README.md) now include 48 original figures per edition. All pages rendered and sample pages were inspected. The liquid-drop fits, AMDC covariance matrices and some primary references remain outside the independent checks. The full project build and visual checks remain necessary before submission.
