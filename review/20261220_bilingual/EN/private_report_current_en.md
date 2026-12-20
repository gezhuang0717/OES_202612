# Private technical report

**Parity-resolved nuclear mass filters • 20 December 2026**

This report uses submission revision 6f05f14 with 14 original figures, 23 tables and 100 references. The full scientific text follows this review. All captions include the December 20 corrections.

## Which conclusions survive a fresh calculation?

**The within-chain change is the strongest closure result.** The two-neutron OES increment measures a change in the local three-point indicator. The comparison across a closure measures a second change. An increase in the increment can occur while both window means remain negative. At 126 the paired increase is resolved although the upper mean by itself is compatible with zero.

Use four positions below and four above a closure $M$. For every chain with all eight increments, form

$$d_i=\frac14\sum_{j=0}^3\left[R_i^{\mathrm{OES}}(M+3+j)-R_i^{\mathrm{OES}}(M-4+j)\right].$$

Average the $d_i$ with equal chain weights. A bootstrap of 100,000 matched chain draws reproduces increases of 140, 128 and 164 keV at neutron numbers 50, 82 and 126. The simultaneous intervals are [79, 197], [84, 173] and [86, 238] keV. The corresponding interval for 28 spans zero. Changing the lower window changes both its location and the set of eligible chains. At 28 the original estimate uses six chains and the mirrored estimate uses seven.

## What parity adds

Of 1,525 adjacent pairs, 1,395 share an increment with the next pair. The two sample spreads are 118.365 and 156.708 keV. With $E$ and $O$ denoting the even and odd increments, $K=E-O$ and $\bar A=(E+O)/2$. The shared covariance cancels from their cross-covariance, leaving half the variance difference. The reconstructed Pearson coefficient is $-0.2852$. The signed energy scale is 83.85 keV. Interpreting this scale as a microscopic fluctuation requires an assumption about correlations.

The neutron contrast is negative at 1,002 of 1,006 clean odd-$Z$ positions. The four positive central values occur in $^{15}$F and $^{182,183,184}$Tl. The magnitude of the suppression after the Sn and Pb cores needs a separate check. For Sb the diagonal errors understate the range possible with unknown correlations. The Bi estimates remain positive even against the conservative bounds in Table XIII.

---

# What the liquid-drop comparison measures

**Two experiments use different targets.** Refitting the 2,592 AME2026 calibration masses gives 3.17826 MeV for LD5 and 2.44570 MeV for LD9. Keeping the 2020 coefficients fixed gives 4.62028 and 2.91827 MeV on the 146 additional nuclei. Membership in a later evaluation does not establish a measurement date. The new-coverage comparison tests transfer across evaluations.

The input tables contain 148 additions before the $N,Z\geq8$ cut. The earlier marker audit matched every one to the evaluation figure. The accompanying prose gives 142. No six exclusions were inferred. The cut removes $^{9}$N and $^{18}$Mg. A further four-model coverage restriction removes $^{28}$O, leaving 145. The 146-case transfer test uses neither the four-model mask nor exponents selected on the 2026 targets.

## Why the fitted exponent changes

For each exponent $p$, the linear coefficients minimize equally weighted squared binding-energy residuals. Selecting $p$ on the training data yields 0.47024 and 0.39703 for the two 2026 fits. Predicting contiguous blocks of proton numbers instead yields 0.55207 and 0.42309. The reference fits keep $p=1/2$ and $0.36496$. In the coefficient tables the keys are Fixed and Curvature. The separate key LD5 denotes a different exponent trial.

The normalized LD9 design has condition number 1,331. The pairing coefficient and exponent can change together while their product $a_p A^{-p}$ barely changes near $A=100$. The large reduction in global mass rms therefore gives little guidance about local differences.

## A second bootstrap with independent draws

Two fits receive the same sampled chains on each draw. With fixed residuals, 20,000 draws give a neutron-increment rms difference (LD9 minus LD5) of $-5.33$ keV with 95% interval $[-34.39,25.12]$ keV. The even subset gives $-40.26$ with $[-74.77,-11.48]$ and the odd subset gives $+46.53$ with $[-0.73,96.41]$ keV.

For the change of transverse contrast $C$, the rms increases from 190.50 to 212.93 keV. Its paired interval, $[-23.80,71.54]$ keV, includes zero. These intervals are marginal and conditional on the fitted parameters. Neighbouring chains can share masses. A simultaneous spatial resampling test would be needed for a claim selected across filters. The paper retains the original 5,000-draw intervals for comparison.

---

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
---
# Reading the revised figures

**Coordinates and units.** Figure 1 uses integer offsets and dimensionless weights, with logarithmic gain and frequency axes. Figure 2 uses linear normalized frequency. Figures 3 and 10 place adjacent residual pairs at $N+1/2$. In Fig. 4 only the first two rows use MeV. Fig. 5 uses keV throughout.

**Map limits.** Recalculation of all 8004 cells in Fig. 3 gave a maximum absolute discrepancy below $3\times10^{-11}$ keV. Beyond the four color limits lie 175, 33, 191 and 74 cells. Use the numerical table to compare saturated colors.

**Selection and scales.** The dotted line in Fig. 6(a) marks zero distance. The dashed separator in (b) divides neutron and proton groups. Figure 7 retains 366, 625, 979, 1351 and 1484 pairs at inclusive limits of 5, 10, 20, 50 and 100 keV. All 1857 horizontal values in Fig. 8 are positive, from 130.13 to 4078.43 keV. Figure 9 uses integer offsets relative to the Ni, Sn and Pb cores.

**Interpretation.** Figure 11 retains the corrected residual coordinate. All 12 shifts in Fig. 12 use AME2026 minus AME2020. In Fig. 13 take the median after forming individual ratios. Fig. 14 uses six inputs per chain, excluding the closure mass.

---

# Parity-resolved nuclear mass filters

Zhuang Ge

Department of Physics, University of Jyväskylä, P.O. Box 35, FI-40014 Jyväskylä, Finland

Correspondence <zhuang.z.ge@jyu.fi>

# Abstract {#abstract .unnumbered}

Along isotopic chains, odd--even staggering (OES) in binding energies decreases on average as $N$ approaches 50, 82, and 126 from below. This evolution is quantified by the two-neutron increment of the three-point indicator, $R^{\mathrm{OES}}_n=\Delta^{(3)}_n(N)-\Delta^{(3)}_n(N-2)=(-1)^N R_n$, where $R_n$ is the two-neutron separation-energy residual. Related mass filters measure changes in the two-neutron shell gap, the slope and curvature of the parity-averaged OES, and the evolution of OES differences between neighboring isotopic chains. The same isotopic chains are compared in mirrored intervals on either side of each shell closure using non-extrapolated AME2026 masses. The paired changes in the mean increment across $N=50$, 82, and 126 are 140, 128, and 164 keV, respectively, with simultaneous 95% confidence intervals of $[79,197]$, $[84,173]$, and $[86,238]$ keV. Away from shell closures, the standard deviation of the increment at odd $N$ is 1.32 times that at even $N$ (1525 adjacent pairs, 95% interval 1.08--1.61). In 1002 of 1006 odd-$Z$ cases, neutron OES lies below the mean of the two neighboring even-$Z$ chains. This suppression weakens beyond $^{208}$Pb. Evidence for a similar recovery beyond $^{132}$Sn depends on mass correlations. Complete mass covariances are available for 425 of 2151 increments. For this subset, the median ratio of full to diagonal standard uncertainties is 0.992. Four input masses account for nine large filter changes between AME2020 and AME2026. Of four global mass models, WS4 has the highest point estimate of the global score for each of the ten filters but underestimates the recovery in Sb and Bi. On the 2592 AME2026 masses used for calibration, the five- and nine-term liquid-drop models give root-mean-square errors of $3.178\pm0.162$ and $2.446\pm0.125$ MeV, respectively. With parameters fixed at their AME2020 values, the corresponding errors on 146 additional nuclei in AME2026 are $4.620\pm0.693$ and $2.918\pm0.254$ MeV. For 2136 neutron OES increments, extending the AME2026 fit from five to nine terms changes the rms error by only $-5.3$ keV (paired 95% interval $[-34.7,24.4]$ keV). The reduction in the global mass error is therefore accompanied by no statistically resolved change in the local OES error.

# Introduction

The energy required to remove a neutron depends on single-particle level spacings and nucleon correlations. The smooth variation of the nuclear mass surface reflects bulk and surface energies, Coulomb repulsion, and the symmetry energy \[1\]. Local differences between masses determine particle emission thresholds and weak-decay energies and reveal the additional binding associated with pairing and collective motion.

Penning traps, storage rings, and multi-reflection time-of-flight spectrometers provide precise masses of short-lived nuclei \[1, 2, 3, 4, 5, 6\]. Mass uncertainties depend on the nuclide and measurement conditions and can reach a few keV/$c^2$ or less \[7, 8\]. In Penning traps, cyclotron-frequency ratios yield both absolute masses and mass differences, with sub-keV precision attainable for decay energies \[9\]. Storage-ring measurements of revolution times or frequencies have constrained proton binding near $^{65}$As and located the proton drip line in P, S, and Ar \[10, 11\]. In multi-reflection spectrometers, small flight-time differences accumulate over repeated passages between electrostatic mirrors. Recent measurements near $^{84}$Mo and along the neutron-rich Ar chain illustrate the reach of this method on both sides of stability \[12, 13\].

Two features of the mass surface are particularly useful for tracing shell evolution. The separation energy of a single neutron alternates between successive isotopes, whereas the separation energy of a neutron pair largely suppresses this alternation. Near a shell closure, a change in the spacing of the available orbitals can affect both quantities. Comparing the evolution of the staggering with the change in two-neutron separation energy helps distinguish a shift common to both parity sequences from a change in their separation.

#### From measurements to evaluated masses.

The Atomic Mass Evaluation (AME) combines mass ratios with reaction and decay energies in a least-squares adjustment. The adjustment correlates evaluated masses linked by common experimental inputs. Even for independent input masses, successive two-neutron separation energies of the same parity are anticorrelated because the common mass enters with opposite signs. AME2020 \[14, 15\] and the ground-state and isomer assignments of NUBASE2020 \[16\] provide the earlier reference for this study. Relative to AME2020, AME2026 \[17, 18\] extends the experimental mass surface and reduces the mass uncertainties of 1442 nuclides. NUBASE2026 \[19\] updates the state assignments. These advances affect local mass filters in two distinct ways. A single new mass can complete several overlapping sets of neighbors, whereas a more precise mass can improve an existing difference by an amount that depends on its coefficient and its covariance with the other inputs.

#### Shell evolution across the chart.

Along an isotopic chain, the two-neutron separation energy $S_{2n}(Z,N)=B(Z,N)-B(Z,N-2)$ compares nuclei of the same neutron parity, reducing the leading odd--even oscillation in the binding energy $B$. A sharp decrease on adding the next neutron pair produces a peak in the empirical gap $\delta_{2n}(N)=S_{2n}(N)-S_{2n}(N+2)$. Following this peak with $Z$ probes the evolution of a neutron closure. Interchanging neutrons and protons gives the corresponding probe of proton closures along isotonic chains. Both observables include changes in correlation energy as well as single-particle structure \[1, 20, 21\].

The weakening of the traditional $N=20$ and 28 closures in neutron-rich Mg and Si, respectively \[20, 21\], contrasts with the emergence of a pronounced $N=32$ gap in Ca \[6\]. Measurements on either side of Ca establish how rapidly the effect varies with proton number. The masses of $^{52,53}$K yield an empirical gap of about 3 MeV at $N=32$ \[22\]. Storage-ring measurements established a substantial gap in Sc \[23\], and higher-precision Sc masses located the maximum along the isotonic sequence at $^{52}$Ca \[24\]. In Ti the effect is already weak \[25\]. Thus a pronounced gap in one isotopic chain need not extend even two proton numbers away.

At $N=50$, masses from Zn to Se trace a reduction of the gap toward Ge and suggest that it persists toward $^{78}$Ni \[26\]. At $N=82$, the Cd chain illustrates why the reach of a measurement matters. The masses of $^{129\text{--}131}$Cd constrain the one-neutron separation energies on either side of the closure \[27, 28\]. The mass of $^{132}$Cd completed the triplet $^{128,130,132}$Cd needed to determine the two-neutron gap below $Z=50$ \[29\]. Farther up the chart, measurements of neutron-rich Pt and Au extend tests of the $N=126$ closure below $^{208}$Pb \[30\].

Between shell closures, $\delta_{2n}$ can change sign. In Zr, the neutron pair that takes $^{98}$Zr to $^{100}$Zr brings the system into a region of rapidly increasing deformation. Penning-trap measurements of $^{96\text{--}104}$Zr \[31\] allow one to follow the trend beyond the transition. In the odd sequence, $S_{2n}(^{101}\mathrm{Zr})$ exceeds $S_{2n}(^{99}\mathrm{Zr})$, giving a negative $\delta_{2n}$ at $N=59$. The corresponding values in Mo and Ru are positive. The contrast localizes the abrupt gain in binding to Zr among these three chains. On the low-$Z$ side, measurements extending to $^{98}$Kr, interpreted with calculations beyond the mean field, suggest that collective correlations persist at $Z=36$ \[32\]. The abruptness of the transition and the extent of the region of collectivity are therefore distinct experimental questions.

#### Proton shells and deformation.

Mass differences at fixed $N$ reveal the sensitivity of an empirical proton gap to the structure of the neighboring nuclei. At $Z=82$ the empirical two-proton gap is $$\delta_{2p}(82,N)=2B(82,N)-B(80,N)-B(84,N).$$ The three terms sample Pb, Hg and Po, respectively. An extra 1 MeV of binding in either neighbor lowers the inferred gap by 1 MeV even if the Pb binding energy is unchanged. This sensitivity has a physical counterpart in neutron-deficient Pb. Self-consistent calculations reproduce a reduction of the mass gap through deformation of the neighboring Hg and Po nuclei while retaining a substantial spherical proton gap in Pb \[33\].

Deformation can itself give rise to a shell gap. In the transfermium region, precision masses of No and Lr constrain the local enhancement of binding at the deformed $N=152$ closure \[34\]. Here the pertinent question is how the extra binding varies with proton number at a deformed minimum. A peak in a mass difference alone therefore cannot establish whether the underlying shell closure is spherical or deformed.

#### From an individual chain to a map.

A map of $\delta_{2n}$ places each isotopic sequence alongside its neighbors. A ridge at nearly fixed $N$ traces a common drop in $S_{2n}$, whereas a shift of the ridge with $Z$ identifies the chains in which that drop moves to a different neutron number. Comparing adjacent even and odd sequences then tests whether a feature is common to both or reflects a change in their separation. This distinction motivates the comparison of shell-gap differences and odd--even staggering near $N=90$ in the rare-earth region.

#### Odd--even staggering.

Mass relations probe periodic variations in binding \[35\]. Three-, four- and five-point differences $\Delta^{(3,4,5)}$ quantify odd--even staggering (OES) \[36\]. In addition to pairing, the mean field contributes through single-particle spacings and deformation \[37, 38, 39\]. Dobaczewski *et al.* therefore introduced combinations of binding energies, which they called filters, that estimate the pairing strength and the level spacing separately \[38\]. In mean-field calculations for spherical semimagic nuclei, Bender *et al.* favored the five-point estimate \[36\]. For even $N$, the three-point indicator $\Delta_C^{(3)}(N)=[B(Z,N)+B(Z,N-2)-2B(Z,N-1)]/2$ is centered at the odd neighbor $N-1$ and estimates the neutron pairing gap \[40\]. The OES and its isospin dependence have been compared with global models across the nuclear chart \[41, 42, 43\], with particularly stringent tests near closed shells. JYFLTRAP measurements beyond $^{132}$Sn found that the neutron OES drops sharply across $N=82$, with a proton-number dependence that the global models of the time did not explain \[44\]; shell-model calculations later reproduced the trend \[45\]. In the rare earths, the measured chains show weaker neutron pairing than predicted by several models \[46\]. At odd $Z$, the additional binding of odd--odd nuclei contributes to neutron OES \[47\]. Global fits distinguish even and odd $Z$ \[43\].

#### Double differences and local mass relations.

Mixed differences in $N$ and $Z$ measure how the binding gained by adding neutrons changes as protons are added. Interpreting these differences as interactions between the last protons and neutrons requires accounting for the rearrangement of the remaining nucleons. The indicator $\delta V_{pn}$ \[48\] was extracted from the AME2003 mass table \[49, 50\] and compared with density-functional theory \[51\]. For even--even nuclei with $N\ne Z$, a shell-model analysis attributes the dominant contribution to the proton--neutron monopole interaction. At $N=Z$, the enhancement of the double difference has been discussed in terms of spin--isospin symmetry, the Wigner energy, and additional isoscalar monopole and isovector pairing contributions \[52, 53, 54\]. Along $N=Z$, $\delta V_{pn}$ splits between odd--odd and even--even nuclei \[55\]. For $^{80}$Zr, AME2026 adopts a mass excess of $-54355.860\pm1.490$ keV based on the updated LEBIT Penning-trap measurement reported to the evaluators by private communication \[17, 18\]. Measurements of As, Se and Br test how the proton--neutron interaction changes away from $N=Z$ near $A=70$ \[56\]. An anomalous proton--neutron interaction has recently been reported in neutron-rich Yb \[57\]. The unit-step interaction of the last proton and the last neutron, $V_{1p1n}$, itself shows an odd--even staggering between even--odd and odd--even nuclei, which affects Garvey--Kelson relations and mass models \[58\]. Local mass relations of the Garvey--Kelson type \[59, 60\] are linear combinations built to annihilate independent-particle terms, and their small residuals have been used to bound the unpredictable part of the binding energy \[61\].

#### Mass models.

The benchmark includes WS4 \[62\], HFB-27 (denoted HFB-27$^{*}$ in the original work) \[63\], FRDM-2012 \[64\] and BSkG4 \[65\]. BSkG5 is a subsequent parametrisation \[66\]. Earlier studies benchmarked nuclear masses \[67, 68\], modelled separation-energy residuals statistically \[69\] and combined predictions to quantify drip-line uncertainties \[70, 71\]. Other approaches include radial-basis and neural-network corrections \[72, 73\], machine-learning predictions of masses \[74, 75\] and principal-component analysis of model differences \[76\]. A small mass residual alone does not establish how well a model reproduces a local difference.

#### Changes in staggering across a shell closure.

The decrease in neutron OES observed across $N=82$ near Sn and the subsequent evolution of OES above the closure concern different observables. A sharp drop in staggering on crossing a shell closure can coexist with a gradual increase as the next shell fills. These effects are separated by comparing $\Delta^{(3)}_n(N)$ with $\Delta^{(3)}_n(N-2)$ on each side of the closure. The difference vanishes for a constant staggering amplitude, however large. Comparing the two neutron parities then determines whether the trend is common to both sequences.

Two experimental issues enter this comparison. Revising a mass or resolving a ground state from an isomer can change several nearby differences at once \[77, 78, 79\]. Moreover, the set of measured nuclei can differ on the two sides of a closure. The analysis therefore tracks revisions between evaluations, compares the same chains on both sides, and accounts for correlations from shared masses. Measurements sensitive to pairing and quadrupole correlations \[80\], including the local rise in $S_{2n}$ observed in neutron-rich La \[81\], motivate testing how several physical contributions enter each filter.

#### Scope.

Section II derives the weights, centers, rejection orders, and frequency responses of the filters. Tests on known mass surfaces and controlled perturbations compare their response with that of $\Delta^{(3,4,5)}$, $\delta_{2n}$, and $\delta V_{pn}$ and establish the mass precision required to resolve each signal (Sec. IV). Section V traces $S_{2n}$ and $R^{\mathrm{OES}}_n$ across six regions. The subsequent analysis examines shell closures, parity-dependent fluctuations, odd-proton suppression, and the regions beyond $^{132}$Sn and $^{208}$Pb (Secs. VI--IX). These trends are assessed by resampling entire chains and constructing simultaneous intervals. The global, regional, and predictive tests of the four models (Sec. X) are followed by an analysis of changes from AME2020 to AME2026 and priorities for new measurements (Sec. XI). Section XII tests whether improving the smooth part of the mass surface improves local differences. Section XIII examines the proposed interpretations. In particular, it distinguishes correlations imposed by an exact parity identity from those that a smooth mass dependence can generate on synthetic surfaces.

# Theory: exact kernels and their meaning

## Mass differences and nuclear structure

#### The smooth part of the binding energy.

The binding energy $B(Z,N)$ is dominated by terms that vary slowly across the chart of nuclides. In the semi-empirical mass formula \[82, 83\] $$B_{\mathrm LD}=a_vA-a_sA^{2/3}-a_c\frac{Z(Z-1)}{A^{1/3}}-a_a\frac{(N-Z)^2}{A}+\delta_p,$$ the volume, surface, Coulomb and symmetry terms vary smoothly with particle number. Their curvature along a chain is small. For the symmetry term, $\partial_N^2[a_a(N-Z)^2/A]=2a_a(1-I)^2/A$ with $I=(N-Z)/A$, which is a few hundred keV at $A\approx120$ for $a_a\approx23$ MeV. Pairing, shell gaps and the residual proton--neutron interaction appear on top of this background on scales from hundreds of keV to several MeV. Mass differences are used to isolate them because they remove the smooth part to a known order.

#### Separation energies and shell gaps.

First differences give the separation energies, $S_n(N)=B(N)-B(N-1)$ and $S_{2n}(N)=B(N)-B(N-2)$ along an isotopic chain, and $S_p$, $S_{2p}$ along an isotonic chain. Terms linear in $Z$ and $N$, among them the conversion between atomic mass excesses and binding energies, cancel in every second or higher difference, so the filters below give identical results with $\mathrm{ME}$ or with $-B$ alike. $S_{2n}$ decreases smoothly with $N$ and drops after a magic number by an amount set by the shell gap; the second difference $\delta_{2n}$ of Sec. IV measures this drop together with the smooth curvature of Eq. (2).

#### Pairing and odd--even staggering.

A nucleus with an odd number of neutrons (or protons) is generally less bound than the average of its even neighbours. In the BCS description of pairing the odd nucleon occupies, or blocks, one single-particle level and takes no part in pair scattering. For a fixed BCS field with gap $\Delta$, the quasiparticle energy of a level $k$ is $E_k=[(\epsilon_k-\lambda)^2+\Delta^2]^{1/2}\geq\Delta$, where $\epsilon_k$ is the single-particle energy and $\lambda$ the chemical potential \[36, 83, 84\]. Near stability, the empirical expression $12/\sqrt{A}$ MeV describes the average scale of odd--even staggering ($1$ MeV at $A=144$) \[41\]. Finite-difference indicators of this odd--even staggering (OES), such as $\Delta^{(3)}$, are not pure pairing: the spacing of the single-particle levels at the Fermi surface and the shape polarisation by the odd nucleon also contribute \[37, 38, 42\]. Because pairing correlations depend on the level density near the Fermi surface, which is low at closed shells, the OES around shell closures tests the interplay of shells and pairing \[40\].

#### Proton--neutron interaction.

The double difference $\delta V_{pn}$ of Sec. IV estimates the average interaction of the last two protons with the last two neutrons \[48, 49\]. Greater spatial overlap of the valence orbitals can enhance this interaction \[50\]. Its smooth component generally decreases with mass number. A peak occurs at $N=Z$, where the Wigner energy contributes \[52, 53\].

#### Finite differences as filters.

An $m$-th difference along $N$ removes any polynomial of degree below $m$, and alternating weights select the staggering $(-1)^N$, the highest frequency on the integer lattice of nucleon numbers. Every indicator is therefore a compromise between three properties: the order to which it suppresses the smooth background, its response to the structure of interest, and the factor $\sqrt{\sum w^2}$ by which it amplifies uncorrelated mass uncertainties. The noise factor assumes equal standard uncertainties.

## Mass conventions and the two-neutron separation-energy residual

$\mathrm{ME}(Z,N)$ is the atomic mass excess (keV) and $B(Z,N)=Z\,\mathrm{ME}({}^1\mathrm{H})+N\,\mathrm{ME}(n)-\mathrm{ME}(Z,N)$. Along an isotopic chain, $Z$ is fixed and omitted from the notation: $$\begin{aligned}
S_{2n}(N) &= \mathrm{ME}(N-2)+2\mathrm{ME}(n)-\mathrm{ME}(N), \\
D(N) &= \mathrm{ME}(N+1)-2\mathrm{ME}(N)+\mathrm{ME}(N-1), \\
\Delta^{(3)}(N) &= \tfrac{1}{2}(-1)^N D(N), \\
R_n(N) &= S_{2n}(N)-\tfrac{1}{2}\left[S_{2n}(N-1)+S_{2n}(N+1)\right], \\
R^{\mathrm{OES}}_n(N) &= (-1)^N R_n(N). 
\end{aligned}$$ Every filter $F$ below is linear, $F(Z,N)=\sum_k w_k\,\mathrm{ME}(Z+\delta z_k,N+\delta n_k)$; its *kernel* $\{w_k\}$ fixes its value on any mass table, its uncertainty and the list of masses it uses.

## Central third difference of the mass excess

Substitution of Eq. (3) into Eq. (5) cancels both the free-neutron mass excess and the term in $\mathrm{ME}(N-1)$, giving $$\begin{aligned}
R_n(N)&=\tfrac{1}{2}\big[\mathrm{ME}(N{+}1)-2\mathrm{ME}(N)\\
&\qquad+2\mathrm{ME}(N{-}2)-\mathrm{ME}(N{-}3)\big]\\
&=\tfrac{1}{2}\left[D(N)-D(N-2)\right].
\end{aligned}$$ The four weights $w_j=(1/2,-1,1,-1/2)$ at offsets $j=(2,1,-1,-2)$ are antisymmetric about $x=N-1$. To examine the response to a smooth component $f$ of the mass excess, introduce a formal step $h$. Taylor expansion about $x$ gives (Appendix A 2) $$\frac{1}{h^3}\sum_j w_j f(x+jh)
=f^{(3)}(x)+\frac{h^2}{4}f^{(5)}(x)+\mathcal{O}(h^4).$$ For a smooth mass trend, Eq. (7) thus probes the third derivative at $N-1$. The leading truncation error scales as $h^2$. The measured masses are spaced by one neutron ($h=1$), and the filter is evaluated directly from Eq. (7). Two cancellations are exact even without a smoothness assumption. The weights annihilate any polynomial of degree at most two and any alternating term of constant amplitude, $a(-1)^N$, since $\sum_j w_j(-1)^j=0$.

## Identity with the three-point indicator

Since $N$ and $N-2$ have the same parity, multiplication of Eq. (7) by $(-1)^N$ and use of Eq. (4) give $$\boxed{\;R^{\mathrm{OES}}_n(N)=\Delta^{(3)}(N)-\Delta^{(3)}(N-2)\;}$$ A large magnitude of $R^{\mathrm{OES}}$ signals a large change in $\Delta^{(3)}$ over two neutrons. Either pairing or a change in the mean field can contribute. Summing Eq. (9) gives the telescoping sum rule $$\sum_{k=1}^{m}R^{\mathrm{OES}}_n(N+2k)=\Delta^{(3)}(N+2m)-\Delta^{(3)}(N),$$ which ties any average of $R^{\mathrm{OES}}$ along a same-parity subsequence to the end-point values of $\Delta^{(3)}$. Both relations hold on the full AME2026 table to float round-off (maximum deviations $7\times10^{-12}$ and $7\times10^{-12}$ keV; the kernel form agrees with the $S_{2n}$ definition to $10^{-11}$ keV).

The parity of $N$ matters physically. At odd $N$, $\Delta^{(3)}$ is dominated by pairing; at even $N$ it also contains about half the single-particle level spacing at the Fermi surface \[37\]. $R^{\mathrm{OES}}$ at odd $N$ can therefore be sensitive to changes in pairing, while at even $N$ it also tracks changes of the level density. Their comparison tests the sensitivity of the OES increment to level density.

#### Example at $^{133}$Sn.

At $Z=50$, $\Delta^{(3)}_n$ falls from $1059.738\pm2.228$ keV at $N=81$ to $616.259\pm2.666$ keV at $N=83$. Thus $R^{\mathrm{OES}}_n(83)=-443.479\pm3.181$ keV, whereas $R_n(83)=+443.479\pm3.181$ keV. The shared $N=82$ mass cancels. Adding the two quoted variances would count it twice. The quoted uncertainties use diagonal propagation. For arbitrary correlations, the sum of the absolute weighted mass uncertainties gives an upper bound of 5.995 keV.

## Shell-gap differences and OES increments

Write $S_{2n}(N)=g(N)+(-1)^N A(N)$ with a slowly varying background $g$ and staggering amplitude $A$. This is a scale-separation approximation, not a unique decomposition: sharp closures, deformation, the Wigner term and a varying OES all contribute to both parts. With $\Delta^2 g_N=g_{N+1}-2g_N+g_{N-1}$, the decomposition gives (Appendix A 4) $$R^{\mathrm{OES}}_n(N)=A_N+\tfrac{1}{2}(A_{N-1}+A_{N+1})-\tfrac{1}{2}(-1)^N\Delta^2 g_N .$$ The background enters with alternating sign, so sums and differences of neighbours weight the two parts differently. The adjacent residuals at $N$ and $N+1$ define two filters at their midpoint $$\begin{aligned}
K(N+\tfrac{1}{2})&=R_n(N)+R_n(N+1)\\
&\simeq-\tfrac{1}{2}\left(\Delta^2g_N+\Delta^2g_{N+1}\right), \\
\bar{A}(N+\tfrac{1}{2})&=\tfrac{1}{2}\left[R^{\mathrm{OES}}_n(N)+R^{\mathrm{OES}}_n(N+1)\right] \\
&=\tfrac{1}{2}\big[\Delta^{(3)}(N+1)-\Delta^{(3)}(N-1)\\
&\qquad+\Delta^{(3)}(N)-\Delta^{(3)}(N-2)\big]. 
\end{aligned}$$ The approximation in Eq. (12) neglects differences of the staggering amplitude $A_N$ in $S_{2n}$. The cancellation condition is defined for the *mass excess*. For $\delta\mathrm{ME}(N)=-[1+(-1)^N]\Delta(N)/2$ with $\Delta(N)=\Delta_0+b(N-N_0)$, Eq. (9) gives $R^{\mathrm{OES}}_n=2b$. Hence $K=0$ and $\bar{A}=2b$. A linear trend in $A_N$ need not cancel in $K$. For a smooth mass background, $K$ is a third difference of the mass and a second difference of $S_{2n}$, whereas $\bar{A}$ removes polynomials through degree three. Neither rejection is complete. For $x=N-N_0$ with $N_0$ even, $K[x^3]=12$, $K[x^4]=-24$ and $K[(-1)^Nx^2]=8$, while $\bar{A}[x^4]=-12$ and $\bar{A}[(-1)^Nx^2]=4$, in units of the coefficient of each surface. $K$ therefore responds to the curvature of a smooth background and to a curved staggering amplitude, and $\bar{A}$ to a quartic background.

The two kernels are orthogonal at the same position, $\sum_k w^K_k w^{\bar{A}}_k=0$, because the $K$ kernel is antisymmetric and the $\bar{A}$ kernel symmetric about $N-\tfrac{1}{2}$ (App. A 5). Equal and uncorrelated mass errors therefore produce no correlation between $K$ and $\bar{A}$ at the same position. At neighbouring positions the overlap is $\pm1.75$, and orthogonality does not imply statistical independence of the values: Sec. VII shows that $\mathrm{Cov}(K,\bar{A})$ is fixed exactly by the spreads of $R^{\mathrm{OES}}$ at even and odd $N$.

## The parity-balanced window $G_{\mathrm{OES}}$

$G_{\mathrm{OES}}(N_0)=\tfrac{1}{2}[R^{\mathrm{OES}}(N_0+2)+R^{\mathrm{OES}}(N_0+3)-R^{\mathrm{OES}}(N_0)-R^{\mathrm{OES}}(N_0+1)]$ compares the mean $R^{\mathrm{OES}}$ of a later pair with an earlier one. By Eq. (9), $$\begin{aligned}
G_{\mathrm{OES}}(N_0)&=\bar{A}(N_0+\tfrac{5}{2})-\bar{A}(N_0+\tfrac{1}{2})\\
&=\tfrac{1}{2}\left[\delta_2^2\Delta^{(3)}(N_0)+\delta_2^2\Delta^{(3)}(N_0+1)\right],
\\
\delta_2^2f(N)&=f(N+2)-2f(N)+f(N-2). 
\end{aligned}$$ $G_{\mathrm{OES}}$ is the mean of two step-two second differences of $\Delta^{(3)}$, one per parity. Its kernel spans eight nuclides $\mathrm{ME}(N_0-3)\ldots\mathrm{ME}(N_0+4)$ with weights $(-\tfrac{1}{4},\tfrac{3}{4},-\tfrac{1}{4},-\tfrac{5}{4},\tfrac{5}{4},\tfrac{1}{4},-\tfrac{3}{4},\tfrac{1}{4})$ for odd $N_0$ (all signs flip for even $N_0$).

#### Centres.

The neutron number $N$, proton number $Z$ and mass number $A=N+Z$ are integers. The filter coordinate $x$ labels the position of a difference along a chain: $R_n$ and $R^{\mathrm{OES}}_n$ at $N$, $K$ and $\bar{A}$ at $x=N+\tfrac12$ (midway between the two adjacent residuals), $G_{\mathrm{OES}}$ at its first position $N_0$. On the mass surface the six masses of $K$ and $\bar{A}$ span $N-3\ldots N+2$, so their centre is $N-\tfrac12$; the four masses of $R_n$ span $N-3\ldots N+1$ (centre $N-1$), and the eight masses of $G_{\mathrm{OES}}$ span $N_0-3\ldots N_0+4$ (centre $N_0+\tfrac12$). For example, $K(90.5)$ combines $R_n(90)$ and $R_n(91)$ and uses the six masses from $N=87$ to 92. Its input interval is centered at 89.5. Comparisons with spectroscopy must specify which coordinate is used.

## Transverse OES contrast and its change

The contrast of $\Delta^{(3)}$ between adjacent chains and the change in this contrast are $$\begin{aligned}
C_\Delta(Z,N)&=\Delta^{(3)}_n(Z,N)\\
&\quad-\tfrac{1}{2}\left[\Delta^{(3)}_n(Z-1,N)+\Delta^{(3)}_n(Z+1,N)\right], \\
C(Z,N)&=R^{\mathrm{OES}}_n(Z,N)\\
&\quad-\tfrac{1}{2}\left[R^{\mathrm{OES}}_n(Z-1,N)+R^{\mathrm{OES}}_n(Z+1,N)\right]\\
&=C_\Delta(Z,N)-C_\Delta(Z,N-2). 
\end{aligned}$$ In the convention of Ishkhanov *et al.* \[85\], the Madland--Nix indicator satisfies $C_{\Delta,n}=(-1)^{Z+1}\delta_{np}$. Its two-neutron difference $C$ tracks the evolution of this contrast. The last equality follows from Eq. (9) by linearity. For odd $Z$, $C_\Delta$ measures how much the odd proton quenches the neutron $\Delta^{(3)}$ relative to its even-$Z$ neighbours, and $C$ measures how fast that quenching changes with neutron number. Exchanging $N\leftrightarrow Z$ gives the odd-neutron analogues.

## Proton analogues

Exchanging $N\leftrightarrow Z$ and $\mathrm{ME}(n)\to\mathrm{ME}({}^1\mathrm{H})$ gives $S_{2p}$-based $R_p$, $R^{\mathrm{OES}}_p(Z)=\Delta^{(3)}_p(Z)-\Delta^{(3)}_p(Z-2)$, $K_p$, $\bar{A}_p$, $G_p$, $C_{\Delta,p}$ and $C_p$ along isotonic chains. All identities carry over unchanged.

## Further exact identities

Three further identities connect the filters to established indicators (proofs in App. A 8).

#### Shell-gap difference and the two-neutron shell gap.

With the two-neutron shell-gap indicator $\delta_{2n}(N)=S_{2n}(N)-S_{2n}(N+2)$, $$K(N+\tfrac12)=\tfrac12\left[\delta_{2n}(N)-\delta_{2n}(N-1)\right].$$ $K$ is half of the one-step change in the shell gap: a closure produces a dipole in $K$ because $\delta_{2n}$ peaks there.

#### Five-point indicator.

The five-point odd--even indicator in the binding-energy convention, $$\begin{gathered}
\Delta^{(5)}(N)=\tfrac{(-1)^N}{8}\big[B(N+2)-4B(N+1)\\
+6B(N)-4B(N-1)+B(N-2)\big],
\end{gathered}$$ is the smoothed three-point one, $$\Delta^{(5)}(N)=\tfrac14\left[\Delta^{(3)}(N-1)+2\Delta^{(3)}(N)+\Delta^{(3)}(N+1)\right].$$ The step-two difference of $\Delta^{(5)}$ is therefore a weighted mean of three adjacent $R^{\mathrm{OES}}$ values with weights $(1,2,1)/4$.

#### Odd-nucleon quenching is a mixed fourth difference.

Writing $\delta^2_x f(x)=f(x+1)-2f(x)+f(x-1)$, $$\begin{aligned}
C_{\Delta,n}(Z,N)&=-\tfrac14(-1)^N\,\delta^2_N\delta^2_Z\,\mathrm{ME}(Z,N),\\
C_{\Delta,n}(Z,N)&=(-1)^{N+Z}\,C_{\Delta,p}(Z,N).
\end{aligned}$$ Apart from the sign $-(-1)^N$, the nine-point stencil is the outer product $(1,-2,1)\otimes(1,-2,1)/4$, which gives $\sum w^2=2.25$ (Table I). The neutron and proton forms of $C_\Delta$ are therefore one quantity for odd--odd and even--even nuclei and differ only in sign for odd-$A$ nuclei. $C_\Delta$ takes second differences in both directions. By comparison, $\delta V_{pn}$ takes first differences with step two \[48\]. For an odd--odd centre (odd $N$) the stencil weights the mass excess of the odd--odd nucleus by $+1$, its four odd-$A$ neighbours by $-\tfrac12$ and the four even--even corners by $+\tfrac14$. Extra binding at the center lowers $C_{\Delta,n}$ at fixed neighboring masses. The same contrast can be written as a mixed difference of the unit-step interaction studied in Ref. \[58\]. Both forms use the same nine masses. After multiplication of the proton form by $(-1)^{N+Z}$, every mass has the same coefficient in both forms. The propagated uncertainty of their difference therefore vanishes for any mass covariance matrix, although each contrast has a nonzero uncertainty. AME2026 \[18\] provides all nine masses at 3131 centers, of which 2015 require no extrapolated input.

#### Cross-shell difference.

For an even neutron shell closure $M$, the two-step sum in Eq. (10) gives $$\begin{aligned}
T_n(M)&=\Delta^{(3)}_n(M+2)-\Delta^{(3)}_n(M-2)\\
&=R^{\mathrm{OES}}_n(M)+R^{\mathrm{OES}}_n(M+2).
\end{aligned}$$

## Frequency response

For a kernel $\{w_j\}$ along $N$ the response to $\mathrm{ME}\propto e^{ikN}$ is $H(k)=\sum_j w_j e^{ikj}$. For the second difference and for $R_n$ (centred at $N-1$), $$\begin{aligned}
|H_D(k)|&=4\sin^2\tfrac{k}{2},\\
|H_R(k)|&=2|\sin k|\,(1-\cos k)=4|\sin k|\sin^2\tfrac{k}{2}.
\end{aligned}$$ At small $k$, $|H_D|\simeq k^2$ and $|H_R|\simeq k^3$; at $k=\pi$ (a pure odd--even pattern) $|H_D|=4$ while $|H_R|=0$ (Fig. 1). Writing the staggering part as $(-1)^N a(N)$ moves its spectrum to $k=\pi+q$, where $|H_R(\pi+q)|=4|\sin q|\cos^2(q/2)\simeq4|q|$: in the "staggering frame" $R_n$ acts as a first derivative of the amplitude, which is Eq. (9) again.

For $k=\pi+q$ the additional adjacent sum in $K$ contributes a factor $2|\sin(q/2)|$, so $|H_K(\pi+q)|\simeq4q^2$. The alternating half-difference in $\bar{A}$ gives $|H_{\bar{A}}(k)|=|\sin(k/2)H_R(k)|\simeq k^4/2$ near $k=0$.

![image](figures/fig1_kernels.png){width="5.8in"}

**Figure 1.** (a) Kernel weights on $\mathrm{ME}(N+j)$ for $\Delta^{(3)}$, $R_n$, $K$, $\bar{A}$ and $G_{\mathrm{OES}}$ (odd $N$ or $N_0$; weights of $\Delta^{(3)}$, $\bar{A}$ and $G_{\mathrm{OES}}$ flip sign for even parity). (b) Frequency response $|H(k)|$ for $0.01\leq k\leq0.995\pi$. The logarithmic scale excludes the zeros at $\pi$. Low-$k$ slopes give the order of background rejection ($\Delta^{(3)}\propto k^2$, $R_n,K\propto k^3$, $\bar{A}\propto k^4$, $G_{\mathrm{OES}}\propto k^5$); all filters except $\Delta^{(3)}$ vanish at $k=\pi$, so a constant staggering amplitude gives zero response. Stems are displaced for clarity at each integer neutron offset $j$. Weights and gains are dimensionless. Both $k/\pi$ and $|H(k)|$ use logarithmic scales.

## Physical interpretation of the mass filters

The filters combine established mass differences along two directions. At fixed $Z$, $R^{\mathrm{OES}}_n$ and $K$ track changes in OES and the shell gap, respectively. The parity averages $\bar{A}$ and $G_{\mathrm{OES}}$ characterize the slope and curvature of the OES amplitude. At fixed $N$, $C_{\Delta,n}$ compares three adjacent isotopic chains. Its increment $C$ tracks the evolution of that contrast along the chains. These observables share input masses and need not be statistically independent.

#### Two-neutron separation-energy residual $R_n$.

Equation (5) gives $R_n=0$ wherever $S_{2n}$ varies linearly with $N$. A positive $R_n$ places $S_{2n}(N)$ above the mean of $S_{2n}(N-1)$ and $S_{2n}(N+1)$. A shell closure, a change in deformation, or an alternating component of $S_{2n}$ can produce this curvature. Section V traces these contributions along individual chains.

#### Same-parity OES increment $R^{\mathrm{OES}}_n$.

A positive $R^{\mathrm{OES}}_n$ indicates that $\Delta^{(3)}_n(N)$ exceeds $\Delta^{(3)}_n(N-2)$. By Eq. (9), a constant three-point indicator gives zero regardless of its magnitude. Near a shell closure, single-particle spacings also contribute.

#### Shell-gap half-difference $K$.

Positive $K$ indicates an increase in the two-neutron shell-gap indicator. The maximum of $K$ need not coincide with the closure. Curvature in the staggering amplitude also contributes.

#### Parity-averaged OES increment $\bar{A}$.

A positive $\bar{A}$ indicates an increase on average across the two parity sequences. Opposite signs lead to partial or complete cancellation.

#### Parity-averaged OES curvature $G_{\mathrm{OES}}$.

Positive $G_{\mathrm{OES}}$ indicates that the mean increment increases between successive pairs. This also occurs when a decline slows, even if the slope remains negative.

#### Transverse OES contrast $C_\Delta$.

At fixed $N$, negative $C_{\Delta,n}$ for odd $Z$ indicates a smaller three-point indicator than the mean for the adjacent even-$Z$ chains. The cusp near $N=Z$ can also contribute.

#### Change in transverse OES contrast $C$.

For a negative initial contrast, positive $C$ indicates weaker suppression or a reversal of sign over two neutron numbers. The increment alone does not determine the final sign.

#### Cross-shell OES difference $T_n$.

A positive $T_n$ indicates stronger staggering above the closure. The central value cancels exactly in Eq. (20), so the difference cannot determine the height of the central peak.

## Uncertainties

For a linear filter $F=\sum_i w_i m_i$, the weights of repeated mass excesses $m_i$ are combined before zero coefficients are discarded. Let $u_i$ denote the tabulated standard uncertainty and $C$ the mass covariance matrix. The diagonal and covariance estimates are $$\begin{aligned}
u_d^2&=\sum_i w_i^2 u_i^2,\qquad u_c^2=\boldsymbol w^{\mathsf T} C\boldsymbol w,\\
u_c^2&=\sum_i w_i^2 C_{ii}+2\sum_{i<j} w_i w_j C_{ij}.
\end{aligned}$$ Positive correlations decrease the variance for opposite weights and increase it for weights of the same sign. The diagonal entries $C_{ii}$ may differ slightly from $u_i^2$ through rounding. The Atomic Mass Data Center (AMDC) entries in squared nano-u are multiplied by $(0.00093149410242)^2$ to obtain keV$^2$. A point estimate of $u_c$ requires a complete, positive-semidefinite submatrix. Each mass can enter four neighboring $R_n$ values. For $G_{\mathrm{OES}}$ with equal, independent mass errors, treating these residuals as independent underestimates the standard uncertainty by a factor $\sqrt{4.5/2.5}=1.34$ (Table I).

**Table I.** Kernels of the filters (shown for an isotopic chain). $n$: number of masses; with equal, uncorrelated mass errors $\sigma_m$, the filter uncertainty is $\sigma_m\sqrt{\sum w^2}$.

  Filter                       Masses used                    $n$   $\sum w^2$  Measures
  ---------------------------- ----------------------------- ----- ------------ -----------------------------------------------
  $\Delta^{(3)}$               $N\!-\!1,N,N\!+\!1$             3       1.50     odd--even indicator (pairing $+$ mean field)
  $R_n,\;R_n^{\mathrm{OES}}$   $N\!+\!1,N,N\!-\!2,N\!-\!3$     4       2.50     separation residual and same-parity increment
  $K$                          $N\!+\!2\ldots N\!-\!3$         6       3.00     shell-gap half-difference
  $\bar A$                     $N\!+\!2\ldots N\!-\!3$         6       1.75     OES increment
  $G_{\mathrm{OES}}$           $N_0\!-\!3\ldots N_0\!+\!4$     8       4.50     curvature of $\Delta^{(3)}$
  $C_\Delta$                   three adjacent chains           9       2.25     transverse OES contrast
  $C$                          three adjacent chains          12       3.75     change in transverse OES contrast
  $T_n$                        $M\pm1,M\pm2,M\pm3$             6       3.00     cross-shell OES difference

# Data, models and statistical methods

#### Masses.

The primary data are the unrounded atomic mass excesses of AME2026  \[17, 18\]: 3723 ground states, of which 2687 are not derived from the trend of the mass surface. A clean value requires a central $Z\geq8$ and no extrapolated input. Here measured denotes a non-extrapolated evaluated mass, which may be inferred through the mass network. Coverage comparisons use the ground-state files of NUBASE2020 \[16\] and NUBASE2016 \[86\]. The liquid-drop calibration also reads AME2020 directly \[14, 15\]. Ground-state spins, parities and isomer energies are taken from NUBASE2026 \[19\]; they are not used by any mass filter.

#### Models.

The WS4 predictions exclude the radial-basis-function correction. The BSkG5 table was unavailable for this comparison. Table II gives the mass rms on the 2592 measured masses with $N,Z\ge8$ and on the 2591 masses that all four tables cover.

**Table II.** Mass rms (keV) of the four model tables against the measured AME2026 \[18\] masses with $N,Z\ge8$: on every mass the table covers (number of masses in brackets) and on the common set of 2591 masses. Model predictions from Refs. \[62, 63, 64, 65\].

                        WS4       HFB-27    FRDM-2012        BSkG4
  ------------ ------------ ------------ ------------ ------------
  own set        309 (2592)   533 (2592)   614 (2592)   632 (2591)
  common set            307          532          613          632

#### Uncertainty coverage.

The AME2026 adjustment determines mass covariances \[17\]. The full filter covariance $\boldsymbol\Sigma_F=\mathbf W\boldsymbol\Sigma_m\mathbf W^{T}$ can be evaluated here only when the published covariance table covers every required mass pair, where the rows of $\mathbf W$ are filter weights and $\boldsymbol\Sigma_m=C$. The diagonal estimate in Eq. (22) provides a common baseline. For arbitrary input correlations, $\sigma_F\leq\sigma_{\max}=\sum_i|w_i|\sigma_i$, where $\sigma_i=u_i$. The estimate of intrinsic variance subtracts the mean propagated measurement variance $\langle\mathbf w^{T}\boldsymbol\Sigma_m\mathbf w\rangle$ from the observed variance. Sensitivity tests impose upper limits on the mass uncertainty.

#### Statistics.

Because neighboring filter values share masses, bootstrap confidence intervals \[87\] are obtained by resampling whole isotopic (or isotonic) chains, with 1000--20 000 replicates unless otherwise specified; resampling pairs of adjacent chains gives an alternative estimate. For the 14 closure windows, each mean is reported with an ordinary 95% interval and a 99.64% marginal interval (Bonferroni family coverage of at least 95% for 14 tests under nominal calibration). Correlations are given as Pearson coefficients where an identity concerns covariances, and as Spearman (rank) coefficients otherwise; partial correlations remove a linear dependence of the ranks on $A$ or on $A$ and $I=(N-Z)/A$. Model performance for each filter $F$ is evaluated against two constant predictions. The score $S_0=1-\langle(F_{\exp}-F_m)^2\rangle/\langle F_{\exp}^2\rangle$ compares the model mean squared error with that of a prediction of zero. The score $S_\mu=1-\langle(F_{\exp}-F_m)^2\rangle/\mathrm{Var}(F_{\exp})$ uses the mean of the evaluated filter values over the same nuclei as the reference prediction. Negative scores indicate a larger mean squared error than that of the corresponding reference. For indicators with a large mean, such as $\Delta^{(3)}$, $S_0$ can approach unity even when the residuals exceed the observed spread. In that case $S_\mu$ distinguishes the models more directly. Differences of $S_\mu$ between two models are resampled pairwise on the same chains.

#### Null surfaces.

To separate what smooth trends, generic parity structure and overlapping kernels can produce, filters are also applied to synthetic mass surfaces evaluated at exactly the positions used for the data: white noise, the liquid drop of Eq. (2), a pairing term, a schematic shell term, a Wigner term, an odd--odd binding term, and their sum (Sec. VIII).

#### Edition comparison.

The comparison uses $R^{\mathrm{OES}}$, $G_{\mathrm{OES}}$, $C$, $C_\Delta$, $\bar{A}$ and $K$ along both nuclear axes. Each mass set contains at least one extrapolated input in AME2020 \[15\] and none in AME2026 \[18\]. For each edition $y$, $F_y$ denotes the filter value and $\sigma_y$ its standard uncertainty from diagonal propagation. The standardized change is $z_{\mathrm sys}=(F_{2026}-F_{2020})/\sqrt{\sigma_{2026}^2+\sigma_{2020}^2}$. The denominator omits cross-edition covariance. The dominant input maximizes $|w_i(\mathrm{ME}_{i,2026}-\mathrm{ME}_{i,2020})|$. For each model $m$, $z_m=(F_{2026}-F_m)/\sqrt{\sigma_{2026}^2+r_m^2}$, where $r_m$ is the rms model error for the same filter and direction over all non-extrapolated AME2026 cases covered by that model. These ratios define a screening rule. A case qualifies if $|z_{\mathrm sys}|>2$, all four $z_m$ have the same sign and $\min_m|z_m|>1$.

# Comparison with established mass filters

Three families of established indicators provide benchmarks for the filters of Sec. II.

#### Odd--even indicators.

Alongside the three-point indicator of Eq. (4), the four- and five-point formulas in the mass-excess convention $$\begin{aligned}
\Delta^{(4)}(N) &= \tfrac14(-1)^N\big[\mathrm{ME}(N{+}1)-3\mathrm{ME}(N)\\
&\qquad+3\mathrm{ME}(N{-}1)-\mathrm{ME}(N{-}2)\big], \\
\Delta^{(5)}(N) &= \tfrac18(-1)^{N+1}\big[\mathrm{ME}(N{+}2)\\
&\quad-4\mathrm{ME}(N{+}1)\\
&\quad+6\mathrm{ME}(N)-4\mathrm{ME}(N{-}1)\\
&\quad+\mathrm{ME}(N{-}2)\big] 
\end{aligned}$$ are empirical pairing indicators \[35, 37, 36\]. All three return $\Delta$ for a pure staggering surface $\mathrm{ME}=-\Delta[1+(-1)^N]/2$ (the normalisation used here), and the longer formulas remove more of the smooth background. At even $N$, $\Delta^{(3)}$ also contains the spacing of the single-particle levels near the Fermi surface \[37, 38\].

#### Shell-gap indicators.

The two-neutron shell gap $\delta_{2n}(N)=S_{2n}(N)-S_{2n}(N{+}2)=\mathrm{ME}(N{-}2)-2\mathrm{ME}(N)+\mathrm{ME}(N{+}2)$ \[1, 29\] is a second difference over nuclei of one parity, so a constant staggering contribution cancels. It peaks at magic numbers.

#### Double differences.

The double difference $\delta V_{pn}(Z,N)=-\tfrac14[\mathrm{ME}(Z,N)-\mathrm{ME}(Z,N{-}2)-\mathrm{ME}(Z{-}2,N)+\mathrm{ME}(Z{-}2,N{-}2)]$ \[48, 51\] estimates the mean interaction per proton--neutron pair in even--even nuclei. The four pairs account for the factor $1/4$. In the notation of Zhang *et al.*, their Eq. (6) gives $4\delta V_{pn}(Z,N)$ at the midpoint $(Z-1,N-1)$.

## Test protocol

Every filter in Table III is a fixed linear combination of masses, so its response to any mass surface can be computed exactly. The tests apply each filter to seven model surfaces:

-   a polynomial background in $N$;

-   a constant staggering of size $\Delta$;

-   a staggering whose size changes linearly along the chain, $\Delta(N)=\Delta_0+g(N-N_0)$ ("slope");

-   a staggering whose size changes quadratically, $\Delta(N)=\Delta_0+\tfrac c2(N-N_0)^2$ ("curvature");

-   a mass kink $500\max(0,N-M)$ keV, for which $S_{2n}$ drops by 1 MeV between $M$ and $M+2$;

-   a bilinear contribution to the mass excess, $\delta\mathrm{ME}_{pn}(Z,N)=\alpha_{pn}\,N\,Z$, where $N$ and $Z$ count neutrons and protons and $\alpha_{pn}$ is a constant energy per neutron--proton pair (keV);

-   an extra binding energy $\varepsilon>0$ (keV) in odd--odd nuclei, represented by $\delta\mathrm{ME}_{oo}=-\varepsilon I_o(N)I_o(Z)$ with $I_o(x)=[1-(-1)^x]/2$.

The characterization of each filter includes its white-noise gain $\sqrt{\sum w^2}$, its frequency response $|H(k)|$ along a chain, and the cosine between its weights and the weights of every other filter at the same nuclide. The AME2026 comparison uses the clean-value selection and the four models of Sec. III, using the same chain bootstrap. The cosine is the scalar product of the weight vectors divided by the product of their norms.

**Table III.** Reference indicators (top) and OES diagnostics (bottom), including the established $C_\Delta$ combination. Columns: $n_m$, number of masses; Bkg., highest polynomial degree in $N$ removed exactly (for the two-dimensional filters, the class of surfaces removed); $\Delta$, response to a constant staggering, in units of its size; Slope, response to a staggering whose size changes by $g$ per neutron, in units of $g$ (for $\Delta^{(4)}$ the local value is at $N-1/2$); Kink, peak response in keV to a 1 MeV drop of $S_{2n}$, with the number of responding positions in brackets; $\sqrt{\sum w^2}$, white-noise gain. The column $n$ counts all eligible AME2026 \[18\] values. The last column gives the lowest and highest $S_\mu$ scores among WS4, HFB-27, FRDM-2012, and BSkG4 for nuclei covered by all four models. The reference prediction is the mean of the evaluated filter values for these nuclei. "lin. $N$ or $Z$": any surface linear in $N$ or in $Z$. The relation $R^{\mathrm OES}=(-1)^N R_n$ preserves the absolute response and noise gain. The slope response of $R_n$ alternates in sign ($\pm2$). The scores shown apply to $R^{\mathrm OES}$. Model predictions from Refs. \[62, 63, 64, 65\].

  Filter                      Measures                        $n_m$              Bkg.   $\Delta$                  Slope       Kink   $\sqrt{\sum w^2}$    $n$                          $S_\mu$
  --------------------------- ----------------------------- ------- ----------------- ---------- ---------------------- ---------- ------------------- ------ --------------------------------
  $\Delta^{(3)}$ \[37, 36\]   OES indicator                       3                 1          1            $\Delta(N)$    250 (1)                1.22   2356                       0.35--0.78
  $\Delta^{(4)}$ \[36\]       OES indicator                       4                 2          1   $\Delta(N-\tfrac12)$    125 (2)                1.12   2246                       0.20--0.72
  $\Delta^{(5)}$ \[36\]       OES indicator                       5                 3          1            $\Delta(N)$    125 (3)                1.05   2141                       0.23--0.72
  $\delta_{2n}$ \[1\]         shell gap, one parity               3                 1          0                      0   1000 (3)                2.45   2170                       0.81--0.93
  $\delta V_{pn}$ \[48\]      smooth $pn$ interaction             4     $f(N){+}g(Z)$          0                      0          0                0.50   2077                       0.89--0.96
  $R^{\mathrm OES}$           same-parity increment               4                 2          0                   $+2$    250 (2)                1.58   2151   $-$`<!-- -->`{=html}0.32--0.59
  $K$                         shell-gap half-difference           6                 2          0                      0    250 (4)                1.73   2040                       0.23--0.73
  $\bar A$                    OES increment, $\perp K$            6                 3          0                   $+2$    125 (4)                1.32   2040   $-$`<!-- -->`{=html}0.75--0.48
  $G_{\mathrm OES}$           curvature of $\Delta^{(3)}$         8                 4          0                      0    250 (6)                2.12   1848   $-$`<!-- -->`{=html}0.32--0.57
  $C_\Delta$                  odd-nucleon OES contrast            9   lin. $N$ or $Z$          0                      0          0                1.50   1970                       0.11--0.80

Figure 2 compares the frequency response of each filter with its response to a localized change in binding and shows how well the four models reproduce the measured differences.

![image](figures/figB_comparison.png){width="5.8in"}

**Figure 2.** Reference indicators and OES diagnostics. (a) Frequency responses on a linear $k/\pi$ axis, each normalised to its maximum. The established odd--even indicators pass $k=\pi$, which is the staggering itself. $\delta_{2n}$ peaks at $k=\pi/2$. The increment filters in (a) vanish at $k=\pi$ and are band-pass. (b) Filter values (keV) for a synthetic chain with a smooth liquid-drop-like background, a shell kink at $N=82$ and a pairing gap that grows by 60 keV per neutron between $N=90$ and 100. $\Delta^{(3)}$ follows the gap and also responds to the kink. $\delta_{2n}$ responds to the kink on top of the offset set by the background curvature. $K$ responds mainly to the kink, and weakly where the slope of the gap changes ($N=90$ and 100). $\bar A$ measures the growth of the gap but also responds to the kink. The abscissa is $x=N$ for $\Delta^{(3)}$ and $\delta_{2n}$ and $x=N+1/2$ for $K$ and $\bar A$. The half-step marks the midpoint of the residuals at $N$ and $N+1$. (c) Dimensionless model scores on the common set of AME2026 \[18\] nuclei for each filter. For each model, the bar on the left gives $S_\mu$ relative to the sample mean and the open circle on the right gives $S_0$ relative to zero. Black and model-colored error bars, respectively, span the central 95% of 5000 paired bootstrap samples of whole isotopic chains. The mean is recalculated in each sample. Scores of 1 and 0 indicate perfect agreement and equal mean squared error to the reference, respectively. Negative scores indicate larger errors. Model predictions from Refs. \[62, 63, 64, 65\].

## Sensitivity of established mass filters

The AME2026 values of $\Delta^{(3)}$ have an rms of 1192 keV and a median of 992 keV away from shell closures. A change of the gap along a chain, the subject of this work, therefore appears only as a small difference between large numbers. At a closure, $\Delta^{(3)}$ also responds to the kink with 250 keV per MeV drop of $S_{2n}$, which is the known mixing of pairing and mean-field contributions \[37, 38\]. $\Delta^{(3)}$ and $\Delta^{(5)}$ are almost redundant on the data (Spearman $\rho$ = 0.87).

$\delta_{2n}$ rejects a constant staggering and a linear slope, but it removes only a linear background. The smooth curvature of the mass surface therefore leaves an offset: away from shell closures the median of $\delta_{2n}$ is 692 keV, against $-$`<!-- -->`{=html}9 keV for $K$. Because $\delta_{2n}$ uses one parity at a time, staggering whose size curves along the chain leaks into it unevenly: the leak is $-4c$ at even $N$ and $0$ at odd $N$, so it does not average out. Eq. (17) shows that $K$ measures half the change in $\delta_{2n}$ between adjacent neutron numbers. It removes the quadratic background, still rejects constant and linear staggering, and its leak from curvature, $\pm2c$, changes sign between neighbouring positions and cancels on average.

## Complementary responses of the OES filters

#### Response to constant staggering.

The four longitudinal filters $R^{\mathrm{OES}}$, $K$, $\bar{A}$ and $G_{\mathrm{OES}}$ vanish for staggering of constant amplitude and for smooth backgrounds up to degree 2 ($R^{\mathrm{OES}}$, $K$), 3 ($\bar{A}$) or 4 ($G_{\mathrm{OES}}$). Changes of the staggering and of shell structure therefore appear without first fitting a smooth mass formula. Their rms values on AME2026 are 245 keV for $\bar{A}$, 340 keV for $R^{\mathrm{OES}}$ and 480 keV for $K$, compared with 1192 keV for $\Delta^{(3)}$. The suppression has the limits given in Sec. II: curved backgrounds and curved staggering amplitudes leak.

#### The slope of the staggering is measured directly.

$R^{\mathrm{OES}}$ and $\bar{A}$ return $2g$ for a staggering whose size changes by $g$ per neutron; $K$ and $G_{\mathrm{OES}}$ return zero for the same surface. The same response follows by differencing $\Delta^{(3)}$ two steps apart. In frequency (Fig. 2a), a slowly changing staggering fills sidebands close to $k=\pi$. There the response of $R^{\mathrm{OES}}$ and $\bar{A}$ grows linearly with the distance from $k=\pi$, and that of $K$ quadratically. In the synthetic chain of Fig. 2b:

-   $K$ responds mainly at the kink ($\pm$`<!-- -->`{=html}250 keV);

-   $\bar{A}$ returns $2g=120$ keV where the gap grows;

-   $\bar{A}$ also responds to the kink with 125 keV, so neither filter isolates one effect near a closure.

#### Smooth and odd--odd contributions.

For the bilinear mass term, a two-neutron difference gives $2\alpha_{pn}Z$. Taking the two-proton difference then gives $4\alpha_{pn}$, so the factor $-1/4$ in $\delta V_{pn}$ yields $-\alpha_{pn}$. At fixed $Z$ the term is linear in $N$, so its second neutron difference and $C_{\Delta,n}$ both vanish.

For the odd--odd term, steps of two preserve parity and $\delta V_{pn}=0$. The three-point indicator changes by $-\varepsilon$ on odd-$Z$ chains and by zero on even-$Z$ chains. Subtracting the mean of the neighbouring chains therefore gives $$\delta C_{\Delta,n}=(-1)^Z\varepsilon .$$ These cancellations require constant coefficients. Section VIII also considers a binding energy that varies with $A$.

#### Shared masses.

For equal, uncorrelated mass errors, the correlation between two filter errors is the cosine between their weight vectors. At a common index $N$ this cosine is $(-1)^N\,2/3$ for $\Delta^{(3)}$ and $\delta_{2n}$, $1/\sqrt{2}\simeq0.71$ for $\delta_{2n}$ and $K$, and zero for $K$ and $\bar{A}$. The one-step overlap of $K$ and $\bar{A}$ is an unnormalized scalar product.

## Controlled perturbations and the required mass precision

Table IV uses a synthetic Sn chain with $Z=50$ and $-B_{\mathrm LD}$ from Eq. (2) with $\delta_p=0$ and $(a_v,a_s,a_c,a_a)=(15.75,17.8,0.711,23.7)$ MeV. Adding a profile $a\mathbf t$ to the masses changes the filter at centre $N$ by $a\mathbf w_N^T\mathbf t$. For a fixed background and independent inputs of common standard uncertainty $\sigma$, the filter uncertainty is $g\sigma$. The peak absolute change $P$, noise gain $g$ and largest $\sigma$ giving a peak at least twice this uncertainty satisfy $$P(a)=|a|\max_N|\mathbf w_N^T\mathbf t|,\quad
 g=\sqrt{\sum_i w_i^2},\quad
 \sigma_{\mathrm req}=\frac{P(a)}{2g}.$$ The limits are evaluated at $a=50$ keV and scale linearly with $|a|$. This local sensitivity criterion assigns no significance to a peak selected from noisy data.

#### Background and staggering.

On the smooth surface at $A=120,121$, $\Delta^{(3)}$ leaves 139 keV and $\delta_{2n}$ 1114 keV; $R^{\mathrm{OES}}$ and $K$ leave 7 and 14 keV, $\bar{A}$ and $G_{\mathrm{OES}}$ less than 1 keV. A constant staggering is returned by $\Delta^{(3,4,5)}$ and rejected by $\delta_{2n}$ and by every OES filter. A staggering whose size grows by 50 keV per neutron gives 100 keV in $R^{\mathrm{OES}}$ and $\bar{A}$ and nothing in $K$, $G_{\mathrm{OES}}$ and $\delta_{2n}$.

#### Local and broad structure.

A 1 MeV drop of $S_{2n}$ gives 1000 keV in $\delta_{2n}$ and 250 keV in $R^{\mathrm{OES}}$; $\delta_{2n}$ is the most sensitive indicator of a shell gap even after its larger noise gain is taken into account ($\sigma_{\mathrm req}=10$ against 4 keV). A 1 MeV rise of $S_{2n}$ spread over about six neutrons, like an onset of deformation, gives 311 keV in $\delta_{2n}$ but at most 36 keV in the OES filters: they attenuate gradual changes. A Wigner cusp contaminates every filter near $N=Z$.

#### A single mass.

Increasing the mass at $N=71$ by 50 keV changes each output by 50 keV times the coefficient of that mass. Scanning $62\leq N\leq78$ gives $P=50\max_i|w_i|$ in keV. The smallest peak is 37.5 keV for $\Delta^{(4)}$, $\Delta^{(5)}$ and $\bar{A}$ (weight magnitude 0.75), and the largest is 100 keV for $\delta_{2n}$ (2). The corresponding limits across all eight filters range from 14.2 keV for $\bar{A}$ to 20.4 keV for $\Delta^{(3)}$ and $\delta_{2n}$. For example, $R^{\mathrm{OES}}$ gives $50/(2\sqrt{2.5})=15.8$ keV. A bias of the same sign and magnitude produces the identical pattern. An independent mass determination can test this ambiguity.

**Table IV.** Synthetic responses in keV. The first row gives the maximum absolute background output at $N=70,71$. Subsequent rows give absolute changes relative to that background, evaluated at $N=71$ for constant staggering, as the median over $64\leq N\leq76$ for the gradient (dashes denote a position-dependent gap), and as peaks for the four local profiles. The final rows give the dimensionless gain and per-mass limits in keV for each profile rescaled to 50 keV.

  Feature                                       $\Delta^{(3)}$   $\Delta^{(4)}$   $\Delta^{(5)}$   $\delta_{2n}$   $R^{\mathrm{OES}}$       $K$   $\bar{A}$   $G_{\mathrm OES}$
  ------------------------------------------- ---------------- ---------------- ---------------- --------------- -------------------- --------- ----------- -------------------
  smooth background, $A=120,121$                      139.2711           1.7786           0.0291       1114.4017               7.2358   14.2336       0.119              0.0095
  constant staggering, 1 MeV                              1000             1000             1000               0                    0         0           0                   0
  staggering gradient, 50 keV/$n$                           --               --               --               0                  100         0         100                   0
  shell gap, 1 MeV                                         250              125              125            1000                  250       250         125                 250
  deformation onset, 1 MeV                              40.917            4.892            2.014         311.223               19.158    36.312       6.701               7.703
  Wigner cusp, $W=0.5$ MeV                                 500              250              250            2000                  500       500         250                 500
  single-mass shift, 50 keV                                 50             37.5             37.5             100                   50        50        37.5                62.5
  noise gain $\sqrt{\sum w^2}$                           1.225            1.118            1.046           2.449                1.581     1.732       1.323               2.121
  $\sigma_{\mathrm req}$, shell gap                      5.103            2.795            2.988          10.206                3.953     3.608       2.362               2.946
  $\sigma_{\mathrm req}$, deformation onset              0.835            0.109            0.048           3.176                0.303     0.524       0.127               0.091
  $\sigma_{\mathrm req}$, Wigner cusp                   20.412            11.18           11.952          40.825               15.811    14.434       9.449              11.785
  $\sigma_{\mathrm req}$, single-mass shift             20.412           16.771           17.928          20.412               15.811    14.434      14.174              14.731

## Model discrimination

On the data, the reference indicators and the OES diagnostics rank the four models in nearly the same way (Fig. 2c and Sec. X). Measured against the variance of the data, every filter separates the models: $S_\mu$ ranges from 0.20 to 0.96 for the reference indicators and from $-$`<!-- -->`{=html}0.75 to 0.80 for the OES diagnostics. The latter identify components of the mass surface that a model fails to reproduce.

The five OES diagnostics in the model comparison require 4--9 masses, compared with 3--5 for the reference indicators. The additional increment $C$ requires 12 distinct masses after cancellation of shared terms and is outside this benchmark. The number of usable values falls from 2356 for $\Delta^{(3)}$ to 1848 for $G_{\mathrm{OES}}$, a reduction of 21.6%. Requiring predictions from all four models leaves 2340 and 1832 positions, respectively. The five diagnostics have white-noise gains of 1.32--2.12, between those of $\Delta^{(3)}$ (1.22) and $\delta_{2n}$ (2.45).

# Isotopic chains: from masses to $R^{\mathrm{OES}}_n$

## The chart

Figure 3 shows four neutron filters over the chart , with the corresponding proton filters obtained by interchanging $Z$ and $N$ . The magic numbers appear in $R^{\mathrm{OES}}$ as pairs of extreme stripes, because $\Delta^{(3)}$ at a magic even number contains the shell gap, which enters $R^{\mathrm{OES}}$ at $M$ and $M+2$ with opposite signs. $K$ turns each closure into a dipole \[Eq. (17)\] and shows weaker bands at the onset of deformation near $N\approx60$ and $N\approx90$.

![image](figures/fig2_maps_neutron.png){width="5.8in"}

**Figure 3.** Neutron mass filters evaluated with non-extrapolated AME2026 \[18\] masses. (a) Two-neutron increment $R^{\mathrm{OES}}_n$ of the three-point staggering. (b) Half the change in the two-neutron shell gap, $K_n$. (c) Parity-averaged OES increment $\bar{A}_n$. (d) Change in the transverse OES contrast, $C_n(Z,N)=C_{\Delta,n}(Z,N)-C_{\Delta,n}(Z,N-2)$. Each row has integer $Z$. Cell centers lie at $x=N$ in (a,d) and at $x=N+1/2$ in (b,c) (Sec. II F). Thus $K_n$ at $x=90.5$ compares the gaps at 90 and 89. Vertical dashed lines at magic neutron numbers run between columns in (b,c). Red denotes positive values and blue negative values. Only the colors saturate, at $\pm600$, $\pm1500$, $\pm400$ and $\pm400$ keV in (a)--(d), respectively. Gray denotes missing or extrapolated inputs.

## Six regions

Figure 4 follows three isotopic chains in each of six regions through the five steps of Sec. II: $S_{2n}$, $\delta_{2n}$, $\Delta^{(3)}_n$, $R_n$ and $R^{\mathrm{OES}}_n$. All input masses are non-extrapolated. Parentheses denote standard uncertainties in the last quoted digits, propagated with the diagonal approximation unless specified otherwise. For averages, coefficients of shared masses are combined before propagation.

#### Ca, Ti, Cr ($N=28$, 32, 34).

$S_{2n}$ of Ca drops at $N=28$, 32 and 34, and $\delta_{2n}$ of Ca reaches 5723(2), 3824(12), and 2460(250) keV, respectively. The decreases at $N=32$ and 34 are smaller in Ti and Cr. In Ca, $\Delta^{(3)}$ peaks at 2403.87(6) keV at $N=28$, where it includes the shell gap contribution. At $N=29$, 31, and 33 it falls to 607.1(8), 595.4(10), and 305(44) keV, respectively. At the $N=32$ subshell closure it reaches 1406(22) keV. In the independent-particle limit, half the single-particle spacing contributes at even $N$ \[37, 38\]. Both $R_n$ and $R^{\mathrm{OES}}_n$ change sign near the closures on a scale of several hundred keV.

#### Ni, Cu, Zn ($N=40$, 50).

The $N=40$ subshell gives only a modest maximum of $\delta_{2n}$ in Ni. The neutron OES in Cu is smaller than in Ni and Zn at each $N$ from 32 to 44. The mean differences, Ni minus Cu and Zn minus Cu, are 276.3(12) and 424.1(10) keV, respectively (Sec. VIII). In Zn, $\delta_{2n}$ rises to 3508(6) keV at $N=50$.

#### Zr, Mo, Ru ($N=56$, 60).

$\delta_{2n}$ of Zr is large at $N=56$ and 57 and negative at $N=59$ as $S_{2n}$ rises across $N=60$. At $N=59$, AME2026 \[18\] gives $\delta_{2n}=-864(23)$, $+115(9)$, and $+641(2)$ keV for Zr, Mo, and Ru, respectively, with diagonal standard uncertainties. Full covariance propagation gives uncertainties of 22.6 and 1.3 keV for Zr and Ru, respectively. The Mo covariance block is incomplete. In Zr the abrupt rise, consistent with the onset of deformation, gives $R^{\mathrm{OES}}_n=787(11)$ keV at $N=59$ (diagonal propagation). The transition is more gradual in Mo and Ru.

#### Sn, Sb, Te ($N=82$).

At $N=82$, $\delta_{2n}$ is 6530(5), 6169(4), and 5454(7) keV in Sn, Sb, and Te, respectively. In Sn, $\Delta^{(3)}_n$ spans 1.06--1.33 MeV at $N=76$--81 and 0.62--0.70 MeV at $N=83$--86. In Sb the corresponding ranges are 0.82--1.20 and 0.29--0.57 MeV. Above the closure, Sb has the weakest staggering of the three chains (Sec. IX). All three chains have negative increments at $N=76$--81.

#### Sm, Gd, Dy ($N=90$).

At $N=89$, $\delta_{2n}$ is $-542.1(21)$, $-494.0(34)$, and $-246(8)$ keV, respectively. The negative values reflect the rise in $S_{2n}$ near the onset of deformation. In all three chains $R^{\mathrm{OES}}_n$ is positive from $N=85$ to 89. At $N=89$ the increments are 272.5(14), 278(4), and 188(5) keV. At $N=91$ they are $-281.2(14)$, $-273.3(13)$, and $-258(7)$ keV. Thus $\Delta^{(3)}_n$ increases before the transition and decreases immediately afterward.

#### Pb, Bi, Po ($N=126$).

At $N=126$, $\delta_{2n}$ is 4983.6(8), 4607(3), and 4067.2(14) keV in Pb, Bi, and Po, respectively. The mean increments over $N=114$--122 are $-77.1(32)$, $-54.2(21)$, and $-77.1(29)$ keV. Over $N=129$--132 they are $27(7)$, $161(5)$, and $34.6(9)$ keV. The increments in Bi span 136--179 keV, compared with 16--48 keV in Pb and Po. The recovery is strongest in Bi.

#### Models.

Figure 5 compares $\Delta^{(3)}_n$ and $R^{\mathrm{OES}}_n$ with the four models for one chain per region. All models reproduce the large features at the closures. In Ca beyond $N=28$ they predict odd-$N$ values of $\Delta^{(3)}$ of 0.76--1.74 MeV, 1.2 to 5.7 times the measured ones. In Sb beyond $N=82$ they overestimate the reduced OES. At the deformation onset in Gd, the measured $R^{\mathrm{OES}}_n=278(4)$ keV at $N=89$ exceeds all four predictions ($-170$ to 100 keV). HFB-27 adds large oscillations of $R^{\mathrm{OES}}_n$ below and above $N=82$ and $N=126$ that the data do not show.

![image](figures/figC_chains.png){width="5.8in"}

**Figure 4.** Three isotopic chains in each of six regions (columns), using non-extrapolated masses. From top to bottom the rows show $S_{2n}$, $\delta_{2n}$, $\Delta^{(3)}_n$, $R_n$ and $R^{\mathrm{OES}}_n$ for integer $N$ at fixed $Z$. The first two rows use MeV and the last three use keV, with $R^{\mathrm{OES}}_n=(-1)^N R_n$. Dashed lines mark the neutron numbers discussed in the text. Circles, squares and triangles follow the chain order in each heading. Lines guide the eye. Error bars give one standard uncertainty from diagonal mass variances and may be smaller than the symbols. Masses from AME2026 \[18\].

![image](figures/figC_models.png){width="5.8in"}

**Figure 5.** $\Delta^{(3)}_n$ (top) and $R^{\mathrm{OES}}_n$ (bottom) for one chain per region: AME2026 \[18\] (points) and the four models (distinct line styles). Thin black lines join successive AME2026 values. Both rows show energies in keV against integer $N$ at fixed $Z$. Each panel has its own vertical range. Model curves show point predictions. Error bars give one standard uncertainty from diagonal mass variances and may be smaller than the symbols. Model predictions from Refs. \[62, 63, 64, 65\].

# Odd--even staggering across shell closures

The mean of $R^{\mathrm{OES}}$ over a window of four positions is an endpoint difference of $\Delta^{(3)}$. For the window $M+3\ldots M+6$ above a closure $M$, $$\begin{aligned}
\tfrac14\sum_{N=M+3}^{M+6}R^{\mathrm{OES}}(N)&=\tfrac14\big[\Delta^{(3)}(M{+}6)+\Delta^{(3)}(M{+}5)\\
&\qquad-\Delta^{(3)}(M{+}2)-\Delta^{(3)}(M{+}1)\big],
\end{aligned}$$ so the four values within a chain are correlated. Each complete chain contributes the mean of its four values. All chain means carry equal weight. The comparison pairs the window above each closure with the window $M-5\ldots M-2$ below it. Neither window contains $\Delta^{(3)}(M)$ itself. Table V compares the changes within chains measured on both sides. Separate estimates for each window also include chains measured on only one side.

#### Result.

Figure 6 and Table VI give all 14 windows with ordinary and simultaneous intervals. Below $N=50$, 82 and 126 the mean is negative even with simultaneous intervals, and below $N=28$ and $Z=28$ at 95%: $\Delta^{(3)}$ *decreases* over the last isotopes before these closures (for example $-$`<!-- -->`{=html}62 keV per two neutrons below $N=82$). The independently selected windows above $N=50,82$ and $Z=28,50,82$ have positive means (61, 56, 156, 66 and 85 keV). Above $N=28$ and $N=126$, and below $Z=50$, the intervals include zero. For comparison, clean values of $R^{\mathrm{OES}}$ outside all closure regions average $-$`<!-- -->`{=html}19 keV \[$-$`<!-- -->`{=html}27, $-$`<!-- -->`{=html}9\] for neutrons and 17 keV \[5, 28\] for protons.

#### Matched chains.

For each chain complete on both sides, subtract its lower-window mean of $R^{\mathrm{OES}}$ from its upper-window mean (Table V). The mirrored choice reflects the endpoints of $\Delta^{(3)}$ about the closure. Resampling paired chains 100 000 times gives Bonferroni intervals for seven closures within each window choice. For the mirrored comparison at $N=50,82,126$ the rises are 140, 128 and 164 keV, with simultaneous intervals $[79,197]$, $[84,173]$ and $[86,238]$ keV. A rise across $N=126$ is compatible with an upper mean consistent with zero. At $Z=50$ the five common chains ($N=67$--71) give $-100$ keV. Neither window choice supports a recovery there.

**Table V.** Matched chains across closures. Each column gives the number of chains complete on both sides, the mean paired change (above minus below, keV) and its 95% percentile interval. Both comparisons use $M+3$ through $M+6$ above the closure. The lower windows start at $M-5$ and $M-4$, respectively, and span four positions. The small proton samples describe only the listed subsets. Masses from AME2026 \[18\].

  Closure     $n$   Original           95%   $n$   Mirrored            95%
  --------- ----- ---------- ------------- ----- ---------- --------------
  $N=28$        6        223    $[44,412]$     7        126    $[-32,301]$
  $N=50$        9        116    $[58,166]$     9        140     $[96,184]$
  $N=82$       10         80    $[49,106]$    11        128     $[96,161]$
  $N=126$       8        126    $[75,178]$     9        164    $[107,219]$
  $Z=28$        2        228   $[145,311]$     3        226    $[178,283]$
  $Z=50$        4      $-15$    $[-87,39]$     5     $-100$   $[-152,-48]$
  $Z=82$        4        135   $[101,169]$     5        195    $[180,207]$

#### Robustness.

Dropping any one chain moves no window mean across zero; the largest change is for $N=28$ below \[$-$`<!-- -->`{=html}191, $-$`<!-- -->`{=html}110\] keV. Shifting the windows by one position, or using two or six positions, keeps the sign of every window below $N=50$, 82, 126 and above $N=50$, 82, $Z=28$, 50, 82 (Table VII). Chains of even and odd spectator number give the same sign in each of these windows; their sizes can differ, for example above $N=82$: 83 keV for even $Z$ and 31 keV for odd $Z$.

#### The window below $Z=82$.

One window has the opposite sign: below $Z=82$ the mean is positive, 58 keV \[30, 86\], and remains positive with the simultaneous interval. Figure 6c shows the chains behind it. The positive mean comes from the neutron mid-shell, $N=102$--114, where the isotonic means average 90 keV, against $-$`<!-- -->`{=html}2 keV for the other 7 chains; within the window the increments at Ir, Au and, for $N\ge106$, Hg are positive, those at Pt negative. Shape coexistence \[88\] and the shape staggering observed in neutron-deficient Hg \[89\] suggest that deformation may affect the proton OES near $Z=82$. The mass differences alone cannot isolate this effect. The window is also less robust than the others: moved one position closer to the closure ($Z=78$--81) its mean is $-$`<!-- -->`{=html}25 keV \[$-$`<!-- -->`{=html}46, $-$`<!-- -->`{=html}4\].

#### Models.

The models reproduce the pattern only in part (Fig. 6b). HFB-27 and BSkG4 predict larger post-closure rises than observed above $N=28$, 50, 82 and $Z=28$, 50, by factors of up to five. WS4 comes closest overall. FRDM-2012 gives no rise above $N=50$, 82 and 126.

![image](figures/figD6_closures.png){width="5.8in"}

**Figure 6.** $R^{\mathrm{OES}}$ around closures. (a) Mean over chains at each distance from the neutron closures, with 95% intervals; the band is the reference outside closure regions, and the grey regions are the windows of panel (b). (b) Window means below (open) and above (filled) each closure, averaged over chains with complete windows, with 95% (thick) and simultaneous (thin, 14{} windows) intervals and the model means (ticks); the window below $Z=82$ is highlighted. (c) The four proton OES increments of each isotonic chain in the window below $Z=82$ and their mean; the shaded band is $N=102$--114. Panel (b) selects chains separately on each side. Table V compares the same chains. All ordinates are in keV. In (a) the dotted line marks $N-M=0$ and small horizontal offsets separate symbols. In (b) the dashed line separates neutron and proton groups. Both groups use $M-5$ to $M-2$ and $M+3$ to $M+6$ along their respective axes ($N$ or $Z$). In (c) each integer $N$ labels an isotonic chain with $Z=77$--80. Masses from AME2026 \[18\]. Model predictions from Refs. \[62, 63, 64, 65\].

**Table VI.** Chain-balanced means of $R^{\mathrm{OES}}$ (keV) below and above each closure, over the $n$ chains with all four values, with ordinary 95% and simultaneous (99.64%) intervals. Masses from AME2026 \[18\].

  --------- ------------------------ ------------------------- ----------------------------------------------------- ----------------------------------------------------- ------------------------ ------ -------------------------------- ---------------------------------
              below, $M-5\ldots M-2$                                                                                                                                         above, $M+3\ldots M+6$                                         
  Closure                        $n$                      mean                                                   95%                                               simult.                      $n$   mean                              95%                           simult.
  $N=28$                          10   $-$`<!-- -->`{=html}156   \[$-$`<!-- -->`{=html}282, $-$`<!-- -->`{=html}37\]                       \[$-$`<!-- -->`{=html}342, 11\]                       12     42    \[$-$`<!-- -->`{=html}2, 93\]   \[$-$`<!-- -->`{=html}19, 120\]
  $N=50$                          14    $-$`<!-- -->`{=html}78   \[$-$`<!-- -->`{=html}112, $-$`<!-- -->`{=html}37\]   \[$-$`<!-- -->`{=html}125, $-$`<!-- -->`{=html}14\]                       17     61                       \[49, 72\]                        \[43, 77\]
  $N=82$                          15    $-$`<!-- -->`{=html}62    \[$-$`<!-- -->`{=html}81, $-$`<!-- -->`{=html}43\]    \[$-$`<!-- -->`{=html}91, $-$`<!-- -->`{=html}33\]                       19     56                       \[35, 76\]                        \[25, 87\]
  $N=126$                         12    $-$`<!-- -->`{=html}68    \[$-$`<!-- -->`{=html}83, $-$`<!-- -->`{=html}48\]    \[$-$`<!-- -->`{=html}89, $-$`<!-- -->`{=html}37\]                       10     27   \[$-$`<!-- -->`{=html}16, 71\]    \[$-$`<!-- -->`{=html}36, 92\]
  $Z=28$                          14    $-$`<!-- -->`{=html}68    \[$-$`<!-- -->`{=html}136, $-$`<!-- -->`{=html}4\]                       \[$-$`<!-- -->`{=html}171, 23\]                       13    156                     \[104, 212\]                       \[86, 238\]
  $Z=50$                          21    $-$`<!-- -->`{=html}24                         \[$-$`<!-- -->`{=html}50, 3\]                        \[$-$`<!-- -->`{=html}64, 15\]                       21     66                       \[39, 94\]                       \[25, 108\]
  $Z=82$                          20                        58                                            \[30, 86\]                                           \[18, 100\]                       20     85                      \[58, 109\]                       \[45, 118\]
  --------- ------------------------ ------------------------- ----------------------------------------------------- ----------------------------------------------------- ------------------------ ------ -------------------------------- ---------------------------------

**Table VII.** Robustness of the closure windows (keV): chain-balanced mean, range of the leave-one-chain-out means, windows shifted one position away from (outward) or towards (inward) the closure, windows of two and six positions, and chains of even and odd spectator number. A dash marks an inward shift that would enter the excluded positions next to the closure. Masses from AME2026 \[18\].

  Window                                mean                                     leave-one-out                   outward                    inward                    2 pos.                    6 pos.                  even sp.                   odd sp.
  ---------------- ------------------------- ------------------------------------------------- ------------------------- ------------------------- ------------------------- ------------------------- ------------------------- -------------------------
  $N=28$, below      $-$`<!-- -->`{=html}156   $-$`<!-- -->`{=html}191/$-$`<!-- -->`{=html}110   $-$`<!-- -->`{=html}319    $-$`<!-- -->`{=html}95   $-$`<!-- -->`{=html}138   $-$`<!-- -->`{=html}181   $-$`<!-- -->`{=html}228    $-$`<!-- -->`{=html}84
  $N=28$, above                           42                                             24/53                        60                        --                       118                        42                        39                        45
  $N=50$, below       $-$`<!-- -->`{=html}78     $-$`<!-- -->`{=html}91/$-$`<!-- -->`{=html}71    $-$`<!-- -->`{=html}77    $-$`<!-- -->`{=html}68    $-$`<!-- -->`{=html}50    $-$`<!-- -->`{=html}60    $-$`<!-- -->`{=html}99    $-$`<!-- -->`{=html}56
  $N=50$, above                           61                                             59/65                        58                        --                        35                        35                        68                        54
  $N=82$, below       $-$`<!-- -->`{=html}62     $-$`<!-- -->`{=html}68/$-$`<!-- -->`{=html}56    $-$`<!-- -->`{=html}54    $-$`<!-- -->`{=html}91    $-$`<!-- -->`{=html}60    $-$`<!-- -->`{=html}59    $-$`<!-- -->`{=html}64    $-$`<!-- -->`{=html}61
  $N=82$, above                           56                                             51/61                        81                        --                        45                        58                        83                        31
  $N=126$, below      $-$`<!-- -->`{=html}68     $-$`<!-- -->`{=html}75/$-$`<!-- -->`{=html}64    $-$`<!-- -->`{=html}55   $-$`<!-- -->`{=html}119    $-$`<!-- -->`{=html}77    $-$`<!-- -->`{=html}74    $-$`<!-- -->`{=html}65    $-$`<!-- -->`{=html}71
  $N=126$, above                          27                                             12/41     $-$`<!-- -->`{=html}7                        --                        44                         0                        38                        17
  $Z=28$, below       $-$`<!-- -->`{=html}68     $-$`<!-- -->`{=html}83/$-$`<!-- -->`{=html}48   $-$`<!-- -->`{=html}353    $-$`<!-- -->`{=html}26   $-$`<!-- -->`{=html}125   $-$`<!-- -->`{=html}183    $-$`<!-- -->`{=html}22   $-$`<!-- -->`{=html}114
  $Z=28$, above                          156                                           140/166                       128                        --                       105                       107                       193                       113
  $Z=50$, below       $-$`<!-- -->`{=html}24     $-$`<!-- -->`{=html}29/$-$`<!-- -->`{=html}18    $-$`<!-- -->`{=html}26                         2                        64     $-$`<!-- -->`{=html}7    $-$`<!-- -->`{=html}27    $-$`<!-- -->`{=html}19
  $Z=50$, above                           66                                             59/72                        72                        --                       104                        59                        81                        53
  $Z=82$, below                           58                                             51/63                        64    $-$`<!-- -->`{=html}25                        84                        56                        70                        42
  $Z=82$, above                           85                                             80/92                        52                        --                       105                        62                        90                        80

# Parity-dependent fluctuations of the odd--even staggering

## Covariance, correlation and the two parities

Let $E$ and $O$ be the values of $R^{\mathrm{OES}}$ at the even and at the odd neutron number of an adjacent pair. By Eqs. (12) and (13), exactly $$\begin{aligned}
K=E-O,&\qquad \bar{A}=\tfrac12(E+O),\\
\mathrm{Cov}(K,\bar{A})&=\tfrac12\left[\mathrm{Var}(E)-\mathrm{Var}(O)\right].
\end{aligned}$$ This is the sum-and-difference identity, valid for any two variables of finite variance; the covariance of $E$ and $O$ cancels from it whatever its value. Equation (27) fixes the covariance and therefore the sign of the correlation, not its rank form. The Pearson coefficient follows exactly from the spreads and from $\mathrm{Cov}(E,O)$: $$\rho_P(K,\bar{A})=\frac{\sigma_E^2-\sigma_O^2}{\sqrt{(\sigma_E^2+\sigma_O^2)^2-4\,\mathrm{Cov}(E,O)^2}}.$$ For the 1525 pairs away from shell closures, $\mathrm{Cov}(E,O)=5473$ keV$^2$ (correlation 0.30), and Eq. (28) and the direct calculation both give $\rho_P=-0.285$ (95% interval \[$-$`<!-- -->`{=html}0.46, $-$`<!-- -->`{=html}0.10\]); the Spearman coefficient is $-$`<!-- -->`{=html}0.32. Table VIII gives the same quantities for the models. The anticorrelation of $K$ and $\bar{A}$ is therefore the statement $\sigma_O>\sigma_E$, which motivates a direct comparison of the two parities.

In AME2026, $\sigma_O/\sigma_E=1.32$, with 95% interval \[1.08, 1.61\] from resampling chains and \[1.16, 1.52\] from resampling pairs of chains. The median absolute deviation ratio is 1.29. Of 1525 pairs, 1395 share an increment with the next pair. Counting each increment once gives 1655 values and a ratio of 1.37. Randomly exchanging parity labels for entire chains gives a one-sided $p=0.0018$ (177 exceedances in 100 000 draws, with a plus-one correction). Pairs starting at even and odd $N$, analysed separately to avoid repeated increments within each subset, give 1.27 and 1.37. Of 76 chains with at least four distinct increments of each parity, 68 have $\sigma_O>\sigma_E$ (one-sided sign test, $p=2.8\times10^{-13}$ under independent equiprobable signs). Shared calibration errors can correlate chains.

#### A signed variance contrast.

To express the parity dependence in units of both variance and energy, define $$D_{\mathrm OES}=\tfrac23\left(\sigma_O^2-\sigma_E^2\right),\qquad Q_{\mathrm OES}=\mathrm{sgn}(D_{\mathrm OES})\sqrt{|D_{\mathrm OES}|}.$$ $D_{\mathrm OES}$ is a variance contrast and $Q_{\mathrm OES}$ a signed energy scale; neither assumes a model. AME2026 gives $Q_{\mathrm OES}=84$ keV \[45, 113\]. The self-consistent tables give larger contrasts, $D_{\mathrm OES}$ 2.9 (HFB-27) and 2.3 (BSkG4) times the data. WS4 gives a negative contrast, $Q_{\mathrm OES}=-82$ keV, i.e. a reversed hierarchy, and FRDM-2012 a contrast compatible with zero (Fig. 7b). A reversed or vanishing contrast shows that a table does not reproduce the measured hierarchy; it does not show that the table contains no odd-neutron fluctuations.

## Physical interpretation of the variance contrast

#### Reference surface.

Along an isotopic chain of fixed $Z$ write the mass excess as $$\mathrm{ME}(Z,N)=S_Z(N)+\eta_N\,q_n(Z,N),$$ where $\eta_N=\tfrac12[1-(-1)^N]$ selects odd $N$, $S_Z$ is a smooth surface through the even-$N$ members of the chain and $q_n$ is the extra energy of the odd neutron relative to it. For even $Z$ the even-$N$ members are even--even nuclei. For odd $Z$ they are odd-$A$ nuclei, so $S_Z$ contains the blocking energy of the odd proton, and $q_n$ contains, in addition to the energy of the odd neutron, the residual interaction of the odd proton and the odd neutron in the odd--odd nucleus. Then $$\begin{aligned}
R^{\mathrm{OES}}(N_{\mathrm odd})&=q_n(N)-q_n(N-2)\\
&\quad-\tfrac12\left[\delta^2S_Z(N)-\delta^2S_Z(N-2)\right],\\
R^{\mathrm{OES}}(N_{\mathrm even})&=\tfrac12\left[q_n(N+1)-q_n(N-3)\right]\\
&\quad+\tfrac12\left[\delta^2S_Z(N)-\delta^2S_Z(N-2)\right].
\end{aligned}$$ Equation (31) gives opposite signs for the curvature terms. The odd-$N$ increment samples one step of $q_n$ along the odd sequence, whereas the even-$N$ increment averages two successive steps. For a linear trend these contributions are equal. For the fluctuating part, assume stationarity with variance $\gamma_0=s_q^2$ and covariances $\gamma_j=\mathrm{Cov}[q_n(N),q_n(N-2j)]$ for $j=1,2$. If the fluctuations are independent of the curvature and the remaining contributions have equal variance in both parity samples, the variance difference is $$\mathrm{Var}(O)-\mathrm{Var}(E)=\tfrac32\gamma_0-2\gamma_1+\tfrac12\gamma_2,$$ so that $s_q^2=(\sigma_O^2-\sigma_E^2)/(1.5-2\rho_1+0.5\rho_2)$ with $\rho_i=\gamma_i/\gamma_0$.

#### The scale depends on the correlation of neighbouring odd nuclei.

For uncorrelated fluctuations, $s_q=Q_{\mathrm OES}=84$ keV. For an AR(1) correlation ($\rho_2=\rho_1^2$), $\rho_1=-0.3$, 0.3, 0.5 and 0.7 give 70, 106, 130 and 175 keV (Table IX, Fig. 7c). If, in addition, the curvature term is uncorrelated from one position to the next, the covariance of adjacent $E$ and $O$ values is $\tfrac12\gamma_0(1-\rho_1^2)$, and together with Eq. (32) it gives a moment estimate $\rho_1=0.36$ \[$-$`<!-- -->`{=html}0.15, 0.90\] and $s_q=108$ keV \[84, 236\] (after subtraction of the measurement covariance, 90% of the replicas admit a solution). The same estimator gives $\rho_1=0.59$, $s_q=249$ keV for HFB-27 and $\rho_1=0.23$, $s_q=151$ keV for BSkG4. Along the chains the correlation of $R^{\mathrm{OES}}$ two neutrons apart is $-$`<!-- -->`{=html}0.05 at odd and $-$`<!-- -->`{=html}0.05 at even $N$, close to zero, which this simple model does not reproduce; correlated curvature terms are the likely reason. Thus $Q_{\mathrm OES}=84$ keV represents an effective scale for uncorrelated fluctuations; with plausible correlations the scale lies between about 70 and 240 keV, and its microscopic interpretation depends on the correlations and on the treatment of $S_Z$. The comparison with the models does not depend on this choice when the same estimator is applied to all tables: the self-consistent contrasts exceed the data's in every case.

#### Measurement noise and uncertainty cuts.

The propagated measurement variance is 932 keV$^2$ at even and 1694 keV$^2$ at odd $N$ on average, small against $\sigma_E^2$ and $\sigma_O^2$. Subtracting it leaves $\sigma_O/\sigma_E=1.32$ and $Q_{\mathrm OES}=81$ keV. Restricting the pairs to those in which every mass is known to 100, 50, 20, 10 or 5 keV gives $\sigma_O/\sigma_E=1.35$, 1.36, 1.30, 1.28 and 1.14 (Fig. 7d); the last, with 366 pairs, has the interval \[0.79, 1.70\] and is compatible with all the others.

#### Two tests of its origin.

The asymmetry does not depend robustly on the parity of $Z$. Standard deviations give $1.05$ for even-$Z$ chains and $1.68$ for odd-$Z$ chains, but this split is carried by a few large increments; the robust spread gives $1.37$ and $1.24$, and a 95% trimmed spread $1.41$ and $1.45$. For odd $N$, the spread of increments for which the NUBASE2026 \[19\] ground-state $J^\pi$ changes between $N-2$ and $N$ was compared with that for unchanged assignments. Both intervals for the ratio include unity. The estimates are 1.22 \[0.92, 1.65\] ($p=0.09$) in even-$Z$ chains and 1.07 \[0.72, 1.68\] ($p=0.44$) in odd-$Z$ chains.

![image](figures/figE6_parity.png){width="5.8in"}

**Figure 7.** Parity-resolved OES increments away from shell closures. (a) Horizontal ($\sigma_E$) and vertical ($\sigma_O$) axes give the even- and odd-$N$ standard deviations in keV. Adjacent pairs of $R^{\mathrm{OES}}$ are used, with 95% chain-bootstrap intervals; dashed lines are constant $Q_{\mathrm OES}$ in keV. (b) The signed contrast (keV) $Q_{\mathrm OES}$ of Eq. (29) with 95% intervals; negative values mean $\sigma_O<\sigma_E$. (c) Fluctuation scale (keV, logarithmic axis) $s_q$ implied by each contrast as a function of the correlation $\rho_1$ of odd-$N$ neighbours separated by two neutrons [Eq. (32), AR(1)], with the moment estimates (open symbols). (d) $\sigma_O/\sigma_E$ for pairs whose largest standard uncertainty among the six input masses is at or below the indicated limit (keV). Numbers give pair counts. In (c) only positive contrasts give real scales. Error bars on open symbols refer to AME2026 \[18\]. Intervals in (d) are 95% chain-bootstrap intervals. Model predictions from Refs. \[62, 63, 64, 65\].

**Table VIII.** Spreads of $R^{\mathrm{OES}}$ at even ($E$) and odd ($O$) $N$ in 1525 adjacent pairs away from shell closures, the covariance of $E$ and $O$, the Pearson correlation of $K$ and $\bar{A}$ computed directly and reconstructed (calc.) from Eq. (28), the Spearman correlation, and the signed contrast of Eq. (29). Masses from AME2026 \[18\]. Model predictions from Refs. \[62, 63, 64, 65\].

  ----------- ------------ ------------ ------------------------- --------------------------- --------------------------- -------------------------- ------------------------- ----------------------------------------------------------------------------
  Table         $\sigma_E$   $\sigma_O$       $\mathrm{Cov}(E,O)$         $\rho_P(K,\bar{A})$     $\rho_P^{\mathrm calc}$        $\rho_S(K,\bar{A})$         $D_{\mathrm OES}$                                                    $Q_{\mathrm OES}$ \[95%\]
                       keV          keV             $10^3$keV$^2$                                                                                                $10^3$keV$^2$                                                                          keV
  AME2026              118          157                       5.5   $-$`<!-- -->`{=html}0.285   $-$`<!-- -->`{=html}0.285   $-$`<!-- -->`{=html}0.32                       7.0                                                               84 \[45, 113\]
  WS4                  146          106   $-$`<!-- -->`{=html}0.9                       0.308                       0.308                       0.44   $-$`<!-- -->`{=html}6.7   $-$`<!-- -->`{=html}82 \[$-$`<!-- -->`{=html}113, $-$`<!-- -->`{=html}36\]
  HFB-27               178          250                      20.3   $-$`<!-- -->`{=html}0.361   $-$`<!-- -->`{=html}0.361   $-$`<!-- -->`{=html}0.36                      20.5                                                             143 \[127, 160\]
  FRDM-2012            151          136                       2.1                       0.102                       0.102                       0.02   $-$`<!-- -->`{=html}2.8                        $-$`<!-- -->`{=html}53 \[$-$`<!-- -->`{=html}86, 32\]
  BSkG4                118          196                      10.8   $-$`<!-- -->`{=html}0.512   $-$`<!-- -->`{=html}0.512   $-$`<!-- -->`{=html}0.44                      16.2                                                             127 \[108, 148\]
  ----------- ------------ ------------ ------------------------- --------------------------- --------------------------- -------------------------- ------------------------- ----------------------------------------------------------------------------

**Table IX.** Fluctuation scale $s_q$ implied by the AME2026 \[18\] contrast for an AR(1) correlation $\rho_1$ of neighbouring odd nuclei, without and with subtraction of the measurement variance. Model predictions from Refs. \[62, 63, 64, 65\].

  $\rho_1$            $-$`<!-- -->`{=html}0.3   0.0   0.3   0.5   0.7
  ----------------- ------------------------- ----- ----- ----- -----
  $s_q$ (keV)                              70    84   106   130   175
  noise-corrected                          68    81   102   125   168

# Odd-proton suppression and proton--neutron correlations

$C_\Delta$ is a mixed difference of the mass surface \[Eq. (19)\]. With the unit-step empirical interaction of the last proton and neutron, $V_{1p1n}(Z,N)=-[\mathrm{ME}(Z,N)-\mathrm{ME}(Z,N{-}1)-\mathrm{ME}(Z{-}1,N)+\mathrm{ME}(Z{-}1,N{-}1)]$, it is $$C_{\Delta,n}(Z,N)=\tfrac{(-1)^N}{4}\,\nabla^+_Z\nabla^+_N V_{1p1n}(Z,N),$$ the mixed difference of the quantity whose odd--even staggering was studied by Cheng *et al.* \[58\]. An odd proton can shift the neutron OES through the additional binding of odd--odd nuclei, an effect included in global fits \[47, 43\]. The following analysis quantifies this reduction across the chart and tests possible origins.

#### The sign.

$C_{\Delta,n}$ is negative in 99.6% of the 1006 clean odd-$Z$ values (mean $-$`<!-- -->`{=html}308 keV). Table X lists the 4 exceptions. $^{15}$F lies beyond the proton drip line. $^{182,183,184}$Tl lie at the neutron mid-shell below $Z=82$, the region of shape coexistence of Sec. VI; their stencils contain low-lying isomers, and for $^{184}$Tl NUBASE2026 places a $(7^+)$ state $50\pm30$ keV *below* the adopted $2^-$ ground state, so the ground-state assignment enters directly. BSkG4 gives positive values for all three Tl isotopes and HFB-27 values near zero for two of them, while WS4 and FRDM-2012 give $-200$ to $-290$ keV.

#### The association with $\delta V_{pn}$.

Because the sign of $C_{\Delta,n}$ follows the parity of $Z$, its pooled rank correlation with $\delta V_{pn}$ nearly cancels, $\rho=0.006$ over 1857 common positions. Within each parity class it is strong (Fig. 8a, Table XI): $\rho=0.70$ and $0.68$ for even $Z$, and $-$`<!-- -->`{=html}0.68 and $-$`<!-- -->`{=html}0.68 for odd $Z$. With the parity-aligned sign $(-1)^ZC_{\Delta,n}$, $\rho=0.69$; the partial correlation is 0.29 given $A$ and 0.37 given $A$ and $I$.

#### Null surfaces.

Table XII and Fig. 8b apply both filters to synthetic surfaces at the same positions. White noise of 100 keV gives no association ($|\rho|\le0.04$), so overlapping kernels do not create it. The liquid drop, the standard pairing term, a schematic shell term and a Wigner term give negative $C_{\Delta,n}$ at odd $Z$ in only about half of the cases. Among the individual terms tested, only extra odd--odd binding makes $C_{\Delta,n}$ negative everywhere at odd $Z$ (100%), because it lowers the neutron OES of odd-$Z$ chains and leaves the even-$Z$ neighbours unchanged. The sum of the five terms reproduces both the sign and a rank correlation close to one within each class: two smooth functions of $A$ and $I$ are almost perfectly rank-correlated, and a partial correlation that removes only linear trends of the ranks leaves 0.72. The association within parity classes is therefore not, by itself, evidence of a local microscopic connection beyond the smooth scaling of the odd--odd binding and of $\delta V_{pn}$ with mass. What the data establish is the sign: the neutron OES is reduced in odd-$Z$ nuclei almost everywhere, as an odd--odd binding term predicts, and by Eq. (33) this reduction is a mixed difference of the unit-step proton--neutron interaction.

![image](figures/figF6_pn.png){width="5.8in"}

**Figure 8.** (a) $C_{\Delta,n}$ versus $\delta V_{pn}$ at 1857\ common clean positions, by parity of $Z$ (colour) and $N$ (marker), with the Spearman correlation of each class; both axes are in keV, with a logarithmic horizontal scale and a linear vertical scale. All points appear at their calculated values. (b) Fraction of negative $C_{\Delta,n}$ at odd $Z$, Spearman correlation of $(-1)^Z C_{\Delta,n}$ with $\delta V_{pn}$ and partial rank correlation controlling for $A=N+Z$ and $I=(N-Z)/A$, for the data and for synthetic surfaces evaluated at the same positions. Blue and orange denote even and odd $Z$, circles and squares even and odd $N$. Points show central values. Masses from AME2026 \[18\].

**Table X.** The odd-$Z$ values with $C_{\Delta,n}>0$ (keV): value and diagonal uncertainty, correlation-independent upper bound, $N-Z$, ground-state $J^\pi$, states below 300 keV of the nuclides in the stencil (excitation energy in keV, NUBASE2026 \[19\]), and the model values. Masses from AME2026 \[18\]. Model predictions from Refs. \[62, 63, 64, 65\].

  Nucleus        $C_{\Delta,n}$   $\sigma_{\max}$                   $N-Z$ $J^\pi$     states below 300 keV in the stencil                                                                                                    WS4                    HFB-27                 FRDM-2012   BSkG4
  ------------ ---------------- ----------------- ----------------------- ----------- ---------------------------------------------------------------------------------------------------------------- ------------------------- ------------------------- ------------------------- -------
  $^{15}$F               93(31)                63   $-$`<!-- -->`{=html}3 1/2$^{+}$   none                                                                                                                                    --                        --                        --      --
  $^{182}$Tl             71(18)                49                      20 (4$^{-}$)   $^{181}$Hg 210; $^{182}$Tl 50; $^{183}$Pb 89                                                                       $-$`<!-- -->`{=html}251    $-$`<!-- -->`{=html}12   $-$`<!-- -->`{=html}285      74
  $^{183}$Tl             70(16)                45                      21 1/2$^{+}$   $^{181}$Hg 210; $^{183}$Hg 201; $^{182}$Tl 50; $^{184}$Tl $-$`<!-- -->`{=html}50; $^{183}$Pb 89; $^{185}$Pb 70     $-$`<!-- -->`{=html}199                         4   $-$`<!-- -->`{=html}288      57
  $^{184}$Tl             48(18)                47                      22 2$^{-}$     $^{183}$Hg 201; $^{184}$Tl $-$`<!-- -->`{=html}50; $^{185}$Pb 70                                                   $-$`<!-- -->`{=html}206   $-$`<!-- -->`{=html}118   $-$`<!-- -->`{=html}230      23

**Table XI.** Spearman correlation of $C_{\Delta,n}$ and $\delta V_{pn}$ by parity class. Masses from AME2026 \[18\].

  Class                              $n$   $\rho_S(C_{\Delta,n},\delta V_{pn})$         partial, given $A$ 
  ------------------------------- ------ -------------------------------------- -------------------------- --
  even $Z$, even $N$                 462                                  +0.70                      +0.33 
  even $Z$, odd $N$                  469                                  +0.68                      +0.22 
  odd $Z$, even $N$                  465               $-$`<!-- -->`{=html}0.68   $-$`<!-- -->`{=html}0.22 
  odd $Z$, odd $N$                   461               $-$`<!-- -->`{=html}0.68   $-$`<!-- -->`{=html}0.37 
  pooled                            1857                                 +0.006                         -- 
  pooled, $(-1)^Z C_{\Delta,n}$     1857                                  +0.69                      +0.29 

**Table XII.** $C_{\Delta,n}$ on the data and on synthetic surfaces at the same positions: percentage of negative values at odd $Z$, their mean, the parity-aligned rank correlation with $\delta V_{pn}$ and the partial correlation given $A$ and $I$. Masses from AME2026 \[18\].

  Surface                           neg. at odd $Z$ (%)                mean (keV)             $\rho$ aligned             $\rho\,|\,A,I$
  ------------------------------- --------------------- ------------------------- -------------------------- --------------------------
  AME2026 data                                     99.6   $-$`<!-- -->`{=html}308                       0.69                       0.37
  white noise, 100 keV                             50.1                         0                       0.00                       0.00
  liquid drop                                      51.1                         0                       0.00                       0.00
  pairing, $\pm12/\sqrt{A}$ MeV                    51.1                         0   $-$`<!-- -->`{=html}1.00   $-$`<!-- -->`{=html}1.00
  shell (Myers--Swiatecki)                         54.9                         0   $-$`<!-- -->`{=html}0.02   $-$`<!-- -->`{=html}0.02
  Wigner, $47|N-Z|/A$ MeV                          50.3    $-$`<!-- -->`{=html}34                       0.15                       0.30
  odd--odd binding, $20/A$ MeV                    100.0   $-$`<!-- -->`{=html}214                       0.08   $-$`<!-- -->`{=html}0.78
  sum of the five terms                           100.0   $-$`<!-- -->`{=html}248                       1.00                       0.72

# Local structure next to $^{132}$Sn and $^{208}$Pb

Figure 9 follows $C_{\Delta,n}$ for the odd-$Z$ neighbours of $^{56}$Ni, $^{132}$Sn and $^{208}$Pb, with the models and their residuals. One neutron beyond $^{132}$Sn and $^{208}$Pb the contrast of Sb and Bi reaches about $-400$ keV and then recovers. The reduction of the neutron OES beyond $^{132}$Sn and its dependence on $Z$ were observed in JYFLTRAP masses \[44\]. TITAN measured mass excesses of $-60037(20)$ and $-54379(68)$ keV for $^{137}$Sb and $^{138}$Sb, respectively (Table I of Ref. \[90\]). For both nuclei, the AME2026 values enter the filters once. The TITAN results are not added as independent inputs. The mass table alone does not establish which TITAN inputs entered the evaluation. For $C$ in Sb at $N=85$, $^{136}$Sn contributes $(29.156/4)^2/(10.614)^2=47\%$ of the diagonal variance. At $N=86$, $^{138}$Sb contributes $(67.068/2)^2/(37.383)^2=80\%$. Both inputs were extrapolated in AME2020. Next to $^{56}$Ni the contrast of Cu is deepest at $N=29$, where $^{58}$Cu has $N=Z$, and that of Co at $N=27$ ($^{54}$Co, also $N=Z$): the Wigner energy enters, and these values should not be compared directly with Sb and Bi.

The distinction between the local minimum and its magnitude is most apparent in Fig. 9. At $N=83$ in Sb, HFB-27 predicts $+440.0$ keV compared with $-396.8\pm3.8$ keV from AME2026. At $N=127$ in Bi, the same model reproduces the sign but predicts a deeper minimum ($-1015.0$ keV compared with $-415.1\pm1.0$ keV). The quoted uncertainties use diagonal mass variances.

#### Configurations.

The evaluated ground-state spins and parities \[19\] constrain a shell-model interpretation. The ground states of $^{133}$Sn ($7/2^-$) and $^{133}$Sb ($7/2^+$) are consistent with the $\nu f_{7/2}$ and $\pi g_{7/2}$ single-particle states, and those of $^{209}$Pb ($9/2^+$) and $^{209}$Bi ($9/2^-$) with the $\nu g_{9/2}$ and $\pi h_{9/2}$ states; the odd--odd ground states of $^{134}$Sb (tentative $0^-$) and $^{210}$Bi ($1^-$) are consistent with members of the $\pi g_{7/2}\nu f_{7/2}$ and $\pi h_{9/2}\nu g_{9/2}$ multiplets. The deep minimum at $N=N_c+1$ coincides with these first odd--odd nuclei beyond the cores, in which a single proton--neutron pair outside the core contributes its interaction energy; $-C_{\Delta,n}$ measures the corresponding reduction of the neutron OES. That the contrast recovers as neutrons are added is consistent with this pair energy being diluted as pairing correlations among the added neutrons develop; a quantitative account needs shell-model calculations.

#### Sensitivity to mass correlations.

Complete AMDC covariance submatrices are available for 10 of the 60 AME2026 contrasts in Fig. 9. The same two uncertainty measures are shown for all chains to permit comparison. For $^{134}$Sb, $C_{\Delta,n}=-396.77$ keV, with a diagonal standard uncertainty of 3.85 keV and an upper bound of 9.29 keV. The bound follows from $|\mathrm{Cov}(m_i,m_j)|\leq\sigma_i\sigma_j$. It tests sensitivity to unknown correlations without changing the central value.

#### Recovery beyond the closure.

The increment $C$ measures the change in $C_{\Delta,n}$ over two neutrons (Table XIII). Its uncertainty follows from the combined mass weights after cancellation of shared terms. For Bi at $N=130$, $C=136\pm6$ keV with diagonal propagation and $C/\sigma_{\max}=13.5$. For Sb at $N=85$ and 86, the corresponding increments are $53\pm11$ and $115\pm37$ keV. Their ratios to the diagonal uncertainties are 5.0 and 3.1, whereas the conservative ratios $C/\sigma_{\max}$ are 2.0 and 1.7. Thus the evidence for recovery in Sb is more sensitive to the unknown correlations than in Bi.

#### The models.

WS4, the best model globally (Sec. X), underestimates the recovery after both cores: its values of $C$ lie 47--145 keV below the data for all six nuclei, so it gives almost no recovery. HFB-27 predicts the wrong sign for Sb and values about five times too large for $^{212,213}$Bi. FRDM-2012 and BSkG4 are within 30--90 keV of the data for Sb, but their residuals for Bi reach $-137$ keV (FRDM-2012, $^{212}$Bi) and $-152$ keV (BSkG4, $^{215}$Bi). The local filters thus expose failures that the global ranking hides.

![image](figures/figG6_odd_proton.png){width="5.8in"}

**Figure 9.** The neutron OES contrast $C_{\Delta,n}$ around $^{56}$Ni, $^{132}$Sn and $^{208}$Pb. The integer offset $N-N_c$ vanishes at the dotted line. From left to right $(Z_c,N_c)=(28,28),(50,82),(82,126)$. All ordinates are in keV. Top panels show AME2026 \[18\] values for $Z_c-1$ (open squares) and $Z_c+1$ (filled circles), where $Z_c$ is the core proton number. Bars show standard uncertainties propagated with zero off-diagonal covariances. Middle panels compare the $Z_c+1$ chain with all four models. Bottom panels show model minus AME2026. The shaded half-width $\sigma_{\max}=\sum_i |w_i|\sigma_i$ bounds the propagated standard uncertainty for any admissible mass correlations. Bands are centred on the AME2026 values in the upper two rows and on zero in the residual panels. They carry no assigned confidence level. Vertical scales vary by panel. Thin connecting lines guide the eye. Positive model residuals indicate overestimation of the signed contrast. Model predictions from Refs. \[62, 63, 64, 65\]. The chain pairs are Co and Cu, In and Sb, and Tl and Bi, respectively.

**Table XIII.** Same-parity change $C$ (keV) of the odd-proton contrast after $^{132}$Sn and $^{208}$Pb, with the diagonal uncertainty $\sigma$, the correlation-independent upper bound $\sigma_{\max}$, and the model residuals. Masses from AME2026 \[18\]. Model predictions from Refs. \[62, 63, 64, 65\].

  ------------ ----- ---------- ----------------- ------------ ------------------- ------------------------- ------------------------- ------------------------- -------------------------
                                                                                           model $-$ AME2026                                                     
  Nucleus        $C$   $\sigma$   $\sigma_{\max}$   $C/\sigma$   $C/\sigma_{\max}$                       WS4                    HFB-27                 FRDM-2012                     BSkG4
  $^{136}$Sb      53         11                26          5.0                 2.0    $-$`<!-- -->`{=html}57   $-$`<!-- -->`{=html}571                        65                        90
  $^{137}$Sb     115         37                67          3.1                 1.7   $-$`<!-- -->`{=html}107   $-$`<!-- -->`{=html}488    $-$`<!-- -->`{=html}30    $-$`<!-- -->`{=html}41
  $^{212}$Bi     125          2                 4         72.6                31.2   $-$`<!-- -->`{=html}123                       604   $-$`<!-- -->`{=html}137    $-$`<!-- -->`{=html}58
  $^{213}$Bi     136          6                10         22.9                13.5   $-$`<!-- -->`{=html}143                       476    $-$`<!-- -->`{=html}84    $-$`<!-- -->`{=html}11
  $^{214}$Bi     155         12                21         12.9                 7.5   $-$`<!-- -->`{=html}145    $-$`<!-- -->`{=html}87    $-$`<!-- -->`{=html}23    $-$`<!-- -->`{=html}83
  $^{215}$Bi     104         15                29          6.7                 3.6    $-$`<!-- -->`{=html}47   $-$`<!-- -->`{=html}127                        29   $-$`<!-- -->`{=html}152
  ------------ ----- ---------- ----------------- ------------ ------------------- ------------------------- ------------------------- ------------------------- -------------------------

# Global and regional model performance

#### Global model performance.

Figure 2c and Table XIV compare the four models on every filter, on all clean values that every model covers. The score relative to zero is high for the established indicators ($S_0=0.90$--$0.98$), but this reflects their large mean (for example $1065$ keV for $\Delta^{(3)}$). With the sample mean as reference, $S_\mu(\Delta^{(3)})=0.78$ for WS4, $0.68$ for FRDM-2012, $0.47$ for BSkG4 and $0.35$ for HFB-27. For $R^{\mathrm{OES}}$, the two reference predictions nearly coincide. WS4 gives $S_\mu=0.59$ (95% interval $[0.51,0.65]$) and $S_0=0.60$ ($[0.52,0.66]$). HFB-27 gives $S_\mu=-0.32$ ($[-0.64,-0.10]$), corresponding to a mean squared error 32% larger than that obtained by predicting the sample mean. WS4 has the highest $S_\mu$ on 10 of 10 filters and HFB-27 the lowest on 9; only for $C_\Delta$ do HFB-27 and BSkG4 swap. On the 1676 positions where all ten filters exist, WS4 is again best on every filter.

#### Statistical significance of model differences.

Resampled pairwise on the same chains, the difference $\Delta S_\mu=S_\mu^{\mathrm WS4}-S_\mu^{m}$ has a positive lower bound in each of the 30 marginal 95% intervals (Table XV); the smallest lower bound, 0.03, is against FRDM-2012. The ten filters share masses and are algebraically related, so these 30 comparisons are dependent and the intervals are not simultaneous; they show the same ranking under different weightings of the mass surface.

#### Regional model performance.

Table XVI splits five filters into mass regions. WS4 is not best everywhere: in 8 of 25 cells another model is better, FRDM-2012 for $\Delta^{(3)}$ above $A=150$ and BSkG4 for $R^{\mathrm{OES}}$ at $A=100$--150. For $R^{\mathrm{OES}}$ at $A=150$--200, the largest $S_\mu$ is $-0.01$. All four models have a larger mean squared error than the regional mean prediction.

#### Coverage across evaluations.

Among masses covered by all four models, 203 were absent or extrapolated in NUBASE2016 and 145 in NUBASE2020. Both samples have non-extrapolated AME2026 values. This criterion does not determine the original measurement date or rule out overlap with model calibration. WS4 and HFB-27 used the 2353-mass calibration sample associated with AME2012 \[62, 63\]. FRDM-2012 was adjusted to AME2003 \[64\]. BSkG4 follows the BSkG3 fitting protocol and reports residuals for 2457 AME2020 masses \[65\]. The earlier coverage subset can therefore overlap the BSkG4 calibration. This comparison tests masses. A filter test would require checking every contributing mass. On these sets the rms errors are WS4 439, BSkG4 673, HFB-27 715 and FRDM-2012 750 keV, and WS4 498, BSkG4 616, HFB-27 720 and FRDM-2012 741 keV (Table XVII). WS4 has the smallest mass rms on both subsets, although its error grows by a factor 1.4--1.6; BSkG4, last on all measured masses, is second on the new ones.

**Table XIV.** Model performance on nuclei covered by all four models. For each filter, $n$ gives the number of eligible AME2026 \[18\] values and SD their standard deviation (keV). Each model is characterized by its score $S_\mu$ relative to the sample mean and its rms error (keV). Model predictions from Refs. \[62, 63, 64, 65\].

  -------------------- ------ ------ --------- ------ -------------------------- ------ ----------- ------ -------------------------- ------
  Filter                  $n$     SD       WS4                            HFB-27          FRDM-2012                             BSkG4 
                                       $S_\mu$   RMSE                    $S_\mu$   RMSE     $S_\mu$   RMSE                    $S_\mu$   RMSE
  $\Delta^{(3)}$         2340    463      0.78    218                       0.35    374        0.68    260                       0.47    336
  $\Delta^{(4)}$         2230    385      0.72    205                       0.20    345        0.61    241                       0.31    320
  $\Delta^{(5)}$         2125    370      0.72    197                       0.23    324        0.62    229                       0.30    310
  $\delta_{2n}$          2154   1433      0.93    387                       0.81    620        0.84    567                       0.84    575
  $\delta V_{pn}$        2048    335      0.96     69                       0.89    111        0.91    103                       0.90    107
  $R^{\mathrm{OES}}$     2135    318      0.59    203   $-$`<!-- -->`{=html}0.32    366        0.38    249                       0.12    298
  $K$                    2024    445      0.73    233                       0.23    390        0.54    303                       0.40    343
  $\bar{A}$              2024    230      0.48    166   $-$`<!-- -->`{=html}0.75    304        0.27    197   $-$`<!-- -->`{=html}0.10    241
  $G_{\mathrm{OES}}$     1832    377      0.57    248   $-$`<!-- -->`{=html}0.32    433        0.35    303                       0.07    364
  $C_\Delta$             1952    381      0.80    169                       0.21    340        0.69    214                       0.11    360
  -------------------- ------ ------ --------- ------ -------------------------- ------ ----------- ------ -------------------------- ------

**Table XV.** Paired differences $\Delta S_\mu=S_\mu^{\mathrm WS4}-S_\mu^{m}$ with 95% chain-bootstrap intervals. Masses from AME2026 \[18\]. Model predictions from Refs. \[62, 63, 64, 65\].

  Filter                      WS4 $-$ HFB-27     WS4 $-$ FRDM-2012         WS4 $-$ BSkG4
  -------------------- --------------------- --------------------- ---------------------
  $\Delta^{(3)}$         0.43 \[0.35, 0.52\]   0.10 \[0.06, 0.14\]   0.31 \[0.20, 0.45\]
  $\Delta^{(4)}$         0.52 \[0.42, 0.65\]   0.11 \[0.06, 0.17\]   0.41 \[0.26, 0.63\]
  $\Delta^{(5)}$         0.49 \[0.38, 0.61\]   0.10 \[0.05, 0.16\]   0.42 \[0.24, 0.65\]
  $\delta_{2n}$          0.11 \[0.09, 0.15\]   0.08 \[0.06, 0.11\]   0.09 \[0.06, 0.12\]
  $\delta V_{pn}$        0.07 \[0.05, 0.08\]   0.05 \[0.03, 0.07\]   0.06 \[0.04, 0.08\]
  $R^{\mathrm{OES}}$     0.91 \[0.69, 1.21\]   0.21 \[0.14, 0.28\]   0.47 \[0.26, 0.79\]
  $K$                    0.49 \[0.37, 0.67\]   0.19 \[0.13, 0.24\]   0.32 \[0.18, 0.52\]
  $\bar{A}$              1.22 \[0.89, 1.67\]   0.21 \[0.12, 0.32\]   0.58 \[0.32, 0.94\]
  $G_{\mathrm OES}$      0.89 \[0.63, 1.23\]   0.21 \[0.13, 0.30\]   0.50 \[0.25, 0.84\]
  $C_\Delta$             0.60 \[0.47, 0.75\]   0.12 \[0.06, 0.17\]   0.70 \[0.62, 0.81\]

**Table XVI.** Model scores $S_\mu$ relative to the mean of each filter in each mass region. Boldface marks the highest score in each row. Masses from AME2026 \[18\]. Model predictions from Refs. \[62, 63, 64, 65\].

  Filter               $A$          $n$                            WS4                     HFB-27                  FRDM-2012                      BSkG4
  -------------------- ---------- ----- ------------------------------ -------------------------- -------------------------- --------------------------
  $\Delta^{(3)}$       0--60        314                       **0.81**                       0.23                       0.57                       0.34
  $\Delta^{(3)}$       60--100      408                       **0.70**                       0.25                       0.67                       0.17
  $\Delta^{(3)}$       100--150     604                       **0.63**                       0.05                       0.57                       0.35
  $\Delta^{(3)}$       150--200     594                           0.47                       0.00                   **0.49**                       0.45
  $\Delta^{(3)}$       200--        420                           0.53   $-$`<!-- -->`{=html}0.65                   **0.55**                       0.14
  $\delta_{2n}$        0--60        277                       **0.91**                       0.68                       0.74                       0.69
  $\delta_{2n}$        60--100      377                       **0.87**                       0.76                       0.67                       0.80
  $\delta_{2n}$        100--150     566                           0.87                       0.70                       0.78                   **0.89**
  $\delta_{2n}$        150--200     558                       **0.57**                       0.06                       0.48                       0.40
  $\delta_{2n}$        200--        376                           0.83                       0.70                   **0.86**                       0.56
  $\delta V_{pn}$      0--60        250                       **0.91**                       0.78                       0.80                       0.73
  $\delta V_{pn}$      60--100      356                       **0.85**                       0.63                       0.62                       0.75
  $\delta V_{pn}$      100--150     536                       **0.54**   $-$`<!-- -->`{=html}0.12                       0.02                       0.44
  $\delta V_{pn}$      150--200     544                           0.54                       0.06                       0.48                   **0.59**
  $\delta V_{pn}$      200--        362                       **0.69**   $-$`<!-- -->`{=html}0.45                       0.30                       0.35
  $R^{\mathrm{OES}}$   0--60        269                       **0.61**   $-$`<!-- -->`{=html}0.57                       0.31   $-$`<!-- -->`{=html}0.18
  $R^{\mathrm{OES}}$   60--100      372                       **0.56**                       0.11                       0.40                       0.28
  $R^{\mathrm{OES}}$   100--150     561                           0.70                       0.00                       0.56                   **0.75**
  $R^{\mathrm{OES}}$   150--200     552   **$-$`<!-- -->`{=html}0.01**   $-$`<!-- -->`{=html}1.90   $-$`<!-- -->`{=html}0.17   $-$`<!-- -->`{=html}0.48
  $R^{\mathrm{OES}}$   200--        381                       **0.52**   $-$`<!-- -->`{=html}0.35                       0.51   $-$`<!-- -->`{=html}0.15
  $C_\Delta$           0--60        261                       **0.84**                       0.36                       0.58                       0.19
  $C_\Delta$           60--100      358                           0.72                       0.22                   **0.74**                       0.08
  $C_\Delta$           100--150     531                       **0.88**                       0.11                       0.85                       0.08
  $C_\Delta$           150--200     504                       **0.81**   $-$`<!-- -->`{=html}0.09                       0.77   $-$`<!-- -->`{=html}0.05
  $C_\Delta$           200--        298                           0.72   $-$`<!-- -->`{=html}0.76                   **0.74**   $-$`<!-- -->`{=html}0.17

**Table XVII.** Mass rms (keV) on all measured masses that every table covers and on masses newly covered relative to NUBASE2016 and NUBASE2020 \[86, 16\]. Masses from AME2026 \[18\]. Model predictions from Refs. \[62, 63, 64, 65\].

  Masses              $n$   WS4   HFB-27   FRDM-2012   BSkG4
  ---------------- ------ ----- -------- ----------- -------
  all measured       2591   307      532         613     632
  new since 2016      203   439      715         750     673
  new since 2020      145   498      720         741     616

# AME2026 updates and priorities for precision measurements

## Sensitivity to recent precision measurements

Storage-ring measurements of Pt and Au \[30\] and the JYFLTRAP and TITAN campaigns involving Ba \[91, 92\] probe different parts of the mass surface. For a replacement vector $\delta\mathbf m$, the exact change is $\delta\mathbf F=W\delta\mathbf m$, where each row of $W$ contains the combined mass weights. Figure 10 compares each campaign with AME2026. The five GSI inputs are the neutral-atom mass excesses and combined fit and systematic uncertainties in Supplementary Table 3 of Ref. \[30\]. The six JYFLTRAP masses and seven TITAN cross-checks come from Table I of each study \[91, 92\]. Each substitution retains the other AME2026 entries. For a change in a filter, unchanged inputs cancel. The reference variance is $$u^2_{\mathrm ref}(\delta F)=\sum_{i\in S}w_i^2(u_{i,\mathrm new}^2+u_{i,\mathrm AME}^2).$$ Here $S$ indexes the replaced masses, and $u_{i,\mathrm new}$ and $u_{i,\mathrm AME}$ are the standard uncertainties of the new measurement and AME2026 value, respectively. This diagonal approximation neglects correlations within and between data sets. For all seven TITAN points the absolute mass difference is below 0.50 times the quadrature uncertainty. Agreement alone does not establish inclusion in the evaluation.

For even $N$, the one-neutron shell gap is $\Delta_{1n}(N)\equiv S_n(N)-S_n(N+1)=2\Delta^{(3)}_n(N)$. At $N=126$ in $^{205}$Au, the GSI substitutions raise $\Delta_{1n}$ from 3047(29) to 3127(29) keV and $R^{\mathrm{OES}}_n$ from 879(15) to 909(15) keV. Both use only non-extrapolated inputs. The $^{204}$Au coefficient is unity in the first quantity and zero in the second. The two-neutron shell gap also requires the extrapolated $^{207}$Au mass.

The $^{204}$Pt ground-state mass excess in AME2026 is $-18139.544\pm9.688$ keV. The evaluation \[17, 18\] incorporates an updated measurement communicated to the evaluators. The July preprint \[30\] gives $-18023.27\pm6.92$ keV. Substitution lowers $S_{2n}$ from 11590(27) to 11474(26) keV. The preprint value minus the evaluated mass excess is $+116.27$ keV, with a combined standard uncertainty of 11.91 keV if the inputs are independent. The cross-covariance is unknown, so this comparison tests sensitivity to the input choice. The preliminary extrapolations for $^{205,206}$Pt and $^{207}$Au exceed the AME2026 estimates by 180, 150 and 250 keV, respectively. These differences between extrapolations are unrelated to the five direct substitutions.

In Ba, replacing the $^{146\text{--}151}$Ba masses with JYFLTRAP results changes $K$ at $x=N+1/2=90.5$ from $-192(8)$ to $-170(8)$ keV. WS4 and HFB-27 reproduce the negative sign near the onset of deformation. FRDM-2012 and BSkG4 give positive values. After substitution, $K$ changes sign between $x=91.5$ and $x=92.5$, from $-109(5)$ to $+19(4)$ keV. At $x=93.5$, all six inputs come from JYFLTRAP and $K$ increases from 15(12) to 56(8) keV. The six substitutions also raise $\Delta^{(3)}_n$ in $^{146}$Ba from 957(4) to 981(4) keV.

![image](figures/figJ7_recent.png){width="5.8in"}

**Figure 10.** (a) Measured minus AME2026 \[18\] mass excesses for Pt and Au (red, GSI, Supplemental Table 3 of Ref. \[30\]), Ba (blue, JYFLTRAP, Table I of Ref. \[91\]) and Cs and Ba (open green symbols, TITAN, Table I of Ref. \[92\]). With correlations unknown, quadrature errors are illustrative. TITAN provides a cross-check. (b) Neutron OES increments in Pt (circles) and Au (squares) before (gray) and after (orange) the GSI substitutions. Open symbols require an extrapolated mass. (c)--(f) Ba staggering $\Delta^{(3)}_n$, increment $R^{\mathrm{OES}}_n$, shell-gap half-difference $K$ and parity average $\bar{A}$ from non-extrapolated masses. Diamonds, black circles and orange squares denote AME2020 \[15\], AME2026 and AME2026 with JYFLTRAP substitutions. Upper panels show WS4, FRDM-2012 and BSkG4. Lower panels show HFB-27 on a separate keV scale \[62, 63, 64, 65\] with the same orange points at their physical abscissae. In (b)--(f) error bars give one diagonal standard uncertainty. All ordinates use keV. Abscissae are nuclide labels in (a), integer $N$ in (b)--(d) and residual midpoints $N+1/2$ in (e,f). Symbol offsets aid visibility. Guides mark 126 in (b) and 90 in (c)--(f), between 89.5 and 90.5 in (e,f).

## Evolution of the two-neutron shell gap near $N=90$

Figure 11 places the Ba measurements in the context of neighboring isotopic chains. For a common reference, all panels use AME2026 before the substitutions in Fig. 10. At $N+1/2=90.5$, $K$ is negative from Xe through Pr ($54\leq Z\leq59$) and positive from Nd through Dy ($60\leq Z\leq66$). In particular, $K$ changes from $-191.6\pm8.4$ keV in Ba to $+280.3\pm1.5$ keV in Sm. The sign of $K$ gives the direction of the change in $\delta_{2n}$, whereas its magnitude gives half the size of that change \[Eq. (17)\].

The column immediately to the right of the dashed line in Fig. 11(b) compares the gaps at $N=89$ and 90. The sign change between Pr and Nd concerns the central values. For Pr, $K=-46.9\pm22.3$ keV, so the precise location of the crossover is less certain than the contrast between Ba and Sm. In Ba, $\delta_{2n}$ decreases from $800.9\pm15.4$ to $417.7\pm6.9$ keV. The gap remains positive even though $K$ is negative.

In Sm, $\delta_{2n}$ falls from $4.8\pm2.2$ keV at $N=88$ to $-542.1\pm2.1$ keV at $N=89$ and rises to $18.4\pm2.2$ keV at $N=90$. This local minimum produces the adjacent values $K(89.5)=-273.4\pm1.5$ keV and $K(90.5)=+280.3\pm1.5$ keV. Both contain $\delta_{2n}(89)$ with opposite coefficients. They therefore describe two sides of the same minimum. The uncertainties quoted here use the diagonal approximation. Including AMDC covariance reduces the two standard uncertainties in Sm to 0.45 and 0.75 keV, respectively. Full covariance is unavailable for Ba at $x=90.5$.

Reading the two columns on either side of the dashed line together removes the odd-$N$ gap. At fixed $Z$, $$2[K(89.5)+K(90.5)]=\delta_{2n}(90)-\delta_{2n}(88).$$ The right-hand side compares two even-$N$ gaps. It is $+13.7\pm3.9$ keV in Sm, compared with $-416.5\pm18.9$ keV in Ba, $-394.3\pm7.4$ keV in Nd and $+226.2\pm7.0$ keV in Gd. Thus the positive column at 90.5 in Nd recovers only part of the preceding decrease. In Sm the gap returns close to its initial value, while in Gd it rises above it. A positive $K(90.5)$ alone cannot distinguish these three patterns. The diagonal uncertainties follow from combining the mass excesses at $N=86,88,90,92$ with coefficients $(-1,3,-3,1)$ before propagating their uncertainties. Treating the two plotted points as independent would retain a spurious contribution from the common odd-$N$ gap.

Complete AMDC covariance matrices are available for 44 of the 130 cells in Fig. 11(b). For these cells the median ratio $u_c/u_d$ is 0.903, with values from 0.078 to 1.056. Only Sm, Eu, Gd and Dy have complete coverage for both columns at 89.5 and 90.5. Cancelling the odd-$N$ masses in Eq. (35) allows the same analysis of the even-$N$ difference in Nd, Pm and Tb (Table XVIII).

In Sm, the net change of $13.7(17)$ keV with full covariance is small compared with the 560.5 keV rise from $N=89$ to 90. The off-diagonal terms contribute $-11.93$ keV$^2$ to the variance, leaving $3.03$ keV$^2$. The largest term comes from $^{150}$Sm and $^{152}$Sm. Their covariance of $0.528$ keV$^2$ enters with a factor $2(3)(-3)=-18$. The uncertainty falls from 3.87 to 1.74 keV. In Dy the reduction is less than 1%. Even the correlation between the two $K$ values changes sign, from $-0.85$ in Eu to $+0.31$ in Dy.

For incomplete chains, let $a$ be the standard uncertainty of the weighted sum of masses covered by AMDC. Combine $a$ and the remaining contributions $|w_j|u_j$ in a list of lengths $\ell$. By the triangle and reverse triangle inequalities, any positive-semidefinite completion gives $u_c$ between $\max(0,2\max\ell-\sum\ell)$ and $\sum\ell$. In Ba even the upper bound of 24.86 keV is small compared with the 416.52 keV decrease. In Xe the upper bound exceeds the magnitude of the change, so the evidence for a decrease is sensitive to the unknown correlations.

**Table XVIII.** Change $D=\delta_{2n}(90)-\delta_{2n}(88)$ and standard uncertainties in keV. The diagonal estimate $u_d$ uses tabulated mass errors. The full estimate $u_c$ uses the AMDC submatrix. Where it is incomplete, the last column bounds the standard uncertainty. Masses from AME2026 \[17, 18\].

  Chain            $D$   $u_d$   $u_c$   $u_c/u_d$  $[u_{\min},u_{\max}]$
  ------- ------------ ------- ------- ----------- -----------------------
  Xe         $-40.530$   30.19     ---         ---     $[0.00,50.58]$
  Cs        $-303.980$   37.55     ---         ---     $[28.22,44.98]$
  Ba        $-416.518$   18.88     ---         ---     $[11.26,24.86]$
  La        $-549.544$   35.68     ---         ---     $[17.33,50.66]$
  Ce        $-175.433$   45.13     ---         ---     $[42.29,47.80]$
  Pr        $-417.278$   11.87     ---         ---     $[0.00,19.62]$
  Nd        $-394.284$    7.42    6.49       0.874           ---
  Pm        $+363.682$    8.10    7.83       0.967           ---
  Sm         $+13.655$    3.87    1.74       0.450           ---
  Eu        $+766.032$    5.38    3.81       0.707           ---
  Gd        $+226.237$    7.01    6.04       0.862           ---
  Tb        $+684.913$   12.66   12.17       0.961           ---
  Dy        $+117.469$   22.95   22.74       0.991           ---

A negative $\delta_{2n}(89)$ in Sm means that $S_{2n}(91)$ exceeds $S_{2n}(89)$. Such a reversal of the usual decline can occur when the added pair gains extra binding from collective correlations. A nearly constant gain per pair would instead shift $S_{2n}$ without producing a comparable signal in $K$. The displacement of the extrema across the map thus traces changes in the binding gained per pair. In neutron-rich Ba, by contrast, $S_{2n}$ decreases monotonically, with a steeper slope from $N=93$ onward despite the predicted shape evolution \[91\]. Establishing a change of intrinsic shape requires independent evidence, for example from excitation energies and electric quadrupole transition strengths.

![image](figures/K90.png){width="5.8in"}

**Figure 11.** Local changes in the two-neutron shell gap near $N=90$ for 13 isotopic chains from Xe to Dy ($Z=54$--66). (a) For integer neutron and proton numbers $N$ and $Z$, the horizontal coordinate $x=N+1/2$ labels the midpoint of two adjacent residuals. Column height and color give $K(x)=[\delta_{2n}(N)-\delta_{2n}(N-1)]/2$ in keV. Positive $K$ indicates an increase in the gap from $N-1$ to $N$. (b) Projection onto the nuclide chart. The 130 colored cells each span one neutron interval and use six non-extrapolated AME2026 masses \[18\]. Hatching marks incomplete sets. The outlined rows correspond to (c) Ba and (d) Sm. All panels share a linear color scale. Dashed lines at $x=90$ separate the cells centered at 89.5 and 90.5. Error bars show one standard uncertainty from diagonal mass variances and may be smaller than the symbols.

## Changes between evaluations

#### The screen.

The 1632 filter values use masses tabulated in both evaluations. Each requires at least one extrapolated mass in AME2020 \[15\] and only non-extrapolated masses in AME2026 \[18\] (Fig. 12a). 47 of them (2.88%) have $|z_{\mathrm sys}|>2$, fewer than the 4.55% expected for a standard normal distribution. The sample standard deviation of $z_{\mathrm sys}$ is 0.81. Positive cross-edition covariance would reduce the variance of the difference and could contribute to this narrowing. At the higher threshold, 9 values (0.55%) have $|z_{\mathrm sys}|>3$, against 0.27% expected. One revised mass changes several filter values, so each value is traced to its dominant input (Table XIX, Fig. 12b). The 9 values beyond $|z_{\mathrm sys}|=3$ come from 4 revisions: new non-extrapolated values for $^{30}$Ar and the ground state of $^{243}$Np, which AME2020 had estimated from systematics, and the revised masses of $^{67}$Fe and $^{145}$Tb. For $^{67}$Fe, AME2026 excludes the $^{67}$Fe--$^{84}$Kr frequency-ratio input (flag B, Table I of Ref. \[17\]). Both evaluations retain the tentative $1/2^-$ ground-state assignment. For $^{145}$Tb the evaluated excitation energy of the $(3/2^+)$ isomer also changed \[16, 19\]. The 47 values beyond $|z_{\mathrm sys}|=2$ are dominated by 12 input masses. Shared inputs and unavailable cross-edition covariances preclude a definitive calibration test.

#### Candidates.

Only $\bar{A}_p$ in $^{68}$Co and $C_\Delta$ in $^{80}$Y satisfy the follow-up criteria (Table XX, Fig. 12c). In both cases the AME2026 value lies between the AME2020 estimate and all four model predictions. For $C_n$ in $^{68}$As, the deviations from AME2020 and all four models have the same sign, but $z_{\mathrm sys}=1.996$ falls below the threshold. Both $^{68}$As and $^{80}$Y have $N-Z=2$. For $^{68}$As this does not establish an isoscalar pairing contribution: a Wigner-like term $w|N-Z|$ alone gives $C_n=\pm w$ at $N-Z=2$, because the kernel of $C$ then reaches $N=Z$. The $C_\Delta$ kernel of $^{80}$Y does not respond to such a term. With 1632 values tested, the list is exploratory: a set of priorities for measurements and calculations, not evidence of new physics.

#### Required precision.

For a 50 keV drop in $S_{2n}$, the limits are 10.2 keV for $\delta_{2n}$ and 4.0 keV for $R^{\mathrm{OES}}$. A single-mass displacement of 20 or 100 keV scales the corresponding single-mass row by 0.4 or 2. Unknown covariances limit the Sb and Tl comparisons. For $^{68}$Co, $^{68}$As, $^{80}$Y and their neighbours, 10--20 keV is an illustrative planning scale. Each candidate requires propagation of its own input uncertainties and correlations.

![image](figures/figI6_screen.png){width="5.8in"}

**Figure 12.** (a) Logarithmic counts versus $z_{\mathrm sys}$ for 1632 filter values with extrapolated inputs in AME2020 \[15\] but none in AME2026 \[18\]. Parentheses give unit-normal expectations. The curve includes bins with expectation $\geq1$. (b) Linear counts for $|z_{\mathrm sys}|>2$ by dominant mass. Labels give AME2026 minus AME2020 mass excesses in keV. Blue marks new coverage, gray revisions and black the subset above 3. (c) Standardized deviations from AME2020 (diamonds) and four models \[62, 63, 64, 65\]. Nuclides label integer anchors, e.g., $^{68}$Co labels $\bar{A}_p$ at $Z+1/2=27.5$, $N=41$. The $\pm2$ guides apply only to $z_{\mathrm sys}$. Only $^{68}$Co and $^{80}$Y qualify. Shaded $^{68}$As has $z_{\mathrm sys}=1.996$.

**Table XIX.** Dominant input masses for filter values with $|z_{\mathrm sys}|>2$. Counts $n_2$ and $n_3$ refer to thresholds of 2 and 3. The mass-excess change $\Delta\mathrm{ME}$ (AME2026 minus AME2020) and the respective input standard uncertainties $u_{20}$ (AME2020) and $u_{26}$ (AME2026) are in keV \[15, 18\]. An asterisk marks an AME2020 extrapolation. Ground-state spin and parity follow NUBASE2020 and NUBASE2026 \[16, 19\]. The symbol \# denotes an estimate from systematics.

  Nuclide            $n_2$   $n_3$   $\Delta\mathrm{ME}$   $u_{20}$   $u_{26}$  $J^\pi$ (NUBASE2020)   $J^\pi$ (NUBASE2026)
  ---------------- ------- ------- --------------------- ---------- ---------- ---------------------- ----------------------
  $^{67}$Fe              9       3              $-306.4$       3.82       9.78    [(1/2-)]{.roman}       [(1/2-)]{.roman}
  $^{243}$Np$^*$         3       3              $+108.3$      32.00      10.01    [5/2+#]{.roman}       [5/2(-#)]{.roman}
  $^{145}$Tb             3       2              $+518.8$     110.90      27.95   [(11/2-)]{.roman}      [(11/2-)]{.roman}
  $^{30}$Ar$^*$          1       1              $-892.5$     179.00      80.91      [0+]{.roman}           [0+]{.roman}
  $^{60}$Ga$^*$          7       0              $-425.3$     200.00      12.91     [(2+)]{.roman}         [(2+)]{.roman}
  $^{38}$Sc$^*$          5       0              $-407.1$     200.00      14.01     [2-#]{.roman}          [2-#]{.roman}
  $^{80}$Zr$^*$          5       0              $+404.1$     300.00       1.49      [0+]{.roman}           [0+]{.roman}
  $^{205}$Au$^*$         4       0              $-499.5$     200.00      13.97    [3/2+#]{.roman}        [3/2+#]{.roman}
  $^{74}$Ni$^*$          3       0              $+252.0$     200.00       2.77      [0+]{.roman}           [0+]{.roman}
  $^{71}$Kr              3       0              $+271.2$     128.77      24.03    [(5/2)-]{.roman}       [(1/2)-]{.roman}
  $^{77}$Y$^*$           2       0              $-468.8$     203.00       3.82    [5/2+#]{.roman}        [5/2+#]{.roman}
  $^{79}$Y               2       0              $-185.6$      80.11       0.42    [5/2+#]{.roman}        [5/2+#]{.roman}

**Table XX.** $^{68}$Co and $^{80}$Y satisfy the criteria. The shaded case in Fig. 12c, $^{68}$As, is included for comparison. The last column indicates whether all five deviations have the same sign. At $^{80}$Y the neutron and proton contrasts coincide by Eq. (19), so a single row represents both. Masses from AME2020 \[15\], AME2026 \[18\]. Model predictions from Refs. \[62, 63, 64, 65\].

  Nucleus     filter                     $z_{\mathrm sys}$                   $z$ (WS4)                $z$ (HFB-27)             $z$ (FRDM-2012)                 $z$ (BSkG4)  same sign
  ----------- ---------------- --------------------------- --------------------------- --------------------------- --------------------------- --------------------------- -----------
  $^{68}$Co   $\bar{A}_p$        $-$`<!-- -->`{=html}2.508                      +1.467                      +1.303                      +3.325                      +1.934     no
  $^{80}$Y    $C_{\Delta,p}$                        +2.164   $-$`<!-- -->`{=html}1.795   $-$`<!-- -->`{=html}1.593   $-$`<!-- -->`{=html}1.643   $-$`<!-- -->`{=html}1.019     no
  $^{68}$As   $C_n$                                 +1.996                      +4.726                      +3.243                      +4.962                      +3.670     yes

# Smooth binding and local structure

The liquid-drop picture relates binding to nuclear size and composition. The early work of von Weizsäcker and Bethe and Bacher \[82, 93\] preceded the separation of macroscopic energy and shell corrections \[94\]. Royer studied alternative surface, isospin and charge terms \[95\]. Two liquid-drop fits without shell corrections test whether smaller global mass errors imply smaller errors in local mass differences.

## Two complete binding-energy formulas

Let $Z$ count protons, $N$ neutrons, $A=N+Z$ nucleons and $I=(N-Z)/A$ the relative neutron excess. The pairing sign $P=[(-1)^Z+(-1)^N]/2$ is $+1$ for even--even nuclei, $-1$ for odd--odd nuclei and zero for odd $A$. With positive binding $B$ in MeV, the two fits are $$\begin{aligned}
B_5={}&a_v A-a_s A^{2/3}-a_c Z(Z-1)A^{-1/3}\\
 &-a_a A\,I^2+a_p P A^{-p},\\
B_9={}&a_v A-a_s A^{2/3}-a_c Z(Z-1)A^{-1/3}\\
 &-a_a A\,I^2+a_p P A^{-p}+a_{ss} A^{2/3} I^2\\
 &-a_W |I|+a_d Z^2/A-a_k A^{1/3}.
\end{aligned}$$ Table XXI gives both sets of fitted coefficients and the LD9 contributions to the binding of $^{132}$Sn.

**Table XXI.** AME2026 \[17, 18\] coefficients and binding-energy contributions. Each term is $a_j X_j$. LD5 and LD9 refer to separate fits of Eqs. (36) and (37). A dash means absent. The last column gives signed LD9 contributions for $^{132}$Sn. Coefficients and energies are in MeV. The exponent $p$ is dimensionless. Errors are conditional standard errors. Brackets give the exponent sensitivity range.

    $a_j$    $X_j$               Physical origin                                                    LD5                    LD9            $^{132}$Sn
  ---------- ------------------- -------------------------------------------------- ------------------- ---------------------- ---------------------
   $a_{v}$   $A$                 Volume: saturation of short-range binding             $15.493\pm0.062$       $16.368\pm0.249$   $2160.605\pm32.920$
   $a_{s}$   $-A^{2/3}$          Surface: fewer neighbours at the boundary             $17.101\pm0.195$       $23.730\pm1.576$   $-615.203\pm40.860$
   $a_{c}$   $-Z(Z-1)A^{-1/3}$   Coulomb: proton-pair repulsion                       $0.7007\pm0.0042$      $0.7403\pm0.0103$    $-356.220\pm4.960$
   $a_{a}$   $-A\,I^2$           Bulk symmetry: neutron--proton imbalance              $22.706\pm0.181$       $31.876\pm0.934$    $-247.277\pm7.242$
   $a_{p}$   $P A^{-p}$          Pairing: extra even--even binding                     $12.042\pm1.817$        $6.372\pm0.752$       $1.072\pm0.127$
   $a_{ss}$  $A^{2/3}I^2$        Surface symmetry: finite-size reduction of cost                    ---       $57.078\pm4.795$      $86.963\pm7.306$
   $a_{W}$   $-|I|$              Wigner: cusp at equal neutron and proton numbers                   ---       $55.399\pm7.895$     $-13.430\pm1.914$
   $a_{d}$   $Z^2/A$             Charge correction: finite diffuseness                              ---        $1.408\pm0.162$      $26.668\pm3.069$
   $a_{k}$   $-A^{1/3}$          Curvature: next power in the size expansion                        ---       $-9.571\pm2.618$     $48.732\pm13.331$
     $p$     ---                 Pairing exponent                                           0.5 (fixed)   0.365 \[0.30, 0.40\]                   ---

Use one column of Table XXI throughout a calculation. The five common coefficients are refitted. Nine counts linear terms, with a separate pairing exponent. Near constant density, radius scales as $A^{1/3}$ and area as $A^{2/3}$. The electrostatic cost scales as the number of proton pairs divided by radius. The two symmetry terms give a net cost $(a_a-a_{ss}A^{-1/3})A\,I^2$. The positive surface correction reduces that cost in finite nuclei. The Wigner term creates a cusp at $N=Z$. The charge correction allows for a diffuse proton surface. The curvature term is the next power in the size expansion. Its negative coefficient increases binding under the adopted sign convention.

For $^{132}$Sn, $(Z,N)=(50,82)$, $P=1$ and $I=32/132$. The pairing contributions are $1.048\pm0.158$ and $1.072\pm0.127$ MeV in LD5 and LD9. Their similar magnitudes despite different $a_p$ illustrate why the exponent must accompany the amplitude. Summing the LD9 contributions gives $1091.909\pm0.592$ MeV. The calculation uses atomic mass excesses in keV, $\mathrm{ME}=Z\mathrm{ME}({}^{1}\mathrm H)+N\mathrm{ME}(n)-1000B$, retaining electronic binding effects.

## Calibration and transfer

The fit minimizes the equally weighted sum of squared mass residuals for 2457 AME2020 and 2592 AME2026 non-extrapolated ground states with $N,Z\geq8$, separately by edition. Ground-state assignments are checked against NUBASE2020 and NUBASE2026 \[16, 19\]. Ten contiguous blocks of proton numbers define the 2020 validation folds. For each exponent, the fit uses nine blocks to predict the remaining block in turn. A scan over $0\leq p\leq1$ in steps of 0.05 locates the minimum for subsequent bounded minimization. LD5 retains the conventional $p=1/2$. Frozen 2020 coefficients give root-mean-square (rms) errors of $4.620\pm0.693$ and $2.918\pm0.254$ MeV on the 146 additional nuclei in 2026. Comparison of the ground-state tables gives 148 entries that are non-extrapolated in 2026 but absent or extrapolated in 2020. These 148 nuclides coincide with the open red circles in Fig. 2 of AME2026 Part I \[17\], whose text reports 142. The cut $N,Z\geq8$ excludes $^{9}$N and $^{18}$Mg. The four-model comparison further excludes $^{28}$O, absent from BSkG4, leaving 145 nuclei. Presence in an evaluation does not by itself establish the measurement date or independence from model calibration. The 2026 refits used below give $3.178\pm0.162$ and $2.446\pm0.125$ MeV on their training masses. The column-normalized LD9 design has condition number 1331. Its coefficients are correlated effective parameters. A thousand isotopic-chain bootstrap draws at fixed $p$ give standard errors of 0.25, 1.58 and 2.62 MeV for $a_v,a_s,a_k$, respectively.

#### Pairing exponent from AME2026.

To separate the effect of the exponent from that of the mass sample, all linear coefficients are refitted to the same 2592 nuclei at each trial $p$. Minimizing the AME2026 mass rms gives $p=0.47024$ for LD5 and $0.39703$ for LD9. Selecting $p$ instead by the same ten-block procedure applied to AME2026 gives 0.55207 and 0.42309, respectively. Neither selection enters the frozen AME2020 test. Table XXI and the subsequent model comparisons retain the reference exponents $1/2$ and 0.36496.

For LD9, the reference, mass-minimum and block-selected fits give $a_p=6.372$, 7.352 and 8.249 MeV, respectively, whereas $a_p100^{-p}$ changes only from 1.187 to 1.181 and 1.175 MeV. The corresponding mass rms errors are 2.44570, 2.44563 and 2.44567 MeV. The extra digits resolve differences between fits to identical data. For LD5 the respective values are 3.17826, 3.17821 and 3.17862 MeV.

The exponent affects the mass dependence of the staggering more directly than the total binding energy. For 2341 neutron three-point indicators, the LD9 rms errors are 330.2, 331.6 and 334.1 keV in the same order. For the 2136 neutron OES increments they are 313.42, 313.23 and 313.08 keV. Subtraction at fixed parity largely cancels the slowly varying pairing amplitude. For the 2215 proton three-point indicators, block selection increases the rms error by 6.7 keV (paired 95% interval 3.1 to 10.4 keV from 5000 resamples of isotonic chains at fixed fits). Thus optimizing the prediction of masses across proton-number blocks need not improve local staggering.

## Effect of mass covariance on filter uncertainties

Equation (22) is applied to the experimental masses with the model coefficients fixed. For the neutron OES increment, 425 of 2151 rows have full covariance. The median of the individual ratios is 0.992, whereas the ratio of the two medians is 0.982. These are experimental uncertainties, excluding fitted-parameter uncertainty and model discrepancy.

Across all proton numbers, 3249 of 27602 rows for $\Delta^{(3)},R^{\mathrm OES},K,\bar{A},G_{\mathrm OES},C_\Delta,C$ in both directions have full covariance. Requiring central $Z\geq8$ gives 3229/27063 for those filters. Table XXII expands the set to 57662 rows with 10461 complete matrices. Rows overlap and include sign-related observables. The separation energies include the neutron or hydrogen reference mass. $V_{1p1n}$ uses $-\mathrm{ME}(Z,N)+\mathrm{ME}(Z-1,N)+\mathrm{ME}(Z,N-1)-\mathrm{ME}(Z-1,N-1)$.

**Table XXII.** AME2026 \[17, 18\] filter comparison in keV. Axis $n$ varies neutron number and $p$ varies proton number. Mixed operators appear once. $S_1,S_2$ remove one or two nucleons and $\delta_2$ denotes the two-nucleon gap. $L$ counts measured rows with central $Z\geq8$, $H$ those with complete AMDC entries. The next columns give median diagonal and covariance uncertainties on $H$, then the median paired ratio $r=u_c/u_d$. $J$ requires all nuclear inputs to have $Z,N\geq8$. $Q$ counts the intersection of $J$ and $H$. $E_i$ is the unweighted rms of LD$i$ minus data over the indicated set. The rms uncertainties describe resampling of chains at fixed fits.

       $F$                     $L$   $H$   $u_d$   $u_c$     $r$    $J$          $E_5(J)$          $E_9(J)$   $Q$           $E_5(Q)$          $E_9(Q)$
  ---- -------------------- ------ ----- ------- ------- ------- ------ ----------------- ----------------- ----- ------------------ -----------------
   n   $\Delta^{(3)}$         2356   650    2.45    2.32   0.994   2341    $383.7\pm25.0$    $330.2\pm15.7$   647     $322.9\pm18.7$    $307.2\pm18.3$
   n   $\Delta^{(4)}$         2246   487    2.11    1.92   0.986   2231    $348.7\pm25.0$    $295.9\pm14.1$   484     $282.4\pm19.7$    $253.1\pm14.2$
   n   $\Delta^{(5)}$         2141   369    1.86    1.71   0.982   2126    $335.4\pm24.4$    $282.7\pm13.4$   368     $261.9\pm18.1$    $233.8\pm14.5$
   n   $R$                    2151   425    3.71    3.65   0.992   2136    $318.7\pm17.2$    $313.4\pm17.9$   424     $314.0\pm26.8$    $319.2\pm26.9$
   n   $R^{\mathrm{OES}}$     2151   425    3.71    3.65   0.992   2136    $318.7\pm17.2$    $313.4\pm17.9$   424     $314.0\pm26.8$    $319.2\pm26.9$
   n   $\delta_2$             2170   552    5.55    5.43   0.998   2155   $1042.9\pm59.6$    $930.9\pm38.4$   551    $1011.5\pm83.7$    $955.7\pm68.8$
   n   $K$                    2040   279    3.66    3.75   0.993   2025    $448.3\pm25.1$    $422.9\pm21.5$   279     $412.3\pm53.4$    $390.5\pm47.6$
   n   $\bar A$               2040   279    2.83    2.60   0.982   2025    $229.7\pm12.6$    $230.4\pm13.4$   279     $211.4\pm23.9$    $211.6\pm23.4$
   n   $G_{\mathrm{OES}}$     1848   163    4.79    4.49   0.988   1833    $377.6\pm22.4$    $373.1\pm21.2$   163     $317.5\pm57.6$    $316.1\pm58.7$
   n   $C$                    1773    36    5.77    5.65   0.972   1758    $190.5\pm17.5$    $212.9\pm27.1$    36       $75.5\pm8.6$      $75.5\pm8.6$
   n   $C_\Delta$             1970   106    3.39    3.23   0.978   1953    $381.3\pm20.4$    $330.0\pm13.2$   106     $272.1\pm19.9$    $254.3\pm13.3$
   pn  $\delta V_{pn}$        2077   405    1.40    1.37   0.999   2049    $177.7\pm21.8$    $110.3\pm10.6$   405     $159.2\pm25.3$     $92.4\pm12.2$
   pn  $V_{1p1n}$             2258   413    4.79    4.72   0.998   2235    $456.3\pm28.7$    $382.1\pm18.5$   411     $396.8\pm30.9$    $375.5\pm39.1$
   n   $T_n$                    60     6    2.71    2.24   0.982     60    $312.8\pm27.6$    $309.7\pm25.3$     6     $293.2\pm80.7$    $303.7\pm83.9$
   n   $S_1$                  2473   876    3.23    3.06   0.999   2458    $777.1\pm40.6$    $622.1\pm20.4$   873     $711.5\pm33.4$    $644.2\pm26.6$
   n   $S_2$                  2379   840    3.32    3.25   1.000   2364   $1318.0\pm68.8$   $1046.7\pm33.4$   837    $1227.2\pm57.9$   $1099.0\pm40.7$
   p   $\Delta^{(3)}$         2234   532    2.99    2.90   0.998   2215    $371.3\pm18.4$    $315.6\pm11.8$   530     $354.1\pm24.8$    $291.8\pm16.2$
   p   $\Delta^{(4)}$         2083   341    2.78    2.69   0.994   2056    $311.2\pm15.7$     $267.3\pm9.7$   338     $317.1\pm24.5$    $255.4\pm17.8$
   p   $\Delta^{(5)}$         1924   218    2.55    2.44   0.991   1900    $292.0\pm15.4$     $248.8\pm9.2$   216     $296.2\pm26.3$    $249.6\pm21.5$
   p   $R$                    1945   280    5.04    4.82   0.996   1910    $351.0\pm19.7$    $344.7\pm19.2$   277     $300.8\pm32.7$    $275.9\pm28.5$
   p   $R^{\mathrm{OES}}$     1945   280    5.04    4.82   0.996   1910    $351.0\pm19.7$    $344.7\pm19.2$   277     $300.8\pm32.7$    $275.9\pm28.5$
   p   $\delta_2$             1987   453    7.61    7.59   1.000   1963   $1294.7\pm87.3$    $985.9\pm44.0$   451   $1153.0\pm107.9$    $950.6\pm72.3$
   p   $K$                    1781   135    5.37    5.25   0.994   1749    $480.5\pm27.4$    $453.7\pm23.0$   133     $427.7\pm73.1$    $332.5\pm45.0$
   p   $\bar A$               1781   135    4.16    4.09   0.986   1749    $251.9\pm14.8$    $251.4\pm15.2$   133     $223.7\pm39.0$    $164.2\pm19.3$
   p   $G_{\mathrm{OES}}$     1488    71    6.23    6.17   0.974   1461    $391.4\pm25.7$    $387.8\pm24.4$    70     $220.5\pm33.5$    $192.3\pm28.3$
   p   $C$                    1686    32    7.04    6.54   0.960   1659    $197.2\pm17.7$    $215.2\pm25.7$    32     $130.4\pm36.1$    $123.1\pm31.1$
   p   $C_\Delta$             1970   106    3.39    3.23   0.978   1953    $381.3\pm19.2$    $330.0\pm12.0$   106     $272.1\pm24.0$    $254.3\pm18.7$
   p   $S_1$                  2401   804    3.56    3.45   0.999   2377    $940.3\pm63.2$    $601.1\pm18.4$   801     $750.0\pm37.3$    $575.7\pm25.2$
   p   $S_2$                  2304   763    4.06    4.01   1.000   2272   $1612.9\pm96.2$    $982.6\pm29.9$   759    $1335.7\pm67.6$    $942.4\pm36.3$

Figure 13 compares the effect of mass correlations on the propagated uncertainties with the changes in model errors from LD5 to LD9.

![image](figures/LD_cov.png){width="5.8in"}

**Figure 13.** AME2026 \[17, 18\] uncertainties and model errors. (a) For each filter the point gives the median of the dimensionless ratios $u_{\mathrm AMDC}/u_{\mathrm diag}$ calculated nucleus by nucleus. Bars span the 5th to 95th percentiles across nuclei. (b,c) Percentage change $100(E_9/E_5-1)$ of the rms filter error for all eligible nuclei and the subset with complete AMDC entries. Negative values favour LD9. Mixed differences and neutron endpoints appear only once. The sample changes between panels, not the fitted coefficients. Unity denotes equal uncertainties and zero denotes no change in rms error.

## Uncertainty in the model comparison

For a signed basis vector $h$ the conditional fit variance is $h^{T}C_a h$. For a filter with weights $w_i$ on mass excesses, $h=-1000\sum_i w_i X_i$ in keV per MeV. A set of 1000 whole-chain refits at fixed exponent estimates the coefficient covariance $C_a$. For $^{132}$Sn the AME2026 binding energy is $1102.84318\pm0.00198$ MeV (diagonal inputs). The LD9 standard error is 0.592 MeV after coefficient correlations. Neither error accounts for missing shell physics. Shared calibration data preclude assuming independent errors for residuals. The AME2026 mass rms errors use 5000 whole-chain draws at fixed coefficients. For the filter rms errors in Table XXII, the two models share 5000 draws of fixed residuals by central $Z$ for neutron and mixed filters and by central $N$ for proton filters. This measures sensitivity to chain composition. Shared masses across chains can induce additional dependence. The exponent range omits one validation block at a time from the score on the recorded trial grid, with fold predictions held fixed. This is a sensitivity check, not a confidence interval. For the 2136 neutron OES increments in the fit domain, LD5 and LD9 give $318.75\pm17.24$ and $313.42\pm17.88$ keV rms errors. At even $N$ the error falls from $393.82\pm22.66$ to $353.56\pm15.89$ keV, whereas at odd $N$ it rises from $221.81\pm14.24$ to $268.35\pm30.59$ keV. The combined improvement masks opposite trends. On the 424 increments with full covariance inside the fit domain, the ranking reverses ($313.95\pm26.76$ versus $319.19\pm26.95$ keV). This is a sample-selection effect in Fig. 13. A change of error propagation alone leaves both central values and unweighted rms unchanged. In 5000 paired chain draws the 95% percentile interval for LD9 minus LD5 is $[-34.7,24.4]$ keV overall, $[-75.7,-10.8]$ keV at even $N$ and $[-1.3,95.0]$ keV at odd $N$. Only the even subset excludes zero in these marginal comparisons. No multiple-testing adjustment was applied. Table XXIII compares the predictions of fixed historical parameter sets with those of the present fits.

For each odd-$N$ nucleus with both adjacent masses available at fixed $Z$, the residual in Table XXIII is $\epsilon_3=\Delta^{(3)}_{n,\mathrm{model}}-\Delta^{(3)}_{n,\mathrm{AME2026}}$ \[Eq. (4)\]. With $e_B=B_{\mathrm{model}}-B_{\mathrm{AME2026}}$, it equals $[e_B(N+1)-2e_B(N)+e_B(N-1)]/2$. This tests local staggering, whereas $R^{\mathrm{OES}}_n$ measures its change over two neutrons. The mass rms error decreases from LD5 to LD9. The reduction in the odd-$N$ three-point rms error is smaller. Both fits use the evaluated masses in their respective samples.

**Table XXIII.** Liquid-drop parameters and rms errors. The fixed parameters are taken from Röpke \[96\], Teixeira-Dias \[97\] and Royer and Gautier \[98\]. The Royer calculation omits the shell correction in Eq. (7) of the preprint. The five coefficients are in MeV and the pairing exponent $p$ is dimensionless. LD5 and LD9 parameters are given in Table XXI. The AME2020 \[15\] and AME2026 \[18\] columns give mass rms errors in MeV. The final column gives the rms error in keV of the neutron three-point indicator at 1185 odd-$N$ centers in AME2026. Uncertainties are standard errors from 5000 whole-chain bootstrap samples at fixed coefficients.

  Set                   $a_v$     $a_s$     $a_c$     $a_a$   $a_p$    $p$         AME2020           AME2026   $\mathrm{rms}(\epsilon_3)$
  --------------- ----------- --------- --------- --------- ------- ------ --------------- ----------------- ----------------------------
  Röpke                 15.75      17.8     0.711      23.7   11.18    0.5   $7.41\pm0.24$     $7.39\pm0.24$               $340.2\pm16.6$
  Teixeira-Dias          15.5      16.8      0.72      23.0    34.0   0.75   $9.13\pm0.50$     $9.22\pm0.50$               $443.7\pm34.5$
  Royer               15.7827   17.9042   0.72404   23.7193    11.0    0.5   $3.87\pm0.20$     $4.03\pm0.22$               $340.4\pm15.6$
  LD5               Table XXI                                                $3.08\pm0.15$     $3.18\pm0.16$               $354.9\pm21.1$
  LD9               Table XXI                                                $2.42\pm0.13$   $2.446\pm0.125$               $333.3\pm18.8$

Figure 14 compares $T_n$ from Eq. (20) with the two fitted models. For example, the Sn point compares triplets centered on $^{130}$Sn and $^{134}$Sn. It uses $^{129,130,131}$Sn and $^{133,134,135}$Sn. The $^{132}$Sn mass cancels. For Sn at $M=82$ the measured change is $-513.29\pm4.06$ keV, compared with $-25.06\pm2.39$ and $-19.03\pm1.38$ keV. Both smooth fits miss the amplitude. For Pb at 126 the corresponding values are $+4.52\pm0.83$, $-12.09\pm1.21$ and $-9.88\pm0.75$ keV. The first error in each triplet uses diagonal experimental propagation. The other two are LD5 and LD9 fit standard errors. Neither endpoint has full covariance. Of 60 chains only six qualify. For Ce at $M=82$, $T_n=-113.01$ keV with diagonal and full standard uncertainties of 2.97 and 1.67 keV, respectively. Full covariance is available only for Cr and Co at $M=28$, Sr and Zr at $M=50$, and Ce and Sm at $M=82$.

The large negative LD9 prediction for Fe at $M=28$ has a different origin. The lower triplet is centered on $^{52}$Fe at $N=Z$. Applying the six mass weights to the Wigner contribution $+a_W|I|$ in the mass excess gives $-1082\pm154$ keV, compared with $-1168\pm152$ keV for the full LD9 result. The uncertainty of the individual term follows from $a_W$ alone. The total includes coefficient covariances. Agreement with the measured $-988.7\pm1.0$ keV therefore cannot isolate a shell effect.

![image](figures/endpoint.png){width="5.8in"}

**Figure 14.** Change $T_n=\Delta_n^{(3)}(M+2)-\Delta_n^{(3)}(M-2)$ across neutron shell closures $M$ in 60 isotopic chains. Each tick identifies one chain by proton number $Z$ and element. Each chain uses $N=M\pm1,M\pm2,M\pm3$, excluding $M$ itself. Vertical scales are in keV and vary by panel. The panels cover (a) Ar--Ni, (b) Zn--Pd, (c) In--Tm and (d) Tl--Pa, with $M=28,50,82,126$ and $n=11,17,21,11$ chains, respectively. Blue circles and red squares give AME2026 \[17, 18\] results for even and odd $Z$. Solid and dashed lines connect points of like proton parity. Thick bars show diagonal standard uncertainties, thin gray bars their upper bounds for arbitrary correlations. Open triangles show LD5 (up) and LD9 (down), offset horizontally with fit standard errors. Bars smaller than the symbols may be hidden.

# Discussion

#### Filter properties and limitations.

A large response need not identify a unique mechanism. A cubic mass background and a quadratic variation of the staggering amplitude both contribute to $K$, while a quartic background contributes to $\bar{A}$. Correlations can arise from an exact identity such as Eq. (27) or from a common dependence on $A$ (Sec. VIII). These effects limit the separation of pairing, shell and proton--neutron contributions.

#### Constraints on interpretation.

The increase in the mean OES increment across $N=50$, 82 and 126 persists when the same chains are compared on both sides. The proton data provide a different test. No comparable recovery is established at $Z=50$, and the increase below $Z=82$ is concentrated near midshell and depends on the window (Sec. VI).

Global agreement also places only a weak constraint on local structure. WS4 leads all ten point estimates in Table XIV and HFB-27 ranks last on nine, yet WS4 reverses the observed parity hierarchy and misses much of the recovery beyond $^{132}$Sn and $^{208}$Pb (Secs. VII, IX and X). The largest odd-proton suppression occurs near doubly magic cores. Only $^{15}$F and three neutron-deficient Tl isotopes depart from the prevailing sign in the 1006 odd-$Z$ cases (Sec. VIII). These regional tests complement the comparison of individual chains in Sec. V.

#### Hypotheses and experimental tests.

1.  *The OES valley around closures reflects the weakening of pairing where the single-particle level density near the Fermi surface is low.* Because $\Delta^{(3)}$ also contains a mean-field part \[37, 38\], the valley alone does not separate the two. The pairing contribution can be tested by varying the pairing strength in Hartree--Fock--Bogoliubov (HFB) calculations and recomputing the window means. First excitation energies in neighboring odd nuclei provide a complementary constraint on the low-lying spectrum.

2.  *The parity contrast measures isotope-to-isotope fluctuations of the energy of the odd neutron relative to the reference surface, with an effective scale of 84 keV (95% interval 45--113 keV) for independent fluctuations.* The larger contrast in the self-consistent models may reflect the treatment of blocking. Smooth pairing terms alone may miss these fluctuations. The scale depends on the correlation of neighbouring odd nuclei and on the treatment of $S_Z$ (Sec. VII). Test: the contrast from mass tables with different blocking treatments (equal filling, exact blocking, time-reversal breaking), and the correlation structure from calculations of complete chains.

3.  *The odd-proton contrast next to $^{132}$Sn recovers as it does next to $^{208}$Pb.* Test: the mass of $^{139}$Sb, and the covariance of the $^{135-138}$Sb inputs.

4.  *Proton--neutron pairing and the Wigner term contribute to the departures at $N-Z=2$.* Test: precision masses of $^{68}$As and $^{80}$Y and their neighbours, and calculations that vary proton--neutron pairing while treating the Wigner cusp at $N=Z$ consistently.

#### Limitations.

Calibration overlap is possible even for the coverage subsets in Sec. X. The main survey uses diagonal mass errors. Section XII adds complete AMDC propagation where available. Cross-edition covariance is not available. BSkG5 and newer HFB tables are not included.

# Conclusions

The OES filters resolve changes in OES along isotopic chains and differences between neighbouring chains. Their kernels, rejection orders, frequency responses and centres follow analytically from finite differences of the masses. Tests with controlled perturbations establish how their responses differ from those of $\Delta^{(3,4,5)}$, $\delta_{2n}$ and $\delta V_{pn}$. The OES and reference filters give similar overall rankings of the four models. The parity-resolved comparisons identify local discrepancies that the global rankings obscure.

1.  *Chains.* Followed from $S_{2n}$ to $R^{\mathrm{OES}}_n$, the filters show the closures, the subshells of Ca, the onsets of deformation at $N=60$ and $N=90$, and the reduced OES of odd-$Z$ chains; the models fail in specific places, such as the odd-$N$ OES of Ca beyond $N=28$ and the rise of the OES before the deformation onset in Gd.

2.  *Closures.* Neutron OES decreases below $N=50,82,126$. Within the same chains the mean increment rises across each closure. At $N=126$ the upper mean alone is $27$ keV with simultaneous interval $[-36,92]$ keV. The few matched isotones at $Z=50$ show no recovery.

3.  *Parity contrast.* Odd-$N$ OES increments scatter more than even-$N$ ones, $\sigma_O/\sigma_E=1.32$ \[1.08, 1.61\], with similar central estimates after noise subtraction and across uncertainty cuts. The most precise subset gives an interval of $[0.79,1.70]$, which includes unity. In the full sample, the larger odd-$N$ variance implies a negative covariance between $K$ and $\bar{A}$. As a fluctuation of the odd-neutron energy its effective scale is 84 keV \[45, 113\] for uncorrelated fluctuations; the self-consistent models give a larger contrast, WS4 gives the opposite sign, and the FRDM-2012 interval includes zero.

4.  *Odd-proton contrast.* $C_\Delta$ is a mixed difference of the unit-step proton--neutron interaction and is negative at odd $Z$ almost everywhere, as an odd--odd binding term predicts; its association with $\delta V_{pn}$ within parity classes is reproduced by smooth null surfaces. The suppression weakens beyond $^{208}$Pb. The significance of the corresponding trend beyond $^{132}$Sn depends on the covariance of the Sb masses.

5.  *Models.* WS4 leads the ten global filter scores and has the lowest mass rms on both coverage subsets, but it gives almost no odd-proton recovery after $^{132}$Sn and $^{208}$Pb; none improves on the regional mean for $R^{\mathrm{OES}}$ at $A=150$--200.

6.  *Editions and precision.* Four mass inputs account for all nine changes beyond $3\sigma$ under the adopted screening rule. Shared data limit calibration across evaluations. For independent inputs of equal precision, a 50 keV single-mass shift gives nominal $2\sigma$ limits of 14.2--20.4 keV per mass across the eight filters. A 50 keV shell gap gives 2.4--10.2 keV.

The two liquid-drop fits in Sec. XII show why mass and local errors must be reported separately. At fixed inputs, covariance changes the uncertainty of a filter. Selecting only complete matrices also changes the nuclei being compared.

#### Outlook.

Three extensions would turn these diagnostics into tests:

-   covariances for all required mass pairs, including those involving secondary nuclides;

-   BSkG5 \[66\] and HFB tables with varied pairing and blocking, evaluated on the same filters and chains;

-   new precision masses at the positions listed in Sec. XI.

# Derivations

## Kernel of $R_n$

From Eq. (3), $S_{2n}(N\pm1)=\mathrm{ME}(N\pm1-2)+2\mathrm{ME}(n)-\mathrm{ME}(N\pm1)$, so $$\begin{aligned}
&\tfrac{1}{2}[S_{2n}(N-1)+S_{2n}(N+1)]\\
&\quad=\tfrac{1}{2}[\mathrm{ME}(N-3)-\mathrm{ME}(N-1)\\
&\qquad\;+\mathrm{ME}(N-1)-\mathrm{ME}(N+1)]+2\mathrm{ME}(n)\\
&\quad=\tfrac{1}{2}[\mathrm{ME}(N-3)-\mathrm{ME}(N+1)]+2\mathrm{ME}(n).
\end{aligned}$$ Subtracting this from $S_{2n}(N)=\mathrm{ME}(N-2)-\mathrm{ME}(N)+2\mathrm{ME}(n)$ gives Eq. (7); $\mathrm{ME}(N-1)$ cancels. Expanding $D(N)-D(N-2)$ reproduces the same four terms, which proves the second form.

## Taylor expansion

Let $\mu_m=\sum_j w_j j^m$. Antisymmetry gives $\mu_m=0$ for every even $m$. The first three odd moments are $\mu_1=1-1-1+1=0$, $\mu_3=4-1-1+4=6$, and $\mu_5=16-1-1+16=30$. For $f$ with a continuous seventh derivative, expansion through degree six and division by $h^3$ give coefficients $\mu_3/3!=1$ and $\mu_5/5!=1/4$ in Eq. (8). The remainder is bounded by $(130/7!)h^4\max_{|t-x|\leq 2h}|f^{(7)}(t)|$, since $\sum_j|w_j j^7|=130$.

## Identity and sum rule

$(-1)^N R_n(N)=\tfrac{1}{2}(-1)^ND(N)-\tfrac{1}{2}(-1)^{N-2}D(N-2)=\Delta^{(3)}(N)-\Delta^{(3)}(N-2)$. Summing over $N+2,\ldots,N+2m$ telescopes to Eq. (10).

## Decomposition

With $S_{2n}=g+(-1)^NA$, $R_n(N)=g_N-\tfrac{1}{2}(g_{N-1}+g_{N+1})+(-1)^NA_N-\tfrac{1}{2}[(-1)^{N-1}A_{N-1}+(-1)^{N+1}A_{N+1}]
=-\tfrac{1}{2}\Delta^2g_N+(-1)^N[A_N+\tfrac{1}{2}(A_{N-1}+A_{N+1})]$. Multiplying by $(-1)^N$ gives Eq. (11). Adding $R_n(N)$ and $R_n(N+1)$ cancels the leading $A$ terms, leaving $K=-\tfrac{1}{2}(\Delta^2g_N+\Delta^2g_{N+1})+\tfrac{(-1)^N}{2}[A_N-A_{N+1}+A_{N-1}-A_{N+2}]$, in which $A$ enters only through differences. Averaging $R^{\mathrm{OES}}(N)$ and $R^{\mathrm{OES}}(N+1)$ leaves the background as $-\tfrac{1}{4}(-1)^N(\Delta^2g_N-\Delta^2g_{N+1})$, a third difference of $g$.

## Orthogonality of $K$ and $\bar{A}$

About $N-\tfrac{1}{2}$ the $K$ weights at offsets $(+\tfrac{5}{2},\ldots,-\tfrac{5}{2})$ are $(\tfrac{1}{2},-\tfrac{1}{2},-1,1,\tfrac{1}{2},-\tfrac{1}{2})$, antisymmetric; the $\bar{A}$ weights are $(-1)^N(-\tfrac{1}{4},\tfrac{3}{4},-\tfrac{1}{2},-\tfrac{1}{2},\tfrac{3}{4},-\tfrac{1}{4})$, symmetric. The scalar product of an antisymmetric and a symmetric vector vanishes, so for uncorrelated equal mass errors $\mathrm{cov}(K,\bar{A})=\sigma_m^2\sum w^Kw^{\bar{A}}=0$.

## $G_{\mathrm{OES}}$ as curvature of $\Delta^{(3)}$

By Eq. (9), $R^{\mathrm{OES}}(N_0+2)-R^{\mathrm{OES}}(N_0)=\Delta^{(3)}(N_0+2)-2\Delta^{(3)}(N_0)+\Delta^{(3)}(N_0-2)$ and similarly for $N_0+3,N_0+1$; half their sum is Eq. (14). Collecting the kernels of the four $R_n$ values gives the eight weights quoted, with $\sum w^2=4.5$.

## Odd-nucleon contrast

$C=R^{\mathrm{OES}}(Z,N)-\tfrac{1}{2}[R^{\mathrm{OES}}(Z-1,N)+R^{\mathrm{OES}}(Z+1,N)]$; applying Eq. (9) to each term and regrouping gives $C_\Delta(Z,N)-C_\Delta(Z,N-2)$. Its kernel has twelve masses with $\sum w^2=3.75$.

## Proofs of the further identities

*Eq. (17).* $\delta_{2n}(N)-\delta_{2n}(N-1)=S_{2n}(N)-S_{2n}(N+2)-S_{2n}(N-1)+S_{2n}(N+1)$. From Eq. (5), $R_n(N)+R_n(N+1)=S_{2n}(N)+S_{2n}(N+1)-\tfrac12[S_{2n}(N-1)+S_{2n}(N+1)+S_{2n}(N)+S_{2n}(N+2)]
=\tfrac12[S_{2n}(N)+S_{2n}(N+1)-S_{2n}(N-1)-S_{2n}(N+2)]$, which is half the previous line.

*Eq. (18).* With $D(N)=\mathrm{ME}(N+1)-2\mathrm{ME}(N)+\mathrm{ME}(N-1)=-\delta^2_N B$ (the linear terms of $B$ cancel), $\tfrac14[\Delta^{(3)}(N-1)+2\Delta^{(3)}(N)+\Delta^{(3)}(N+1)]=\tfrac{(-1)^N}{8}[-D(N-1)+2D(N)-D(N+1)]=\tfrac{(-1)^N}{8}\delta^4_N B$, and $\delta^4_N B=B(N+2)-4B(N+1)+6B(N)-4B(N-1)+B(N-2)$.

*Eq. (19).* $\Delta^{(3)}_n(Z,N)=\tfrac12(-1)^N\delta^2_N\mathrm{ME}(Z,N)$, so $C_{\Delta,n}=\tfrac12(-1)^N\delta^2_N[\mathrm{ME}(Z,N)-\tfrac12\mathrm{ME}(Z-1,N)-\tfrac12\mathrm{ME}(Z+1,N)]=-\tfrac14(-1)^N\delta^2_N\delta^2_Z\mathrm{ME}$. The same steps with $N\leftrightarrow Z$ give $C_{\Delta,p}=-\tfrac14(-1)^Z\delta^2_Z\delta^2_N\mathrm{ME}$; the difference operators commute, hence $C_{\Delta,n}=(-1)^{N+Z}C_{\Delta,p}$.

# Data availability {#data-availability .unnumbered}

The filters use AME2020 and AME2026 masses \[15, 18\]. Nuclear-state assignments and coverage comparisons use NUBASE2016, NUBASE2020 and NUBASE2026 \[86, 16, 19\]. The WS4, HFB-27 and FRDM-2012 tables \[62, 63, 64\] come from RIPL-4 \[99\]. A separate table supplies the BSkG4 masses \[65\]. The University of Jyväskylä Chart of Nuclides \[100\] provides interactive tools for displaying mass filters and isotopic trends.

# References {#references .unnumbered}

\[1\] D. Lunney, J. M. Pearson, and C. Thibault, [Rev. Mod. Phys. **75**, 1021](https://doi.org/10.1103/RevModPhys.75.1021) (2003).

\[2\] K. Blaum, [Phys. Rep. **425**, 1](https://doi.org/10.1016/j.physrep.2005.10.011) (2006).

\[3\] J. Dilling, K. Blaum, M. Brodeur, and S. Eliseev, [Annu. Rev. Nucl. Part. Sci. **68**, 45](https://doi.org/10.1146/annurev-nucl-102711-094939) (2018).

\[4\] Z. Ge *et al.*, [arXiv:2611.21588](https://arxiv.org/abs/2611.21588) \[nucl-ex\] (2026).

\[5\] T. Radon *et al.*, [Phys. Rev. Lett. **78**, 4701](https://doi.org/10.1103/PhysRevLett.78.4701) (1997).

\[6\] F. Wienholtz *et al.*, [Nature **498**, 346](https://doi.org/10.1038/nature12226) (2013).

\[7\] G. Bollen *et al.*, [Phys. Rev. Lett. **96**, 152501](https://doi.org/10.1103/PhysRevLett.96.152501) (2006).

\[8\] Z. Ge *et al.*, [Phys. Rev. Lett. **133**, 132503](https://doi.org/10.1103/PhysRevLett.133.132503) (2024).

\[9\] Z. Ge *et al.*, [Phys. Rev. Lett. **127**, 272301](https://doi.org/10.1103/PhysRevLett.127.272301) (2021).

\[10\] X. L. Tu *et al.*, [Phys. Rev. Lett. **106**, 112501](https://doi.org/10.1103/PhysRevLett.106.112501) (2011).

\[11\] Y. Yu *et al.*, [Phys. Rev. Lett. **133**, 222501](https://doi.org/10.1103/PhysRevLett.133.222501) (2024).

\[12\] S. Kimura *et al.*, [Phys. Rev. Lett. **135**, 152701](https://doi.org/10.1103/2dyn-q7wp) (2025).

\[13\] C. Y. Fu *et al.*, [Phys. Rev. Lett. **137**, 062502](https://doi.org/10.1103/krq1-t8pr) (2026).

\[14\] W. J. Huang *et al.*, [Chin. Phys. C **45**, 030002](https://doi.org/10.1088/1674-1137/abddb0) (2021).

\[15\] M. Wang *et al.*, [Chin. Phys. C **45**, 030003](https://doi.org/10.1088/1674-1137/abddaf) (2021).

\[16\] F. G. Kondev *et al.*, [Chin. Phys. C **45**, 030001](https://doi.org/10.1088/1674-1137/abddae) (2021).

\[17\] W. J. Huang *et al.*, [Chin. Phys. C **50**, 120002](https://doi.org/10.1088/1674-1137/aebcec) (2026).

\[18\] W. J. Huang *et al.*, [Chin. Phys. C **50**, 120003](https://doi.org/10.1088/1674-1137/aebceb) (2026).

\[19\] F. G. Kondev *et al.*, [Chin. Phys. C **50**, 120001](https://doi.org/10.1088/1674-1137/aebced) (2026).

\[20\] O. Sorlin and M.-G. Porquet, [Prog. Part. Nucl. Phys. **61**, 602](https://doi.org/10.1016/j.ppnp.2008.05.001) (2008).

\[21\] T. Otsuka *et al.*, [Rev. Mod. Phys. **92**, 015002](https://doi.org/10.1103/RevModPhys.92.015002) (2020).

\[22\] M. Rosenbusch *et al.*, [Phys. Rev. Lett. **114**, 202501](https://doi.org/10.1103/PhysRevLett.114.202501) (2015).

\[23\] X. Xu *et al.*, [Phys. Rev. C **99**, 064303](https://doi.org/10.1103/PhysRevC.99.064303) (2019).

\[24\] E. Leistenschneider *et al.*, [Phys. Rev. Lett. **126**, 042501](https://doi.org/10.1103/PhysRevLett.126.042501) (2021).

\[25\] E. Leistenschneider *et al.*, [Phys. Rev. Lett. **120**, 062503](https://doi.org/10.1103/PhysRevLett.120.062503) (2018).

\[26\] J. Hakala *et al.*, [Phys. Rev. Lett. **101**, 052502](https://doi.org/10.1103/PhysRevLett.101.052502) (2008).

\[27\] D. Atanasov *et al.*, [Phys. Rev. Lett. **115**, 232501](https://doi.org/10.1103/PhysRevLett.115.232501) (2015).

\[28\] R. Knöbel *et al.*, [Phys. Lett. B **754**, 288](https://doi.org/10.1016/j.physletb.2016.01.039) (2016).

\[29\] V. Manea *et al.*, [Phys. Rev. Lett. **124**, 092502](https://doi.org/10.1103/PhysRevLett.124.092502) (2020).

\[30\] D. Freire-Fernández *et al.*, [arXiv:2607.10894](https://arxiv.org/abs/2607.10894) \[nucl-ex\] (2026).

\[31\] S. Rinta-Antila *et al.*, [Phys. Rev. C **70**, 011301(R)](https://doi.org/10.1103/PhysRevC.70.011301) (2004).

\[32\] D. Lunney *et al.*, [Phys. Rev. C **112**, 034307](https://doi.org/10.1103/dhbh-12sc) (2025).

\[33\] M. Bender *et al.*, Eur. Phys. J. A **14**, 23 (2002), [arXiv:nucl-th/0110057](https://arxiv.org/abs/nucl-th/0110057).

\[34\] E. Minaya Ramirez *et al.*, [Science **337**, 1207](https://doi.org/10.1126/science.1225636) (2012).

\[35\] A. S. Jensen, P. G. Hansen, and B. Jonson, [Nucl. Phys. A **431**, 393](https://doi.org/10.1016/0375-9474(84)90116-7) (1984).

\[36\] M. Bender, K. Rutz, P.-G. Reinhard, and J. A. Maruhn, [Eur. Phys. J. A **8**, 59](https://doi.org/10.1007/s10050-000-4504-z) (2000).

\[37\] W. Satuła, J. Dobaczewski, and W. Nazarewicz, [Phys. Rev. Lett. **81**, 3599](https://doi.org/10.1103/PhysRevLett.81.3599) (1998).

\[38\] J. Dobaczewski *et al.*, [Phys. Rev. C **63**, 024308](https://doi.org/10.1103/PhysRevC.63.024308) (2001).

\[39\] T. Duguet, P. Bonche, P.-H. Heenen, and J. Meyer, [Phys. Rev. C **65**, 014311](https://doi.org/10.1103/PhysRevC.65.014311) (2002).

\[40\] S. A. Changizi, C. Qi, and R. Wyss, [Nucl. Phys. A **940**, 210](https://doi.org/10.1016/j.nuclphysa.2015.04.010) (2015).

\[41\] Yu. A. Litvinov *et al.*, [Phys. Rev. Lett. **95**, 042501](https://doi.org/10.1103/PhysRevLett.95.042501) (2005).

\[42\] G. F. Bertsch *et al.*, [Phys. Rev. C **79**, 034306](https://doi.org/10.1103/PhysRevC.79.034306) (2009).

\[43\] D. Hove, A. S. Jensen, and K. Riisager, [Phys. Rev. C **88**, 064329](https://doi.org/10.1103/PhysRevC.88.064329) (2013).

\[44\] J. Hakala *et al.*, [Phys. Rev. Lett. **109**, 032501](https://doi.org/10.1103/PhysRevLett.109.032501) (2012).

\[45\] L. Coraggio, A. Covello, A. Gargano, and N. Itaco, [Phys. Rev. C **88**, 041304(R)](https://doi.org/10.1103/PhysRevC.88.041304) (2013).

\[46\] M. Vilen *et al.*, [Phys. Rev. Lett. **120**, 262701](https://doi.org/10.1103/PhysRevLett.120.262701) (2018).

\[47\] P. Vogel *et al.*, [Phys. Lett. B **139**, 227](https://doi.org/10.1016/0370-2693(84)91068-2) (1984).

\[48\] J.-Y. Zhang, R. F. Casten, and D. S. Brenner, [Phys. Lett. B **227**, 1](https://doi.org/10.1016/0370-2693(89)91273-2) (1989).

\[49\] R. B. Cakirli, D. S. Brenner, R. F. Casten, and E. A. Millman, [Phys. Rev. Lett. **94**, 092501](https://doi.org/10.1103/PhysRevLett.94.092501) (2005), [**95**, 119903(E)](https://doi.org/10.1103/PhysRevLett.95.119903) (2005).

\[50\] D. S. Brenner, R. B. Cakirli, and R. F. Casten, [Phys. Rev. C **73**, 034315](https://doi.org/10.1103/PhysRevC.73.034315) (2006).

\[51\] M. Stoitsov *et al.*, [Phys. Rev. Lett. **98**, 132502](https://doi.org/10.1103/PhysRevLett.98.132502) (2007).

\[52\] P. Van Isacker, D. D. Warner, and D. S. Brenner, [Phys. Rev. Lett. **74**, 4607](https://doi.org/10.1103/PhysRevLett.74.4607) (1995).

\[53\] W. Satuła *et al.*, [Phys. Lett. B **407**, 103](https://doi.org/10.1016/S0370-2693(97)00711-9) (1997).

\[54\] C. Qi, [Phys. Lett. B **717**, 436](https://doi.org/10.1016/j.physletb.2012.10.011) (2012).

\[55\] Y. P. Wang *et al.*, [Phys. Rev. Lett. **132**, 232501](https://doi.org/10.1103/PhysRevLett.132.232501) (2024).

\[56\] I. Mardor *et al.*, [Phys. Rev. C **103**, 034319](https://doi.org/10.1103/PhysRevC.103.034319) (2021).

\[57\] C. L. Brown *et al.*, [arXiv:2603.08908](https://arxiv.org/abs/2603.08908) \[nucl-ex\] (2026).

\[58\] Y. Y. Cheng, Y. M. Zhao, and A. Arima, [Phys. Rev. C **91**, 024314](https://doi.org/10.1103/PhysRevC.91.024314) (2015).

\[59\] G. T. Garvey and I. Kelson, [Phys. Rev. Lett. **16**, 197](https://doi.org/10.1103/PhysRevLett.16.197) (1966).

\[60\] G. T. Garvey *et al.*, [Rev. Mod. Phys. **41**, S1](https://doi.org/10.1103/RevModPhys.41.S1) (1969).

\[61\] J. Barea, A. Frank, J. G. Hirsch, and P. Van Isacker, [Phys. Rev. Lett. **94**, 102501](https://doi.org/10.1103/PhysRevLett.94.102501) (2005).

\[62\] N. Wang, M. Liu, X. Wu, and J. Meng, [Phys. Lett. B **734**, 215](https://doi.org/10.1016/j.physletb.2014.05.049) (2014).

\[63\] S. Goriely, N. Chamel, and J. M. Pearson, [Phys. Rev. C **88**, 061302(R)](https://doi.org/10.1103/PhysRevC.88.061302) (2013).

\[64\] P. Möller, A. J. Sierk, T. Ichikawa, and H. Sagawa, [At. Data Nucl. Data Tables **109--110**, 1](https://doi.org/10.1016/j.adt.2015.10.002) (2016).

\[65\] G. Grams *et al.*, [Eur. Phys. J. A **61**, 35](https://doi.org/10.1140/epja/s10050-025-01503-x) (2025).

\[66\] G. Grams *et al.*, [Phys. Lett. B **879**, 140590](https://doi.org/10.1016/j.physletb.2026.140590) (2026). [arXiv:2601.05968](https://arxiv.org/abs/2601.05968).

\[67\] A. Sobiczewski, Yu. A. Litvinov, and M. Palczewski, [At. Data Nucl. Data Tables **119**, 1](https://doi.org/10.1016/j.adt.2017.05.001) (2018).

\[68\] X.-Y. Qu *et al.*, [Nucl. Sci. Tech. **36**, 231](https://doi.org/10.1007/s41365-025-01821-1) (2025).

\[69\] L. Neufcourt, Y. Cao, W. Nazarewicz, and F. Viens, [Phys. Rev. C **98**, 034318](https://doi.org/10.1103/PhysRevC.98.034318) (2018).

\[70\] L. Neufcourt *et al.*, [Phys. Rev. Lett. **122**, 062502](https://doi.org/10.1103/PhysRevLett.122.062502) (2019).

\[71\] L. Neufcourt *et al.*, [Phys. Rev. C **101**, 044307](https://doi.org/10.1103/PhysRevC.101.044307) (2020).

\[72\] Z. M. Niu *et al.*, [Phys. Rev. C **94**, 054315](https://doi.org/10.1103/PhysRevC.94.054315) (2016).

\[73\] Z. M. Niu and H. Z. Liang, [Phys. Lett. B **778**, 48](https://doi.org/10.1016/j.physletb.2018.01.002) (2018).

\[74\] A. E. Lovell, A. T. Mohan, T. M. Sprouse, and M. R. Mumpower, [Phys. Rev. C **106**, 014305](https://doi.org/10.1103/PhysRevC.106.014305) (2022).

\[75\] M. R. Mumpower, T. M. Sprouse, A. E. Lovell, and A. T. Mohan, [Phys. Rev. C **106**, L021301](https://doi.org/10.1103/PhysRevC.106.L021301) (2022).

\[76\] X.-H. Wu and P. Zhao, [Sci. China Phys. Mech. Astron. **67**, 272011](https://doi.org/10.1007/s11433-023-2342-4) (2024).

\[77\] R. Orford *et al.*, [Phys. Rev. C **102**, 011303(R)](https://doi.org/10.1103/PhysRevC.102.011303) (2020).

\[78\] L. Canete *et al.*, [Phys. Lett. B **853**, 138663](https://doi.org/10.1016/j.physletb.2024.138663) (2024).

\[79\] M. Hukkanen *et al.*, [Phys. Rev. C **107**, 014306](https://doi.org/10.1103/PhysRevC.107.014306) (2023).

\[80\] V. Manea, Ph.D. thesis, CSNSM Orsay, 2014, <https://theses.hal.science/tel-01093204>.

\[81\] A. Jaries *et al.*, [Phys. Rev. Lett. **134**, 042501](https://doi.org/10.1103/PhysRevLett.134.042501) (2025).

\[82\] C. F. von Weizsäcker, [Z. Phys. **96**, 431](https://doi.org/10.1007/BF01337700) (1935).

\[83\] A. Bohr and B. R. Mottelson, [*Nuclear Structure, Vol. I: Single-Particle Motion*](https://cir.nii.ac.jp/crid/1971712334830817292) (W. A. Benjamin, New York, 1969).

\[84\] P. Ring and P. Schuck, [*The Nuclear Many-Body Problem*](https://doi.org/10.1007/978-3-642-61852-9) (Springer, Berlin, 1980).

\[85\] B. S. Ishkhanov *et al.*, [Chin. Phys. C **43**, 014104](https://doi.org/10.1088/1674-1137/43/1/014104) (2019), Eq. (19).

\[86\] G. Audi *et al.*, [Chin. Phys. C **41**, 030001](https://doi.org/10.1088/1674-1137/41/3/030001) (2017).

\[87\] B. Efron, [Ann. Stat. **7**, 1](https://doi.org/10.1214/aos/1176344552) (1979).

\[88\] K. Heyde and J. L. Wood, [Rev. Mod. Phys. **83**, 1467](https://doi.org/10.1103/RevModPhys.83.1467) (2011).

\[89\] B. A. Marsh *et al.*, [Nat. Phys. **14**, 1163](https://doi.org/10.1038/s41567-018-0292-8) (2018).

\[90\] R. Simpson *et al.*, [arXiv:2607.05647](https://arxiv.org/abs/2607.05647) \[nucl-ex\] (2026).

\[91\] S. Rausch *et al.*, [arXiv:2612.07157](https://arxiv.org/abs/2612.07157) \[nucl-ex\] (2026).

\[92\] T.-H. Yeh *et al.*, [arXiv:2608.05476](https://arxiv.org/abs/2608.05476) \[nucl-th\] (2026).

\[93\] H. A. Bethe and R. F. Bacher, [Rev. Mod. Phys. **8**, 82](https://doi.org/10.1103/RevModPhys.8.82) (1936).

\[94\] W. D. Myers and W. J. Swiatecki, [Nucl. Phys. **81**, 1](https://doi.org/10.1016/0029-5582(66)90639-0) (1966).

\[95\] G. Royer, [On the coefficients of the liquid drop model mass formulae and nuclear radii](https://doi.org/10.1016/j.nuclphysa.2008.04.002), Nucl. Phys. A **807**, 105 (2008).

\[96\] G. Röpke, [Equation of state for nuclear matter with correlations and clustering](https://events.ift.uni.wroc.pl/event/68/sessions/30/attachments/111/175/Roepke3Karpacz2021.pdf) (Karpacz, 2021), Bethe--Weizsaecker mass formula.

\[97\] P. Teixeira-Dias, [The semi-empirical mass formula](https://www.pp.rhul.ac.uk/~ptd/TEACHING/PH2510/nuclear-2-d.pdf), PH2510, Royal Holloway, University of London, p. 1.

\[98\] G. Royer and C. Gautier, [Phys. Rev. C **73**, 067302](https://doi.org/10.1103/PhysRevC.73.067302) (2006), [arXiv:nucl-th/0608064](https://arxiv.org/abs/nucl-th/0608064), Eqs. (5) and (7).

\[99\] [*Reference Input Parameter Library RIPL-4, nuclear mass tables provided by S. Goriely*](https://github.com/IAEA-NDS/RIPL-4), IAEA Nuclear Data Section (2024).

\[100\] Z. Ge, [Chart of Nuclides and Periodic Table](https://users.jyu.fi/~zgexy/CoN_PT/), University of Jyväskylä (accessed 18 December 2026).
