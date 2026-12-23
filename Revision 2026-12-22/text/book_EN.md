---
title: "Book of mass filters"
subtitle: "Definitions, derivations, physical meaning and worked examples with AME2026"
author: "Companion to the manuscript on odd–even staggering, University of Jyväskylä"
date: "22 December 2026"
lang: en
---

# How to use this book

A mass filter is a small recipe: take a few neighbouring nuclear masses, multiply each by a fixed number, and add. The recipe is chosen so that the large, smooth part of the binding energy cancels and one piece of nuclear structure remains. This book explains every filter used in the manuscript, derives it step by step, shows what it does and does not see, and calculates one real example with AME2026 masses {{ref:AME2026b}}.

Each filter has the same parts: **definition**, **weights**, **derivation**, **what it responds to**, a **worked example** with the calculation in steps, **several explained cases** in one, two and three dimensions, and **how to read it**. The four-panel figure of each filter shows (a) its weights, (b) its frequency response with $\Delta^{(3)}$ in gray for comparison, (c) its response to simple test surfaces, and (d) real values with the four mass models.

The second figure of each filter shows real data: (a) three chains with their uncertainties, (b) the same region as columns, and (c) the nuclide chart with the value printed in each cell. Values are in keV, except for the separation energies, which are in MeV. Numbered vertical lines: dashed, closed shells; dash-dotted, gaps seen only in some elements, such as $N=32$, 34, 56 and 98; dotted, the onset of deformation at $N=60$ and 90. In the chart (c) the lines enclose the column and are drawn only for the elements concerned. Black frames mark cells with $N=Z$. Cells are empty where a mass is not measured.

All weights and identities were checked by a program with exact fractions, and all example values were computed from the AME2026 table. The list of checks is in Appendix B.

**Which filter answers which question?**

| Question | Filter |
|---|---|
| How strongly is the last neutron, or pair, bound? | $S_n$, $S_{2n}$ |
| How large is the odd–even staggering (OES)? | $\Delta^{(3)}$, smoother: $\Delta^{(4)}$, $\Delta^{(5)}$ |
| Does the OES change between $N-2$ and $N$? | $R^{\mathrm{OES}}$ |
| Does it change on average, for both parities? | $\bar A$, and its curvature $G_{\mathrm{OES}}$ |
| Is there a shell gap? | $\delta_{2n}$ |
| Where does the gap appear, disappear or move? | $K$ |
| Is the OES different below and above a closure? | $T_n$ |
| Does an odd proton change the neutron OES? | $C_\Delta$, and its change $C$ |
| How strongly do the last protons and neutrons interact? | $\delta V_{pn}$, $\delta V_{pn}^{1p1n}$ |

**Notation.** $Z$ and $N$ are the proton and neutron numbers and $A=Z+N$. $M(Z,N)$ is short for the atomic mass excess. $s=(-1)^N$ is $+1$ for even and $-1$ for odd $N$. A filter without a written $Z$ acts along an isotopic chain, at fixed $Z$. Energies are in keV unless stated otherwise.

# Masses and binding energies

## Mass excess

The atomic mass is close to $A$ atomic mass units, so tables list only the difference,
$$M(Z,N)=\left[m(Z,N)-A\,u\right]c^2 .$$
For $^{132}$Sn AME2026 gives $M=-76546.541\pm1.975$ keV. The mass itself is $132\,u$ plus this small amount.

## Binding energy

The binding energy is the energy released when the nucleus is assembled from $Z$ hydrogen atoms and $N$ neutrons,
$$B(Z,N)=Z\,M(^1\mathrm H)+N\,M(n)-M(Z,N),$$
apart from the small electron binding energies. The first two terms are linear in $Z$ and $N$. **Any filter that removes linear functions therefore gives the same number from $M$ and from $-B$.** This is why the manuscript can work with mass excesses throughout.

## Why filters are needed

A heavy nucleus is bound by about 1000 MeV. Pairing contributes about 1 MeV, and a change of pairing along a chain about 0.1 MeV. A model with an rms error of 0.3 MeV may look excellent for masses and still miss such changes. Differences of neighbouring masses remove the common large part.

# What a mass filter is

## Definition

A filter is a weighted sum of masses at fixed positions relative to a centre,
$$F(Z,N)=\sum_i w_i\,M(Z+a_i,N+b_i).$$
Because it is linear, the filter of a sum of effects is the sum of the filters of each effect. This is the basis of all derivations below: treat the smooth background, pairing, shells and correlations one after the other.

## Taylor expansion: what is removed

For a smooth surface write $M(N+b)=M+bM'+\frac{b^2}{2}M''+\dots$ and collect terms,
$$F=\Big(\sum_iw_i\Big)M+\Big(\sum_iw_ib_i\Big)M'+\tfrac12\Big(\sum_iw_ib_i^2\Big)M''+\dots$$
The filter removes every polynomial up to the first power whose sum does not vanish. Example: $(1,-2,1)$ has $\sum w=0$, $\sum wb=0$ and $\sum wb^2=2$, so it gives $M''$ and removes straight lines.

## Frequency response

For a wave $M=e^{ikN}$ the filter gives $H(k)e^{ikN}$ with $H(k)=\sum_iw_ie^{ikb_i}$. Small $k$ is a slow, smooth change. $k=\pi$ is a pattern that alternates between even and odd $N$. A useful filter for changes of OES should be small at both ends. The table in Appendix A and panel (b) of each figure give $|H(k)|$.

Three building blocks are enough to obtain every result:

- a one-step difference $M(N)-M(N-1)$ has $|H|=2|\sin\frac k2|$,
- a two-step difference $M(N)-M(N-2)$ has $|H|=2|\sin k|$,
- a second difference $M(N-1)-2M(N)+M(N+1)$ has $|H|=4\sin^2\frac k2$.

Applying filters one after the other multiplies their responses.

## Noise gain

If every mass has the same independent uncertainty $\sigma_m$, the filter has $\sigma_F=\sigma_m\sqrt{\sum w_i^2}$. The factor is called the gain. A filter with gain 1.6 turns 10 keV mass errors into 16 keV.

# What the mass surface contains

## The liquid drop

The smooth part follows the liquid-drop formula {{ref:Weizsacker1935}},
$$B=a_vA-a_sA^{2/3}-a_c\frac{Z(Z-1)}{A^{1/3}}-a_a\frac{(N-Z)^2}{A}+\dots$$
The second derivative along $N$ at fixed $Z$ sets the smooth offset of several filters. For the symmetry term, $N-Z=A-2Z$, so
$$\frac{(N-Z)^2}{A}=A-4Z+\frac{4Z^2}{A},\qquad \frac{\partial^2}{\partial N^2}\frac{(N-Z)^2}{A}=\frac{8Z^2}{A^3}.$$
The other terms follow from powers of $A$. With the five-term coefficients of the manuscript, $^{120}$Sn has

{{ld}}

The lesson is important: $\delta_{2n}$ has a large smooth offset that is not a shell gap, whereas the smooth part of $K$ is only some tens of keV.

## Pairing

Nucleons of one kind form pairs. A nucleus with an odd number lacks one pair and is less bound by about $\Delta$. In the mass excess this is
$$M_{\mathrm{stag}}(N)=-\Delta(N)\,\frac{1+(-1)^N}{2},$$
so nuclei with even $N$ lie lower by $\Delta$. This is the standard test surface of this book. In the BCS picture $\Delta$ is the energy needed to add an unpaired nucleon, about $12/\sqrt A$ MeV on average.

## Levels without pairing also stagger

Fill doubly degenerate levels $e_1<e_2<\dots$ with two neutrons each and no pairing. The energy is $E(2n)=2\sum_{i\le n}e_i$ and $E(2n+1)=E(2n)+e_{n+1}$. Insert this into $\Delta^{(3)}=\frac s2[E(N-1)-2E(N)+E(N+1)]$:

- **even $N=2n$:** $\frac12\left[-e_n+e_{n+1}\right]$, half the spacing at the Fermi level,
- **odd $N=2n+1$:** $-\frac12\left[E(2n)-2E(2n)-2e_{n+1}+E(2n)+2e_{n+1}\right]=0$.

Hence $\Delta^{(3)}$ at odd $N$ is closer to pairing, while at even $N$ it contains the level spacing as well {{ref:Satula1998}} {{ref:Dobaczewski2001}}. This is why the manuscript always compares positions of the same parity, two neutrons apart.

## A shell closure is a kink

After a closed shell the next neutrons are less bound. The simplest surface is
$$M_{\mathrm{kink}}(N)=\kappa\max(0,N-N_c).$$
With $\kappa=500$ keV, $S_{2n}$ drops by 1 MeV between $N_c$ and $N_c+2$.

## Deformation

When nuclei become deformed, binding is gained rapidly. $S_{2n}$ flattens or even rises with $N$. This happens near $N=60$ (Kr to Mo) and $N=90$ (Ba to Dy). $\delta_{2n}$ then has a minimum one neutron earlier, {{val:gap,40,59}} keV in Zr at $N=59$ and {{val:gap,62,89}} keV in Sm at $N=89$. $N=100$ is different: a deformed gap was proposed there, but the masses do not show it. $\delta_{2n}$ in Dy peaks at $N=98$ with {{val:gap,66,98}} keV and is only {{val:gap,66,100}} keV at $N=100$. The numbers $N=104$ in Yb, {{val:gap,70,104}} keV, and $N=108$ in W, {{val:gap,74,108}} keV, are deformed gaps too. For the filters it is a smooth step in the slope, spread over several neutrons, with the opposite sign to a closure.

## $N=Z$ and odd–odd nuclei

Two effects involve protons and neutrons together. The Wigner energy adds binding close to $N=Z$, a cusp $W|N-Z|$ in the mass excess. An odd proton and an odd neutron attract each other, which gives an extra binding $\varepsilon$ in odd–odd nuclei, $M_{oo}=-\varepsilon$ when $N$ and $Z$ are both odd.

# Separation energies

## One neutron, $S_n$

$$S_n(N)=M(N-1)-M(N)+M(n),\qquad M(n)=8071.318\ \mathrm{keV}.$$

{{weights:S1}}

**Derivation.** Removing a neutron changes the binding by $B(N)-B(N-1)$. Insert the definition of $B$: the hydrogen terms cancel and one neutron remains.

{{figure:S1}}

{{example:S1}}

{{steps:S1}}

{{cases:S1}}

**How to read it.** $S_n$ is large for even $N$ and small for odd $N$, because an odd neutron is unpaired. Structure is hidden under this zigzag, so one goes on to $S_{2n}$.

## Two neutrons, $S_{2n}$

$$S_{2n}(N)=M(N-2)-M(N)+2M(n).$$

{{weights:S2}}

**Derivation.** $S_{2n}(N)=S_n(N)+S_n(N-1)$. The step of two compares nuclei of equal parity, so a constant staggering cancels.

{{figure:S2}}

{{example:S2}}

{{steps:S2}}

{{cases:S2}}

**How to read it.** $S_{2n}$ falls smoothly with $N$. A sudden drop marks a closure, a plateau or a rise marks the onset of deformation. The smooth part is $-2\,\partial_NM$ plus the constant.

# Odd–even staggering: $\Delta^{(3)}$, $\Delta^{(4)}$, $\Delta^{(5)}$

## Three points

$$\Delta^{(3)}_n(N)=\frac{(-1)^N}{2}\left[M(N-1)-2M(N)+M(N+1)\right]=\frac{(-1)^N}{2}\left[S_n(N)-S_n(N+1)\right].$$

{{weights:D3}}

**Derivation.** Look for the smallest combination that (i) removes a straight line and (ii) returns $\Delta$ for a constant staggering. Condition (i) needs a second difference $(1,-2,1)$. Apply it to $M_{\mathrm{stag}}$: at even $N$ it gives $0-2(-\Delta)+0=2\Delta$, at odd $N$ it gives $-\Delta-0-\Delta=-2\Delta$. Multiplying by $(-1)^N/2$ gives $\Delta$ in both cases.

**Smooth remainder.** $\Delta^{(3)}\simeq\Delta+\frac{(-1)^N}{2}\,\partial_N^2M$. The second term alternates in sign. It is of the order of 100 keV in heavy nuclei.

{{response:D3}}

{{figure:D3}}

{{example:D3}}

{{steps:D3}}

{{cases:D3}}

**How to read it.** The value contains pairing, level spacing (even $N$) and curvature of the background. The high peak at a closure is mainly the level spacing and must not be read as strong pairing.

## Four points

$$\Delta^{(4)}_n(N)=\frac{(-1)^N}{4}\left[M(N+1)-3M(N)+3M(N-1)-M(N-2)\right].$$

{{weights:D4}}

**Derivation.** Average two neighbouring three-point values, $\frac12[\Delta^{(3)}(N)+\Delta^{(3)}(N-1)]$. The factor $(-1)^N$ changes sign between them, so the second differences are subtracted and a third difference results. The smooth remainder falls to $\frac{(-1)^N}{4}\partial_N^3M$. The price is that even and odd positions are mixed, and the centre lies at $N-\frac12$.

{{response:D4}}

{{figure:D4}}

{{example:D4}}

{{steps:D4}}

{{cases:D4}}

## Five points

$$\Delta^{(5)}_n(N)=-\frac{(-1)^N}{8}\left[M(N+2)-4M(N+1)+6M(N)-4M(N-1)+M(N-2)\right].$$

{{weights:D5}}

**Derivation.** Average symmetrically, $\frac14[\Delta^{(3)}(N-1)+2\Delta^{(3)}(N)+\Delta^{(3)}(N+1)]$. The coefficients $(1,2,1)$ remove the alternating part, and a fourth difference results. The centre is again $N$.

{{response:D5}}

{{figure:D5}}

{{example:D5}}

{{steps:D5}}

{{cases:D5}}

**Which one to use?** $\Delta^{(5)}$ has the smallest background, $\Delta^{(3)}$ the best resolution and the clearest separation of even and odd $N$ {{ref:Bender2000}}. The manuscript builds on $\Delta^{(3)}$ because the two parities carry different physics.

# Changes of the staggering: $R_n$ and $R^{\mathrm{OES}}_n$

## Residual of $S_{2n}$

$$R_n(N)=S_{2n}(N)-\tfrac12\left[S_{2n}(N-1)+S_{2n}(N+1)\right].$$

{{weights:R}}

**Derivation of the weights.** Insert $S_{2n}(N)=M(N-2)-M(N)+2M(n)$. The neutron terms cancel:
$$R_n=M(N-2)-M(N)-\tfrac12\left[M(N-3)-M(N-1)\right]-\tfrac12\left[M(N-1)-M(N+1)\right].$$
The mass at $N-1$ appears twice with opposite sign and drops out. Four masses remain.

{{response:R}}

{{figure:R}}

{{example:R}}

{{steps:R}}

{{cases:R}}

## The central identity

$$\boxed{\,R^{\mathrm{OES}}_n(N)=(-1)^NR_n(N)=\Delta^{(3)}_n(N)-\Delta^{(3)}_n(N-2)\,}$$

**Proof.** Both three-point values have the same sign factor $s$, since $N$ and $N-2$ have equal parity:
$$\Delta^{(3)}(N)-\Delta^{(3)}(N-2)=\tfrac s2\left[M(N-1)-2M(N)+M(N+1)\right]-\tfrac s2\left[M(N-3)-2M(N-2)+M(N-1)\right].$$
$M(N-1)$ cancels, and what is left is $s\left[M(N-2)-M(N)-\frac12M(N-3)+\frac12M(N+1)\right]=sR_n(N)$. The identity is exact and needs no assumption about the masses.

**Meaning.** A constant staggering of any size gives zero. A staggering that grows by $\beta$ per neutron gives $2\beta$. The smooth remainder is $(-1)^N\partial_N^3M$, one order higher than for $\Delta^{(3)}$.

{{weights:Roes}}

{{figure:Roes}}

{{example:Roes}}

{{steps:Roes}}

{{cases:Roes}}

**How to read it.** Positive means that the staggering is larger at $N$ than at $N-2$. A peak of $\Delta^{(3)}$ at a closure $N_c$ appears twice, positive at $N_c$ and negative at $N_c+2$. Both signals carry the same information.

**Sum rule.** Adding increments of one parity telescopes: $\sum_{j=1}^{m}R^{\mathrm{OES}}(N+2j)=\Delta^{(3)}(N+2m)-\Delta^{(3)}(N)$. The errors of the intermediate masses cancel as well.

# Shell gaps: $\delta_{2n}$ and $K$

## Two-neutron shell gap

$$\delta_{2n}(N)=S_{2n}(N)-S_{2n}(N+2)=M(N-2)-2M(N)+M(N+2).$$

{{weights:gap}}

**Derivation from levels.** For the unpaired levels above, at even $N=2n$, $S_{2n}(N)=-2e_n$ and $S_{2n}(N+2)=-2e_{n+1}$, so $\delta_{2n}=2(e_{n+1}-e_n)$. It is **twice** the spacing of single-particle levels. All three nuclei have equal parity, so a constant or linearly growing staggering cancels {{ref:Lunney2003}}.

**Smooth remainder.** $\delta_{2n}\simeq4\,\partial_N^2M$, several hundred keV up to 1 MeV. A value of this size is not yet a shell gap.

{{response:gap}}

{{figure:gap}}

{{example:gap}}

{{steps:gap}}

{{cases:gap}}

**How to read it.** A peak at even $N$ marks a closure. A negative value means that $S_{2n}$ rises with $N$, as at the onset of deformation. Reorientation or gain of deformation in one of the three nuclei also changes $\delta_{2n}$.

## Half-difference of the gap, $K$

$$K(N+\tfrac12)=R_n(N)+R_n(N+1)=\tfrac12\left[\delta_{2n}(N)-\delta_{2n}(N-1)\right].$$

{{weights:K}}

**Proof.** The kernel of $R_n(N)$ on $M(N-3)\dots M(N+1)$ is $(-\frac12,1,0,-1,\frac12)$. Shift it by one and add: on $M(N-3)\dots M(N+2)$ one finds $(-\frac12,\frac12,1,-1,-\frac12,\frac12)$. The right-hand side gives $\frac12$ times $(0,1,0,-2,0,1)-(1,0,-2,0,1,0)$, which is the same.

**Why it is useful.** The smooth remainder is $2\,\partial_N^3M$, some tens of keV instead of the several hundred keV of $\delta_{2n}$. Constant and linearly growing staggering cancel. What survives is a change of the gap.

{{response:K}}

{{figure:K}}

{{example:K}}

{{steps:K}}

{{cases:K}}

**How to read it.** Positive $K$ means that the gap increases from $N-1$ to $N$. A closure gives a positive value followed by a negative one, because $\delta_{2n}$ rises to its peak and falls again. The onset of deformation gives a valley followed by a ridge. The value belongs to the half-integer position $N+\frac12$.

# Average increment $\bar A$ and curvature $G_{\mathrm{OES}}$

## Parity-averaged increment

$$\bar A(N+\tfrac12)=\tfrac12\left[R^{\mathrm{OES}}(N)+R^{\mathrm{OES}}(N+1)\right].$$

{{weights:Abar}}

**Derivation.** Even and odd positions each have an increment. Their mean is the growth of the staggering common to both. With $R^{\mathrm{OES}}=(-1)^NR$ this is $\frac s2[R(N)-R(N+1)]$, the *difference* of two residuals, whereas $K$ is their *sum*. One more difference removes one more power of the background: the smooth remainder is $-\frac s2\,\partial_N^4M$.

**$K$ and $\bar A$ are orthogonal.** The six weights of $K$ are antisymmetric about $N-\frac12$, those of $\bar A$ symmetric. Hence $\sum_iw_i^Kw_i^{\bar A}=0$, and equal independent mass errors produce no correlation between them.

**Their covariance is still not zero.** Let $E$ be the increment at even and $O$ at odd $N$ of a neighbouring pair. For either order $K=E-O$ and $\bar A=\frac12(E+O)$, so
$$\mathrm{Cov}(K,\bar A)=\tfrac12\left[\mathrm{Var}(E)-\mathrm{Var}(O)\right].$$
A correlation between $K$ and $\bar A$ is a statement about the spreads at the two parities and nothing else.

{{response:Abar}}

{{figure:Abar}}

{{example:Abar}}

{{steps:Abar}}

{{cases:Abar}}

## Curvature

$$G_{\mathrm{OES}}(N_0)=\bar A(N_0+\tfrac52)-\bar A(N_0+\tfrac12)=\tfrac12\left[\delta_2^2\Delta^{(3)}(N_0)+\delta_2^2\Delta^{(3)}(N_0+1)\right],$$
with $\delta_2^2f(N)=f(N+2)-2f(N)+f(N-2)$.

{{weights:G}}

**Derivation.** $\bar A(N_0+\frac12)$ contains $\Delta^{(3)}(N_0)-\Delta^{(3)}(N_0-2)$ and the same for $N_0+1$. Subtracting it from the value two neutrons later gives a second difference of step two for each parity. For $\Delta(N)=\frac c2N^2$ each second difference is $4c$, so $G_{\mathrm{OES}}=4c$.

{{response:G}}

{{figure:G}}

{{example:G}}

{{steps:G}}

{{cases:G}}

**How to read it.** A negative value means that the staggering passes through a maximum. This is seen at the onset of deformation near $N=90$. The eight-mass window $N_0-3$ to $N_0+4$ also reacts to a closure anywhere inside it, so check the neighbourhood first.

# Across a closure: $T_n$ and window means

$$T_n(N_c)=\Delta^{(3)}(N_c+2)-\Delta^{(3)}(N_c-2)=R^{\mathrm{OES}}(N_c)+R^{\mathrm{OES}}(N_c+2).$$

{{weights:T}}

**Derivation.** Use the central identity twice. $\Delta^{(3)}(N_c)$ appears once with each sign and cancels, and so does the mass at the closure. $T_n$ is therefore blind to the height of the peak and compares the staggering below and above.

{{response:T}}

{{figure:T}}

{{example:T}}

{{steps:T}}

{{cases:T}}

**Window means.** The mean of four successive increments is also a difference of end points,
$$\tfrac14\sum_{j=0}^{3}R^{\mathrm{OES}}(a+j)=\tfrac14\left[\Delta^{(3)}(a+3)+\Delta^{(3)}(a+2)-\Delta^{(3)}(a-1)-\Delta^{(3)}(a-2)\right].$$
Taking such a window above and its mirror image below a closure gives the statement of the manuscript: the staggering one or two neutrons from the closure is smaller than five or six neutrons away, on both sides.

# Two directions: $C_\Delta$ and $C$

## Transverse contrast

$$C_{\Delta,n}(Z,N)=\Delta^{(3)}_n(Z,N)-\tfrac12\left[\Delta^{(3)}_n(Z-1,N)+\Delta^{(3)}_n(Z+1,N)\right].$$

{{weights:CD}}

**Derivation of the symmetric form.** In the $Z$ direction the combination is $-\frac12(1,-2,1)$. In the $N$ direction $\Delta^{(3)}$ is $\frac s2(1,-2,1)$. The product is
$$C_{\Delta,n}=-\frac{(-1)^N}{4}\,\delta_N^2\delta_Z^2M(Z,N),$$
a $3\times3$ pattern. It does not change when $N$ and $Z$ are exchanged, except for the sign factor. Therefore $C_{\Delta,n}=(-1)^{N+Z}C_{\Delta,p}$: the neutron and the proton contrast are the same quantity.

**What it sees.** A surface of the form $f(N)+g(Z)$ or $NZ$ gives zero, so ordinary pairing and shells of one kind cancel. Extra odd–odd binding $\varepsilon$ gives $-\varepsilon$ at odd $Z$ and $+\varepsilon$ at even $Z$. To check: at odd $Z$ and odd $N$ the centre is odd–odd with weight $+1$. At odd $Z$ and even $N$ the two neighbours at $N\pm1$ are odd–odd with weight $+\frac12$ each.

{{response:CD}}

{{figure:CD}}

{{example:CD}}

{{steps:CD}}

{{cases:CD}}

**How to read it.** At odd $Z$ a negative value means that the odd proton reduces the neutron staggering. This holds for almost all measured nuclei. Near $N=Z$ the cusp contributes too.

## Its change

$$C_n(Z,N)=C_{\Delta,n}(Z,N)-C_{\Delta,n}(Z,N-2)=R^{\mathrm{OES}}(Z,N)-\tfrac12\left[R^{\mathrm{OES}}(Z-1,N)+R^{\mathrm{OES}}(Z+1,N)\right].$$

{{weights:C}}

**Derivation.** Apply the central identity in each of the three chains. Twelve masses remain, because the masses at $N-1$ cancel in every chain.

{{response:C}}

{{figure:C}}

{{example:C}}

{{steps:C}}

{{cases:C}}

**How to read it.** Always give the starting value as well. For a negative $C_\Delta$, a positive $C$ means that the reduction becomes weaker.

# Proton–neutron interaction: $\delta V_{pn}$

## Two-step form

$$\delta V_{pn}(Z,N)=-\tfrac14\left[M(Z,N)-M(Z,N-2)-M(Z-2,N)+M(Z-2,N-2)\right].$$

{{weights:Vpn}}

**Derivation.** Consider the last two protons and the last two neutrons. $B(Z,N)-B(Z,N-2)$ is the binding of the last two neutrons in the presence of all protons. Subtract the same with two protons fewer. All interactions among neutrons and among protons cancel, and the interaction of the 2 protons with the 2 neutrons remains. There are four pairs, hence the factor $\frac14$ {{ref:Zhang1989}}. For a smooth surface it is $-\partial_N\partial_ZM$.

{{response:Vpn}}

{{figure:Vpn}}

{{example:Vpn}}

{{steps:Vpn}}

{{cases:Vpn}}

**How to read it.** The value is large when the last protons and neutrons occupy orbits with similar spatial distribution. Around $^{208}$Pb it is large when both numbers are below or both above the closures {{ref:Cakirli2005}}.

## One-step form

$$\delta V_{pn}^{1p1n}(Z,N)=-\left[M(Z,N)-M(Z,N-1)-M(Z-1,N)+M(Z-1,N-1)\right].$$

{{weights:V1}}

**Relation.** The two-step value is the mean of the four one-step values with corners inside the same square,
$$\delta V_{pn}(Z,N)=\tfrac14\sum_{i,j\in\{0,1\}}\delta V_{pn}^{1p1n}(Z-i,N-j).$$

**Why the two forms differ on the $N=Z$ line.** Insert the cusp $W|N-Z|$ and the odd–odd binding $\varepsilon$:

| Contribution | One step, odd–odd $N=Z$ | Two steps, any $N=Z$ |
|---|---|---|
| smooth part | $-\partial_N\partial_ZM$ | $-\partial_N\partial_ZM$ |
| cusp $W\lvert N-Z\rvert$ | $2W$ | $W$ |
| odd–odd binding $\varepsilon$ | $\varepsilon$ | $0$ |

For the cusp the central nucleus and the opposite corner have $N=Z$, and the other two corners have $|N-Z|=1$ or 2. One step gives $W+W$, and two steps give $\frac14(2W+2W)$. The one-step value of an odd–odd nucleus is therefore larger by $W+\varepsilon$ for reasons of definition. Published figures that show odd–odd nuclei with one step and even–even nuclei with two steps {{ref:Wang2024}} must be read with this in mind.

{{response:V1}}

{{figure:V1}}

{{example:V1}}

{{steps:V1}}

{{cases:V1}}

# Proton filters

Exchange the roles of $N$ and $Z$: every formula stays the same with $(-1)^Z$ in place of $(-1)^N$, isotonic chains in place of isotopic ones, and $M(^1\mathrm H)=7288.971$ keV in place of $M(n)$ in the separation energies. The Coulomb energy adds a smooth curvature $2a_cA^{-1/3}$ to $\partial_Z^2M$, so $\delta_{2p}$ has a larger offset than $\delta_{2n}$. $\delta V_{pn}$ is symmetric and has no separate proton form.

# Uncertainties

## Propagation

For independent masses $u_d^2=\sum_iw_i^2u_i^2$. With the covariance matrix $\Sigma$ of the evaluation
$$u_c^2=\sum_iw_i^2\Sigma_{ii}+2\sum_{i<j}w_iw_j\Sigma_{ij}.$$
Masses that were measured relative to each other are positively correlated. A filter subtracts them, so the true uncertainty is often smaller than $u_d$. If the covariances are unknown, the safe bound for any correlation is $\sum_i|w_i|u_i$.

## First combine, then square

Combine the weights of masses that occur several times before squaring. Otherwise the uncertainty is wrong. Example: $K$ has $\sum w^2=3$. Treating $R_n(N)$ and $R_n(N+1)$ as independent would give $2.5+2.5=5$, an overestimate by a factor 1.29. For $G_{\mathrm{OES}}$ the same mistake underestimates it.

## Two ways to write it

$1093.2\pm4.1$ keV and $1093.2(41)$ keV mean the same. The digits in parentheses refer to the last digits of the value. The manuscript exists in both forms. Model values carry no uncertainty of this kind. Their quality is judged by the rms deviation from measured values.

# Statistics used in the manuscript

## Even and odd positions scatter differently

Assume that the odd neutron adds a fluctuating energy $q$ to odd-$N$ nuclei, with variance $s_q^2$ and correlation $\rho_1$ between neighbouring odd nuclei and $\rho_2$ between next neighbours. Insert $M=q$ at odd $N$ and 0 at even $N$ into $R^{\mathrm{OES}}$:

- odd $N$: $O=q(N)-q(N-2)$, so $\mathrm{Var}(O)=2s_q^2(1-\rho_1)$,
- even $N$: $E=\frac12\left[q(N+1)-q(N-3)\right]$, so $\mathrm{Var}(E)=\frac12s_q^2(1-\rho_2)$.

The manuscript defines
$$D_{\mathrm{OES}}=\tfrac23\left[\mathrm{Var}(O)-\mathrm{Var}(E)\right]=s_q^2\left(1-\tfrac43\rho_1+\tfrac13\rho_2\right),\qquad Q_{\mathrm{OES}}=\mathrm{sgn}(D_{\mathrm{OES}})\sqrt{|D_{\mathrm{OES}}|}.$$
The factor $\frac23$ is chosen so that $Q_{\mathrm{OES}}=s_q$ for independent fluctuations, $\rho_1=\rho_2=0$.

**A test of independence.** Successive odd increments share one nucleus with opposite sign, $\mathrm{Cov}(O(N),O(N+2))=-s_q^2$. Independent $q$ would give a correlation of $-\frac12$ at odd $N$. The measured value is $-0.12$, so the fluctuations of neighbouring odd nuclei are correlated.

## Intervals

Neighbouring filter values share masses and are not independent. The manuscript therefore resamples **whole chains** (bootstrap): draw chains at random with replacement, recompute the quantity, repeat many times, and take the central 95%. When only a few chains exist (5 to 21 at the closures) this is too optimistic, and the $t$ interval of the chain means is used, $\bar x\pm t_{0.975,n-1}\,s_x/\sqrt n$. If several closures are tested together, the level is raised (Bonferroni) so that all intervals hold at the same time with at least 95%.

## Model scores

$$S_\mu=1-\frac{\langle(F_{\exp}-F_{\mathrm{model}})^2\rangle}{\mathrm{Var}(F_{\exp})}.$$
1 is perfect, 0 is as good as predicting the mean, and negative is worse than the mean.

## Local peak or dip

The maps of the appendix show $f(N)-\frac12\left[f(N-2)+f(N+2)\right]$. It compares a nucleus with its two neighbours of equal parity and only serves to find prominent points.

# The four mass models

| Model | Type | rms on measured masses (keV) |
|---|---|---|
| WS4 {{ref:WS4}} | macroscopic–microscopic, Woods–Saxon levels | 309 |
| HFB-27 {{ref:HFB27}} | self-consistent, Skyrme functional | 533 |
| FRDM-2012 {{ref:FRDM2012}} | macroscopic–microscopic, finite-range droplet | 614 |
| BSkG4 {{ref:BSkG4}} | self-consistent, Skyrme functional on a spatial grid | 632 |

A small mass rms does not guarantee correct filters. The errors of neighbouring nuclei may cancel or add. This is why each filter needs its own comparison, as in panel (d) of the figures.

# Five chains worked out completely

Each table gives all filters along one chain. Values in keV with one standard deviation. $K$ and $\bar A$ belong to $N+\frac12$. Read a table row by row and compare it with the comments below it.

{{chains}}

# How large are the effects?

## Typical amounts

The table uses all measured neutron filters with $Z\ge20$. "Near" means that a neutron closure 28, 50, 82 or 126 lies at most 2.5 neutrons from the center, "away" that it is at least five neutrons away. The columns give the median of the absolute value and the range that holds the central 90% of the values. The last column is the median uncertainty.

{{amounts}}

Three uses of this table:

- **Is my value unusual?** Compare it with the range "away". $\delta_{2n}=1300$ keV is ordinary for a light nucleus and a clear gap at $N=152$, so also compare with neighbors in the same chain.
- **Which filter is quiet?** Away from closures $\bar A$ has a small median, so a change of 100 keV already stands out.
- **Is the uncertainty a problem?** Its median is 5 to 15 keV, well below the signals near closures. It matters for the most exotic nuclei at the end of a chain.

## What precision is needed?

To see an effect of size $E$ at three standard deviations, the filter needs $\sigma_F=E/3$. If all its masses have the same uncertainty, each needs $\sigma_m=E/(3\sqrt{\sum w^2})$.

{{precision}}

If one mass dominates, only that one has to be improved: $\sigma_m\approx E/(3|w|)$ with its own weight $w$.

# How to interpret a signal

1. **Check the input.** Is any mass extrapolated? Which mass dominates the uncertainty?
2. **Look for a closure in the window.** $N=8$, 20, 28, 50, 82, 126, or 32, 34, 40 and 152 locally.
3. **Compare equal parity.** Never compare $\Delta^{(3)}$ at $N$ and $N+1$ and call the difference pairing.
4. **Use two filters.**

| Pattern | Likely origin |
|---|---|
| $\Delta^{(3)}$ and $\delta_{2n}$ peak at the same even $N$, $K$ changes from $+$ to $-$ | shell closure |
| $\delta_{2n}$ has a minimum, $K$ changes from $-$ to $+$, $\Delta^{(3)}$ has a maximum at odd $N$ | onset of deformation |
| $\bar A\ne0$ over several positions, $K\simeq0$ | staggering that changes gradually |
| $C_\Delta$ negative at odd $Z$ in all chains | odd-proton suppression |
| $\delta V_{pn}$ peaks at $N=Z$ | Wigner cusp |

5. **Compare with other data.** Charge radii, $2^+$ energies and spins distinguish deformation from pairing. Masses alone often cannot.

# Exercises with solutions

**1. $\Delta^{(3)}$ by hand.** Calculate $\Delta^{(3)}$ of $^{132}$Sn from the mass excesses of $^{131,132,133}$Sn. *Solution.* $N=82$ is even, so $\Delta^{(3)}=\frac12M(81)-M(82)+\frac12M(83)$, which gives {{val:D3,50,82}} keV.

**2. $R^{\mathrm{OES}}$ in two ways.** Show that $\Delta^{(3)}(83)-\Delta^{(3)}(81)$ in Sn equals $-R_n(83)$. *Solution.* $\Delta^{(3)}(81)=$ {{val:D3,50,81}} and $\Delta^{(3)}(83)=$ {{val:D3,50,83}}, so the difference is {{val:Roes,50,83}}. The residual is $R_n(83)=$ {{val:R,50,83}}. The uncertainty is not $\sqrt{u_1^2+u_2^2}$, because $^{132}$Sn occurs in both values and cancels.

**3. $K$ from two gaps.** In Sn, $\delta_{2n}(82)=$ {{val:gap,50,82}} and $\delta_{2n}(81)=$ {{val:gap,50,81}}. *Solution.* Half the difference is $K(82.5)=$ {{val:K,50,82}}.

**4. Prove that $\Delta^{(5)}$ removes cubic terms.** *Solution.* The weights $(1,-4,6,-4,1)$ are a fourth difference. For $M=N^3$ at $N=0$: $8-4+0+4-8=0$.

**5. Constant staggering in $\delta_{2n}$.** *Solution.* $N-2$, $N$, $N+2$ have equal parity, so each mass is shifted by the same amount, and $1-2+1=0$.

**6. Quadratic staggering.** Let $\Delta(N)=\frac c2N^2$. Find $\delta_{2n}$ at even and odd $N$. *Solution.* Only even $N$ is shifted: $-\frac c2\left[(N-2)^2-2N^2+(N+2)^2\right]=-4c$ at even $N$ and 0 at odd $N$. Then $K=\mp2c$, alternating.

**7. Two forms of $\delta V_{pn}$.** For $^{74}$Rb the one-step value is {{val:V1,37,37}} keV. Why is this not comparable with the two-step value of $^{76}$Sr, {{val:Vpn,38,38}} keV? *Solution.* See the table in the chapter on $\delta V_{pn}$: the cusp counts twice and the odd–odd binding once in the first value.

**8. Which mass to measure?** The largest term $w_iu_i$ decides. For $\delta_{2n}$ of $^{54}$Ca, {{val:gap,20,34}} keV, it is $^{56}$Ca.

# Calculating a filter yourself

**With the program.** In the folder `code`:

```
python "11 calculate one filter.py" K 50 82
python "11 calculate one filter.py" CD 51 83
```

It prints every mass, weight and product, the result with uncertainty, the AME2020 value and the four models.

**In a spreadsheet.** Put the mass excesses in A2:A7, their uncertainties in B2:B7 and the weights in C2:C7. The value is `=SUMPRODUCT(A2:A7;C2:C7)` and the uncertainty `=SQRT(SUMPRODUCT(B2:B7^2;C2:C7^2))`. Use commas instead of semicolons in an English-language Excel. All weights are in `weights of all filters.csv`.

**On the website.** The [Chart of Nuclides](https://users.jyu.fi/~zgexy/CoN_PT/) draws the filters for any chain and exports CSV files.

# Appendix A: all filters in one table {.unnumbered}

$s=(-1)^N$. "Constant OES" is the response to $\Delta=1$. "Slope" is the response to a staggering that grows by 1 per neutron. "Kink" is the largest response to a 1 MeV drop of $S_{2n}$. Several numbers belong to successive $N$, starting with even $N$.

{{table:all}}

# Appendix B: what was checked {.unnumbered}

The program `10 build book.py` stops if one of these statements fails. The first group uses exact fractions for both parities of $N$ and $Z$.

{{checks}}

# References {.unnumbered}

{{references}}
