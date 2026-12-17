---
abstract: |
  The parity-adjusted curvature residual of two-neutron separation
  energies,
  $R_n^{\mathrm{OES}}(N)=(-1)^N\{S_{2n}(N)-[S_{2n}(N-1)+S_{2n}(N+1)]/2\}$,
  is exactly $\Delta^{(3)}(N)-\Delta^{(3)}(N-2)$, the two-step gradient
  of the three-point odd--even indicator; its mass kernel is the
  central-difference stencil of $d^3\mathrm{ME}/dN^3$ centred at $N-1$.
  From exact identities we build linear filters with closed-form
  kernels, frequency responses and uncertainties: an odd--even-free
  shell-curvature filter $K$, a curvature-free odd--even gradient
  $\bar{A}$, the curvature of $\Delta^{(3)}$ ($G_{\mathrm{OES}}$), and
  the odd-nucleon quenching $C_\Delta$ with its gradient $C$. We show
  that $C_\Delta$ is $-\tfrac14(-1)^N$ times the unit-step mixed fourth
  difference of the mass surface, so that its neutron and proton forms
  coincide for odd--odd and even--even nuclei. Applied to the
  3723 ground states of AME2026 (2151 neutron and 1945 proton values
  from measured masses only) and to the newest available tables of four
  model families (WS4, HFB-27, FRDM-2012, BSkG4), the filters show: (i)
  a rise of $\Delta^{(3)}$ beyond six of seven major closures that is
  significant at 95% and independent of the averaging window, whereas
  after $N=126$ the sign depends on the window; (ii) a hierarchy in
  which every model reproduces shell curvature best and the odd-nucleon
  contrast worst, three of four doing worse than predicting zero for
  $C$; (iii) a weak but robust anticorrelation of $K$ and $\bar{A}$ away
  from closures (Spearman $-$`<!-- -->`{=html}0.32, 95% interval
  $-$`<!-- -->`{=html}0.39 to $-$`<!-- -->`{=html}0.26; mass noise
  contributes $-$`<!-- -->`{=html}0.02 to the Pearson coefficient),
  reproduced by HFB-27 and BSkG4 but of opposite sign in WS4; (iv) a
  deep odd-proton quench of $\Delta^{(3)}_n$ just beyond $^{132}$Sn and
  $^{208}$Pb (about $-400$ keV against $-235$ keV for the chart average)
  followed by a recovery, now measured in Sb as well as in Bi. Comparing
  AME2016, AME2020 and AME2026 we find that the largest changes of the
  filters trace to ground-state and isomer assignments rather than to
  new structure: a rare-earth signal flagged by the filters in AME2020
  disappears when AME2026 re-assigns the $^{162}$Tb ground state. Three
  independent values with new AME2026 inputs depart from both the old
  systematics and all four models in the same direction, two of them at
  $N-Z=2$.
author:
- |
  Zhuang Ge\
  Department of Physics, University of Jyväskylä, Finland\
  Version 3, 17 December 2026 -- primary data AME2026; models WS4,
  HFB-27, FRDM-2012, BSkG4
title: |
  Same-parity curvature filters of two-nucleon separation energies:\
  exact kernels, a chart-wide survey on AME2026, and what new masses
  change
---

-   [[1]{.toc-section-number}
    Introduction](#introduction){#toc-introduction}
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
-   [[4]{.toc-section-number} Results on
    AME2026](#sec:results){#toc-sec:results}
    -   [[4.1]{.toc-section-number} Chart
        maps](#chart-maps){#toc-chart-maps}
    -   [[4.2]{.toc-section-number} Mass dependence and a smooth pairing
        law](#mass-dependence-and-a-smooth-pairing-law){#toc-mass-dependence-and-a-smooth-pairing-law}
    -   [[4.3]{.toc-section-number} $\Delta^{(3)}$ rises beyond six of
        seven closures](#sec:post){#toc-sec:post}
    -   [[4.4]{.toc-section-number} A hierarchy of model
        failure](#a-hierarchy-of-model-failure){#toc-a-hierarchy-of-model-failure}
    -   [[4.5]{.toc-section-number} Shell curvature and odd--even
        gradient: a weak, robust anticorrelation](#sec:KA){#toc-sec:KA}
    -   [[4.6]{.toc-section-number} Odd-nucleon quenching deepens next
        to doubly magic nuclei](#sec:quench){#toc-sec:quench}
    -   [[4.7]{.toc-section-number} Where do all four models miss
        together?](#where-do-all-four-models-miss-together){#toc-where-do-all-four-models-miss-together}
-   [[5]{.toc-section-number} What the new mass inputs
    change](#sec:editions){#toc-sec:editions}
    -   [[5.1]{.toc-section-number} Overview](#overview){#toc-overview}
    -   [[5.2]{.toc-section-number} A signal that was a state
        assignment:
        $^{162}$Tb](#a-signal-that-was-a-state-assignment-162tb){#toc-a-signal-that-was-a-state-assignment-162tb}
    -   [[5.3]{.toc-section-number} The largest revisions are
        assignments
        too](#the-largest-revisions-are-assignments-too){#toc-the-largest-revisions-are-assignments-too}
    -   [[5.4]{.toc-section-number} The AME2026 screen and its
        drivers](#the-ame2026-screen-and-its-drivers){#toc-the-ame2026-screen-and-its-drivers}
    -   [[5.5]{.toc-section-number} Candidates for structure missing
        from the
        models](#candidates-for-structure-missing-from-the-models){#toc-candidates-for-structure-missing-from-the-models}
-   [[6]{.toc-section-number} Discussion: possible new physics and how
    to test it](#sec:discussion){#toc-sec:discussion}
-   [[7]{.toc-section-number}
    Conclusions](#conclusions){#toc-conclusions}
-   [Acknowledgements](#acknowledgements){#toc-acknowledgements}
-   [[8]{.toc-section-number} Derivations](#app:proofs){#toc-app:proofs}
    -   [[8.1]{.toc-section-number} Kernel of
        $R_n$](#app:kernel){#toc-app:kernel}
    -   [[8.2]{.toc-section-number} Taylor
        expansion](#app:taylor){#toc-app:taylor}
    -   [[8.3]{.toc-section-number} Identity and sum
        rule](#identity-and-sum-rule){#toc-identity-and-sum-rule}
    -   [[8.4]{.toc-section-number}
        Decomposition](#app:decomp){#toc-app:decomp}
    -   [[8.5]{.toc-section-number} Orthogonality of $K$ and
        $\bar{A}$](#app:ortho){#toc-app:ortho}
    -   [[8.6]{.toc-section-number} $G_{\mathrm{OES}}$ as curvature of
        $\Delta^{(3)}$](#g_mathrmoes-as-curvature-of-delta3){#toc-g_mathrmoes-as-curvature-of-delta3}
    -   [[8.7]{.toc-section-number} Odd-nucleon
        contrast](#odd-nucleon-contrast){#toc-odd-nucleon-contrast}
    -   [[8.8]{.toc-section-number} Proofs of the further
        identities](#app:newproofs){#toc-app:newproofs}
-   [[9]{.toc-section-number}
    Validation](#app:validation){#toc-app:validation}
-   [[10]{.toc-section-number} Code, reproducibility and how to rebuild
    everything](#app:code){#toc-app:code}
-   [References](#references){#toc-references}

# Introduction

Mass filters are finite-difference operators with fixed weights on
neighbouring binding energies. Separation energies, shell-gap
indicators, the three- and five-point odd--even (OES) indicators and the
double difference $\delta V_{pn}$ are standard examples \[1, 2, 3, 4\].
A filter's physical content is fixed by its kernel: two differently
named observables may be the same operator, and one observable may mix
effects that only a second, orthogonal filter can separate. This matters
when a new precision mass measurement is read as evidence for unusual
structure: the first question is what the chosen observable isolates,
and the second is whether neighbouring nuclei across the chart behave
the same way.

This paper treats the curvature residual of $S_{2n}$ and its
parity-adjusted form. We (1) derive their exact kernels, Taylor
expansions, frequency responses and identities (Sec. 2, App. A); (2)
construct filters that separate shell curvature, OES gradient, OES
curvature and the odd-nucleon effect, with exact uncertainty
propagation; (3) evaluate all filters on the 2026 Atomic Mass
Evaluation \[6, 7, 8\] against the newest available table of four global
model families, with chain-resampled confidence intervals (Secs. 3--4);
(4) compare AME2016, AME2020 and AME2026 to find out what the new mass
inputs change (Sec. 5); and (5) state testable hypotheses (Sec. 6). All
numbers, tables and figures are produced by the accompanying code, and
every quantitative statement has been checked three independent ways
(App. B). The filters can be added directly to the CoN_PT chart of
nuclides \[5\].

# Theory: exact kernels and their meaning {#sec:theory}

## Conventions

$\mathrm{ME}(Z,N)$ is the atomic mass excess (keV) and
$B(Z,N)=Z\,\mathrm{ME}({}^1\mathrm{H})+N\,\mathrm{ME}(n)-\mathrm{ME}(Z,N)$.
Along an isotopic chain we suppress $Z$. The definitions follow
CoN_PT \[5\]: $$\begin{aligned}
S_{2n}(N) &= \mathrm{ME}(N-2)+2\mathrm{ME}(n)-\mathrm{ME}(N), \tag{1}\\
D(N) &= \mathrm{ME}(N+1)-2\mathrm{ME}(N)+\mathrm{ME}(N-1), \qquad \Delta^{(3)}(N)=\tfrac{1}{2}(-1)^N D(N), \tag{2}\\
R_n(N) &= S_{2n}(N)-\tfrac{1}{2}\left[S_{2n}(N-1)+S_{2n}(N+1)\right],\qquad R^{\mathrm{OES}}_n(N)=(-1)^N R_n(N). \tag{3}
\end{aligned}$$ Every filter $F$ below is linear,
$F(Z,N)=\sum_k w_k\,\mathrm{ME}(Z+\delta z_k,N+\delta n_k)$; its
*kernel* $\{w_k\}$ fixes its value on any mass table, its uncertainty
and the list of masses it uses.

## The kernel of $R_n$ is a central third derivative

Inserting Eq. (1) into Eq. (3), the $\mathrm{ME}(n)$ terms cancel and
$\mathrm{ME}(N-1)$ drops out:
$$R_n(N)=\tfrac{1}{2}\left[\mathrm{ME}(N+1)-2\mathrm{ME}(N)+2\mathrm{ME}(N-2)-\mathrm{ME}(N-3)\right]=\tfrac{1}{2}\left[D(N)-D(N-2)\right].
\tag{4}$$ Relative to $N-1$ the weights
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
single-particle level spacing at the Fermi surface \[11\].
$R^{\mathrm{OES}}$ at odd $N$ therefore tracks changes of the pairing
gap, while at even $N$ it also tracks changes of the level density.
Comparing the two subsequences is a physics test, not a consistency
check.

## Frequency response

For a kernel $\{w_j\}$ along $N$ the response to
$\mathrm{ME}\propto e^{ikN}$ is $H(k)=\sum_j w_j e^{ikj}$. For the
second difference and for $R_n$ (centred at $N-1$),
$$|H_D(k)|=4\sin^2\tfrac{k}{2},\qquad |H_R(k)|=2|\sin k|\,(1-\cos k)=4|\sin k|\sin^2\tfrac{k}{2}.$$
At small $k$, $|H_D|\simeq k^2$ and $|H_R|\simeq k^3$; at $k=\pi$ (a
pure odd--even pattern) $|H_D|=4$ while $|H_R|=0$ (Fig. 1). Writing the
staggering part as $(-1)^N a(N)$ moves its spectrum to $k=\pi+q$, where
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
size.](./fig1_kernels.png){#fig:kernels width="\\textwidth"}

## Separating shell curvature from odd--even gradient

Write $S_{2n}(N)=g(N)+(-1)^N A(N)$ with smooth background $g$ and
staggering amplitude $A$. Then (App. A.4)
$$R^{\mathrm{OES}}_n(N)=A_N+\tfrac{1}{2}(A_{N-1}+A_{N+1})-\tfrac{1}{2}(-1)^N\Delta^2 g_N .
\tag{9}$$ The background enters with alternating sign, so sums and
differences of neighbours separate the two effects. We define, at
half-integer positions, $$\begin{aligned}
K(N+\tfrac{1}{2})&=R_n(N)+R_n(N+1)\simeq-\tfrac{1}{2}\left(\Delta^2g_N+\Delta^2g_{N+1}\right), \tag{10}\\
\bar{A}(N+\tfrac{1}{2})&=\tfrac{1}{2}\left[R^{\mathrm{OES}}_n(N)+R^{\mathrm{OES}}_n(N+1)\right] \\
&=\tfrac{1}{2}\left[\Delta^{(3)}(N+1)-\Delta^{(3)}(N-1)+\Delta^{(3)}(N)-\Delta^{(3)}(N-2)\right]. \tag{11}
\end{aligned}$$ $K$ is OES-free: staggering enters only through first
differences of $A$ (staggering-frame response $\simeq 4q^2$). $\bar{A}$
is curvature-free: $g$ enters only through a third difference divided by
four (smooth-frame response $\simeq k^4/2$). The two kernels are
orthogonal, $\sum_k w^K_k w^{\bar{A}}_k=0$, because the $K$ kernel is
antisymmetric and the $\bar{A}$ kernel symmetric about $N-\tfrac{1}{2}$
(App. A.5). Uncorrelated mass errors of equal size therefore induce no
correlation between $K$ and $\bar{A}$; for the actual, unequal errors
the induced correlation is small but not zero, and it is evaluated in
Sec. 4.5.

## The parity-balanced window $G_{\mathrm{OES}}$

$G_{\mathrm{OES}}(N_0)=\tfrac{1}{2}[R^{\mathrm{OES}}(N_0+2)+R^{\mathrm{OES}}(N_0+3)-R^{\mathrm{OES}}(N_0)-R^{\mathrm{OES}}(N_0+1)]$
compares the mean $R^{\mathrm{OES}}$ of a later pair with an earlier
one. By Eq. (6), $$\begin{aligned}
G_{\mathrm{OES}}(N_0)&=\bar{A}(N_0+\tfrac{5}{2})-\bar{A}(N_0+\tfrac{1}{2})=\tfrac{1}{2}\left[\delta_2^2\Delta^{(3)}(N_0)+\delta_2^2\Delta^{(3)}(N_0+1)\right],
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
C_\Delta(Z,N)&=\Delta^{(3)}_n(Z,N)-\tfrac{1}{2}\left[\Delta^{(3)}_n(Z-1,N)+\Delta^{(3)}_n(Z+1,N)\right], \tag{13}\\
C(Z,N)&=R^{\mathrm{OES}}_n(Z,N)-\tfrac{1}{2}\left[R^{\mathrm{OES}}_n(Z-1,N)+R^{\mathrm{OES}}_n(Z+1,N)\right]=C_\Delta(Z,N)-C_\Delta(Z,N-2). \tag{14}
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
\tag{15}$$ $K$ is the step-one difference of the shell gap: a closure
produces a dipole in $K$ because $\delta_{2n}$ peaks there.

#### Five-point indicator.

The five-point odd--even indicator in the binding-energy convention,
$\Delta^{(5)}(N)=\tfrac{(-1)^N}{8}\left[B(N+2)-4B(N+1)+6B(N)-4B(N-1)+B(N-2)\right]$,
is the smoothed three-point one,
$$\Delta^{(5)}(N)=\tfrac14\left[\Delta^{(3)}(N-1)+2\Delta^{(3)}(N)+\Delta^{(3)}(N+1)\right],
\tag{16}$$ so that differences of $\Delta^{(5)}$ are smoothed versions
of $R^{\mathrm{OES}}$ and carry no information beyond it.

#### Odd-nucleon quenching is a mixed fourth difference.

Writing $\delta^2_x f(x)=f(x+1)-2f(x)+f(x-1)$,
$$C_{\Delta,n}(Z,N)=-\tfrac14(-1)^N\,\delta^2_N\delta^2_Z\,\mathrm{ME}(Z,N),\qquad
C_{\Delta,n}(Z,N)=(-1)^{N+Z}\,C_{\Delta,p}(Z,N).
\tag{17}$$ The nine-point stencil is the outer product
$(1,-2,1)\otimes(1,-2,1)/4$, which gives $\sum w^2=2.25$ (Table 1). The
neutron and proton forms of $C_\Delta$ are therefore one quantity for
odd--odd and even--even nuclei and differ only in sign for odd-$A$
nuclei. $C_\Delta$ is the unit-step analogue of the proton--neutron
interaction indicator $\delta V_{pn}$, which uses steps of two \[3\].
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

#### Masses.

The primary data are the unrounded atomic mass excesses of AME2026 (file
`mass_1.mas26`) \[6, 7\]: 3723 ground states, of which 2687 are
measured; values marked \# are extrapolated by the evaluators.
AME2020 \[9\] and AME2016 enter through NUBASE2020 and
NUBASE2016 \[10\], whose ground-state values are those of the
corresponding AME but rounded. Rounding changes the 31159 clean filter
values by 1.12 keV rms and at most 9.9 keV, never more than 0.18 of
their uncertainty (tested on AME2026, rounded NUBASE2026 \[8\] against
`mass_1`).

#### Selection.

A filter value is *clean* when every mass in its kernel is measured and
$Z\ge8$: 2151 neutron and 1945 proton $R$ values, with median propagated
uncertainties of 9.7 and 10.2 keV. Statistics over the chart use
$A\ge40$ where stated.

#### Models.

For each of four model families we use the newest table that could be
obtained and checked: WS4 \[13\] (macroscopic--microscopic, without the
radial-basis-function correction), HFB-27 \[14\] (Skyrme--HFB, axial),
FRDM-2012 \[15\] (finite-range droplet plus folded-Yukawa) and
BSkG4 \[16\] (Skyrme--HFB on a 3D mesh). WS4, HFB-27 and FRDM-2012 are
the RIPL-4 files \[18\]; BSkG4 is the table distributed with
nucleardatapy 1.0.2. Newer members of two families exist (HFB-30--32;
the BSkG5 preprint of January 2026 \[17\]) but their tables were not
obtainable here. Read independently, the four tables reproduce their
published accuracies on the same 2457 AME2020 masses (Table 2). The same
kernels are applied to the model tables, and residuals are always of the
filter (experiment $-$ model). The *explained variance* is
$1-\langle(F_{\mathrm{exp}}-F_{\mathrm{mod}})^2\rangle/\langle F_{\mathrm{exp}}^2\rangle$;
a negative value means that the model does worse than predicting zero
everywhere.

::: {#tab:modelrms}
                                   WS4       HFB-27        FRDM-2012        BSkG4
  ----------------------- ------------ ------------ ---------------- ------------
  AME2020 (2457 masses)            295          518              606          633
  AME2026 (2591 masses)            309          533              614          632
  published                 295 \[18\]   518 \[18\]   560 \[15\]$^a$   633 \[16\]

  : **Table 2.** Mass rms (keV) of the four model tables against
  measured masses with $N,Z\ge8$.
:::

\
$^a$ on 2149 AME2003 masses; the other published values refer to the
same 2457 AME2020 masses.

#### Correlated samples and fits.

Filter values on one chain share masses, so every confidence interval
comes from a chain (block) bootstrap \[24\]: whole isotopic (or
isotonic) chains are resampled with replacement (4000 replicas for
means, 1000 for explained variances, 400 for the Theil--Sen line, 200
for the pairing-law refits). Fitted curves are shown with their 95%
bootstrap bands. Rank (Spearman) correlations and Theil--Sen
slopes \[25\] are used because the Pearson coefficient and least squares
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

# Results on AME2026 {#sec:results}

## Chart maps

Figures 2 and 3 show the four main filters for neutrons and protons. The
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

![**Figure 2.** Neutron filters over the AME2026 chart (measured masses
only): (a) $R^{\mathrm{OES}}_n$, (b) $K_n$ and (c) $\bar{A}_n$ (drawn at
$N+\tfrac{1}{2}$), (d) odd-proton contrast $C_n$. Colour scales are
clipped at the values shown; grey marks nuclides in the table for which
the filter is undefined or uses an extrapolated mass; dotted lines mark
magic numbers.](./fig2_maps_neutron.png){#fig:mapn width="\\textwidth"}

![**Figure 3.** As Fig. 2 for protons along isotonic chains; $K_p$ and
$\bar{A}_p$ are drawn at
$Z+\tfrac{1}{2}$.](./fig3_maps_proton.png){#fig:mapp
width="\\textwidth"}

## Mass dependence and a smooth pairing law

The rms of $R^{\mathrm{OES}}$ falls with $A$ (Table 3), far more slowly
than a smooth pairing law would give: a power law fitted to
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

  : **Table 3.** rms of $R^{\mathrm{OES}}$ (clean values) by mass range.
:::

Even-parity $\Delta^{(3)}$ exceeds odd-parity $\Delta^{(3)}$ on average
by a factor 1.22 for neutrons and 1.70 for protons (Fig. 4, Table 4), as
expected if the even-parity value carries a mean-field (level-spacing)
term in addition to pairing \[11, 12\]; the even-parity law also falls
faster with $A$. Differenced along isotopic chains, the odd-parity law
predicts a mean $R^{\mathrm{OES}}_n$ of $-41.2$ keV against the observed
$-35$ keV. Along isotonic chains it fails: it predicts $+40.2$ keV
because adding protons lowers $I$, whereas the observed proton mean is
$-5$ keV with a 68% interval of $[-10,0]$ keV.

![**Figure 4.** $\Delta^{(3)}$ against $A$ for odd (squares) and even
(circles) parity, neutrons (a) and protons (b), at least three nucleons
from a closure and $|N-Z|\ge4$. Curves: fitted
$c\,A^{-\alpha}(1-\beta I^2)$ at the median $I$ of the fit sample;
shaded bands: 95% intervals of the curve from 200 refits on
chain-resampled data.](./fig6_pairing_law.png){#fig:law
width="\\textwidth"}

::: {#tab:law}
  Nucleon   parity     $n$                         $c$ (MeV)                           $\alpha$                          $\beta$   mean $\Delta^{(3)}$ (keV)   rms resid. (keV)
  --------- -------- ----- --------------------------------- ---------------------------------- -------------------------------- --------------------------- ------------------
  neutron   odd        906    3.15$\pm$`<!-- -->`{=html}0.30   0.204$\pm$`<!-- -->`{=html}0.020   7.64$\pm$`<!-- -->`{=html}0.29                         884                218
  neutron   even       826    7.63$\pm$`<!-- -->`{=html}0.52   0.351$\pm$`<!-- -->`{=html}0.014   6.61$\pm$`<!-- -->`{=html}0.23                        1079                187
  proton    odd        801    3.04$\pm$`<!-- -->`{=html}0.33   0.217$\pm$`<!-- -->`{=html}0.023   6.92$\pm$`<!-- -->`{=html}0.36                         825                211
  proton    even       694   13.43$\pm$`<!-- -->`{=html}0.84   0.447$\pm$`<!-- -->`{=html}0.013   1.66$\pm$`<!-- -->`{=html}0.28                        1405                189

  : **Table 4.** Smooth pairing-law fits
  $\Delta^{(3)}=c\,A^{-\alpha}(1-\beta I^2)$ (fit uncertainties from the
  covariance matrix; the rms residual shows that local structure
  dominates).
:::

## $\Delta^{(3)}$ rises beyond six of seven closures {#sec:post}

Averaging $R^{\mathrm{OES}}$ over $M+3\ldots M+6$ beyond each magic
number $M$ uses $\Delta^{(3)}$ only from $M+1$ upward, so the closure
spike is excluded (a window starting at $M+2$ would include it). Every
window has a positive mean, against $-35$ and $-5$ keV elsewhere
(Fig. 5, Table 5). The rise is significant at 95% after $N=28$ (lower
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

![**Figure 5.** Mean $R^{\mathrm{OES}}$ over $M+3\ldots M+6$ beyond each
closure: all entries (black; thick bar 68%, thin bar 95% chain-bootstrap
interval), odd-parity (grey squares) and even-parity (open diamonds)
entries, and the four model means over the same nuclides (coloured
dashes). Light-blue bands: 68% interval of the mean over the rest of the
chart. The sign after $N=126$ depends on the averaging
window.](./fig4_post_closure.png){#fig:post width="\\textwidth"}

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

  : **Table 5.** Post-closure mean $R^{\mathrm{OES}}$ (keV) over
  $x=M+3\ldots M+6$ with 68% chain-bootstrap intervals, split by the
  parity of $x$, and model means over the same nuclides.
:::

## A hierarchy of model failure

Table 6 and Fig. 6 compare the filters with the four models over common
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
rms exceeds the rms of the experimental signal itself (Fig. 6b): there
the models add odd--even structure that is not in the data.

![**Figure 6.** (a) Explained variance of each filter by each model
(bars: neutrons with 68% chain-bootstrap intervals; dashes: protons).
(b) rms of the $R^{\mathrm{OES}}_n$ residual versus $A$ for each model,
with the rms of the experimental signal
(black).](./fig5_models.png){#fig:models width="\\textwidth"}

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

  : **Table 6.** Explained variance and, in brackets, residual rms (keV)
  for each filter and model.
:::

## Shell curvature and odd--even gradient: a weak, robust anticorrelation {#sec:KA}

Away from closures (position $N+\tfrac12$ more than three nucleons from
every magic number, $A\ge40$) the neutron values of $K$ and $\bar{A}$
are anticorrelated (Fig. 7): Spearman $-$`<!-- -->`{=html}0.32 with a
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
the fitted line (Fig. 7a), so the relation is not produced by a few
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

![**Figure 7.** (a) Joint distribution of $K_n$ and $\bar{A}_n$ away
from closures ($n=1525$, measured masses only). Grey hexagons: number of
values (logarithmic scale); orange: shape-transition regions; blue line
and band: Theil--Sen fit and its 95% chain-bootstrap band; open
diamonds: median $\bar{A}_n$ in ten equal-count bins of $K_n$ with 68%
intervals. (b) Observed Spearman coefficient (red) against the
chain-shift null distribution (grey) and the $\pm1\sigma$ range of
synthetic surfaces without a link (blue). (c) Spearman coefficient in
subsets and for the four models on the same
nuclides.](./fig9_K_vs_Abar.png){#fig:KA width="\\textwidth"}

## Odd-nucleon quenching deepens next to doubly magic nuclei {#sec:quench}

The odd-nucleon contrast $C_\Delta$ (Eq. 13) is negative throughout the
chart: an unpaired proton lowers the neutron $\Delta^{(3)}$ by about 230
to 430 keV on average, and an unpaired neutron does the same for protons
(Fig. 8a). The chart-average quenching is weakest at and just beyond a
closure, $-235$ keV at $d=N-M=1$ (68%: $-259$ to $-213$, $n=32$).

The chains next to doubly magic cores behave the opposite way (Fig. 8b,
Table 7). For Sb beyond $^{132}$Sn the quenching deepens from
$-$`<!-- -->`{=html}242 keV at $N=82$ to $-$`<!-- -->`{=html}397 keV at
$N=83$; for Bi beyond $^{208}$Pb from $-$`<!-- -->`{=html}209 keV at
$N=126$ to $-$`<!-- -->`{=html}415 keV at $N=127$. Both then recover. In
Bi the quench returns to $-117$ keV at $N=132$, about 300 keV within
five neutrons. In Sb, AME2026 now provides measured masses of $^{137}$Sb
($\pm$`<!-- -->`{=html}6 keV; mainly JYFLTRAP \[20\], with a TITAN
input) and $^{138}$Sb ($\pm$`<!-- -->`{=html}67 keV; a single TITAN
input communicated privately to the evaluation) \[7\], and $C_\Delta$
recovers from $-$`<!-- -->`{=html}367 keV at $N=84$ to
$-$`<!-- -->`{=html}252 keV at $N=86$ (+115 $\pm$ 38 keV), against
+136 keV in Bi over the same two steps ($N=128\to130$). By Eq. (14) the
recovery *is* a positive odd-proton contrast $C$: 53 $\pm$ 11 keV and
115 $\pm$ 37 keV for Sb at $N=85$ and 86, compared with $+125$ and
$+136$ keV for Bi at $N=129$ and 130. Y beyond $N=50$ and Sc beyond
$N=28$, whose proton cores are not closed, show no such deep quench.
Only Sb and Bi reach about $-400$ keV, against $-235$ keV for the chart
average at $d=1$.

![**Figure 8.** Odd-nucleon quenching $C_\Delta$ versus distance past a
closure. (a) Chart average over $M=28$, 50, 82, 126 (bands: 68% chain
bootstrap). (b) Odd-$Z$ chains next to closed shells; Sb and Bi lie next
to doubly magic cores.](./fig10_odd_nucleon_quenching.png){#fig:quench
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

  : **Table 7.** Odd-proton quenching $C_\Delta$, its gradient $C_n$ and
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

  : **Table 8.** Odd-proton quenching $C_\Delta$ of $\Delta^{(3)}_n$
  (keV) versus $d=N-M$ (AME2026, measured masses).
:::

![**Figure 9.** $\Delta^{(3)}_n$, $R^{\mathrm{OES}}_n$ and $C_n$ above
$^{132}$Sn (left) and $^{208}$Pb (right). Filled symbols use measured
masses only; open symbols use at least one extrapolated mass
(uncertainties of 100--700 keV, bars omitted); triangles on the frame
mark values outside the plotted range.](./fig8_chains.png){#fig:chains
width="\\textwidth"}

## Where do all four models miss together?

Of the 1647 neutron and 1347 proton $G_{\mathrm{OES}}$ windows, 897 are
missed by all four models in the same direction, and 5 of them with
$\min_m|z_m|>2$ (largest 2.63; Fig. 10, Table 9). These five are all
windows that straddle a closure: Ca and Sc at $N=27$--30, Ca at
$N=29$--32, Rb at $N=50$--53, and the proton window $Z=30$--33 at
$N=39$. In each case $|G_{\mathrm{OES}}|$ is larger than every model
predicts: the four models underestimate how sharply $\Delta^{(3)}$
changes across $N=28$, $N=50$ and $Z=28$. The next strongest include Cd
below $N=82$ ($N=80$--83), where the size of the shell gap has been
discussed \[21, 22, 23\]. Because about 3000 windows are tested and the
model residuals are correlated, no individual window is claimed as an
anomaly.

![**Figure 10.** The 30 neutron $G_{\mathrm{OES}}$ windows missed in the
same direction by all four models, coloured by the smallest significance
over the models; the six strongest are
labelled.](./fig7_consensus.png){#fig:cons width="\\textwidth"}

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

  : **Table 9.** Strongest consensus misses of $G_{\mathrm{OES}}$ (keV).
:::

# What the new mass inputs change {#sec:editions}

## Overview

Table 10 summarises the two transitions. AME2026 adds 140 newly measured
masses and 165 new nuclides; 39 measured masses moved by more than
$3\sigma_{\mathrm{old}}$ (and at least 0.5 keV). Between 125 and
169 values of each filter carry new information. Over the 1632 such
values the mean $|z_{\mathrm{sys}}|$ is 0.58, below the value 0.80
expected for a unit normal: the evaluators' extrapolations were on the
whole conservative. The headline results are stable between editions
(Fig. 11c): six of the seven post-closure means of AME2026 lie inside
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

  : **Table 10.** Edition comparison. \"Old systematics\": the
  old-edition filter value built from extrapolated masses.
:::

## A signal that was a state assignment: $^{162}$Tb

In the AME2016$\to$AME2020 screen (Fig. 12) the largest departures from
the old systematics clustered in Pm--Dy at $N=95$--99, and
$G_{\mathrm{OES}}$ of Tb at $N_0=96$ was the only value also missed by
all four models. AME2026 resolves the cluster. Its $^{162}$Tb ground
state is +284 keV above the AME2020 value (142 $\sigma_{\mathrm{old}}$),
because the state measured in the AME2020 input \[19\] has been
re-assigned: AME2026 Part II notes that trends of the mass surface
suggested $^{162}$Tb to be about 400 keV less bound, and that the isomer
is re-assigned to the ground state \[7\]. Table 11 follows the filters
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

  : **Table 11.** $^{162}$Tb and the Tb filters it enters (keV) in three
  editions. #: uses an extrapolated mass.
:::

## The largest revisions are assignments too

Of the six largest AME2020$\to$AME2026 revisions, five come with an
AME2026 note on which nuclear state was measured (Table 12): $^{162}$Tb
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

  : **Table 12.** Largest AME2020$\to$AME2026 revisions of measured
  masses, with the reason given in AME2026 Part II.
:::

## The AME2026 screen and its drivers

9 of the 1632 new-information values depart from the old systematics by
more than $3\sigma$ (Fig. 11b, Table 13). Listing the masses that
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

  : **Table 13.** Largest departures of new-information values from the
  AME2020 systematics, with the masses in each kernel that are new or
  revised (shift in keV relative to the AME2020 value or extrapolation).
:::

## Candidates for structure missing from the models

3 independent values meet the candidate criterion (Table 14). $C_\Delta$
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

  : **Table 14.** AME2026 candidates: new-information values with
  $|z_{\mathrm{sys}}|>2$ that all four models miss in the same direction
  with $\min|z_m|>1$.
:::

![**Figure 11.** AME2020$\to$AME2026. (a) Newly measured masses, new
nuclides and revisions ($>3\sigma_{\mathrm{old}}$ and $\ge0.5$ keV). (b)
$z_{\mathrm{sys}}$ of every new-information value against $A$; circles:
also missed by all four models; the three largest $|z_{\mathrm{sys}}|$
are labelled. (c) Post-closure means in both editions (68%
intervals).](./fig11_editions_2020_2026.png){#fig:ed2026
width="\\textwidth"}

![**Figure 12.** As Fig. 11 for AME2016$\to$AME2020. The Tb signal near
$N=96$--97 is removed in AME2026 by the $^{162}$Tb re-assignment
(Table 11).](./fig11_editions_2016_2020.png){#fig:ed2020
width="\\textwidth"}

# Discussion: possible new physics and how to test it {#sec:discussion}

None of the following is a model-independent discovery. Each is a
systematic pattern that the newest global models describe poorly, stated
with the measurement or calculation that would test it.

#### H1: pairing recovers after a closure faster than models allow, by different mechanisms.

$\Delta^{(3)}$ rises beyond six of seven major closures, more strongly
for protons. The parity split indicates pairing-gap recovery after
$N=28$, level-spacing changes after $N=50$, and both after $N=82$.
*Test:* compute the parity-split post-closure means (Table 5) with EDF
and shell-model Hamiltonians.

#### H2: the odd proton--odd neutron interaction is strongest next to doubly magic cores.

Next to $^{132}$Sn and $^{208}$Pb the odd proton and the odd neutron
occupy nearly pure orbitals outside closed cores, so their residual
interaction is not diluted by configuration mixing. A larger binding of
the odd--odd nucleus deepens the quench at $d=1$ (Sec. 4.6, Eq. 17); as
neutrons are added, mixing spreads the interaction and the quench
recovers. *Test:* shell-model calculations with and without the
proton--neutron interaction for Bi at $N=127$--132 and Sb at $N=83$--86.

#### H3: the growing staggering in Sb beyond $N=84$ is the Bi recovery again.

In version 2 this was a prediction. AME2026 now confirms it at two
points: $C(51,N)$ is positive at $N=85$ and 86 and $C_\Delta(51,N)$
recovers by +115 keV over two neutrons, comparable with Bi. The $N=86$
point rests on the $^{138}$Sb mass ($\pm$`<!-- -->`{=html}67 keV);
$^{139}$Sb is still extrapolated. An enhanced $R^{\mathrm{OES}}_n$ of Sb
is therefore not anomalous by itself: the decisive quantities are $C$
and $C_\Delta$ against Sn and Te at the same $N$. *Test:* improve
$^{138}$Sb and measure $^{139,140}$Sb with their Sn and Te neighbours.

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
reading of the parity split rests on Refs. \[11, 12\]; deformation and
shape coexistence also enter $\Delta^{(3)}$, notably near $N=60$ and 90.
(3) The newest tables of two model families (HFB-30--32, BSkG5) could
not be used. (4) The model tables are on a 1 keV grid (RIPL-4) or
0.1 keV grid (BSkG4), which is negligible for the filters.

# Conclusions

The parity-adjusted $S_{2n}$ residual is exactly
$\Delta^{(3)}(N)-\Delta^{(3)}(N-2)$, and its kernel is a central
third-derivative stencil blind to constant staggering. The filters $K$,
$\bar{A}$, $G_{\mathrm{OES}}$, $C_\Delta$ and $C$ separate shell
curvature, odd--even gradient, odd--even curvature and the odd-nucleon
effect with exact kernels and uncertainties; $C_\Delta$ is a mixed
fourth difference whose neutron and proton forms coincide up to sign. On
AME2026 and against WS4, HFB-27, FRDM-2012 and BSkG4 they show a rise of
$\Delta^{(3)}$ beyond six of seven closures with a closure-dependent
parity character, a model hierarchy from shell curvature (best) to
odd-nucleon contrast (worst), a weak but robust anticorrelation of shell
curvature and odd--even gradient, and a deep odd-proton quench next to
$^{132}$Sn and $^{208}$Pb that recovers within a few neutrons, now in Sb
as in Bi. Across three editions the largest filter changes trace to
state assignments, which the filters detect automatically; two of the
three remaining candidates for missing structure lie at $N-Z=2$.

# Acknowledgements {#acknowledgements .unnumbered}

The analysis code, figures and the drafts of this text were prepared
with the assistance of an AI model (Claude, Anthropic); every number is
produced by the accompanying scripts and was checked as described in
App. B.

# Derivations {#app:proofs}

## Kernel of $R_n$ {#app:kernel}

From Eq. (1),
$S_{2n}(N\pm1)=\mathrm{ME}(N\pm1-2)+2\mathrm{ME}(n)-\mathrm{ME}(N\pm1)$,
so $$\begin{aligned}
\tfrac{1}{2}[S_{2n}(N-1)+S_{2n}(N+1)]&=\tfrac{1}{2}[\mathrm{ME}(N-3)-\mathrm{ME}(N-1)+\mathrm{ME}(N-1)-\mathrm{ME}(N+1)]+2\mathrm{ME}(n)\\
&=\tfrac{1}{2}[\mathrm{ME}(N-3)-\mathrm{ME}(N+1)]+2\mathrm{ME}(n).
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

Every number, figure and table was checked in three independent ways,
with the reports distributed with this paper (fact-check report, English
and Chinese). *Way A* re-reads every mass and model table with a
separate parser (the model column is located from the file header, not
from the package's fixed columns) and recomputes every filter value from
its textbook definition. *Way B* recomputes the derived results
(frequency responses, post-closure means, explained variances,
pairing-law fits, rankings, correlations) by different code paths. *Way
C* tests against external facts and for robustness: published model
accuracies (Table 2), the dependence of every conclusion on the
averaging window, and artefact tests for the $K$--$\bar{A}$ correlation.
In addition, an automatic layout audit measures every text box and data
mark of every figure after rendering and reports overlapping text,
legends covering data, and fonts below 6 pt. Table 15 summarises the
outcome. The one item marked NOT ROBUST is the rise after $N=126$, which
the text reports as window-dependent.

::: {#tab:validation}
  Check                                                  Result
  ------------------------------------------------------ ------------------------------------------------------
  identity tests on synthetic and random mass surfaces   15/15 PASS
  fact checks, AME2026 (ways A/B/C)                      96/97 PASS, 1 NOT ROBUST, 0 FAIL
  fact checks, AME2020 (ways A/B/C)                      96/97 PASS, 1 NOT ROBUST, 0 FAIL
  $C_{\Delta,n}=(-1)^{N+Z}C_{\Delta,p}$ on AME2026       3131 nuclides, max dev. 0 keV
  NUBASE rounding vs mass_1 (clean filter values)        31159 values: rms 1.1, max 9.9 keV ($\le0.18\sigma$)
  figure layout audit (EN + ZH figures)                  24 figures, 0 issues

  : **Table 15.** Validation summary.
:::

# Code, reproducibility and how to rebuild everything {#app:code}

The package `oes` (readers, kernel engine, statistics, plot style,
layout audit) and the scripts `run_all_v3.sh` (analysis of both
editions, diagnostics, fact checks and edition comparisons),
`make_figures.py` (`–lang en|zh`), `make_tables.py`,
`make_tables_v3.py`, `make_v3_macros.py` and `build_v3.sh` regenerate
every number, figure and table of this paper and of its Chinese edition,
which differs only in language. `tests/test_identities.py` checks all
identities on synthetic and random mass surfaces. Input files and their
SHA-256 hashes are listed in `data/README.md`; the manual describes
every function and every figure, and how to change them.

# References {#references .unnumbered}

1.  A. S. Jensen, P. G. Hansen and B. Jonson, Nucl. Phys. A **431**, 393
    (1984).

2.  M. Bender, K. Rutz, P.-G. Reinhard and J. A. Maruhn, Eur. Phys. J. A
    **8**, 59 (2000).

3.  J.-Y. Zhang, R. F. Casten and D. S. Brenner, Phys. Lett. B **227**,
    1 (1989).

4.  D. Lunney, J. M. Pearson and C. Thibault, Rev. Mod. Phys. **75**,
    1021 (2003).

5.  Z. Ge, CoN_PT chart of nuclides,
    <https://users.jyu.fi/~zgexy/CoN_PT/>.

6.  W. J. Huang, R. Chakma, M. Wang, F. G. Kondev and S. Naimi,
    Chin. Phys. C **50**, 120002 (2026) (AME2026, Part I).

7.  W. J. Huang, R. Chakma, M. Wang, F. G. Kondev and S. Naimi,
    Chin. Phys. C **50**, 120003 (2026) (AME2026, Part II).

8.  F. G. Kondev, R. Chakma, W. J. Huang, M. Wang and S. Naimi,
    Chin. Phys. C **50**, 120001 (2026).

9.  M. Wang, W. J. Huang, F. G. Kondev, G. Audi and S. Naimi,
    Chin. Phys. C **45**, 030003 (2021).

10. F. G. Kondev, M. Wang, W. J. Huang, S. Naimi and G. Audi,
    Chin. Phys. C **45**, 030001 (2021).

11. W. Satuła, J. Dobaczewski and W. Nazarewicz,
    Phys. Rev. Lett. **81**, 3599 (1998).

12. J. Dobaczewski, P. Magierski, W. Nazarewicz, W. Satuła and
    Z. Szymański, Phys. Rev. C **63**, 024308 (2001).

13. N. Wang, M. Liu, X. Wu and J. Meng, Phys. Lett. B **734**, 215
    (2014).

14. S. Goriely, N. Chamel and J. M. Pearson, Phys. Rev. C **88**,
    061302(R) (2013).

15. P. Möller, A. J. Sierk, T. Ichikawa and H. Sagawa, At. Data
    Nucl. Data Tables **109--110**, 1 (2016).

16. G. Grams, N. N. Shchechilin, A. Sánchez-Fernández, W. Ryssens,
    N. Chamel and S. Goriely, Eur. Phys. J. A **61**, 35 (2025).

17. G. Grams *et al.*, arXiv:2601.05968 (2026).

18. Reference Input Parameter Library RIPL-4, mass files of S. Goriely
    (18 April 2024), <https://github.com/IAEA-NDS/RIPL-4>, commit
    9fab0be; see R. Capote *et al.*, Nucl. Data Sheets **110**,
    3107 (2009) for RIPL-3.

19. R. Orford, F. G. Kondev, G. Savard *et al.*, Phys. Rev. C **102**,
    011303 (2020).

20. O. Beliuskina, D. A. Nesterenko, A. Jaries *et al.*, Phys. Rev. C
    **110**, 034325 (2024).

21. D. Atanasov *et al.*, Phys. Rev. Lett. **115**, 232501 (2015).

22. R. Knöbel *et al.*, Phys. Lett. B **754**, 288 (2016).

23. V. Manea *et al.*, Phys. Rev. Lett. **124**, 092502 (2020).

24. B. Efron and R. J. Tibshirani, *An Introduction to the Bootstrap*
    (Chapman & Hall, 1993).

25. P. K. Sen, J. Am. Stat. Assoc. **63**, 1379 (1968).
