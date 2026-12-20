---
abstract: |
  Finite differences of nuclear masses, such as separation energies,
  shell gaps, odd--even staggering (OES) indicators and double
  differences, carry most of what precision mass measurements tell us
  about nuclear structure, but each established indicator mixes several
  effects. We propose a set of linear mass filters with exact kernels,
  frequency responses and propagated uncertainties that separates them:
  an OES-free shell-curvature filter $K$, a curvature-free OES gradient
  $\bar{A}$ whose kernel is exactly orthogonal to that of $K$, the OES
  curvature $G_{\mathrm{OES}}$, and the odd-nucleon contrast $C_\Delta$,
  which we show to be a unit-step mixed fourth difference of the mass
  surface. On exact test surfaces the new filters remove any constant
  staggering and smooth backgrounds up to second to fourth order,
  whereas $\Delta^{(3)}$, $\Delta^{(5)}$ and $\delta_{2n}$ retain the
  pairing gap or the curvature of the mass surface; $C_\Delta$ is blind
  to the smooth proton--neutron term measured by $\delta V_{pn}$, and on
  the data the two are uncorrelated. Applied to the 3723 ground states
  of AME2026 and to the newest tables of four model families (WS4,
  HFB-27, FRDM-2012 and BSkG4), the established indicators are
  reproduced equally well by every model (explained variance
  0.90--0.98), whereas the new filters separate the models
  ($-$`<!-- -->`{=html}0.69 to 0.80). The new filters show (i) a rise of
  $\Delta^{(3)}$ beyond six of seven major closures, significant at 95%
  for every averaging window; (ii) a model hierarchy in which shell
  curvature is reproduced best and the odd-nucleon contrast worst; (iii)
  a weak but robust anticorrelation of $K$ and $\bar{A}$ away from
  closures (Spearman $-$`<!-- -->`{=html}0.32, 95% interval
  $-$`<!-- -->`{=html}0.39 to $-$`<!-- -->`{=html}0.26), strongest at
  shape transitions and reproduced by HFB-27 and BSkG4 but not by WS4;
  and (iv) a deep odd-proton quench of the neutron OES next to
  $^{132}$Sn and $^{208}$Pb that recovers within a few neutrons, now
  measured in Sb as well as in Bi. Across AME2016, AME2020 and AME2026
  the largest filter changes trace to ground-state and isomer
  assignments; three values with new AME2026 inputs depart from both the
  old systematics and all four models in the same direction, two of them
  at $N-Z=2$.
author:
- |
  Zhuang Ge\
  Department of Physics, University of Jyväskylä, Finland\
  Version 3, 17 December 2026 -- primary data AME2026; models WS4,
  HFB-27, FRDM-2012, BSkG4
title: |
  **Private technical report**\
  Separating shell curvature from odd--even staggering with orthogonal
  mass filters:\
  the nuclear chart in AME2026\
  Extended version
---
# Which interval does a box represent?

**Private technical report v3 • Update of 20 December 2026**

Figure 11 of the current paper assigns the correct numerical values to the plotted boxes. Both captions advance the gap interval by one neutron. At $x=90.5$ the plotted change runs from 89 to 90. The change from 90 to 91 belongs at $x=91.5$. Keep the filter definition and correct the captions. Moving the data would break the connection to the other figures.

## Two midpoints arise from the same calculation

At fixed $Z$, let $m_j$ be the mass excess in keV and $S_j$ the two-neutron separation energy. The neutron rest-mass contribution is constant along the chain and cancels in the difference. Define $g_j$ as the empirical two-neutron shell gap. Then

$$S_j=m_{j-2}-m_j+\mathrm{const.},\qquad g_j=S_j-S_{j+2}=m_{j-2}-2m_j+m_{j+2}.$$

The paper labels the sum of residuals at $N$ and $N+1$ by their midpoint $x$. Substitution of $R_j=S_j-(S_{j-1}+S_{j+1})/2$ gives

$$2K(x)=2(R_N+R_{N+1})=S_N+S_{N+1}-S_{N-1}-S_{N+2}=g_N-g_{N-1}.$$

The two gaps are centred at $N-1$ and $N$. Their midpoint is $N-1/2=x-1$, also the midpoint of the six input masses from $N-3$ through $N+2$. For the box at 90.5, the residual indices are 90 and 91, the gap indices are 89 and 90, and the masses run from 87 through 92. A comparison with spectroscopy must specify which coordinate it uses.

## A sign check in barium

For Ba, $g_{89}=800.913$ and $g_{90}=417.661$ keV. Half their difference is $-191.626$ keV. The gap decreases but stays positive. At the next box the difference is $(257.614-417.661)/2=-80.0235$ keV. Following the old caption there would give $(333.753-257.614)/2=+38.0695$ keV, reversing the sign.

These are the original AME2026 inputs. The JYFLTRAP substitutions discussed in Fig. 10 answer a different question. In particular, the substituted result of about $-170$ keV at 90.5 must be kept separate.




# Reading the corrected plate

![Figure 11 with explicit cell centres](K90_centres.png)

**Figure 11, proposed replacement.** Local changes of the two-neutron gap in 13 chains from Xe to Dy. The columns in (a) and cells in (b) show $K$ on one linear colour scale. Numbers in (b) give keV rounded to the nearest integer. Hatching marks the 13 incomplete mass sets. Outlines select Ba and Sm for (c) and (d), where the error bars use diagonal mass variances. Dashed lines at $x=90$ mark the boundary between 89.5 and 90.5.

## How large is the indexing error?

With the same 11 columns and 13 chains, 117 cells have a neighbour to the right. Reading the old caption literally substitutes that neighbour for the intended value. This reverses 41 central signs. The largest absolute change is 790.6 keV in Pm at 89.5, from $-304.3795$ to $+486.2205$ keV. The comparisons share masses, so the count is descriptive.

The values run from $-494.792$ keV in Pm at 88.5 to $+508.4715$ keV in Eu at 90.5. The old colour bar stopped labelling ticks at 500 keV in magnitude, although its endpoints were $\pm520$ keV. The new plate labels the endpoints and centres. The original signed heights and colours are retained.




# What the sign change establishes

At 90.5 all six central estimates from Xe through Pr are negative and all seven from Nd through Dy are positive. Pr gives $-46.945\pm22.336$ keV using diagonal uncertainties. The central sign pattern alone cannot locate a sharp boundary in nuclear structure.

## Two adjacent boxes share a gap

For Sm, the successive gaps at 88, 89 and 90 are $4.761$, $-542.124$ and $18.416$ keV. The minimum at 89 produces $K(89.5)=-273.4425$ and $K(90.5)=+280.270$ keV. Adding the two boxes eliminates the common gap. In keV,

$$D=g_{90}-g_{88}=2[K(89.5)+K(90.5)]=-m_{86}+3m_{88}-3m_{90}+m_{92}.$$

For Sm this gives $+13.655\pm3.869$ keV with diagonal variances, or $\pm1.740$ keV with the archived covariance block. The recovered gap is close to its starting value on the scale of the 547 keV excursion, yet the difference from zero is resolved under either error model. For Ba, $D=-416.518\pm18.883$ keV with diagonal errors. The contrast is physical even though the indexing issue is purely descriptive.

## Propagation and coverage

In increasing neutron order the mass coefficients for one box are $w=(-1,1,2,-2,-1,1)/2$. For a mass covariance matrix $C$, use $u^2=w^\mathsf{T}Cw$. The diagonal approximation replaces this expression by $\sum_i w_i^2 u_i^2$. Adjacent boxes reuse masses even in that approximation. Use the four coefficients of $D$ before propagation.

The archived blocks support 44 of 130 individual boxes and seven of 13 even-gap differences. For Sm the uncertainties at 89.5 and 90.5 change from 1.511 and 1.505 to 0.452 and 0.752 keV. For Ba at 90.5 only the diagonal estimate of 8.425 keV is quoted. A blank covariance entry indicates incomplete coverage.

## Scope of the update

The reference is OES\_202612 at commit e5b58e2, English p. 28 and Chinese p. 26. The files centres.csv and shift\_test.csv give the cell and neighbour checks. The accompanying fact check records the tests on both PDFs and submission archives. The extended report of 17 December follows with its own numbering and original results. Its figure numbers and validation totals apply to that earlier manuscript.


---


-   [[1]{.toc-section-number} Introduction](#sec:intro){#toc-sec:intro}
-   [[2]{.toc-section-number} Theory: exact kernels and their
    meaning](#sec:theory){#toc-sec:theory}
    -   [[2.1]{.toc-section-number}
        Conventions](#conventions){#toc-conventions}
    -   [[2.2]{.toc-section-number} The kernel of $R_n$ is a central
        third
        derivative](#the-kernel-of-r_n-is-a-central-third-derivative){#toc-the-kernel-of-r_n-is-a-central-third-derivative}
    -   [[2.3]{.toc-section-number} Identity with the three-point
        indicator](#identity-with-the-three-point-indicator){#toc-identity-with-the-three-point-indicator}
    -   [[2.4]{.toc-section-number} Frequency
        response](#frequency-response){#toc-frequency-response}
    -   [[2.5]{.toc-section-number} Separating shell curvature from
        odd--even
        gradient](#separating-shell-curvature-from-oddeven-gradient){#toc-separating-shell-curvature-from-oddeven-gradient}
    -   [[2.6]{.toc-section-number} The parity-balanced window
        $G_{\mathrm{OES}}$](#the-parity-balanced-window-g_mathrmoes){#toc-the-parity-balanced-window-g_mathrmoes}
    -   [[2.7]{.toc-section-number} Odd-nucleon quenching and its
        gradient](#odd-nucleon-quenching-and-its-gradient){#toc-odd-nucleon-quenching-and-its-gradient}
    -   [[2.8]{.toc-section-number} Proton
        analogues](#proton-analogues){#toc-proton-analogues}
    -   [[2.9]{.toc-section-number} Further exact
        identities](#sec:identities){#toc-sec:identities}
    -   [[2.10]{.toc-section-number}
        Uncertainties](#uncertainties){#toc-uncertainties}
-   [[3]{.toc-section-number} Data and
    methods](#sec:data){#toc-sec:data}
    -   [[3.1]{.toc-section-number} Analysis
        workflow](#sec:workflow){#toc-sec:workflow}
    -   [[3.2]{.toc-section-number} Data, models and statistical
        methods](#sec:datamodels){#toc-sec:datamodels}
-   [[4]{.toc-section-number} Comparison with established mass
    filters](#sec:compare){#toc-sec:compare}
    -   [[4.1]{.toc-section-number} Test
        protocol](#test-protocol){#toc-test-protocol}
    -   [[4.2]{.toc-section-number} What the established filters
        measure](#what-the-established-filters-measure){#toc-what-the-established-filters-measure}
    -   [[4.3]{.toc-section-number} What the new filters
        add](#what-the-new-filters-add){#toc-what-the-new-filters-add}
    -   [[4.4]{.toc-section-number} Discrimination between
        models](#discrimination-between-models){#toc-discrimination-between-models}
-   [[5]{.toc-section-number} Results on
    AME2026](#sec:results){#toc-sec:results}
    -   [[5.1]{.toc-section-number} Chart
        maps](#chart-maps){#toc-chart-maps}
    -   [[5.2]{.toc-section-number} Mass dependence and a smooth pairing
        law](#mass-dependence-and-a-smooth-pairing-law){#toc-mass-dependence-and-a-smooth-pairing-law}
    -   [[5.3]{.toc-section-number} $\Delta^{(3)}$ rises beyond six of
        seven closures](#sec:post){#toc-sec:post}
    -   [[5.4]{.toc-section-number} A hierarchy of model
        failure](#a-hierarchy-of-model-failure){#toc-a-hierarchy-of-model-failure}
    -   [[5.5]{.toc-section-number} Shell curvature and odd--even
        gradient: a weak, robust anticorrelation](#sec:KA){#toc-sec:KA}
    -   [[5.6]{.toc-section-number} Odd-nucleon quenching deepens next
        to doubly magic nuclei](#sec:quench){#toc-sec:quench}
    -   [[5.7]{.toc-section-number} Where do all four models miss
        together?](#where-do-all-four-models-miss-together){#toc-where-do-all-four-models-miss-together}
-   [[6]{.toc-section-number} What the new mass inputs
    change](#sec:editions){#toc-sec:editions}
    -   [[6.1]{.toc-section-number} Overview](#overview){#toc-overview}
    -   [[6.2]{.toc-section-number} A signal that was a state
        assignment:
        $^{162}$Tb](#a-signal-that-was-a-state-assignment-162tb){#toc-a-signal-that-was-a-state-assignment-162tb}
    -   [[6.3]{.toc-section-number} The largest revisions are
        assignments
        too](#the-largest-revisions-are-assignments-too){#toc-the-largest-revisions-are-assignments-too}
    -   [[6.4]{.toc-section-number} The AME2026 screen and its
        drivers](#the-ame2026-screen-and-its-drivers){#toc-the-ame2026-screen-and-its-drivers}
    -   [[6.5]{.toc-section-number} Candidates for structure missing
        from the
        models](#candidates-for-structure-missing-from-the-models){#toc-candidates-for-structure-missing-from-the-models}
-   [[7]{.toc-section-number} Discussion: possible new physics and how
    to test it](#sec:discussion){#toc-sec:discussion}
-   [[8]{.toc-section-number} Conclusions and
    outlook](#sec:conclusions){#toc-sec:conclusions}
-   [[9]{.toc-section-number} Derivations](#app:proofs){#toc-app:proofs}
    -   [[9.1]{.toc-section-number} Kernel of
        $R_n$](#app:kernel){#toc-app:kernel}
    -   [[9.2]{.toc-section-number} Taylor
        expansion](#app:taylor){#toc-app:taylor}
    -   [[9.3]{.toc-section-number} Identity and sum
        rule](#identity-and-sum-rule){#toc-identity-and-sum-rule}
    -   [[9.4]{.toc-section-number}
        Decomposition](#app:decomp){#toc-app:decomp}
    -   [[9.5]{.toc-section-number} Orthogonality of $K$ and
        $\bar{A}$](#app:ortho){#toc-app:ortho}
    -   [[9.6]{.toc-section-number} $G_{\mathrm{OES}}$ as curvature of
        $\Delta^{(3)}$](#g_mathrmoes-as-curvature-of-delta3){#toc-g_mathrmoes-as-curvature-of-delta3}
    -   [[9.7]{.toc-section-number} Odd-nucleon
        contrast](#odd-nucleon-contrast){#toc-odd-nucleon-contrast}
    -   [[9.8]{.toc-section-number} Proofs of the further
        identities](#app:newproofs){#toc-app:newproofs}
-   [[10]{.toc-section-number}
    Validation](#app:validation){#toc-app:validation}
-   [[11]{.toc-section-number} Code, reproducibility and how to rebuild
    everything](#app:code){#toc-app:code}
-   [[12]{.toc-section-number} About this private
    report](#app:private){#toc-app:private}
-   [[13]{.toc-section-number} Data provenance and
    readers](#data-provenance-and-readers){#toc-data-provenance-and-readers}
-   [[14]{.toc-section-number} Identity
    tests](#identity-tests){#toc-identity-tests}
-   [[15]{.toc-section-number} All fact checks on
    AME2026](#app:fc26){#toc-app:fc26}
-   [[16]{.toc-section-number} All fact checks on
    AME2020](#app:fc20){#toc-app:fc20}
-   [[17]{.toc-section-number} Figure layout
    audit](#figure-layout-audit){#toc-figure-layout-audit}
-   [[18]{.toc-section-number} Shell curvature versus odd--even
    gradient: all
    diagnostics](#shell-curvature-versus-oddeven-gradient-all-diagnostics){#toc-shell-curvature-versus-oddeven-gradient-all-diagnostics}
-   [[19]{.toc-section-number} Pairing-law fits with bootstrap
    intervals](#pairing-law-fits-with-bootstrap-intervals){#toc-pairing-law-fits-with-bootstrap-intervals}
-   [[20]{.toc-section-number} Residual rms of $R^\mathrm{OES}_n$ by
    mass
    range](#residual-rms-of-rmathrmoes_n-by-mass-range){#toc-residual-rms-of-rmathrmoes_n-by-mass-range}
-   [[21]{.toc-section-number} Edition comparisons in
    full](#edition-comparisons-in-full){#toc-edition-comparisons-in-full}
    -   [[21.1]{.toc-section-number} AME2016 $\to$
        AME2020](#ame2016-to-ame2020){#toc-ame2016-to-ame2020}
    -   [[21.2]{.toc-section-number} AME2020 $\to$
        AME2026](#ame2020-to-ame2026){#toc-ame2020-to-ame2026}
-   [[22]{.toc-section-number} Comparison with established filters:
    complete
    tables](#comparison-with-established-filters-complete-tables){#toc-comparison-with-established-filters-complete-tables}
-   [[23]{.toc-section-number} Literature and thesis survey
    (verification
    record)](#literature-and-thesis-survey-verification-record){#toc-literature-and-thesis-survey-verification-record}
    -   [Literature survey: linear mass filters (OES, S2n curvature,
        δV_pn, odd-nucleon
        quenching)](#literature-survey-linear-mass-filters-oes-s2n-curvature-ux3b4v_pn-odd-nucleon-quenching){#toc-literature-survey-linear-mass-filters-oes-s2n-curvature-ux3b4v_pn-odd-nucleon-quenching}
    -   [How this list was made and what "verified"
        means](#how-this-list-was-made-and-what-verified-means){#toc-how-this-list-was-made-and-what-verified-means}
    -   [1. Odd--even staggering and pairing gaps from
        masses](#oddeven-staggering-and-pairing-gaps-from-masses){#toc-oddeven-staggering-and-pairing-gaps-from-masses}
    -   [2. Proton--neutron interaction indicators (δV_pn) and odd--odd
        differences](#protonneutron-interaction-indicators-ux3b4v_pn-and-oddodd-differences){#toc-protonneutron-interaction-indicators-ux3b4v_pn-and-oddodd-differences}
    -   [3. Shell gaps, S2n derivatives and
        reviews](#shell-gaps-s2n-derivatives-and-reviews){#toc-shell-gaps-s2n-derivatives-and-reviews}
    -   [4. Local mass relations, Garvey--Kelson and Wigner
        energy](#local-mass-relations-garveykelson-and-wigner-energy){#toc-local-mass-relations-garveykelson-and-wigner-energy}
    -   [5. Global mass models and model comparisons on derived
        quantities](#global-mass-models-and-model-comparisons-on-derived-quantities){#toc-global-mass-models-and-model-comparisons-on-derived-quantities}
    -   [6. Precision mass measurements in the regions
        discussed](#precision-mass-measurements-in-the-regions-discussed){#toc-precision-mass-measurements-in-the-regions-discussed}
    -   [7. Mass evaluations and isomer / ground-state
        assignment](#mass-evaluations-and-isomer-ground-state-assignment){#toc-mass-evaluations-and-isomer-ground-state-assignment}
    -   [8. Theses](#theses){#toc-theses}
    -   [Unverified items (not in
        `literature.bib`)](#unverified-items-not-in-literature.bib){#toc-unverified-items-not-in-literature.bib}
    -   [Ten items most important for the
        introduction](#ten-items-most-important-for-the-introduction){#toc-ten-items-most-important-for-the-introduction}
-   [[24]{.toc-section-number} All figures on AME2020 (for
    comparison)](#all-figures-on-ame2020-for-comparison){#toc-all-figures-on-ame2020-for-comparison}
-   [[25]{.toc-section-number} Citation
    verification](#citation-verification){#toc-citation-verification}
-   [[26]{.toc-section-number} Corrections and changes relative to
    version
    2](#corrections-and-changes-relative-to-version-2){#toc-corrections-and-changes-relative-to-version-2}
-   [[27]{.toc-section-number} Every numerical
    macro](#every-numerical-macro){#toc-every-numerical-macro}
-   [[28]{.toc-section-number} Software
    manual](#software-manual){#toc-software-manual}
    -   [1. What the toolkit
        does](#what-the-toolkit-does){#toc-what-the-toolkit-does}
    -   [2. Quick start](#quick-start){#toc-quick-start}
    -   [3. Data](#data){#toc-data}
    -   [3.1 A new mass
        evaluation](#a-new-mass-evaluation){#toc-a-new-mass-evaluation}
    -   [4. The package `oes`](#the-package-oes){#toc-the-package-oes}
    -   [4.1 `oes/data.py`](#oesdata.py){#toc-oesdata.py}
    -   [4.2 `oes/filters.py`](#oesfilters.py){#toc-oesfilters.py}
    -   [4.3 `oes/stats.py`](#oesstats.py){#toc-oesstats.py}
    -   [4.4 `oes/plotstyle.py` and
        `oes/layoutcheck.py`](#oesplotstyle.py-and-oeslayoutcheck.py){#toc-oesplotstyle.py-and-oeslayoutcheck.py}
    -   [5. Analysis scripts and their
        outputs](#analysis-scripts-and-their-outputs){#toc-analysis-scripts-and-their-outputs}
    -   [6. Figures](#figures){#toc-figures}
    -   [7. Statistics
        conventions](#statistics-conventions){#toc-statistics-conventions}
    -   [8. Tests and checks](#tests-and-checks){#toc-tests-and-checks}
    -   [9. Troubleshooting](#troubleshooting){#toc-troubleshooting}
    -   [10. Provenance and
        versions](#provenance-and-versions){#toc-provenance-and-versions}
-   [References](#references){#toc-references}

::: center
:::

**Keywords:** nuclear masses; odd--even staggering; pairing; shell
structure; mass filters; proton--neutron interaction; atomic mass
evaluation AME2026; global mass models; isomers.

::: keybox
Highlights

-   Exact kernels, frequency responses and uncertainties for a set of
    mass filters, including an orthogonal pair that separates shell
    curvature ($K$) from the odd--even gradient ($\bar{A}$).

-   Against $\Delta^{(3,4,5)}$, $\delta_{2n}$ and $\delta V_{pn}$ on
    exact test surfaces and on data: the new filters remove the
    staggering exactly, and they separate four global models that the
    established indicators cannot.

-   A chart-wide survey of 3723 AME2026 ground states against WS4,
    HFB-27, FRDM-2012 and BSkG4.

-   $\Delta^{(3)}$ rises beyond six of seven major closures; models
    reproduce shell curvature best and the odd-nucleon contrast worst.

-   The odd-proton quench next to $^{132}$Sn and $^{208}$Pb recovers
    within a few neutrons, now in Sb as in Bi.

-   Between AME2016, AME2020 and AME2026 the largest filter changes come
    from ground-state and isomer assignments.
:::

# Introduction {#sec:intro}

Penning-trap, storage-ring and multi-reflection time-of-flight
spectrometers now measure the masses of short-lived nuclei to a few
keV \[1, 2, 3, 4\]. The atomic mass evaluations collect these inputs
into one consistent table: AME2020 \[5, 6, 7\] and, since 2026,
AME2026 \[8, 9, 10\]. Most structural conclusions are not drawn from the
masses themselves, however, but from their finite differences.
Two-nucleon separation energies and their differences reveal shell
closures and their evolution far from stability \[1, 11, 12\]. Recent
examples are the $N=32$ closure in calcium \[13\], the $N=50$ gap
towards $^{78}$Ni \[14\], the $N=82$ gap below $Z=50$ \[15, 16, 17\] and
the $N=126$ gap below $^{208}$Pb \[18\].

#### Odd--even staggering.

Odd--even staggering (OES) indicators measure pairing. The three-, four-
and five-point formulas $\Delta^{(3,4,5)}$ \[19, 20\] are the most
common. It has long been known that the OES is not a pure pairing
quantity: it also contains a mean-field contribution set by the
single-particle level spacing and by deformation \[21, 22, 23\].
Dobaczewski *et al.* therefore introduced combinations of binding
energies, which they called filters, that estimate the pairing strength
and the level spacing separately \[22\]. Bender *et al.* compared the
three-, four- and five-point gaps with pairing matrix elements from
mean-field models and found the five-point gap the most robust \[20\].
Changizi *et al.* found that a suitably centred three-point formula is
the best measure of neutron pairing in even-$N$ nuclei \[24\]. The OES
has been studied across the chart, including its isospin dependence, and
against global models \[25, 26, 27\], and new masses keep showing where
models fail. JYFLTRAP measurements beyond $^{132}$Sn found that the
neutron OES drops sharply across $N=82$, with a proton-number dependence
that the global models of the time did not explain \[28\]; shell-model
calculations later reproduced the trend \[29\]. In the rare earths, the
neutron pairing obtained from masses is weaker than mass models
predict \[30\].

#### Double differences and local mass relations.

Double differences across $N$ and $Z$ measure the interaction of the
last protons and neutrons. The indicator $\delta V_{pn}$ \[31\] has been
mapped across the chart \[32, 33\] and compared with density-functional
theory \[34\]. It is dominated by the monopole interaction except near
$N=Z$, where isovector proton--neutron pairing and the Wigner energy
enter \[35, 36, 37\]. Along $N=Z$, $\delta V_{pn}$ splits between
odd--odd and even--even nuclei \[38\], and the enhancement seen in
odd--odd $N=Z$ nuclei fades within two units of $N-Z$ \[39\]. An
anomalous proton--neutron interaction has recently been reported in
neutron-rich Yb \[40\]. Local mass relations of the Garvey--Kelson
type \[41, 42\] are linear combinations built to annihilate
independent-particle terms, and their small residuals have been used to
bound the unpredictable part of the binding energy \[43\].

#### Mass models.

Global models reproduce the known masses with root-mean-square
deviations of 0.3--0.6 MeV (WS4 \[44\], HFB-27 \[45\], FRDM-2012 \[46\]
and BSkG4 \[47\]; the newest member of the BSkG family is BSkG5 \[48\]).
They are compared mostly on masses \[49, 50\] or on separation energies,
including Bayesian model averaging \[51, 52, 53\]. Statistical and
machine-learning corrections, some with explicit pairing and shell
terms, have lowered the mass residuals further \[54, 55, 56, 57\], and
principal components of the differences between models have been
analysed \[58\]. In all these comparisons, however, the
structure-carrying part of the mass surface is a small fraction of the
residuals that are minimised.

#### Open problems.

Three issues limit how far mass differences can be read as structure.

1.  Each established indicator is designed for one quantity, but its
    kernel also responds to others. At a closure, $\Delta^{(3)}$
    responds to the shell gap. $\delta_{2n}$ carries the smooth
    curvature of the mass surface. Two indicators used side by side
    share masses, and therefore share noise.

2.  Mass-measurement papers usually show filter values along a few
    chains, without the chart-wide context or the uncertainties that
    correlated filter values require.

3.  A change of a filter between mass evaluations can come from new
    structure or from a changed ground-state or isomer assignment \[59,
    60, 61\]. The two are rarely separated.

Doctoral work at the trap facilities has studied pairing and quadrupole
correlations from masses \[62\] and extended the measured region far
from stability, for example in the rare earths \[63\].

#### This work.

We build on the established filters. Starting from the curvature
residual of $S_{2n}$, we

1.  derive exact kernels, frequency responses and identities for a set
    of filters that separate shell curvature ($K$), the gradient
    ($\bar{A}$) and curvature ($G_{\mathrm{OES}}$) of the OES, and the
    odd-nucleon contrast ($C_\Delta$, $C$), with propagated
    uncertainties (Sec. 2);

2.  compare them quantitatively with $\Delta^{(3,4,5)}$, $\delta_{2n}$
    and $\delta V_{pn}$ on exact test surfaces and on data (Sec. 4);

3.  evaluate all filters on AME2026 and on the newest tables of four
    model families, with confidence intervals from resampling whole
    chains (Secs. 3 and 5);

4.  compare AME2016, AME2020 and AME2026 to find out what the new mass
    inputs change (Sec. 6);

5.  state the resulting hypotheses and the measurements that would test
    them (Sec. 7).

The accompanying code produces every number, table and figure, and each
quantitative statement has been checked independently. The filters can
be added directly to the CoN_PT chart of nuclides \[64\].

# Theory: exact kernels and their meaning {#sec:theory}

## Conventions

$\mathrm{ME}(Z,N)$ is the atomic mass excess (keV) and
$B(Z,N)=Z\,\mathrm{ME}({}^1\mathrm{H})+N\,\mathrm{ME}(n)-\mathrm{ME}(Z,N)$.
Along an isotopic chain we suppress $Z$. The definitions follow
CoN_PT \[64\]: $$\begin{aligned}
S_{2n}(N) &= \mathrm{ME}(N-2)+2\mathrm{ME}(n)-\mathrm{ME}(N), \tag{1}\\
D(N) &= \mathrm{ME}(N+1)-2\mathrm{ME}(N)+\mathrm{ME}(N-1), \\
\Delta^{(3)}(N) &= \tfrac{1}{2}(-1)^N D(N), \tag{2}\\
R_n(N) &= S_{2n}(N)-\tfrac{1}{2}\left[S_{2n}(N-1)+S_{2n}(N+1)\right], \\
R^{\mathrm{OES}}_n(N) &= (-1)^N R_n(N). \tag{3}
\end{aligned}$$ Every filter $F$ below is linear,
$F(Z,N)=\sum_k w_k\,\mathrm{ME}(Z+\delta z_k,N+\delta n_k)$; its
*kernel* $\{w_k\}$ fixes its value on any mass table, its uncertainty
and the list of masses it uses.

## The kernel of $R_n$ is a central third derivative

Inserting Eq. (1) into Eq. (3), the $\mathrm{ME}(n)$ terms cancel and
$\mathrm{ME}(N-1)$ drops out: $$\begin{aligned}
R_n(N)&=\tfrac{1}{2}\big[\mathrm{ME}(N{+}1)-2\mathrm{ME}(N)\\
&\qquad+2\mathrm{ME}(N{-}2)-\mathrm{ME}(N{-}3)\big]\\
&=\tfrac{1}{2}\left[D(N)-D(N-2)\right].
\tag{4}
\end{aligned}$$ Relative to $N-1$ the weights
$(+\tfrac{1}{2},-1,+1,-\tfrac{1}{2})$ sit at offsets $(+2,+1,-1,-2)$ and
are antisymmetric, so every even moment vanishes about $N-1$. The odd
moments are $\sum w j^3=6$ and $\sum w j^5=30$, so a Taylor expansion
gives (App. A.2)
$$R_n(N)=\mathrm{ME}'''(N-1)+\tfrac{1}{4}\mathrm{ME}^{(5)}(N-1)+\mathcal{O}(\mathrm{ME}^{(7)}).
\tag{5}$$ Equation (4) is therefore the textbook second-order
central-difference stencil of $d^3\mathrm{ME}/dN^3$. Two consequences
follow: any quadratic background gives exactly zero, and so does any
odd--even term of constant amplitude, $(-1)^N a$, because
$\sum_j w_j(-1)^j=0$.

## Identity with the three-point indicator

Multiplying Eq. (4) by $(-1)^N=(-1)^{N-2}$:
$$\boxed{\;R^{\mathrm{OES}}_n(N)=\Delta^{(3)}(N)-\Delta^{(3)}(N-2)\;}
\tag{6}$$ $R^{\mathrm{OES}}$ is the same-parity gradient of
$\Delta^{(3)}$ over two neutrons. It is exactly as close to the pairing
gap as $\Delta^{(3)}$ is, and no closer. A large or rising
$R^{\mathrm{OES}}$ means that $\Delta^{(3)}$ changes quickly with $N$,
not that the staggering is large. Summing Eq. (6) gives the telescoping
sum rule
$$\sum_{k=1}^{m}R^{\mathrm{OES}}_n(N+2k)=\Delta^{(3)}(N+2m)-\Delta^{(3)}(N),
\tag{7}$$ which ties any average of $R^{\mathrm{OES}}$ along a
same-parity subsequence to the end-point values of $\Delta^{(3)}$. Both
relations hold on the full AME2026 table to float round-off (maximum
deviations 7e-12 and 7e-12 keV; the kernel form agrees with the $S_{2n}$
definition to 1e-11 keV).

The parity of $N$ matters physically. At odd $N$, $\Delta^{(3)}$ is
dominated by pairing; at even $N$ it also contains about half the
single-particle level spacing at the Fermi surface \[21\].
$R^{\mathrm{OES}}$ at odd $N$ therefore tracks changes of the pairing
gap, while at even $N$ it also tracks changes of the level density.
Comparing the two subsequences is a physics test, not a consistency
check.

## Frequency response

For a kernel $\{w_j\}$ along $N$ the response to
$\mathrm{ME}\propto e^{ikN}$ is $H(k)=\sum_j w_j e^{ikj}$. For the
second difference and for $R_n$ (centred at $N-1$), $$\begin{aligned}
|H_D(k)|&=4\sin^2\tfrac{k}{2},\\
|H_R(k)|&=2|\sin k|\,(1-\cos k)=4|\sin k|\sin^2\tfrac{k}{2}.
\end{aligned}$$ At small $k$, $|H_D|\simeq k^2$ and $|H_R|\simeq k^3$;
at $k=\pi$ (a pure odd--even pattern) $|H_D|=4$ while $|H_R|=0$
(Fig. 1). Writing the staggering part as $(-1)^N a(N)$ moves its
spectrum to $k=\pi+q$, where
$|H_R(\pi+q)|=4|\sin q|\cos^2(q/2)\simeq4q$: in the "staggering frame"
$R_n$ acts as a first derivative of the amplitude, which is Eq. (6)
again.

![**Figure 1.** (a) Kernel weights on $\mathrm{ME}(N+j)$ for
$\Delta^{(3)}$, $R_n$, $K$, $\bar{A}$ and $G_{\mathrm{OES}}$ (odd $N$ or
$N_0$; weights of $\Delta^{(3)}$, $\bar{A}$ and $G_{\mathrm{OES}}$ flip
sign for even parity). (b) Frequency response $|H(k)|$ for smooth input.
Low-$k$ slopes give the order of background rejection
($\Delta^{(3)}\propto k^2$, $R_n,K\propto k^3$, $\bar{A}\propto k^4$,
$G_{\mathrm{OES}}\propto k^5$); all filters except $\Delta^{(3)}$ vanish
at $k=\pi$, i.e. they are blind to staggering of constant
size.](./figures/fig1_kernels.png){#fig:kernels width="\\textwidth"}

## Separating shell curvature from odd--even gradient

Write $S_{2n}(N)=g(N)+(-1)^N A(N)$ with smooth background $g$ and
staggering amplitude $A$. Then (App. A.4)
$$R^{\mathrm{OES}}_n(N)=A_N+\tfrac{1}{2}(A_{N-1}+A_{N+1})-\tfrac{1}{2}(-1)^N\Delta^2 g_N .
\tag{9}$$ The background enters with alternating sign, so sums and
differences of neighbours separate the two effects. We define, at
half-integer positions, $$\begin{aligned}
K(N+\tfrac{1}{2})&=R_n(N)+R_n(N+1)\\
&\simeq-\tfrac{1}{2}\left(\Delta^2g_N+\Delta^2g_{N+1}\right), \tag{10}\\
\bar{A}(N+\tfrac{1}{2})&=\tfrac{1}{2}\left[R^{\mathrm{OES}}_n(N)+R^{\mathrm{OES}}_n(N+1)\right] \\
&=\tfrac{1}{2}\big[\Delta^{(3)}(N+1)-\Delta^{(3)}(N-1)\\
&\qquad+\Delta^{(3)}(N)-\Delta^{(3)}(N-2)\big]. \tag{11}
\end{aligned}$$ $K$ is OES-free: staggering enters only through first
differences of $A$ (staggering-frame response $\simeq 4q^2$). $\bar{A}$
is curvature-free: $g$ enters only through a third difference divided by
four (smooth-frame response $\simeq k^4/2$). The two kernels are
orthogonal, $\sum_k w^K_k w^{\bar{A}}_k=0$, because the $K$ kernel is
antisymmetric and the $\bar{A}$ kernel symmetric about $N-\tfrac{1}{2}$
(App. A.5). Uncorrelated mass errors of equal size therefore induce no
correlation between $K$ and $\bar{A}$; for the actual, unequal errors
the induced correlation is small but not zero, and it is evaluated in
Sec. 5.5.

## The parity-balanced window $G_{\mathrm{OES}}$

$G_{\mathrm{OES}}(N_0)=\tfrac{1}{2}[R^{\mathrm{OES}}(N_0+2)+R^{\mathrm{OES}}(N_0+3)-R^{\mathrm{OES}}(N_0)-R^{\mathrm{OES}}(N_0+1)]$
compares the mean $R^{\mathrm{OES}}$ of a later pair with an earlier
one. By Eq. (6), $$\begin{aligned}
G_{\mathrm{OES}}(N_0)&=\bar{A}(N_0+\tfrac{5}{2})-\bar{A}(N_0+\tfrac{1}{2})\\
&=\tfrac{1}{2}\left[\delta_2^2\Delta^{(3)}(N_0)+\delta_2^2\Delta^{(3)}(N_0+1)\right],
\tag{12}\\
\delta_2^2f(N)&=f(N+2)-2f(N)+f(N-2). 
\end{aligned}$$ $G_{\mathrm{OES}}$ is the curvature of $\Delta^{(3)}$
summed over both parities: $G_{\mathrm{OES}}>0$ means that
$\Delta^{(3)}$ is accelerating. Its kernel spans eight nuclides
$\mathrm{ME}(N_0-3)\ldots\mathrm{ME}(N_0+4)$ with weights
$(-\tfrac{1}{4},\tfrac{3}{4},-\tfrac{1}{4},-\tfrac{5}{4},\tfrac{5}{4},\tfrac{1}{4},-\tfrac{3}{4},\tfrac{1}{4})$
for odd $N_0$ (all signs flip for even $N_0$).

## Odd-nucleon quenching and its gradient

An unpaired proton changes the neutron odd--even indicator. We define
the odd-nucleon contrast of $\Delta^{(3)}$ and of its gradient,
$$\begin{aligned}
C_\Delta(Z,N)&=\Delta^{(3)}_n(Z,N)\\
&\quad-\tfrac{1}{2}\left[\Delta^{(3)}_n(Z-1,N)+\Delta^{(3)}_n(Z+1,N)\right], \tag{13}\\
C(Z,N)&=R^{\mathrm{OES}}_n(Z,N)\\
&\quad-\tfrac{1}{2}\left[R^{\mathrm{OES}}_n(Z-1,N)+R^{\mathrm{OES}}_n(Z+1,N)\right]\\
&=C_\Delta(Z,N)-C_\Delta(Z,N-2). \tag{14}
\end{aligned}$$ The last equality follows from Eq. (6) by linearity. For
odd $Z$, $C_\Delta$ measures how much the odd proton quenches the
neutron $\Delta^{(3)}$ relative to its even-$Z$ neighbours, and $C$
measures how fast that quenching changes with neutron number. Exchanging
$N\leftrightarrow Z$ gives the odd-neutron analogues.

## Proton analogues

Exchanging $N\leftrightarrow Z$ and
$\mathrm{ME}(n)\to\mathrm{ME}({}^1\mathrm{H})$ gives $S_{2p}$-based
$R_p$, $R^{\mathrm{OES}}_p(Z)=\Delta^{(3)}_p(Z)-\Delta^{(3)}_p(Z-2)$,
$K_p$, $\bar{A}_p$, $G_p$ and $C_p$ along isotonic chains. All
identities carry over unchanged.

## Further exact identities {#sec:identities}

Three further identities connect the filters to quantities already shown
on CoN_PT (proofs in App. A.8; each is verified numerically in the test
suite).

#### Shell curvature and the two-neutron shell gap.

With the CoN_PT shell-gap indicator
$\delta_{2n}(N)=S_{2n}(N)-S_{2n}(N+2)$,
$$K(N+\tfrac12)=\tfrac12\left[\delta_{2n}(N)-\delta_{2n}(N-1)\right].
\tag{15}$$ $K$ is half the one-step difference of the shell gap: a closure
produces a dipole in $K$ because $\delta_{2n}$ peaks there.

#### Five-point indicator.

The five-point odd--even indicator in the binding-energy convention,
$$\begin{gathered}
\Delta^{(5)}(N)=\tfrac{(-1)^N}{8}\big[B(N+2)-4B(N+1)\\
+6B(N)-4B(N-1)+B(N-2)\big],
\end{gathered}$$ is the smoothed three-point one,
$$\Delta^{(5)}(N)=\tfrac14\left[\Delta^{(3)}(N-1)+2\Delta^{(3)}(N)+\Delta^{(3)}(N+1)\right],
\tag{16}$$ so that differences of $\Delta^{(5)}$ are smoothed versions
of $R^{\mathrm{OES}}$ and carry no information beyond it.

#### Odd-nucleon quenching is a mixed fourth difference.

Writing $\delta^2_x f(x)=f(x+1)-2f(x)+f(x-1)$, $$\begin{aligned}
C_{\Delta,n}(Z,N)&=-\tfrac14(-1)^N\,\delta^2_N\delta^2_Z\,\mathrm{ME}(Z,N),\\
C_{\Delta,n}(Z,N)&=(-1)^{N+Z}\,C_{\Delta,p}(Z,N).
\tag{17}
\end{aligned}$$ The nine-point stencil is the outer product
$(1,-2,1)\otimes(1,-2,1)/4$, which gives $\sum w^2=2.25$ (Table 1). The
neutron and proton forms of $C_\Delta$ are therefore one quantity for
odd--odd and even--even nuclei and differ only in sign for odd-$A$
nuclei. $C_\Delta$ is the unit-step analogue of the proton--neutron
interaction indicator $\delta V_{pn}$, which uses steps of two \[31\].
For an odd--odd centre (odd $N$) the stencil weights the mass excess of
the odd--odd nucleus by $+1$, its four odd-$A$ neighbours by $-\tfrac12$
and the four even--even corners by $+\tfrac14$, i.e. it is a difference
of the type used to estimate the residual interaction between the
unpaired proton and the unpaired neutron. On AME2026 the identity holds
for all 3131 nuclides where both forms are defined (largest difference
0 keV).

## Uncertainties

For any filter the variance is $w^{\mathsf T}Cw$ with $C$ the mass
covariance matrix, reducing to $\sum_k w_k^2\sigma_k^2$ without
correlations. Neighbouring filter values share masses (each
$\mathrm{ME}$ enters four $R_n$ values), so combinations must be
propagated through their own kernel, never by adding the variances of
the $R_n$ values they combine; for $G_{\mathrm{OES}}$ with equal mass
errors the naive sum understates $\sigma$ by a factor
$\sqrt{4.5/2.5}=1.34$. Table 1 lists the kernels.

::: {#tab:kernels}
  Filter                       Masses used                    $n$   $\sum w^2$  Measures
  ---------------------------- ----------------------------- ----- ------------ ----------------------------------------------
  $\Delta^{(3)}$               $N\!-\!1,N,N\!+\!1$             3       1.50     odd--even indicator (pairing $+$ mean field)
  $R_n,\;R_n^{\mathrm{OES}}$   $N\!+\!1,N,N\!-\!2,N\!-\!3$     4       2.50     gradient of $\Delta^{(3)}$ over two neutrons
  $K$                          $N\!+\!2\ldots N\!-\!3$         6       3.00     shell curvature, OES-free
  $\bar A$                     $N\!+\!2\ldots N\!-\!3$         6       1.75     OES gradient, curvature-free
  $G_{\mathrm{OES}}$           $N_0\!-\!3\ldots N_0\!+\!4$     8       4.50     curvature of $\Delta^{(3)}$
  $C$                          12 nuclides, 3 chains          12       3.75     odd-nucleon contrast of the gradient

  : **Table 1.** Kernels of the filters (shown for an isotopic chain).
  $n$: number of masses; with equal mass errors $\sigma_m$, the filter
  uncertainty is $\sigma_m\sqrt{\sum w^2}$.
:::

# Data and methods {#sec:data}

## Analysis workflow {#sec:workflow}

Figure 2 shows the processing chain. Every step is a script of the
accompanying toolkit, and every number quoted in this paper is written
by the code into a LaTeX macro, so no value is transcribed by hand.

1.  *Reading.* Mass excesses and uncertainties are read from the
    evaluation files and the four model tables by two independent
    readers (fixed-column and header-driven), which must agree on every
    entry.

2.  *Filtering.* Each filter is a kernel of integer or half-integer
    weights on mass excesses (Table 1); its value and exact propagated
    uncertainty $\sigma=(\sum_k w_k^2\sigma_k^2)^{1/2}$ are evaluated
    for every nuclide, along isotopic chains for neutrons and isotonic
    chains for protons.

3.  *Selection.* A value is *clean* when every mass in its kernel is
    measured; only clean values enter statistics and figures, except
    where extrapolated values are shown explicitly as open symbols.

4.  *Statistics.* Means, rms values, explained variances, correlations
    and fitted curves are computed over the clean values, and their
    uncertainties by resampling whole chains (Sec. 3).

5.  *Model comparison.* The same kernels are applied to each model
    table, and residuals are formed for the filter, not for the mass.

6.  *Edition comparison.* The analysis is repeated on AME2016 and
    AME2020 and every mass and filter value is classified as new, newly
    measured, revised or unchanged.

7.  *Validation.* Identities are tested on synthetic surfaces, every
    reported number is recomputed in three independent ways, and every
    figure passes an automatic layout audit (App. B).

![**Figure 2.** Analysis workflow, from the mass and model tables to the
published documents.](./figures/fig0_workflow.png){#fig:workflow
width="\\textwidth"}

## Data, models and statistical methods {#sec:datamodels}

#### Masses.

The primary data are the unrounded atomic mass excesses of AME2026
 (file `mass_1.mas26`)  \[8, 9\]: 3723 ground states, of which 2687 are
measured; values marked \# are extrapolated by the evaluators.
AME2020 \[5, 6\] and AME2016 enter through NUBASE2020 \[7\] and
NUBASE2016 \[65\], whose ground-state values are those of the
corresponding AME but rounded. Rounding changes the 31159 clean filter
values by 1.12 keV rms and at most 9.9 keV, never more than 0.18 of
their uncertainty (tested on AME2026, rounded NUBASE2026 \[10\] against
the unrounded table).

#### Selection.

A filter value is *clean* when every mass in its kernel is measured and
$Z\ge8$: 2151 neutron and 1945 proton $R$ values, with median propagated
uncertainties of 9.7 and 10.2 keV. Statistics over the chart use
$A\ge40$ where stated.

#### Models.

For each of four model families we use the newest table that could be
obtained and checked: WS4 \[44\] (macroscopic--microscopic, without the
radial-basis-function correction), HFB-27 \[45\] (Skyrme--HFB, axial),
FRDM-2012 \[46\] (finite-range droplet plus folded-Yukawa) and
BSkG4 \[47\] (Skyrme--HFB on a 3D mesh). WS4, HFB-27 and FRDM-2012 are
the RIPL-4 files \[66\]; BSkG4 is the table distributed with
nucleardatapy 1.0.2. Newer members of two families exist (HFB-30--32;
the BSkG5 preprint of January 2026 \[48\]) but their tables were not
obtainable here. WS4 is still the latest version of its family; its
radial-basis-function extension WS4+RBF lowers the mass rms to about
170 keV \[44\], but that correction is fitted to the measured masses
themselves, so its filter values for measured nuclei would partly
reproduce the data rather than test the model. Read independently, the
four tables reproduce their published accuracies on the same 2457
AME2020 masses (Table 2). The same kernels are applied to the model
tables, and residuals are always of the filter (experiment $-$ model).
The *explained variance* is
$1-\langle(F_{\mathrm{exp}}-F_{\mathrm{mod}})^2\rangle/\langle F_{\mathrm{exp}}^2\rangle$;
a negative value means that the model does worse than predicting zero
everywhere.

::: {#tab:modelrms}
                            WS4       HFB-27        FRDM-2012        BSkG4
  ---------------- ------------ ------------ ---------------- ------------
  AME2020 (2457)            295          518              606          633
  AME2026 (2591)            309          533              614          632
  published          295 \[66\]   518 \[66\]   560 \[46\]$^a$   633 \[47\]

  : **Table 2.** Mass rms (keV) of the four model tables against
  measured masses with $N,Z\ge8$ (number of masses in brackets).
:::

\
$^a$ on 2149 AME2003 masses; the other published values refer to the
same 2457 AME2020 masses.

#### Correlated samples and fits.

Filter values on one chain share masses, so every confidence interval
comes from a chain (block) bootstrap \[67\]: whole isotopic (or
isotonic) chains are resampled with replacement (4000 replicas for
means, 1000 for explained variances, 400 for the Theil--Sen line, 200
for the pairing-law refits). Fitted curves are shown with their 95%
bootstrap bands. Rank (Spearman) correlations and Theil--Sen
slopes \[68\] are used because the Pearson coefficient and least squares
are dominated by a few light nuclei.

#### Consensus misses.

For every clean $G_{\mathrm{OES}}$ window with $A\ge40$ and $|N-Z|\ge4$
we form
$z_m=(G_{\mathrm{exp}}-G_m)/(\sigma_{\mathrm{exp}}^2+\sigma_m^2)^{1/2}$
for each model $m$, where $\sigma_m$ is that model's chart-wide rms
residual of $G_{\mathrm{OES}}$, used as the model uncertainty. A window
is a consensus miss when all four $z_m$ have the same sign; it is ranked
by $\min_m|z_m|$.

#### Smooth pairing law.

$\Delta^{(3)}$ values with $A\ge40$, $|N-Z|\ge4$ and at least three
nucleons from a magic number are fitted separately for odd and even
parity with $\Delta^{(3)}=c\,A^{-\alpha}(1-\beta I^2)$, $I=(N-Z)/A$. The
fitted odd-parity law, differenced along chains, gives the gradient that
a smooth pairing law would produce.

#### Edition comparison.

For two editions we classify every nuclide as measured in both, newly
measured (extrapolated before), new, or measured before and extrapolated
now. A measured mass is *revised* when it moved by more than
$3\sigma_{\mathrm{old}}$ and by at least 0.5 keV; the floor removes
shifts far below every filter uncertainty that, for the most precise
light masses, can come from table rounding alone. A filter value carries
*new information* when it is clean in the new edition and was not clean
in the old one. For each such value the old edition supplies a
prediction built from the evaluators' extrapolated masses (the \"old
systematics\"), and
$z_{\mathrm{sys}}=(F_{\mathrm{new}}-F_{\mathrm{old}})/(\sigma_{\mathrm{new}}^2+\sigma_{\mathrm{old}}^2)^{1/2}$.
A value is a *candidate* when $|z_{\mathrm{sys}}|>2$ and all four models
miss it in the same direction with $\min_m|z_m|>1$.

# Comparison with established mass filters {#sec:compare}

Local mass filters have a long history, and the filters of Sec. 2 should
be judged against them. Three families are in common use.

#### Odd--even indicators.

The three-, four- and five-point formulas $$\begin{aligned}
\Delta^{(3)}(N) &= \tfrac12(-1)^N\big[\mathrm{ME}(N{+}1)-2\mathrm{ME}(N)+\mathrm{ME}(N{-}1)\big], \\
\Delta^{(4)}(N) &= \tfrac14(-1)^N\big[\mathrm{ME}(N{+}1)-3\mathrm{ME}(N)\\
&\qquad+3\mathrm{ME}(N{-}1)-\mathrm{ME}(N{-}2)\big], \tag{18}\\
\Delta^{(5)}(N) &= \tfrac18(-1)^{N+1}\big[\mathrm{ME}(N{+}2)-4\mathrm{ME}(N{+}1)\\
&\quad+6\mathrm{ME}(N)-4\mathrm{ME}(N{-}1)\\
&\quad+\mathrm{ME}(N{-}2)\big] 
\end{aligned}$$ are designed to measure the pairing gap \[19, 21, 20\].
Each returns $\Delta$ for a pure staggering surface
$\mathrm{ME}=-\Delta[1+(-1)^N]/2$ (the normalisation used here), and the
longer formulas remove more of the smooth background. At even $N$,
$\Delta^{(3)}$ also contains the spacing of the single-particle levels
near the Fermi surface \[21, 22\].

#### Shell-gap indicators.

The two-neutron shell gap
$\delta_{2n}(N)=S_{2n}(N)-S_{2n}(N{+}2)=\mathrm{ME}(N{-}2)-2\mathrm{ME}(N)+\mathrm{ME}(N{+}2)$ \[1\]
is a second difference over nuclei of one parity, so it is blind to any
constant staggering. It peaks at magic numbers.

#### Double differences.

The double difference
$\delta V_{pn}(Z,N)=-\tfrac14[\mathrm{ME}(Z,N)-\mathrm{ME}(Z,N{-}2)-\mathrm{ME}(Z{-}2,N)+\mathrm{ME}(Z{-}2,N{-}2)]$ \[31\]
estimates the average interaction between the last two protons and the
last two neutrons.

## Test protocol

Every filter in Table 3 is a fixed linear combination of masses, so its
response to any mass surface can be computed exactly. We apply each
filter to seven model surfaces:

-   a polynomial background in $N$;

-   a constant staggering of size $\Delta$;

-   a staggering whose size changes linearly along the chain,
    $\Delta(N)=\Delta_0+g(N-N_0)$ ("slope");

-   a staggering whose size changes quadratically,
    $\Delta(N)=\Delta_0+\tfrac c2(N-N_0)^2$ ("curvature");

-   a shell kink, in which $S_{2n}$ drops by 1 MeV at $N=M$;

-   a smooth proton--neutron term $aNZ$;

-   an odd--odd staggering $\varepsilon$, an extra binding of nuclei
    with both $N$ and $Z$ odd.

For each filter we also give its white-noise gain $\sqrt{\sum w^2}$, its
frequency response $|H(k)|$ along a chain, and the cosine between its
weights and the weights of every other filter at the same stored
position. On AME2026 we then compare all filters with the clean-value
selection and the four models of Sec. 3.2, using the same chain
bootstrap. The complete tables of responses, kernel cosines,
correlations and explained variances are given in the supplement to this
report.

::: {#tab:filters}
  Filter                      Measures                    $n_m$              Bkg.   $\Delta$         Slope       Kink   $\sqrt{\sum w^2}$    $n$                               EV
  --------------------------- ------------------------- ------- ----------------- ---------- ------------- ---------- ------------------- ------ --------------------------------
  $\Delta^{(3)}$ \[21, 20\]   pairing gap                     3                 1          1   $\Delta(N)$    250 (1)                1.22   2356                       0.90--0.96
  $\Delta^{(4)}$ \[19, 20\]   pairing gap                     4                 2          1   $\Delta(N)$    125 (2)                1.12   2246                       0.91--0.97
  $\Delta^{(5)}$ \[19, 20\]   pairing gap                     5                 3          1   $\Delta(N)$    125 (3)                1.05   2141                       0.92--0.97
  $\delta_{2n}$ \[1\]         shell gap, one parity           3                 1          0             0   1000 (3)                2.45   2170                       0.90--0.96
  $\delta V_{pn}$ \[31\]      smooth $pn$ interaction         4     $f(N){+}g(Z)$          0             0          0                0.50   2077                       0.96--0.98
  $R^\mathrm{OES}$            OES slope                       4                 2          0          $+2$    250 (2)                1.58   2151   $-$`<!-- -->`{=html}0.30--0.60
  $K$                         shell curvature                 6                 2          0             0    250 (4)                1.73   2040                       0.23--0.73
  $\bar A$                    OES slope, $\perp K$            6                 3          0          $+2$    125 (4)                1.32   2040   $-$`<!-- -->`{=html}0.69--0.49
  $G_\mathrm{OES}$            OES curvature                   8                 4          0             0    250 (6)                2.12   1848   $-$`<!-- -->`{=html}0.32--0.57
  $C_\Delta$                  odd--odd staggering             9   lin. $N$ or $Z$          0             0          0                1.50   1970                       0.11--0.80

  : **Table 3.** Established (top) and new (bottom) mass filters.
  Columns: $n_m$, number of masses; Bkg., highest polynomial degree in
  $N$ removed exactly (for the two-dimensional filters, the class of
  surfaces removed); $\Delta$, response to a constant staggering, in
  units of its size; Slope, response to a staggering whose size changes
  by $g$ per neutron, in units of $g$ (for the gap indicators it is
  carried by the local value $\Delta(N)$); Kink, peak response in keV to
  a 1 MeV drop of $S_{2n}$, with the number of responding positions in
  brackets; $\sqrt{\sum w^2}$, white-noise gain; $n$, number of clean
  AME2026 values; EV, range of explained variance over WS4, HFB-27,
  FRDM-2012 and BSkG4. "lin. $N$ or $Z$": any surface linear in $N$ or
  in $Z$. $R_n$ is not listed: $R^\mathrm{OES}=(-1)^N R_n$, so its
  entries are the same except that its slope response alternates in sign
  ($\pm2$).
:::

![**Figure 3.** Established versus new filters. (a) Frequency responses
along a chain, each normalised to its maximum. The established odd--even
indicators pass $k=\pi$, which is the staggering itself. $\delta_{2n}$
peaks at $k=\pi/2$. The new filters vanish at $k=\pi$ and are band-pass.
(b) A synthetic chain with a smooth liquid-drop-like background, a shell
kink at $N=82$ and a pairing gap that grows by 60 keV per neutron
between $N=90$ and 100. $\Delta^{(3)}$ follows the gap and also responds
to the kink. $\delta_{2n}$ responds to the kink on top of the offset set
by the background curvature. $K$ responds only to the kink. $\bar A$
measures the growth of the gap. (c) Explained variance of the four
models on AME2026 for each filter, with 95% chain-bootstrap intervals
(bars that extend below $-1.2$ are
cut).](./figures/fig12_filter_comparison.png){#fig:compare width="\\textwidth"}

## What the established filters measure

The odd--even indicators measure the gap itself. They return exactly
$\Delta$ for a constant staggering, and their AME2026 values have an rms
of 1192 keV ($\Delta^{(3)}$) and a median of 992 keV away from closures.
A change of the gap along a chain, the subject of this work, therefore
appears only as a small difference between large numbers. At a closure,
$\Delta^{(3)}$ also responds to the kink with 250 keV per MeV drop of
$S_{2n}$, which is the known mixing of pairing and mean-field
contributions \[21, 22\]. $\Delta^{(3)}$ and $\Delta^{(5)}$ are almost
redundant on the data (Spearman $\rho$ = 0.87).

$\delta_{2n}$ rejects a constant staggering and a linear slope, but it
removes only a linear background. The smooth curvature of the mass
surface therefore leaves an offset: away from closures the median of
$\delta_{2n}$ is 692 keV, against $-$`<!-- -->`{=html}9 keV for $K$.
Because $\delta_{2n}$ uses one parity at a time, staggering whose size
curves along the chain leaks into it unevenly: the leak is $-4c$ at even
$N$ and $0$ at odd $N$, so it does not average out. Eq. (15) shows that
$K=\tfrac12[\delta_{2n}(N)-\delta_{2n}(N{-}1)]$ is the derivative of
$\delta_{2n}$ across the two parities. It removes the quadratic
background, still rejects constant and linear staggering, and its leak
from curvature, $\pm2c$, changes sign between neighbouring positions and
cancels on average.

## What the new filters add

The comparison with the established filters gives four results.

#### The staggering is removed exactly, not subtracted with a model.

Every new filter returns zero for any constant staggering and for any
smooth background up to degree 2 ($R^\mathrm{OES}$, $K$), 3 ($\bar A$)
or 4 ($G_\mathrm{OES}$). Changes of the staggering and of shell
structure therefore appear directly, without fitting a smooth mass
formula first. Their rms values on AME2026 are 245 keV for $\bar A$,
340 keV for $R^\mathrm{OES}$ and 480 keV for $K$, compared with 1192 keV
for $\Delta^{(3)}$.

#### The slope of the staggering is measured directly, and separately from shell curvature.

$R^\mathrm{OES}$ and $\bar A$ return $2g$ for a staggering whose size
changes by $g$ per neutron. $K$ and $G_\mathrm{OES}$ return zero for the
same surface. Of the established filters, only the difference of two
$\Delta^{(3)}$ values measures this slope, and that difference is
$R^\mathrm{OES}$ itself.

In frequency (Fig. 3a), a staggering whose size changes slowly fills
sidebands close to $k=\pi$. There the response grows linearly with the
distance from $k=\pi$ for $R^\mathrm{OES}$ and $\bar A$, but
quadratically for $K$. This is why $R^\mathrm{OES}$ and $\bar A$ see the
slope of the staggering while $K$ rejects it. The synthetic chain in
Fig. 3b shows the separation directly:

-   $K$ responds only at the kink, with $\pm$`<!-- -->`{=html}250 keV;

-   $\bar A$ returns $2g=120$ keV in the region where the gap grows;

-   $\bar A$ also responds to the kink with 125 keV, which is why the
    $K$--$\bar A$ analysis of Sec. 5.5 excludes the neighbourhood of
    closures.

#### An orthogonal pair.

Filters that one would naturally use together among the established ones
share noise. The cosine between their weights is 0.67 for $\Delta^{(3)}$
and $\delta_{2n}$, and 0.71 for $\delta_{2n}$ and $K$. For $K$ and
$\bar A$ it is exactly 0 at both parities, so errors of equal size in
the masses give no correlation between them (Sec. 5.5). Over the whole
chart, $K$ is unrelated to the established filters: $\rho$ = 0.00 with
$\Delta^{(3)}$ and $\rho$ = 0.15 with $\delta_{2n}$.

#### The odd--odd staggering separately from the smooth $pn$ interaction.

$\delta V_{pn}$ returns $-a$ for a smooth term $aNZ$ and is blind to an
odd--odd staggering $\varepsilon$. $C_\Delta$ is blind to any term
linear in $N$ or in $Z$, including $aNZ$, and returns $\pm\varepsilon$.
On the data the two are uncorrelated: $\rho$ = 0.006 for $n=1857$ in
AME2026, and $\rho$ = $-$`<!-- -->`{=html}0.002 in AME2020. $C_\Delta$
therefore complements $\delta V_{pn}$; it is not a variant of it.

## Discrimination between models

Figure 3c shows that the established filters cannot tell the four models
apart:

-   every model explains 0.90--0.98 of their variance;

-   for each established filter, the four models differ by at most 0.07.

The reason is that these filters are dominated by the large pairing and
shell gaps, to which all mass models are fitted.

The new filters separate the models. Their explained variances run from
$-$`<!-- -->`{=html}0.69 to 0.80, and for each filter the four models
differ by at least 0.49. For $K$, WS4 explains 0.73 \[0.68, 0.77\] and
HFB-27 0.23 \[0.03, 0.38\]. For $\bar A$, HFB-27 gives
$-$`<!-- -->`{=html}0.69 \[$-$`<!-- -->`{=html}1.15,
$-$`<!-- -->`{=html}0.36\]: it is worse than predicting zero. For
$C_\Delta$, the range is from 0.11 (BSkG4) to 0.80 (WS4).

Experimental noise does not cause these shortfalls. With the measured
uncertainties, an exact model would explain at least 0.977 of the
variance of every filter. The shortfalls are therefore missing physics
in the models. All explained variances change by at most 0.03 between
AME2020 and AME2026.

The new filters come at a cost. They need 4--9 masses instead of 3--5,
which reduces the number of clean values by up to a fifth
($\Delta^{(3)}$: 2356; $G_\mathrm{OES}$: 1848). Their noise gains,
1.32--2.12, lie between those of $\Delta^{(3)}$ (1.22) and $\delta_{2n}$
(2.45).

# Results on AME2026 {#sec:results}

::: keybox
Key results on AME2026 (68% intervals unless stated)

::: tabular
\@p0.47p0.45@ Rise of $\Delta^{(3)}$ beyond closures (mean
$R^{\mathrm{OES}}$, $M+3\ldots M+6$) & $N=50$: 50 \[42, 58\]; $N=82$:
56 \[47, 65\]; $Z=28$: 113 keV\
after $N=126$ (window-dependent) & 22 \[2, 42\] keV\
Best / worst reproduced filter, every model & $K$ / $C$; WS4 explains
73% / 28% (neutrons)\
$K$--$\bar{A}$ anticorrelation (Spearman, 95%) &
$-$`<!-- -->`{=html}0.32 \[$-$`<!-- -->`{=html}0.39,
$-$`<!-- -->`{=html}0.26\], $n=1525$; noise contribution
$-$`<!-- -->`{=html}0.02\
Odd-proton quench at $d=1$ & Sb $-$`<!-- -->`{=html}397, Bi
$-$`<!-- -->`{=html}415; chart $-235$ keV\
Recovery over two neutrons & Sb +115 $\pm$ 38, Bi +136 keV\
Consensus misses of $G_{\mathrm{OES}}$ with $\min$\lvert z\rvert$>2$ & 5 of
1647 + 1347 windows, all across closures\
AME2020$\to$`<!-- -->`{=html}2026: new information /
$|z_\mathrm{sys}|>3$ & 1632 values / 9; 3 candidates\
:::
:::

## Chart maps

Figures 4 and 5 show the four main filters for neutrons and protons. The
magic numbers appear in $R^{\mathrm{OES}}$ as pairs of extreme stripes,
because $\Delta^{(3)}$ at a magic even number contains the shell gap,
which enters $R^{\mathrm{OES}}$ at $M$ and $M+2$ with opposite signs.
$K$ turns each closure into a dipole (Eq. 15) and shows weaker bands at
the onset of deformation near $N\approx60$ and $N\approx90$. $\bar{A}$
is positive in the first neutrons after $N=50$, 82 and 126 and mostly
negative inside open shells. $C$ is a fine-grained pattern of rms
150 keV with no global odd-$Z$ bias (mean $21$ keV for odd and $-22$ keV
for even $Z$). The clean neutron rms values are 480 keV for $K$ and
245 keV for $\bar{A}$.

![**Figure 4.** Neutron filters over the AME2026 chart (measured masses
only): (a) $R^{\mathrm{OES}}_n$, (b) $K_n$ and (c) $\bar{A}_n$ (drawn at
$N+\tfrac{1}{2}$), (d) odd-proton contrast $C_n$. Colour scales are
clipped at the values shown; grey marks nuclides in the table for which
the filter is undefined or uses an extrapolated mass; dotted lines mark
magic numbers.](./figures/fig2_maps_neutron.png){#fig:mapn width="\\textwidth"}

![**Figure 5.** As Fig. 4 for protons along isotonic chains; $K_p$ and
$\bar{A}_p$ are drawn at
$Z+\tfrac{1}{2}$.](./figures/fig3_maps_proton.png){#fig:mapp
width="\\textwidth"}

## Mass dependence and a smooth pairing law

The rms of $R^{\mathrm{OES}}$ falls with $A$  (Table 4) , far more
slowly than a smooth pairing law would give: a power law fitted to
$|R^{\mathrm{OES}}_n|$ for $A\ge40$ has exponent $-0.63$. A smooth
$\Delta^{(3)}\approx12A^{-1/2}$ MeV would give gradients of about
$-12$ keV at $A=100$ and $-4$ keV at $A=200$, 10 to 50 times smaller
than observed: $R^{\mathrm{OES}}$ is dominated by local structure.

::: {#tab:rmsA}
  $A$ range     rms $R_n^{\mathrm{OES}}$ (keV)   rms $R_p^{\mathrm{OES}}$ (keV)
  ----------- -------------------------------- --------------------------------
  8--39                                    772                             1039
  40--79                                   419                              524
  80--119                                  312                              257
  120--159                                 323                              293
  160--199                                  89                              148
  200--299                                 213                              239

  : **Table 4.** rms of $R^{\mathrm{OES}}$ (clean values) by mass range.
:::

Even-parity $\Delta^{(3)}$ exceeds odd-parity $\Delta^{(3)}$ on average
by a factor 1.22 for neutrons and 1.70 for protons (Fig. 6 , Table 5 ),
as expected if the even-parity value carries a mean-field
(level-spacing) term in addition to pairing \[21, 22\]; the even-parity
law also falls faster with $A$. Differenced along isotopic chains, the
odd-parity law predicts a mean $R^{\mathrm{OES}}_n$ of $-41.2$ keV
against the observed $-35$ keV. Along isotonic chains it fails: it
predicts $+40.2$ keV because adding protons lowers $I$, whereas the
observed proton mean is $-5$ keV with a 68% interval of $[-10,0]$ keV.

![**Figure 6.** $\Delta^{(3)}$ against $A$ for odd (squares) and even
(circles) parity, neutrons (a) and protons (b), at least three nucleons
from a closure and $|N-Z|\ge4$. Curves: fitted
$c\,A^{-\alpha}(1-\beta I^2)$ at the median $I$ of the fit sample;
shaded bands: 95% intervals of the curve from 200 refits on
chain-resampled data.](./figures/fig6_pairing_law.png){#fig:law
width="\\textwidth"}

::: {#tab:law}
  Nucleon   parity     $n$                         $c$ (MeV)                           $\alpha$                          $\beta$   mean $\Delta^{(3)}$ (keV)   rms resid. (keV)
  --------- -------- ----- --------------------------------- ---------------------------------- -------------------------------- --------------------------- ------------------
  neutron   odd        906    3.15$\pm$`<!-- -->`{=html}0.30   0.204$\pm$`<!-- -->`{=html}0.020   7.64$\pm$`<!-- -->`{=html}0.29                         884                218
  neutron   even       826    7.63$\pm$`<!-- -->`{=html}0.52   0.351$\pm$`<!-- -->`{=html}0.014   6.61$\pm$`<!-- -->`{=html}0.23                        1079                187
  proton    odd        801    3.04$\pm$`<!-- -->`{=html}0.33   0.217$\pm$`<!-- -->`{=html}0.023   6.92$\pm$`<!-- -->`{=html}0.36                         825                211
  proton    even       694   13.43$\pm$`<!-- -->`{=html}0.84   0.447$\pm$`<!-- -->`{=html}0.013   1.66$\pm$`<!-- -->`{=html}0.28                        1405                189

  : **Table 5.** Smooth pairing-law fits
  $\Delta^{(3)}=c\,A^{-\alpha}(1-\beta I^2)$ (fit uncertainties from the
  covariance matrix; the rms residual shows that local structure
  dominates).
:::

## $\Delta^{(3)}$ rises beyond six of seven closures {#sec:post}

Averaging $R^{\mathrm{OES}}$ over $M+3\ldots M+6$ beyond each magic
number $M$ uses $\Delta^{(3)}$ only from $M+1$ upward, so the closure
spike is excluded (a window starting at $M+2$ would include it). Every
window has a positive mean, against $-35$ and $-5$ keV elsewhere
(Fig. 7, Table 6). The rise is significant at 95% after $N=28$ (lower
bound 1 keV), $N=50$, $N=82$, $Z=28$, $Z=50$ and $Z=82$, and it stays
positive for all four windows tested ($M+3\ldots5$, $M+3\ldots6$,
$M+3\ldots8$, $M+4\ldots7$). After $N=126$ the mean is 22 keV with a 95%
interval of $-$`<!-- -->`{=html}17 to 63 keV, and the sign changes with
the window: there is no evidence for a rise after $N=126$.

The parity split shows what drives the rise. After $N=28$ it is carried
by the odd-$N$ entries (108 keV against 2 keV for even $N$), i.e. by
pairing-gap changes. After $N=50$ it is dominated by the even-$N$
entries (76 against 25 keV), i.e. by level spacing. After $N=82$ and
after all three proton closures both parities rise together. The four
models disagree with each other: WS4 has the wrong sign only after
$N=28$; HFB-27 after $N=126$ and $Z=82$; FRDM-2012 after $N=50$, 82, 126
and $Z=50$; BSkG4 only after $N=126$, where the data do not fix the
sign. HFB-27 and BSkG4 overshoot after $N=28$ and 50 by factors of 3--4.

![**Figure 7.** Mean $R^{\mathrm{OES}}$ over $M+3\ldots M+6$ beyond each
closure: all entries (black; thick bar 68%, thin bar 95% chain-bootstrap
interval), odd-parity (grey squares) and even-parity (open diamonds)
entries, and the four model means over the same nuclides (coloured
dashes). Light-blue bands: 68% interval of the mean over the rest of the
chart. The sign after $N=126$ depends on the averaging
window.](./figures/fig4_post_closure.png){#fig:post width="\\textwidth"}

::: {#tab:post}
  Closure                    $n$   chains                                mean \[68%\]                                      odd $x$                    even $x$                                    WS4                    HFB-27                FRDM-2012                    BSkG4
  ----------------------- ------ -------- --------------------------------------------------------------------------- ------------------ ----------------------------------- ------------------------ ------------------------- ------------------------ ------------------------
  $N=28$                      55       16                               +54 \[25, 84\]                                 +108 \[59, 158\]   +2 \[$-$`<!-- -->`{=html}36, 40\]    $-$`<!-- -->`{=html}37                      +208                      +41                     +176
  $N=50$                      77       22                               +50 \[42, 58\]                                  +25 \[11, 38\]             +76 \[69, 83\]                                 +28                      +186   $-$`<!-- -->`{=html}16                     +175
  $N=82$                      88       24                               +56 \[47, 65\]                                  +59 \[47, 72\]             +52 \[44, 60\]                                 +35                      +143    $-$`<!-- -->`{=html}5                     +109
  $N=126$                     45       13                                +22 \[2, 42\]                                  +42 \[23, 60\]    +1 \[$-$`<!-- -->`{=html}25, 27\]                       +22   $-$`<!-- -->`{=html}138   $-$`<!-- -->`{=html}58   $-$`<!-- -->`{=html}30
  $Z=28$                      80       25                              +113 \[79, 146\]                                +134 \[90, 175\]            +91 \[59, 124\]                                +60                      +236                       +1                     +180
  $Z=50$                     112       35                               +79 \[66, 91\]                                  +81 \[65, 98\]             +77 \[66, 88\]                                 +58                      +142   $-$`<!-- -->`{=html}22                     +145
  $Z=82$                     105       33                               +73 \[58, 87\]                                  +70 \[51, 88\]             +75 \[64, 86\]                                 +31    $-$`<!-- -->`{=html}12                      +16                     +140
  rest ($n$) ($A\ge40$)     2013           $-$`<!-- -->`{=html}35 \[$-$`<!-- -->`{=html}38, $-$`<!-- -->`{=html}32\]                                                                                                                                     
  rest ($p$) ($A\ge40$)     1803                      $-$`<!-- -->`{=html}5 \[$-$`<!-- -->`{=html}10, 0\]                                                                                                                                                

  : **Table 6.** Post-closure mean $R^{\mathrm{OES}}$ (keV) over
  $x=M+3\ldots M+6$ with 68% chain-bootstrap intervals, split by the
  parity of $x$, and model means over the same nuclides.
:::

## A hierarchy of model failure

Table 7 and Fig. 8 compare the filters with the four models over common
sets. For every model, and for neutrons and protons alike, shell
curvature $K$ is the best-reproduced filter and the odd-nucleon contrast
$C$ the worst; $G_{\mathrm{OES}}$, $R^{\mathrm{OES}}$ and $\bar{A}$ lie
in between in an order that varies by model. WS4 explains 73% of the
neutron $K$ variance and 28% of $C$; HFB-27, FRDM-2012 and BSkG4 do
worse than predicting zero for $C$ (explained variance $-1.63$, $-0.53$
and $-0.80$ for neutrons). Models fitted to binding energies thus learn
shell structure well, odd--even gradients less well, and the odd-nucleon
effect on those gradients poorly or with the wrong pattern. In the quiet
mass ranges $A=100$--129, 160--189 and 220--259 every model's residual
rms exceeds the rms of the experimental signal itself (Fig. 8b): there
the models add odd--even structure that is not in the data.

![**Figure 8.** (a) Explained variance of each filter by each model
(bars: neutrons with 68% chain-bootstrap intervals; dashes: protons).
(b) rms of the $R^{\mathrm{OES}}_n$ residual versus $A$ for each model,
with the rms of the experimental signal
(black).](./figures/fig5_models.png){#fig:models width="\\textwidth"}

::: {#tab:models}
                                           exp. rms   explained variance (residual rms, keV)                                                                   
  ---------- -------------------- ------ ---------- ---------------------------------------- -------------------------------- -------------------------------- --------------------------------
  5-8 Axis   Filter                  $n$      (keV)                                      WS4                           HFB-27                        FRDM-2012                            BSkG4
  neutron    $K$                    2024        446                              +0.73 (233)                      +0.23 (390)                      +0.54 (303)                      +0.41 (343)
  neutron    $G_{\mathrm{OES}}$     1832        377                              +0.57 (248)   $-$`<!-- -->`{=html}0.32 (433)                      +0.35 (303)                      +0.07 (364)
  neutron    $R^{\mathrm{OES}}$     2135        321                              +0.60 (203)   $-$`<!-- -->`{=html}0.30 (366)                      +0.39 (249)                      +0.13 (298)
  neutron    $\bar A$               2024        233                              +0.49 (166)   $-$`<!-- -->`{=html}0.69 (304)                      +0.29 (197)   $-$`<!-- -->`{=html}0.06 (241)
  neutron    $C$                    1757        190                              +0.28 (161)   $-$`<!-- -->`{=html}1.63 (309)   $-$`<!-- -->`{=html}0.53 (236)   $-$`<!-- -->`{=html}0.80 (255)
  proton     $K$                    1748        471                              +0.66 (276)                      +0.22 (417)                      +0.46 (346)                      +0.31 (391)
  proton     $G_{\mathrm{OES}}$     1460        388                              +0.47 (282)   $-$`<!-- -->`{=html}0.39 (459)                      +0.21 (346)                      +0.00 (388)
  proton     $R^{\mathrm{OES}}$     1909        347                              +0.55 (234)   $-$`<!-- -->`{=html}0.38 (408)                      +0.31 (289)                      +0.04 (339)
  proton     $\bar A$               1748        254                              +0.47 (186)   $-$`<!-- -->`{=html}0.70 (331)                      +0.20 (227)   $-$`<!-- -->`{=html}0.13 (270)
  proton     $C$                    1658        197                              +0.31 (164)   $-$`<!-- -->`{=html}1.67 (322)   $-$`<!-- -->`{=html}0.22 (218)   $-$`<!-- -->`{=html}0.71 (258)

  : **Table 7.** Explained variance and, in brackets, residual rms (keV)
  for each filter and model.
:::

## Shell curvature and odd--even gradient: a weak, robust anticorrelation {#sec:KA}

Away from closures (position $N+\tfrac12$ more than three nucleons from
every magic number, $A\ge40$) the neutron values of $K$ and $\bar{A}$
are anticorrelated (Fig. 9): Spearman $-$`<!-- -->`{=html}0.32 with a
95% chain-bootstrap interval of $-$`<!-- -->`{=html}0.39 to
$-$`<!-- -->`{=html}0.26 ($n=1525$), Theil--Sen slope
$-$`<!-- -->`{=html}0.32 (95%: $-$`<!-- -->`{=html}0.37 to
$-$`<!-- -->`{=html}0.26). The association is weak: it accounts for
about 10% of the rank variance. It is nevertheless robust: the
coefficient is $-$`<!-- -->`{=html}0.30 for even and
$-$`<!-- -->`{=html}0.34 for odd $N$, between
$-$`<!-- -->`{=html}0.38 and $-$`<!-- -->`{=html}0.22 in each of four
mass ranges, and negative within 88% of the 74 chains with at least
eight points. Shifting $\bar{A}$ along each chain against $K$ gives
0.03 $\pm$ 0.02 (the observed value lies $-$`<!-- -->`{=html}16 standard
deviations away), and synthetic surfaces with no built-in link give
$0.00\pm$`<!-- -->`{=html}0.09. The binned conditional medians follow
the fitted line (Fig. 9a), so the relation is not produced by a few
points. It is strongest in the shape-transition regions ($N=56$--62,
$Z=36$--42 and $N=86$--94, $Z=58$--66: $-$`<!-- -->`{=html}0.65,
$n=128$) and remains at $-$`<!-- -->`{=html}0.26 without them. Protons
show the same sign (Spearman $-0.27$, $n=1186$).

Mass noise is not the cause, but its effect is not exactly zero. The $K$
and $\bar{A}$ kernels are orthogonal, so uncorrelated mass errors of
*equal* size induce no covariance; with the actual, unequal AME2026
uncertainties the induced covariance
$\sum_k w^K_k w^{\bar{A}}_k\sigma_k^2$ summed over the sample
corresponds to a Pearson coefficient of $-$`<!-- -->`{=html}0.02, about
7% of the observed $-$`<!-- -->`{=html}0.29.

Where $S_{2n}$ bends upward ($K<0$, as at the onset of deformation)
$\Delta^{(3)}$ tends to grow, and where $S_{2n}$ bends downward it tends
to fall. HFB-27 ($-$`<!-- -->`{=html}0.36) and BSkG4
($-$`<!-- -->`{=html}0.44) reproduce the anticorrelation, FRDM-2012
shows none (+0.02), and WS4 has the opposite sign (+0.44).

![**Figure 9.** (a) Joint distribution of $K_n$ and $\bar{A}_n$ away
from closures ($n=1525$, measured masses only). Grey hexagons: number of
values (logarithmic scale); orange: shape-transition regions; blue line
and band: Theil--Sen fit and its 95% chain-bootstrap band; open
diamonds: median $\bar{A}_n$ in ten equal-count bins of $K_n$ with 68%
intervals. (b) Observed Spearman coefficient (red) against the
chain-shift null distribution (grey) and the $\pm1\sigma$ range of
synthetic surfaces without a link (blue). (c) Spearman coefficient in
subsets and for the four models on the same
nuclides.](./figures/fig9_K_vs_Abar.png){#fig:KA width="\\textwidth"}

## Odd-nucleon quenching deepens next to doubly magic nuclei {#sec:quench}

The odd-nucleon contrast $C_\Delta$ (Eq. 13) is negative throughout the
chart: an unpaired proton lowers the neutron $\Delta^{(3)}$ by about 230
to 430 keV on average, and an unpaired neutron does the same for protons
(Fig. 10a). The chart-average quenching is weakest at and just beyond a
closure, $-235$ keV at $d=N-M=1$ (68%: $-259$ to $-213$, $n=32$).

The chains next to doubly magic cores behave the opposite way (Fig. 10b,
Table 8). For Sb beyond $^{132}$Sn the quenching deepens from
$-$`<!-- -->`{=html}242 keV at $N=82$ to $-$`<!-- -->`{=html}397 keV at
$N=83$; for Bi beyond $^{208}$Pb from $-$`<!-- -->`{=html}209 keV at
$N=126$ to $-$`<!-- -->`{=html}415 keV at $N=127$. Both then recover. In
Bi the quench returns to $-117$ keV at $N=132$, about 300 keV within
five neutrons. In Sb, AME2026 now provides measured masses of $^{137}$Sb
($\pm$`<!-- -->`{=html}6 keV; mainly JYFLTRAP \[69\], with a TITAN
input) and $^{138}$Sb ($\pm$`<!-- -->`{=html}67 keV; a single TITAN
input communicated privately to the evaluation) \[9\], and $C_\Delta$
recovers from $-$`<!-- -->`{=html}367 keV at $N=84$ to
$-$`<!-- -->`{=html}252 keV at $N=86$ (+115 $\pm$ 38 keV), against
+136 keV in Bi over the same two steps ($N=128\to130$). By Eq. (14) the
recovery *is* a positive odd-proton contrast $C$: 53 $\pm$ 11 keV and
115 $\pm$ 37 keV for Sb at $N=85$ and 86, compared with $+125$ and
$+136$ keV for Bi at $N=129$ and 130. Y beyond $N=50$ and Sc beyond
$N=28$, whose proton cores are not closed, show no such deep quench.
Only Sb and Bi reach about $-400$ keV, against $-235$ keV for the chart
average at $d=1$.

![**Figure 10.** Odd-nucleon quenching $C_\Delta$ versus distance past a
closure. (a) Chart average over $M=28$, 50, 82, 126 (bands: 68% chain
bootstrap). (b) Odd-$Z$ chains next to closed shells; Sb and Bi lie next
to doubly magic cores.](./figures/fig10_odd_nucleon_quenching.png){#fig:quench
width="\\textwidth"}

::: {#tab:sb}
  $N$                                                82                           83                            84                            85                            86
  ------------------------ ---------------------------- ---------------------------- ----------------------------- ----------------------------- -----------------------------
  $C_\Delta$(Sb)             $-$`<!-- -->`{=html}242(3)   $-$`<!-- -->`{=html}397(4)    $-$`<!-- -->`{=html}367(5)   $-$`<!-- -->`{=html}344(10)   $-$`<!-- -->`{=html}252(37)
  $C_n$(Sb)                  $-$`<!-- -->`{=html}111(8)   $-$`<!-- -->`{=html}221(4)    $-$`<!-- -->`{=html}125(5)                        53(11)                       115(37)
  $R^\mathrm{OES}_n$(Sn)                        1276(3)   $-$`<!-- -->`{=html}443(3)   $-$`<!-- -->`{=html}1790(4)                         5(15)                        22(30)
  $R^\mathrm{OES}_n$(Sb)                        1071(8)   $-$`<!-- -->`{=html}531(4)   $-$`<!-- -->`{=html}1667(4)                         59(7)                       143(34)
  $R^\mathrm{OES}_n$(Te)                        1087(5)   $-$`<!-- -->`{=html}177(3)   $-$`<!-- -->`{=html}1294(4)                          6(4)                         33(5)
  $N$                                               126                          127                           128                           129                           130
  $C_\Delta$(Bi)             $-$`<!-- -->`{=html}209(1)   $-$`<!-- -->`{=html}415(1)    $-$`<!-- -->`{=html}357(1)    $-$`<!-- -->`{=html}290(2)    $-$`<!-- -->`{=html}221(6)
  $C_n$(Bi)                  $-$`<!-- -->`{=html}120(5)   $-$`<!-- -->`{=html}371(3)    $-$`<!-- -->`{=html}148(2)                        125(2)                        136(6)

  : **Table 8.** Odd-proton quenching $C_\Delta$, its gradient $C_n$ and
  $R^{\mathrm{OES}}_n$ (keV) above $^{132}$Sn and $^{208}$Pb on
  AME2026 (measured masses only; uncertainties in brackets).
:::

::: {#tab:quench}
  $d=N-M$                             $-2$                      $-1$                         0                         1                         2                         3                         4                         5
  -------------- ------------------------- ------------------------- ------------------------- ------------------------- ------------------------- ------------------------- ------------------------- -------------------------
  Sb ($M$=82)      $-$`<!-- -->`{=html}131   $-$`<!-- -->`{=html}176   $-$`<!-- -->`{=html}242   $-$`<!-- -->`{=html}397   $-$`<!-- -->`{=html}367   $-$`<!-- -->`{=html}344   $-$`<!-- -->`{=html}252                        --
  Bi ($M$=126)      $-$`<!-- -->`{=html}89    $-$`<!-- -->`{=html}44   $-$`<!-- -->`{=html}209   $-$`<!-- -->`{=html}415   $-$`<!-- -->`{=html}357   $-$`<!-- -->`{=html}290   $-$`<!-- -->`{=html}221   $-$`<!-- -->`{=html}135
  Y ($M$=50)       $-$`<!-- -->`{=html}297   $-$`<!-- -->`{=html}267    $-$`<!-- -->`{=html}68   $-$`<!-- -->`{=html}189   $-$`<!-- -->`{=html}292   $-$`<!-- -->`{=html}280   $-$`<!-- -->`{=html}297   $-$`<!-- -->`{=html}357
  Sc ($M$=28)      $-$`<!-- -->`{=html}449   $-$`<!-- -->`{=html}424   $-$`<!-- -->`{=html}301   $-$`<!-- -->`{=html}295   $-$`<!-- -->`{=html}252   $-$`<!-- -->`{=html}176   $-$`<!-- -->`{=html}109   $-$`<!-- -->`{=html}164
  chart mean       $-$`<!-- -->`{=html}358   $-$`<!-- -->`{=html}348   $-$`<!-- -->`{=html}238   $-$`<!-- -->`{=html}235   $-$`<!-- -->`{=html}279   $-$`<!-- -->`{=html}320   $-$`<!-- -->`{=html}313   $-$`<!-- -->`{=html}348

  : **Table 9.** Odd-proton quenching $C_\Delta$ of $\Delta^{(3)}_n$
  (keV) versus $d=N-M$ (AME2026, measured masses).
:::

![**Figure 11.** $\Delta^{(3)}_n$, $R^{\mathrm{OES}}_n$ and $C_n$ above
$^{132}$Sn (left) and $^{208}$Pb (right). Filled symbols use measured
masses only; open symbols use at least one extrapolated mass
(uncertainties of 100--700 keV, bars omitted); triangles on the frame
mark values outside the plotted range.](./figures/fig8_chains.png){#fig:chains
width="\\textwidth"}

## Where do all four models miss together?

Of the 1647 neutron and 1347 proton $G_{\mathrm{OES}}$ windows, 897 are
missed by all four models in the same direction, and 5 of them with
$\min_m|z_m|>2$ (largest 2.63; Fig. 12, Table 10). These five are all
windows that straddle a closure: Ca and Sc at $N=27$--30, Ca at
$N=29$--32, Rb at $N=50$--53, and the proton window $Z=30$--33 at
$N=39$. In each case $|G_{\mathrm{OES}}|$ is larger than every model
predicts: the four models underestimate how sharply $\Delta^{(3)}$
changes across $N=28$, $N=50$ and $Z=28$. The next strongest include Cd
below $N=82$ ($N=80$--83), where the size of the shell gap has been
discussed \[15, 16, 17\]. Because about 3000 windows are tested and the
model residuals are correlated, no individual window is claimed as an
anomaly.

![**Figure 12.** The 30 neutron $G_{\mathrm{OES}}$ windows missed in the
same direction by all four models, coloured by the smallest significance
over the models; the six strongest are
labelled.](./figures/fig7_consensus.png){#fig:cons width="\\textwidth"}

::: {#tab:anom}
  Chain         window                                 $G_{\mathrm{exp}}$ (keV)      exp. $-$ model (keV)                                                                                    min$|z|$ 
  ------------- ------------ -------------------------------------------------- ------------------------- -------------------------- -------------------------- -------------------------- ---------- --
  4-7                                                                                                 WS4                     HFB-27                  FRDM-2012                      BSkG4            
  Ca ($Z$=20)   $N$=27--30      $-$`<!-- -->`{=html}1527$\pm$`<!-- -->`{=html}1   $-$`<!-- -->`{=html}780   $-$`<!-- -->`{=html}1139    $-$`<!-- -->`{=html}980   $-$`<!-- -->`{=html}1332       2.63 
  Sc ($Z$=21)   $N$=27--30      $-$`<!-- -->`{=html}1370$\pm$`<!-- -->`{=html}4   $-$`<!-- -->`{=html}711   $-$`<!-- -->`{=html}1075   $-$`<!-- -->`{=html}1018   $-$`<!-- -->`{=html}1097       2.48 
  $N$=39        $Z$=30--33                         +1280$\pm$`<!-- -->`{=html}5                      +850                      +1087                      +1018                      +1109       2.37 
  Rb ($Z$=37)   $N$=50--53      $-$`<!-- -->`{=html}1137$\pm$`<!-- -->`{=html}3   $-$`<!-- -->`{=html}527   $-$`<!-- -->`{=html}1045    $-$`<!-- -->`{=html}774   $-$`<!-- -->`{=html}1113       2.13 
  Ca ($Z$=20)   $N$=29--32                        +1492$\pm$`<!-- -->`{=html}11                      +755                       +912                       +910                       +973       2.10 
  Cd ($Z$=48)   $N$=80--83                          +11$\pm$`<!-- -->`{=html}24   $-$`<!-- -->`{=html}518   $-$`<!-- -->`{=html}1342    $-$`<!-- -->`{=html}579    $-$`<!-- -->`{=html}681       1.86 
  Ar ($Z$=18)   $N$=27--30      $-$`<!-- -->`{=html}1076$\pm$`<!-- -->`{=html}6   $-$`<!-- -->`{=html}464    $-$`<!-- -->`{=html}805    $-$`<!-- -->`{=html}919    $-$`<!-- -->`{=html}857       1.86 
  Ca ($Z$=20)   $N$=30--33                         +993$\pm$`<!-- -->`{=html}33                      +450                       +775                       +655                      +1106       1.78 
  Br ($Z$=35)   $N$=52--55                          +959$\pm$`<!-- -->`{=html}6                      +654                       +705                      +1052                      +1184       1.63 
  Sc ($Z$=21)   $N$=29--32                        +1292$\pm$`<!-- -->`{=html}15                      +642                       +695                       +859                       +742       1.60 
  Br ($Z$=35)   $N$=49--52      $-$`<!-- -->`{=html}1059$\pm$`<!-- -->`{=html}5   $-$`<!-- -->`{=html}619    $-$`<!-- -->`{=html}686    $-$`<!-- -->`{=html}486    $-$`<!-- -->`{=html}749       1.58 
  $N$=39        $Z$=27--30     $-$`<!-- -->`{=html}1860$\pm$`<!-- -->`{=html}19   $-$`<!-- -->`{=html}790    $-$`<!-- -->`{=html}722   $-$`<!-- -->`{=html}1283   $-$`<!-- -->`{=html}1711       1.57 

  : **Table 10.** Strongest consensus misses of $G_{\mathrm{OES}}$
  (keV).
:::

# What the new mass inputs change {#sec:editions}

## Overview

Table 11 summarises the two transitions. AME2026 adds 140 newly measured
masses and 165 new nuclides; 39 measured masses moved by more than
$3\sigma_{\mathrm{old}}$ (and at least 0.5 keV). Between 125 and
169 values of each filter carry new information. Over the 1632 such
values the mean $|z_{\mathrm{sys}}|$ is 0.58, below the value 0.80
expected for a unit normal: the evaluators' extrapolations were on the
whole conservative. The headline results are stable between editions
(Fig. 13c): six of the seven post-closure means of AME2026 lie inside
the 68% interval of AME2020, and the $Z=50$ mean moves from 91 to
79 keV, just below its AME2020 interval of \[80, 104\] keV.

::: {#tab:editions}
  Quantity                                                AME2016$\to$`<!-- -->`{=html}2020   AME2020$\to$`<!-- -->`{=html}2026
  ----------------------------------------------------- ----------------------------------- -----------------------------------
  measured masses in both editions                                                     2476                                2539
  newly measured (was extrapolated)                                                      71                                 140
  new nuclides                                                                          122                                 165
  measured, now extrapolated                                                             22                                  11
  revised by $>3\sigma_\mathrm{old}$ and $\ge0.5$ keV                                    14                                  39
  excluded: $>3\sigma$ but $<0.5$ keV                                                     8                                   3
  clean $R^\mathrm{OES}$ changed by $>3\sigma$                                           25                                  59
  new-information values screened                                                       810                                1632
  with $|z_\mathrm{sys}|>2$                                                              15                                  47
  with $|z_\mathrm{sys}|>3$                                                               1                                   9
  mean $|z_\mathrm{sys}|$                                                              0.61                                0.58
  consensus candidates (independent)                                                      1                                   3

  : **Table 11.** Edition comparison. \"Old systematics\": the
  old-edition filter value built from extrapolated masses.
:::

## A signal that was a state assignment: $^{162}$Tb

In the AME2016$\to$AME2020 screen (Fig. 14) the largest departures from
the old systematics clustered in Pm--Dy at $N=95$--99, and
$G_{\mathrm{OES}}$ of Tb at $N_0=96$ was the only value also missed by
all four models. AME2026 resolves the cluster. Its $^{162}$Tb ground
state is +284 keV above the AME2020 value (142 $\sigma_{\mathrm{old}}$),
because the state measured in the AME2020 input \[59\] has been
re-assigned: AME2026 Part II notes that trends of the mass surface
suggested $^{162}$Tb to be about 400 keV less bound, and that the isomer
is re-assigned to the ground state \[9\]. Table 12 follows the filters
through the three editions. With the AME2020 assignment $\Delta^{(3)}_n$
of Tb at $N=97$ fell to 149 keV and $G_{\mathrm{OES}}$ rose to 562 keV;
with AME2026 they are 434 and 206 keV, and $G_{\mathrm{OES}}$ now lies
$1.3\sigma$ below the 2016 extrapolation. The filters had flagged a
mis-assigned state, not pairing physics.

::: {#tab:tb162}
  Quantity (keV)                                             AME2016                          AME2020                          AME2026
  -------------------------------- --------------------------------- -------------------------------- --------------------------------
  ME($^{162}$Tb)                     $-$`<!-- -->`{=html}65680.0(40)   $-$`<!-- -->`{=html}65879.5(2)   $-$`<!-- -->`{=html}65595.4(2)
  $\Delta^{(3)}_n$(Tb, $N$=97)                               349(40)                           149(3)                           434(3)
  $R^\mathrm{OES}_n$(Tb, $N$=97)         $-$`<!-- -->`{=html}312(40)       $-$`<!-- -->`{=html}511(3)       $-$`<!-- -->`{=html}227(3)
  $C_n$(Tb, $N$=97)                      $-$`<!-- -->`{=html}148(40)       $-$`<!-- -->`{=html}348(3)        $-$`<!-- -->`{=html}63(3)
  $G_\mathrm{OES}$(Tb, $N_0$=96)                            327(94)#                           562(4)                           206(3)

  : **Table 12.** $^{162}$Tb and the Tb filters it enters (keV) in three
  editions. #: uses an extrapolated mass.
:::

## The largest revisions are assignments too

Of the six largest AME2020$\to$AME2026 revisions, five come with an
AME2026 note on which nuclear state was measured (Table 13): $^{162}$Tb
and $^{119}$Pd re-assigned to the ground state, the earlier $^{75}$Zn
value assigned to the 127 keV isomer, $^{76}$Cu treated as a
ground-state--isomer mixture, and the 2020 trap input for $^{67}$Fe set
aside ($-80\sigma$, with an isomer at 403 keV). $^{145}$Tb moved by
$+519$ keV after the evaluators concluded that the isomer previously
assumed to be present was not. Each such change enters four $R$, eight
$G_{\mathrm{OES}}$ and twelve $C$ values, so chart-wide filters are a
sensitive, automatic consistency check of state assignments.

::: {#tab:revisions}
  Nuclide               $\Delta$ME (keV)   $\sigma_\mathrm{old}$   $|\Delta|/\sigma_\mathrm{old}$ AME2026 Part II note
  ------------ ------------------------- ----------------------- -------------------------------- ------------------------------------------------------------
  $^{162}$Tb                        +284                     2.0                              142 isomer re-assigned to the ground state (input 20Or03)
  $^{67}$Fe      $-$`<!-- -->`{=html}307                     4.0                               77 2020 trap input flagged B ($-80\sigma$); isomer at 403 keV
  $^{75}$Zn      $-$`<!-- -->`{=html}125                     2.0                               62 earlier value assigned to the 127 keV isomer (26Mu04)
  $^{76}$Cu       $-$`<!-- -->`{=html}30                     0.9                               33 ground state + 64.8 keV isomer mixture treated
  $^{119}$Pd     $-$`<!-- -->`{=html}202                     8.0                               25 re-assigned to the ground state (24Ja10)
  $^{168}$Tb                         +34                     4.0                                9 
  $^{145}$Tb                        +519                   110.0                                5 mass-surface trends: isomer not present

  : **Table 13.** Largest AME2020$\to$AME2026 revisions of measured
  masses, with the reason given in AME2026 Part II.
:::

## The AME2026 screen and its drivers

9 of the 1632 new-information values depart from the old systematics by
more than $3\sigma$ (Fig. 13b , Table 14 ). Listing the masses that
changed in each kernel shows where they come from. The proton window of
Tb and the $\bar{A}_p$ of Ho at $N=80$ are driven by the $^{145}$Tb
re-evaluation together with the new $^{149}$Tm mass; the Fe filters at
$N=38$--40 by the revised $^{67}$Fe and the new $^{68}$Fe, which is
201 keV more bound than extrapolated; the Cm values at $N=150$ by the
new $^{243}$Np and the revised $^{244}$Pu. The largest single changes of
the AME2026 screen are therefore again tied to a few masses, two of them
state re-assignments.

::: {#tab:screen}
  Filter at    filter                                           new                old systematics           $z_\mathrm{sys}$ masses that changed
  ------------ ---------------------- ----------------------------- ------------------------------ -------------------------- -----------------------------------------------------------------------------------
  $^{145}$Tb   $G_{\mathrm{OES},p}$     $-$`<!-- -->`{=html}122(40)                       496(147)   $-$`<!-- -->`{=html}4.05 $^{145}$Tb rev. (+519), $^{149}$Tm new (+123)
  $^{246}$Cm   $R^\mathrm{OES}_p$         $-$`<!-- -->`{=html}35(6)                         29(15)   $-$`<!-- -->`{=html}3.89 $^{244}$Pu rev. ($-$`<!-- -->`{=html}12), $^{243}$Np new (+104)
  $^{66}$Fe    $\bar A_n$                $-$`<!-- -->`{=html}162(8)                         18(48)   $-$`<!-- -->`{=html}3.72 $^{67}$Fe rev. ($-$`<!-- -->`{=html}307), $^{68}$Fe new ($-$`<!-- -->`{=html}201)
  $^{64}$Fe    $G_{\mathrm{OES},n}$     $-$`<!-- -->`{=html}140(10)                         40(48)   $-$`<!-- -->`{=html}3.64 $^{67}$Fe rev. ($-$`<!-- -->`{=html}307), $^{68}$Fe new ($-$`<!-- -->`{=html}201)
  $^{147}$Ho   $\bar A_p$                $-$`<!-- -->`{=html}30(27)                        328(97)   $-$`<!-- -->`{=html}3.56 $^{145}$Tb rev. (+519), $^{149}$Tm new (+123)
  $^{246}$Cm   $\bar A_p$                 $-$`<!-- -->`{=html}83(5)      $-$`<!-- -->`{=html}49(9)   $-$`<!-- -->`{=html}3.48 $^{244}$Pu rev. ($-$`<!-- -->`{=html}12), $^{243}$Np new (+104)
  $^{246}$Cm   $K_p$                                          97(6)                        156(16)   $-$`<!-- -->`{=html}3.47 $^{244}$Pu rev. ($-$`<!-- -->`{=html}12), $^{243}$Np new (+104)
  $^{68}$Co    $K_p$                    $-$`<!-- -->`{=html}132(25)                       216(100)   $-$`<!-- -->`{=html}3.37 $^{65}$Cr new (+102), $^{67}$Fe rev. ($-$`<!-- -->`{=html}307)
  $^{33}$Ar    $K_n$                     $-$`<!-- -->`{=html}93(41)   $-$`<!-- -->`{=html}521(135)                      +3.04 $^{31}$Ar new ($-$`<!-- -->`{=html}36), $^{30}$Ar new ($-$`<!-- -->`{=html}892)

  : **Table 14.** Largest departures of new-information values from the
  AME2020 systematics, with the masses in each kernel that are new or
  revised (shift in keV relative to the AME2020 value or extrapolation).
:::

## Candidates for structure missing from the models

3 independent values meet the candidate criterion (Table 15). $C_\Delta$
of $^{80}$Y appears once, because by Eq. (17) its neutron and proton
forms are the same number. Two of the three lie at $N-Z=2$ ($^{80}$Y,
$^{68}$As), where neutron--proton pairing and the Wigner energy act and
all four models treat them phenomenologically. The third, $\bar{A}_p$ of
$^{68}$Co, involves the re-evaluated $^{67}$Fe and the new $^{65}$Cr and
should be re-examined after the next $^{67}$Fe measurement. In the
AME2016$\to$AME2020 comparison the only candidate was the $^{162}$Tb
artefact above.

::: {#tab:cands}
  Nuclide     $N-Z$   filter                                new                     old syst.              $z$ vs model                                                     
  ----------- ------- ------------ ---------------------------- ----------------------------- ------------------------- ------------------------- ------------------------- -------------------------
  6-9                                                                                                               WS4                    HFB-27                 FRDM-2012                     BSkG4
  $^{68}$Co   14      $\bar A_p$                        917(15)                      1050(51)                      +1.5                      +1.3                      +3.3                      +1.9
  $^{80}$Y    2       $C_\Delta$     $-$`<!-- -->`{=html}642(8)   $-$`<!-- -->`{=html}856(96)   $-$`<!-- -->`{=html}1.8   $-$`<!-- -->`{=html}1.6   $-$`<!-- -->`{=html}1.6   $-$`<!-- -->`{=html}1.0
  $^{68}$As   2       $C_n$                            1170(27)                      1008(75)                      +4.7                      +3.2                      +5.0                      +3.7

  : **Table 15.** AME2026 candidates: new-information values with
  $|z_{\mathrm{sys}}|>2$ that all four models miss in the same direction
  with $\min|z_m|>1$.
:::

![**Figure 13.** AME2020$\to$AME2026. (a) Newly measured masses, new
nuclides and revisions ($>3\sigma_{\mathrm{old}}$ and $\ge0.5$ keV). (b)
$z_{\mathrm{sys}}$ of every new-information value against $A$; circles:
also missed by all four models; the three largest $|z_{\mathrm{sys}}|$
are labelled. (c) Post-closure means in both editions (68%
intervals).](./figures/fig11_editions_2020_2026.png){#fig:ed2026
width="\\textwidth"}

![**Figure 14.** As Fig. 13 for AME2016$\to$AME2020. The Tb signal near
$N=96$--97 is removed in AME2026 by the $^{162}$Tb re-assignment
(Table 12).](./figures/fig11_editions_2016_2020.png){#fig:ed2020
width="\\textwidth"}

# Discussion: possible new physics and how to test it {#sec:discussion}

None of the following is a model-independent discovery. Each is a
systematic pattern that the newest global models describe poorly, stated
with the measurement or calculation that would test it.

#### H1: pairing recovers after a closure faster than models allow, by different mechanisms.

$\Delta^{(3)}$ rises beyond six of seven major closures, more strongly
for protons. The parity split indicates pairing-gap recovery after
$N=28$, level-spacing changes after $N=50$, and both after $N=82$.
*Test:* compute the parity-split post-closure means (Table 6) with EDF
and shell-model Hamiltonians.

#### H2: the odd proton--odd neutron interaction is strongest next to doubly magic cores.

Next to $^{132}$Sn and $^{208}$Pb the odd proton and the odd neutron
occupy nearly pure orbitals outside closed cores, so their residual
interaction is not diluted by configuration mixing. A larger binding of
the odd--odd nucleus deepens the quench at $d=1$ (Sec. 5.6, Eq. 17); as
neutrons are added, mixing spreads the interaction and the quench
recovers. *Test:* shell-model calculations with and without the
proton--neutron interaction for Bi at $N=127$--132 and Sb at $N=83$--86.

#### H3: the growing staggering in Sb beyond $N=84$ is the Bi recovery again.

AME2026 confirms this at two points: $C(51,N)$ is positive at $N=85$ and
86 and $C_\Delta(51,N)$ recovers by +115 keV over two neutrons,
comparable with Bi. The $N=86$ point rests on the $^{138}$Sb mass
($\pm$`<!-- -->`{=html}67 keV); $^{139}$Sb is still extrapolated. An
enhanced $R^{\mathrm{OES}}_n$ of Sb is therefore not anomalous by
itself: the decisive quantities are $C$ and $C_\Delta$ against Sn and Te
at the same $N$. *Test:* improve $^{138}$Sb and measure $^{139,140}$Sb
with their Sn and Te neighbours.

#### H4: shape change and pairing gradient are coupled.

The anticorrelation of $K$ and $\bar{A}$, strongest in the
shape-transition regions, means that where $S_{2n}$ steepens,
$\Delta^{(3)}$ grows. HFB-27 and BSkG4 reproduce it; WS4 has the
opposite sign and FRDM-2012 none. *Test:* the same statistic from
deformed EDF tables with and without a density-dependent pairing term.

#### H5: $np$ pairing near $N=Z$ is under-described.

Two of the three AME2026 candidates are at $N-Z=2$. *Test:* models with
explicit isoscalar pairing should remove them; precision masses of the
$N-Z=0$--2 neighbours of $^{80}$Y and $^{68}$As would sharpen the test.

#### Caveats.

\(1\) Mass correlations are not included in the per-value uncertainties;
chain resampling handles correlations between filter values, not
correlated primary data across chains. The AME2026 covariance matrix
would remove this limitation. (2) The pairing-versus-level-spacing
reading of the parity split rests on Refs. \[21, 22\]; deformation and
shape coexistence also enter $\Delta^{(3)}$, notably near $N=60$ and 90.
(3) The newest tables of two model families (HFB-30--32, BSkG5) could
not be used. (4) The model tables are on a 1 keV grid (RIPL-4) or
0.1 keV grid (BSkG4), which is negligible for the filters.

# Conclusions and outlook {#sec:conclusions}

We have treated the curvature residual of $S_{2n}$ and the filters
derived from it as exact linear operators on the mass surface, compared
them with the established mass filters, and applied them, with
chain-resampled uncertainties, to the whole of AME2026 and to the newest
available tables of four model families. The main conclusions are:

1.  *Exact structure.*
    $R^{\mathrm{OES}}(N)=\Delta^{(3)}(N)-\Delta^{(3)}(N-2)$; its kernel
    is a central third-derivative stencil blind to constant staggering.
    $K$ is half the one-step difference of the two-neutron shell gap,
    $\Delta^{(5)}$ is a smoothed $\Delta^{(3)}$, and $C_\Delta$ is a
    mixed fourth difference whose neutron and proton forms coincide up
    to sign.

2.  *Advance over established filters.* The new filters return zero for
    any constant staggering and remove smooth backgrounds to second to
    fourth order; $K$ and $\bar{A}$ have orthogonal kernels, and
    $C_\Delta$ is uncorrelated with $\delta V_{pn}$. Every model
    reproduces $\Delta^{(3,4,5)}$, $\delta_{2n}$ and $\delta V_{pn}$
    equally well (explained variance 0.90--0.98), whereas the new
    filters separate the models ($-$`<!-- -->`{=html}0.69 to 0.80).

3.  *Closures.* $\Delta^{(3)}$ rises beyond six of seven major closures,
    significantly at 95% and for every averaging window; the parity
    split points to pairing after $N=28$, level spacing after $N=50$ and
    both after $N=82$. After $N=126$ the data do not fix the sign.

4.  *Models.* Every model reproduces shell curvature best and the
    odd-nucleon contrast worst; three of four do worse than zero for
    $C$, and all four add odd--even structure that is absent from the
    data in quiet mass ranges.

5.  *Shape and pairing.* Shell curvature and odd--even gradient are
    weakly but robustly anticorrelated, most strongly in the
    shape-transition regions; HFB-27 and BSkG4 reproduce this, WS4 has
    the opposite sign.

6.  *Doubly magic cores.* The odd-proton quench reaches about $-400$ keV
    next to $^{132}$Sn and $^{208}$Pb and recovers within a few
    neutrons; AME2026 now shows the recovery in Sb as in Bi.

7.  *New masses.* Across AME2016, AME2020 and AME2026 the largest
    changes of the filters trace to state assignments, which the filters
    detect automatically; two of the three remaining candidates for
    missing structure lie at $N-Z=2$.

#### Outlook.

The most informative next measurements are $^{139,140}$Sb with their Sn
and Te neighbours (and a more precise $^{138}$Sb), Bi and Po beyond
$N=132$, the $N-Z=0$--2 neighbours of $^{80}$Y and $^{68}$As, and a new
$^{67}$Fe ground-state mass. On the theory side, the parity-split
post-closure means, the $K$--$\bar{A}$ statistic and the quenching
profiles of Fig. 10 are compact benchmarks for energy-density
functionals and shell-model Hamiltonians. The filters, with their
kernels and uncertainties, can be added to the CoN_PT chart \[64\] so
that every new mass is placed immediately in its chart-wide context.

# Derivations {#app:proofs}

## Kernel of $R_n$ {#app:kernel}

From Eq. (1),
$S_{2n}(N\pm1)=\mathrm{ME}(N\pm1-2)+2\mathrm{ME}(n)-\mathrm{ME}(N\pm1)$,
so $$\begin{aligned}
&\tfrac{1}{2}[S_{2n}(N-1)+S_{2n}(N+1)]\\
&\quad=\tfrac{1}{2}[\mathrm{ME}(N-3)-\mathrm{ME}(N-1)\\
&\qquad\;+\mathrm{ME}(N-1)-\mathrm{ME}(N+1)]+2\mathrm{ME}(n)\\
&\quad=\tfrac{1}{2}[\mathrm{ME}(N-3)-\mathrm{ME}(N+1)]+2\mathrm{ME}(n).
\end{aligned}$$ Subtracting this from
$S_{2n}(N)=\mathrm{ME}(N-2)-\mathrm{ME}(N)+2\mathrm{ME}(n)$ gives
Eq. (4); $\mathrm{ME}(N-1)$ cancels. Expanding $D(N)-D(N-2)$ reproduces
the same four terms, which proves the second form.

## Taylor expansion {#app:taylor}

With $x_0=N-1$ the weights $(\tfrac{1}{2},-1,1,-\tfrac{1}{2})$ sit at
$j=(2,1,-1,-2)$. Then $\sum w_j j^m=0$ for even $m$ (antisymmetry),
$\sum w_jj=\tfrac{1}{2}\cdot2-1-1+\tfrac{1}{2}\cdot2=0$,
$\sum w_jj^3=4-1-1+4=6$ and $\sum w_jj^5=16-1-1+16=30$. Hence
$R_n=\sum_m \mathrm{ME}^{(m)}(x_0)\sum_j w_jj^m/m!=\mathrm{ME}'''(x_0)+\tfrac{30}{120}\mathrm{ME}^{(5)}(x_0)+\ldots$,
Eq. (5).

## Identity and sum rule

$(-1)^N R_n(N)=\tfrac{1}{2}(-1)^ND(N)-\tfrac{1}{2}(-1)^{N-2}D(N-2)=\Delta^{(3)}(N)-\Delta^{(3)}(N-2)$.
Summing over $N+2,\ldots,N+2m$ telescopes to Eq. (7).

## Decomposition {#app:decomp}

With $S_{2n}=g+(-1)^NA$,
$R_n(N)=g_N-\tfrac{1}{2}(g_{N-1}+g_{N+1})+(-1)^NA_N-\tfrac{1}{2}[(-1)^{N-1}A_{N-1}+(-1)^{N+1}A_{N+1}]
=-\tfrac{1}{2}\Delta^2g_N+(-1)^N[A_N+\tfrac{1}{2}(A_{N-1}+A_{N+1})]$.
Multiplying by $(-1)^N$ gives Eq. (9). Adding $R_n(N)$ and $R_n(N+1)$
cancels the leading $A$ terms, leaving
$K=-\tfrac{1}{2}(\Delta^2g_N+\Delta^2g_{N+1})+(-1)^N[A_N-A_{N+1}+\tfrac{1}{2}(A_{N-1}-A_{N+2})]$,
in which $A$ enters only through differences. Adding
$R^{\mathrm{OES}}(N)$ and $R^{\mathrm{OES}}(N+1)$ leaves the background
as $-\tfrac{1}{4}(-1)^N(\Delta^2g_N-\Delta^2g_{N+1})$, a third
difference of $g$.

## Orthogonality of $K$ and $\bar{A}$ {#app:ortho}

About $N-\tfrac{1}{2}$ the $K$ weights at offsets
$(+\tfrac{5}{2},\ldots,-\tfrac{5}{2})$ are
$(\tfrac{1}{2},-\tfrac{1}{2},-1,1,\tfrac{1}{2},-\tfrac{1}{2})$,
antisymmetric; the $\bar{A}$ weights are
$(-1)^N(-\tfrac{1}{4},\tfrac{3}{4},-\tfrac{1}{2},-\tfrac{1}{2},\tfrac{3}{4},-\tfrac{1}{4})$,
symmetric. The scalar product of an antisymmetric and a symmetric vector
vanishes, so for uncorrelated equal mass errors
$\mathrm{cov}(K,\bar{A})=\sigma_m^2\sum w^Kw^{\bar{A}}=0$.

## $G_{\mathrm{OES}}$ as curvature of $\Delta^{(3)}$

By Eq. (6),
$R^{\mathrm{OES}}(N_0+2)-R^{\mathrm{OES}}(N_0)=\Delta^{(3)}(N_0+2)-2\Delta^{(3)}(N_0)+\Delta^{(3)}(N_0-2)$
and similarly for $N_0+3,N_0+1$; half their sum is Eq. (12). Collecting
the kernels of the four $R_n$ values gives the eight weights quoted,
with $\sum w^2=4.5$.

## Odd-nucleon contrast

$C=R^{\mathrm{OES}}(Z,N)-\tfrac{1}{2}[R^{\mathrm{OES}}(Z-1,N)+R^{\mathrm{OES}}(Z+1,N)]$;
applying Eq. (6) to each term and regrouping gives
$C_\Delta(Z,N)-C_\Delta(Z,N-2)$. Its kernel has twelve masses with
$\sum w^2=3.75$.

## Proofs of the further identities {#app:newproofs}

*Eq. (15).*
$\delta_{2n}(N)-\delta_{2n}(N-1)=S_{2n}(N)-S_{2n}(N+2)-S_{2n}(N-1)+S_{2n}(N+1)$.
From Eq. (3),
$R_n(N)+R_n(N+1)=S_{2n}(N)+S_{2n}(N+1)-\tfrac12[S_{2n}(N-1)+S_{2n}(N+1)+S_{2n}(N)+S_{2n}(N+2)]
=\tfrac12[S_{2n}(N)+S_{2n}(N+1)-S_{2n}(N-1)-S_{2n}(N+2)]$, which is half
the previous line.

*Eq. (16).* With
$D(N)=\mathrm{ME}(N+1)-2\mathrm{ME}(N)+\mathrm{ME}(N-1)=-\delta^2_N B$
(the linear terms of $B$ cancel),
$\tfrac14[\Delta^{(3)}(N-1)+2\Delta^{(3)}(N)+\Delta^{(3)}(N+1)]=\tfrac{(-1)^N}{8}[-D(N-1)+2D(N)-D(N+1)]=\tfrac{(-1)^N}{8}\delta^4_N B$,
and $\delta^4_N B=B(N+2)-4B(N+1)+6B(N)-4B(N-1)+B(N-2)$.

*Eq. (17).*
$\Delta^{(3)}_n(Z,N)=\tfrac12(-1)^N\delta^2_N\mathrm{ME}(Z,N)$, so
$C_{\Delta,n}=\tfrac12(-1)^N\delta^2_N[\mathrm{ME}(Z,N)-\tfrac12\mathrm{ME}(Z-1,N)-\tfrac12\mathrm{ME}(Z+1,N)]=-\tfrac14(-1)^N\delta^2_N\delta^2_Z\mathrm{ME}$.
The same steps with $N\leftrightarrow Z$ give
$C_{\Delta,p}=-\tfrac14(-1)^Z\delta^2_Z\delta^2_N\mathrm{ME}$; the
difference operators commute, hence
$C_{\Delta,n}=(-1)^{N+Z}C_{\Delta,p}$.

# Validation {#app:validation}

Every number, figure and table was checked in independent ways, with the
reports distributed with this paper (fact-check report, English and
Chinese). *Way A* re-reads every mass and model table with a separate
parser (the model column is located from the file header, not from the
package's fixed columns) and recomputes every filter value from its
textbook definition. *Way B* recomputes the derived results (frequency
responses, post-closure means, explained variances, pairing-law fits,
rankings, correlations) by different code paths. *Way C* tests against
external facts and for robustness: published model accuracies (Table 2),
the dependence of every conclusion on the averaging window, and artefact
tests for the $K$--$\bar{A}$ correlation. *Way D* re-derives the
comparison with the established filters of Sec. 4: the textbook formulas
for $\Delta^{(3,4,5)}$, $\delta_{2n}$ and $\delta V_{pn}$ are written
out independently, their explained variances are recomputed with the
independent model reader, the identities $R^{\mathrm{OES}}=(-1)^N R_n$
and Eq. (15) are tested on every nucleus, and every response quoted in
Table 3 is recomputed on synthetic surfaces. In addition, an automatic
layout audit measures every text box and data mark of every figure after
rendering and reports overlapping text, legends covering data, labels or
legends crossing a frame, and fonts below 6 pt. Table 16 summarises the
outcome. The one item marked NOT ROBUST is the rise after $N=126$, which
the text reports as window-dependent.

::: {#tab:validation}
  Check                                                  Result
  ------------------------------------------------------ ------------------------------------------------------
  identity tests on synthetic and random mass surfaces   15/15 PASS
  fact checks, AME2026 (ways A/B/C)                      107/108 PASS, 1 NOT ROBUST, 0 FAIL
  fact checks, AME2020 (ways A/B/C)                      107/108 PASS, 1 NOT ROBUST, 0 FAIL
  $C_{\Delta,n}=(-1)^{N+Z}C_{\Delta,p}$ on AME2026       3131 nuclides, max dev. 0 keV
  NUBASE rounding vs mass_1 (clean filter values)        31159 values: rms 1.1, max 9.9 keV ($\le0.18\sigma$)
  figure layout audit (EN + ZH figures)                  28 figures, 0 issues

  : **Table 16.** Validation summary.
:::

# Code, reproducibility and how to rebuild everything {#app:code}

The package `oes` (readers, kernel engine, statistics, plot style,
layout audit) and the scripts `run_all_v3.sh` (analysis of both
editions, diagnostics, comparison with the established filters, fact
checks and edition comparisons), `make_figures.py` (`–lang en|zh`),
`make_tables.py`, `make_tables_v3.py`, `make_v3_macros.py`,
`make_bib.py` and `build_v3.sh` regenerate every number, figure and
table of this paper and of its Chinese edition, which differs only in
language. `tests/test_identities.py` checks all identities on synthetic
and random mass surfaces. Input files and their SHA-256 hashes are
listed in `data/README.md`; the manual describes every function and
every figure, and how to change them.

# About this private report {#app:private}

This report is for the author's own use. It contains the complete paper
(preceding sections) and, in the following appendices, every principle,
check, intermediate result and figure behind it, so that each statement
can be traced to its data and its verification without running the code.
Its English and Chinese editions have identical content.

# Data provenance and readers

::: longtable
p0.30p0.24rl File & Content & Entries & SHA-256 (16)\
`data/ame2026/mass_1.mas26` & AME2026 masses, unrounded (primary) & 3723
& `475e2b8e092ccb12`\
`data/ame2026/nubase_1.mas26` & NUBASE2026, rounded (rounding test) &
3723 & `ba2a259fac030247`\
`data/raw/2020_nubase_4.mas20.txt` & NUBASE2020 / AME2020 & 3558 &
`a05ad6e7a441233c`\
`data/raw/2016_nubase2016.txt` & NUBASE2016 / AME2016 & 3436 &
`d810e646bc24c76e`\
`data/raw/2014-WS4-RIPL4.dat` & WS4, RIPL-4 & 10237 &
`95f122e08bbe5824`\
`data/raw/2013-HFB27-RIPL4.dat` & HFB-27, RIPL-4 & 10175 &
`a263384708c67e00`\
`data/raw/2012-FRDM-RIPL4.dat` & FRDM-2012, RIPL-4 & 9318 &
`585e4875bebad3d7`\
`data/raw/2025-BSkG4.txt` & BSkG4, nucleardatapy 1.0.2 & 7843 &
`0fbda69eb0887f33`\
:::

RIPL-4 files: github.com/IAEA-NDS/RIPL-4, commit 9fab0be (12 November
2026). Each model table is read by two independent readers (package
reader with fixed columns; fact-check reader locating the column from
the file header); they agree on every entry (check A3 and the reader
test in the build log). Model accuracies against measured masses are
given in Table 2. Rounding test: 31159 clean filter values evaluated on
rounded NUBASE2026 and on unrounded mass_1.mas26 differ by 1.12 keV rms
and at most 9.9 keV, i.e. at most 0.18 of their uncertainty.

# Identity tests

tests/test_identities.py evaluates every identity of Sec. 2 on synthetic
and random mass surfaces:

::: longtable
lp0.46p0.34 Status & Identity & Result\
PASS & `R kernel == S2 definition` & max dev 4.1e-12 keV\
PASS & `Roes == D3(N) - D3(N-2)` & max dev 9.1e-13 keV\
PASS & `R kills quadratic + constant OES` & max R 0.0e+00\
PASS & `R of 2N^3 equals 12 (= d3ME/dN3)` & value 12.0\
PASS & `K . Abar kernels orthogonal` & dot 0.0\
PASS & `G == 1/2 sum of same-parity d2(D3)` & max dev 1.8e-12 keV\
PASS & `kernel norms` & {'CD': 2.25, 'D3': 1.5, 'R': 2.5, 'K': 3.0,
'Abar': 1.75, 'G': 4.5, 'C\
PASS & `mass_1 reader (synthetic line)` & {(50, 82): Entry(me=-76546.6,
sigma=2.0, extrapolated=False)}\
PASS & `C == CD(N) - CD(N-2)` & max dev 1.8e-12 keV\
PASS & `k_CD kernel == CD definition` & max dev 9.1e-13 keV\
PASS & `K == [d2n(N) - d2n(N-1)]/2` & max dev 2.7e-12 keV\
PASS & `Delta5 == [D3(N-1)+2D3(N)+D3(N+1)]/4` & max dev 4.5e-13 keV\
PASS & `NUBASE token reader == fixed columns (2020)` & 3558 nuclides\
PASS & `C_Dn = (-1)^(N+Z) C_Dp` & (random surface) max dev 3.6e-11 keV\
PASS & `C_Dn = -(1/4)(-1)^N d2_N d2_Z ME` & max dev 3.6e-11 keV\
:::

# All fact checks on AME2026 {#app:fc26}

107 of 108 checks pass, 1 is not robust, 0 fail. Way A: independent
parser and textbook definitions; way B: independent recomputation; way
C: external facts and robustness.

::: longtable
p0.09lp0.09p0.23p0.14p0.17l ID & Way & Where & Claim & Expected &
Observed & Status\
A0 & A & Sec. 3 & n and 1H mass excesses read; they cancel exactly in
every filter kernel & present; sum of weights = 0 and first moment = 0
for every k & ME(n)=8071.31807, ME(1H)=7288.971083 keV & PASS\
A1 & A & Sec. 3 & ground-state count and measured count & 3723 / 2687 &
3723 / 2687 & PASS\
A2-D3 & A & all & every D3 value equals its textbook definition & \<
1e-6 keV & max 1.6e-11 keV over 6850 rows & PASS\
A2-R & A & all & every R value equals its textbook definition & \< 1e-6
keV & max 3.0e-11 keV over 6261 rows & PASS\
A2-Roes & A & all & every Roes value equals its textbook definition & \<
1e-6 keV & max 3.0e-11 keV over 6261 rows & PASS\
A2-K & A & all & every K value equals its textbook definition & \< 1e-6
keV & max 3.1e-11 keV over 5968 rows & PASS\
A2-Abar & A & all & every Abar value equals its textbook definition & \<
1e-6 keV & max 5.0e-08 keV over 5968 rows & PASS\
A2-CD & A & all & every CD value equals its textbook definition & \<
1e-6 keV & max 5.0e-08 keV over 6262 rows & PASS\
A2-G & A & all & every G value equals its textbook definition & \< 1e-6
keV & max 5.0e-08 keV over 5385 rows & PASS\
A2-C & A & all & every C value equals its textbook definition & \< 1e-6
keV & max 5.0e-08 keV over 5681 rows & PASS\
A3-WS4 & A & Fig. 7, Fig. 8 & WS4 filter values equal independent
recomputation & \< 1e-6 keV & max 2.2e-11 keV over 16940 rows & PASS\
A3-HFB-27 & A & Fig. 7, Fig. 8 & HFB-27 filter values equal independent
recomputation & \< 1e-6 keV & max 2.9e-11 keV over 16940 rows & PASS\
A3-FRDM-2012 & A & Fig. 7, Fig. 8 & FRDM-2012 filter values equal
independent recomputation & \< 1e-6 keV & max 4.0e-11 keV over 16940
rows & PASS\
A3-BSkG4 & A & Fig. 7, Fig. 8 & BSkG4 filter values equal independent
recomputation & \< 1e-6 keV & max 6.4e-11 keV over 16862 rows & PASS\
A4 & A & Sec. 3 & 'measured' flag of R_n equals independent check of the
4 masses & 0 mismatches & 0 mismatches & PASS\
B1-D3 & B & Fig. 1 & H(k) of D3 equals closed form & \< 1e-12 & 2.2e-16
& PASS\
B1-R & B & Fig. 1 & H(k) of R equals closed form & \< 1e-12 & 8.9e-16 &
PASS\
B1-K & B & Fig. 1 & H(k) of K equals closed form & \< 1e-12 & 8.9e-16 &
PASS\
B1-Abar & B & Fig. 1 & H(k) of Abar equals closed form & \< 1e-12 &
8.9e-16 & PASS\
B1-G & B & Fig. 1 & H(k) of G equals closed form & \< 1e-12 & 1.3e-15 &
PASS\
B2-N28 & B & Fig. 7, Tab. 6 & post-closure mean after N28 & 54.4
\[25.0,83.9\] & 54.4 \[25.0,85.1\] & PASS\
B2-N50 & B & Fig. 7, Tab. 6 & post-closure mean after N50 & 50.3
\[42.4,57.8\] & 50.3 \[42.3,58.2\] & PASS\
B2-N82 & B & Fig. 7, Tab. 6 & post-closure mean after N82 & 55.7
\[46.5,65.1\] & 55.7 \[46.5,64.7\] & PASS\
B2-N126 & B & Fig. 7, Tab. 6 & post-closure mean after N126 & 21.9
\[2.0,41.8\] & 21.9 \[0.5,41.2\] & PASS\
B2-Z28 & B & Fig. 7, Tab. 6 & post-closure mean after Z28 & 112.7
\[78.9,145.5\] & 112.7 \[78.3,143.9\] & PASS\
B2-Z50 & B & Fig. 7, Tab. 6 & post-closure mean after Z50 & 79.3
\[66.2,91.5\] & 79.3 \[67.0,92.4\] & PASS\
B2-Z82 & B & Fig. 7, Tab. 6 & post-closure mean after Z82 & 72.6
\[57.9,87.1\] & 72.6 \[58.4,86.7\] & PASS\
B3-n-Roes-WS4 & B & Fig. 8, Tab. 7 & explained variance Roes WS4 (n) &
0.5971 & 0.5971 & PASS\
B3-n-Roes-HFB-27 & B & Fig. 8, Tab. 7 & explained variance Roes HFB-27
(n) & -0.3016 & -0.3016 & PASS\
B3-n-Roes-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance Roes
FRDM-2012 (n) & 0.3947 & 0.3947 & PASS\
B3-n-Roes-BSkG4 & B & Fig. 8, Tab. 7 & explained variance Roes BSkG4 (n)
& 0.1341 & 0.1341 & PASS\
B3-n-Abar-WS4 & B & Fig. 8, Tab. 7 & explained variance Abar WS4 (n) &
0.4943 & 0.4943 & PASS\
B3-n-Abar-HFB-27 & B & Fig. 8, Tab. 7 & explained variance Abar HFB-27
(n) & -0.6905 & -0.6905 & PASS\
B3-n-Abar-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance Abar
FRDM-2012 (n) & 0.2912 & 0.2912 & PASS\
B3-n-Abar-BSkG4 & B & Fig. 8, Tab. 7 & explained variance Abar BSkG4 (n)
& -0.0631 & -0.0631 & PASS\
B3-n-G-WS4 & B & Fig. 8, Tab. 7 & explained variance G WS4 (n) & 0.5680
& 0.5680 & PASS\
B3-n-G-HFB-27 & B & Fig. 8, Tab. 7 & explained variance G HFB-27 (n) &
-0.3213 & -0.3213 & PASS\
B3-n-G-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance G FRDM-2012
(n) & 0.3540 & 0.3540 & PASS\
B3-n-G-BSkG4 & B & Fig. 8, Tab. 7 & explained variance G BSkG4 (n) &
0.0658 & 0.0658 & PASS\
B3-n-K-WS4 & B & Fig. 8, Tab. 7 & explained variance K WS4 (n) & 0.7272
& 0.7272 & PASS\
B3-n-K-HFB-27 & B & Fig. 8, Tab. 7 & explained variance K HFB-27 (n) &
0.2349 & 0.2349 & PASS\
B3-n-K-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance K FRDM-2012
(n) & 0.5384 & 0.5384 & PASS\
B3-n-K-BSkG4 & B & Fig. 8, Tab. 7 & explained variance K BSkG4 (n) &
0.4063 & 0.4063 & PASS\
B3-n-C-WS4 & B & Fig. 8, Tab. 7 & explained variance C WS4 (n) & 0.2833
& 0.2833 & PASS\
B3-n-C-HFB-27 & B & Fig. 8, Tab. 7 & explained variance C HFB-27 (n) &
-1.6304 & -1.6304 & PASS\
B3-n-C-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance C FRDM-2012
(n) & -0.5333 & -0.5333 & PASS\
B3-n-C-BSkG4 & B & Fig. 8, Tab. 7 & explained variance C BSkG4 (n) &
-0.7987 & -0.7987 & PASS\
B3-p-Roes-WS4 & B & Fig. 8, Tab. 7 & explained variance Roes WS4 (p) &
0.5458 & 0.5458 & PASS\
B3-p-Roes-HFB-27 & B & Fig. 8, Tab. 7 & explained variance Roes HFB-27
(p) & -0.3804 & -0.3804 & PASS\
B3-p-Roes-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance Roes
FRDM-2012 (p) & 0.3055 & 0.3055 & PASS\
B3-p-Roes-BSkG4 & B & Fig. 8, Tab. 7 & explained variance Roes BSkG4 (p)
& 0.0439 & 0.0439 & PASS\
B3-p-Abar-WS4 & B & Fig. 8, Tab. 7 & explained variance Abar WS4 (p) &
0.4655 & 0.4655 & PASS\
B3-p-Abar-HFB-27 & B & Fig. 8, Tab. 7 & explained variance Abar HFB-27
(p) & -0.6988 & -0.6988 & PASS\
B3-p-Abar-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance Abar
FRDM-2012 (p) & 0.1993 & 0.1993 & PASS\
B3-p-Abar-BSkG4 & B & Fig. 8, Tab. 7 & explained variance Abar BSkG4 (p)
& -0.1282 & -0.1282 & PASS\
B3-p-G-WS4 & B & Fig. 8, Tab. 7 & explained variance G WS4 (p) & 0.4741
& 0.4741 & PASS\
B3-p-G-HFB-27 & B & Fig. 8, Tab. 7 & explained variance G HFB-27 (p) &
-0.3938 & -0.3938 & PASS\
B3-p-G-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance G FRDM-2012
(p) & 0.2085 & 0.2085 & PASS\
B3-p-G-BSkG4 & B & Fig. 8, Tab. 7 & explained variance G BSkG4 (p) &
0.0016 & 0.0016 & PASS\
B3-p-K-WS4 & B & Fig. 8, Tab. 7 & explained variance K WS4 (p) & 0.6577
& 0.6577 & PASS\
B3-p-K-HFB-27 & B & Fig. 8, Tab. 7 & explained variance K HFB-27 (p) &
0.2168 & 0.2168 & PASS\
B3-p-K-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance K FRDM-2012
(p) & 0.4599 & 0.4599 & PASS\
B3-p-K-BSkG4 & B & Fig. 8, Tab. 7 & explained variance K BSkG4 (p) &
0.3092 & 0.3092 & PASS\
B3-p-C-WS4 & B & Fig. 8, Tab. 7 & explained variance C WS4 (p) & 0.3088
& 0.3088 & PASS\
B3-p-C-HFB-27 & B & Fig. 8, Tab. 7 & explained variance C HFB-27 (p) &
-1.6661 & -1.6661 & PASS\
B3-p-C-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance C FRDM-2012
(p) & -0.2244 & -0.2244 & PASS\
B3-p-C-BSkG4 & B & Fig. 8, Tab. 7 & explained variance C BSkG4 (p) &
-0.7074 & -0.7074 & PASS\
B4-n-odd & B & Fig. 6, Tab. 5 & pairing-law fit n odd & c=3.151 MeV
a=0.204 b=7.64 & c=3.151 MeV a=0.204 b=7.64 & PASS\
B4-n-even & B & Fig. 6, Tab. 5 & pairing-law fit n even & c=7.629 MeV
a=0.351 b=6.61 & c=7.629 MeV a=0.351 b=6.61 & PASS\
B4-p-odd & B & Fig. 6, Tab. 5 & pairing-law fit p odd & c=3.037 MeV
a=0.217 b=6.92 & c=3.037 MeV a=0.217 b=6.92 & PASS\
B4-p-even & B & Fig. 6, Tab. 5 & pairing-law fit p even & c=13.434 MeV
a=0.447 b=1.66 & c=13.434 MeV a=0.447 b=1.66 & PASS\
B5-d-1 & B & Fig. 10 & chart-average C_Delta at d=-1 & -347.6 (n=32) &
-347.6 (n=32) & PASS\
B5-d0 & B & Fig. 10 & chart-average C_Delta at d=0 & -237.8 (n=30) &
-237.8 (n=30) & PASS\
B5-d1 & B & Fig. 10 & chart-average C_Delta at d=1 & -235.4 (n=32) &
-235.4 (n=32) & PASS\
B5-d2 & B & Fig. 10 & chart-average C_Delta at d=2 & -279.5 (n=30) &
-279.5 (n=30) & PASS\
B5-d4 & B & Fig. 10 & chart-average C_Delta at d=4 & -312.8 (n=31) &
-312.8 (n=31) & PASS\
B6-Sb83 & B & Fig. 10, Tab. 8 & C_Delta(Sb, N=83) & -396.77 +- 3.85 keV
& -396.77 keV & PASS\
B6-Sb84 & B & Fig. 10, Tab. 8 & C_Delta(Sb, N=84) & -367.24 +- 4.79 keV
& -367.24 keV & PASS\
B6-Bi127 & B & Fig. 10, Tab. 8 & C_Delta(Bi, N=127) & -415.10 +- 1.03
keV & -415.10 keV & PASS\
B6-Bi132 & B & Fig. 10, Tab. 8 & C_Delta(Bi, N=132) & -116.54 +- 16.49
keV & -116.54 keV & PASS\
B7 & B & Fig. 12, Tab. 10 & top-5 neutron consensus misses and the
number of neutron windows with minz \> 2 & \[(20, 27), (21, 27), (37,
50), (20, 29), (48, 80)\]; 4 above & \[(20, 27), (21, 27), (37, 50),
(20, 29), (48, 80)\]; 4 above 2 (max 2.6 & PASS\
B8 & B & Fig. 9 & Spearman K-Abar (neutrons) & -0.3231 (n=1525) &
-0.3231 (n=1525) & PASS\
C1-WS4 & C & Tab. 2 & WS4 mass rms vs the analysed edition is consistent
with the published value & 295 keV on 2457 AME2020 masses \[RIPL-4
readme\]; 298 keV on 2 & 309 keV & PASS\
C1-FRDM-2012 & C & Tab. 2 & FRDM-2012 mass rms vs the analysed edition
is consistent with the published value & 559.5 keV on 2149 AME2003
masses \[Moller 2016\] & 614 keV & PASS\
C1-BSkG4 & C & Tab. 2 & BSkG4 mass rms vs the analysed edition is
consistent with the published value & 633 keV on 2457 AME2020 masses
\[Grams 2025\] & 632 keV & PASS\
C1-HFB-27 & C & Tab. 2 & HFB-27 mass rms vs the analysed edition is
consistent with the published value & 518 keV on 2457 AME2020 masses
\[RIPL-4 readme\]; 500 keV on 2 & 533 keV & PASS\
C2-N28 & C & Fig. 7 & rise of D3 after N28 is positive for every window
& all \> 0 & +54, +95, +73, +78 & PASS\
C2-N50 & C & Fig. 7 & rise of D3 after N50 is positive for every window
& all \> 0 & +50, +32, +35, +56 & PASS\
C2-N82 & C & Fig. 7 & rise of D3 after N82 is positive for every window
& all \> 0 & +56, +64, +54, +76 & PASS\
C2-N126 & C & Fig. 7 & rise of D3 after N126 is positive for every
window & all \> 0 & +22, +43, -8, -23 & NOT ROBUST\
C2-Z28 & C & Fig. 7 & rise of D3 after Z28 is positive for every window
& all \> 0 & +113, +131, +79, +104 & PASS\
C2-Z50 & C & Fig. 7 & rise of D3 after Z50 is positive for every window
& all \> 0 & +79, +91, +64, +71 & PASS\
C2-Z82 & C & Fig. 7 & rise of D3 after Z82 is positive for every window
& all \> 0 & +73, +74, +45, +45 & PASS\
C3 & C & Fig. 8 & K easiest and C hardest for every model and both axes,
also for A\>=60 & K max, C min in all 8 cases & n/WS4:K=0.70,C=0.08;
n/HFB-27:K=0.33,C=-2.40; n/FRDM-2012:K=0.57,C=-0. & PASS\
C4 & C & Fig. 9 & anticorrelation is not an artefact & same sign both
parities; z\>\>3 vs null; synthetic \~0 & even -0.30, odd -0.34;
z=-16.4; synthetic 0.000+-0.086 & PASS\
C5-Sb & C & Fig. 10 & Sb at N=83 is among the deepest quenches at d=1 &
value \< chart mean -235 by \>\> sigma & -396.8 +- 3.8 keV; rank 3 of 32
(1 = deepest); chain values -828..-61 & PASS\
C5-Bi & C & Fig. 10 & Bi at N=127 is among the deepest quenches at d=1 &
value \< chart mean -235 by \>\> sigma & -415.1 +- 1.0 keV; rank 1 of 32
(1 = deepest); chain values -828..-61 & PASS\
D1 & D & & explained variances of the established filters (four models)
& diff \< 5e-4 & max diff 2.2e-16; D3: 2340 values with all four models
(of 2356 clea & PASS\
D2 & D & & R\^OES = (-1)\^N R_n and K(N+1/2) = \[delta_2n(N) -
delta_2n(N-1)\]/2 (Eq. Kdelta) on every nucleus & \< 1e-6 keV & max
0.0e+00 (3251), 7.3e-12 (3135) keV & PASS\
D3 & D & & kernel cosine of K and Abar is 0 at both parities & cos \<
1e-12 & 0.0e+00, 0.0e+00 & PASS\
D4-1 & D & & Delta3, Delta4, Delta5 return Delta for constant staggering
& exact & holds & PASS\
D4-2 & D & & delta_2n and all new filters return 0 for constant
staggering & exact & holds & PASS\
D4-3 & D & & R\^OES and Abar return 2g, K and G return 0, for a linear
slope & exact & holds & PASS\
D4-4 & D & & curvature leak: delta_2n -4c (even N) and 0 (odd N); K +-2c
& exact & holds & PASS\
D4-5 & D & & kink peaks: delta_2n 1000, Delta3 250, K 250, Abar 125 keV
& exact & holds & PASS\
D4-6 & D & & dVpn returns -a for aNZ and 0 for odd-odd eps; C_Delta 0
and +-eps & exact & holds & PASS\
D5 & D & & C_Delta and delta V_pn are uncorrelated on the data & rho \<
0.05 (json 0.006, n=1857) & rho = 0.006, n = 1857 & PASS\
D6 & D & & noise ceiling of Delta3 from the mass uncertainties & 0.9985
& 0.9985 & PASS\
:::

# All fact checks on AME2020 {#app:fc20}

107 of 108 checks pass, 1 is not robust, 0 fail. Way A: independent
parser and textbook definitions; way B: independent recomputation; way
C: external facts and robustness.

::: longtable
p0.09lp0.09p0.23p0.14p0.17l ID & Way & Where & Claim & Expected &
Observed & Status\
A0 & A & Sec. 3 & n and 1H mass excesses read; they cancel exactly in
every filter kernel & present; sum of weights = 0 and first moment = 0
for every k & ME(n)=8071.3181, ME(1H)=7288.971064 keV & PASS\
A1 & A & Sec. 3 & ground-state count and measured count & 3558 / 2550 &
3558 / 2550 & PASS\
A2-D3 & A & all & every D3 value equals its textbook definition & \<
1e-6 keV & max 1.2e-11 keV over 6523 rows & PASS\
A2-R & A & all & every R value equals its textbook definition & \< 1e-6
keV & max 2.6e-11 keV over 5934 rows & PASS\
A2-Roes & A & all & every Roes value equals its textbook definition & \<
1e-6 keV & max 2.6e-11 keV over 5934 rows & PASS\
A2-K & A & all & every K value equals its textbook definition & \< 1e-6
keV & max 2.3e-11 keV over 5641 rows & PASS\
A2-Abar & A & all & every Abar value equals its textbook definition & \<
1e-6 keV & max 5.0e-08 keV over 5641 rows & PASS\
A2-CD & A & all & every CD value equals its textbook definition & \<
1e-6 keV & max 5.0e-08 keV over 5938 rows & PASS\
A2-G & A & all & every G value equals its textbook definition & \< 1e-6
keV & max 3.0e-11 keV over 5061 rows & PASS\
A2-C & A & all & every C value equals its textbook definition & \< 1e-6
keV & max 5.0e-08 keV over 5357 rows & PASS\
A3-WS4 & A & Fig. 7, Fig. 8 & WS4 filter values equal independent
recomputation & \< 1e-6 keV & max 3.6e-11 keV over 15988 rows & PASS\
A3-HFB-27 & A & Fig. 7, Fig. 8 & HFB-27 filter values equal independent
recomputation & \< 1e-6 keV & max 1.8e-11 keV over 15988 rows & PASS\
A3-FRDM-2012 & A & Fig. 7, Fig. 8 & FRDM-2012 filter values equal
independent recomputation & \< 1e-6 keV & max 4.0e-11 keV over 15988
rows & PASS\
A3-BSkG4 & A & Fig. 7, Fig. 8 & BSkG4 filter values equal independent
recomputation & \< 1e-6 keV & max 6.4e-11 keV over 15940 rows & PASS\
A4 & A & Sec. 3 & 'measured' flag of R_n equals independent check of the
4 masses & 0 mismatches & 0 mismatches & PASS\
B1-D3 & B & Fig. 1 & H(k) of D3 equals closed form & \< 1e-12 & 2.2e-16
& PASS\
B1-R & B & Fig. 1 & H(k) of R equals closed form & \< 1e-12 & 8.9e-16 &
PASS\
B1-K & B & Fig. 1 & H(k) of K equals closed form & \< 1e-12 & 8.9e-16 &
PASS\
B1-Abar & B & Fig. 1 & H(k) of Abar equals closed form & \< 1e-12 &
8.9e-16 & PASS\
B1-G & B & Fig. 1 & H(k) of G equals closed form & \< 1e-12 & 1.3e-15 &
PASS\
B2-N28 & B & Fig. 7, Tab. 6 & post-closure mean after N28 & 58.1
\[24.4,90.5\] & 58.1 \[25.8,91.4\] & PASS\
B2-N50 & B & Fig. 7, Tab. 6 & post-closure mean after N50 & 50.7
\[41.1,59.6\] & 50.7 \[41.8,59.1\] & PASS\
B2-N82 & B & Fig. 7, Tab. 6 & post-closure mean after N82 & 52.5
\[42.7,62.4\] & 52.5 \[42.9,62.0\] & PASS\
B2-N126 & B & Fig. 7, Tab. 6 & post-closure mean after N126 & 23.2
\[3.6,43.0\] & 23.2 \[2.3,42.3\] & PASS\
B2-Z28 & B & Fig. 7, Tab. 6 & post-closure mean after Z28 & 114.1
\[78.8,148.5\] & 114.1 \[81.5,148.8\] & PASS\
B2-Z50 & B & Fig. 7, Tab. 6 & post-closure mean after Z50 & 91.2
\[79.1,103.6\] & 91.2 \[79.5,103.6\] & PASS\
B2-Z82 & B & Fig. 7, Tab. 6 & post-closure mean after Z82 & 74.0
\[59.0,88.9\] & 74.0 \[59.5,88.4\] & PASS\
B3-n-Roes-WS4 & B & Fig. 8, Tab. 7 & explained variance Roes WS4 (n) &
0.5968 & 0.5968 & PASS\
B3-n-Roes-HFB-27 & B & Fig. 8, Tab. 7 & explained variance Roes HFB-27
(n) & -0.2789 & -0.2789 & PASS\
B3-n-Roes-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance Roes
FRDM-2012 (n) & 0.3872 & 0.3872 & PASS\
B3-n-Roes-BSkG4 & B & Fig. 8, Tab. 7 & explained variance Roes BSkG4 (n)
& 0.1278 & 0.1278 & PASS\
B3-n-Abar-WS4 & B & Fig. 8, Tab. 7 & explained variance Abar WS4 (n) &
0.4996 & 0.4996 & PASS\
B3-n-Abar-HFB-27 & B & Fig. 8, Tab. 7 & explained variance Abar HFB-27
(n) & -0.6894 & -0.6894 & PASS\
B3-n-Abar-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance Abar
FRDM-2012 (n) & 0.2736 & 0.2736 & PASS\
B3-n-Abar-BSkG4 & B & Fig. 8, Tab. 7 & explained variance Abar BSkG4 (n)
& -0.0544 & -0.0544 & PASS\
B3-n-G-WS4 & B & Fig. 8, Tab. 7 & explained variance G WS4 (n) & 0.5697
& 0.5697 & PASS\
B3-n-G-HFB-27 & B & Fig. 8, Tab. 7 & explained variance G HFB-27 (n) &
-0.3411 & -0.3411 & PASS\
B3-n-G-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance G FRDM-2012
(n) & 0.3366 & 0.3366 & PASS\
B3-n-G-BSkG4 & B & Fig. 8, Tab. 7 & explained variance G BSkG4 (n) &
0.0755 & 0.0755 & PASS\
B3-n-K-WS4 & B & Fig. 8, Tab. 7 & explained variance K WS4 (n) & 0.7217
& 0.7217 & PASS\
B3-n-K-HFB-27 & B & Fig. 8, Tab. 7 & explained variance K HFB-27 (n) &
0.2502 & 0.2502 & PASS\
B3-n-K-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance K FRDM-2012
(n) & 0.5302 & 0.5302 & PASS\
B3-n-K-BSkG4 & B & Fig. 8, Tab. 7 & explained variance K BSkG4 (n) &
0.3947 & 0.3947 & PASS\
B3-n-C-WS4 & B & Fig. 8, Tab. 7 & explained variance C WS4 (n) & 0.2054
& 0.2054 & PASS\
B3-n-C-HFB-27 & B & Fig. 8, Tab. 7 & explained variance C HFB-27 (n) &
-1.7244 & -1.7244 & PASS\
B3-n-C-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance C FRDM-2012
(n) & -0.6682 & -0.6682 & PASS\
B3-n-C-BSkG4 & B & Fig. 8, Tab. 7 & explained variance C BSkG4 (n) &
-0.9347 & -0.9347 & PASS\
B3-p-Roes-WS4 & B & Fig. 8, Tab. 7 & explained variance Roes WS4 (p) &
0.5328 & 0.5328 & PASS\
B3-p-Roes-HFB-27 & B & Fig. 8, Tab. 7 & explained variance Roes HFB-27
(p) & -0.2707 & -0.2707 & PASS\
B3-p-Roes-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance Roes
FRDM-2012 (p) & 0.2948 & 0.2948 & PASS\
B3-p-Roes-BSkG4 & B & Fig. 8, Tab. 7 & explained variance Roes BSkG4 (p)
& 0.0270 & 0.0270 & PASS\
B3-p-Abar-WS4 & B & Fig. 8, Tab. 7 & explained variance Abar WS4 (p) &
0.4495 & 0.4495 & PASS\
B3-p-Abar-HFB-27 & B & Fig. 8, Tab. 7 & explained variance Abar HFB-27
(p) & -0.5742 & -0.5742 & PASS\
B3-p-Abar-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance Abar
FRDM-2012 (p) & 0.1907 & 0.1907 & PASS\
B3-p-Abar-BSkG4 & B & Fig. 8, Tab. 7 & explained variance Abar BSkG4 (p)
& -0.0703 & -0.0703 & PASS\
B3-p-G-WS4 & B & Fig. 8, Tab. 7 & explained variance G WS4 (p) & 0.4494
& 0.4494 & PASS\
B3-p-G-HFB-27 & B & Fig. 8, Tab. 7 & explained variance G HFB-27 (p) &
-0.4373 & -0.4373 & PASS\
B3-p-G-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance G FRDM-2012
(p) & 0.2108 & 0.2108 & PASS\
B3-p-G-BSkG4 & B & Fig. 8, Tab. 7 & explained variance G BSkG4 (p) &
0.0744 & 0.0744 & PASS\
B3-p-K-WS4 & B & Fig. 8, Tab. 7 & explained variance K WS4 (p) & 0.6430
& 0.6430 & PASS\
B3-p-K-HFB-27 & B & Fig. 8, Tab. 7 & explained variance K HFB-27 (p) &
0.3123 & 0.3123 & PASS\
B3-p-K-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance K FRDM-2012
(p) & 0.4566 & 0.4566 & PASS\
B3-p-K-BSkG4 & B & Fig. 8, Tab. 7 & explained variance K BSkG4 (p) &
0.3141 & 0.3141 & PASS\
B3-p-C-WS4 & B & Fig. 8, Tab. 7 & explained variance C WS4 (p) & 0.1476
& 0.1476 & PASS\
B3-p-C-HFB-27 & B & Fig. 8, Tab. 7 & explained variance C HFB-27 (p) &
-1.6646 & -1.6646 & PASS\
B3-p-C-FRDM-2012 & B & Fig. 8, Tab. 7 & explained variance C FRDM-2012
(p) & -0.4053 & -0.4053 & PASS\
B3-p-C-BSkG4 & B & Fig. 8, Tab. 7 & explained variance C BSkG4 (p) &
-1.0558 & -1.0558 & PASS\
B4-n-odd & B & Fig. 6, Tab. 5 & pairing-law fit n odd & c=2.991 MeV
a=0.192 b=7.89 & c=2.991 MeV a=0.192 b=7.89 & PASS\
B4-n-even & B & Fig. 6, Tab. 5 & pairing-law fit n even & c=7.265 MeV
a=0.340 b=6.70 & c=7.265 MeV a=0.340 b=6.70 & PASS\
B4-p-odd & B & Fig. 6, Tab. 5 & pairing-law fit p odd & c=2.894 MeV
a=0.206 b=7.05 & c=2.894 MeV a=0.206 b=7.05 & PASS\
B4-p-even & B & Fig. 6, Tab. 5 & pairing-law fit p even & c=13.403 MeV
a=0.448 b=1.67 & c=13.403 MeV a=0.448 b=1.67 & PASS\
B5-d-1 & B & Fig. 10 & chart-average C_Delta at d=-1 & -343.9 (n=29) &
-343.9 (n=29) & PASS\
B5-d0 & B & Fig. 10 & chart-average C_Delta at d=0 & -232.5 (n=29) &
-232.5 (n=29) & PASS\
B5-d1 & B & Fig. 10 & chart-average C_Delta at d=1 & -236.2 (n=29) &
-236.2 (n=29) & PASS\
B5-d2 & B & Fig. 10 & chart-average C_Delta at d=2 & -277.6 (n=26) &
-277.6 (n=26) & PASS\
B5-d4 & B & Fig. 10 & chart-average C_Delta at d=4 & -315.0 (n=27) &
-315.0 (n=27) & PASS\
B6-Sb83 & B & Fig. 10, Tab. 8 & C_Delta(Sb, N=83) & -395.43 +- 4.02 keV
& -395.43 keV & PASS\
B6-Sb84 & B & Fig. 10, Tab. 8 & C_Delta(Sb, N=84) & -367.73 +- 4.78 keV
& -367.72 keV & PASS\
B6-Bi127 & B & Fig. 10, Tab. 8 & C_Delta(Bi, N=127) & -409.40 +- 3.20
keV & -409.40 keV & PASS\
B6-Bi132 & B & Fig. 10, Tab. 8 & C_Delta(Bi, N=132) & -112.15 +- 16.15
keV & -112.15 keV & PASS\
B7 & B & Fig. 12, Tab. 10 & top-5 neutron consensus misses and the
number of neutron windows with minz \> 2 & \[(20, 27), (21, 27), (37,
50), (20, 29), (48, 80)\]; 4 above & \[(20, 27), (21, 27), (37, 50),
(20, 29), (48, 80)\]; 4 above 2 (max 2.6 & PASS\
B8 & B & Fig. 9 & Spearman K-Abar (neutrons) & -0.3294 (n=1417) &
-0.3294 (n=1417) & PASS\
C1-WS4 & C & Tab. 2 & WS4 mass rms vs the analysed edition is consistent
with the published value & 295 keV on 2457 AME2020 masses \[RIPL-4
readme\]; 298 keV on 2 & 295 keV & PASS\
C1-FRDM-2012 & C & Tab. 2 & FRDM-2012 mass rms vs the analysed edition
is consistent with the published value & 559.5 keV on 2149 AME2003
masses \[Moller 2016\] & 606 keV & PASS\
C1-BSkG4 & C & Tab. 2 & BSkG4 mass rms vs the analysed edition is
consistent with the published value & 633 keV on 2457 AME2020 masses
\[Grams 2025\] & 633 keV & PASS\
C1-HFB-27 & C & Tab. 2 & HFB-27 mass rms vs the analysed edition is
consistent with the published value & 518 keV on 2457 AME2020 masses
\[RIPL-4 readme\]; 500 keV on 2 & 518 keV & PASS\
C2-N28 & C & Fig. 7 & rise of D3 after N28 is positive for every window
& all \> 0 & +58, +102, +64, +72 & PASS\
C2-N50 & C & Fig. 7 & rise of D3 after N50 is positive for every window
& all \> 0 & +51, +34, +35, +58 & PASS\
C2-N82 & C & Fig. 7 & rise of D3 after N82 is positive for every window
& all \> 0 & +53, +60, +55, +80 & PASS\
C2-N126 & C & Fig. 7 & rise of D3 after N126 is positive for every
window & all \> 0 & +23, +42, -6, -19 & NOT ROBUST\
C2-Z28 & C & Fig. 7 & rise of D3 after Z28 is positive for every window
& all \> 0 & +114, +136, +74, +96 & PASS\
C2-Z50 & C & Fig. 7 & rise of D3 after Z50 is positive for every window
& all \> 0 & +91, +108, +74, +75 & PASS\
C2-Z82 & C & Fig. 7 & rise of D3 after Z82 is positive for every window
& all \> 0 & +74, +76, +46, +45 & PASS\
C3 & C & Fig. 8 & K easiest and C hardest for every model and both axes,
also for A\>=60 & K max, C min in all 8 cases & n/WS4:K=0.70,C=-0.05;
n/HFB-27:K=0.32,C=-2.70; n/FRDM-2012:K=0.55,C=-0 & PASS\
C4 & C & Fig. 9 & anticorrelation is not an artefact & same sign both
parities; z\>\>3 vs null; synthetic \~0 & even -0.30, odd -0.35;
z=-15.7; synthetic 0.002+-0.082 & PASS\
C5-Sb & C & Fig. 10 & Sb at N=83 is among the deepest quenches at d=1 &
value \< chart mean -236 by \>\> sigma & -395.4 +- 4.0 keV; rank 3 of 29
(1 = deepest); chain values -837..-33 & PASS\
C5-Bi & C & Fig. 10 & Bi at N=127 is among the deepest quenches at d=1 &
value \< chart mean -236 by \>\> sigma & -409.4 +- 3.2 keV; rank 2 of 29
(1 = deepest); chain values -837..-33 & PASS\
D1 & D & & explained variances of the established filters (four models)
& diff \< 5e-4 & max diff 1.1e-16; D3: 2187 values with all four models
(of 2201 clea & PASS\
D2 & D & & R\^OES = (-1)\^N R_n and K(N+1/2) = \[delta_2n(N) -
delta_2n(N-1)\]/2 (Eq. Kdelta) on every nucleus & \< 1e-6 keV & max
0.0e+00 (3086), 5.5e-12 (2970) keV & PASS\
D3 & D & & kernel cosine of K and Abar is 0 at both parities & cos \<
1e-12 & 0.0e+00, 0.0e+00 & PASS\
D4-1 & D & & Delta3, Delta4, Delta5 return Delta for constant staggering
& exact & holds & PASS\
D4-2 & D & & delta_2n and all new filters return 0 for constant
staggering & exact & holds & PASS\
D4-3 & D & & R\^OES and Abar return 2g, K and G return 0, for a linear
slope & exact & holds & PASS\
D4-4 & D & & curvature leak: delta_2n -4c (even N) and 0 (odd N); K +-2c
& exact & holds & PASS\
D4-5 & D & & kink peaks: delta_2n 1000, Delta3 250, K 250, Abar 125 keV
& exact & holds & PASS\
D4-6 & D & & dVpn returns -a for aNZ and 0 for odd-odd eps; C_Delta 0
and +-eps & exact & holds & PASS\
D5 & D & & C_Delta and delta V_pn are uncorrelated on the data & rho \<
0.05 (json -0.002, n=1749) & rho = -0.002, n = 1749 & PASS\
D6 & D & & noise ceiling of Delta3 from the mass uncertainties & 0.9978
& 0.9977 & PASS\
:::

# Figure layout audit

After rendering, oes.layoutcheck measures every text box (titles,
labels, tick labels, annotations, legend entries; rotated text as
rotated rectangles) and every data mark (markers, data lines, error
bars) in display pixels, and reports text--text overlaps, text or
legends covering data, and fonts below 6 pt. Labels of selected points
are placed by a joint search that minimises covered data, crossings of
reference lines and label--label overlaps. Every figure was also
inspected visually.

  Set          Figure file                       Issues
  ------------ ------------------------------- --------
  AME2026 EN   `fig0_workflow`                        0
  AME2026 EN   `fig10_odd_nucleon_quenching`          0
  AME2026 EN   `fig11_editions_2016_2020`             0
  AME2026 EN   `fig11_editions_2020_2026`             0
  AME2026 EN   `fig12_filter_comparison`              0
  AME2026 EN   `fig1_kernels`                         0
  AME2026 EN   `fig2_maps_neutron`                    0
  AME2026 EN   `fig3_maps_proton`                     0
  AME2026 EN   `fig4_post_closure`                    0
  AME2026 EN   `fig5_models`                          0
  AME2026 EN   `fig6_pairing_law`                     0
  AME2026 EN   `fig7_consensus`                       0
  AME2026 EN   `fig8_chains`                          0
  AME2026 EN   `fig9_K_vs_Abar`                       0
  AME2026 ZH   `fig0_workflow`                        0
  AME2026 ZH   `fig10_odd_nucleon_quenching`          0
  AME2026 ZH   `fig11_editions_2016_2020`             0
  AME2026 ZH   `fig11_editions_2020_2026`             0
  AME2026 ZH   `fig12_filter_comparison`              0
  AME2026 ZH   `fig1_kernels`                         0
  AME2026 ZH   `fig2_maps_neutron`                    0
  AME2026 ZH   `fig3_maps_proton`                     0
  AME2026 ZH   `fig4_post_closure`                    0
  AME2026 ZH   `fig5_models`                          0
  AME2026 ZH   `fig6_pairing_law`                     0
  AME2026 ZH   `fig7_consensus`                       0
  AME2026 ZH   `fig8_chains`                          0
  AME2026 ZH   `fig9_K_vs_Abar`                       0
  AME2020 EN   `fig0_workflow`                        0
  AME2020 EN   `fig10_odd_nucleon_quenching`          0
  AME2020 EN   `fig11_editions_2016_2020`             0
  AME2020 EN   `fig11_editions_2020_2026`             0
  AME2020 EN   `fig12_filter_comparison`              0
  AME2020 EN   `fig1_kernels`                         0
  AME2020 EN   `fig2_maps_neutron`                    0
  AME2020 EN   `fig3_maps_proton`                     0
  AME2020 EN   `fig4_post_closure`                    0
  AME2020 EN   `fig5_models`                          0
  AME2020 EN   `fig6_pairing_law`                     0
  AME2020 EN   `fig7_consensus`                       0
  AME2020 EN   `fig8_chains`                          0
  AME2020 EN   `fig9_K_vs_Abar`                       0
  AME2020 ZH   `fig0_workflow`                        0
  AME2020 ZH   `fig10_odd_nucleon_quenching`          0
  AME2020 ZH   `fig11_editions_2016_2020`             0
  AME2020 ZH   `fig11_editions_2020_2026`             0
  AME2020 ZH   `fig12_filter_comparison`              0
  AME2020 ZH   `fig1_kernels`                         0
  AME2020 ZH   `fig2_maps_neutron`                    0
  AME2020 ZH   `fig3_maps_proton`                     0
  AME2020 ZH   `fig4_post_closure`                    0
  AME2020 ZH   `fig5_models`                          0
  AME2020 ZH   `fig6_pairing_law`                     0
  AME2020 ZH   `fig7_consensus`                       0
  AME2020 ZH   `fig8_chains`                          0
  AME2020 ZH   `fig9_K_vs_Abar`                       0

# Shell curvature versus odd--even gradient: all diagnostics

  Subset                           n   Spearman
  --------------------------- ------ ----------
  all values                    1525     -0.323
  N even (pos N+1/2)             760     -0.301
  N odd                          765     -0.344
  A A 40-99                      311     -0.219
  A A 100-149                    430     -0.365
  A A 150-199                    513     -0.383
  A A 200+                       271     -0.251
  shape-transition regions       128     -0.650
  without them                  1397     -0.261
  WS4 (same nuclides)                    +0.438
  HFB-27 (same nuclides)                 -0.362
  FRDM-2012 (same nuclides)              +0.020
  BSkG4 (same nuclides)                  -0.441

Fit: Theil--Sen slope -0.320 (95%: -0.370 to -0.259), Spearman 95%
interval -0.391 to -0.261 from 400 chain-bootstrap replicas. Within
chains: 74 chains, 88% negative. Chain-shift null 0.031 $\pm$ 0.022 (z =
-16.4); synthetic surfaces 0.000 $\pm$ 0.086. Noise: mean induced
covariance -381 keV$^2$ against the observed -5274 keV$^2$, i.e. a
Pearson contribution -0.021; noise variance fractions 6.5% ($K$) and
7.0% ($\bar A$).

# Pairing-law fits with bootstrap intervals

  Fit               c   $\alpha$                95%   $\beta$              95%     n   rms (keV)
  -------- ---------- ---------- ------------------ --------- ---------------- ----- -----------
  n_odd       3150.64      0.204   \[0.126, 0.282\]      7.64   \[6.67, 8.57\]   906         218
  n_even      7629.11      0.351   \[0.278, 0.413\]      6.61   \[5.89, 7.28\]   826         187
  p_odd       3037.45      0.217   \[0.139, 0.319\]      6.92   \[6.00, 7.93\]   801         211
  p_even     13433.78      0.447   \[0.391, 0.497\]      1.66   \[0.80, 2.49\]   694         189

# Residual rms of $R^\mathrm{OES}_n$ by mass range

  A             n   exp.   WS4   HFB-27   FRDM-2012   BSkG4
  --------- ----- ------ ----- -------- ----------- -------
  40-69       229    470   261      481         377     431
  70-99       290    387   238      360         281     322
  100-129     330    109   112      226         138     116
  130-159     361    363   203      309         232     180
  160-189     321     91    91      213         100     136
  190-219     290    239   159      261         169     246
  220-259     190     88   100      220         102     166

# Edition comparisons in full

## AME2016 $\to$ AME2020

Largest revisions of measured masses ($>3\sigma_\mathrm{old}$ and
$\ge0.5$ keV):

  Nuclide        $\Delta$ME (keV)   $\sigma_\mathrm{old}$     $z$
  ------------ ------------------ ----------------------- -------
  $^{97}$Zr                  +6.0                     0.4   +15.0
  $^{163}$Gd                -74.6                     8.0    -9.3
  $^{146}$La               -171.2                    30.0    -5.7
  $^{162}$Tb               -199.5                    40.0    -5.0
  $^{154}$Pm               +243.0                    50.0    +4.9
  $^{154}$Nd               +240.4                    50.0    +4.8
  $^{12}$O                  +98.0                    24.0    +4.1
  $^{146}$Ba                +80.7                    21.0    +3.8
  $^{129}$Cd                -64.0                    17.0    -3.8
  $^{140}$Te               +213.0                    60.0    +3.5
  $^{125}$Xe                 -6.0                     1.8    -3.3
  $^{124}$Xe                 -6.0                     1.8    -3.3

Largest departures of new-information values from the old systematics:

  Position     Filter           new   old syst.   $z_\mathrm{sys}$   min $|z_m|$ all models same sign
  ------------ ---------- --------- ----------- ------------------ ------------- ----------------------
  $^{156}$Pm   G$_n$        -51(22)    -258(64)              +3.07          0.04 
  $^{162}$Tb   G$_n$         439(6)     164(95)              +2.88          0.49 yes
  $^{162}$Gd   Abar$_n$      -41(2)      34(26)              -2.87          0.10 
  $^{160}$Gd   G$_n$          78(3)     153(26)              -2.87          0.01 yes
  $^{163}$Gd   C$_n$        -194(3)      30(83)              -2.70          0.11 yes
  $^{161}$Tb   G$_n$         562(4)     327(94)              +2.51          1.21 yes
  $^{163}$Tb   K$_n$        -338(5)    -142(81)              -2.41          0.72 yes
  $^{163}$Gd   Roes$_n$       -7(2)     106(51)              -2.22          0.01 
  $^{165}$Dy   C$_p$         -36(4)      89(57)              -2.17          0.13 
  $^{82}$Ge    Roes$_p$     137(50)   -198(150)              +2.12          0.48 
  $^{82}$Ge    K$_p$         29(50)   -306(150)              +2.12          0.45 
  $^{82}$Ge    Abar$_p$     123(25)     -45(75)              +2.11          0.24 

## AME2020 $\to$ AME2026

Largest revisions of measured masses ($>3\sigma_\mathrm{old}$ and
$\ge0.5$ keV):

  Nuclide        $\Delta$ME (keV)   $\sigma_\mathrm{old}$      $z$
  ------------ ------------------ ----------------------- --------
  $^{162}$Tb               +284.1                     2.0   +142.1
  $^{67}$Fe                -306.8                     4.0    -76.7
  $^{75}$Zn                -124.6                     2.0    -62.3
  $^{76}$Cu                 -29.9                     0.9    -33.2
  $^{119}$Pd               -202.4                     8.0    -25.3
  $^{168}$Tb                +34.1                     4.0     +8.5
  $^{12}$O                 -100.4                    12.0     -8.4
  $^{171}$Os               -130.8                    18.0     -7.3
  $^{167}$W                -132.0                    19.0     -7.0
  $^{110}$Rh               +123.8                    18.0     +6.9
  $^{118}$In                -48.8                     8.0     -6.1
  $^{175}$Pt               -115.9                    19.0     -6.1

Largest departures of new-information values from the old systematics:

  Position     Filter            new   old syst.   $z_\mathrm{sys}$   min $|z_m|$ all models same sign
  ------------ ---------- ---------- ----------- ------------------ ------------- ----------------------
  $^{145}$Tb   G$_p$        -122(40)    496(147)              -4.05          0.44 yes
  $^{246}$Cm   Roes$_p$       -35(6)      29(15)              -3.89          0.12 
  $^{66}$Fe    Abar$_n$      -162(8)      18(48)              -3.72          0.50 
  $^{64}$Fe    G$_n$        -140(10)      40(48)              -3.64          0.34 
  $^{147}$Ho   Abar$_p$      -30(27)     328(97)              -3.56          0.03 yes
  $^{246}$Cm   Abar$_p$       -83(5)      -49(9)              -3.48          0.03 
  $^{246}$Cm   K$_p$           97(6)     156(16)              -3.47          0.16 
  $^{68}$Co    K$_p$        -132(25)    216(100)              -3.37          0.06 
  $^{33}$Ar    K$_n$         -93(41)   -521(135)              +3.04          0.25 
  $^{147}$Ho   K$_p$         -28(34)   -348(115)              +2.67          0.04 
  $^{69}$Ni    C$_p$          -3(16)    278(108)              -2.58          0.01 
  $^{208}$Pb   K$_p$          939(8)    679(101)              +2.57          0.08 

Post-closure means (keV, 68% interval) in AME2020 and AME2026:

  Closure   AME2020                 AME2026
  --------- ----------------------- -----------------------
  N28       58.1 \[25.0, 90.3\]     54.4 \[24.2, 85.6\]
  N50       50.7 \[41.5, 59.9\]     50.3 \[42.4, 57.6\]
  N82       52.5 \[42.8, 62.0\]     55.7 \[46.3, 64.6\]
  N126      23.2 \[4.8, 42.7\]      21.9 \[3.3, 41.4\]
  Z28       114.1 \[78.2, 148.5\]   112.7 \[79.6, 145.0\]
  Z50       91.2 \[79.9, 103.9\]    79.3 \[66.1, 91.2\]
  Z82       74.0 \[58.8, 89.6\]     72.6 \[57.9, 87.6\]

# Comparison with established filters: complete tables

Generated by compare_filters.py (AME2026); every entry is re-derived
independently by fact checks D1--D6.

# Literature and thesis survey (verification record)

The survey behind the introduction and the reference list. Every entry
of the bibliography was verified against the record named here.

::: {#literature-survey-linear-mass-filters-oes-s2n-curvature-ux3b4v_pn-odd-nucleon-quenching}
### Literature survey: linear mass filters (OES, S2n curvature, δV_pn, odd-nucleon quenching) {#literature-survey-linear-mass-filters-oes-s2n-curvature-ux3b4v_pn-odd-nucleon-quenching .unnumbered}
:::

Compiled 2026-12-17 for `paper_v3`. Companion BibTeX file:
`literature.bib` (verified items only).

::: {#how-this-list-was-made-and-what-verified-means}
### How this list was made and what "verified" means {#how-this-list-was-made-and-what-verified-means .unnumbered}
:::

-   **Discovery:** 42 `WebSearch` calls (all "standard" except one
    "extended"), plus about 10 keyword queries to the INSPIRE-HEP REST
    API (thesis and author lookups). No discovery searches were run
    after that.

-   **Verification:** each bibliographic field below was read from one
    of these:

    -   an INSPIRE-HEP API record, fetched by DOI, arXiv number or
        author query. The record number is given as `INSPIRE <id>`, and
        the record is at `https://inspirehep.net/literature/<id>`;

    -   the publisher page (IOPscience for the AME2026, NUBASE2026 and
        CPC 2025 items);

    -   the arXiv abstract page;

    -   a university or institutional repository page, or the thesis PDF
        itself.

    The exact source is named in each entry.

-   **Description tags:**

    -   `[``A``]`: the abstract was read during verification, and the
        description follows it.

    -   `[``R``]`: the description comes from the verified title and
        record plus standard knowledge of the paper. Check it against
        the full text before quoting a specific claim.

-   **Diacritics:** author names follow INSPIRE, with diacritics
    restored where the paper already uses them (Satuła, Möller, Knöbel).

-   **Paper notation:** Δ3 = Δ⁽³⁾; R_n = S2n(N) −
    \[S2n(N−1)+S2n(N+1)\]/2; R\^OES = Δ3(N) − Δ3(N−2); K = OES-free
    shell curvature; A_b = curvature-free OES gradient; G = curvature of
    Δ3; C_Δ = odd-nucleon quenching (mixed fourth difference).

::: {#cross-check-of-the-references-already-in-en_back.tex}
#### Cross-check of the references already in `en_back.tex`
:::

These existing `\bibitem`s were checked against INSPIRE or the publisher
and **agree** in authors, journal, volume, page or article number, and
year:

Jensen1984, Bender2000, Zhang1989, Lunney2003, AME2026a, AME2026b,
NUBASE2026, Wang2021 (AME2020 II), Kondev2021 (NUBASE2020), Satula1998,
Dobaczewski2001, WS4, HFB27, FRDM2012, BSkG4, Orford2020,
Beliuskina2024, Atanasov2015, Knobel2016, Manea2020.

Notes on these: 1. Jensen1984 spans pp. 393--418. HFB-27 is listed by
INSPIRE as article 061302, without "(R)". 2. AME2020 Part I (Huang et
al., CPC 45, 030002) is **not** cited, although Part II is. Add it. 3.
The text says AME2016 values enter "through NUBASE2016", but NUBASE2016
has no citation. The verified NUBASE2016 reference is Audi2017, below.
The AME2016 papers themselves could not be verified; see the unverified
list. 4. The publisher typesets the AME2026 titles as "The Ame2026
Atomic Mass Evaluation (I)/(II)". 5. BSkG5 (arXiv:2601.05968) was
**not** verified here.

::: center

------------------------------------------------------------------------
:::

::: {#oddeven-staggering-and-pairing-gaps-from-masses}
### 1. Odd--even staggering and pairing gaps from masses {#oddeven-staggering-and-pairing-gaps-from-masses .unnumbered}
:::

**1.1 Satula1998 \[A\].** W. Satuła, J. Dobaczewski, W. Nazarewicz,
"Odd-even staggering of nuclear masses: pairing or shape effect?",
*Phys. Rev. Lett.* **81**, 3599--3602 (1998). - DOI
10.1103/PhysRevLett.81.3599; arXiv:nucl-th/9804060. - Verified: INSPIRE
469566 and https://arxiv.org/abs/nucl-th/9804060. - *What:* In light and
medium-mass nuclei, the OES has two comparable components: pairing, and
the deformed mean field (a Jahn--Teller-like shape effect, compared with
metal clusters and grains). - *Relation:* This is the basis for the
paper's reading of the odd-/even-N parity split of Δ3. The
curvature-free gradient A_b and the Δ3 curvature G separate the two
parts with no model, and do so across the whole chart.

**1.2 Dobaczewski2001 \[A\].** J. Dobaczewski, P. Magierski, W.
Nazarewicz, et al. (5 authors), "Odd-even staggering of binding energies
as a consequence of pairing and mean-field effects", *Phys. Rev. C*
**63**, 024308 (2001). - DOI 10.1103/PhysRevC.63.024308;
arXiv:nucl-th/0003019. - Verified: INSPIRE 524794 and arXiv abstract. -
*What:* Separates the pairing and mean-field contributions to the OES.
It introduces binding-energy "filters" that estimate the pairing
strength and the effective single-particle spacing, and tests them on
exactly solvable Hamiltonians in the weak- and strong-pairing limits. -
*Relation:* The closest methodological ancestor. The paper adds exact
kernels, frequency responses and uncertainty propagation, and applies
the filters to a whole mass evaluation and to four global models.

**1.3 Bender2000 \[A\].** M. Bender, K. Rutz, P.-G. Reinhard, J. A.
Maruhn, "Pairing gaps from nuclear mean-field models", *Eur. Phys. J. A*
**8**, 59--75 (2000). - DOI 10.1007/s10050-000-4504-z;
arXiv:nucl-th/0005028. - Verified: INSPIRE 527072 and arXiv abstract. -
*What:* Compares the 3-, 4- and 5-point mass-difference gaps with
averaged pairing-potential matrix elements and with quasiparticle
energies. The 5-point formula is the most robust; the other measures
differ from it by up to about 30% in some nuclei. - *Relation:* The
paper's frequency-response analysis of the 3-, 4- and 5-point kernels
explains this ranking as a trade-off: suppressing curvature leakage
costs resolution.

**1.4 Duguet2002a \[R\].** T. Duguet, P. Bonche, P.-H. Heenen, J. Meyer,
"Pairing correlations. Part 1. Description of odd nuclei in mean field
theories" (INSPIRE title), *Phys. Rev. C* **65**, 014310 (2002). - DOI
10.1103/PhysRevC.65.014310; arXiv:nucl-th/0105049. - Verified: INSPIRE
556990. - *What:* Self-consistent treatment of odd nuclei (blocking,
broken time-reversal symmetry) in Skyrme-HFB. - *Relation:* The odd-A
blocking and polarisation described here control how models reproduce
C_Δ, the quantity the four models get worst.

**1.5 Duguet2002b \[R\].** T. Duguet, P. Bonche, P.-H. Heenen, J. Meyer,
"Pairing correlations. Part 2. Microscopic analysis of odd-even mass
staggering in nuclei" (INSPIRE title), *Phys. Rev. C* **65**, 014311
(2002). - DOI 10.1103/PhysRevC.65.014311; arXiv:nucl-th/0105050. -
Verified: INSPIRE 556991. - *What:* A microscopic (Skyrme-HFB) analysis
of which finite-difference OES formulas track the pairing gap, and of
the mean-field and polarisation contributions to them. - *Relation:*
Supports the use of odd-centred Δ3 as the pairing-dominated quantity and
even-centred Δ3 as mixed. The identity R\^OES = Δ3(N) − Δ3(N−2) makes
that mixing explicit.

**1.6 Jensen1984 \[R\].** A. S. Jensen, P. G. Hansen, B. Jonson, "New
mass relations and two- and four-nucleon correlations", *Nucl. Phys. A*
**431**, 393--418 (1984). - DOI 10.1016/0375-9474(84)90116-7. -
Verified: INSPIRE 1450542. - *What:* Proposes finite-difference mass
relations that isolate two-nucleon (pairing) and four-nucleon
correlation energies, and studies their systematics. - *Relation:* The
classic precursor of linear mass filters. The paper's mixed fourth
difference C_Δ is a four-nucleon-type combination on a unit-step
stencil.

**1.7 Litvinov2005 \[R\].** Yu. A. Litvinov, T. J. Bürvenich, H.
Geissel, et al., "Isospin dependence in the odd-even staggering of
nuclear binding energies", *Phys. Rev. Lett.* **95**, 042501 (2005). -
DOI 10.1103/PhysRevLett.95.042501; arXiv:nucl-th/0508003. - Verified:
INSPIRE 688875. - *What:* Uses new storage-ring (GSI ESR) mass data to
quantify how the OES depends on isospin, and compares the result with
mean-field calculations. - *Relation:* The isospin dependence of Δ3 is
the background against which the paper's post-closure rises and
odd-proton quenches are measured.

**1.8 Bertsch2009 \[R\].** G. F. Bertsch, C. A. Bertulani, W.
Nazarewicz, et al. (5 authors), "Odd-even mass differences from
self-consistent mean field theory", *Phys. Rev. C* **79**, 034306
(2009). - DOI 10.1103/PhysRevC.79.034306; arXiv:0812.0747. - Verified:
INSPIRE 804249. - *What:* A global HFB survey of three-point OES with
different pairing functionals, compared with experiment. - *Relation:* A
global model benchmark on one filter. The paper extends this to a
hierarchy of filters and finds that models do best on shell curvature
and worst on the odd-nucleon contrast.

**1.9 Hove2013 \[A\].** D. Hove, A. S. Jensen, K. Riisager, "Global
phenomenological descriptions of nuclear odd-even mass staggering",
*Phys. Rev. C* **88**, 064329 (2013). - DOI 10.1103/PhysRevC.88.064329;
arXiv:1408.6166. - Verified: INSPIRE 1312404 and arXiv abstract. -
*What:* A new OES parametrisation in which the staggering depends on
neutron excess within shell-defined regions, with a clear change at
Z=50. Separate odd and even fits are combined into one global
expression, which beats two-term A⁻¹ forms. - *Relation:* The
region-by-region isospin dependence matches the paper's finding that Δ3
changes systematically across closures. The paper measures the change
directly instead of fitting it.

**1.10 Changizi2015 \[A\].** S. A. Changizi, C. Qi, R. Wyss, "Empirical
pairing gaps, shell effects, and di-neutron spatial correlation in
neutron-rich nuclei", *Nucl. Phys. A* **940**, 210--226 (2015). - DOI
10.1016/j.nuclphysa.2015.04.010; arXiv:1508.01946. - Verified: INSPIRE
1372670 and arXiv abstract. - *What:* Compares four OES formulas using
shell-model, seniority and Skyrme-HFB calculations. The simple
three-point Δ_C⁽³⁾(N) is the best measure of neutron pairing in even-N
nuclei: it largely removes mean-field and shell effects and is less
affected by the Wigner term near N=Z. - *Relation:* Directly relevant to
the paper's choice of Δ3 centring. The paper quantifies the remaining
shell contamination through K and R\^OES.

**1.11 Hakala2012 \[A\].** J. Hakala, J. Dobaczewski, D. Gorelov, et
al. (15 authors), "Precision mass measurements beyond ¹³²Sn: anomalous
behaviour of odd-even staggering of binding energies", *Phys. Rev.
Lett.* **109**, 032501 (2012). - DOI 10.1103/PhysRevLett.109.032501;
arXiv:1203.0958. - Verified: INSPIRE 1092785 and arXiv abstract. Also in
JYX: https://jyx.jyu.fi/handle/123456789/48621. - *What:* JYFLTRAP
masses of neutron-rich Cd, In, Sn, Sb and Te, four of them measured for
the first time. The neutron OES drops sharply across N=82 in Sn, and no
model of the time explained how this quenching depends on Z. -
*Relation:* The direct precedent for the paper's deep odd-proton quench
of Δ3_n just beyond ¹³²Sn. C_Δ expresses that Z-dependence as one mixed
fourth difference, and with AME2026 the same effect now appears in Sb as
well as in Bi beyond ²⁰⁸Pb.

**1.12 Coraggio2013 \[A\].** L. Coraggio, A. Covello, A. Gargano, N.
Itaco, "Behavior of odd-even mass staggering around ¹³²Sn", *Phys.
Rev. C* **88**, 041304 (2013). - DOI 10.1103/PhysRevC.88.041304;
arXiv:1307.5743. - Verified: INSPIRE 1243923 and arXiv abstract. -
*What:* Shell-model calculations with low-momentum interactions derived
from CD-Bonn reproduce the measured OES trend across N=82. - *Relation:*
A microscopic, non-global explanation of the ¹³²Sn quench. The paper's
new Sb values are a test that such calculations could take on next.

**1.13 Hao2025 \[R\].** T. V. Nhan Hao, N. N. Bao Nguyen, D. Quang Tam,
et al. (6 authors), "Odd-even mass differences of well and rigidly
deformed nuclei in the rare earth region: Test of a newly proposed fit
for average pairing matrix elements", *Chin. Phys. C* **49**, 034101
(2025). - DOI 10.1088/1674-1137/ad8bb1; arXiv:2406.10783. - Verified:
IOPscience article page and INSPIRE 2799220. - *What:* A
Hartree--Fock-plus-BCS test against rare-earth OES of pairing matrix
elements derived from averaged single-particle level densities. Its
accuracy is comparable to a direct fit. - *Relation:* A recent
rare-earth OES benchmark in the region of the paper's ¹⁶²Tb case and of
the shape-transition anticorrelation between K and A_b.

**1.14 Nishimura2026 \[A\].** D. Nishimura, T. Hasegawa, R. Prajapat,
"Quantifying the nuclear mass staggering behind the absence of stable
isotopes of technetium and promethium", arXiv:2607.29081 \[nucl-th\]
(2026). - Preprint, v2 dated 3 Dec 2026, no journal reference. -
Verified: https://arxiv.org/abs/2607.29081 and INSPIRE 3185202. -
*What:* Finds the lowest-mass isobar for odd A from 17 to 209 using
three-point mass parabolas and a five-point decomposition into a smooth
trend plus odd-Z/odd-N staggering. The staggering shifts isobar mass
differences by a few hundred keV near Tc and Pm. - *Relation:* A very
recent use of three- and five-point decompositions along isobars. It
complements the paper's isotopic and isotonic kernels and shows that OES
terms of a few hundred keV have observable consequences.

*Further verified items in this category (lower priority):* -
**Friedman2009.** W. A. Friedman, G. F. Bertsch, "Whence the odd-even
staggering in nuclear binding?", *Eur. Phys. J. A* **41**, 109--113
(2009). DOI 10.1140/epja/i2009-10773-x; arXiv:0812.2006; INSPIRE 810092.
\[R\] Analyses what drives the OES beyond pairing. - **Chen2015.** W. J.
Chen, C. A. Bertulani, F. R. Xu, Y. N. Zhang, "Odd-even mass staggering
with Skyrme-Hartree-Fock-Bogoliubov theory", *Phys. Rev. C* **91**,
047303 (2015). DOI 10.1103/PhysRevC.91.047303; arXiv:1503.03994; INSPIRE
1352151. \[R\]

::: center

------------------------------------------------------------------------
:::

::: {#protonneutron-interaction-indicators-ux3b4v_pn-and-oddodd-differences}
### 2. Proton--neutron interaction indicators (δV_pn) and odd--odd differences {#protonneutron-interaction-indicators-ux3b4v_pn-and-oddodd-differences .unnumbered}
:::

**2.1 Zhang1989 \[R\].** J.-Y. Zhang, R. F. Casten, D. S. Brenner,
"Empirical proton-neutron interaction energies. Linearity and saturation
phenomena", *Phys. Lett. B* **227**, 1--5 (1989). - DOI
10.1016/0370-2693(89)91273-2. - Verified: INSPIRE 901338. - *What:*
Defines the empirical δV_pn as a double difference of binding energies
in steps of two, and maps its linearity and saturation behaviour. -
*Relation:* The paper's C_Δ is a unit-step mixed fourth difference. It
probes the same proton--neutron coupling, but on the odd--even scale
instead of the two-step δV_pn stencil (see `en_identities.tex`).

**2.2 VanIsacker1995 \[R\].** P. Van Isacker, D. D. Warner, D. S.
Brenner, "A test of Wigner's spin-isospin symmetry from double binding
energy differences", *Phys. Rev. Lett.* **74**, 4607--4610 (1995). - DOI
10.1103/PhysRevLett.74.4607. - Verified: INSPIRE 39702. - *What:* Uses
double binding-energy differences to test Wigner's SU(4) symmetry,
including the enhanced N=Z values. - *Relation:* Gives the Wigner-energy
context for the paper's N−Z=0 and N−Z=2 outliers (two of the three new
AME2026 departures are at N−Z=2).

**2.3 Cakirli2005 \[R\].** R. B. Cakirli, D. S. Brenner, R. F. Casten,
E. A. Millman, "Proton-neutron interactions and the new atomic masses",
*Phys. Rev. Lett.* **94**, 092501 (2005). - DOI
10.1103/PhysRevLett.94.092501. - Verified: INSPIRE 707650. - *What:*
Updates the δV_pn systematics with the then-new mass evaluation and
interprets them through the overlap of valence orbits. - *Relation:* A
precedent for re-running a mass filter on a new AME edition, as the
paper does for 2016 → 2020 → 2026.

**2.4 Brenner2006 \[R\].** D. S. Brenner, R. B. Cakirli, R. F. Casten,
"Valence proton-neutron interactions throughout the mass surface",
*Phys. Rev. C* **73**, 034315 (2006). - DOI
10.1103/PhysRevC.73.034315. - Verified: INSPIRE 713128. - *What:* A
chart-wide δV_pn survey covering even-even, odd-A and odd-odd nuclei. -
*Relation:* A chart-wide map of a double difference. The paper does the
same for K, A_b, G and C_Δ, and adds bootstrap uncertainties.

**2.5 Stoitsov2007 \[A\].** M. Stoitsov, R. B. Cakirli, R. F. Casten, W.
Nazarewicz, W. Satuła, "Empirical proton-neutron interactions and
nuclear density functional theory: Global, regional and local
comparisons", *Phys. Rev. Lett.* **98**, 132502 (2007). - DOI
10.1103/PhysRevLett.98.132502; arXiv:nucl-th/0611047. - Verified:
INSPIRE 731795 and arXiv abstract. - *What:* Double differences computed
with DFT for even-even nuclei are read as valence pn interactions and
compared with data at global, regional and local scales. Agreement is
excellent overall, and the discrepancies point to missing
correlations. - *Relation:* The template for the paper's model
comparison. The paper runs it for four model families and several
filters, and finds that the odd-nucleon contrast is the weakest point.

**2.6 Neidherr2009 \[R\].** D. Neidherr, G. Audi, D. Beck, et al. (22
authors), "Discovery of ²²⁹Rn and the structure of the heaviest Rn and
Ra isotopes from Penning-trap mass measurements", *Phys. Rev. Lett.*
**102**, 112501 (2009). - DOI 10.1103/PhysRevLett.102.112501. -
Verified: INSPIRE 817414. - *What:* ISOLTRAP masses of neutron-rich Rn
and Ra, with mass differences (including δV_pn) used to discuss the
structure of these nuclei. - *Relation:* A δV_pn study north-east of
²⁰⁸Pb, the region where the paper sees the Bi quench and a
window-dependent sign of the post-N=126 rise.

**2.7 Fu2011 \[R\].** G. J. Fu, Y. Lei, H. Jiang, et al. (6 authors),
"Description and evaluation of nuclear masses based on residual
proton-neutron interactions", *Phys. Rev. C* **84**, 034311 (2011). -
DOI 10.1103/PhysRevC.84.034311. - Verified: INSPIRE 940836. - *What:* A
local mass relation built from δV_pn systematics, used to predict and
check masses. - *Relation:* Local relations rely on filters being
smooth. The paper's AME-edition comparison shows that isomer
misassignments are the main way this smoothness breaks.

**2.8 Qi2012 \[A\].** C. Qi, "Double binding energy differences:
Mean-field or pairing effect?", *Phys. Lett. B* **717**, 436--440
(2012). - DOI 10.1016/j.physletb.2012.10.011; arXiv:1210.2702. -
Verified: INSPIRE 1190031 and arXiv abstract. - *What:* For even-even
N≠Z nuclei, δV_pn is dominated by the pn monopole interaction. Isovector
pn pairing matters mainly in N=Z nuclei and their odd-A neighbours. -
*Relation:* Helps decide whether a C_Δ anomaly is a monopole (shell)
effect or a pairing effect.

**2.9 Bonatsos2013 \[R\].** D. Bonatsos, S. Karampagia, R. B. Cakirli,
et al. (6 authors), "Emergent collectivity in nuclei and enhanced
proton-neutron interactions", *Phys. Rev. C* **88**, 054309 (2013). -
DOI 10.1103/PhysRevC.88.054309; arXiv:1310.7599. - Verified: INSPIRE
1262561. - *What:* Links regions of enhanced δV_pn to the onset of
collectivity and deformation through the overlap of Nilsson orbits. -
*Relation:* Supports a structural reading of the paper's K--A_b
anticorrelation near shape transitions.

**2.10 Mardor2021 \[A\].** I. Mardor, S. Ayet San Andrés, T. Dickel, et
al. (56 authors), "Mass measurements of As, Se, and Br nuclei, and their
implication on the proton-neutron interaction strength toward the N=Z
line", *Phys. Rev. C* **103**, 034319 (2021). - DOI
10.1103/PhysRevC.103.034319; arXiv:2011.13288. - Verified: INSPIRE
1833597 and arXiv abstract. - *What:* FRS Ion Catcher MR-TOF-MS masses
of ⁶⁹As, ⁷⁰,⁷¹Se and ⁷¹Br. The pn-interaction restrengthening seen in
odd-odd N=Z nuclei above Z=29 is hardly visible at N−Z=2 and absent at
N−Z=4. - *Relation:* Directly relevant to the paper's N−Z=2 departures
and to the ⁶⁸As region.

**2.11 Wang2024 \[A\].** Y. P. Wang, Y. K. Wang, F. F. Xu, P. W. Zhao,
J. Meng, "Abnormal bifurcation of the double binding energy differences
and proton-neutron pairing: Nuclei close to N=Z line from Ni to Rb",
*Phys. Rev. Lett.* **132**, 232501 (2024). - DOI
10.1103/PhysRevLett.132.232501; arXiv:2401.11426. - Verified: INSPIRE
2750121 and arXiv abstract. - *What:* δV_pn splits between odd-odd and
even-even N=Z nuclei from Ni to Rb. A relativistic density functional
with nn, pn and pp pairing explains the split as stronger pn pairing in
odd-odd N=Z nuclei. - *Relation:* C_Δ is built so that its neutron and
proton forms coincide for odd-odd and even-even nuclei, so it isolates
exactly this odd-odd/even-even contrast. The region contains ⁶⁸As and
⁸⁰Y.

**2.12 Brown2026 \[A\].** C. L. Brown, J. Ash, B. Ashrafkhani, et
al. (33 authors), "Mass measurements of ¹⁷⁹⁻¹⁸⁴Yb identify an anomalous
proton-neutron interaction", arXiv:2603.08908 \[nucl-ex\] (2026). -
Preprint, no journal reference. - Verified:
https://arxiv.org/abs/2603.08908. - *What:* First masses of six
neutron-rich Yb isotopes. They show an unusually strong pn interaction
in the hole-hole region below ²⁰⁸Pb that current mean-field models do
not reproduce. - *Relation:* The newest δV_pn anomaly, and further
evidence that global models do worst on proton--neutron and odd-nucleon
contrasts.

::: center

------------------------------------------------------------------------
:::

::: {#shell-gaps-s2n-derivatives-and-reviews}
### 3. Shell gaps, S2n derivatives and reviews {#shell-gaps-s2n-derivatives-and-reviews .unnumbered}
:::

**3.1 Lunney2003 \[R\].** D. Lunney, J. M. Pearson, C. Thibault, "Recent
trends in the determination of nuclear masses", *Rev. Mod. Phys.*
**75**, 1021--1082 (2003). - DOI 10.1103/RevModPhys.75.1021. - Verified:
INSPIRE 640830. - *What:* A comprehensive review of mass-measurement
techniques and mass models, including the use of derivatives of the mass
surface (S2n, shell gaps, pairing indicators). - *Relation:* The
standard reference for using mass differences as probes of structure.
The paper formalises these quantities as linear filters with known
kernels.

**3.2 Blaum2006 \[R\].** K. Blaum, "High-accuracy mass spectrometry with
stored ions", *Phys. Rep.* **425**, 1--78 (2006). - DOI
10.1016/j.physrep.2005.10.011. - Verified: INSPIRE 2962008. - *What:* A
review of Penning-trap and storage-ring mass spectrometry and its
applications. - *Relation:* Sets out the precision regime that makes
second and fourth differences meaningful.

**3.3 Dilling2018 \[R\].** J. Dilling, K. Blaum, M. Brodeur, S. Eliseev,
"Penning-trap mass measurements in atomic and nuclear physics", *Annu.
Rev. Nucl. Part. Sci.* **68**, 45--74 (2018). - DOI
10.1146/annurev-nucl-102711-094939. - Verified: INSPIRE 1701109. -
*What:* A review of Penning-trap mass measurements, including
nuclear-structure applications. - *Relation:* The experimental
background for the JYFLTRAP, ISOLTRAP, TITAN and CPT inputs.

**3.4 Sorlin2008 \[R\].** O. Sorlin, M.-G. Porquet, "Nuclear magic
numbers: New features far from stability", *Prog. Part. Nucl. Phys.*
**61**, 602--673 (2008). - DOI 10.1016/j.ppnp.2008.05.001;
arXiv:0805.2561. - Verified: INSPIRE 785958. - *What:* A review of how
magic numbers evolve far from stability, including gaps derived from
masses. - *Relation:* Context for the paper's post-closure behaviour at
N=28, 50, 82 and 126.

**3.5 Otsuka2020 \[R\].** T. Otsuka, A. Gade, O. Sorlin, T. Suzuki, Y.
Utsuno, "Evolution of shell structure in exotic nuclei", *Rev. Mod.
Phys.* **92**, 015002 (2020). - DOI 10.1103/RevModPhys.92.015002;
arXiv:1805.06501. - Verified: INSPIRE 1673676. - *What:* A review of
shell evolution driven by the monopole and tensor forces. - *Relation:*
The structural interpretation behind the closure-by-closure differences
in K and Δ3.

**3.6 Bender2006 \[R\].** M. Bender, G. F. Bertsch, P.-H. Heenen,
"Global study of quadrupole correlation effects", *Phys. Rev. C* **73**,
034322 (2006). - DOI 10.1103/PhysRevC.73.034322;
arXiv:nucl-th/0508052. - Verified: INSPIRE 690882. - *What:* Global
beyond-mean-field quadrupole correlation energies, and their effect on
mass differences such as S2n and two-nucleon gaps near closures. -
*Relation:* Explains why curvature filters such as R_n and K contain
correlation energy near closures and shape transitions. This is relevant
to the K--A_b anticorrelation.

**3.7 Mo2014 \[R\].** Q. Mo, M. Liu, N. Wang, "Systematic study of shell
gaps in nuclei", *Phys. Rev. C* **90**, 024320 (2014). - DOI
10.1103/PhysRevC.90.024320; arXiv:1408.4872. - Verified: INSPIRE
1311868. - *What:* A systematic study of shell gaps from mass
differences, compared with Weizsäcker--Skyrme-type model systematics. -
*Relation:* Comes from the WS-model group. It is useful for interpreting
WS4's opposite-sign K--A_b correlation.

**3.8 Hakala2008 \[R\].** J. Hakala, S. Rahaman, V.-V. Elomaa, et
al. (15 authors), "Evolution of the N=50 shell gap energy towards ⁷⁸Ni",
*Phys. Rev. Lett.* **101**, 052502 (2008). - DOI
10.1103/PhysRevLett.101.052502; arXiv:0806.4489. - Verified: INSPIRE
789298. - *What:* JYFLTRAP masses that follow the N=50 shell gap derived
from masses towards Z=28. - *Relation:* A standard use of the
two-neutron gap. K gives an OES-free version of the same curvature.

**3.9 Wienholtz2013 \[R\].** F. Wienholtz, D. Beck, K. Blaum, et al. (22
authors), "Masses of exotic calcium isotopes pin down nuclear forces",
*Nature* **498**, 346--349 (2013). - DOI 10.1038/nature12226. -
Verified: INSPIRE 1239069. - *What:* ISOLTRAP MR-TOF masses of ⁵³,⁵⁴Ca
that establish the N=32 closure through the empirical two-neutron shell
gap. - *Relation:* A textbook example of a shell claim resting on an S2n
derivative. The paper's frequency-response analysis shows what such
derivatives pass and what they suppress.

**3.10 FreireFernandez2026 \[R\].** D. Freire-Fernández, R.-J. Chen, U.
Ahmed, et al. (66 authors), "Precision masses of neutron-rich platinum
and gold nuclei reveal enhanced N=126 shell strength below doubly-magic
²⁰⁸Pb", arXiv:2607.10894 (2026). - Preprint. - Verified: INSPIRE 3179848
(title truncated there; the full title is from the arXiv page
listing). - *What:* New Pt and Au masses showing a stronger N=126 shell
below ²⁰⁸Pb. - *Relation:* Relevant to the paper's finding that the sign
of the post-N=126 Δ3 rise depends on the averaging window.

**3.11 Famiano2019 \[R\].** M. A. Famiano, "Nuclear mass measurements
with radioactive ion beams", *Int. J. Mod. Phys. E* **28**, 1930005
(2019). - DOI 10.1142/S0218301319300054; arXiv:1906.05482. - Verified:
INSPIRE 1739772. - *What:* A review of mass-measurement techniques with
radioactive beams. - *Relation:* General experimental background (lower
priority).

::: center

------------------------------------------------------------------------
:::

::: {#local-mass-relations-garveykelson-and-wigner-energy}
### 4. Local mass relations, Garvey--Kelson and Wigner energy {#local-mass-relations-garveykelson-and-wigner-energy .unnumbered}
:::

**4.1 Garvey1966 \[R\].** G. T. Garvey, I. Kelson, "New nuclidic mass
relationship", *Phys. Rev. Lett.* **16**, 197--200 (1966). - DOI
10.1103/PhysRevLett.16.197. - Verified: INSPIRE 50903. - *What:* The
original Garvey--Kelson six-nucleus mass relation. - *Relation:* GK
relations are linear mass filters built to annihilate
independent-particle terms. The paper's filters belong to the same
family, but each has a stated physical target and a known kernel.

**4.2 Garvey1969 \[R\].** G. T. Garvey, W. J. Gerace, R. L. Jaffe, I.
Talmi, I. Kelson, "Set of nuclear-mass relations and a resultant mass
table", *Rev. Mod. Phys.* **41**, S1--S80 (1969). - DOI
10.1103/RevModPhys.41.S1. - Verified: INSPIRE 59818. - *What:* The
systematic form of the GK relations and the mass table derived from
them. - *Relation:* As 4.1.

**4.3 Satula1997 \[R\].** W. Satuła, D. J. Dean, J. Gary, S. Mizutori,
W. Nazarewicz, "The origin of the Wigner energy" (INSPIRE title), *Phys.
Lett. B* **407**, 103--109 (1997). - DOI 10.1016/S0370-2693(97)00711-9;
arXiv:nucl-th/9702054. - Verified: INSPIRE 440767. - *What:* Extracts
the Wigner energy from double mass differences and traces it to
isoscalar (T=0) proton--neutron correlations using shell-model
calculations. - *Relation:* The mass-filter route to the Wigner term. It
applies to the paper's N=Z and N−Z=2 behaviour of C_Δ. - *Note:* Some
indexers give the title as "On the origin of the Wigner energy". Check
the journal's exact title before citing.

**4.4 Satula1999 \[R\].** W. Satuła, "Wigner energy, odd-even mass
staggering and the time-odd mean-fields", *AIP Conf. Proc.* **481**,
141--150 (1999). - DOI 10.1063/1.59544; arXiv:nucl-th/9809089. -
Verified: INSPIRE 477077. - *What:* Connects the Wigner energy, the OES
and time-odd mean fields. - *Relation:* Bears on the odd-nucleon quench
C_Δ, which in models depends on time-odd and blocking terms.

**4.5 Barea2005 \[R\].** J. Barea, A. Frank, J. G. Hirsch, P. Van
Isacker, "Nuclear masses set bounds on quantum chaos", *Phys.
Rev. Lett.* **94**, 102501 (2005). - DOI 10.1103/PhysRevLett.94.102501;
arXiv:nucl-th/0502038. - Verified: INSPIRE 676732. - *What:* Uses the
small residuals of Garvey--Kelson relations to bound the chaotic,
unpredictable part of nuclear masses. - *Relation:* A related use of
linear filters as noise probes. The paper's bootstrap noise floors and
"mass noise" contributions to correlations are the counterpart.

**4.6 Morales2009 \[R\].** I. O. Morales, J. C. López Vieyra, J. G.
Hirsch, A. Frank, "How good are the Garvey-Kelson predictions of nuclear
masses?", *Nucl. Phys. A* **828**, 113--124 (2009). - DOI
10.1016/j.nuclphysa.2009.07.001; arXiv:0904.0419. - Verified: INSPIRE
817110. - *What:* Assesses how well GK relations extrapolate masses. -
*Relation:* A benchmark for local-relation predictivity, to compare with
the paper's "predict-zero" baseline for C.

*Cross-references:* Jensen1984 (1.6), VanIsacker1995 (2.2) and Fu2011
(2.7) are also local mass relations.

::: center

------------------------------------------------------------------------
:::

::: {#global-mass-models-and-model-comparisons-on-derived-quantities}
### 5. Global mass models and model comparisons on derived quantities {#global-mass-models-and-model-comparisons-on-derived-quantities .unnumbered}
:::

::: {#a.-the-four-models-used-in-the-paper-all-verified}
#### 5a. The four models used in the paper (all verified)
:::

**5.1 Wang2014 (WS4).** N. Wang, M. Liu, X. Wu, J. Meng, "Surface
diffuseness correction in global mass formula", *Phys. Lett. B* **734**,
215--219 (2014). - DOI 10.1016/j.physletb.2014.05.049;
arXiv:1405.2616. - Verified: INSPIRE 1295648.

**5.2 Goriely2013 (HFB-27).** S. Goriely, N. Chamel, J. M. Pearson,
"Hartree-Fock-Bogoliubov nuclear mass model with 0.50 MeV accuracy based
on standard forms of Skyrme and pairing functionals", *Phys. Rev. C*
**88**, 061302 (2013). - DOI 10.1103/PhysRevC.88.061302. - Verified:
INSPIRE 1299207.

**5.3 Moller2016 (FRDM-2012).** P. Möller, A. J. Sierk, T. Ichikawa, H.
Sagawa, "Nuclear ground-state masses and deformations: FRDM(2012)", *At.
Data Nucl. Data Tables* **109--110**, 1--204 (2016). - DOI
10.1016/j.adt.2015.10.002; arXiv:1508.06294. - Verified: INSPIRE
1389887.

**5.4 Grams2025 (BSkG4).** G. Grams, N. N. Shchechilin, A.
Sanchez-Fernandez, et al. (6 authors),
"Skyrme--Hartree--Fock--Bogoliubov mass models on a 3D mesh: IV.
Improved description of the isospin dependence of pairing", *Eur. Phys.
J. A* **61**, 35 (2025). - DOI 10.1140/epja/s10050-025-01503-x;
arXiv:2411.08007. - Verified: INSPIRE 2847411. - *Relation:* The paper
finds that HFB-27 and BSkG4 reproduce the sign of the K--A_b
anticorrelation and WS4 does not. BSkG4's isospin-dependent pairing is
directly relevant to the odd-nucleon contrast.

::: {#b.-comparisons-bayesian-averaging-and-machine-learning}
#### 5b. Comparisons, Bayesian averaging and machine learning
:::

**5.5 Sobiczewski2018 \[R\].** A. Sobiczewski, Yu. A. Litvinov, M.
Palczewski, "Detailed illustration of the accuracy of currently used
nuclear-mass models", *At. Data Nucl. Data Tables* **119**, 1--32
(2018). - DOI 10.1016/j.adt.2017.05.001; arXiv:1903.00886. - Verified:
INSPIRE 1633870. - *What:* A nuclide-by-nuclide and region-by-region
accuracy comparison of widely used global mass models. - *Relation:*
Compares masses. The paper compares filters, which isolate the
structure-carrying parts that mass rms values hide.

**5.6 Neufcourt2018 \[R\].** L. Neufcourt, Y. Cao, W. Nazarewicz, F.
Viens, "Bayesian approach to model-based extrapolation of nuclear
observables", *Phys. Rev. C* **98**, 034318 (2018). - DOI
10.1103/PhysRevC.98.034318; arXiv:1806.00552. - Verified: INSPIRE
1676191. - *What:* Bayesian (Gaussian-process and neural-network)
emulation of the residuals of global models for a derived quantity,
two-neutron separation energies. - *Relation:* A model comparison on a
derived quantity (S2n). The paper goes on to second and fourth
differences.

**5.7 Neufcourt2019 \[R\].** L. Neufcourt, Y. Cao, W. Nazarewicz, E.
Olsen, F. Viens, "Neutron drip line in the Ca region from Bayesian model
averaging", *Phys. Rev. Lett.* **122**, 062502 (2019). - DOI
10.1103/PhysRevLett.122.062502; arXiv:1901.07632. - Verified: INSPIRE
1716444. - *What:* Bayesian model averaging of several global models for
separation energies in the Ca region. - *Relation:* Model weighting from
derived quantities. The paper's per-filter skill scores could serve as
such weights.

**5.8 Neufcourt2020 \[R\].** L. Neufcourt, Y. Cao, S. A. Giuliani, W.
Nazarewicz, E. Olsen, et al. (6 authors), "Quantified limits of the
nuclear landscape", *Phys. Rev. C* **101**, 044307 (2020). - DOI
10.1103/PhysRevC.101.044307; arXiv:2001.05924. - Verified: INSPIRE
1776001. - *What:* Chart-wide Bayesian model averaging of separation
energies to quantify the drip lines. - *Relation:* As 5.7.

**5.9 Niu2016 \[R\].** Z. M. Niu, B. H. Sun, H. Z. Liang, Y. F. Niu, J.
Y. Guo, "Improved radial basis function approach with odd-even
corrections", *Phys. Rev. C* **94**, 054315 (2016). - DOI
10.1103/PhysRevC.94.054315; arXiv:1607.02075. - Verified: INSPIRE
1474441. - *What:* Adds explicit odd-even corrections to RBF residual
learning for global models. - *Relation:* Shows that model residuals
keep an odd-even pattern, consistent with the paper's finding that the
odd-nucleon contrast is reproduced worst.

**5.10 NiuLiang2018 \[R\].** Z. M. Niu, H. Z. Liang, "Nuclear mass
predictions based on Bayesian neural network approach with pairing and
shell effects", *Phys. Lett. B* **778**, 48--53 (2018). - DOI
10.1016/j.physletb.2018.01.002; arXiv:1801.04411. - Verified: INSPIRE
1648057. - *What:* A Bayesian neural network whose inputs explicitly
include pairing and shell terms. - *Relation:* Machine-learned masses
should be tested on the paper's filters, which is a stricter test than
mass rms.

**5.11 NiuLiang2022 \[R\].** Z. M. Niu, H. Z. Liang, "Nuclear mass
predictions with machine learning reaching the accuracy required by
r-process studies", *Phys. Rev. C* **106**, L021303 (2022). - DOI
10.1103/PhysRevC.106.L021303; arXiv:2208.04783. - Verified: INSPIRE
2133844. - *Relation:* As 5.10.

**5.12 Lovell2022 \[R\].** A. E. Lovell, A. T. Mohan, T. M. Sprouse, M.
R. Mumpower, "Nuclear masses learned from a probabilistic neural
network", *Phys. Rev. C* **106**, 014305 (2022). - DOI
10.1103/PhysRevC.106.014305; arXiv:2201.00676. - Verified: INSPIRE
1999628. - *What:* A probabilistic (mixture-density) neural network for
masses with uncertainties. - *Relation:* As 5.10.

**5.13 Mumpower2022 \[R\].** M. R. Mumpower, T. M. Sprouse, A. E.
Lovell, A. T. Mohan, "Physically interpretable machine learning for
nuclear masses", *Phys. Rev. C* **106**, L021301 (2022). - DOI
10.1103/PhysRevC.106.L021301; arXiv:2203.10594. - Verified: INSPIRE
2055564. - *Relation:* As 5.10.

**5.14 Wu2024 \[R\].** X.-H. Wu, P. Zhao, "Principal components of
nuclear mass models", *Sci. China Phys. Mech. Astron.* **67**, 272011
(2024). - DOI 10.1007/s11433-023-2342-4; arXiv:2405.15487. - Verified:
INSPIRE 2789924. - *What:* A principal-component analysis of the
differences between global mass models. - *Relation:* A complementary
decomposition. The paper projects onto physically defined filters
instead of statistical components.

**5.15 Qu2025 \[R\].** X.-Y. Qu, K.-M. Chen, C. Pan, Y.-Y. Yu, K.-Y.
Zhang, "Benchmarking nuclear energy density functionals with new mass
data", *Nucl. Sci. Tech.* **36**, 231 (2025). - DOI
10.1007/s41365-025-01821-1; arXiv:2505.09914. - Verified: INSPIRE
2921435. - *What:* Tests EDF predictions against newly measured
masses. - *Relation:* The closest recent analogue of the paper's
AME2026-versus-model comparison, but done on masses instead of filters.

::: center

------------------------------------------------------------------------
:::

::: {#precision-mass-measurements-in-the-regions-discussed}
### 6. Precision mass measurements in the regions discussed {#precision-mass-measurements-in-the-regions-discussed .unnumbered}
:::

::: {#a.-sn-sb-te-beyond-n82}
#### 6a. Sn, Sb, Te beyond N=82
:::

See also Hakala2012 (1.11) and Coraggio2013 (1.12).

**6.1 Beliuskina2024 \[R\].** O. Beliuskina, D. A. Nesterenko, A.
Jaries, et al. (27 authors), "Mass measurements in the ¹³²Sn region with
the JYFLTRAP double Penning trap mass spectrometer", *Phys. Rev. C*
**110**, 034325 (2024). - DOI 10.1103/PhysRevC.110.034325;
arXiv:2401.12807. - Verified: INSPIRE 2750600. - *Relation:* The new
JYFLTRAP input behind the paper's Sb quench and recovery beyond N=82
(already cited).

**6.2 VanSchelt2013 \[R\].** J. Van Schelt, D. Lascar, G. Savard, et
al. (14 authors), "First results from the CARIBU facility: Mass
measurements on the r-process path", *Phys. Rev. Lett.* **111**, 061102
(2013). - DOI 10.1103/PhysRevLett.111.061102; arXiv:1307.0429. -
Verified: INSPIRE 1240652. - *What:* First CPT/CARIBU masses of
neutron-rich fission fragments. - *Relation:* CPT inputs to the ¹³²Sn
region of AME2020 and AME2026.

**6.3 Valverde2024 \[R\].** A. A. Valverde, F. G. Kondev, B. Liu, et
al. (15 authors), "Precise mass measurements of A=133 isobars with the
Canadian Penning Trap: Resolving the Q_β⁻ anomaly at ¹³³Te", *Phys.
Lett. B* **858**, 139037 (2024). - DOI 10.1016/j.physletb.2024.139037;
arXiv:2312.06903. - Verified: INSPIRE 2735789. - *What:* Resolves a
Q-value anomaly in the A=133 chain next to ¹³²Sn. - *Relation:* An
example of a state or assignment problem distorting local mass
differences near ¹³²Sn.

**6.4 Valverde2026 \[R\].** A. A. Valverde, S. Cupp, A. Gross, et
al. (29 authors), "Exploration for astromers near ¹³²Sn with the
Canadian Penning Trap", *Phys. Rev. C* **113**, 065803 (2026). - DOI
10.1103/p2lt-gchf; arXiv:2511.19673. - Verified: INSPIRE 3086274. -
*Relation:* Isomer energies near ¹³²Sn, relevant to the paper's point
that isomer assignments drive the largest changes between AME editions.

**6.5 Cannon2026 \[A\].** A. Cannon, W. S. Porter, A. A. Valverde, et
al. (15 authors), "Precision mass measurements of ¹³⁰Te, ¹³⁰Sn, and
their impact on models for r-process nucleosynthesis", arXiv:2603.05628
\[nucl-ex\] (2026). - Preprint. - Verified:
https://arxiv.org/abs/2603.05628. - *What:* CPT PI-ICR masses of ¹³⁰Te,
¹³⁰Sn and the ¹³⁰Sn isomer. The ¹³⁰Sn value is twice as precise as
before. - *Relation:* A new input at N=80 for R_n and K just below the
¹³²Sn closure.

::: {#b.-cd-near-n82-all-already-cited-in-the-paper}
#### 6b. Cd near N=82 (all already cited in the paper)
:::

**6.6 Atanasov2015 \[R\].** D. Atanasov, P. Ascher, K. Blaum, et al. (22
authors), "Precision mass measurements of ¹²⁹⁻¹³¹Cd and their impact on
stellar nucleosynthesis via the rapid neutron capture process", *Phys.
Rev. Lett.* **115**, 232501 (2015). - DOI
10.1103/PhysRevLett.115.232501; arXiv:1512.05676. - Verified: INSPIRE
1408369.

**6.7 Knobel2016 \[R\].** R. Knöbel, M. Diwisch, F. Bosch, et al. (35
authors), "First direct mass measurements of stored neutron-rich
¹²⁹,¹³⁰,¹³¹Cd isotopes with FRS-ESR", *Phys. Lett. B* **754**, 288--293
(2016). - DOI 10.1016/j.physletb.2016.01.039. - Verified: INSPIRE
1517274. - Note: the preprint arXiv:1507.04470 has a different title,
"Direct mass measurements of Cd isotopes show strong shell gap at N=82"
(INSPIRE 1383099).

**6.8 Manea2020 \[R\].** V. Manea, J. Karthein, D. Atanasov, et al. (21
authors), "First glimpse of the N=82 shell closure below Z=50 from
masses of neutron-rich cadmium isotopes and isomers", *Phys. Rev. Lett.*
**124**, 092502 (2020). - DOI 10.1103/PhysRevLett.124.092502;
arXiv:2001.05075. - Verified: INSPIRE 1775726. - *Relation:* Shell-gap
and isomer issues below Z=50. These are the Cd windows the paper flags.

::: {#c.-the-uxb2ux2070ux2078pb-region-hg-tl-pb-bi-beyond-n126}
#### 6c. The ²⁰⁸Pb region (Hg, Tl, Pb, Bi; beyond N=126) {#c.-the-uxb2ux2070ux2078pb-region-hg-tl-pb-bi-beyond-n126}
:::

See also Neidherr2009 (2.6) and FreireFernandez2026 (3.10).

**6.9 Weber2008 \[R\].** C. Weber, G. Audi, D. Beck, et al. (10
authors), "Atomic mass measurements of short-lived nuclides around the
doubly-magic ²⁰⁸Pb", *Nucl. Phys. A* **803**, 1--29 (2008). - DOI
10.1016/j.nuclphysa.2007.12.014; arXiv:0801.2068. - Verified: INSPIRE
777372. - *What:* ISOLTRAP masses of nuclides around ²⁰⁸Pb. -
*Relation:* Inputs for the Bi odd-proton quench beyond ²⁰⁸Pb.

**6.10 Goodacre2021 \[R\].** T. Day Goodacre, A. V. Afanasjev, A. E.
Barzakh, et al. (51 authors), "Charge radii, moments, and masses of
mercury isotopes across the N=126 shell closure", *Phys. Rev. C*
**104**, 054322 (2021). - DOI 10.1103/PhysRevC.104.054322;
arXiv:2111.10468. - Verified: INSPIRE 1972888. - *Relation:* Hg masses
across N=126, the Z\<82 side of the paper's N=126 windows.

::: {#d.-rare-earths-nd-sm-eu-gd-tb-and-the-n90-shape-transition}
#### 6d. Rare earths (Nd, Sm, Eu, Gd, Tb) and the N≈90 shape transition
:::

**6.11 Vilen2018 \[A\].** M. Vilen, J. M. Kelly, A. Kankainen, et
al. (19 authors), "Precision mass measurements on neutron-rich
rare-earth isotopes at JYFLTRAP: Reduced neutron pairing and
implications for r-process calculations", *Phys. Rev. Lett.* **120**,
262701 (2018); Erratum *Phys. Rev. Lett.* **124**, 129901 (2020). - DOI
10.1103/PhysRevLett.120.262701; arXiv:1801.08940. - Verified: INSPIRE
1650875 and arXiv abstract. - *What:* First masses of ¹⁵⁸Nd, ¹⁶⁰Pm,
¹⁶²Sm and ¹⁶⁴⁻¹⁶⁶Gd. The neutron pairing metric D_n is weaker than mass
models predict. - *Relation:* Independent evidence that models
over-predict odd-even contrasts in deformed rare earths, the same
direction as the paper's model hierarchy.

**6.12 Vilen2020 \[R\].** M. Vilen, J. M. Kelly, A. Kankainen, et
al. (19 authors), "Exploring the mass surface near the rare-earth
abundance peak via precision mass measurements at JYFLTRAP", *Phys.
Rev. C* **101**, 034312 (2020). - DOI 10.1103/PhysRevC.101.034312;
arXiv:1908.05043. - Verified: INSPIRE 1749617. - *Relation:* Rare-earth
inputs to AME2020 and AME2026 near the ¹⁶²Tb case.

**6.13 Orford2018 \[R\].** R. Orford, N. Vassh, J. A. Clark, et al. (16
authors), "Precision mass measurements of neutron-rich neodymium and
samarium isotopes and their role in understanding rare-earth peak
formation", *Phys. Rev. Lett.* **120**, 262702 (2018). - DOI
10.1103/PhysRevLett.120.262702. - Verified: INSPIRE 1680572. -
*Relation:* CPT rare-earth inputs.

**6.14 Orford2020 \[R\].** R. Orford, F. G. Kondev, G. Savard, et
al. (14 authors), "Spin-trap isomers in deformed, odd-odd nuclei in the
light rare-earth region near N=98", *Phys. Rev. C* **102**, 011303
(2020). - DOI 10.1103/PhysRevC.102.011303. - Verified: INSPIRE
1808822. - *Relation:* The AME2020 input whose state assignment AME2026
revises for ¹⁶²Tb (already cited). This is the paper's main isomer case.

**6.15 Rausch2026 \[A\].** S. Rausch, A. Kankainen, N. Ambrosio-Macias,
et al. (13 authors), "Probing the evolution of deformation beyond N=90
and the astrophysical r-process through high-precision mass measurements
of neutron-rich ¹⁴⁶⁻¹⁵¹Ba", arXiv:2612.07157 \[nucl-ex\] (2026). -
Preprint. - Verified: https://arxiv.org/abs/2612.07157. - *What:*
JYFLTRAP PI-ICR masses of ¹⁴⁶⁻¹⁵¹Ba. S2n falls smoothly, and the sharp
shape change near N=90 is not clearly visible in it. - *Relation:*
Supports the paper's point that S2n alone hides shape transitions. The
K/A_b split is designed to expose them.

::: {#e.-fe-and-co-near-n40}
#### 6e. Fe and Co near N=40
:::

**6.16 Izzo2018 \[R\].** C. Izzo, G. Bollen, M. Brodeur, et al. (15
authors), "Precision mass measurements of neutron-rich Co isotopes
beyond N=40", *Phys. Rev. C* **97**, 014309 (2018). - DOI
10.1103/PhysRevC.97.014309; arXiv:1710.10499. - Verified: INSPIRE
1633486.

**6.17 Porter2022 \[R\].** W. S. Porter, B. Ashrafkhani, J. Bergmann, et
al. (35 authors), "Mapping the N=40 island of inversion: Precision mass
measurements of neutron-rich Fe isotopes", *Phys. Rev. C* **105**,
L041301 (2022). - DOI 10.1103/PhysRevC.105.L041301; arXiv:2203.10141. -
Verified: INSPIRE 2055544.

**6.18 Flayol2026 \[R\].** M. Flayol, P. Ascher, D. D. Dao, et al. (22
authors), "Island of inversion in neutron-rich cobalt isotopes revealed
from mass measurements", arXiv:2609.10754 (2026). - Preprint. -
Verified: INSPIRE 3202357.

*Relation of 6.16--6.18:* The N=40 island of inversion is a
shape-transition region where the paper's K--A_b anticorrelation and its
model dependence can be tested.

::: {#f.-nz-nuclei-ux2076ux2078as-ux2078ux2070y-region}
#### 6f. N=Z nuclei (⁶⁸As, ⁸⁰Y region) {#f.-nz-nuclei-ux2076ux2078as-ux2078ux2070y-region}
:::

See also Mardor2021 (2.10) and Wang2024 (2.11).

**6.19 Hamaker2021 \[R\].** A. Hamaker, E. Leistenschneider, R. Jain, et
al. (13 authors), "Precision mass measurement of lightweight
self-conjugate nucleus ⁸⁰Zr", *Nature Phys.* **17**, 1408--1412
(2021). - DOI 10.1038/s41567-021-01395-w; arXiv:2108.13419. - Verified:
INSPIRE 1913923. - *Relation:* An N=Z anchor next to ⁸⁰Y. - *Gap:* no
dedicated recent ⁸⁰Y mass paper was found within the search budget.

::: {#g.-facility-review}
#### 6g. Facility review
:::

**6.20 Ge2026.** Z. Ge, N. Ambrosio-Macias, A. Candiello, et al. (25
authors), "Recent advances and precision measurements with the JYFLTRAP
double Penning trap mass spectrometer", arXiv:2611.21588 \[nucl-ex\]
(2026). - Preprint. - Verified: INSPIRE 3230135. - *Relation:*
Summarises the JYFLTRAP inputs, including PI-ICR isomer separation, that
feed AME2026.

::: center

------------------------------------------------------------------------
:::

::: {#mass-evaluations-and-isomer-ground-state-assignment}
### 7. Mass evaluations and isomer / ground-state assignment {#mass-evaluations-and-isomer-ground-state-assignment .unnumbered}
:::

::: {#a.-evaluations}
#### 7a. Evaluations
:::

**7.1 Huang2026a (AME2026 I).** W. J. Huang, R. Chakma, M. Wang, F. G.
Kondev, S. Naimi, "The Ame2026 Atomic Mass Evaluation (I). Evaluation of
input data and adjustment procedures", *Chin. Phys. C* **50**, 120002
(2026). - DOI 10.1088/1674-1137/aebcec. - Verified:
https://iopscience.iop.org/article/10.1088/1674-1137/aebcec. The DOI is
also listed on the ANL atomic-mass-data page.

**7.2 Huang2026b (AME2026 II).** W. J. Huang, R. Chakma, M. Wang, F. G.
Kondev, S. Naimi, "The Ame2026 Atomic Mass Evaluation (II). Tables,
graphs, and references", *Chin. Phys. C* **50**, 120003 (2026). - DOI
10.1088/1674-1137/aebceb. - Verified: IOPscience article page.

**7.3 Kondev2026 (NUBASE2026).** F. G. Kondev, R. Chakma, W. J. Huang,
M. Wang, S. Naimi, "The Nubase2026 evaluation of fundamental nuclear
physics properties", *Chin. Phys. C* **50**, 120001 (2026). - DOI
10.1088/1674-1137/aebced. - Verified: IOPscience article page. - The
abstract says the evaluation covers ground states and isomers with
half-lives generally above 100 ns, and that values without data are
estimated from systematic trends in neighbouring nuclei.

**7.4 Huang2021 (AME2020 I).** W. J. Huang, M. Wang, F. G. Kondev, G.
Audi, S. Naimi, "The AME 2020 atomic mass evaluation (I). Evaluation of
input data, and adjustment procedures", *Chin. Phys. C* **45**, 030002
(2021). - DOI 10.1088/1674-1137/abddb0. - Verified: INSPIRE 1850403.

**7.5 Wang2021 (AME2020 II).** M. Wang, W. J. Huang, F. G. Kondev, G.
Audi, S. Naimi, "The AME 2020 atomic mass evaluation (II). Tables,
graphs and references", *Chin. Phys. C* **45**, 030003 (2021). - DOI
10.1088/1674-1137/abddaf. - Verified: INSPIRE 1850404.

**7.6 Kondev2021 (NUBASE2020).** F. G. Kondev, M. Wang, W. J. Huang, S.
Naimi, G. Audi, "The NUBASE2020 evaluation of nuclear physics
properties", *Chin. Phys. C* **45**, 030001 (2021). - DOI
10.1088/1674-1137/abddae. - Verified: INSPIRE 1850402.

**7.7 Audi2017 (NUBASE2016).** G. Audi, F. G. Kondev, M. Wang, W. J.
Huang, S. Naimi, "The NUBASE2016 evaluation of nuclear properties",
*Chin. Phys. C* **41**, 030001 (2017). - DOI
10.1088/1674-1137/41/3/030001. - Verified: INSPIRE 1519055. -
*Relation:* The paper takes AME2016 ground states through NUBASE2016, so
cite this.

::: {#b.-isomer-and-ground-state-assignment-in-mass-measurements}
#### 7b. Isomer and ground-state assignment in mass measurements
:::

See also Orford2020 (6.14), Valverde2024 (6.3), Valverde2026 (6.4) and
Manea2020 (6.8).

**7.8 Canete2024 \[R\].** L. Canete, S. Giraud, A. Kankainen, et al. (20
authors), "Long-sought isomer turns out to be the ground state of ⁷⁶Cu",
*Phys. Lett. B* **853**, 138663 (2024). - DOI
10.1016/j.physletb.2024.138663; arXiv:2401.14018. - Verified: INSPIRE
2751304. - *Relation:* A clear case of a ground-state/isomer swap, the
class of error the paper finds dominates edition-to-edition filter
changes.

**7.9 Hukkanen2023 \[R\].** M. Hukkanen, W. Ryssens, P. Ascher, et
al. (22 authors), "Odd-odd neutron-rich rhodium isotopes studied with
the double Penning trap JYFLTRAP", *Phys. Rev. C* **107**, 014306
(2023). - DOI 10.1103/PhysRevC.107.014306; arXiv:2210.10674. - Verified:
INSPIRE 2167303. - *What:* PI-ICR-resolved ground and isomeric states in
odd-odd Rh, compared with HFB. - *Relation:* Odd-odd state assignment
feeds C_Δ directly.

**7.10 Nesterenko2023 \[R\].** D. A. Nesterenko, J. Ruotsalainen, M.
Stryjczyk, et al. (29 authors), "High-precision measurements of
low-lying isomeric states in ¹²⁰⁻¹²⁴In with JYFLTRAP double Penning
trap", *Phys. Rev. C* **108**, 054301 (2023). - DOI
10.1103/PhysRevC.108.054301; arXiv:2306.11505. - Verified: INSPIRE
2670291. - *Relation:* Isomer energies in odd-Z In next to Z=50, where
proton-odd filters are evaluated.

**7.11 Cannarozzo2025 \[R\].** S. Cannarozzo, S. Pomp, A. Kankainen, et
al. (17 authors), "Isomeric yield ratios and mass spectrometry of Y and
Nb isotopes in the neutron-rich N=60 region: the unusual case of ⁹⁸Y",
*Phys. Lett. B* **871**, 140012 (2025). - DOI
10.1016/j.physletb.2025.140012; arXiv:2504.11274. - Verified: INSPIRE
2912107. - *Relation:* The isomer issue at the N=60 shape transition,
where K and A_b are anticorrelated.

::: center

------------------------------------------------------------------------
:::

::: {#theses}
### 8. Theses {#theses .unnumbered}
:::

**8.1 JariesPhD2025.** A. Jaries, "Precision mass spectrometry of
neutron-rich rare-earth isotopes and commissioning of HIBISCUS for
preparation of exotic beams". - Doctoral dissertation, University of
Jyväskylä (Faculty of Mathematics and Science), defended 5 June 2025. -
ISBN 978-952-86-0671-0; https://urn.fi/URN:ISBN:978-952-86-0671-0;
https://jyx.jyu.fi/handle/123456789/101714. - Verified: thesis.jyu.fi
record and JYU dissertation news page. - *What:* JYFLTRAP masses of 19
neutron-rich rare-earth isotopes, including first measurements in the
La, Tb and Dy chains, and S2n systematics. - *Relation:* The rare-earth
(Tb) region of the paper's isomer case.

**8.2 HukkanenPhD2023.** M. Hukkanen, "Penning-trap mass spectrometry:
commissioning of PIPERADE and measurements of neutron-rich A = 100-120
nuclei at JYFLTRAP". - PhD, University of Jyväskylä, 2023. -
https://urn.fi/URN:ISBN:978-951-39-9676-5;
https://jyx.jyu.fi/handle/123456789/88213. - Verified: INSPIRE 2820004.

**8.3 ManeaPhD2014.** V. Manea, "Penning-trap mass measurements of
exotic rubidium and gold isotopes for a mean-field study of pairing and
quadrupole correlations". - PhD, CSNSM Orsay, 2014.
https://tel.archives-ouvertes.fr/tel-01093204. - Verified: INSPIRE
1823986. - *Relation:* The thesis closest in theme. It studies pairing
(OES) and quadrupole correlations together from measured masses, the
same link as the paper's K--A_b anticorrelation.

**8.4 LiuPhD2025.** B. Liu, "Towards high-precision mass measurements at
the N=126 Factory". - PhD dissertation, University of Notre Dame,
defended 26 March 2025 (advisor M. Brodeur). -
https://curate.nd.edu/articles/thesis/Towards_High-Precision_Mass_Measurements_at_the_N_126_Factory/28766600. -
Verified: Notre Dame CurateND page. - *What:* CPT masses (Rh,
lanthanides) and preparations for N=126 measurements.

**8.5 RayThesis2022.** D. Ray, "Mass measurements of neutron-rich
nuclides for the astrophysical r process using the Canadian Penning trap
mass spectrometer". - Thesis, University of Manitoba, 2022. The degree
type is not stated on the repository page. -
http://hdl.handle.net/1993/36953. - Verified: MSpace record. - *What:*
34 CPT masses, 7 of them new, including four Ce isotopes.

**8.6 OrfordMSc2014.** R. Orford, "Precision mass measurements of
neutron-rich rare isotopes approaching the r-process path with the
Canadian Penning Trap mass spectrometer". - MSc thesis, McGill
University, December 2014. -
https://escholarship.mcgill.ca/downloads/9c67wq82z. - Verified: thesis
PDF title page and abstract.

**8.7 LeistenschneiderPhD2019.** E. Leistenschneider, "Dawning of
nuclear magicity in N=32 seen through precision mass spectrometry". -
PhD, University of British Columbia, October 2019 (TITAN). - Verified:
thesis PDF at
https://titan.triumf.ca/research/publications/Leistenschneider_PhD_UBC_2019.pdf
(TRIUMF-hosted copy; the UBC cIRcle pages were blocked to the
fetcher). - *Relation:* Shell-gap evidence from S2n derivatives at N=32.

**8.8 IzzoPhD2018.** C. J. Izzo, "Mass measurements of neutron-rich
cobalt isotopes beyond N = 40 and the development of a single ion
Penning trap mass spectrometer for rare isotopes". - PhD, Michigan State
University, 2018. - Verified: INSPIRE 2693069 (no repository URL in the
record).

**8.9 FlayolPhD2024.** M. Flayol, "Development and characterisation of
the double Penning trap PIPERADE and mass measurements of neutron-rich
isotopes near N=40". - PhD, LP2I Bordeaux, 2024.
https://tel.archives-ouvertes.fr/tel-04956605v1. - Verified: INSPIRE
2899269.

**8.10 AlthubitiPhD2017.** N. A. Althubiti, "Tracking the neutron i13/2
orbital in the neutron-deficient polonium isotopes with the
high-precision ISOLTRAP mass spectrometer at CERN-ISOLDE". - PhD,
University of Manchester. The title page says 2017; the INSPIRE thesis
date is 2018. - CERN-THESIS-2017-414. Verified: INSPIRE 1820050 and the
CERN-repository PDF. - Also
https://repository.cern/records/6kj46-93z40. - *Relation:* ISOLTRAP
isomer-state determination by mass measurement in the Po chain.

**8.11 RahamanPhD2005.** M. S. Rahaman, "First on-line mass measurements
at SHIPTRAP and mass determinations of neutron-rich Fr and Ra isotopes
at ISOLTRAP". - PhD, Universität Heidelberg, 2005.
https://repository.gsi.de/record/55446. - Verified: INSPIRE 1805661. -
*Relation:* ISOLTRAP masses north-east of ²⁰⁸Pb.

**8.12 DillingPhD2002** (lower priority). J. Dilling, "Direct mass
measurement on exotic nuclei with SHIPTRAP and ISOLTRAP". - PhD,
Heidelberg University, 2002. https://repository.gsi.de/record/205553. -
Verified: INSPIRE 1805596.

*Gap:* no thesis devoted specifically to OES, mass filters or shell gaps
*from masses* (as opposed to measurements) turned up in INSPIRE. The
INSPIRE query for theses with "odd-even" or "staggering" plus "mass" in
the title returned 0 hits. ManeaPhD2014 comes closest.

::: center

------------------------------------------------------------------------
:::

::: {#unverified-items-not-in-literature.bib}
### Unverified items (not in `literature.bib`) {#unverified-items-not-in-literature.bib .unnumbered}
:::

::: longtable
@ \>

p(- 2) \* \>

p(- 2) \* @

Item

&

Why unverified

\
M. Dworschak et al., "Restoration of the N=82 shell gap from direct mass
measurements of ¹³²,¹³⁴Sn", PRL **100**, 072501 (2008) (expected) & Seen
only in search listings (HAL, PubMed mirrors). The HAL page was
bot-blocked, and an INSPIRE DOI lookup returned no record.\
AME2016 Parts I and II (Huang et al. / Wang et al., CPC **41**, 030002
and 030003, 2017) & The AMDC page confirms only the journal, volume and
article numbers. Titles and authors were not checked: INSPIRE title
queries found NUBASE2016 only.\
G. F. Bertsch, "Nuclear pairing: Basic phenomena revisited",
arXiv:1203.5529, DOI 10.1142/9789814412490_0003 & arXiv number and DOI
verified (INSPIRE 1094918), but the book title, editors and pages are
missing from the record.\
K. Kaneko, M. Hasegawa, "Proton-neutron interactions in N≈Z nuclei",
arXiv:nucl-th/9906001 & INSPIRE 500981 has no journal publication.\
R. Knöbel et al., *Eur. Phys. J. A* **52**, 138 (2016) ("New results
from isochronous mass measurements of neutron-rich uranium fission
fragments ...") & Seen only as ADS and university listing titles in
search results; not opened.\
BSkG5, arXiv:2601.05968 (cited in the paper) & Not looked up in this
survey.\
Welker et al. 2017 (⁷⁹Cu, PRL 119, 192502); Kankainen--Äystö--Jokinen
2012 J. Phys. G review & Not reached within the search budget.\
Notre Dame PhD thesis (2019, advisor M. Brodeur), "precision mass
measurements of neutron-rich rare-earth isotopes ... MR-TOF ...",
https://curate.nd.edu/show/zw12z320540 & The page does not show the
author, and the exact title was not obtained.\
JYX theses https://jyx.jyu.fi/jyx/Record/jyx_123456789_65448 ("Mass
measurements and production of ions at IGISOL for the astrophysical r-
and rp-processes") and jyx_123456789_58887 & JYX and thesis.jyu.fi
returned server or robots errors, so the author, year and degree were
not confirmed.\
PhD theses of M. Vilén (JYU) and J. Hakala (JYU) & Not located on a
verifiable page. INSPIRE thesis queries for these authors returned
nothing.\
Greifswald ePub 2009 docId 519; Heidelberg volltextserver 21444; UBC
cIRcle items 1.0437099, 1.0383355, 1.0401807, 1.0447966;
CERN-THESIS-2009-233 & All bot-blocked or served as binary, so no
metadata could be read.\
A dedicated ⁸⁰Y mass-measurement paper; recent direct Bi/Po/At masses
beyond N=126 (other than Weber2008 and RahamanPhD2005) & Not found
within the search budget.\
:::

::: center

------------------------------------------------------------------------
:::

::: {#ten-items-most-important-for-the-introduction}
### Ten items most important for the introduction {#ten-items-most-important-for-the-introduction .unnumbered}
:::

1.  **Satula1998.** The canonical statement that the OES mixes pairing
    and mean-field (shape) parts. It motivates separating them with
    filters.

2.  **Dobaczewski2001.** Introduces binding-energy "filters" for pairing
    versus single-particle spacing. The paper is the chart-wide,
    kernel-exact continuation.

3.  **Bender2000.** Compares the 3-, 4- and 5-point gap formulas
    (5-point most robust, others off by up to 30%). The
    frequency-response analysis explains why.

4.  **Changizi2015.** The modern verdict on which three-point centring
    isolates pairing. It supports the paper's Δ3 conventions and the
    R\^OES identity.

5.  **Zhang1989.** The definition of δV_pn as a two-step double
    difference. Needed to place C_Δ, the unit-step mixed fourth
    difference, among existing indicators.

6.  **Stoitsov2007.** The template for testing a mass-difference filter
    against global DFT at global, regional and local scales. The paper
    does this for four model families and several filters.

7.  **Hakala2012.** The experimental precedent for a Z-dependent quench
    of neutron OES just beyond ¹³²Sn, which models did not explain. The
    paper's Sb and Bi results generalise it.

8.  **Wang2024 (PRL 132, 232501).** A recent high-profile
    odd-odd/even-even split of δV_pn along N=Z. It is exactly the
    contrast C_Δ isolates, and it supports the N−Z=2 discussion.

9.  **Huang2026a, Huang2026b, Kondev2026 (AME2026, NUBASE2026).** The
    data the paper is built on. Cite them with AME2020 Parts I and II
    and NUBASE2016, the latter two currently missing from the paper's
    bibliography.

10. **Bender2006.** Shows that correlation energies contaminate
    mass-derived shell gaps near closures and transitions. It motivates
    an OES-free curvature K and a curvature-free OES gradient A_b.

Close alternates: - **Vilen2018** (models overestimate neutron pairing
in rare earths). - **Orford2020** (the ¹⁶²Tb isomer input). -
**Neufcourt2018** (model comparison on S2n). - **Lunney2003** (the
general review, already cited).

# All figures on AME2020 (for comparison)

The same figures, computed from AME2020 with the same models; their
captions are those of the corresponding AME2026 figures.

![**Figure 15.** AME2020 version of
Fig. 1.](./figures2020/fig1_kernels.png){#fig:a20-fig1_kernels
width="\\textwidth"}

![**Figure 16.** AME2020 version of
Fig. 4.](./figures2020/fig2_maps_neutron.png){#fig:a20-fig2_maps_neutron
width="\\textwidth"}

![**Figure 17.** AME2020 version of
Fig. 5.](./figures2020/fig3_maps_proton.png){#fig:a20-fig3_maps_proton
width="\\textwidth"}

![**Figure 18.** AME2020 version of
Fig. 6.](./figures2020/fig6_pairing_law.png){#fig:a20-fig6_pairing_law
width="\\textwidth"}

![**Figure 19.** AME2020 version of
Fig. 7.](./figures2020/fig4_post_closure.png){#fig:a20-fig4_post_closure
width="\\textwidth"}

![**Figure 20.** AME2020 version of
Fig. 8.](./figures2020/fig5_models.png){#fig:a20-fig5_models
width="\\textwidth"}

![**Figure 21.** AME2020 version of
Fig. 9.](./figures2020/fig9_K_vs_Abar.png){#fig:a20-fig9_K_vs_Abar
width="\\textwidth"}

![**Figure 22.** AME2020 version of
Fig. 10.](./figures2020/fig10_odd_nucleon_quenching.png){#fig:a20-fig10_odd_nucleon_quenching
width="\\textwidth"}

![**Figure 23.** AME2020 version of
Fig. 11.](./figures2020/fig8_chains.png){#fig:a20-fig8_chains
width="\\textwidth"}

![**Figure 24.** AME2020 version of
Fig. 12.](./figures2020/fig7_consensus.png){#fig:a20-fig7_consensus
width="\\textwidth"}

![**Figure 25.** AME2020 version of
Fig. 3.](./figures2020/fig12_filter_comparison.png){#fig:a20-fig12_filter_comparison
width="\\textwidth"}

# Citation verification

::: longtable
p0.45p0.45 Reference & How verified\
AME2026 I, II; NUBASE2026 & title pages of the supplied papers (CPC 50,
120001--120003)\
Orford et al., PRC 102, 011303 (2020) & AME2026 Part II references, key
2020Or03\
Beliuskina et al., PRC 110, 034325 (2024) & AME2026 Part II references,
key 2024Be25\
WS4, PLB 734, 215 (2014) & arXiv:1405.2616 and library record\
HFB-27, PRC 88, 061302(R) (2013) & publisher PDF\
FRDM-2012, ADNDT 109--110, 1 (2016) & LANL T-2 page\
BSkG4, EPJA 61, 35 (2025) & EPJA page and INSPIRE\
BSkG5, arXiv:2601.05968 & arXiv page (not used)\
Satuła 1998; Dobaczewski 2001; Jensen 1984; Bender 2000; Zhang 1989;
Lunney 2003; Atanasov 2015; Knöbel 2016; Manea 2020; Sen 1968; Efron
1993 & checked for v2; Satuła spelling corrected in v3\
:::

# Corrections and changes relative to version 2

-   Models replaced by the newest available table of each family: WS3 →
    WS4, HFB-26 → HFB-27, FRDM-1995 → FRDM-2012, BSkG3 → BSkG4; all
    model statements recomputed.

-   Primary data AME2026 (unrounded mass_1.mas26); AME2020 and AME2016
    used for comparison.

-   "Rise after every closure" corrected to "six of seven"; N = 126 is
    window-dependent.

-   "Orthogonal kernels, so the K--Ā correlation is not noise" made
    precise: zero only for equal errors; with the real errors the noise
    contributes r = -0.02.

-   K--Ā figure: Theil--Sen line now with 95% chain-bootstrap band,
    binned conditional medians and confidence intervals.

-   Pairing-law curves now with 95% chain-bootstrap bands (200 refits).

-   "None above z = 2" no longer holds with the newest models: 5
    windows, all straddling closures.

-   Revisions counted with a 0.5 keV floor (rounding-level shifts of
    very precise light masses excluded).

-   AME2016→2020 rare-earth signal re-interpreted: caused by the 162Tb
    ground-state assignment of AME2020; earlier link to reduced pairing
    withdrawn.

-   New exact identities: K = ½\[δ2n(N) − δ2n(N−1)\], Δ⁽⁵⁾ =
    ¼\[Δ⁽³⁾(N−1) + 2Δ⁽³⁾(N) + Δ⁽³⁾(N+1)\], C_Δ = −¼(−1)\^N δ²_N δ²_Z ME;
    duplicated 80Y candidate merged.

-   Edition stability stated exactly: six of seven post-closure means
    within the AME2020 68% interval; Z = 50 moves from 91 to 79 keV.

-   All figures pass an automatic layout audit (no overlapping text,
    legends off data, fonts ≥ 6 pt); off-scale points drawn as edge
    markers.

-   New section comparing the filters with Δ⁽³⁾, Δ⁽⁴⁾, Δ⁽⁵⁾, δ2n and
    δV_pn (compare_filters.py, Fig. 12, comparison table, fact checks
    D1--D6).

-   New title; introduction rewritten from a verified literature and
    thesis survey; AME2020 Part I and NUBASE2016 now cited.

-   Journal version in REVTeX 4.2 (Physical Review C) with only
    publication material; the complete extended version forms the body
    of the private report.

-   Layout audit extended: legends or labels crossing an axes frame are
    now detected.

# Every numerical macro

Every number in the paper is one of these macros, generated by
run_analysis.py (numbers.tex) and make_v3_macros.py (numbers_v3.tex).

  macro                                       value macro                                       value
  ------------------- ----------------------------- ------------------- -----------------------------
  `Edition`                                 AME2026 `NgS`                                        3723
  `NgSmeas`                                    2687 `NRn`                                        2151
  `NRp`                                        1945 `SigRn`                                       9.7
  `SigRp`                                      10.2 `DevKernel`                                 1e-11
  `DevDthree`                                 7e-12 `DevSum`                                    7e-12
  `MeanN`                                       -35 `FracPosN`                                     40
  `RmsKN`                                       480 `RmsAbarN`                                    245
  `RmsRoesN`                                    340 `PowExpN`                                   -0.63
  `NWinN`                                      1647 `MeanP`                                        -5
  `FracPosP`                                     57 `RmsKP`                                       548
  `RmsAbarP`                                    288 `RmsRoesP`                                    406
  `PowExpP`                                   -0.71 `NWinP`                                      1347
  `NConsTwo`                                      5 `NConsAny`                                    897
  `LawNOddC`                                    3.2 `LawNOddAlpha`                               0.20
  `LawNOddBeta`                                 7.6 `LawNOddRms`                                  218
  `LawNOddMean`                                 884 `LawNOddNum`                                  906
  `LawNEvenC`                                   7.6 `LawNEvenAlpha`                              0.35
  `LawNEvenBeta`                                6.6 `LawNEvenRms`                                 187
  `LawNEvenMean`                               1079 `LawNEvenNum`                                 826
  `SmoothN`                                   -41.2 `EvenOddN`                                   1.22
  `CRmsN`                                       150 `CNumN`                                      1660
  `COddN`                                        21 `CEvenN`                                      -22
  `CorrKAN`                                   -0.29 `SpearKAN`                                  -0.32
  `SpearKALoN`                                -0.35 `SpearKAHiN`                                -0.29
  `TheilKAN`                                  -0.32 `NKAN`                                       1525
  `LawPOddC`                                    3.0 `LawPOddAlpha`                               0.22
  `LawPOddBeta`                                 6.9 `LawPOddRms`                                  211
  `LawPOddMean`                                 825 `LawPOddNum`                                  801
  `LawPEvenC`                                  13.4 `LawPEvenAlpha`                              0.45
  `LawPEvenBeta`                                1.7 `LawPEvenRms`                                 189
  `LawPEvenMean`                               1405 `LawPEvenNum`                                 694
  `SmoothP`                                    40.2 `EvenOddP`                                   1.70
  `CRmsP`                                       157 `CNumP`                                      1568
  `COddP`                                       -14 `CEvenP`                                       16
  `CorrKAP`                                   -0.18 `SpearKAP`                                  -0.27
  `SpearKALoP`                                -0.31 `SpearKAHiP`                                -0.23
  `TheilKAP`                                  -0.22 `NKAP`                                       1186
  `SuppNOne`                                   -235 `SuppNOneLo`                                 -259
  `SuppNOneHi`                                 -213 `SuppNOneNum`                                  32
  `SuppNTwo`                                   -279 `SuppNTwoLo`                                 -296
  `SuppNTwoHi`                                 -263 `SuppNTwoNum`                                  30
  `SuppNThree`                                 -320 `SuppNThreeLo`                               -361
  `SuppNThreeHi`                               -278 `SuppNThreeNum`                                31
  `SuppNFour`                                  -313 `SuppNFourLo`                                -343
  `SuppNFourHi`                                -284 `SuppNFourNum`                                 31
  `SuppPOne`                                   -247 `SuppPOneLo`                                 -272
  `SuppPOneHi`                                 -224 `SuppPOneNum`                                  40
  `SuppPTwo`                                   -280 `SuppPTwoLo`                                 -310
  `SuppPTwoHi`                                 -252 `SuppPTwoNum`                                  39
  `SuppPThree`                                 -299 `SuppPThreeLo`                               -337
  `SuppPThreeHi`                               -263 `SuppPThreeNum`                                42
  `SuppPFour`                                  -304 `SuppPFourLo`                                -340
  `SuppPFourHi`                                -269 `SuppPFourNum`                                 38
  `CDSbA`                                      -118 `CDSbB`                                       -91
  `CDSbC`                                      -131 `CDSbD`                                      -176
  `CDSbE`                                      -242 `CDSbF`                                      -397
  `CDSbG`                                      -367 `CDSbH`                                      -344
  `CDSbI`                                      -252 `CDBiQ`                                       -92
  `CDBiR`                                       -92 `CDBiS`                                      -115
  `CDBiT`                                      -149 `CDBiU`                                       -89
  `CDBiV`                                       -44 `CDBiW`                                      -209
  `CDBiX`                                      -415 `CDBiY`                                      -357
  `CDBiZ`                                      -290 `CDBiA`                                      -221
  `CDBiB`                                      -135 `CDBiC`                                      -117
  `BiRecovTwo`                                 +136 `CcBiA`                                       136
  `CcBiAs`                                        6 `CcBiB`                                       155
  `CcBiBs`                                       12 `CcBiC`                                       104
  `CcBiCs`                                       15 `CcBiD`                    $-$`<!-- -->`{=html}48
  `CcBiDs`                                       24 `CcBiE`                                         6
  `CcBiEs`                                       30 `CcBiF`                                        45
  `CcBiFs`                                       37 `CcBiG`                                        11
  `CcBiGs`                                       18 `CcBiH`                    $-$`<!-- -->`{=html}30
  `CcBiHs`                                       33 `CcBiI`                    $-$`<!-- -->`{=html}25
  `CcBiIs`                                       21 `CcBiJ`                     $-$`<!-- -->`{=html}2
  `CcBiJs`                                       12 `CcBiK`                                        80
  `CcBiKs`                                       14 `CcBiL`                                       126
  `CcBiLs`                                       10 `CcBiM`                     $-$`<!-- -->`{=html}1
  `CcBiMs`                                       17 `CcBiN`                    $-$`<!-- -->`{=html}88
  `CcBiNs`                                       15 `CcBiO`                    $-$`<!-- -->`{=html}10
  `CcBiOs`                                       20 `CcBiP`                                        66
  `CcBiPs`                                       21 `CcBiQ`                                        46
  `CcBiQs`                                       21 `CcBiR`                                        10
  `CcBiRs`                                       20 `CcBiS`                    $-$`<!-- -->`{=html}23
  `CcBiSs`                                       17 `CcBiT`                    $-$`<!-- -->`{=html}57
  `CcBiTs`                                       15 `CcBiU`                                        26
  `CcBiUs`                                        8 `CcBiV`                                       105
  `CcBiVs`                                        9 `CcBiW`                   $-$`<!-- -->`{=html}120
  `CcBiWs`                                        5 `CcBiX`                   $-$`<!-- -->`{=html}371
  `CcBiXs`                                        3 `CcBiY`                   $-$`<!-- -->`{=html}148
  `CcBiYs`                                        2 `CcBiZ`                                       125
  `CcBiZs`                                        2 `CcSbC`                    $-$`<!-- -->`{=html}13
  `CcSbCs`                                        7 `CcSbD`                    $-$`<!-- -->`{=html}85
  `CcSbDs`                                       15 `CcSbE`                   $-$`<!-- -->`{=html}111
  `CcSbEs`                                        8 `CcSbF`                   $-$`<!-- -->`{=html}221
  `CcSbFs`                                        4 `CcSbG`                   $-$`<!-- -->`{=html}125
  `CcSbGs`                                        5 `CcSbH`                                        53
  `CcSbHs`                                       11 `CcSbI`                                       115
  `CcSbIs`                                       37 `CcSnC`                                        21
  `CcSnCs`                                       12 `CcSnD`                                        97
  `CcSnDs`                                       10 `CcSnE`                                       199
  `CcSnEs`                                        9 `CcSnF`                   $-$`<!-- -->`{=html}142
  `CcSnFs`                                       19 `CcSnG`                   $-$`<!-- -->`{=html}296
  `CcSnGs`                                       24 `CcTeC`                     $-$`<!-- -->`{=html}4
  `CcTeCs`                                        4 `CcTeD`                                        47
  `CcTeDs`                                        8 `CcTeE`                                        58
  `CcTeEs`                                        6 `CcTeF`                                       218
  `CcTeFs`                                        5 `CcTeG`                                       228
  `CcTeGs`                                        5 `CcTeH`                                        11
  `CcTeHs`                                        6 `CcTeI`                    $-$`<!-- -->`{=html}71
  `CcTeIs`                                       21 `ConsMax`                                    2.63
  `DevCD`                                         0 `EaCand`                                        1
  `EaCandIndep`                                   1 `EaMeasBoth`                                 2476
  `EaNewInfoMax`                                 75 `EaNewInfoMin`                                 61
  `EaNewMeas`                                    71 `EaNewNuc`                                    122
  `EaNowExtrap`                                  22 `EaRevTiny`                                     8
  `EaRevised`                                    14 `EaRoesChanged`                                25
  `EaScreenMean`                               0.61 `EaScreenN`                                   810
  `EaScreenThree`                                 1 `EaScreenTwo`                                  15
  `EbCand`                                        4 `EbCandIndep`                                   3
  `EbMeasBoth`                                 2539 `EbNewInfoMax`                                169
  `EbNewInfoMin`                                125 `EbNewMeas`                                   140
  `EbNewNuc`                                    165 `EbNowExtrap`                                  11
  `EbRevTiny`                                     3 `EbRevised`                                    39
  `EbRoesChanged`                                59 `EbScreenMean`                               0.58
  `EbScreenN`                                  1632 `EbScreenThree`                                 9
  `EbScreenTwo`                                  47 `FcABSkG`                $-$`<!-- -->`{=html}0.06
  `FcABSkGHi`                                  0.23 `FcABSkGLo`              $-$`<!-- -->`{=html}0.53
  `FcAFRDM`                                    0.29 `FcAFRDMHi`                                  0.40
  `FcAFRDMLo`                                  0.16 `FcAHFB`                 $-$`<!-- -->`{=html}0.69
  `FcAHFBHi`               $-$`<!-- -->`{=html}0.36 `FcAHFBLo`               $-$`<!-- -->`{=html}1.15
  `FcAMedFar`                $-$`<!-- -->`{=html}30 `FcAN`                                       2040
  `FcARms`                                      245 `FcAWS`                                      0.49
  `FcAWSHi`                                    0.57 `FcAWSLo`                                    0.39
  `FcCDBSkG`                                   0.11 `FcCDBSkGHi`                                 0.19
  `FcCDBSkGLo`                                 0.00 `FcCDFRDM`                                   0.69
  `FcCDFRDMHi`                                 0.74 `FcCDFRDMLo`                                 0.63
  `FcCDHFB`                                    0.21 `FcCDHFBHi`                                  0.33
  `FcCDHFBLo`                                  0.08 `FcCDMedFar`               $-$`<!-- -->`{=html}65
  `FcCDN`                                      1970 `FcCDRms`                                     385
  `FcCDWS`                                     0.80 `FcCDWSHi`                                   0.83
  `FcCDWSLo`                                   0.77 `FcCeilMin`                                 0.977
  `FcCosDnK`                                   0.71 `FcCosDtDn`                                  0.67
  `FcCosKA`                                       0 `FcCosVpnCD`                                 0.33
  `FcDnBSkG`                                   0.91 `FcDnBSkGHi`                                 0.93
  `FcDnBSkGLo`                                 0.89 `FcDnFRDM`                                   0.91
  `FcDnFRDMHi`                                 0.93 `FcDnFRDMLo`                                 0.90
  `FcDnHFB`                                    0.90 `FcDnHFBHi`                                  0.91
  `FcDnHFBLo`                                  0.88 `FcDnMedFar`                                  692
  `FcDnN`                                      2170 `FcDnRms`                                    2092
  `FcDnWS`                                     0.96 `FcDnWSHi`                                   0.96
  `FcDnWSLo`                                   0.95 `FcDtBSkG`                                   0.92
  `FcDtBSkGHi`                                 0.94 `FcDtBSkGLo`                                 0.90
  `FcDtFRDM`                                   0.95 `FcDtFRDMHi`                                 0.96
  `FcDtFRDMLo`                                 0.94 `FcDtHFB`                                    0.90
  `FcDtHFBHi`                                  0.91 `FcDtHFBLo`                                  0.88
  `FcDtMedFar`                                  992 `FcDtN`                                      2356
  `FcDtRms`                                    1192 `FcDtWS`                                     0.96
  `FcDtWSHi`                                   0.97 `FcDtWSLo`                                   0.96
  `FcEVEditionMax`                             0.03 `FcEVNewHi`                                  0.80
  `FcEVNewLo`              $-$`<!-- -->`{=html}0.69 `FcEVOldHi`                                  0.98
  `FcEVOldLo`                                  0.90 `FcGBSkG`                                    0.07
  `FcGBSkGHi`                                  0.34 `FcGBSkGLo`              $-$`<!-- -->`{=html}0.32
  `FcGFRDM`                                    0.35 `FcGFRDMHi`                                  0.45
  `FcGFRDMLo`                                  0.23 `FcGHFB`                 $-$`<!-- -->`{=html}0.32
  `FcGHFBHi`               $-$`<!-- -->`{=html}0.03 `FcGHFBLo`               $-$`<!-- -->`{=html}0.71
  `FcGMedFar`                $-$`<!-- -->`{=html}13 `FcGN`                                       1848
  `FcGRms`                                      396 `FcGWS`                                      0.57
  `FcGWSHi`                                    0.64 `FcGWSLo`                                    0.47
  `FcKBSkG`                                    0.41 `FcKBSkGHi`                                  0.56
  `FcKBSkGLo`                                  0.18 `FcKFRDM`                                    0.54
  `FcKFRDMHi`                                  0.59 `FcKFRDMLo`                                  0.48
  `FcKHFB`                                     0.23 `FcKHFBHi`                                   0.38
  `FcKHFBLo`                                   0.03 `FcKMedFar`                 $-$`<!-- -->`{=html}9
  `FcKN`                                       2040 `FcKRms`                                      480
  `FcKWS`                                      0.73 `FcKWSHi`                                    0.77
  `FcKWSLo`                                    0.68 `FcKinkA`                                     125
  `FcKinkDn`                                   1000 `FcKinkDt`                                    250
  `FcKinkK`                                     250 `FcRBSkG`                                    0.13
  `FcRBSkGHi`                                  0.37 `FcRBSkGLo`              $-$`<!-- -->`{=html}0.22
  `FcRFRDM`                                    0.39 `FcRFRDMHi`                                  0.47
  `FcRFRDMLo`                                  0.30 `FcRHFB`                 $-$`<!-- -->`{=html}0.30
  `FcRHFBHi`               $-$`<!-- -->`{=html}0.09 `FcRHFBLo`               $-$`<!-- -->`{=html}0.58
  `FcRMedFar`                $-$`<!-- -->`{=html}24 `FcRN`                                       2151
  `FcRRms`                                      340 `FcRWS`                                      0.60
  `FcRWSHi`                                    0.66 `FcRWSLo`                                    0.53
  `FcRhoCDVpn`                                0.006 `FcRhoCDVpnN`                                1857
  `FcRhoCDVpnOld`         $-$`<!-- -->`{=html}0.002 `FcRhoDtDf`                                  0.87
  `FcRhoDtDn`                                  0.25 `FcRhoKA`                                    0.13
  `FcRhoKDn`                                   0.15 `FcRhoKDt`                                   0.00
  `FcSpreadNewMin`                             0.49 `FcSpreadOldMax`                             0.07
  `FcVpnBSkG`                                  0.96 `FcVpnBSkGHi`                                0.97
  `FcVpnBSkGLo`                                0.95 `FcVpnFRDM`                                  0.97
  `FcVpnFRDMHi`                                0.97 `FcVpnFRDMLo`                                0.96
  `FcVpnHFB`                                   0.96 `FcVpnHFBHi`                                 0.97
  `FcVpnHFBLo`                                 0.96 `FcVpnMedFar`                                 329
  `FcVpnN`                                     2077 `FcVpnRms`                                    604
  `FcVpnWS`                                    0.98 `FcVpnWSHi`                                  0.99
  `FcVpnWSLo`                                  0.98 `FeFail`                                        0
  `FeN`                                         108 `FeNotRobust`                                   1
  `FePass`                                      107 `FfFail`                                        0
  `FfN`                                         108 `FfNotRobust`                                   1
  `FfPass`                                      107 `FracNegChains`                                88
  `LawNEvenAlphaHi`                            0.41 `LawNEvenAlphaLo`                            0.28
  `LawNEvenBetaHi`                              7.3 `LawNEvenBetaLo`                              5.9
  `LawNOddAlphaHi`                             0.28 `LawNOddAlphaLo`                             0.13
  `LawNOddBetaHi`                               8.6 `LawNOddBetaLo`                               6.7
  `LawPEvenAlphaHi`                            0.50 `LawPEvenAlphaLo`                            0.39
  `LawPEvenBetaHi`                              2.5 `LawPEvenBetaLo`                              0.8
  `LawPOddAlphaHi`                             0.32 `LawPOddAlphaLo`                             0.14
  `LawPOddBetaHi`                               7.9 `LawPOddBetaLo`                               6.0
  `NCDboth`                                    3131 `NChains`                                      74
  `NFigAudited`                                  28 `NLayoutIssues`                                 0
  `NRmsa`                                      2457 `NRmsb`                                      2591
  `NSigNinetyFive`                                6 `NTrans`                                      128
  `NoiseFrac`                                     7 `NoiseShare`                                    7
  `NullMean`                                   0.03 `NullSd`                                     0.02
  `NullZ`                    $-$`<!-- -->`{=html}16 `PearsonKA`              $-$`<!-- -->`{=html}0.29
  `PostNa`                                       54 `PostNaeven`                                    2
  `PostNahi`                                     84 `PostNahii`                                   116
  `PostNalo`                                     25 `PostNaloo`                                     1
  `PostNaodd`                                   108 `PostNb`                                       50
  `PostNbeven`                                   76 `PostNbhi`                                     58
  `PostNbhii`                                    64 `PostNblo`                                     42
  `PostNbloo`                                    33 `PostNbodd`                                    25
  `PostNc`                                       56 `PostNceven`                                   52
  `PostNchi`                                     65 `PostNchii`                                    74
  `PostNclo`                                     47 `PostNcloo`                                    37
  `PostNcodd`                                    59 `PostNd`                                       22
  `PostNdeven`                                    1 `PostNdhi`                                     42
  `PostNdhii`                                    63 `PostNdlo`                                      2
  `PostNdloo`                $-$`<!-- -->`{=html}17 `PostNdodd`                                    42
  `PostZa`                                      113 `PostZaeven`                                   91
  `PostZahi`                                    146 `PostZahii`                                   176
  `PostZalo`                                     79 `PostZaloo`                                    42
  `PostZaodd`                                   134 `PostZb`                                       79
  `PostZbeven`                                   77 `PostZbhi`                                     91
  `PostZbhii`                                   103 `PostZblo`                                     66
  `PostZbloo`                                    54 `PostZbodd`                                    81
  `PostZc`                                       73 `PostZceven`                                   75
  `PostZchi`                                     87 `PostZchii`                                   100
  `PostZclo`                                     58 `PostZcloo`                                    44
  `PostZcodd`                                    70 `QdBiA`                   $-$`<!-- -->`{=html}221
  `QdBiAs`                                        6 `QdBiB`                   $-$`<!-- -->`{=html}135
  `QdBiBs`                                       12 `QdBiC`                   $-$`<!-- -->`{=html}117
  `QdBiCs`                                       16 `QdBiD`                   $-$`<!-- -->`{=html}218
  `QdBiDs`                                       21 `QdBiE`                   $-$`<!-- -->`{=html}193
  `QdBiEs`                                       21 `QdBiF`                   $-$`<!-- -->`{=html}174
  `QdBiFs`                                       32 `QdBiG`                   $-$`<!-- -->`{=html}181
  `QdBiGs`                                       19 `QdBiH`                   $-$`<!-- -->`{=html}204
  `QdBiHs`                                       11 `QdBiI`                   $-$`<!-- -->`{=html}207
  `QdBiIs`                                       11 `QdBiJ`                   $-$`<!-- -->`{=html}206
  `QdBiJs`                                        9 `QdBiK`                   $-$`<!-- -->`{=html}127
  `QdBiKs`                                       10 `QdBiL`                    $-$`<!-- -->`{=html}80
  `QdBiLs`                                        9 `QdBiM`                   $-$`<!-- -->`{=html}128
  `QdBiMs`                                       14 `QdBiN`                   $-$`<!-- -->`{=html}168
  `QdBiNs`                                       15 `QdBiO`                   $-$`<!-- -->`{=html}138
  `QdBiOs`                                       17 `QdBiP`                   $-$`<!-- -->`{=html}102
  `QdBiPs`                                       18 `QdBiQ`                    $-$`<!-- -->`{=html}92
  `QdBiQs`                                       17 `QdBiR`                    $-$`<!-- -->`{=html}92
  `QdBiRs`                                       13 `QdBiS`                   $-$`<!-- -->`{=html}115
  `QdBiSs`                                        9 `QdBiT`                   $-$`<!-- -->`{=html}149
  `QdBiTs`                                        9 `QdBiU`                    $-$`<!-- -->`{=html}89
  `QdBiUs`                                        5 `QdBiV`                    $-$`<!-- -->`{=html}44
  `QdBiVs`                                        2 `QdBiW`                   $-$`<!-- -->`{=html}209
  `QdBiWs`                                        1 `QdBiX`                   $-$`<!-- -->`{=html}415
  `QdBiXs`                                        1 `QdBiY`                   $-$`<!-- -->`{=html}357
  `QdBiYs`                                        1 `QdBiZ`                   $-$`<!-- -->`{=html}290
  `QdBiZs`                                        2 `QdSbC`                   $-$`<!-- -->`{=html}131
  `QdSbCs`                                        8 `QdSbD`                   $-$`<!-- -->`{=html}176
  `QdSbDs`                                        2 `QdSbE`                   $-$`<!-- -->`{=html}242
  `QdSbEs`                                        3 `QdSbF`                   $-$`<!-- -->`{=html}397
  `QdSbFs`                                        4 `QdSbG`                   $-$`<!-- -->`{=html}367
  `QdSbGs`                                        5 `QdSbH`                   $-$`<!-- -->`{=html}344
  `QdSbHs`                                       10 `QdSbI`                   $-$`<!-- -->`{=html}252
  `QdSbIs`                                       37 `QdSnC`                                       289
  `QdSnCs`                                        4 `QdSnD`                                       389
  `QdSnDs`                                        3 `QdSnE`                                       488
  `QdSnEs`                                        9 `QdSnF`                                       247
  `QdSnFs`                                       19 `QdSnG`                                       192
  `QdSnGs`                                       25 `QdTeC`                                       107
  `QdTeCs`                                        5 `QdTeD`                                       129
  `QdTeDs`                                        3 `QdTeE`                                       164
  `QdTeEs`                                        4 `QdTeF`                                       347
  `QdTeFs`                                        4 `QdTeG`                                       392
  `QdTeGs`                                        4 `QdTeH`                                       358
  `QdTeHs`                                        5 `QdTeI`                                       321
  `QdTeIs`                                       21 `RBiA`                                        173
  `RBiAs`                                         6 `RBiB`                                        179
  `RBiBs`                                        12 `RBiC`                                        136
  `RBiCs`                                         8 `RBiD`                                         94
  `RBiDs`                                        18 `RBiE`                                        108
  `RBiEs`                                        24 `RBiF`                     $-$`<!-- -->`{=html}12
  `RBiFs`                                        35 `RBiG`                     $-$`<!-- -->`{=html}61
  `RBiGs`                                        13 `RBiH`                     $-$`<!-- -->`{=html}95
  `RBiHs`                                        31 `RBiI`                     $-$`<!-- -->`{=html}93
  `RBiIs`                                        18 `RBiJ`                     $-$`<!-- -->`{=html}79
  `RBiJs`                                         7 `RBiK`                      $-$`<!-- -->`{=html}9
  `RBiKs`                                         6 `RBiL`                                         31
  `RBiLs`                                         6 `RBiM`                     $-$`<!-- -->`{=html}63
  `RBiMs`                                        12 `RBiN`                    $-$`<!-- -->`{=html}127
  `RBiNs`                                        13 `RBiO`                     $-$`<!-- -->`{=html}65
  `RBiOs`                                        18 `RBiP`                     $-$`<!-- -->`{=html}30
  `RBiPs`                                        20 `RBiQ`                     $-$`<!-- -->`{=html}49
  `RBiQs`                                        19 `RBiR`                     $-$`<!-- -->`{=html}77
  `RBiRs`                                        18 `RBiS`                     $-$`<!-- -->`{=html}98
  `RBiSs`                                        16 `RBiT`                    $-$`<!-- -->`{=html}118
  `RBiTs`                                        14 `RBiU`                    $-$`<!-- -->`{=html}123
  `RBiUs`                                         7 `RBiV`                    $-$`<!-- -->`{=html}245
  `RBiVs`                                         8 `RBiW`                                        822
  `RBiWs`                                         4 `RBiX`                     $-$`<!-- -->`{=html}21
  `RBiXs`                                         2 `RBiY`                   $-$`<!-- -->`{=html}1030
  `RBiYs`                                         2 `RBiZ`                                        156
  `RBiZs`                                         1 `RNoise`                 $-$`<!-- -->`{=html}0.02
  `RSbC`                    $-$`<!-- -->`{=html}124 `RSbCs`                                         3
  `RSbD`                    $-$`<!-- -->`{=html}187 `RSbDs`                                        14
  `RSbE`                                       1071 `RSbEs`                                         8
  `RSbF`                    $-$`<!-- -->`{=html}531 `RSbFs`                                         4
  `RSbG`                   $-$`<!-- -->`{=html}1667 `RSbGs`                                         4
  `RSbH`                                         59 `RSbHs`                                         7
  `RSbI`                                        143 `RSbIs`                                        34
  `RSnC`                     $-$`<!-- -->`{=html}94 `RSnCs`                                        12
  `RSnD`                     $-$`<!-- -->`{=html}72 `RSnDs`                                         6
  `RSnE`                                       1276 `RSnEs`                                         3
  `RSnF`                    $-$`<!-- -->`{=html}443 `RSnFs`                                         3
  `RSnG`                   $-$`<!-- -->`{=html}1790 `RSnGs`                                         4
  `RSnH`                                          5 `RSnHs`                                        15
  `RSnI`                                         22 `RSnIs`                                        30
  `RSnJ`                                         26 `RSnJs`                                        15
  `RTeC`                    $-$`<!-- -->`{=html}129 `RTeCs`                                         4
  `RTeD`                    $-$`<!-- -->`{=html}132 `RTeDs`                                         1
  `RTeE`                                       1087 `RTeEs`                                         5
  `RTeF`                    $-$`<!-- -->`{=html}177 `RTeFs`                                         3
  `RTeG`                   $-$`<!-- -->`{=html}1294 `RTeGs`                                         4
  `RTeH`                                          6 `RTeHs`                                         4
  `RTeI`                                         33 `RTeIs`                                         5
  `RTeJ`                                         70 `RTeJs`                                         8
  `RhoAll`                 $-$`<!-- -->`{=html}0.32 `RhoAmax`                $-$`<!-- -->`{=html}0.22
  `RhoAmin`                $-$`<!-- -->`{=html}0.38 `RhoBSK`                 $-$`<!-- -->`{=html}0.44
  `RhoEven`                $-$`<!-- -->`{=html}0.30 `RhoFRDM`                                   +0.02
  `RhoHFB`                 $-$`<!-- -->`{=html}0.36 `RhoHi`                  $-$`<!-- -->`{=html}0.26
  `RhoLo`                  $-$`<!-- -->`{=html}0.39 `RhoNoTrans`             $-$`<!-- -->`{=html}0.26
  `RhoOdd`                 $-$`<!-- -->`{=html}0.34 `RhoSq`                                        10
  `RhoTrans`               $-$`<!-- -->`{=html}0.65 `RhoWS`                                     +0.44
  `RmsBSKa`                                     633 `RmsBSKb`                                     632
  `RmsFRDMa`                                    606 `RmsFRDMb`                                    614
  `RmsHFBa`                                     518 `RmsHFBb`                                     533
  `RmsWSa`                                      295 `RmsWSb`                                      309
  `RoundMax`                                    9.9 `RoundN`                                    31159
  `RoundRms`                                   1.12 `RoundZmax`                                  0.18
  `SbAExtrap`                              measured `SbBExtrap`                          extrapolated
  `SbLastMeas`                                   86 `SbMEsa`                                        6
  `SbMEsb`                                       67 `SbRecov`                                    +115
  `SbRecovS`                                     38 `SlopeHi`                $-$`<!-- -->`{=html}0.26
  `SlopeLo`                $-$`<!-- -->`{=html}0.37 `SlopeTS`                $-$`<!-- -->`{=html}0.32
  `SynthSd`                                    0.09 `TbCa`                    $-$`<!-- -->`{=html}148
  `TbCb`                    $-$`<!-- -->`{=html}348 `TbCc`                     $-$`<!-- -->`{=html}63
  `TbCma`                                  measured `TbCmb`                                  measured
  `TbCmc`                                  measured `TbCsa`                                        40
  `TbCsb`                                       3.4 `TbCsc`                                       3.3
  `TbDa`                                        349 `TbDb`                                        149
  `TbDc`                                        434 `TbDma`                                  measured
  `TbDmb`                                  measured `TbDmc`                                  measured
  `TbDsa`                                        40 `TbDsb`                                       2.9
  `TbDsc`                                       2.9 `TbGa`                                        327
  `TbGb`                                        562 `TbGc`                                        206
  `TbGma`                              extrapolated `TbGmb`                                  measured
  `TbGmc`                                  measured `TbGsa`                                        94
  `TbGsb`                                       3.5 `TbGsc`                                       3.4
  `TbMEa`               $-$`<!-- -->`{=html}65680.0 `TbMEb`               $-$`<!-- -->`{=html}65879.5
  `TbMEc`               $-$`<!-- -->`{=html}65595.4 `TbMEsa`                                     40.0
  `TbMEsb`                                      2.0 `TbMEsc`                                      1.9
  `TbRa`                    $-$`<!-- -->`{=html}312 `TbRb`                    $-$`<!-- -->`{=html}511
  `TbRc`                    $-$`<!-- -->`{=html}227 `TbRma`                                  measured
  `TbRmb`                                  measured `TbRmc`                                  measured
  `TbRsa`                                        40 `TbRsb`                                       3.1
  `TbRsc`                                       3.0 `TbShift`                                    +284
  `TbShiftOld`              $-$`<!-- -->`{=html}200 `TbShiftSig`                                  142
  `WrongBSK`                                      1 `WrongFRDM`                                     4
  `WrongHFB`                                      2 `WrongWS`                                       1

# Software manual

::: {#what-the-toolkit-does}
### 1. What the toolkit does {#what-the-toolkit-does .unnumbered}
:::

The toolkit computes linear mass filters (exact finite-difference
kernels on mass excesses) over the whole chart of nuclides, compares
them with mass models and between mass-evaluation editions, and produces
every number, table and figure of the paper, in English and in Chinese.

::: longtable
@ \>

p(- 6) \* \>

p(- 6) \* \>

p(- 6) \* \>

p(- 6) \* @

Filter

&

Code name

&

Masses

&

Measures

\
Δ⁽³⁾ & `D3` & 3 & odd--even indicator (pairing + mean field)\
R & `R` & 4 & curvature residual of S₂ₙ (central third difference)\
R\^OES & `Roes` & 4 & Δ⁽³⁾(N) − Δ⁽³⁾(N−2)\
K & `K` & 5 & shell curvature, free of odd--even staggering; K =
½\[δ₂ₙ(N) − δ₂ₙ(N−1)\]\
Ā & `Abar` & 5 & odd--even gradient, free of curvature\
G_OES & `G` & 8 & curvature of Δ⁽³⁾\
C_Δ & `CD` & 9 & odd-nucleon quenching; = −¼(−1)\^N δ²_N δ²_Z ME\
C & `C` & 12 & odd-nucleon contrast of the gradient; C = C_Δ(N) −
C_Δ(N−2)\
:::

Every filter exists for neutrons (`axis="n"`, along isotopic chains) and
protons (`axis="p"`, along isotonic chains).

::: {#quick-start}
### 2. Quick start {#quick-start .unnumbered}
:::

``` {breaklines="" breakanywhere="" fontsize="\\small"}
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

Everything takes about 15 minutes on two cores. Outputs go to
`results*/`, `figures_v3*/`, `paper_v3/` and `deliver_v3/<lang>/`. Run
every Python script with `python3 -I` (isolated mode), from the toolkit
root.

::: {#data}
### 3. Data {#data .unnumbered}
:::

::: longtable
@ \>

p(- 4) \* \>

p(- 4) \* \>

p(- 4) \* @

File

&

Content

&

Source

\
`data/ame2026/mass_1.mas26` & AME2026 masses, unrounded (primary) &
AMDC, supplied by the author\
`data/ame2026/nubase_1.mas26` & NUBASE2026 (rounded; used for the
rounding test) & idem\
`data/raw/2020_nubase_4.mas20.txt` & NUBASE2020, i.e. AME2020 ground
states (rounded) & nucleardatapy 1.0.2\
`data/raw/2016_nubase2016.txt` & NUBASE2016, i.e. AME2016 ground states
(rounded) & nucleardatapy 1.0.2\
`data/raw/2014-WS4-RIPL4.dat` & WS4 (without RBF correction) & RIPL-4,
github.com/IAEA-NDS/RIPL-4, commit 9fab0be\
`data/raw/2013-HFB27-RIPL4.dat` & HFB-27 & RIPL-4\
`data/raw/2012-FRDM-RIPL4.dat` & FRDM-2012 & RIPL-4\
`data/raw/2025-BSkG4.txt` & BSkG4 & nucleardatapy 1.0.2\
:::

SHA-256 hashes are in `data/README.md` and in the fact-check report. The
model set is defined in one place, `oes.data.THEORY_FILES`; to use
another table, add it to `data/raw/` and to that dictionary (the reader
recognises RIPL-4 fixed-width files, nucleardatapy `Z N Mexp Mth ...`
files and plain `Z N M` files from their header). **Use the newest table
of each model family**: the v3 set is WS4, HFB-27, FRDM-2012 and BSkG4.
HFB-30--32 and BSkG5 are newer but were not obtainable offline; add them
here when available and re-run everything.

::: {#a-new-mass-evaluation}
### 3.1 A new mass evaluation {#a-new-mass-evaluation .unnumbered}
:::

`oes.data.read_any(path)` recognises AME `mass_1` files (unrounded;
preferred) and NUBASE files. For a new edition, run
`run_analysis.py --mass <file> --edition <name> --out <dir>`, then
`compare_editions.py` against the previous edition. Nothing else needs
to change.

::: {#the-package-oes}
### 4. The package `oes` {#the-package-oes .unnumbered}
:::

::: {#oesdata.py}
### 4.1 `oes/data.py` {#oesdata.py .unnumbered}
:::

-   `read_ame_mass1(path)`, `read_nubase(path)`, `read_any(path)` →
    `{(Z, N): Entry(me, sigma, extrapolated)}` (mass excess and
    uncertainty in keV; `extrapolated` is True for `#` values).

-   `read_theory(path)` → same dictionary for a model table (sigma = 0).

-   `THEORY_FILES`, `MAGIC`, `ME_NEUTRON`, `ME_HYDROGEN`.

::: {#oesfilters.py}
### 4.2 `oes/filters.py` {#oesfilters.py .unnumbered}
:::

-   Kernel functions
    `k_D3, k_R, k_Roes, k_K, k_Abar, k_G, k_CD, k_C (Z, N, axis)` return
    `{(dZ, dN): weight}` on mass excesses; `FILTERS` maps the code names
    to them.

-   `evaluate(table, Z, N, kernel, cov=None)` →
    `(value, sigma, measured)`; `sigma` is the exact propagation √(Σ
    w²σ²) (or wᵀCw with a covariance matrix `cov`); `measured` is False
    if any mass is extrapolated or missing.

-   `kernel_norm2(kernel)` (Σw²), `frequency_response(kernel, k)`.

To add a filter: write `k_new(Z, N, axis)` returning its weights, add it
to `FILTERS`, and add a test in `tests/test_identities.py`.
`run_analysis.py` then evaluates it everywhere.

::: {#oesstats.py}
### 4.3 `oes/stats.py` {#oesstats.py .unnumbered}
:::

`chain_bootstrap(values, groups, stat, n_boot, seed)` resamples whole
chains (blocks) with replacement and returns the statistic's
distribution; `explained_variance(exp, model)`; `rms(x)`.

::: {#oesplotstyle.py-and-oeslayoutcheck.py}
### 4.4 `oes/plotstyle.py` and `oes/layoutcheck.py` {#oesplotstyle.py-and-oeslayoutcheck.py .unnumbered}
:::

-   `use_style()`, `panel_label(ax, "(a)")`, `OKABE` colours,
    `MODEL_COLORS`, `chart_map(...)` (nuclide-chart maps).

-   `nuclide_label(Z, N, filt, axis)` → e.g. `$^{66}$Fe $\bar A_n$`.

-   `place_labels(ax, ``[``(x, y, text), ...``]``)`: collision-aware
    labels. Candidate positions on rings around each point are scored by
    the data markers and lines under the text, crossing of reference
    lines, leaving the axes, and overlap with the legend or other
    labels; up to \~2·10⁵ combinations are searched jointly. Call after
    `tight_layout`.

-   `save(fig, stem)` writes `stem.pdf` and a 300-dpi `stem.png` and
    first runs `layoutcheck.audit(fig)`, which reports text--text
    overlaps (true rotated boxes), text over data, legends over data and
    fonts below 6 pt into `layout_report.json` next to the figure. A
    clean figure has an empty list. Exempt an artist with
    `artist.set_gid("layout-ok")`.

::: {#analysis-scripts-and-their-outputs}
### 5. Analysis scripts and their outputs {#analysis-scripts-and-their-outputs .unnumbered}
:::

::: longtable
@ \>

p(- 4) \* \>

p(- 4) \* \>

p(- 4) \* @

Script

&

Arguments

&

Writes

\
`run_analysis.py` & `--mass --theory-dir --out --edition` &
`filters_long.csv` (every filter value, σ, measured flag, model values),
`results.json`, `numbers.tex`, `post_closure.csv`, `model_rms.csv`,
`anomalies_G.csv`, `chains.csv`, pairing-law fits with 95% bootstrap
bands\
`diag_KA.py` & `--results --raw --mass` & `diag_KA.json`: K--Ā tests
(parity, A bins, transitional regions, chains, chain-shift null,
synthetic control, models), Theil--Sen fit with 95% band, binned
medians, noise-induced correlation\
`factcheck.py` & `--results --raw ``[``--mass``]` & `factcheck.json`,
`factcheck_log.txt`: 97 checks, ways A/B/C\
`compare_editions.py` &
`--old --old-label --new --new-label --theory-dir --out` &
`mass_diff.csv`, `filter_diff.csv`, `screen.csv`, `summary.json`,
`headline.json`\
`make_v3_macros.py` & `--root --out --json` & `numbers_v3.tex` (LaTeX
macros) and `v3_facts.json`\
`make_tables.py`, `make_tables_v3.py` & `--lang enzh` & LaTeX tables
with identical numbers in both languages\
`make_factcheck_report.py` & `--lang --aux --out` & fact-check report
(Markdown)\
`run_all_v3.sh` & -- & runs the analysis chain for AME2026 and AME2020
in parallel\
`build_v3.sh LANG`, `build_reports_v3.sh LANG` & `en` or `zh` & paper
and report in PDF, TeX, DOCX, HTML, MD\
:::

Definitions used by `compare_editions.py`: a mass is *revised* if it
moved by \> 3σ_old and ≥ 0.5 keV; a filter value carries *new
information* if it is clean in the new edition and not in the old one;
its *old systematics* is the old-edition value built from extrapolated
masses; z_sys = (new − old)/√(σ_new² + σ_old²); a *candidate* has z_sys
\> 2 and is missed by all four models in the same direction with minz_m
\> 1.

::: {#figures}
### 6. Figures {#figures .unnumbered}
:::

``` {breaklines="" breakanywhere="" fontsize="\\small"}
python3 -I scripts/make_figures.py --results results_ame2026 --out figures_v3    --lang en \
        --compare results/compare_2020_2026,results/compare_2016_2020 [--only fig9]
python3 -I scripts/make_figures.py --results results_ame2026 --out figures_v3_zh --lang zh \
        --compare results/compare_2020_2026,results/compare_2016_2020
```

All visible strings pass through `figure_text.T(s, lang)`; the Chinese
dictionary is `figure_text.ZH`. Chinese figures use Noto Sans CJK SC
with DejaVu Sans fallback, and true minus signs.

::: longtable
@ \>

p(- 6) \* \>

p(- 6) \* \>

p(- 6) \* \>

p(- 6) \* @

File

&

Paper (v3)

&

Content

&

Data

\
`fig1_kernels` & Fig. 1 & kernels (a) and frequency responses (b) &
closed form\
`fig2_maps_neutron`, `fig3_maps_proton` & Figs. 2, 3 & chart maps of
R\^OES, K, Ā, C & `filters_long.csv`\
`fig6_pairing_law` & Fig. 4 & Δ⁽³⁾ vs A with fitted laws and 95%
bootstrap bands & `filters_long.csv`, `results.json`\
`fig4_post_closure` & Fig. 5 & post-closure means, parity split, models
& `results.json`\
`fig5_models` & Fig. 6 & explained variance; residual rms vs A &
`results.json`\
`fig9_K_vs_Abar` & Fig. 7 & K--Ā: hexbin, Theil--Sen fit + 95% band,
binned medians; null tests; subsets and models & `diag_KA.json`\
`fig10_odd_nucleon_quenching` & Fig. 8 & C_Δ vs distance past closure &
`results.json`\
`fig8_chains` & Fig. 9 & Δ⁽³⁾, R\^OES, C above ¹³²Sn and ²⁰⁸Pb;
off-scale values as edge triangles & `chains.csv`\
`fig7_consensus` & Fig. 10 & windows missed by all four models &
`anomalies_G.csv`\
`fig11_editions_2020_2026`, `fig11_editions_2016_2020` & Figs. 11, 12 &
edition comparison & `compare_*`\
:::

Recipes:

-   *Change a colour or a font size*: `oes/plotstyle.py` (`OKABE`,
    `MODEL_COLORS`, `use_style`). Keep fonts ≥ 6 pt; the audit flags
    smaller text.

-   *Move a legend*: change `loc`/`bbox_to_anchor` in the figure's
    function; re-render and read `layout_report.json`.

-   *Label points*: use `P.place_labels` instead of fixed offsets.

-   *Add a fit*: compute the fit and its chain-bootstrap band in the
    analysis script (see `diag_KA.py`, `run_analysis.py` pairing law)
    and draw the band with `fill_between`; never draw a fitted line
    without its band.

-   *Translate a new label*: add the English string and its Chinese form
    to `figure_text.ZH`.

::: {#statistics-conventions}
### 7. Statistics conventions {#statistics-conventions .unnumbered}
:::

Confidence intervals come from chain (block) bootstrap: 4000 replicas
for means, 1000 for explained variances, 400 for the Theil--Sen line and
rank correlations, 200 for the pairing-law refits. Correlations are
Spearman and slopes Theil--Sen. Explained variance = 1 − ⟨(exp −
model)²⟩/⟨exp²⟩. Model uncertainty in consensus tests = the model's
chart-wide rms residual of the filter.

::: {#tests-and-checks}
### 8. Tests and checks {#tests-and-checks .unnumbered}
:::

-   `tests/test_identities.py`: 15 identities on synthetic and random
    mass surfaces (kernel definitions, R\^OES = Δ⁽³⁾(N) − Δ⁽³⁾(N−2),
    K--Ā orthogonality, kernel norms, K = δ₂ₙ identity, Δ⁽⁵⁾, C_Δ mixed
    fourth difference and its n/p symmetry, reader tests).

-   `factcheck.py`: ways A (independent parser and definitions), B
    (independent recomputation), C (external facts and robustness).
    Statuses PASS, FAIL, NOT ROBUST.

-   `layout_report.json` in each figure folder: must be empty for every
    figure.

::: {#troubleshooting}
### 9. Troubleshooting {#troubleshooting .unnumbered}
:::

::: longtable
@ \>

p(- 2) \* \>

p(- 2) \* @

Symptom

&

Cause and fix

\
Chinese characters as boxes in figures & install `fonts-noto-cjk`; CJK
font must come first in `font.family`\
pandoc garbles Chinese & run with `LC_ALL=C.UTF-8` (the build scripts
do)\
`Double subscript` in a table & use `make_tables_v3.fsym(filt, axis)`
for symbols with subscripts\
a check FAILs after new data & read `factcheck_log.txt`; a failed claim
check means the paper's sentence must change with the data\
model column read wrongly & check the table header; `read_theory`
selects the format from it\
:::

::: {#provenance-and-versions}
### 10. Provenance and versions {#provenance-and-versions .unnumbered}
:::

Version 3 (17 December 2026): AME2026 primary; newest model tables;
edition comparison; fit bands; layout audit; bilingual packages with
identical content. See `CHANGELOG.md` for all changes and
`deliver_v3/<lang>/factcheck/` for the verification of every statement.

# References {#references .unnumbered}

1.  D. Lunney, J. M. Pearson, and C. Thibault, [Rev. Mod. Phys. **75**,
    1021](https://doi.org/10.1103/RevModPhys.75.1021) (2003).

2.  K. Blaum, [Phys. Rep. **425**,
    1](https://doi.org/10.1016/j.physrep.2005.10.011) (2006).

3.  J. Dilling, K. Blaum, M. Brodeur, and S. Eliseev,
    [Annu. Rev. Nucl. Part. Sci. **68**,
    45](https://doi.org/10.1146/annurev-nucl-102711-094939) (2018).

4.  Z. Ge *et al.*, [arXiv:2611.21588](https://arxiv.org/abs/2611.21588)
    \[nucl-ex\] (2026).

5.  W. J. Huang *et al.*, [Chin. Phys. C **45**,
    030002](https://doi.org/10.1088/1674-1137/abddb0) (2021).

6.  M. Wang *et al.*, [Chin. Phys. C **45**,
    030003](https://doi.org/10.1088/1674-1137/abddaf) (2021).

7.  F. G. Kondev *et al.*, [Chin. Phys. C **45**,
    030001](https://doi.org/10.1088/1674-1137/abddae) (2021).

8.  W. J. Huang *et al.*, [Chin. Phys. C **50**,
    120002](https://doi.org/10.1088/1674-1137/aebcec) (2026).

9.  W. J. Huang *et al.*, [Chin. Phys. C **50**,
    120003](https://doi.org/10.1088/1674-1137/aebceb) (2026).

10. F. G. Kondev *et al.*, [Chin. Phys. C **50**,
    120001](https://doi.org/10.1088/1674-1137/aebced) (2026).

11. O. Sorlin and M.-G. Porquet, [Prog. Part. Nucl. Phys. **61**,
    602](https://doi.org/10.1016/j.ppnp.2008.05.001) (2008).

12. T. Otsuka *et al.*, [Rev. Mod. Phys. **92**,
    015002](https://doi.org/10.1103/RevModPhys.92.015002) (2020).

13. F. Wienholtz *et al.*, [Nature **498**,
    346](https://doi.org/10.1038/nature12226) (2013).

14. J. Hakala *et al.*, [Phys. Rev. Lett. **101**,
    052502](https://doi.org/10.1103/PhysRevLett.101.052502) (2008).

15. D. Atanasov *et al.*, [Phys. Rev. Lett. **115**,
    232501](https://doi.org/10.1103/PhysRevLett.115.232501) (2015).

16. R. Knöbel *et al.*, [Phys. Lett. B **754**,
    288](https://doi.org/10.1016/j.physletb.2016.01.039) (2016).

17. V. Manea *et al.*, [Phys. Rev. Lett. **124**,
    092502](https://doi.org/10.1103/PhysRevLett.124.092502) (2020).

18. D. Freire-Fernández *et al.*,
    [arXiv:2607.10894](https://arxiv.org/abs/2607.10894) \[nucl-ex\]
    (2026).

19. A. S. Jensen, P. G. Hansen, and B. Jonson, [Nucl. Phys. A **431**,
    393](https://doi.org/10.1016/0375-9474(84)90116-7) (1984).

20. M. Bender, K. Rutz, P.-G. Reinhard, and J. A. Maruhn,
    [Eur. Phys. J. A **8**,
    59](https://doi.org/10.1007/s10050-000-4504-z) (2000).

21. W. Satuła, J. Dobaczewski, and W. Nazarewicz,
    [Phys. Rev. Lett. **81**,
    3599](https://doi.org/10.1103/PhysRevLett.81.3599) (1998).

22. J. Dobaczewski *et al.*, [Phys. Rev. C **63**,
    024308](https://doi.org/10.1103/PhysRevC.63.024308) (2001).

23. T. Duguet, P. Bonche, P.-H. Heenen, and J. Meyer,
    [Phys. Rev. C **65**,
    014311](https://doi.org/10.1103/PhysRevC.65.014311) (2002).

24. S. A. Changizi, C. Qi, and R. Wyss, [Nucl. Phys. A **940**,
    210](https://doi.org/10.1016/j.nuclphysa.2015.04.010) (2015).

25. Yu. A. Litvinov *et al.*, [Phys. Rev. Lett. **95**,
    042501](https://doi.org/10.1103/PhysRevLett.95.042501) (2005).

26. G. F. Bertsch *et al.*, [Phys. Rev. C **79**,
    034306](https://doi.org/10.1103/PhysRevC.79.034306) (2009).

27. D. Hove, A. S. Jensen, and K. Riisager, [Phys. Rev. C **88**,
    064329](https://doi.org/10.1103/PhysRevC.88.064329) (2013).

28. J. Hakala *et al.*, [Phys. Rev. Lett. **109**,
    032501](https://doi.org/10.1103/PhysRevLett.109.032501) (2012).

29. L. Coraggio, A. Covello, A. Gargano, and N. Itaco,
    [Phys. Rev. C **88**,
    041304](https://doi.org/10.1103/PhysRevC.88.041304) (2013).

30. M. Vilen *et al.*, [Phys. Rev. Lett. **120**,
    262701](https://doi.org/10.1103/PhysRevLett.120.262701) (2018).

31. J.-Y. Zhang, R. F. Casten, and D. S. Brenner,
    [Phys. Lett. B **227**,
    1](https://doi.org/10.1016/0370-2693(89)91273-2) (1989).

32. R. B. Cakirli, D. S. Brenner, R. F. Casten, and E. A. Millman,
    [Phys. Rev. Lett. **94**,
    092501](https://doi.org/10.1103/PhysRevLett.94.092501) (2005).

33. D. S. Brenner, R. B. Cakirli, and R. F. Casten,
    [Phys. Rev. C **73**,
    034315](https://doi.org/10.1103/PhysRevC.73.034315) (2006).

34. M. Stoitsov *et al.*, [Phys. Rev. Lett. **98**,
    132502](https://doi.org/10.1103/PhysRevLett.98.132502) (2007).

35. P. Van Isacker, D. D. Warner, and D. S. Brenner,
    [Phys. Rev. Lett. **74**,
    4607](https://doi.org/10.1103/PhysRevLett.74.4607) (1995).

36. W. Satuła *et al.*, [Phys. Lett. B **407**,
    103](https://doi.org/10.1016/S0370-2693(97)00711-9) (1997).

37. C. Qi, [Phys. Lett. B **717**,
    436](https://doi.org/10.1016/j.physletb.2012.10.011) (2012).

38. Y. P. Wang *et al.*, [Phys. Rev. Lett. **132**,
    232501](https://doi.org/10.1103/PhysRevLett.132.232501) (2024).

39. I. Mardor *et al.*, [Phys. Rev. C **103**,
    034319](https://doi.org/10.1103/PhysRevC.103.034319) (2021).

40. C. L. Brown *et al.*,
    [arXiv:2603.08908](https://arxiv.org/abs/2603.08908) \[nucl-ex\]
    (2026).

41. G. T. Garvey and I. Kelson, [Phys. Rev. Lett. **16**,
    197](https://doi.org/10.1103/PhysRevLett.16.197) (1966).

42. G. T. Garvey *et al.*, [Rev. Mod. Phys. **41**,
    S1](https://doi.org/10.1103/RevModPhys.41.S1) (1969).

43. J. Barea, A. Frank, J. G. Hirsch, and P. Van Isacker,
    [Phys. Rev. Lett. **94**,
    102501](https://doi.org/10.1103/PhysRevLett.94.102501) (2005).

44. N. Wang, M. Liu, X. Wu, and J. Meng, [Phys. Lett. B **734**,
    215](https://doi.org/10.1016/j.physletb.2014.05.049) (2014).

45. S. Goriely, N. Chamel, and J. M. Pearson, [Phys. Rev. C **88**,
    061302](https://doi.org/10.1103/PhysRevC.88.061302) (2013).

46. P. Möller, A. J. Sierk, T. Ichikawa, and H. Sagawa, [At. Data
    Nucl. Data Tables **109--110**,
    1](https://doi.org/10.1016/j.adt.2015.10.002) (2016).

47. G. Grams *et al.*, [Eur. Phys. J. A **61**,
    35](https://doi.org/10.1140/epja/s10050-025-01503-x) (2025).

48. G. Grams *et al.*,
    [arXiv:2601.05968](https://arxiv.org/abs/2601.05968) \[nucl-th\]
    (2026).

49. A. Sobiczewski, Yu. A. Litvinov, and M. Palczewski, [At. Data
    Nucl. Data Tables **119**,
    1](https://doi.org/10.1016/j.adt.2017.05.001) (2018).

50. X.-Y. Qu *et al.*, [Nucl. Sci. Tech. **36**,
    231](https://doi.org/10.1007/s41365-025-01821-1) (2025).

51. L. Neufcourt, Y. Cao, W. Nazarewicz, and F. Viens,
    [Phys. Rev. C **98**,
    034318](https://doi.org/10.1103/PhysRevC.98.034318) (2018).

52. L. Neufcourt *et al.*, [Phys. Rev. Lett. **122**,
    062502](https://doi.org/10.1103/PhysRevLett.122.062502) (2019).

53. L. Neufcourt *et al.*, [Phys. Rev. C **101**,
    044307](https://doi.org/10.1103/PhysRevC.101.044307) (2020).

54. Z. M. Niu *et al.*, [Phys. Rev. C **94**,
    054315](https://doi.org/10.1103/PhysRevC.94.054315) (2016).

55. Z. M. Niu and H. Z. Liang, [Phys. Lett. B **778**,
    48](https://doi.org/10.1016/j.physletb.2018.01.002) (2018).

56. A. E. Lovell, A. T. Mohan, T. M. Sprouse, and M. R. Mumpower,
    [Phys. Rev. C **106**,
    014305](https://doi.org/10.1103/PhysRevC.106.014305) (2022).

57. M. R. Mumpower, T. M. Sprouse, A. E. Lovell, and A. T. Mohan,
    [Phys. Rev. C **106**,
    L021301](https://doi.org/10.1103/PhysRevC.106.L021301) (2022).

58. X.-H. Wu and P. Zhao, [Sci. China Phys. Mech. Astron. **67**,
    272011](https://doi.org/10.1007/s11433-023-2342-4) (2024).

59. R. Orford *et al.*, [Phys. Rev. C **102**,
    011303](https://doi.org/10.1103/PhysRevC.102.011303) (2020).

60. L. Canete *et al.*, [Phys. Lett. B **853**,
    138663](https://doi.org/10.1016/j.physletb.2024.138663) (2024).

61. M. Hukkanen *et al.*, [Phys. Rev. C **107**,
    014306](https://doi.org/10.1103/PhysRevC.107.014306) (2023).

62. V. Manea, Ph.D. thesis, CSNSM Orsay, 2014,
    <https://tel.archives-ouvertes.fr/tel-01093204>.

63. A. Jaries, Ph.D. thesis, University of Jyväskylä, 2025,
    <https://urn.fi/URN:ISBN:978-952-86-0671-0>.

64. Z. Ge, *CoN_PT chart of nuclides*,
    <https://users.jyu.fi/~zgexy/CoN_PT/>, accessed December 2026.

65. G. Audi *et al.*, [Chin. Phys. C **41**,
    030001](https://doi.org/10.1088/1674-1137/41/3/030001) (2017).

66. *Reference Input Parameter Library RIPL-4, nuclear mass tables
    provided by S. Goriely*, <https://github.com/IAEA-NDS/RIPL-4>
    (2024).

67. B. Efron and R. J. Tibshirani, *An Introduction to the Bootstrap*
    (Chapman & Hall, 1993).

68. P. K. Sen, [J. Am. Stat. Assoc. **63**,
    1379](https://doi.org/10.1080/01621459.1968.10480934) (1968).

69. O. Beliuskina *et al.*, [Phys. Rev. C **110**,
    034325](https://doi.org/10.1103/PhysRevC.110.034325) (2024).
