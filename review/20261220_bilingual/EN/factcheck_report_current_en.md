# Fact check of the current OES paper

**20 December 2026 • Parity-resolved nuclear mass filters**

Submission revision 6f05f14 contains 14 figures, 23 tables, 100 references and 318 citation uses per language. This edition carries forward the numerical replay of the December 19 text and adds the December 20 figure audit. Earlier packages cover different samples.

## Decision before submission

**Caption issue resolved.** The previous Fig. 11 caption shifted the gap interval by one neutron. The submission now gives the correct interval and clarifies the other 13 captions. All original plots are unchanged.

**Keep the two mass comparisons separate.** The 2,592-mass result measures a 2026 calibration. The 146-nucleus result uses frozen 2020 coefficients. LD9 reduces the global mass rms but increases the neutron transverse-change rms. The local neutron increment comparison remains inconclusive overall.

**Retain the reference limitations.** The manuscript and the claim register agree on every key and source line. Thirteen passages in ten sources still require the original text. One additional occurrence is only partially supported by its individual citation. These are separate from numerical validation.

## What was repeated

The independent replay constructs filters from mass excesses, re-estimates the two liquid-drop models, repeats the matched-chain bootstrap, and compares all 29 groups of filter results. It checks the 360 mass inputs of Fig. 14, the nine-mass contrast, alternative inputs, and the linkage from citations to the current text.

The Fig. 11 verification separately inspects the vector paths and propagates the saved AMDC blocks. Results for other covariance matrices, historical model tables, original experimental publications and reference passages retain their stated provenance. The replay does not repeat the underlying AME adjustment or establish independent prediction dates.

**Files.** See the sibling 20261220_current directory for results.txt, filter_checks.csv, closure_checks.csv and exponents.csv. The new citation_checks.csv maps 318 references to the submission sources. Numbering follows the paper.

---

# Figures 1 to 5 and Tables I to IV

## Kernel definitions and input selection

A central proton number of at least eight and non-extrapolated inputs define the filter sample. The separate mass-fit cut applies to every fitted nucleus. Treating these two masks as identical loses legitimate filter results. An evaluated mass can incorporate indirect constraints from the mass network.

For fixed proton number, use the mass excess $m_N$ in keV. The three-point indicator and its two-neutron increment are

$$\Delta^{(3)}_n(N)=\frac{(-1)^N}{2}(m_{N+1}-2m_N+m_{N-1}),\qquad R^{\mathrm{OES}}_n(N)=\Delta^{(3)}_n(N)-\Delta^{(3)}_n(N-2).$$

**Figure 1.** Subtraction cancels the shared $m_{N-1}$ coefficient. The resulting four nonzero coefficients have squared sum 2.5. Independent equal errors of 5 keV would therefore give 7.91 keV. A common mass offset cancels. This error example is analytical.

**Figure 2.** The archived 40 global scores give WS4 the largest point estimate on each of ten observables. The centred score is $S_\mu=1-\sum_i(y_i-\hat y_i)^2/\sum_i(y_i-\bar y)^2$ on the same nuclei. A negative score means predicting that mean does better. This check compares the stored scores. It does not establish pairwise significance or re-read the four raw mass-model distributions.

**Figure 3.** A mass has integer coordinates. The sum and average of adjacent residuals use a half-integer label. In particular, assigning a half-step field to an integer nuclide changes the interpretation without changing the array values. The K coordinate has an additional offset from the gap midpoint, detailed below.

**Figures 4 and 5.** The chain plots support comparisons at common measured positions. Reconstructed neutron counts are 2,379 two-neutron separation energies, 2,170 gaps, 2,356 three-point indicators and 2,151 increments. Counts differ because each observable requires a different set of masses. Agreement with the counts is a numerical control. The interpretation of individual regional features as deformation remains conditional on structural evidence.

Table IV uses synthetic input perturbations. Its response amplitudes are properties of the filters. An observed small mass error alone cannot identify the cause of a nuclear structure signal.

---

# Figure 6 and Tables V to VII

## Matched windows across shell closures

The same chain contributes both the upper and lower average. The lower window starts at $M-4$ for the mirrored definition and at $M-5$ for the alternative. Both use four values. The upper window starts at $M+3$. Below, changes and simultaneous 95% intervals are in keV. The alternative column shows the original unadjusted point estimate on its own matched sample.

| Closure | Chains | Mirrored | Simultaneous | Alternative |
|:---|---:|---:|---:|---:|
| n 28 | 7 | 126 | [-82, 365] | 223 |
| n 50 | 9 | 140 | [79, 197] | 116 |
| n 82 | 11 | 128 | [84, 173] | 80 |
| n 126 | 9 | 164 | [86, 238] | 126 |
| p 28 | 3 | 226 | [178, 283] | 228 |
| p 50 | 5 | -100 | [-173, -41] | -15 |
| p 82 | 5 | 195 | [175, 213] | 135 |

The fixed seed 20261218 and 100,000 chain draws reproduce the published intervals for the neutron closures. The simultaneous percentile tails use $0.025/7$ and $1-0.025/7$ for seven comparisons. The small isotone samples make the proton estimates sensitive to individual chains, particularly at $Z=28$.

**A useful falsification check.** At $N=28$ the alternative window gives 223 keV for six chains. The mirrored version gives 126 keV for seven. The simultaneous interval includes zero. A general claim of recovery at every closure would exceed the evidence. At $N=126$ the increase across the two windows survives even though the upper mean alone has a simultaneous interval of $[-36,92]$ keV.

## Figure 7 and Tables VIII to IX

There are 1,525 adjacent pairs and 1,395 overlaps with a following pair. Keeping the two parity sequences separate gives sample standard deviations of 118.365 and 156.708 keV, ratio 1.32394. The signed scale $\mathrm{sgn}(D)\sqrt{|D|}$ with $D=2(\sigma_O^2-\sigma_E^2)/3$ is 83.85 keV. This statistic does not establish a unique pairing mechanism.

For $(K,\bar A)=(E-O,(E+O)/2)$ the measured Pearson coefficient is $-0.2852$. The archived pair values give $+0.3079$ for WS4, $-0.3606$ for HFB-27, $+0.1021$ for FRDM-2012 and $-0.5122$ for BSkG4. The globally highest-scoring model therefore reverses the parity ordering. Pairwise resampling would ignore repeated increments.

---

# Figures 8 to 10 and Tables X to XIII

## Odd-proton suppression and the two cores

The nine-input contrast is the neutron three-point indicator at $Z$ minus the average at $Z-1$ and $Z+1$. The two orientations share the same nine masses. Exchanging the axes changes the parity factor. The replay compared both central values and the neutron diagonal standard uncertainty for all 1,970 eligible positions with the archived contrast table.

Among 1,006 odd-$Z$ positions, 1,002 are negative. The four positive estimates are in $^{15}$F and $^{182,183,184}$Tl. These exceptions require state-specific interpretation. A sign frequency alone cannot isolate a particular interaction.

The change of contrast over two neutron numbers uses combined weights. For diagonal errors use $u_d^2=\sum_i w_i^2u_i^2$. The upper bound $u_{\max}=\sum_i |w_i|u_i$ follows from the covariance inequality. It is an upper bound on a standard deviation, not an observed standard deviation.

| Nucleus | Change (keV) | Diagonal (keV) | Upper bound (keV) |
|:---|---:|---:|---:|
| 136 Sb | 52.82 | 10.61 | 26.27 |
| 137 Sb | 115.12 | 37.38 | 67.22 |
| 212 Bi | 124.87 | 1.72 | 4.01 |
| 213 Bi | 136.19 | 5.94 | 10.13 |
| 214 Bi | 155.22 | 12.08 | 20.60 |
| 215 Bi | 104.00 | 15.45 | 28.60 |

For the second Sb point, the ratio falls from 3.08 to 1.71 if the upper bound is used. Even the least separated Bi point remains above 3.6 on this conservative scale.

## Alternative mass inputs

All 18 records in mass_sources.csv reproduce the recorded mass changes and quadrature sums using AME2026 and the archived experimental entries. The $^{204}$Pt difference is $+116.274$ keV with quadrature uncertainty 11.906 keV. Shared inputs can change a significance estimate.

Substituting only the six JYFLTRAP Ba entries gives $-170.37$, $-108.78$, $+19.42$ and $+55.90$ keV at 90.5 through 93.5. The zero crossing falls between 91.5 and 92.5. Figure 11 uses the unmodified evaluation.

---

# Figure 11 and Table XVIII

![Original Figure 11](figures/K90.png)

**Correct interval.** Both $N$ and $Z$ are integers. The residual indices at $x=90.5$ are 90 and 91. The gap indices are 89 and 90. The six masses span 87 through 92. At fixed $Z$, the plotted quantity is

$$K(N+1/2)=\tfrac12[\delta_{2n}(N)-\delta_{2n}(N-1)].$$

All 130 coloured positions agree with the six-mass calculation within $10^{-6}$ keV. The 13 hatched positions lack complete non-extrapolated inputs. The extrema are $-494.792$ and $+508.4715$ keV. The original ticks at 500 keV in magnitude were inside the actual scale, which extends to 520 keV on each side.

**Geometry check.** Each original language version passed checks of 260 projected end faces, 130 colour fills, 20 section markers and error bars and three vertical guides. Reading the old caption literally selects a neighbouring value of opposite sign in 41 of 117 comparisons.

**Ba and Sm.** The column at $x=90.5$ gives $-191.626\pm8.425$ and $+280.270\pm1.505$ keV with diagonal errors. The corresponding Sm covariance uncertainty is 0.752 keV. Ba lacks complete covariance here. Combining both adjacent columns first gives a change between the gaps at 88 and 90 of $-416.518$ keV in Ba and $+13.655$ keV in Sm.

---

# Figures 12 to 14 and Tables XIV to XXIII

## Model ranking and changes between evaluations

The 40 score entries span ten observables and four models. The WS4 point ranking does not survive every local test. In particular, the parity correlation has the opposite sign to the measured one. A global residual score is sensitive to the population of nuclei and to how the baseline mean is defined.

Rechecking the mass differences in Table XIX gives four dominant inputs for the nine changes above the three-unit threshold. The contributions are three each for $^{67}$Fe and $^{243}$Np, two for $^{145}$Tb and one for $^{30}$Ar. Correlation between mass evaluations precludes interpreting this screening statistic as a calibrated independent Gaussian significance.

The two strict candidates in Table XX are $^{68}$Co and $^{80}$Y. The recorded value for $^{68}$As is 1.996. Rounding to 2.00 before applying the cut would misclassify it. These rankings come from the paper's screen. The full model and assignment screen was not rerun here.

## Covariance and the local endpoint

Of 2,151 neutron increments, 425 have full covariance and 2,136 enter the liquid-drop comparison. Their intersection contains 424. The ratio of medians and the median of ratios differ. The former is 0.982 and the latter is 0.992 in the archived calculation. These estimates concern the propagated measurement uncertainty. They do not measure error in the fitted model.

The 60 endpoint changes use 360 input occurrences across 11, 17, 21 and 11 isotopic chains at 28, 50, 82 and 126. Every position, coefficient, mass, standard uncertainty, weighted sum, diagonal error and correlation-independent upper bound was rechecked. Only six endpoint rows have a stored full uncertainty.

For Sn at 82 the two triplets contain masses 129 through 131 and 133 through 135. Neither triplet uses the $^{132}$Sn mass. The measured $-513.2945$ keV has diagonal uncertainty 4.0567 keV and upper bound 8.706 keV. A smaller uncertainty on $^{132}$Sn alone cannot change this endpoint result.

The historical coefficients in Table XXIII remain comparisons at fixed parameters. They were not included in the independent refit.

---

# Liquid-drop calibration and transfer

**Reconstruction.** The calculation uses scaled columns and a singular-value least-squares solver at fixed exponent. Both design matrices have full column rank. The normalized condition numbers on AME2026 are 128.34 and 1,331.25. The latter cautions against interpreting an individual coefficient in isolation.

| Evaluation and selection | Count | LD5 rms (MeV) | LD9 rms (MeV) |
|:---|---:|---:|---:|
| AME2020 calibration | 2457 | 3.07847 | 2.41744 |
| AME2026 calibration | 2592 | 3.17826 | 2.44570 |
| Frozen AME2020 on added nuclei | 146 | 4.62028 | 2.91827 |

The mass tables yield 148 additions. AME2026 Part I reports 142 in prose. The existing figure audit matched 148 red markers, with no identifiable set of six exclusions. The mass fit omits $^{9}$N and $^{18}$Mg. The common four-model comparison additionally omits $^{28}$O. A table count, a model fit and four-model coverage thus answer different questions.

## Exponent sensitivity

In AME2026 the mass-minimizing exponents are 0.47024 and 0.39703 for LD5 and LD9. Ten contiguous proton-number blocks give 0.55207 and 0.42309. The AME2020 LD9 block calculation gives 0.36496. The production comparison retains 0.5 and 0.36496. In the coefficient archive these fits are called Fixed and Curvature.

## Independent paired bootstrap

The same chains were drawn for both models 20,000 times at fixed coefficients using seed 91001. Entries are LD9 minus LD5 rms errors in keV. Each interval is marginal.

| Observable | Count | Change | 95% interval |
|:---|---:|---:|---:|
| Neutron increment | 2136 | −5.33 | [−34.39, 25.12] |
| Even subset | 1057 | −40.26 | [−74.77, −11.48] |
| Odd subset | 1079 | +46.53 | [−0.73, 96.41] |
| Transverse change C | 1758 | +22.43 | [−23.80, 71.54] |

Only the even interval excludes zero. The test addresses chain composition at fixed fits. It does not correct for selecting a result across many filters or for dependence between overlapping chains.

---

# All filter groups

The counts refer to non-extrapolated mass combinations at central $Z$ of at least eight. Fit counts require all needed model masses. Errors are unweighted rms in keV. All 29 counts, all 29 fit counts and all 58 model rms values match the archived summary within $10^{-5}$ keV. The maximum absolute discrepancy is below $3\times 10^{-8}$ keV.

| Axis and filter | Count | Fit count | LD5 | LD9 |
|:---|---:|---:|---:|---:|
| n / Abar | 2040 | 2025 | 229.74 | 230.42 |
| n / C | 1773 | 1758 | 190.50 | 212.93 |
| n / CD | 1970 | 1953 | 381.32 | 330.00 |
| n / D3 | 2356 | 2341 | 383.73 | 330.20 |
| n / D4 | 2246 | 2231 | 348.75 | 295.91 |
| n / D5 | 2141 | 2126 | 335.41 | 282.65 |
| n / End | 60 | 60 | 312.84 | 309.70 |
| n / G | 1848 | 1833 | 377.57 | 373.05 |
| n / K | 2040 | 2025 | 448.29 | 422.91 |
| n / R | 2151 | 2136 | 318.75 | 313.42 |
| n / Roes | 2151 | 2136 | 318.75 | 313.42 |
| n / S1 | 2473 | 2458 | 777.07 | 622.09 |
| n / S2 | 2379 | 2364 | 1317.96 | 1046.73 |
| n / V1 | 2258 | 2235 | 456.31 | 382.13 |
| n / Vpn | 2077 | 2049 | 177.74 | 110.33 |
| n / gap | 2170 | 2155 | 1042.90 | 930.95 |
| p / Abar | 1781 | 1749 | 251.91 | 251.38 |
| p / C | 1686 | 1659 | 197.18 | 215.16 |
| p / CD | 1970 | 1953 | 381.32 | 330.00 |
| p / D3 | 2234 | 2215 | 371.32 | 315.59 |
| p / D4 | 2083 | 2056 | 311.18 | 267.26 |
| p / D5 | 1924 | 1900 | 291.96 | 248.80 |
| p / G | 1488 | 1461 | 391.35 | 387.80 |
| p / K | 1781 | 1749 | 480.54 | 453.73 |
| p / R | 1945 | 1910 | 351.00 | 344.72 |
| p / Roes | 1945 | 1910 | 351.00 | 344.72 |
| p / S1 | 2401 | 2377 | 940.33 | 601.05 |
| p / S2 | 2304 | 2272 | 1612.93 | 982.61 |
| p / gap | 1987 | 1963 | 1294.67 | 985.92 |

The total of 57,662 rows includes overlapping windows, both axes, and sign-related quantities. R and Roes have identical rms because they differ by a parity sign. CD denotes the transverse contrast and C its two-step change. End denotes the six-mass endpoint. V1 and Vpn use steps of one and two, respectively.

---

# Reference checks and remaining evidence

The English and Chinese TeX sources each contain 318 uses of 100 distinct references. Matching the citation key, bibliography position and line number against every row gives 318 of 318 matches per language. This tests identification. It cannot certify that an original publication supports a particular inference.

## Original passages still needed

| Reference key | Ref. | Uses | English lines | Chinese lines |
|:---|---:|---:|---:|---:|
| Radon1997 | 5 | 1 | 35 | 46 |
| Bollen2006 | 7 | 1 | 35 | 46 |
| Fu2026 | 13 | 1 | 35 | 46 |
| Rinta2004 | 31 | 1 | 47 | 58 |
| Cakirli2005 | 49 | 2 | 67, 119 | 79, 122 |
| Brenner2006 | 50 | 2 | 67, 119 | 79, 123 |
| Garvey1969 | 60 | 1 | 74 | 86 |
| BohrMottelson1969 | 83 | 2 | 89, 111 | 100, 117 |
| RingSchuck1980 | 84 | 1 | 111 | 117 |
| LDM66 | 94 | 1 | 1353 | 1352 |

The register flags thirteen uses of ten references. Two original abstracts directly support the narrow claims at English line 35. Bollen reports a 280 eV mass uncertainty for $^{38}$Ca (PMID 16712152). Fu confirms multireflection time-of-flight measurements of neutron-rich Ar (PMID 42628046). Full-text flags are retained.  The Cakirli erratum corrects the published uncertainties by a factor of four while retaining the central values. Garvey concerns the mass relations. The two books cover the mass formula or blocking. The LDM66 entry needs the journal discussion of macroscopic and shell contributions.

An additional occurrence of Otsuka2020 at English line 43 and Chinese line 54 has partial support. The register assigns the specific silicon example to Ref. 20. Keep the two citations attached to the appropriate claims.

## Evidence boundary

The CSV preserves the original review status and source URLs. No new external full-text clearance is inferred here. Line numbers refer to the submission at 6f05f14.

For reproduction run recalculate.py first, then the separate Figure 11 scripts described in README.md. Repeating the original full adjustment, mass-model imports or every historical bootstrap requires the independent project packages linked there.

---

# Reading the revised figures

**Coordinates and units.** Figure 1 uses integer offsets and dimensionless weights, with logarithmic gain and frequency axes. Figure 2 uses linear normalized frequency. Figures 3 and 10 place adjacent residual pairs at $N+1/2$. In Fig. 4 only the first two rows use MeV. Fig. 5 uses keV throughout.

**Map limits.** Recalculation of all 8004 cells in Fig. 3 gave a maximum absolute discrepancy below $3\times10^{-11}$ keV. Beyond the four color limits lie 175, 33, 191 and 74 cells. Use the numerical table to compare saturated colors.

**Selection and scales.** The dotted line in Fig. 6(a) marks zero distance. The dashed separator in (b) divides neutron and proton groups. Figure 7 retains 366, 625, 979, 1351 and 1484 pairs at inclusive limits of 5, 10, 20, 50 and 100 keV. All 1857 horizontal values in Fig. 8 are positive, from 130.13 to 4078.43 keV. Figure 9 uses integer offsets relative to the Ni, Sn and Pb cores.

**Interpretation.** Figure 11 retains the corrected residual coordinate. All 12 shifts in Fig. 12 use AME2026 minus AME2020. In Fig. 13 take the median after forming individual ratios. Fig. 14 uses six inputs per chain, excluding the closure mass.
