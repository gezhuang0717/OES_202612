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
- Zhuang Ge, Department of Physics, University of Jyväskylä, P.O. Box
  35, FI-40014 Jyväskylä, Finland
date: 2026-12-17
title: |
  Separating shell curvature from odd--even staggering with orthogonal
  mass filters:\
  the nuclear chart in AME2026
---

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
    uncertainties (Sec. II);

2.  compare them quantitatively with $\Delta^{(3,4,5)}$, $\delta_{2n}$
    and $\delta V_{pn}$ on exact test surfaces and on data (Sec. IV);

3.  evaluate all filters on AME2026 and on the newest tables of four
    model families, with confidence intervals from resampling whole
    chains (Secs. III and V);

4.  compare AME2016, AME2020 and AME2026 to find out what the new mass
    inputs change (Sec. VI);

5.  state the resulting hypotheses and the measurements that would test
    them (Sec. VII).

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
gives (App. A 2)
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
size.](./fig1_kernels.png){#fig:kernels width="\\textwidth"}

## Separating shell curvature from odd--even gradient

Write $S_{2n}(N)=g(N)+(-1)^N A(N)$ with smooth background $g$ and
staggering amplitude $A$. Then (App. A 4)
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
(App. A 5). Uncorrelated mass errors of equal size therefore induce no
correlation between $K$ and $\bar{A}$; for the actual, unequal errors
the induced correlation is small but not zero, and it is evaluated in
Sec. V E.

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
on CoN_PT (proofs in App. A 8; each is verified numerically in the test
suite).

#### Shell curvature and the two-neutron shell gap.

With the CoN_PT shell-gap indicator
$\delta_{2n}(N)=S_{2n}(N)-S_{2n}(N+2)$,
$$K(N+\tfrac12)=\tfrac12\left[\delta_{2n}(N)-\delta_{2n}(N-1)\right].
\tag{15}$$ $K$ is the step-one difference of the shell gap: a closure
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
$(1,-2,1)\otimes(1,-2,1)/4$, which gives $\sum w^2=2.25$ (Table I). The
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
$\sqrt{4.5/2.5}=1.34$. Table I lists the kernels.

::: {#tab:kernels}
  Filter                       Masses used                    $n$   $\sum w^2$  Measures
  ---------------------------- ----------------------------- ----- ------------ ----------------------------------------------
  $\Delta^{(3)}$               $N\!-\!1,N,N\!+\!1$             3       1.50     odd--even indicator (pairing $+$ mean field)
  $R_n,\;R_n^{\mathrm{OES}}$   $N\!+\!1,N,N\!-\!2,N\!-\!3$     4       2.50     gradient of $\Delta^{(3)}$ over two neutrons
  $K$                          $N\!+\!2\ldots N\!-\!3$         6       3.00     shell curvature, OES-free
  $\bar A$                     $N\!+\!2\ldots N\!-\!3$         6       1.75     OES gradient, curvature-free
  $G_{\mathrm{OES}}$           $N_0\!-\!3\ldots N_0\!+\!4$     8       4.50     curvature of $\Delta^{(3)}$
  $C$                          12 nuclides, 3 chains          12       3.75     odd-nucleon contrast of the gradient

  : **Table I.** Kernels of the filters (shown for an isotopic chain).
  $n$: number of masses; with equal mass errors $\sigma_m$, the filter
  uncertainty is $\sigma_m\sqrt{\sum w^2}$.
:::

# Data and methods {#sec:data}

## Data, models and statistical methods {#sec:datamodels}

#### Masses.

The primary data are the unrounded atomic mass excesses of AME2026  \[8,
9\]: 3723 ground states, of which 2687 are measured; values marked \#
are extrapolated by the evaluators. AME2020 \[5, 6\] and AME2016 enter
through NUBASE2020 \[7\] and NUBASE2016 \[65\], whose ground-state
values are those of the corresponding AME but rounded. Rounding changes
the 31159 clean filter values by 1.12 keV rms and at most 9.9 keV, never
more than 0.18 of their uncertainty (tested on AME2026, rounded
NUBASE2026 \[10\] against the unrounded table).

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
AME2020 masses (Table II). The same kernels are applied to the model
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

  : **Table II.** Mass rms (keV) of the four model tables against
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

Local mass filters have a long history, and the filters of Sec. II
should be judged against them. Three families are in common use.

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

Every filter in Table III is a fixed linear combination of masses, so
its response to any mass surface can be computed exactly. We apply each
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
selection and the four models of Sec. III A, using the same chain
bootstrap. The complete tables of responses, kernel cosines,
correlations and explained variances are given in the Supplemental
Material.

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

  : **Table III.** Established (top) and new (bottom) mass filters.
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

![**Figure 2.** Established versus new filters. (a) Frequency responses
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
cut).](./fig12_filter_comparison.png){#fig:compare width="\\textwidth"}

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

In frequency (Fig. 2a), a staggering whose size changes slowly fills
sidebands close to $k=\pi$. There the response grows linearly with the
distance from $k=\pi$ for $R^\mathrm{OES}$ and $\bar A$, but
quadratically for $K$. This is why $R^\mathrm{OES}$ and $\bar A$ see the
slope of the staggering while $K$ rejects it. The synthetic chain in
Fig. 2b shows the separation directly:

-   $K$ responds only at the kink, with $\pm$`<!-- -->`{=html}250 keV;

-   $\bar A$ returns $2g=120$ keV in the region where the gap grows;

-   $\bar A$ also responds to the kink with 125 keV, which is why the
    $K$--$\bar A$ analysis of Sec. V E excludes the neighbourhood of
    closures.

#### An orthogonal pair.

Filters that one would naturally use together among the established ones
share noise. The cosine between their weights is 0.67 for $\Delta^{(3)}$
and $\delta_{2n}$, and 0.71 for $\delta_{2n}$ and $K$. For $K$ and
$\bar A$ it is exactly 0 at both parities, so errors of equal size in
the masses give no correlation between them (Sec. V E). Over the whole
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

Figure 2c shows that the established filters cannot tell the four models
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

## Chart maps

Figure 3 shows the four main filters for neutrons; the proton maps are
similar and are given in the Supplemental Material. The magic numbers
appear in $R^{\mathrm{OES}}$ as pairs of extreme stripes, because
$\Delta^{(3)}$ at a magic even number contains the shell gap, which
enters $R^{\mathrm{OES}}$ at $M$ and $M+2$ with opposite signs. $K$
turns each closure into a dipole (Eq. 15) and shows weaker bands at the
onset of deformation near $N\approx60$ and $N\approx90$. $\bar{A}$ is
positive in the first neutrons after $N=50$, 82 and 126 and mostly
negative inside open shells. $C$ is a fine-grained pattern of rms
150 keV with no global odd-$Z$ bias (mean $21$ keV for odd and $-22$ keV
for even $Z$). The clean neutron rms values are 480 keV for $K$ and
245 keV for $\bar{A}$.

![**Figure 3.** Neutron filters over the AME2026 chart (measured masses
only): (a) $R^{\mathrm{OES}}_n$, (b) $K_n$ and (c) $\bar{A}_n$ (drawn at
$N+\tfrac{1}{2}$), (d) odd-proton contrast $C_n$. Colour scales are
clipped at the values shown; grey marks nuclides in the table for which
the filter is undefined or uses an extrapolated mass; dotted lines mark
magic numbers.](./fig2_maps_neutron.png){#fig:mapn width="\\textwidth"}

## Mass dependence and a smooth pairing law

The rms of $R^{\mathrm{OES}}$ falls with $A$ , far more slowly than a
smooth pairing law would give: a power law fitted to
$|R^{\mathrm{OES}}_n|$ for $A\ge40$ has exponent $-0.63$. A smooth
$\Delta^{(3)}\approx12A^{-1/2}$ MeV would give gradients of about
$-12$ keV at $A=100$ and $-4$ keV at $A=200$, 10 to 50 times smaller
than observed: $R^{\mathrm{OES}}$ is dominated by local structure.

Even-parity $\Delta^{(3)}$ exceeds odd-parity $\Delta^{(3)}$ on average
by a factor 1.22 for neutrons and 1.70 for protons (Fig. 4 ), as
expected if the even-parity value carries a mean-field (level-spacing)
term in addition to pairing \[21, 22\]; the even-parity law also falls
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

## $\Delta^{(3)}$ rises beyond six of seven closures {#sec:post}

Averaging $R^{\mathrm{OES}}$ over $M+3\ldots M+6$ beyond each magic
number $M$ uses $\Delta^{(3)}$ only from $M+1$ upward, so the closure
spike is excluded (a window starting at $M+2$ would include it). Every
window has a positive mean, against $-35$ and $-5$ keV elsewhere
(Fig. 5, Table IV). The rise is significant at 95% after $N=28$ (lower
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

  : **Table IV.** Post-closure mean $R^{\mathrm{OES}}$ (keV) over
  $x=M+3\ldots M+6$ with 68% chain-bootstrap intervals, split by the
  parity of $x$, and model means over the same nuclides.
:::

## A hierarchy of model failure

Figure 6 compares the filters with the four models over common sets. For
every model, and for neutrons and protons alike, shell curvature $K$ is
the best-reproduced filter and the odd-nucleon contrast $C$ the worst;
$G_{\mathrm{OES}}$, $R^{\mathrm{OES}}$ and $\bar{A}$ lie in between in
an order that varies by model. WS4 explains 73% of the neutron $K$
variance and 28% of $C$; HFB-27, FRDM-2012 and BSkG4 do worse than
predicting zero for $C$ (explained variance $-1.63$, $-0.53$ and $-0.80$
for neutrons). Models fitted to binding energies thus learn shell
structure well, odd--even gradients less well, and the odd-nucleon
effect on those gradients poorly or with the wrong pattern. In the quiet
mass ranges $A=100$--129, 160--189 and 220--259 every model's residual
rms exceeds the rms of the experimental signal itself (Fig. 6b): there
the models add odd--even structure that is not in the data.

![**Figure 6.** (a) Explained variance of each filter by each model
(bars: neutrons with 68% chain-bootstrap intervals; dashes: protons).
(b) rms of the $R^{\mathrm{OES}}_n$ residual versus $A$ for each model,
with the rms of the experimental signal
(black).](./fig5_models.png){#fig:models width="\\textwidth"}

A window-by-window comparison of $G_{\mathrm{OES}}$ with the four models
finds 5 windows that all four models miss in the same direction with
$\min_m|z_m|>2$ (largest 2.63): Ca and Sc at $N=27$--30, Ca at
$N=29$--32, Rb at $N=50$--53 and the proton window $Z=30$--33 at $N=39$.
All straddle a closure, and in each the models underestimate how sharply
$\Delta^{(3)}$ changes across it (Supplemental Material). Because about
3000 windows are tested and the model residuals are correlated, no
individual window is claimed as an anomaly.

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
Table V). For Sb beyond $^{132}$Sn the quenching deepens from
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

  : **Table V.** Odd-proton quenching $C_\Delta$, its gradient $C_n$ and
  $R^{\mathrm{OES}}_n$ (keV) above $^{132}$Sn and $^{208}$Pb on
  AME2026 (measured masses only; uncertainties in brackets).
:::

# What the new mass inputs change {#sec:editions}

## Overview

Table VI summarises the two transitions. AME2026 adds 140 newly measured
masses and 165 new nuclides; 39 measured masses moved by more than
$3\sigma_{\mathrm{old}}$ (and at least 0.5 keV). Between 125 and
169 values of each filter carry new information. Over the 1632 such
values the mean $|z_{\mathrm{sys}}|$ is 0.58, below the value 0.80
expected for a unit normal: the evaluators' extrapolations were on the
whole conservative. The headline results are stable between editions
(Fig. 9c): six of the seven post-closure means of AME2026 lie inside the
68% interval of AME2020, and the $Z=50$ mean moves from 91 to 79 keV,
just below its AME2020 interval of \[80, 104\] keV.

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

  : **Table VI.** Edition comparison. \"Old systematics\": the
  old-edition filter value built from extrapolated masses.
:::

## A signal that was a state assignment: $^{162}$Tb

In the AME2016$\to$AME2020 screen (Supplemental Material) the largest
departures from the old systematics clustered in Pm--Dy at $N=95$--99,
and $G_{\mathrm{OES}}$ of Tb at $N_0=96$ was the only value also missed
by all four models. AME2026 resolves the cluster. Its $^{162}$Tb ground
state is +284 keV above the AME2020 value (142 $\sigma_{\mathrm{old}}$),
because the state measured in the AME2020 input \[59\] has been
re-assigned: AME2026 Part II notes that trends of the mass surface
suggested $^{162}$Tb to be about 400 keV less bound, and that the isomer
is re-assigned to the ground state \[9\]. Table VII follows the filters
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

  : **Table VII.** $^{162}$Tb and the Tb filters it enters (keV) in
  three editions. #: uses an extrapolated mass.
:::

## The largest revisions are assignments too

Of the six largest AME2020$\to$AME2026 revisions, five come with an
AME2026 note on which nuclear state was measured (Table VIII):
$^{162}$Tb and $^{119}$Pd re-assigned to the ground state, the earlier
$^{75}$Zn value assigned to the 127 keV isomer, $^{76}$Cu treated as a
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

  : **Table VIII.** Largest AME2020$\to$AME2026 revisions of measured
  masses, with the reason given in AME2026 Part II.
:::

## The AME2026 screen and its drivers

9 of the 1632 new-information values depart from the old systematics by
more than $3\sigma$ (Fig. 9b ). Listing the masses that changed in each
kernel shows where they come from. The proton window of Tb and the
$\bar{A}_p$ of Ho at $N=80$ are driven by the $^{145}$Tb re-evaluation
together with the new $^{149}$Tm mass; the Fe filters at $N=38$--40 by
the revised $^{67}$Fe and the new $^{68}$Fe, which is 201 keV more bound
than extrapolated; the Cm values at $N=150$ by the new $^{243}$Np and
the revised $^{244}$Pu. The largest single changes of the AME2026 screen
are therefore again tied to a few masses, two of them state
re-assignments.

## Candidates for structure missing from the models

3 independent values meet the candidate criterion (Table IX). $C_\Delta$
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

  : **Table IX.** AME2026 candidates: new-information values with
  $|z_{\mathrm{sys}}|>2$ that all four models miss in the same direction
  with $\min|z_m|>1$.
:::

![**Figure 9.** AME2020$\to$AME2026. (a) Newly measured masses, new
nuclides and revisions ($>3\sigma_{\mathrm{old}}$ and $\ge0.5$ keV). (b)
$z_{\mathrm{sys}}$ of every new-information value against $A$; circles:
also missed by all four models; the three largest $|z_{\mathrm{sys}}|$
are labelled. (c) Post-closure means in both editions (68%
intervals).](./fig11_editions_2020_2026.png){#fig:ed2026
width="\\textwidth"}

# Discussion: possible new physics and how to test it {#sec:discussion}

None of the following is a model-independent discovery. Each is a
systematic pattern that the newest global models describe poorly, stated
with the measurement or calculation that would test it.

#### H1: pairing recovers after a closure faster than models allow, by different mechanisms.

$\Delta^{(3)}$ rises beyond six of seven major closures, more strongly
for protons. The parity split indicates pairing-gap recovery after
$N=28$, level-spacing changes after $N=50$, and both after $N=82$.
*Test:* compute the parity-split post-closure means (Table IV) with EDF
and shell-model Hamiltonians.

#### H2: the odd proton--odd neutron interaction is strongest next to doubly magic cores.

Next to $^{132}$Sn and $^{208}$Pb the odd proton and the odd neutron
occupy nearly pure orbitals outside closed cores, so their residual
interaction is not diluted by configuration mixing. A larger binding of
the odd--odd nucleus deepens the quench at $d=1$ (Sec. V F, Eq. 17); as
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
    $K$ is the step-one difference of the two-neutron shell gap,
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
profiles of Fig. 8 are compact benchmarks for energy-density functionals
and shell-model Hamiltonians. The filters, with their kernels and
uncertainties, can be added to the CoN_PT chart \[64\] so that every new
mass is placed immediately in its chart-wide context.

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

# Data availability {#data-availability .unnumbered}

The evaluated masses are those of Refs. \[8, 9, 10, 6, 7, 65\] and the
model tables those of Refs. \[44, 45, 46, 47, 66\]. The analysis code,
which regenerates every number, table and figure of this paper, and the
filter values for all nuclides are available from the author.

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
