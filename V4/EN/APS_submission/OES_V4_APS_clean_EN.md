---
title: "Parity-resolved finite-difference diagnostics of nuclear masses: AME2026 and global mass models"
author: "Zhuang Ge"
date: "17 December 2026"
---

Department of Physics, University of Jyväskylä, P.O. Box 35, FI-40014 Jyväskylä, Finland

## Abstract

Local mass differences probe changes in nuclear binding associated with pairing, shell structure and proton–neutron interactions, but their algebra does not uniquely separate these mechanisms. We investigate parity-resolved finite-difference diagnostics using AME2026 and four global mass models (WS4, HFB-27, FRDM-2012 and BSkG4). We derive exact kernel identities, establish their polynomial rejection properties, and quantify shared-mass and parity effects. In 1525 neutron positions away from standard closures, the negative association between the difference and average of adjacent odd–even-staggering increments is explained in Pearson covariance by unequal even- and odd-parity variances. The almost vanishing pooled rank association between a transverse staggering contrast and the conventional proton–neutron double difference conceals correlations of opposite sign in the individual parity classes. On a common support of 1614 neutron and 1348 proton positions, the difference diagnostic has the highest zero-reference skill among five investigated local diagnostics for all four models; the transverse increment is generally more challenging. Chain-block sensitivity supports positive post-closure increments most clearly for neutron numbers 50 and 82 and proton numbers 50 and 82, conditional on the specified windows and observed nuclei. Positive transverse increments in Sb and Bi motivate targeted studies of odd-nucleon structure, not a unique microscopic assignment. Official primary-nuclide covariances permit full propagation for a subset of stencils only. These results establish a reproducible descriptive benchmark and quantitative targets for theory and further mass measurements.

## I. Introduction

Nuclear masses encode the total binding energy, including mean-field, pairing, shell, deformation and residual-interaction contributions. Local differences suppress selected smooth trends while amplifying changes in the mass surface. Staggering of binding energies is not identical to the pairing gap: blocking, mean-field level spacing, deformation and time-odd polarization all contribute [3–5]. Progress beyond the standard three-, four- and five-point formulas should therefore be assessed by the independent information and robustness of a diagnostic, not by an asserted isolation of physical Hamiltonian terms.

Mass relations across both neutron and proton numbers have long been used to investigate correlations [6–8]. Near doubly magic nuclei, mass measurements beyond $^{132}$Sn have shown unusual staggering [9]; recent TITAN measurements of $^{137,138}$Sb and HFB calculations examine the interplay of shell structure and pairing in this same region [10]. We ask three narrower questions: (i) which components of a mass surface are rejected exactly by specified linear kernels; (ii) how do parity and the choice of baseline affect empirical correlations and model comparisons; and (iii) which observed local structures are robust enough to motivate future experiments? The analysis is a retrospective benchmark of evaluated masses, not a blind prediction test.

## II. Definitions and exact properties

Use atomic mass excess $m(Z,N)$ in keV. All affine rest-mass terms cancel in the operators. For neutrons let $s=(-1)^N$ and omit $Z$ where unambiguous. Define

$$D(N)=m(N-1)-2m(N)+m(N+1),\qquad \Delta_3(N)=\tfrac{s}{2} D(N).$$

The sign gives a positive conventional staggering for a positive extra binding of even nuclei. The neutron same-parity increment is

$$R(N)=\tfrac12[D(N)-D(N-2)],\qquad r(N)=sR(N)=\Delta_3(N)-\Delta_3(N-2).$$

It compares two OES values separated by two nucleons; no division by two is implied. With $S_{2n}(N)=m(N-2)+2m_n-m(N)$, $R$ is minus one half of the unit-step second difference of $S_{2n}$. Its four nonzero mass weights, centered on $N-1$, are $(-1/2,1,-1,1/2)$ at offsets $(-2,-1,1,2)$. The exact frequency gain is $4|\sin k|\sin^2(k/2)$; it vanishes at $k=0,\pi$, behaving as $|k|^3$ near zero and $4|q|$ near $\pi+q$. A constant staggering amplitude and a quadratic mass background vanish, but changing amplitude and cubic background do not.

For adjacent indices define

$$K=R(N)+R(N+1),\qquad \bar A=\tfrac12[r(N)+r(N+1)],$$

$$G(N)=\bar A(N+2)-\bar A(N).$$

Here $\bar A(N)$ denotes the adjacent pair beginning at $N$. The mass-kernel center for $K$ and $\bar A$ is $N-1/2$, although the separation-energy residual pair has label $N+1/2$; the mass center of $G$ is $N+1/2$. In result tables and figures the stored integer index is the starting pair index, not a claim about a physical nucleus at a half-integer. The six weights of $K$ are $(-1,1,2,-2,-1,1)/2$; those of $\bar A$ are $s(-1,3,-2,-2,3,-1)/4$. The scalar product is zero for equal independent mass errors at the same index, but not necessarily for unequal or correlated errors or displaced kernels. $K$ rejects mass polynomials of degree at most two and constant/linear staggering; $\bar A$ rejects smooth polynomials through degree three and constant staggering. For an even reference index and $x=N-N_0$, the counterexamples $K[x^3]=12$, $K[(-1)^N x^2]=8$ and $\bar A[x^4]=-12$ demonstrate leakage. The labels neither identify a shell gap nor measure a pairing field. For a slowly varying OES slope $g$, $\bar A\simeq2g$; $G$ corresponds to a fourfold second derivative in the slow-gap convention.

Define the transverse contrast and its same-parity change,

$$C_\Delta(Z,N)=\Delta_3(Z,N)-\tfrac12[\Delta_3(Z-1,N)+\Delta_3(Z+1,N)],$$

$$C(Z,N)=C_\Delta(Z,N)-C_\Delta(Z,N-2).$$

The former uses nine masses and the latter twelve; the weights have squared norms 2.25 and 3.75 respectively. These are local contrasts, not interaction matrix elements. The conventional backward two-step double difference is

$$\delta V_{pn}(Z,N)=-\tfrac14[m(Z,N)-m(Z,N-2)-m(Z-2,N)+m(Z-2,N-2)].$$

Using unit-step mixed differences, the transverse contrast itself is a further difference, so a shared mathematical dependence is expected. Smooth nonseparable background terms (e.g., $N^2Z^2$) and a Wigner cusp near $N=Z$ can generate transverse structure. Proton analogues exchange $N$ and $Z$.

## III. Data, covariance and evaluation

The unrounded AME2026 table [1,2] supplied with the analysis was independently downloaded from AMDC and matched byte-for-byte; it includes 3723 records, of which 2687 have no extrapolation marker. A filter is accepted only if all required masses exist and none is marked as extrapolated; the archived “clean” mask additionally imposes the original analysis restrictions. Model support is intersected explicitly (including $Z\ge8$ in the filter benchmark). Tables retain per-filter and common-five support; AME evaluations are not independent experimental observations. Four documented tables [11–14] are compared on matched samples; BSkG5 [15] exists but its mass table was not retrieved and is not included. The common mass set for $N,Z\ge8$ includes 2591 entries: the BSkG4 tabulation does not include $^{28}$O, and we do not impute it. Corresponding mass RMS residuals in model order are 307.00, 531.82, 612.90 and 632.18 keV.

For a vector of masses, $F=Wm$ and

$$\Sigma_F=W\Sigma_m W^T,\qquad \sigma_F^2=w^T\Sigma_m w.$$

In the absence of all covariances report $\sigma_{\mathrm{diag}}=(\sum w_i^2\sigma_i^2)^{1/2}$ only as a diagonal approximation; the arbitrary-correlation upper bound is $\sigma_{\max}=\sum |w_i|\sigma_i$. The official AME2026 covariance matrix contains 1491 diagonal entries and 1,112,286 lower-triangle records, including non-ground-state/special entries. 1338 non-extrapolated ground-state diagonals match the mass IDs. Conversion from nano-u squared uses $(0.00093149410242\ {\mathrm{keV}})^2$. A stencil receives full propagation only if every matrix entry exists, the diagonal agrees within the documented 2% or 0.001-keV tolerance, and the submatrix passes a positive-semidefinite numerical check. Complete covariance is available for 3249 of 27,602 non-extrapolated non-$R$ rows; the median full-to-diagonal uncertainty ratio is 0.993 (5th–95th percentiles 0.368–1.002). No omitted matrix entry is set to zero. This does not resolve secondary-mass or cross-edition correlations.

All 42,375 exported non-$R$ experimental rows were independently recomputed, with agreement to $10^{-6}$ keV in value and diagonal uncertainty and exact agreement of extrapolation flags. The historical audit also checked the corresponding available model rows. Observable values and experimental errors must not be confused with the spread across nuclei. The confidence intervals below resample observed chains, not individual measurements, and do not establish population-level inference over arbitrary nuclear regions.

## IV. Parity and apparent independence

Let $E$ and $O$ be the even- and odd-index $r$ values in an adjacent pair. Irrespective of stored parity, $K=E-O$ and $\bar A=(E+O)/2$. Hence

$$\operatorname{Cov}(K,\bar A)=\tfrac12[\operatorname{Var}(E)-\operatorname{Var}(O)].$$

This identity holds regardless of correlations between $E$ and $O$. In the 1525 clean neutron pairs with $A\ge40$ and pair label more than three nucleons from conventional closures, $\sigma_E=118.326$ and $\sigma_O=156.657$ keV, giving covariance $-5270.126$ keV$^2$, Pearson $-0.2852$ and Spearman $-0.3231$. For WS4, HFB-27, FRDM-2012 and BSkG4, Spearman coefficients are $+0.438,-0.362,+0.020,-0.441$; the covariance sign in each model follows its parity variance difference.

![Even- and odd-index dispersions and corresponding correlations on the same 1525 neutron pairs. The covariance identity fixes the Pearson covariance; disagreement with data is a parity-dispersion diagnostic, not proof of an independent mechanism.](../../figures/EN/01_parity_variance.png){width=95%}

A circular rotation of each contiguous unique odd-index sequence within an isotopic chain, with repeated pair assignments reconstructed, yields a mean rank coefficient of $-0.273$ (central 95% of 2500 rotations: $[-0.289,-0.257]$). It demonstrates that a strong negative association can survive removal of local alignment; the rotation is not a calibrated physical null or a significance test.

The pooled rank correlation between $C_\Delta$ and $\delta V_{pn}$ is 0.0057 over 1857 common positions. Stratification by $(Z\bmod2,N\bmod2)$ gives $+0.695$ (462), $+0.684$ (469), $-0.682$ (465), and $-0.684$ (461); multiplying the contrast by $(-1)^Z$ gives $+0.687$. Pooling masks parity structure. Neither a small pooled coefficient nor orthogonality of selected kernels proves independence.

![Parity-conditioned mixed correlations and illustrative within-chain rotations. The parity strata are fixed before calculating ranks; rotation intervals summarize the generated ensemble rather than a physical null distribution.](../../figures/EN/02_correlation_diagnostics.png){width=95%}

## V. Matched global-model benchmark

For a fixed accepted set, define residual $e_i=y_i-\hat y_i$, RMS residual, signed bias, and three descriptive scores

$$Q_b=1-\frac{\langle e^2\rangle}{\langle(y-b)^2\rangle},$$

where $b=0$, the sample mean, or the corresponding parity-class mean. These empirical references may use the target sample and are not trained predictors. Negative scores imply a larger mean-square residual than the chosen baseline. For neutron $\Delta_3$ (2340 common positions), zero-reference scores are 0.965, 0.897, 0.950 and 0.916, whereas mean-reference scores are 0.778, 0.348, 0.683 and 0.473. High positive means can inflate zero-reference skill.

![Neutron diagnostic skill under zero and mean reference on matched model support. All scores are dimensionless; negative values are retained. The complete numerical table also includes parity-mean baselines, absolute RMS residuals and sample sizes.](../../figures/EN/03_model_skill.png){width=95%}

Intersecting the five new diagnostics $r,K,\bar A,G,C$ gives 1614 neutron and 1348 proton locations. Neutron $K$ mean-reference scores are 0.730, 0.308, 0.539, 0.392, compared with $C$ scores 0.304, -1.482, -0.519, -0.787. For protons the respective $K$ scores are 0.632, 0.251, 0.437, 0.268 and $C$ scores 0.095, -2.135, -0.677, -0.921. All four models give larger zero-reference skill for $K$ than for the other four diagnostics on both supports. This ranking describes the available mass tables and may reflect different variance scales, shared residuals and model calibration.

![Mean-reference scores for the five diagnostics on their shared neutron and proton supports. Each point uses the identical positions for that direction and model; score differences are descriptive, not independent hypothesis tests.](../../figures/EN/06_common_support.png){width=95%}

An edition-new subset gives a temporal sensitivity check, not a training-independent forecast because measurements and model calibrations overlap. For example, 155 neutron $\bar A$ positions selected by the archived edition-new flag yield RMS residuals 187.7, 317.8, 193.4, and 269.5 keV. The BSkG4 internal proxy comparison on the 1525 parity pairs gives Spearman correlations of experimental $K$ with calculated gap increment and deformation increment of -0.076 and +0.063, and of experimental $\bar A$ of +0.321 and +0.165. Corresponding BSkG4-derived diagnostic correlations are -0.250/+0.116 and +0.636/+0.110. These proxy associations are model-dependent and not direct experimental measurements of either microscopic contribution.

## VI. Post-closure and transverse contrasts

We report $r$ within selected offsets $+3$ to $+6$ of a closure as an unweighted location mean, using 30,000 chain-block bootstrap replicates, adjacent-chain pairs as a sensitivity check, equal-chain averages and complete-window estimates. The $A\ge40$ all-chart means are -34.87 keV (neutron) and -4.69 keV (proton); removing these post-closure windows gives -47.46 and -22.56 keV, respectively. The post-closure reference is therefore not the all-chart mean.

For neutron closures 28, 50, 82 and 126 the estimated means are +54.4, +50.3, +55.7 and +21.9 keV with 55, 77, 88 and 45 positions. For proton closures 28, 50 and 82 they are +112.7, +79.3 and +72.6 keV with 80, 112 and 105 positions. The marginal interval for neutron 28 reaches approximately zero and the adjacent-chain interval includes zero; neutron 126 also includes zero. A conservative Bonferroni percentile adjustment over the 28 reported closure/window combinations for the primary window leaves positive lower bounds for neutron 50/82 and proton 50/82, but not neutron 28/126 or proton 28. Other windows can change inference; the procedure conditions on the observed chains and is not a complete treatment of spatial dependence.

![Post-closure location means, chain-block intervals and sensitivity to average construction. Chain counts, adjacent-block intervals, parity means, complete-window means and the 28-test adjusted quantiles are included in the supplementary CSV.](../../figures/EN/04_post_closure.png){width=95%}

The odd-$Z$ Sb and Bi chains show substantial transverse contrasts near neutron closures. In Sb $C(N=85)=52.8155$ keV and $C(86)=115.124$ keV; diagonal uncertainties are 10.614 and 37.383 keV, with conservative upper bounds 26.269 and 67.219 keV. In Bi $C(130)=136.189$ keV, diagonal uncertainty 5.938 keV, upper bound 10.126 keV. No full covariance stencil is available for these selected contrasts. Therefore the Bi feature is better resolved than the Sb recovery under the available uncertainty assumptions. These are selected local examples; neither exhaustive uniqueness nor a microscopic origin is asserted.

![Neutron transverse contrast and same-parity increment for Sb and Bi versus closure distance, with diagonal and conservative uncertainty bounds and four model curves. The coordinate is the stored neutron index minus the relevant magic number.](../../figures/EN/05_Sb_Bi.png){width=95%}

Simpson et al. [10] report TITAN mass excesses -60037(20) and -54379(68) keV for $^{137}$Sb and $^{138}$Sb. The archived AME2026 values are -60013.806(6.026) and -54380.515(67.068) keV. AME2026 Part I includes the TITAN $^{137}$Sb–$^{137}$Cs and $^{138}$Sb–$^{138}$Ba inputs under 26Si.A; Part II gives 9.5% influence for the $^{137}$Sb–$^{137}$Cs input and 90.5% for the $^{137}$Sb–$^{136}$Xe input. The $^{138}$Sb TITAN input is listed as secondary. Thus the AME-derived contrasts are not independent confirmation of the TITAN experiment. The same study reports even-$Z$ shell effects and emphasizes the difficulty of interpreting odd-$Z$ nuclei. Quantitative comparisons to explicit blocked HFB and shell-model configurations, including spin/parity assignments, are needed to distinguish deformation, shell evolution and residual interaction explanations.

## VII. Edition sensitivity and prospective tests

A historical screen compares evaluation changes against model residual directions. After removing the equivalent neutron/proton representation of the $C_\Delta$ stencil at $^{80}$Y, three distinct flagged cases remain: proton $\bar A$ at $^{68}$Co, neutron $C_\Delta$ at $^{80}$Y, and neutron $C$ at $^{68}$As. Their archived standardizations relative to 2020 systematics are -2.507, +2.210, +2.043; model-side signed residuals are respectively positive, negative and positive. The weakest model-side magnitude in the $^{80}$Y case is 1.019. These exploratory values use historical marginal errors and NUBASE2020-derived inputs, not reconstructed AME cross-edition covariance. Overlap, selection and Wigner contributions prohibit identifying new states or new physics from the screen. The exact mass contributors and signed weights accompany the analysis.

Falsifiable next steps are to obtain independent high-precision masses for the key contrast stencils; evaluate the effect of independently constrained deformation, odd-particle blocking and pairing in matched microscopic calculations; establish physical uncertainty via the AME response/influence transformation for secondary masses; and compare frozen pre-measurement predictions to truly withheld mass observations. For a prospective test, fix the diagnostic, isotope panel, accuracy threshold and covariance treatment before the measurement.

## VIII. Conclusion

Parity-resolved finite differences expose distinctive and reproducible structures in the AME2026 mass surface and in four global mass models. Their exact properties concern algebraic rejection orders rather than unique shell, pairing or proton–neutron components. The two apparent independence tests fail after parity is taken into account. Matched centered scores are a more demanding description of model agreement, and the post-closure and Sb/Bi studies provide specific targets for quantitative microscopic and experimental work. Independent predictions and complete covariance information remain essential for physical discovery claims.

## Data availability

The analysis scripts, archived source data, signed kernels, numerical results and figure-generation scripts are retained in the author’s project repository. The supplemental reproducibility material accompanies this manuscript. A stable public archival identifier and author-approved release of the data/code package should be established before publication.

## References

[1] W. J. Huang et al., Chinese Phys. C **50**, 120002 (2026), [doi:10.1088/1674-1137/aebcec](https://doi.org/10.1088/1674-1137/aebcec).

[2] W. J. Huang et al., Chinese Phys. C **50**, 120003 (2026), [doi:10.1088/1674-1137/aebceb](https://doi.org/10.1088/1674-1137/aebceb).

[3] W. Satuła, J. Dobaczewski and W. Nazarewicz, Phys. Rev. Lett. **81**, 3599 (1998), [doi:10.1103/PhysRevLett.81.3599](https://doi.org/10.1103/PhysRevLett.81.3599).

[4] J. Dobaczewski et al., Phys. Rev. C **63**, 024308 (2001), [doi:10.1103/PhysRevC.63.024308](https://doi.org/10.1103/PhysRevC.63.024308).

[5] T. Duguet et al., Phys. Rev. C **65**, 014311 (2002), [doi:10.1103/PhysRevC.65.014311](https://doi.org/10.1103/PhysRevC.65.014311).

[6] A. S. Jensen, P. G. Hansen and B. Jonson, Nucl. Phys. A **431**, 393 (1984), [doi:10.1016/0375-9474(84)90116-7](https://doi.org/10.1016/0375-9474(84)90116-7).

[7] D. Hove, A. S. Jensen and K. Riisager, Phys. Rev. C **88**, 064329 (2013), [doi:10.1103/PhysRevC.88.064329](https://doi.org/10.1103/PhysRevC.88.064329).

[8] Y. Y. Cheng, Y. M. Zhao and A. Arima, Phys. Rev. C **91**, 024314 (2015), [doi:10.1103/PhysRevC.91.024314](https://doi.org/10.1103/PhysRevC.91.024314).

[9] J. Hakala et al., Phys. Rev. Lett. **109**, 032501 (2012), [doi:10.1103/PhysRevLett.109.032501](https://doi.org/10.1103/PhysRevLett.109.032501).

[10] R. Simpson et al., [arXiv:2607.05647](https://arxiv.org/abs/2607.05647) (2026).

[11] N. Wang et al., Phys. Lett. B **734**, 215 (2014), [doi:10.1016/j.physletb.2014.05.049](https://doi.org/10.1016/j.physletb.2014.05.049).

[12] S. Goriely, N. Chamel and J. M. Pearson, Phys. Rev. C **88**, 061302(R) (2013), [doi:10.1103/PhysRevC.88.061302](https://doi.org/10.1103/PhysRevC.88.061302).

[13] P. Möller et al., At. Data Nucl. Data Tables **109–110**, 1 (2016), [doi:10.1016/j.adt.2015.10.002](https://doi.org/10.1016/j.adt.2015.10.002).

[14] G. Grams et al., Eur. Phys. J. A **61**, 35 (2025), [doi:10.1140/epja/s10050-025-01503-x](https://doi.org/10.1140/epja/s10050-025-01503-x).

[15] G. Grams et al., Phys. Lett. B **879**, 140590 (2026), [doi:10.1016/j.physletb.2026.140590](https://doi.org/10.1016/j.physletb.2026.140590).
