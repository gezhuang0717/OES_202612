# Private technical report

**Parity-resolved nuclear mass filters • 20 December 2026**

This edition follows the 19 December manuscript at e5b58e2, including 14 figures, 23 tables and 100 references. The full scientific text follows this review. Figure 11 retains the original artwork with a corrected caption. The manuscript's original submission archives remain separate.

## Which conclusions survive a fresh calculation?

**The within-chain change is the strongest closure result.** The two-neutron OES increment measures a change in the local three-point indicator. The comparison across a closure measures a second change. An increase in the increment can occur while both window means remain negative. At 126 the paired increase is resolved although the upper mean by itself is compatible with zero.

Use four positions below and four above a closure $M$. For every chain with all eight increments, form

$$d_i=\frac14\sum_{j=0}^3\left[R_i^{\mathrm{OES}}(M+3+j)-R_i^{\mathrm{OES}}(M-4+j)\right].$$

Average the $d_i$ with equal chain weights. A bootstrap of 100,000 matched chain draws reproduces increases of 140, 128 and 164 keV at neutron numbers 50, 82 and 126. The simultaneous intervals are [79, 197], [84, 173] and [86, 238] keV. The corresponding interval for 28 spans zero. Changing the lower window changes both its location and the set of eligible chains. At 28 the original estimate uses six chains and the mirrored estimate uses seven.

## What parity adds

Of 1,525 adjacent pairs, 1,395 share an increment with the next pair. The two sample spreads are 118.365 and 156.708 keV. With $E$ and $O$ denoting the even and odd increments, $K=E-O$ and $\bar A=(E+O)/2$. The shared covariance cancels from their cross-covariance, leaving half the variance difference. The reconstructed Pearson coefficient is $-0.2852$. The signed energy scale is 83.85 keV. Interpreting this scale as a microscopic fluctuation requires an assumption about correlations.

The neutron contrast is negative at 1,002 of 1,006 clean odd-$Z$ positions. The four positive central values occur in $^{15}$F and $^{182,183,184}$Tl. The magnitude of the suppression after the Sn and Pb cores needs a separate check. For Sb the diagonal errors understate the range possible with unknown correlations. The Bi estimates remain positive even against the conservative bounds in Table XIII.

@@

# What the liquid-drop comparison measures

**Two experiments use different targets.** Refitting the 2,592 AME2026 calibration masses gives 3.17826 MeV for LD5 and 2.44570 MeV for LD9. Keeping the 2020 coefficients fixed gives 4.62028 and 2.91827 MeV on the 146 additional nuclei. Membership in a later evaluation does not establish a measurement date. The new-coverage comparison tests transfer across evaluations.

The input tables contain 148 additions before the $N,Z\geq8$ cut. The earlier marker audit matched every one to the evaluation figure. The accompanying prose gives 142. No six exclusions were inferred. The cut removes $^{9}$N and $^{18}$Mg. A further four-model coverage restriction removes $^{28}$O, leaving 145. The 146-case transfer test uses neither the four-model mask nor exponents selected on the 2026 targets.

## Why the fitted exponent changes

For each exponent $p$, the linear coefficients minimize equally weighted squared binding-energy residuals. Selecting $p$ on the training data yields 0.47024 and 0.39703 for the two 2026 fits. Predicting contiguous blocks of proton numbers instead yields 0.55207 and 0.42309. The reference fits keep $p=1/2$ and $0.36496$. In the coefficient tables the keys are Fixed and Curvature. The separate key LD5 denotes a different exponent trial.

The normalized LD9 design has condition number 1,331. The pairing coefficient and exponent can change together while their product $a_p A^{-p}$ barely changes near $A=100$. The large reduction in global mass rms therefore gives little guidance about local differences.

## A second bootstrap with independent draws

Two fits receive the same sampled chains on each draw. With fixed residuals, 20,000 draws give a neutron-increment rms difference (LD9 minus LD5) of $-5.33$ keV with 95% interval $[-34.39,25.12]$ keV. The even subset gives $-40.26$ with $[-74.77,-11.48]$ and the odd subset gives $+46.53$ with $[-0.73,96.41]$ keV.

For the change of transverse contrast $C$, the rms increases from 190.50 to 212.93 keV. Its paired interval, $[-23.80,71.54]$ keV, includes zero. These intervals are marginal and conditional on the fitted parameters. Neighbouring chains can share masses. A simultaneous spatial resampling test would be needed for a claim selected across filters. The paper retains the original 5,000-draw intervals for comparison.

@@

# How to read the local observables

## A box near the deformation onset

Both $N$ and $Z$ are integers. The plot uses the midpoint of the two residual indices. Its value compares a different pair of indices. Writing $g_j=\delta_{2n}(j)$ gives

$$x=N+\tfrac12,\qquad K(x)=R_n(N)+R_n(N+1)=\tfrac12(g_N-g_{N-1}).$$

For $x=90.5$, the six input masses span 87 through 92. Their midpoint and the midpoint of the gap indices are 89.5. The guide at 90 is the edge of two boxes. In Ba, the first box to the right gives $(417.661-800.913)/2=-191.626$ keV. In Sm it gives $(18.416+542.124)/2=+280.270$ keV. The alternative Ba masses used in Fig. 10 do not enter this map.

The old caption assigned the gap pair one neutron too far to the right. This would reverse 41 of 117 available neighbouring signs. The numerical arrays require no shift. All cells fit the common colour limits of $\pm520$ keV.

## A control that cancels the shared input

The two adjacent Sm boxes describe the drop into and rise out of a single odd-$N$ minimum. The sum removes the common gap. For mass excesses $m_j$,

$$2[K(89.5)+K(90.5)]=-m_{86}+3m_{88}-3m_{90}+m_{92}.$$

The change in Sm is $13.655\pm3.869$ keV using diagonal uncertainties, with full standard uncertainty 1.740 keV. In Ba it is $-416.518\pm18.883$ keV with diagonal uncertainties. Coefficients must be combined before propagating uncertainties. The full matrix is available for seven of these 13 differences and for 44 of 130 single boxes.

## A different six-mass observable

Figure 14 compares two three-point indicators centred at $M-2$ and $M+2$. Here the mass at $M$ cancels. All 360 mass inputs and 60 endpoint differences were checked. At Sn the measured value of $-513.29\pm4.06$ keV is far outside either smooth prediction. In Fe, one endpoint lies at $N=Z$, so the Wigner term alone generates much of the LD9 response. These two examples separate a missing shell contribution from sensitivity to a cusp in an existing model term.

The separate fact check documents the numerical tests, external evidence still needed and the distinction between the report and the archived submission copies.
