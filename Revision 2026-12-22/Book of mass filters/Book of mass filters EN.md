---
title: "Book of mass filters"
subtitle: "Definitions, derivations, physical meaning and worked examples with AME2026"
author: "Companion to the manuscript on odd–even staggering, University of Jyväskylä"
date: "22 December 2026"
lang: en
---

# How to use this book

A mass filter is a small recipe: take a few neighbouring nuclear masses, multiply each by a fixed number, and add. The recipe is chosen so that the large, smooth part of the binding energy cancels and one piece of nuclear structure remains. This book explains every filter used in the manuscript, derives it step by step, shows what it does and does not see, and calculates one real example with AME2026 masses [1].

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

The smooth part follows the liquid-drop formula [2],
$$B=a_vA-a_sA^{2/3}-a_c\frac{Z(Z-1)}{A^{1/3}}-a_a\frac{(N-Z)^2}{A}+\dots$$
The second derivative along $N$ at fixed $Z$ sets the smooth offset of several filters. For the symmetry term, $N-Z=A-2Z$, so
$$\frac{(N-Z)^2}{A}=A-4Z+\frac{4Z^2}{A},\qquad \frac{\partial^2}{\partial N^2}\frac{(N-Z)^2}{A}=\frac{8Z^2}{A^3}.$$
The other terms follow from powers of $A$. With the five-term coefficients of the manuscript, $^{120}$Sn has

| Term | $\partial^2E/\partial N^2$ (keV) |
|---|---|
| symmetry $8a_aZ^2/A^3$ | 262.8 |
| surface $-\frac29a_sA^{-4/3}$ | -6.4 |
| Coulomb $\frac49a_cZ(Z-1)A^{-7/3}$ | 10.7 |

The sum is 267 keV, so $\delta_{2n}\simeq4\times267=1068$ keV, while AME2026 gives $602.8\pm2.2$ keV. The third derivative gives $K\simeq2\,\partial_N^3E=-13$ keV, while AME2026 gives $33.8\pm1.3$ keV.


The lesson is important: $\delta_{2n}$ has a large smooth offset that is not a shell gap, whereas the smooth part of $K$ is only some tens of keV.

## Pairing

Nucleons of one kind form pairs. A nucleus with an odd number lacks one pair and is less bound by about $\Delta$. In the mass excess this is
$$M_{\mathrm{stag}}(N)=-\Delta(N)\,\frac{1+(-1)^N}{2},$$
so nuclei with even $N$ lie lower by $\Delta$. This is the standard test surface of this book. In the BCS picture $\Delta$ is the energy needed to add an unpaired nucleon, about $12/\sqrt A$ MeV on average.

## Levels without pairing also stagger

Fill doubly degenerate levels $e_1<e_2<\dots$ with two neutrons each and no pairing. The energy is $E(2n)=2\sum_{i\le n}e_i$ and $E(2n+1)=E(2n)+e_{n+1}$. Insert this into $\Delta^{(3)}=\frac s2[E(N-1)-2E(N)+E(N+1)]$:

- **even $N=2n$:** $\frac12\left[-e_n+e_{n+1}\right]$, half the spacing at the Fermi level,
- **odd $N=2n+1$:** $-\frac12\left[E(2n)-2E(2n)-2e_{n+1}+E(2n)+2e_{n+1}\right]=0$.

Hence $\Delta^{(3)}$ at odd $N$ is closer to pairing, while at even $N$ it contains the level spacing as well [3] [4]. This is why the manuscript always compares positions of the same parity, two neutrons apart.

## A shell closure is a kink

After a closed shell the next neutrons are less bound. The simplest surface is
$$M_{\mathrm{kink}}(N)=\kappa\max(0,N-N_c).$$
With $\kappa=500$ keV, $S_{2n}$ drops by 1 MeV between $N_c$ and $N_c+2$.

## Deformation

When nuclei become deformed, binding is gained rapidly. $S_{2n}$ flattens or even rises with $N$. This happens near $N=60$ (Kr to Mo) and $N=90$ (Ba to Dy). $\delta_{2n}$ then has a minimum one neutron earlier, $-864.3\pm22.6$ keV in Zr at $N=59$ and $-542.1\pm2.1$ keV in Sm at $N=89$. $N=100$ is different: a deformed gap was proposed there, but the masses do not show it. $\delta_{2n}$ in Dy peaks at $N=98$ with $1169.7\pm1.7$ keV and is only $716.1\pm3.3$ keV at $N=100$. The numbers $N=104$ in Yb, $1142.3\pm0.0$ keV, and $N=108$ in W, $1150.3\pm1.9$ keV, are deformed gaps too. For the filters it is a smooth step in the slope, spread over several neutrons, with the opposite sign to a closure.

## $N=Z$ and odd–odd nuclei

Two effects involve protons and neutrons together. The Wigner energy adds binding close to $N=Z$, a cusp $W|N-Z|$ in the mass excess. An odd proton and an odd neutron attract each other, which gives an extra binding $\varepsilon$ in odd–odd nuclei, $M_{oo}=-\varepsilon$ when $N$ and $Z$ are both odd.

# Separation energies

## One neutron, $S_n$

$$S_n(N)=M(N-1)-M(N)+M(n),\qquad M(n)=8071.318\ \mathrm{keV}.$$

| Mass | $N-1$ | $N$ |
|---|---|---|
| Weight | $1$ | $-1$ |


**Derivation.** Removing a neutron changes the binding by $B(N)-B(N-1)$. Insert the definition of $B$: the hydrogen terms cancel and one neutron remains.

![Anatomy of $S_n$](figures/S1%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{132}$Sn | 50 | 82 | $1$ | $-76546.541\pm1.975$ | $-76546.541$ |
| $^{133}$Sn | 50 | 83 | $-1$ | $-70873.891\pm1.904$ | $70873.891$ |
| neutron | 0 | 1 | 1 | 8071.318 | 8071.318 |

The sum is $S_n(Z=50,N=83)=2398.7\pm2.7$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.




**Examples in one, two and three dimensions**\
![Examples of $S_n$](figures/examples%20S1%20EN.png){width=100%}

1. **Crossing $N=82$ in Sn.** $S_n$ is $7339.5\pm2.7$ keV in $^{132}$Sn and $2398.7\pm2.7$ keV in $^{133}$Sn. The 83rd neutron is bound by only one third as much as the 82nd. Half of this difference is $\Delta^{(3)}(82)=$ $2470.4\pm2.4$ keV.

2. **The ordinary zigzag.** Two neutrons earlier there is no closure, yet $S_n$ still jumps: $7608.0\pm2.2$ keV at $N=80$ and $5220.0\pm2.3$ keV at $N=81$. The difference is about $2\Delta$, because the 80th neutron completes a pair and the 81st does not.

3. **$^{40}$Ca, a closure on the $N=Z$ line.** $S_n$ falls from $15635.0\pm0.6$ to $8362.9\pm0.1$ keV. Two effects add up here, the closure at $N=20$ and the extra binding at $N=Z$. Masses along one chain cannot separate them.

4. **Weakly bound neutrons.** In $^{55}$Ca the last neutron is bound by $1602.3\pm160.7$ keV. The value is small and its relative uncertainty is 10%. Near the drip line the uncertainty of the mass often decides what can be said.


**How to read it.** $S_n$ is large for even $N$ and small for odd $N$, because an odd neutron is unpaired. Structure is hidden under this zigzag, so one goes on to $S_{2n}$.

## Two neutrons, $S_{2n}$

$$S_{2n}(N)=M(N-2)-M(N)+2M(n).$$

| Mass | $N-2$ | $N$ |
|---|---|---|
| Weight | $1$ | $-1$ |


**Derivation.** $S_{2n}(N)=S_n(N)+S_n(N-1)$. The step of two compares nuclei of equal parity, so a constant staggering cancels.

![Anatomy of $S_{2n}$](figures/S2%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{131}$Sn | 50 | 81 | $1$ | $-77278.343\pm1.903$ | $-77278.343$ |
| $^{133}$Sn | 50 | 83 | $-1$ | $-70873.891\pm1.904$ | $70873.891$ |
| neutron | 0 | 1 | 2 | 8071.318 | 16142.636 |

The sum is $S_{2n}(Z=50,N=83)=9738.2\pm2.7$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $S_n(\mathrm{Sn},83)=2398.7$, $S_n(\mathrm{Sn},82)=7339.5$ keV follows $$S_{2n}=S_n(N)+S_n(N-1)=9738.2\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $S_{2n}$](figures/examples%20S2%20EN.png){width=100%}

1. **Closure in Sn.** $S_{2n}$ falls from $12559.6\pm2.3$ at $N=82$ to $6029.9\pm3.7$ keV at $N=84$. The drop is the shell gap $\delta_{2n}(82)=$ $6529.7\pm5.2$ keV. Before the closure $S_{2n}$ fell by only $393.8\pm11.8$ keV between $N=80$ and 82.

2. **Onset of deformation in Zr.** $S_{2n}$ is $10822.6\pm10.5$ keV at $N=59$, $11233.6\pm11.7$ at 60 and $11687.0\pm13.4$ at 61. It rises although each added neutron should be less bound. The nucleus gains energy by becoming strongly deformed.

3. **The same in Sm, but weaker.** At $N=89$ $S_{2n}$ has a minimum of $13583.2\pm1.2$ keV and rises to $14125.3\pm1.2$ keV at $N=91$. The rise is about 0.5 MeV, compared with 0.9 MeV in Zr.

4. **Two gaps in one chain, Ca.** From $N=28$ to 30 $S_{2n}$ drops from $17229.72\pm0.02$ to $11507.0\pm1.6$ keV, and from $N=32$ to 34 from $10819.7\pm1.7$ to $6995.7\pm12.1$ keV. The second step shows the $N=32$ gap in Ca.


**How to read it.** $S_{2n}$ falls smoothly with $N$. A sudden drop marks a closure, a plateau or a rise marks the onset of deformation. The smooth part is $-2\,\partial_NM$ plus the constant.

# Odd–even staggering: $\Delta^{(3)}$, $\Delta^{(4)}$, $\Delta^{(5)}$

## Three points

$$\Delta^{(3)}_n(N)=\frac{(-1)^N}{2}\left[M(N-1)-2M(N)+M(N+1)\right]=\frac{(-1)^N}{2}\left[S_n(N)-S_n(N+1)\right].$$

| Mass | $N-1$ | $N$ | $N+1$ |
|---|---|---|---|
| Weight ($N$ even) | $1/2$ | $-1$ | $1/2$ |
| Weight ($N$ odd) | $-1/2$ | $1$ | $-1/2$ |


**Derivation.** Look for the smallest combination that (i) removes a straight line and (ii) returns $\Delta$ for a constant staggering. Condition (i) needs a second difference $(1,-2,1)$. Apply it to $M_{\mathrm{stag}}$: at even $N$ it gives $0-2(-\Delta)+0=2\Delta$, at odd $N$ it gives $-\Delta-0-\Delta=-2\Delta$. Multiplying by $(-1)^N/2$ gives $\Delta$ in both cases.

**Smooth remainder.** $\Delta^{(3)}\simeq\Delta+\frac{(-1)^N}{2}\,\partial_N^2M$. The second term alternates in sign. It is of the order of 100 keV in heavy nuclei.

| Test | Result |
|---|---|
| Number of masses | 3 |
| Constant staggering $\Delta=1$, at $N=60$–63 | 1 |
| Growing staggering $\Delta=N-60$, at $N=60$–63 | 0, 1, 2, 3 |
| Kink with a 1 MeV drop of $S_{2n}$, largest response (keV) | 250 (1 position) |
| Gain for equal independent mass errors, $\sqrt{\sum w^2}$ | 1.225 |
| Frequency response $\lvert H\rvert$ | $2\sin^2\frac k2$ |


![Anatomy of $\Delta^{(3)}_n$](figures/D3%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{132}$Sn | 50 | 82 | $-1/2$ | $-76546.541\pm1.975$ | $38273.270$ |
| $^{133}$Sn | 50 | 83 | $1$ | $-70873.891\pm1.904$ | $-70873.891$ |
| $^{134}$Sn | 50 | 84 | $-1/2$ | $-66433.759\pm3.167$ | $33216.880$ |

The sum is $\Delta^{(3)}_n(Z=50,N=83)=616.3\pm2.7$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $S_n(\mathrm{Sn},83)=2398.7$, $S_n(\mathrm{Sn},84)=3631.2$ keV follows $$\Delta^{(3)}_n=\tfrac{s}{2}\left[S_n(N)-S_n(N+1)\right]=616.3\ \mathrm{keV},\qquad s=(-1)^N.$$


**Examples in one, two and three dimensions**\
![Examples of $\Delta^{(3)}_n$](figures/examples%20D3%20EN.png){width=100%}

1. **Peak at a closure, $^{132}$Sn.** The values at $N=81$, 82 and 83 are $1059.7\pm2.2$, $2470.4\pm2.4$ and $616.3\pm2.7$ keV. The peak does not mean strong pairing. At even $N$ the filter contains half of the level spacing, which is large at the closure.

2. **Below and above the closure.** Compare the two odd positions: $1059.7\pm2.2$ keV below and $616.3\pm2.7$ keV above. The staggering drops by 40% across $N=82$ in Sn. Next to $N=82$ the odd values are the cleaner measure of pairing.

3. **One orbit left, $^{207}$Pb.** At $N=125$ the value is only $315.0\pm0.1$ keV, less than half of $677.5\pm0.2$ keV at $N=123$. Just below $N=126$ mainly one orbit with room for a single pair is still open, so pairs have few places to scatter into.

4. **Maximum in Sm.** The staggering reaches $1330.2\pm1.0$ keV at $N=89$ and falls to $534.8\pm6.5$ keV at $N=97$. The maximum marks the change of shape, and the fall reflects the low level density in the well-deformed nuclei.


**How to read it.** The value contains pairing, level spacing (even $N$) and curvature of the background. The high peak at a closure is mainly the level spacing and must not be read as strong pairing.

## Four points

$$\Delta^{(4)}_n(N)=\frac{(-1)^N}{4}\left[M(N+1)-3M(N)+3M(N-1)-M(N-2)\right].$$

| Mass | $N-2$ | $N-1$ | $N$ | $N+1$ |
|---|---|---|---|---|
| Weight ($N$ even) | $-1/4$ | $3/4$ | $-3/4$ | $1/4$ |
| Weight ($N$ odd) | $1/4$ | $-3/4$ | $3/4$ | $-1/4$ |


**Derivation.** Average two neighbouring three-point values, $\frac12[\Delta^{(3)}(N)+\Delta^{(3)}(N-1)]$. The factor $(-1)^N$ changes sign between them, so the second differences are subtracted and a third difference results. The smooth remainder falls to $\frac{(-1)^N}{4}\partial_N^3M$. The price is that even and odd positions are mixed, and the centre lies at $N-\frac12$.

| Test | Result |
|---|---|
| Number of masses | 4 |
| Constant staggering $\Delta=1$, at $N=60$–63 | 1 |
| Growing staggering $\Delta=N-60$, at $N=60$–63 | -1/2, 1/2, 3/2, 5/2 |
| Kink with a 1 MeV drop of $S_{2n}$, largest response (keV) | 125 (2 positions) |
| Gain for equal independent mass errors, $\sqrt{\sum w^2}$ | 1.118 |
| Frequency response $\lvert H\rvert$ | $2\lvert \sin^3\frac k2\rvert$ |


![Anatomy of $\Delta^{(4)}_n$](figures/D4%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{131}$Sn | 50 | 81 | $1/4$ | $-77278.343\pm1.903$ | $-19319.586$ |
| $^{132}$Sn | 50 | 82 | $-3/4$ | $-76546.541\pm1.975$ | $57409.906$ |
| $^{133}$Sn | 50 | 83 | $3/4$ | $-70873.891\pm1.904$ | $-53155.418$ |
| $^{134}$Sn | 50 | 84 | $-1/4$ | $-66433.759\pm3.167$ | $16608.440$ |

The sum is $\Delta^{(4)}_n(Z=50,N=83)=1543.3\pm2.3$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $\Delta^{(3)}_n(\mathrm{Sn},83)=616.3$, $\Delta^{(3)}_n(\mathrm{Sn},82)=2470.4$ keV follows $$\Delta^{(4)}_n=\tfrac12\left[\Delta^{(3)}(N)+\Delta^{(3)}(N-1)\right]=1543.3\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $\Delta^{(4)}_n$](figures/examples%20D4%20EN.png){width=100%}

1. **The closure is spread over two positions.** In Sn $\Delta^{(4)}$ is $1765.1\pm2.1$ at $N=82$ and $1543.3\pm2.3$ keV at $N=83$, whereas $\Delta^{(3)}$ has a single peak of $2470.4\pm2.4$ keV. The four-point filter averages the positions $N$ and $N-1$, so the peak is lower and wider.

2. **Away from the closure it is smoother.** At $N=79$, 80, 81 it gives $1209.5\pm8.9$, $1162.7\pm3.3$, $1126.9\pm1.8$ keV, an even decrease. $\Delta^{(3)}$ at the same places zigzags: $1131.3\pm6.0$, $1194.0\pm1.8$, $1059.7\pm2.2$ keV.

3. **A wide maximum in Sm.** $N=89$ and 90 give $1262.7\pm1.0$ and $1262.3\pm0.9$ keV, the same within 2 keV. The filter cannot tell at which $N$ the maximum lies, because it belongs to $N-\frac12$.


## Five points

$$\Delta^{(5)}_n(N)=-\frac{(-1)^N}{8}\left[M(N+2)-4M(N+1)+6M(N)-4M(N-1)+M(N-2)\right].$$

| Mass | $N-2$ | $N-1$ | $N$ | $N+1$ | $N+2$ |
|---|---|---|---|---|---|
| Weight ($N$ even) | $-1/8$ | $1/2$ | $-3/4$ | $1/2$ | $-1/8$ |
| Weight ($N$ odd) | $1/8$ | $-1/2$ | $3/4$ | $-1/2$ | $1/8$ |


**Derivation.** Average symmetrically, $\frac14[\Delta^{(3)}(N-1)+2\Delta^{(3)}(N)+\Delta^{(3)}(N+1)]$. The coefficients $(1,2,1)$ remove the alternating part, and a fourth difference results. The centre is again $N$.

| Test | Result |
|---|---|
| Number of masses | 5 |
| Constant staggering $\Delta=1$, at $N=60$–63 | 1 |
| Growing staggering $\Delta=N-60$, at $N=60$–63 | 0, 1, 2, 3 |
| Kink with a 1 MeV drop of $S_{2n}$, largest response (keV) | 125 (3 positions) |
| Gain for equal independent mass errors, $\sqrt{\sum w^2}$ | 1.046 |
| Frequency response $\lvert H\rvert$ | $2\sin^4\frac k2$ |


![Anatomy of $\Delta^{(5)}_n$](figures/D5%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{131}$Sn | 50 | 81 | $1/8$ | $-77278.343\pm1.903$ | $-9659.793$ |
| $^{132}$Sn | 50 | 82 | $-1/2$ | $-76546.541\pm1.975$ | $38273.270$ |
| $^{133}$Sn | 50 | 83 | $3/4$ | $-70873.891\pm1.904$ | $-53155.418$ |
| $^{134}$Sn | 50 | 84 | $-1/2$ | $-66433.759\pm3.167$ | $33216.880$ |
| $^{135}$Sn | 50 | 85 | $1/8$ | $-60632.253\pm3.074$ | $-7579.032$ |

The sum is $\Delta^{(5)}_n(Z=50,N=83)=1095.9\pm2.4$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $\Delta^{(3)}_n(\mathrm{Sn},82)=2470.4$, $\Delta^{(3)}_n(\mathrm{Sn},83)=616.3$, $\Delta^{(3)}_n(\mathrm{Sn},84)=680.7$ keV follows $$\Delta^{(5)}_n=\tfrac14\left[\Delta^{(3)}(N-1)+2\Delta^{(3)}(N)+\Delta^{(3)}(N+1)\right]=1095.9\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $\Delta^{(5)}_n$](figures/examples%20D5%20EN.png){width=100%}

1. **Smallest background, lowest resolution.** In Sn the closure gives $1654.2\pm2.0$ keV, two thirds of $\Delta^{(3)}$, and also raises both neighbors, $1446.0\pm1.9$ and $1095.9\pm2.4$ keV. Five masses always see a closure within two neutrons.

2. **A clear maximum in Sm.** $N=88$, 89, 90 give $1194.6\pm0.9$, $1262.5\pm0.9$, $1192.0\pm0.9$ keV. Nearly symmetric around $N=89$, this is the best picture of the average staggering.

3. **Pb below the closure.** The minimum of $585.4\pm0.1$ keV lies at $N=124$, two neutrons below the closure. In $\Delta^{(3)}$ the minimum is at $N=125$. Quote the filter whenever you quote a position.


**Which one to use?** $\Delta^{(5)}$ has the smallest background, $\Delta^{(3)}$ the best resolution and the clearest separation of even and odd $N$ [5]. The manuscript builds on $\Delta^{(3)}$ because the two parities carry different physics.

# Changes of the staggering: $R_n$ and $R^{\mathrm{OES}}_n$

## Residual of $S_{2n}$

$$R_n(N)=S_{2n}(N)-\tfrac12\left[S_{2n}(N-1)+S_{2n}(N+1)\right].$$

| Mass | $N-3$ | $N-2$ | $N$ | $N+1$ |
|---|---|---|---|---|
| Weight | $-1/2$ | $1$ | $-1$ | $1/2$ |


**Derivation of the weights.** Insert $S_{2n}(N)=M(N-2)-M(N)+2M(n)$. The neutron terms cancel:
$$R_n=M(N-2)-M(N)-\tfrac12\left[M(N-3)-M(N-1)\right]-\tfrac12\left[M(N-1)-M(N+1)\right].$$
The mass at $N-1$ appears twice with opposite sign and drops out. Four masses remain.

| Test | Result |
|---|---|
| Number of masses | 4 |
| Constant staggering $\Delta=1$, at $N=60$–63 | 0 |
| Growing staggering $\Delta=N-60$, at $N=60$–63 | 2, -2, 2, -2 |
| Kink with a 1 MeV drop of $S_{2n}$, largest response (keV) | 250 (2 positions) |
| Gain for equal independent mass errors, $\sqrt{\sum w^2}$ | 1.581 |
| Frequency response $\lvert H\rvert$ | $4\lvert \sin k\rvert \sin^2\frac k2$ |


![Anatomy of $R_n$](figures/R%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{130}$Sn | 50 | 80 | $-1/2$ | $-80129.621\pm1.209$ | $40064.810$ |
| $^{131}$Sn | 50 | 81 | $1$ | $-77278.343\pm1.903$ | $-77278.343$ |
| $^{133}$Sn | 50 | 83 | $-1$ | $-70873.891\pm1.904$ | $70873.891$ |
| $^{134}$Sn | 50 | 84 | $1/2$ | $-66433.759\pm3.167$ | $-33216.880$ |

The sum is $R_n(Z=50,N=83)=443.5\pm3.2$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $S_{2n}(\mathrm{Sn},83)=9738.2$, $S_{2n}(\mathrm{Sn},82)=12559.6$, $S_{2n}(\mathrm{Sn},84)=6029.9$ keV follows $$R_n=S_{2n}(N)-\tfrac12\left[S_{2n}(N-1)+S_{2n}(N+1)\right]=443.5\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $R_n$](figures/examples%20R%20EN.png){width=100%}

1. **Closure at $N=82$ in Sn.** $R_n$ is $1276.4\pm2.7$ at $N=82$ and $-1789.7\pm4.1$ keV at $N=84$. Both come from the same peak of $\Delta^{(3)}$. The value at 82 compares the peak with the staggering at 80, the value at 84 compares the peak with the staggering at 84.

2. **Three signals in Ca.** $N=28$ gives $843.1\pm0.1$, $N=30$ gives $-1630.8\pm1.6$ and $N=32$ gives $633.2\pm22.0$ keV. Plus, minus, plus: the peak at 28 rises and falls, then the peak at 32 rises.

3. **No signal beyond the closure.** At $N=85$ in Sn the value is $-5.4\pm15.1$ keV, zero within the uncertainty. The staggering at $N=85$ equals that at $N=83$.


## The central identity

$$\boxed{\,R^{\mathrm{OES}}_n(N)=(-1)^NR_n(N)=\Delta^{(3)}_n(N)-\Delta^{(3)}_n(N-2)\,}$$

**Proof.** Both three-point values have the same sign factor $s$, since $N$ and $N-2$ have equal parity:
$$\Delta^{(3)}(N)-\Delta^{(3)}(N-2)=\tfrac s2\left[M(N-1)-2M(N)+M(N+1)\right]-\tfrac s2\left[M(N-3)-2M(N-2)+M(N-1)\right].$$
$M(N-1)$ cancels, and what is left is $s\left[M(N-2)-M(N)-\frac12M(N-3)+\frac12M(N+1)\right]=sR_n(N)$. The identity is exact and needs no assumption about the masses.

**Meaning.** A constant staggering of any size gives zero. A staggering that grows by $\beta$ per neutron gives $2\beta$. The smooth remainder is $(-1)^N\partial_N^3M$, one order higher than for $\Delta^{(3)}$.

| Mass | $N-3$ | $N-2$ | $N$ | $N+1$ |
|---|---|---|---|---|
| Weight ($N$ even) | $-1/2$ | $1$ | $-1$ | $1/2$ |
| Weight ($N$ odd) | $1/2$ | $-1$ | $1$ | $-1/2$ |


![Anatomy of $R^{\mathrm{OES}}_n$](figures/Roes%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{130}$Sn | 50 | 80 | $1/2$ | $-80129.621\pm1.209$ | $-40064.810$ |
| $^{131}$Sn | 50 | 81 | $-1$ | $-77278.343\pm1.903$ | $77278.343$ |
| $^{133}$Sn | 50 | 83 | $1$ | $-70873.891\pm1.904$ | $-70873.891$ |
| $^{134}$Sn | 50 | 84 | $-1/2$ | $-66433.759\pm3.167$ | $33216.880$ |

The sum is $R^{\mathrm{OES}}_n(Z=50,N=83)=-443.5\pm3.2$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $\Delta^{(3)}_n(\mathrm{Sn},83)=616.3$, $\Delta^{(3)}_n(\mathrm{Sn},81)=1059.7$ keV follows $$R^{\mathrm{OES}}_n=\Delta^{(3)}(N)-\Delta^{(3)}(N-2)=-443.5\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $R^{\mathrm{OES}}_n$](figures/examples%20Roes%20EN.png){width=100%}

1. **Closure at $N=50$ in Zr.** The increment is $869.2\pm5.8$ at $N=50$ and $-1435.5\pm1.4$ keV at $N=52$. At $N=51$ it is $-602.9\pm3.9$ keV. This last value contains no peak: it is the real drop of the odd-$N$ staggering across the closure.

2. **Deformation shows at odd $N$.** In Zr $N=59$ gives $787.0\pm11.3$ and $N=61$ gives $-394.5\pm14.7$ keV. A closure peaks at even $N$, while the onset of deformation peaks at the odd position $N=59$. The parity of the position tells the two apart.

3. **Up and down in Sm.** $N=89$ gives $272.5\pm1.4$ and $N=91$ gives $-281.2\pm1.4$ keV. The two cancel almost exactly, so the odd-$N$ staggering at $N=91$ is back near its value at $N=87$.

4. **$N=126$ differs from $N=82$.** Just above the closure the increment is $316.5\pm0.5$ keV in Pb and $-443.5\pm3.2$ keV in Sn. The staggering grows across $N=126$ and shrinks across $N=82$.


**How to read it.** Positive means that the staggering is larger at $N$ than at $N-2$. A peak of $\Delta^{(3)}$ at a closure $N_c$ appears twice, positive at $N_c$ and negative at $N_c+2$. Both signals carry the same information.

**Sum rule.** Adding increments of one parity telescopes: $\sum_{j=1}^{m}R^{\mathrm{OES}}(N+2j)=\Delta^{(3)}(N+2m)-\Delta^{(3)}(N)$. The errors of the intermediate masses cancel as well.

# Shell gaps: $\delta_{2n}$ and $K$

## Two-neutron shell gap

$$\delta_{2n}(N)=S_{2n}(N)-S_{2n}(N+2)=M(N-2)-2M(N)+M(N+2).$$

| Mass | $N-2$ | $N$ | $N+2$ |
|---|---|---|---|
| Weight | $1$ | $-2$ | $1$ |


**Derivation from levels.** For the unpaired levels above, at even $N=2n$, $S_{2n}(N)=-2e_n$ and $S_{2n}(N+2)=-2e_{n+1}$, so $\delta_{2n}=2(e_{n+1}-e_n)$. It is **twice** the spacing of single-particle levels. All three nuclei have equal parity, so a constant or linearly growing staggering cancels [6].

**Smooth remainder.** $\delta_{2n}\simeq4\,\partial_N^2M$, several hundred keV up to 1 MeV. A value of this size is not yet a shell gap.

| Test | Result |
|---|---|
| Number of masses | 3 |
| Constant staggering $\Delta=1$, at $N=60$–63 | 0 |
| Growing staggering $\Delta=N-60$, at $N=60$–63 | 0 |
| Kink with a 1 MeV drop of $S_{2n}$, largest response (keV) | 1000 (3 positions) |
| Gain for equal independent mass errors, $\sqrt{\sum w^2}$ | 2.449 |
| Frequency response $\lvert H\rvert$ | $4\sin^2k$ |


![Anatomy of $\delta_{2n}$](figures/gap%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{130}$Sn | 50 | 80 | $1$ | $-80129.621\pm1.209$ | $-80129.621$ |
| $^{132}$Sn | 50 | 82 | $-2$ | $-76546.541\pm1.975$ | $153093.082$ |
| $^{134}$Sn | 50 | 84 | $1$ | $-66433.759\pm3.167$ | $-66433.759$ |

The sum is $\delta_{2n}(Z=50,N=82)=6529.7\pm5.2$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $S_{2n}(\mathrm{Sn},82)=12559.6$, $S_{2n}(\mathrm{Sn},84)=6029.9$ keV follows $$\delta_{2n}=S_{2n}(N)-S_{2n}(N+2)=6529.7\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $\delta_{2n}$](figures/examples%20gap%20EN.png){width=100%}

1. **Strongest at doubly magic nuclei.** At $N=82$ the gap is $4531.5\pm75.2$ in Cd, $6529.7\pm5.2$ in Sn, $5454.5\pm6.9$ in Te and $4049.6\pm3.5$ keV in Ce. It is largest where the protons are closed too. Part of the excess at $Z=50$ comes from correlation energies of the neighbors and not from a wider level spacing.

2. **Three neutron numbers in Ca.** $N=28$: $5722.7\pm1.6$ keV. $N=32$: $3824.0\pm12.3$ keV. $N=30$, between them: $687.3\pm3.2$ keV. The two gaps stand out by a factor of more than five.

3. **A gap that is local.** $N=32$ gives $3824.0\pm12.3$ in Ca, $2599.8\pm28.2$ in Ti and $1638.3\pm2.7$ keV in Cr. Four protons beyond $Z=20$ remove the signal.

4. **A gap that is lost.** At $N=20$ Ca has $9086.6\pm0.2$ keV and Mg only $1093.2\pm4.1$ keV. In $^{32}$Mg deformed configurations lie lower than the closed shell. This is the island of inversion.

5. **Negative values.** Zr at $N=59$ gives $-864.3\pm22.6$ and Sm at $N=89$ gives $-542.1\pm2.1$ keV. A negative shell gap is meaningless as a level spacing. It says that $S_{2n}$ rises.

6. **A deformed gap.** Fm at $N=152$ has $1348.1\pm11.6$ keV against $476.7\pm21.9$ keV at $N=148$. The gap is small, but it stands clearly above the smooth background of a few hundred keV.


**How to read it.** A peak at even $N$ marks a closure. A negative value means that $S_{2n}$ rises with $N$, as at the onset of deformation. Reorientation or gain of deformation in one of the three nuclei also changes $\delta_{2n}$.

## Half-difference of the gap, $K$

$$K(N+\tfrac12)=R_n(N)+R_n(N+1)=\tfrac12\left[\delta_{2n}(N)-\delta_{2n}(N-1)\right].$$

| Mass | $N-3$ | $N-2$ | $N-1$ | $N$ | $N+1$ | $N+2$ |
|---|---|---|---|---|---|---|
| Weight | $-1/2$ | $1/2$ | $1$ | $-1$ | $-1/2$ | $1/2$ |


**Proof.** The kernel of $R_n(N)$ on $M(N-3)\dots M(N+1)$ is $(-\frac12,1,0,-1,\frac12)$. Shift it by one and add: on $M(N-3)\dots M(N+2)$ one finds $(-\frac12,\frac12,1,-1,-\frac12,\frac12)$. The right-hand side gives $\frac12$ times $(0,1,0,-2,0,1)-(1,0,-2,0,1,0)$, which is the same.

**Why it is useful.** The smooth remainder is $2\,\partial_N^3M$, some tens of keV instead of the several hundred keV of $\delta_{2n}$. Constant and linearly growing staggering cancel. What survives is a change of the gap.

| Test | Result |
|---|---|
| Number of masses | 6 |
| Constant staggering $\Delta=1$, at $N=60$–63 | 0 |
| Growing staggering $\Delta=N-60$, at $N=60$–63 | 0 |
| Kink with a 1 MeV drop of $S_{2n}$, largest response (keV) | 250 (4 positions) |
| Gain for equal independent mass errors, $\sqrt{\sum w^2}$ | 1.732 |
| Frequency response $\lvert H\rvert$ | $4\sin^2k\,\lvert \sin\frac k2\rvert$ |


![Anatomy of $K_n$](figures/K%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{129}$Sn | 50 | 79 | $-1/2$ | $-80592.936\pm1.779$ | $40296.468$ |
| $^{130}$Sn | 50 | 80 | $1/2$ | $-80129.621\pm1.209$ | $-40064.810$ |
| $^{131}$Sn | 50 | 81 | $1$ | $-77278.343\pm1.903$ | $-77278.343$ |
| $^{132}$Sn | 50 | 82 | $-1$ | $-76546.541\pm1.975$ | $76546.541$ |
| $^{133}$Sn | 50 | 83 | $-1/2$ | $-70873.891\pm1.904$ | $35436.946$ |
| $^{134}$Sn | 50 | 84 | $1/2$ | $-66433.759\pm3.167$ | $-33216.880$ |

The sum is $K_n(Z=50,N+\tfrac12=82.5)=1719.9\pm3.5$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $\delta_{2n}(\mathrm{Sn},82)=6529.7$, $\delta_{2n}(\mathrm{Sn},81)=3089.9$ keV follows $$K_n=\tfrac12\left[\delta_{2n}(N)-\delta_{2n}(N-1)\right]=1719.9\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $K_n$](figures/examples%20K%20EN.png){width=100%}

1. **A closure gives plus, then minus.** In Pb $K(125.5)=$ $1407.2\pm0.2$ and $K(127.5)=$ $-1356.7\pm0.5$ keV. The gap rises to its peak at $N=126$ and falls again. The two values are almost equal and opposite.

2. **Deformation gives minus, then plus.** In Sm $K(89.5)=$ $-273.4\pm1.5$ and $K(90.5)=$ $280.3\pm1.5$ keV. The gap first falls to its negative minimum at $N=89$ and then recovers.

3. **The strongest onset, Zr.** $K(58.5)=$ $-922.4\pm10.8$ and $K(61.5)=$ $507.0\pm14.9$ keV. The change is three times as large as in Sm and extends over five neutrons.

4. **Reading one number.** $K(88.5)=$ $-212.3\pm1.6$ keV in Sm means that $\delta_{2n}$ decreases by twice this amount, from $429.4\pm2.3$ keV at $N=87$ to $4.8\pm2.2$ keV at $N=88$.


**How to read it.** Positive $K$ means that the gap increases from $N-1$ to $N$. A closure gives a positive value followed by a negative one, because $\delta_{2n}$ rises to its peak and falls again. The onset of deformation gives a valley followed by a ridge. The value belongs to the half-integer position $N+\frac12$.

# Average increment $\bar A$ and curvature $G_{\mathrm{OES}}$

## Parity-averaged increment

$$\bar A(N+\tfrac12)=\tfrac12\left[R^{\mathrm{OES}}(N)+R^{\mathrm{OES}}(N+1)\right].$$

| Mass | $N-3$ | $N-2$ | $N-1$ | $N$ | $N+1$ | $N+2$ |
|---|---|---|---|---|---|---|
| Weight ($N$ even) | $-1/4$ | $3/4$ | $-1/2$ | $-1/2$ | $3/4$ | $-1/4$ |
| Weight ($N$ odd) | $1/4$ | $-3/4$ | $1/2$ | $1/2$ | $-3/4$ | $1/4$ |


**Derivation.** Even and odd positions each have an increment. Their mean is the growth of the staggering common to both. With $R^{\mathrm{OES}}=(-1)^NR$ this is $\frac s2[R(N)-R(N+1)]$, the *difference* of two residuals, whereas $K$ is their *sum*. One more difference removes one more power of the background: the smooth remainder is $-\frac s2\,\partial_N^4M$.

**$K$ and $\bar A$ are orthogonal.** The six weights of $K$ are antisymmetric about $N-\frac12$, those of $\bar A$ symmetric. Hence $\sum_iw_i^Kw_i^{\bar A}=0$, and equal independent mass errors produce no correlation between them.

**Their covariance is still not zero.** Let $E$ be the increment at even and $O$ at odd $N$ of a neighbouring pair. For either order $K=E-O$ and $\bar A=\frac12(E+O)$, so
$$\mathrm{Cov}(K,\bar A)=\tfrac12\left[\mathrm{Var}(E)-\mathrm{Var}(O)\right].$$
A correlation between $K$ and $\bar A$ is a statement about the spreads at the two parities and nothing else.

| Test | Result |
|---|---|
| Number of masses | 6 |
| Constant staggering $\Delta=1$, at $N=60$–63 | 0 |
| Growing staggering $\Delta=N-60$, at $N=60$–63 | 2 |
| Kink with a 1 MeV drop of $S_{2n}$, largest response (keV) | 125 (4 positions) |
| Gain for equal independent mass errors, $\sqrt{\sum w^2}$ | 1.323 |
| Frequency response $\lvert H\rvert$ | $4\lvert \sin k\,\sin^3\frac k2\rvert$ |


![Anatomy of $\bar A_n$](figures/Abar%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{129}$Sn | 50 | 79 | $-1/4$ | $-80592.936\pm1.779$ | $20148.234$ |
| $^{130}$Sn | 50 | 80 | $3/4$ | $-80129.621\pm1.209$ | $-60097.216$ |
| $^{131}$Sn | 50 | 81 | $-1/2$ | $-77278.343\pm1.903$ | $38639.171$ |
| $^{132}$Sn | 50 | 82 | $-1/2$ | $-76546.541\pm1.975$ | $38273.270$ |
| $^{133}$Sn | 50 | 83 | $3/4$ | $-70873.891\pm1.904$ | $-53155.418$ |
| $^{134}$Sn | 50 | 84 | $-1/4$ | $-66433.759\pm3.167$ | $16608.440$ |

The sum is $\bar A_n(Z=50,N+\tfrac12=82.5)=416.5\pm2.4$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $R^{\mathrm{OES}}_n(\mathrm{Sn},82)=1276.4$, $R^{\mathrm{OES}}_n(\mathrm{Sn},83)=-443.5$ keV follows $$\bar A_n=\tfrac12\left[R^{\mathrm{OES}}(N)+R^{\mathrm{OES}}(N+1)\right]=416.5\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $\bar A_n$](figures/examples%20Abar%20EN.png){width=100%}

1. **The maximum in Gd.** $\bar A(89.5)=$ $168.2\pm2.8$ and $\bar A(90.5)=$ $-107.3\pm1.3$ keV. The mean staggering still grows at 89.5 and already shrinks one neutron later, so it peaks near $N=90$.

2. **A slow change in Sn.** $\bar A$ is $147.0\pm0.2$ at 67.5, $28.8\pm0.9$ at 70.5 and $-50.6\pm2.4$ keV at 74.5. It passes zero near $N=71$. The staggering grows up to there and then declines gently, by about 25 keV per neutron at $N=74$.

3. **From value to slope.** $\bar A$ is the growth over **two** neutrons. In Sm $\bar A(92.5)=$ $-223.9\pm2.3$ keV therefore means a decrease of about 110 keV per neutron.

4. **A closure is not removed.** Sn gives $602.4\pm3.7$ keV at 81.5 and $-1116.6\pm3.2$ keV at 83.5. These are effects of the peak at $N=82$. Use $\bar A$ at least three neutrons away from a closure.


## Curvature

$$G_{\mathrm{OES}}(N_0)=\bar A(N_0+\tfrac52)-\bar A(N_0+\tfrac12)=\tfrac12\left[\delta_2^2\Delta^{(3)}(N_0)+\delta_2^2\Delta^{(3)}(N_0+1)\right],$$
with $\delta_2^2f(N)=f(N+2)-2f(N)+f(N-2)$.

| Mass | $N-3$ | $N-2$ | $N-1$ | $N$ | $N+1$ | $N+2$ | $N+3$ | $N+4$ |
|---|---|---|---|---|---|---|---|---|
| Weight ($N$ even) | $1/4$ | $-3/4$ | $1/4$ | $5/4$ | $-5/4$ | $-1/4$ | $3/4$ | $-1/4$ |
| Weight ($N$ odd) | $-1/4$ | $3/4$ | $-1/4$ | $-5/4$ | $5/4$ | $1/4$ | $-3/4$ | $1/4$ |


**Derivation.** $\bar A(N_0+\frac12)$ contains $\Delta^{(3)}(N_0)-\Delta^{(3)}(N_0-2)$ and the same for $N_0+1$. Subtracting it from the value two neutrons later gives a second difference of step two for each parity. For $\Delta(N)=\frac c2N^2$ each second difference is $4c$, so $G_{\mathrm{OES}}=4c$.

| Test | Result |
|---|---|
| Number of masses | 8 |
| Constant staggering $\Delta=1$, at $N=60$–63 | 0 |
| Growing staggering $\Delta=N-60$, at $N=60$–63 | 0 |
| Kink with a 1 MeV drop of $S_{2n}$, largest response (keV) | -250 (6 positions) |
| Gain for equal independent mass errors, $\sqrt{\sum w^2}$ | 2.121 |
| Frequency response $\lvert H\rvert$ | $8\sin^2k\,\lvert \sin^3\frac k2\rvert$ |


![Anatomy of $G_{\mathrm{OES}}$](figures/G%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{148}$Sm | 62 | 86 | $-1/4$ | $-79337.856\pm1.054$ | $19834.464$ |
| $^{149}$Sm | 62 | 87 | $3/4$ | $-77137.893\pm0.915$ | $-57853.420$ |
| $^{150}$Sm | 62 | 88 | $-1/4$ | $-77053.350\pm0.852$ | $19263.338$ |
| $^{151}$Sm | 62 | 89 | $-5/4$ | $-74578.468\pm0.851$ | $93223.085$ |
| $^{152}$Sm | 62 | 90 | $5/4$ | $-74764.083\pm0.827$ | $-93455.104$ |
| $^{153}$Sm | 62 | 91 | $1/4$ | $-72561.167\pm0.837$ | $-18140.292$ |
| $^{154}$Sm | 62 | 92 | $-3/4$ | $-72456.400\pm1.081$ | $54342.300$ |
| $^{155}$Sm | 62 | 93 | $1/4$ | $-70192.048\pm1.107$ | $-17548.012$ |

The sum is $G_{\mathrm{OES}}(Z=62,N_0=89)=-333.6\pm1.9$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $\bar A_n(\mathrm{Sm},91.5)=-197.8$, $\bar A_n(\mathrm{Sm},89.5)=135.8$ keV follows $$G_{\mathrm{OES}}=\bar A(N_0+\tfrac52)-\bar A(N_0+\tfrac12)=-333.6\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $G_{\mathrm{OES}}$](figures/examples%20G%20EN.png){width=100%}

1. **Downward curvature in Sm.** $G_{\mathrm{OES}}$ is $-307.4\pm1.9$ at $N_0=88$ and $-333.6\pm1.9$ keV at $N_0=89$. The growth of the staggering changes from $\bar A(89.5)=$ $135.8\pm1.2$ to $\bar A(91.5)=$ $-197.8\pm1.2$ keV, and $G$ is this difference.

2. **No curvature minimum in Ba.** At $N_0=89$ Ba gives $143.3\pm10.3$ keV, a positive value. Six protons fewer, and the sharp maximum is gone.

3. **A gentle maximum in Sn.** At $N_0=69$ the value is $-92.6\pm1.7$ keV and at $N_0=72$ $-8.5\pm3.3$ keV. The staggering is curved, but less than a third as strongly as in Sm.

4. **Do not interpret this one.** $N_0=81$ in Sn gives $-1719.0\pm5.3$ keV. The window runs from $N=78$ to 85 and contains the closure, so the value measures the shell gap and not pairing.


**How to read it.** A negative value means that the staggering passes through a maximum. This is seen at the onset of deformation near $N=90$. The eight-mass window $N_0-3$ to $N_0+4$ also reacts to a closure anywhere inside it, so check the neighbourhood first.

# Across a closure: $T_n$ and window means

$$T_n(N_c)=\Delta^{(3)}(N_c+2)-\Delta^{(3)}(N_c-2)=R^{\mathrm{OES}}(N_c)+R^{\mathrm{OES}}(N_c+2).$$

| Mass | $N-3$ | $N-2$ | $N-1$ | $N+1$ | $N+2$ | $N+3$ |
|---|---|---|---|---|---|---|
| Weight ($N$ even) | $-1/2$ | $1$ | $-1/2$ | $1/2$ | $-1$ | $1/2$ |
| Weight ($N$ odd) | $1/2$ | $-1$ | $1/2$ | $-1/2$ | $1$ | $-1/2$ |


**Derivation.** Use the central identity twice. $\Delta^{(3)}(N_c)$ appears once with each sign and cancels, and so does the mass at the closure. $T_n$ is therefore blind to the height of the peak and compares the staggering below and above.

| Test | Result |
|---|---|
| Number of masses | 6 |
| Constant staggering $\Delta=1$, at $N=60$–63 | 0 |
| Growing staggering $\Delta=N-60$, at $N=60$–63 | 4 |
| Kink with a 1 MeV drop of $S_{2n}$, largest response (keV) | 250 (2 positions) |
| Gain for equal independent mass errors, $\sqrt{\sum w^2}$ | 1.732 |
| Frequency response $\lvert H\rvert$ | $4\sin^2\frac k2\,\lvert \sin2k\rvert$ |


![Anatomy of $T_n$](figures/T%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{129}$Sn | 50 | 79 | $-1/2$ | $-80592.936\pm1.779$ | $40296.468$ |
| $^{130}$Sn | 50 | 80 | $1$ | $-80129.621\pm1.209$ | $-80129.621$ |
| $^{131}$Sn | 50 | 81 | $-1/2$ | $-77278.343\pm1.903$ | $38639.171$ |
| $^{133}$Sn | 50 | 83 | $1/2$ | $-70873.891\pm1.904$ | $-35436.946$ |
| $^{134}$Sn | 50 | 84 | $-1$ | $-66433.759\pm3.167$ | $66433.759$ |
| $^{135}$Sn | 50 | 85 | $1/2$ | $-60632.253\pm3.074$ | $-30316.126$ |

The sum is $T_n(Z=50,M=82)=-513.3\pm4.1$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $\Delta^{(3)}_n(\mathrm{Sn},84)=680.7$, $\Delta^{(3)}_n(\mathrm{Sn},80)=1194.0$ keV follows $$T_n=\Delta^{(3)}(M+2)-\Delta^{(3)}(M-2)=-513.3\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $T_n$](figures/examples%20T%20EN.png){width=100%}

1. **Large drop near $Z=50$.** At $M=82$ $T_n$ is $-513.3\pm4.1$ in Sn, $-596.4\pm8.5$ in Sb and $-113.0\pm3.0$ keV in Ce. The staggering is smaller above the closure, and most strongly so near $Z=50$.

2. **$N=126$: the sign depends on $Z$.** Pb gives $4.5\pm0.8$, Bi $-207.1\pm4.5$ and Po $116.8\pm3.8$ keV. In Pb the staggering is equal on both sides within 5 keV, in Bi smaller above and in Po larger above.

3. **A trap at $M=28$.** Fe gives $-988.7\pm1.0$ keV, seven times as much as Cr with $-133.4\pm1.1$ keV. The lower triplet is centered on $^{52}$Fe, a nucleus with $N=Z$. The extra binding at $N=Z$ causes the large value, not the closure.


**Window means.** The mean of four successive increments is also a difference of end points,
$$\tfrac14\sum_{j=0}^{3}R^{\mathrm{OES}}(a+j)=\tfrac14\left[\Delta^{(3)}(a+3)+\Delta^{(3)}(a+2)-\Delta^{(3)}(a-1)-\Delta^{(3)}(a-2)\right].$$
Taking such a window above and its mirror image below a closure gives the statement of the manuscript: the staggering one or two neutrons from the closure is smaller than five or six neutrons away, on both sides.

# Two directions: $C_\Delta$ and $C$

## Transverse contrast

$$C_{\Delta,n}(Z,N)=\Delta^{(3)}_n(Z,N)-\tfrac12\left[\Delta^{(3)}_n(Z-1,N)+\Delta^{(3)}_n(Z+1,N)\right].$$

| | $N-1$ | $N$ | $N+1$ |
|---|---|---|---|
| $Z+1$ | $-1/4$ | $1/2$ | $-1/4$ |
| $Z$ | $1/2$ | $-1$ | $1/2$ |
| $Z-1$ | $-1/4$ | $1/2$ | $-1/4$ |

The table holds for even $N$. All signs are reversed for odd $N$.


**Derivation of the symmetric form.** In the $Z$ direction the combination is $-\frac12(1,-2,1)$. In the $N$ direction $\Delta^{(3)}$ is $\frac s2(1,-2,1)$. The product is
$$C_{\Delta,n}=-\frac{(-1)^N}{4}\,\delta_N^2\delta_Z^2M(Z,N),$$
a $3\times3$ pattern. It does not change when $N$ and $Z$ are exchanged, except for the sign factor. Therefore $C_{\Delta,n}=(-1)^{N+Z}C_{\Delta,p}$: the neutron and the proton contrast are the same quantity.

**What it sees.** A surface of the form $f(N)+g(Z)$ or $NZ$ gives zero, so ordinary pairing and shells of one kind cancel. Extra odd–odd binding $\varepsilon$ gives $-\varepsilon$ at odd $Z$ and $+\varepsilon$ at even $Z$. To check: at odd $Z$ and odd $N$ the centre is odd–odd with weight $+1$. At odd $Z$ and even $N$ the two neighbours at $N\pm1$ are odd–odd with weight $+\frac12$ each.

| Test | Result |
|---|---|
| Number of masses | 9 |
| Constant staggering $\Delta=1$, at $N=60$–63 | 0 |
| Growing staggering $\Delta=N-60$, at $N=60$–63 | 0 |
| Kink with a 1 MeV drop of $S_{2n}$, largest response (keV) | 0 (0 positions) |
| Gain for equal independent mass errors, $\sqrt{\sum w^2}$ | 1.500 |
| Frequency response $\lvert H\rvert$ | $4\sin^2\frac{k_N}2\sin^2\frac{k_Z}2$ |


![Anatomy of $C_{\Delta,n}$](figures/CD%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{132}$Sn | 50 | 82 | $1/4$ | $-76546.541\pm1.975$ | $-19136.635$ |
| $^{133}$Sn | 50 | 83 | $-1/2$ | $-70873.891\pm1.904$ | $35436.946$ |
| $^{134}$Sn | 50 | 84 | $1/4$ | $-66433.759\pm3.167$ | $-16608.440$ |
| $^{133}$Sb | 51 | 82 | $-1/2$ | $-78920.892\pm1.071$ | $39460.446$ |
| $^{134}$Sb | 51 | 83 | $1$ | $-74019.005\pm3.074$ | $-74019.005$ |
| $^{135}$Sb | 51 | 84 | $-1/2$ | $-69690.333\pm2.640$ | $34845.166$ |
| $^{134}$Te | 52 | 82 | $1/4$ | $-82533.754\pm2.746$ | $-20633.439$ |
| $^{135}$Te | 52 | 83 | $-1/2$ | $-77728.791\pm1.722$ | $38864.395$ |
| $^{136}$Te | 52 | 84 | $1/4$ | $-74424.836\pm2.288$ | $-18606.209$ |

The sum is $C_{\Delta,n}(Z=51,N=83)=-396.8\pm3.8$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $\Delta^{(3)}_n(\mathrm{Sb},83)=286.6$, $\Delta^{(3)}_n(\mathrm{Sn},83)=616.3$, $\Delta^{(3)}_n(\mathrm{Te},83)=750.5$ keV follows $$C_{\Delta,n}=\Delta^{(3)}(Z,N)-\tfrac12\left[\Delta^{(3)}(Z-1,N)+\Delta^{(3)}(Z+1,N)\right]=-396.8\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $C_{\Delta,n}$](figures/examples%20CD%20EN.png){width=100%}

1. **Odd and even $Z$.** At $N=82$ Sn ($Z=50$) gives $487.6\pm8.5$ and Sb ($Z=51$) $-242.1\pm2.7$ keV. The signs alternate with $Z$, because the odd proton reduces the neutron staggering in Sb, and Sn is compared with its two odd neighbors.

2. **Strongest just beyond the core, Bi.** From $N=125$ to 127 the value jumps from $-43.7\pm2.4$ to $-415.1\pm1.0$ keV. One proton and one neutron outside $^{208}$Pb attract each other strongly.

3. **The opposite in Tl.** With one proton hole the value changes from $-246.3\pm2.7$ to $-61.4\pm5.8$ keV. A proton hole and a neutron particle interact weakly.

4. **How strong is the reduction?.** In Sb at $N=83$ the staggering is $286.6\pm3.4$ keV. In Sn and Te it is $616.3\pm2.7$ and $750.5\pm2.5$ keV. The difference from their mean is $C_\Delta=$ $-396.8\pm3.8$ keV, so the odd proton removes more than half of the staggering.


**How to read it.** At odd $Z$ a negative value means that the odd proton reduces the neutron staggering. This holds for almost all measured nuclei. Near $N=Z$ the cusp contributes too.

## Its change

$$C_n(Z,N)=C_{\Delta,n}(Z,N)-C_{\Delta,n}(Z,N-2)=R^{\mathrm{OES}}(Z,N)-\tfrac12\left[R^{\mathrm{OES}}(Z-1,N)+R^{\mathrm{OES}}(Z+1,N)\right].$$

| | $N-3$ | $N-2$ | $N$ | $N+1$ |
|---|---|---|---|---|
| $Z+1$ | $1/4$ | $-1/2$ | $1/2$ | $-1/4$ |
| $Z$ | $-1/2$ | $1$ | $-1$ | $1/2$ |
| $Z-1$ | $1/4$ | $-1/2$ | $1/2$ | $-1/4$ |

The table holds for even $N$. All signs are reversed for odd $N$.


**Derivation.** Apply the central identity in each of the three chains. Twelve masses remain, because the masses at $N-1$ cancel in every chain.

| Test | Result |
|---|---|
| Number of masses | 12 |
| Constant staggering $\Delta=1$, at $N=60$–63 | 0 |
| Growing staggering $\Delta=N-60$, at $N=60$–63 | 0 |
| Kink with a 1 MeV drop of $S_{2n}$, largest response (keV) | 0 (0 positions) |
| Gain for equal independent mass errors, $\sqrt{\sum w^2}$ | 1.936 |
| Frequency response $\lvert H\rvert$ | $8\lvert \sin k_N\rvert \sin^2\frac{k_N}2\sin^2\frac{k_Z}2$ |


![Anatomy of $C_n$](figures/C%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{130}$Sn | 50 | 80 | $-1/4$ | $-80129.621\pm1.209$ | $20032.405$ |
| $^{131}$Sn | 50 | 81 | $1/2$ | $-77278.343\pm1.903$ | $-38639.171$ |
| $^{133}$Sn | 50 | 83 | $-1/2$ | $-70873.891\pm1.904$ | $35436.946$ |
| $^{134}$Sn | 50 | 84 | $1/4$ | $-66433.759\pm3.167$ | $-16608.440$ |
| $^{131}$Sb | 51 | 80 | $1/2$ | $-81982.334\pm2.073$ | $-40991.167$ |
| $^{132}$Sb | 51 | 81 | $-1$ | $-79633.743\pm0.827$ | $79633.743$ |
| $^{134}$Sb | 51 | 83 | $1$ | $-74019.005\pm3.074$ | $-74019.005$ |
| $^{135}$Sb | 51 | 84 | $-1/2$ | $-69690.333\pm2.640$ | $34845.166$ |
| $^{132}$Te | 52 | 80 | $-1/4$ | $-85188.198\pm3.486$ | $21297.050$ |
| $^{133}$Te | 52 | 81 | $1/2$ | $-82933.064\pm0.527$ | $-41466.532$ |
| $^{135}$Te | 52 | 83 | $-1/2$ | $-77728.791\pm1.722$ | $38864.395$ |
| $^{136}$Te | 52 | 84 | $1/4$ | $-74424.836\pm2.288$ | $-18606.209$ |

The sum is $C_n(Z=51,N=83)=-220.8\pm4.2$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $C_{\Delta,n}(\mathrm{Sb},83)=-396.8$, $C_{\Delta,n}(\mathrm{Sb},81)=-176.0$ keV follows $$C_n=C_\Delta(N)-C_\Delta(N-2)=-220.8\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $C_n$](figures/examples%20C%20EN.png){width=100%}

1. **Bi across $N=126$.** $C_n(127)=$ $-371.4\pm2.6$ keV. The contrast becomes more negative by this amount between $N=125$ and 127. Later $C_n$ is positive, $124.9\pm1.7$ and $155.2\pm12.1$ keV: the contrast returns toward its usual size.

2. **Sb across $N=82$.** $C_n(83)=$ $-220.8\pm4.2$ keV, and at $N=86$ $115.1\pm37.4$ keV. The first value is certain at more than 50 standard deviations, the second at three. The mass of $^{138}$Sb limits it.

3. **The largest value, $^{68}$As.** $C_n$ is $1169.9\pm26.8$ keV at $N=35$. The nucleus lies at $N-Z=2$ and the filter uses masses down to $N=32$, across the $N=Z$ line. The value contains the cusp and cannot be read as a change of pairing.


**How to read it.** Always give the starting value as well. For a negative $C_\Delta$, a positive $C$ means that the reduction becomes weaker.

# Proton–neutron interaction: $\delta V_{pn}$

## Two-step form

$$\delta V_{pn}(Z,N)=-\tfrac14\left[M(Z,N)-M(Z,N-2)-M(Z-2,N)+M(Z-2,N-2)\right].$$

| | $N-2$ | $N$ |
|---|---|---|
| $Z$ | $1/4$ | $-1/4$ |
| $Z-2$ | $-1/4$ | $1/4$ |


**Derivation.** Consider the last two protons and the last two neutrons. $B(Z,N)-B(Z,N-2)$ is the binding of the last two neutrons in the presence of all protons. Subtract the same with two protons fewer. All interactions among neutrons and among protons cancel, and the interaction of the 2 protons with the 2 neutrons remains. There are four pairs, hence the factor $\frac14$ [7]. For a smooth surface it is $-\partial_N\partial_ZM$.

| Test | Result |
|---|---|
| Number of masses | 4 |
| Constant staggering $\Delta=1$, at $N=60$–63 | 0 |
| Growing staggering $\Delta=N-60$, at $N=60$–63 | 0 |
| Kink with a 1 MeV drop of $S_{2n}$, largest response (keV) | 0 (0 positions) |
| Gain for equal independent mass errors, $\sqrt{\sum w^2}$ | 0.500 |
| Frequency response $\lvert H\rvert$ | $\lvert \sin k_N\sin k_Z\rvert$ |


![Anatomy of $\delta V_{pn}$](figures/Vpn%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{204}$Hg | 80 | 124 | $-1/4$ | $-24690.120\pm0.495$ | $6172.530$ |
| $^{206}$Hg | 80 | 126 | $1/4$ | $-20934.118\pm7.606$ | $-5233.529$ |
| $^{206}$Pb | 82 | 124 | $1/4$ | $-23786.906\pm0.109$ | $-5946.726$ |
| $^{208}$Pb | 82 | 126 | $-1/4$ | $-21749.925\pm0.013$ | $5437.481$ |

The sum is $\delta V_{pn}(Z=82,N=126)=429.8\pm1.9$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $S_{2n}(\mathrm{Pb},126)=14105.7$, $S_{2n}(\mathrm{Hg},126)=12386.6$ keV follows $$\delta V_{pn}=\tfrac14\left[S_{2n}(Z,N)-S_{2n}(Z-2,N)\right]=429.8\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $\delta V_{pn}$](figures/examples%20Vpn%20EN.png){width=100%}

1. **Four quadrants around $^{208}$Pb.** Protons and neutrons both below the closures: $429.8\pm1.9$ keV in $^{208}$Pb. Both above: $359.2\pm0.2$ keV in $^{212}$Po. Mixed: $159.7\pm4.5$ keV in $^{210}$Pb and $130.1\pm0.3$ keV in $^{210}$Po. Similar orbits overlap well and give values two to three times larger.

2. **The same pattern at $^{132}$Sn.** $^{132}$Sn gives $634.4\pm5.8$, $^{134}$Sn $134.8\pm16.1$, $^{134}$Te $232.2\pm1.3$ and $^{136}$Te $501.0\pm1.3$ keV.

3. **The $N=Z$ line in Ge.** $N=32$ gives $1258.2\pm9.3$ and $N=34$ gives $613.8\pm1.1$ keV. The excess of about 640 keV equals the cusp strength $W$ in the simple picture of this chapter.


**How to read it.** The value is large when the last protons and neutrons occupy orbits with similar spatial distribution. Around $^{208}$Pb it is large when both numbers are below or both above the closures [8].

## One-step form

$$\delta V_{pn}^{1p1n}(Z,N)=-\left[M(Z,N)-M(Z,N-1)-M(Z-1,N)+M(Z-1,N-1)\right].$$

| | $N-1$ | $N$ |
|---|---|---|
| $Z$ | $1$ | $-1$ |
| $Z-1$ | $-1$ | $1$ |


**Relation.** The two-step value is the mean of the four one-step values with corners inside the same square,
$$\delta V_{pn}(Z,N)=\tfrac14\sum_{i,j\in\{0,1\}}\delta V_{pn}^{1p1n}(Z-i,N-j).$$

**Why the two forms differ on the $N=Z$ line.** Insert the cusp $W|N-Z|$ and the odd–odd binding $\varepsilon$:

| Contribution | One step, odd–odd $N=Z$ | Two steps, any $N=Z$ |
|---|---|---|
| smooth part | $-\partial_N\partial_ZM$ | $-\partial_N\partial_ZM$ |
| cusp $W\lvert N-Z\rvert$ | $2W$ | $W$ |
| odd–odd binding $\varepsilon$ | $\varepsilon$ | $0$ |

For the cusp the central nucleus and the opposite corner have $N=Z$, and the other two corners have $|N-Z|=1$ or 2. One step gives $W+W$, and two steps give $\frac14(2W+2W)$. The one-step value of an odd–odd nucleus is therefore larger by $W+\varepsilon$ for reasons of definition. Published figures that show odd–odd nuclei with one step and even–even nuclei with two steps [9] must be read with this in mind.

| Test | Result |
|---|---|
| Number of masses | 4 |
| Constant staggering $\Delta=1$, at $N=60$–63 | 0 |
| Growing staggering $\Delta=N-60$, at $N=60$–63 | 0 |
| Kink with a 1 MeV drop of $S_{2n}$, largest response (keV) | 0 (0 positions) |
| Gain for equal independent mass errors, $\sqrt{\sum w^2}$ | 2.000 |
| Frequency response $\lvert H\rvert$ | $4\lvert \sin\frac{k_N}2\sin\frac{k_Z}2\rvert$ |


![Anatomy of $\delta V_{pn}^{1p1n}$](figures/V1%20EN.png){width=100%}


| Nuclide | $Z$ | $N$ | Weight | Mass excess (keV) | Product (keV) |
|---|---|---|---|---|---|
| $^{72}$Kr | 36 | 36 | $-1$ | $-53940.583\pm8.011$ | $53940.583$ |
| $^{73}$Kr | 36 | 37 | $1$ | $-56551.759\pm6.578$ | $-56551.759$ |
| $^{73}$Rb | 37 | 36 | $1$ | $-46011.612\pm40.794$ | $-46011.612$ |
| $^{74}$Rb | 37 | 37 | $-1$ | $-51916.017\pm3.027$ | $51916.017$ |

The sum is $\delta V_{pn}^{1p1n}(Z=37,N=37)=3293.2\pm42.2$ keV, with the uncertainty $\sqrt{\sum w_i^2u_i^2}$.


**The same result in steps.** From $S_n(\mathrm{Rb},37)=13975.7$, $S_n(\mathrm{Kr},37)=10682.5$ keV follows $$\delta V_{pn}^{1p1n}=S_n(Z,N)-S_n(Z-1,N)=3293.2\ \mathrm{keV}.$$


**Examples in one, two and three dimensions**\
![Examples of $\delta V_{pn}^{1p1n}$](figures/examples%20V1%20EN.png){width=100%}

1. **Odd–odd $N=Z$ nuclei.** $^{66}$As gives $3030.8\pm38.2$, $^{74}$Rb $3293.2\pm42.2$ and $^{78}$Y $1880.0\pm12.8$ keV. These values contain the cusp twice and the odd–odd binding once.

2. **Alternation along As.** $N=33$, 34, 35, 36 give $3030.8\pm38.2$, $-566.7\pm6.6$, $1240.9\pm5.3$ and $-63.2\pm5.8$ keV. The large values belong to odd–odd nuclei. The two-step filter averages this alternation away.

3. **One proton and one neutron outside $^{208}$Pb.** $^{210}$Bi gives $675.1\pm1.1$ keV. This is the interaction energy of the 83rd proton with the 127th neutron, as close to a single pair as masses can come.

4. **From one step to two steps.** The four one-step values at $^{212}$Po and its neighbors below are $+874$, $-54$, $-58$ and $+675$ keV. Their mean is $\delta V_{pn}=$ $359.2\pm0.2$ keV.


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
| WS4 [10] | macroscopic–microscopic, Woods–Saxon levels | 309 |
| HFB-27 [11] | self-consistent, Skyrme functional | 533 |
| FRDM-2012 [12] | macroscopic–microscopic, finite-range droplet | 614 |
| BSkG4 [13] | self-consistent, Skyrme functional on a spatial grid | 632 |

A small mass rms does not guarantee correct filters. The errors of neighbouring nuclei may cancel or add. This is why each filter needs its own comparison, as in panel (d) of the figures.

# Five chains worked out completely

Each table gives all filters along one chain. Values in keV with one standard deviation. $K$ and $\bar A$ belong to $N+\frac12$. Read a table row by row and compare it with the comments below it.

## Ca: closures at $N=28$ and 32

| $N$ | $S_{2n}$ | $\Delta^{(3)}_n$ | $R^{\mathrm{OES}}_n$ | $\delta_{2n}$ | $K_n$ | $\bar A_n$ |
|---|---|---|---|---|---|---|
| 24 | $19063\pm0.1$ | $1858\pm0.1$ | $84\pm0.1$ | $1251\pm0.1$ | $191\pm0.2$ | $-12\pm0.2$ |
| 25 | $18545\pm0.2$ | $1491\pm0.2$ | $-108\pm0.2$ | $873\pm0.4$ | $-189\pm0.2$ | $-202\pm0.2$ |
| 26 | $17812\pm0.1$ | $1561\pm0.1$ | $-297\pm0.1$ | $582\pm0.1$ | $-145\pm0.2$ | $-224\pm0.1$ |
| 27 | $17673\pm0.2$ | $1339\pm0.1$ | $-152\pm0.2$ | $2572\pm0.3$ | $995\pm0.1$ | $346\pm0.1$ |
| 28 | $17230\pm0.1$ | $2404\pm0.1$ | $843\pm0.1$ | $5723\pm2$ | $1575\pm0.8$ | $55\pm0.4$ |
| 29 | $15101\pm0.1$ | $607\pm0.8$ | $-732\pm0.8$ | $3926\pm0.5$ | $-899\pm0.8$ | $-1181\pm1$ |
| 30 | $11507\pm2$ | $773\pm2$ | $-1631\pm2$ | $687\pm3$ | $-1619\pm2$ | $-821\pm0.9$ |
| 31 | $11175\pm0.5$ | $595\pm1$ | $-12\pm0.6$ | $1977\pm44$ | $645\pm22$ | $311\pm11$ |
| 32 | $10820\pm2$ | $1406\pm22$ | $633\pm22$ | $3824\pm12$ | $923\pm23$ | $171\pm33$ |
| 33 | $9198\pm44$ | $305\pm44$ | $-290\pm44$ | $3793\pm183$ | $-16\pm91$ | $-298\pm47$ |
| 34 | $6996\pm12$ | $1100\pm84$ | $-306\pm81$ | $2462\pm251$ | $-665\pm155$ | $27\pm137$ |

- $S_{2n}$ falls slowly up to $N=28$, then by $5722.7\pm1.6$ keV within two neutrons, and again by $3824.0\pm12.3$ keV after $N=32$.
- $\Delta^{(3)}$ peaks at both numbers, $2403.9\pm0.1$ and $1406.3\pm21.9$ keV. The odd values fall from $1339.3\pm0.1$ at $N=27$ to $607.1\pm0.8$ keV at $N=29$.
- $K(28.5)=$ $1575.3\pm0.8$ keV, because the gap rises from $N=27$ to 28. $K(29.5)=$ $-898.6\pm0.8$ keV, because it falls from $N=28$ to 29.
- From $N=33$ the uncertainties exceed 40 keV. The gap at $N=34$, $2462.1\pm250.8$ keV, waits for a better mass of $^{56}$Ca.

## Zr: closure, subshell and shape change in one chain

| $N$ | $S_{2n}$ | $\Delta^{(3)}_n$ | $R^{\mathrm{OES}}_n$ | $\delta_{2n}$ | $K_n$ | $\bar A_n$ |
|---|---|---|---|---|---|---|
| 50 | $21286\pm5$ | $2386\pm1$ | $869\pm6$ | $5457\pm5$ | $1472\pm4$ | $133\pm4$ |
| 51 | $19161\pm3$ | $720\pm0.1$ | $-603\pm4$ | $3792\pm3$ | $-833\pm3$ | $-1019\pm2$ |
| 52 | $15829\pm0.1$ | $950\pm0.2$ | $-1435\pm1$ | $877\pm0.3$ | $-1458\pm1$ | $-707\pm0.8$ |
| 53 | $15369\pm0.5$ | $742\pm0.5$ | $22\pm0.5$ | $689\pm1$ | $-94\pm0.6$ | $-25\pm0.3$ |
| 54 | $14953\pm0.2$ | $878\pm0.5$ | $-72\pm0.5$ | $641\pm0.4$ | $-24\pm0.7$ | $-60\pm0.7$ |
| 55 | $14681\pm1$ | $694\pm0.9$ | $-48\pm1$ | $1261\pm2$ | $310\pm0.9$ | $107\pm0.6$ |
| 56 | $14312\pm0.2$ | $1141\pm0.5$ | $262\pm0.3$ | $2327\pm8$ | $533\pm4$ | $-4\pm2$ |
| 57 | $13419\pm0.9$ | $424\pm4$ | $-270\pm4$ | $2597\pm11$ | $135\pm7$ | $-203\pm7$ |
| 58 | $11986\pm8$ | $1005\pm10$ | $-135\pm10$ | $752\pm19$ | $-922\pm11$ | $326\pm9$ |
| 59 | $10823\pm10$ | $1211\pm12$ | $787\pm11$ | $-864\pm23$ | $-808\pm15$ | $383\pm9$ |
| 60 | $11234\pm12$ | $984\pm11$ | $-21\pm12$ | $-118\pm20$ | $373\pm15$ | $-208\pm11$ |
| 61 | $11687\pm13$ | $816\pm10$ | $-394\pm15$ | $896\pm22$ | $507\pm15$ | $-141\pm12$ |
| 62 | $11351\pm12$ | $1096\pm11$ | $113\pm14$ | $1072\pm21$ | $88\pm15$ | $68\pm12$ |
| 63 | $10791\pm12$ | $841\pm11$ | $24\pm14$ | $999\pm24$ | $-37\pm16$ | $6\pm12$ |

- $N=50$: $\delta_{2n}=$ $5456.8\pm5.4$ keV, the shell closure.
- $N=56$: $\delta_{2n}=$ $2326.6\pm8.4$ and $\Delta^{(3)}=$ $1140.5\pm0.5$ keV, a subshell gap that exists only near Zr.
- $N=59$: $\delta_{2n}=$ $-864.3\pm22.6$ keV, negative. The ground state changes to a strongly deformed shape, and $\Delta^{(3)}$ jumps from $423.6\pm4.2$ at $N=57$ to $1210.6\pm12.0$ keV.
- $K$ separates the events: positive from 55.5 to 57.5, where the subshell gap builds up, $-922.4\pm10.8$ keV at 58.5, positive again from 60.5.

## Sn: a textbook closure

| $N$ | $S_{2n}$ | $\Delta^{(3)}_n$ | $R^{\mathrm{OES}}_n$ | $\delta_{2n}$ | $K_n$ | $\bar A_n$ |
|---|---|---|---|---|---|---|
| 76 | $13921\pm7$ | $1328\pm8$ | $-49\pm8$ | $469\pm17$ | $-17\pm10$ | $-41\pm8$ |
| 77 | $13719\pm9$ | $1195\pm11$ | $-32\pm11$ | $453\pm18$ | $-8\pm13$ | $-36\pm10$ |
| 78 | $13452\pm13$ | $1288\pm12$ | $-40\pm13$ | $499\pm24$ | $23\pm15$ | $-52\pm9$ |
| 79 | $13266\pm9$ | $1131\pm6$ | $-63\pm10$ | $438\pm10$ | $-30\pm13$ | $-78\pm9$ |
| 80 | $12953\pm11$ | $1194\pm2$ | $-94\pm12$ | $394\pm12$ | $-22\pm8$ | $-83\pm9$ |
| 81 | $12828\pm3$ | $1060\pm2$ | $-72\pm6$ | $3090\pm5$ | $1348\pm6$ | $602\pm4$ |
| 82 | $12560\pm2$ | $2470\pm2$ | $1276\pm3$ | $6530\pm5$ | $1720\pm3$ | $416\pm2$ |
| 83 | $9738\pm3$ | $616\pm3$ | $-443\pm3$ | $3837\pm5$ | $-1346\pm4$ | $-1117\pm3$ |
| 84 | $6030\pm4$ | $681\pm4$ | $-1790\pm4$ | $247\pm30$ | $-1795\pm15$ | $-892\pm8$ |
| 85 | $5901\pm4$ | $622\pm15$ | $5\pm15$ | $281\pm12$ | $17\pm16$ | $14\pm22$ |
| 86 | $5783\pm29$ | $703\pm30$ | $22\pm30$ | $272\pm62$ | $-4\pm32$ | $24\pm17$ |
| 87 | $5620\pm10$ | $648\pm21$ | $26\pm15$ | – | – | – |

- Up to $N=80$ all quantities change little: $\bar A$ stays between about $-90$ and $-30$ keV.
- At $N=82$ $\delta_{2n}$ is $6529.7\pm5.2$ keV, more than sixteen times its value at $N=80$, $393.8\pm11.8$ keV.
- $R^{\mathrm{OES}}$ is $1276.4\pm2.7$ at 82, $-443.5\pm3.2$ at 83 and $-1789.7\pm4.1$ keV at 84. Only the value at 83 compares two positions without the peak.
- From $N=86$ the uncertainties of the filters reach 20 to 40 keV, because the masses are less precise.

## Sm: onset of deformation at $N=90$

| $N$ | $S_{2n}$ | $\Delta^{(3)}_n$ | $R^{\mathrm{OES}}_n$ | $\delta_{2n}$ | $K_n$ | $\bar A_n$ |
|---|---|---|---|---|---|---|
| 84 | $15173\pm3$ | $1037\pm3$ | $-844\pm4$ | $691\pm6$ | $-914\pm4$ | $-387\pm2$ |
| 85 | $14757\pm2$ | $900\pm2$ | $70\pm2$ | $745\pm3$ | $27\pm3$ | $84\pm2$ |
| 86 | $14483\pm3$ | $1135\pm1$ | $97\pm3$ | $624\pm4$ | $-60\pm2$ | $128\pm2$ |
| 87 | $14013\pm1$ | $1058\pm1$ | $158\pm2$ | $429\pm2$ | $-97\pm2$ | $109\pm1$ |
| 88 | $13858\pm1$ | $1195\pm1$ | $60\pm2$ | $5\pm2$ | $-212\pm2$ | $166\pm1$ |
| 89 | $13583\pm1$ | $1330\pm1$ | $273\pm1$ | $-542\pm2$ | $-273\pm2$ | $136\pm1$ |
| 90 | $13853\pm1$ | $1194\pm1$ | $-1\pm1$ | $18\pm2$ | $280\pm2$ | $-141\pm1$ |
| 91 | $14125\pm1$ | $1049\pm1$ | $-281\pm1$ | $352\pm2$ | $167\pm2$ | $-198\pm1$ |
| 92 | $13835\pm1$ | $1080\pm1$ | $-114\pm2$ | $789\pm8$ | $219\pm4$ | $-224\pm2$ |
| 93 | $13774\pm1$ | $716\pm4$ | $-333\pm4$ | $1146\pm5$ | $178\pm5$ | $-244\pm6$ |
| 94 | $13046\pm8$ | $925\pm8$ | $-155\pm8$ | $1011\pm16$ | $-67\pm9$ | $-121\pm5$ |
| 95 | $12628\pm5$ | $628\pm6$ | $-88\pm5$ | $955\pm11$ | $-28\pm10$ | $-102\pm6$ |
| 96 | $12035\pm9$ | $809\pm6$ | $-116\pm10$ | $911\pm12$ | $-22\pm8$ | $-104\pm8$ |

- $S_{2n}$ has a minimum at $N=89$, $13583.2\pm1.2$ keV, and a maximum at $N=91$, $14125.3\pm1.2$ keV.
- $\delta_{2n}$ falls from $624.4\pm3.7$ at $N=86$ to $-542.1\pm2.1$ keV at $N=89$ and rises above 1 MeV at $N=93$.
- $\Delta^{(3)}$ grows to $1330.2\pm1.0$ keV at $N=89$ and is only $715.8\pm4.1$ keV at $N=93$.
- $\bar A$ changes sign between 89.5, $135.8\pm1.2$ keV, and 90.5, $-141.0\pm1.1$ keV. $K$ changes sign at the same place, from $-273.4\pm1.5$ to $280.3\pm1.5$ keV.

## Pb: precise masses around $^{208}$Pb

| $N$ | $S_{2n}$ | $\Delta^{(3)}_n$ | $R^{\mathrm{OES}}_n$ | $\delta_{2n}$ | $K_n$ | $\bar A_n$ |
|---|---|---|---|---|---|---|
| 120 | $15831\pm11$ | $911\pm8$ | $-89\pm12$ | $518\pm13$ | $-4\pm14$ | $-87\pm11$ |
| 121 | $15658\pm14$ | $738\pm7$ | $-85\pm15$ | $531\pm18$ | $6\pm11$ | $-82\pm10$ |
| 122 | $15313\pm4$ | $832\pm3$ | $-79\pm7$ | $495\pm4$ | $-18\pm9$ | $-70\pm5$ |
| 123 | $15127\pm6$ | $678\pm0.2$ | $-61\pm7$ | $302\pm6$ | $-96\pm4$ | $-109\pm5$ |
| 124 | $14818\pm0.2$ | $674\pm0.1$ | $-157\pm3$ | $713\pm0.3$ | $205\pm3$ | $-260\pm2$ |
| 125 | $14824\pm0.1$ | $315\pm0.1$ | $-362\pm0.2$ | $3527\pm0.4$ | $1407\pm0.2$ | $341\pm0.1$ |
| 126 | $14106\pm0.1$ | $1719\pm0.2$ | $1045\pm0.2$ | $4984\pm0.8$ | $728\pm0.4$ | $681\pm0.3$ |
| 127 | $11297\pm0.3$ | $632\pm0.5$ | $316\pm0.5$ | $2270\pm0.7$ | $-1357\pm0.5$ | $-362\pm0.6$ |
| 128 | $9122\pm0.8$ | $679\pm0.8$ | $-1040\pm0.8$ | $155\pm2$ | $-1058\pm0.9$ | $-511\pm0.5$ |
| 129 | $9027\pm0.4$ | $649\pm0.5$ | $17\pm0.4$ | $174\pm7$ | $10\pm3$ | $22\pm2$ |
| 130 | $8967\pm0.9$ | $706\pm3$ | $27\pm3$ | $194\pm2$ | $10\pm3$ | $22\pm5$ |

- From $N=124$ to 129 nearly all uncertainties are below 2 keV, so every structure there is real.
- The staggering falls toward the closure, from $831.6\pm3.2$ at $N=122$ to $315.0\pm0.1$ keV at $N=125$, and is constant beyond it, between 630 and 710 keV up to $N=130$.
- $\delta_{2n}(126)=$ $4983.6\pm0.8$ keV, while the values at $N=124$ and 128 are $712.7\pm0.3$ and $154.9\pm1.6$ keV.


# How large are the effects?

## Typical amounts

The table uses all measured neutron filters with $Z\ge20$. "Near" means that a neutron closure 28, 50, 82 or 126 lies at most 2.5 neutrons from the center, "away" that it is at least five neutrons away. The columns give the median of the absolute value and the range that holds the central 90% of the values. The last column is the median uncertainty.

| Filter | Near: values | Median | 5%–95% | Away: values | Median | 5%–95% | Uncertainty |
|---|---|---|---|---|---|---|---|
| $\Delta^{(3)}_n$ | 330 | 962 | $427$ … $2088$ | 1566 | 975 | $513$ … $1569$ | 7.3 |
| $\Delta^{(5)}_n$ | 314 | 1079 | $599$ … $1662$ | 1415 | 986 | $576$ … $1568$ | 5.9 |
| $R^{\mathrm{OES}}_n$ | 308 | 331 | $-1137$ … $890$ | 1435 | 65 | $-205$ … $171$ | 10.0 |
| $\delta_{2n}$ | 316 | 2447 | $439$ … $5448$ | 1438 | 687 | $255$ … $1774$ | 14.6 |
| $K_n$ | 354 | 735 | $-1225$ … $1222$ | 1305 | 57 | $-229$ … $184$ | 10.9 |
| $\bar A_n$ | 354 | 268 | $-799$ … $471$ | 1305 | 58 | $-181$ … $142$ | 8.5 |
| $G_{\mathrm{OES}}$ | 334 | 557 | $-1163$ … $877$ | 1171 | 68 | $-230$ … $186$ | 13.0 |
| $C_{\Delta,n}$ | 295 | 247 | $-481$ … $478$ | 1280 | 227 | $-454$ … $456$ | 9.5 |
| $C_n$ | 271 | 92 | $-277$ … $295$ | 1160 | 47 | $-151$ … $150$ | 13.0 |
| $\delta V_{pn}$ | 300 | 357 | $167$ … $871$ | 1386 | 323 | $197$ … $690$ | 3.4 |


Three uses of this table:

- **Is my value unusual?** Compare it with the range "away". $\delta_{2n}=1300$ keV is ordinary for a light nucleus and a clear gap at $N=152$, so also compare with neighbors in the same chain.
- **Which filter is quiet?** Away from closures $\bar A$ has a small median, so a change of 100 keV already stands out.
- **Is the uncertainty a problem?** Its median is 5 to 15 keV, well below the signals near closures. It matters for the most exotic nuclei at the end of a chain.

## What precision is needed?

To see an effect of size $E$ at three standard deviations, the filter needs $\sigma_F=E/3$. If all its masses have the same uncertainty, each needs $\sigma_m=E/(3\sqrt{\sum w^2})$.

| Filter | $\sqrt{\sum w^2}$ | $E=50$ keV | $E=100$ keV | $E=500$ keV |
|---|---|---|---|---|
| $\Delta^{(3)}_n$ | 1.22 | 14 keV | 27 keV | 136 keV |
| $\Delta^{(5)}_n$ | 1.05 | 16 keV | 32 keV | 159 keV |
| $R^{\mathrm{OES}}_n$ | 1.58 | 11 keV | 21 keV | 105 keV |
| $\delta_{2n}$ | 2.45 | 7 keV | 14 keV | 68 keV |
| $K_n$ | 1.73 | 10 keV | 19 keV | 96 keV |
| $\bar A_n$ | 1.32 | 13 keV | 25 keV | 126 keV |
| $G_{\mathrm{OES}}$ | 2.12 | 8 keV | 16 keV | 79 keV |
| $C_{\Delta,n}$ | 1.50 | 11 keV | 22 keV | 111 keV |
| $C_n$ | 1.94 | 9 keV | 17 keV | 86 keV |
| $\delta V_{pn}$ | 0.50 | 33 keV | 67 keV | 333 keV |
| $\delta V_{pn}^{1p1n}$ | 2.00 | 8 keV | 17 keV | 83 keV |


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

**1. $\Delta^{(3)}$ by hand.** Calculate $\Delta^{(3)}$ of $^{132}$Sn from the mass excesses of $^{131,132,133}$Sn. *Solution.* $N=82$ is even, so $\Delta^{(3)}=\frac12M(81)-M(82)+\frac12M(83)$, which gives $2470.4\pm2.4$ keV.

**2. $R^{\mathrm{OES}}$ in two ways.** Show that $\Delta^{(3)}(83)-\Delta^{(3)}(81)$ in Sn equals $-R_n(83)$. *Solution.* $\Delta^{(3)}(81)=$ $1059.7\pm2.2$ and $\Delta^{(3)}(83)=$ $616.3\pm2.7$, so the difference is $-443.5\pm3.2$. The residual is $R_n(83)=$ $443.5\pm3.2$. The uncertainty is not $\sqrt{u_1^2+u_2^2}$, because $^{132}$Sn occurs in both values and cancels.

**3. $K$ from two gaps.** In Sn, $\delta_{2n}(82)=$ $6529.7\pm5.2$ and $\delta_{2n}(81)=$ $3089.9\pm4.6$. *Solution.* Half the difference is $K(82.5)=$ $1719.9\pm3.5$.

**4. Prove that $\Delta^{(5)}$ removes cubic terms.** *Solution.* The weights $(1,-4,6,-4,1)$ are a fourth difference. For $M=N^3$ at $N=0$: $8-4+0+4-8=0$.

**5. Constant staggering in $\delta_{2n}$.** *Solution.* $N-2$, $N$, $N+2$ have equal parity, so each mass is shifted by the same amount, and $1-2+1=0$.

**6. Quadratic staggering.** Let $\Delta(N)=\frac c2N^2$. Find $\delta_{2n}$ at even and odd $N$. *Solution.* Only even $N$ is shifted: $-\frac c2\left[(N-2)^2-2N^2+(N+2)^2\right]=-4c$ at even $N$ and 0 at odd $N$. Then $K=\mp2c$, alternating.

**7. Two forms of $\delta V_{pn}$.** For $^{74}$Rb the one-step value is $3293.2\pm42.2$ keV. Why is this not comparable with the two-step value of $^{76}$Sr, $1223.8\pm8.3$ keV? *Solution.* See the table in the chapter on $\delta V_{pn}$: the cusp counts twice and the odd–odd binding once in the first value.

**8. Which mass to measure?** The largest term $w_iu_i$ decides. For $\delta_{2n}$ of $^{54}$Ca, $2462.1\pm250.8$ keV, it is $^{56}$Ca.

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

| Filter | Masses | Constant OES | Slope | Kink (keV) | $\sqrt{\sum w^2}$ | Leading smooth term |
|---|---|---|---|---|---|---|
| $S_n$ | 2 | 1, -1, 1, -1 | 0, 0, 2, -2 | – | 1.414 | $-\partial_NM$ |
| $S_{2n}$ | 2 | 0 | 2, 0, 2, 0 | – | 1.414 | $-2\partial_NM$ |
| $\Delta^{(3)}_n$ | 3 | 1 | $\Delta(N)$ | 250 | 1.225 | $\frac s2\partial_N^2M$ |
| $\Delta^{(4)}_n$ | 4 | 1 | $\Delta(N-\frac12)$ | 125 | 1.118 | $\frac s4\partial_N^3M$ |
| $\Delta^{(5)}_n$ | 5 | 1 | $\Delta(N)$ | 125 | 1.046 | $-\frac s8\partial_N^4M$ |
| $R_n$ | 4 | 0 | $\pm2$ | 250 | 1.581 | $\partial_N^3M$ |
| $R^{\mathrm{OES}}_n$ | 4 | 0 | 2 | 250 | 1.581 | $s\,\partial_N^3M$ |
| $\delta_{2n}$ | 3 | 0 | 0 | 1000 | 2.449 | $4\partial_N^2M$ |
| $K_n$ | 6 | 0 | 0 | 250 | 1.732 | $2\partial_N^3M$ |
| $\bar A_n$ | 6 | 0 | 2 | 125 | 1.323 | $-\frac s2\partial_N^4M$ |
| $G_{\mathrm{OES}}$ | 8 | 0 | 0 | -250 | 2.121 | $-s\,\partial_N^5M$ |
| $T_n$ | 6 | 0 | 4 | 250 | 1.732 | $2\partial_N^3M$ |
| $C_{\Delta,n}$ | 9 | 0 | 0 | 0 | 1.500 | $-\frac s4\partial_N^2\partial_Z^2M$ |
| $C_n$ | 12 | 0 | 0 | 0 | 1.936 | $-\frac s2\partial_N^3\partial_Z^2M$ |
| $\delta V_{pn}$ | 4 | 0 | 0 | 0 | 0.500 | $-\partial_N\partial_ZM$ |
| $\delta V_{pn}^{1p1n}$ | 4 | 0 | 0 | 0 | 2.000 | $-\partial_N\partial_ZM$ |


# Appendix B: what was checked {.unnumbered}

The program `10 build book.py` stops if one of these statements fails. The first group uses exact fractions for both parities of $N$ and $Z$.

- D4 = half the sum of D3(N) and D3(N-1)
- D5 = [D3(N-1)+2D3(N)+D3(N+1)]/4
- Roes = (-1)^N R
- K = [gap(N)-gap(N-1)]/2
- K and Abar have orthogonal weights
- G = mean step-two second difference of D3
- T(M) = Roes(M)+Roes(M+2)
- C = Roes - mean of adjacent chains
- CD = -(-1)^N/4 times the product of two second differences
- CD(neutron) = (-1)^(N+Z) CD(proton)
- Vpn = mean of the four one-step values
- sum of four increments = two pairs of D3
- frequency response of S1
- frequency response of S2
- frequency response of D3
- frequency response of D4
- frequency response of D5
- frequency response of R
- frequency response of Roes
- frequency response of gap
- frequency response of K
- frequency response of Abar
- frequency response of G
- frequency response of T
- frequency response of CD
- frequency response of C
- frequency response of Vpn
- frequency response of V1
- D3: polynomials below degree 2 give zero, and degree 2 gives 1/2 times the derivative (even N)
- D4: polynomials below degree 3 give zero, and degree 3 gives 1/4 times the derivative (even N)
- D5: polynomials below degree 4 give zero, and degree 4 gives -1/8 times the derivative (even N)
- R: polynomials below degree 3 give zero, and degree 3 gives 1 times the derivative (even N)
- Roes: polynomials below degree 3 give zero, and degree 3 gives 1 times the derivative (even N)
- gap: polynomials below degree 2 give zero, and degree 2 gives 4 times the derivative (even N)
- K: polynomials below degree 3 give zero, and degree 3 gives 2 times the derivative (even N)
- Abar: polynomials below degree 4 give zero, and degree 4 gives -1/2 times the derivative (even N)
- G: polynomials below degree 5 give zero, and degree 5 gives -1 times the derivative (even N)
- T: polynomials below degree 3 give zero, and degree 3 gives 2 times the derivative (even N)
- levels without pairing: D3(even)=(e[n+1]-e[n])/2, D3(odd)=0, gap(even)=2(e[n+1]-e[n])
- 32133 neutron filter values equal the table of the paper (UQ/data/filters.csv)

# References {.unnumbered}

1. W. J. Huang et al., Chin. Phys. C 50, 120003 (2026). <https://doi.org/10.1088/1674-1137/aebceb>
2. C. F. von Weizsäcker, Z. Phys. 96, 431 (1935). <https://doi.org/10.1007/BF01337700>
3. W. Satuła, J. Dobaczewski, and W. Nazarewicz, Phys. Rev. Lett. 81, 3599 (1998). <https://doi.org/10.1103/PhysRevLett.81.3599>
4. J. Dobaczewski et al., Phys. Rev. C 63, 024308 (2001). <https://doi.org/10.1103/PhysRevC.63.024308>
5. M. Bender, K. Rutz, P.-G. Reinhard, and J. A. Maruhn, Eur. Phys. J. A 8, 59 (2000). <https://doi.org/10.1007/s10050-000-4504-z>
6. D. Lunney, J. M. Pearson, and C. Thibault, Rev. Mod. Phys. 75, 1021 (2003). <https://doi.org/10.1103/RevModPhys.75.1021>
7. J.-Y. Zhang, R. F. Casten, and D. S. Brenner, Phys. Lett. B 227, 1 (1989). <https://doi.org/10.1016/0370-2693(89)91273-2>
8. R. B. Cakirli, D. S. Brenner, R. F. Casten, and E. A. Millman, Phys. Rev. Lett. 94, 092501 (2005), 95, 119903(E) (2005). <https://doi.org/10.1103/PhysRevLett.94.092501>
9. Y. P. Wang et al., Phys. Rev. Lett. 132, 232501 (2024). <https://doi.org/10.1103/PhysRevLett.132.232501>
10. N. Wang, M. Liu, X. Wu, and J. Meng, Phys. Lett. B 734, 215 (2014). <https://doi.org/10.1016/j.physletb.2014.05.049>
11. S. Goriely, N. Chamel, and J. M. Pearson, Phys. Rev. C 88, 061302(R) (2013). <https://doi.org/10.1103/PhysRevC.88.061302>
12. P. Möller, A. J. Sierk, T. Ichikawa, and H. Sagawa, At. Data Nucl. Data Tables 109--110, 1 (2016). <https://doi.org/10.1016/j.adt.2015.10.002>
13. G. Grams et al., Eur. Phys. J. A 61, 35 (2025). <https://doi.org/10.1140/epja/s10050-025-01503-x>
