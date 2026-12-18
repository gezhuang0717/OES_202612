---
author: Zhuang Ge
date: 18 December 2026
title: Two-neutron separation-energy residuals and changes in odd\--even staggering across the AME2026 mass surface
---

# Abstract {#abstract .unnumbered}

How does a local bend in the two-neutron separation energy translate into a change in odd--even staggering? We study the residual $R_n$ of $S_{2n}$ from the midpoint of its neighbours and its parity-adjusted form $R_n^{\mathrm{OES}}=(-1)^N R_n$. The latter equals the change in the three-point mass indicator between $N-2$ and $N$. The four-mass residual is available at 2151 non-extrapolated AME2026 positions with $Z\ge8$. A constant staggering amplitude cancels, whereas a linear increase of 60 keV per neutron in a controlled mass surface gives a 120 keV increment. At odd neutron number the residual and the increment have opposite signs. The increment is $-443.5$ keV in Sn at $N=83$ and $+787.0$ keV in Zr at $N=59$. Comparing Sn and Pb shows how a large three-point value at a closure contributes to two neighbouring same-parity increments. We use combinations of the residual to examine parity dependence, transverse contrasts, four global mass models and sensitivity to changes between mass evaluations. These comparisons constrain possible interpretations of local structure while leaving its microscopic origin open. Moving from LD5 to LD9 reduces the mass rms error from 3.178 to 2.446 MeV, yet the odd-neutron increment error increases from 222 to 268 keV. Complete mass covariances permit paired uncertainty estimates for 425 of the 2151 neutron residuals.

# Introduction

The starting point is a measurement question. Given the masses along an isotopic chain, where does $S_{2n}$ depart from local linearity, and does the staggering strengthen or weaken there? The first question fixes the sign convention for $R_n$. The second calls for $R_n^{\mathrm{OES}}$. They carry exactly the same information. We use $K$, $\bar{A}$, $G_{\mathrm{OES}}$ and the transverse contrasts to compare these increments across adjacent positions and chains.

Penning-trap, storage-ring and multi-reflection time-of-flight spectrometers now measure the masses of short-lived nuclei to a few keV \[1, 2, 3, 4\]. The atomic mass evaluations collect these inputs into one consistent table: AME2020 \[5, 6, 7\] and, since 2026, AME2026 \[8, 9, 10\]. Most structural conclusions are not drawn from the masses themselves, however, but from their finite differences. Two-nucleon separation energies and their differences reveal shell closures and their evolution far from stability \[1, 11, 12\]. Recent examples are the $N=32$ closure in calcium \[13\], the $N=50$ gap towards $^{78}$Ni \[14\], the $N=82$ gap below $Z=50$ \[15, 16, 17\] and the $N=126$ gap below $^{208}$Pb \[18\].

#### Odd--even staggering.

Odd--even staggering (OES) indicators measure pairing. The three-, four- and five-point formulas $\Delta^{(3,4,5)}$ \[19, 20\] are the most common. It has long been known that the OES is not a pure pairing quantity: it also contains a mean-field contribution set by the single-particle level spacing and by deformation \[21, 22, 23\]. Dobaczewski *et al.* therefore introduced combinations of binding energies, which they called filters, that estimate the pairing strength and the level spacing separately \[22\]. Bender *et al.* compared the three-, four- and five-point gaps with pairing matrix elements from mean-field models and found the five-point gap the most robust \[20\]. Changizi *et al.* found that a suitably centred three-point formula is the best measure of neutron pairing in even-$N$ nuclei \[24\]. The OES has been studied across the chart, including its isospin dependence, and against global models \[25, 26, 27\], and new masses keep showing where models fail. JYFLTRAP measurements beyond $^{132}$Sn found that the neutron OES drops sharply across $N=82$, with a proton-number dependence that the global models of the time did not explain \[28\]; shell-model calculations later reproduced the trend \[29\]. In the rare earths, the neutron pairing obtained from masses is weaker than mass models predict \[30\].

#### Double differences and local mass relations.

Double differences across $N$ and $Z$ measure the interaction of the last protons and neutrons. The indicator $\delta V_{pn}$ \[31\] has been mapped across the chart \[32, 33\] and compared with density-functional theory \[34\]. It is dominated by the monopole interaction except near $N=Z$, where isovector proton--neutron pairing and the Wigner energy enter \[35, 36, 37\]. Along $N=Z$, $\delta V_{pn}$ splits between odd--odd and even--even nuclei \[38\], and the enhancement seen in odd--odd $N=Z$ nuclei fades within two units of $N-Z$ \[39\]. An anomalous proton--neutron interaction has recently been reported in neutron-rich Yb \[40\]. Local mass relations of the Garvey--Kelson type \[41, 42\] are linear combinations built to annihilate independent-particle terms, and their small residuals have been used to bound the unpredictable part of the binding energy \[43\].

#### Mass models.

Global models reproduce the known masses with root-mean-square deviations of 0.3--0.6 MeV (WS4 \[44\], HFB-27 \[45\], FRDM-2012 \[46\] and BSkG4 \[47\]; the newest member of the BSkG family is BSkG5 \[48\]). They are compared mostly on masses \[49, 50\] or on separation energies, including Bayesian model averaging \[51, 52, 53\]. Statistical and machine-learning corrections, some with explicit pairing and shell terms, have lowered the mass residuals further \[54, 55, 56, 57\], and principal components of the differences between models have been analysed \[58\]. In all these comparisons, however, the structure-carrying part of the mass surface is a small fraction of the residuals that are minimised.

#### Open problems.

Three issues limit how far mass differences can be read as structure.

1.  Each established indicator is designed for one quantity, but its kernel also responds to others. At a closure, $\Delta^{(3)}$ responds to the shell gap. $\delta_{2n}$ carries the smooth curvature of the mass surface. Two indicators used side by side share masses, and therefore share noise.

2.  Mass-measurement papers usually show filter values along a few chains, without the chart-wide context or the uncertainties that correlated filter values require.

3.  A change of a filter between mass evaluations can come from new structure or from a changed ground-state or isomer assignment \[59, 60, 61\]. The two are rarely separated.

Doctoral work at the trap facilities has studied pairing and quadrupole correlations from masses \[62\] and extended the measured region far from stability, for example in the rare earths \[63\].

#### This work.

We build on the established filters. Starting from the curvature residual of $S_{2n}$, we

1.  derive exact kernels, frequency responses and identities for a set of filters that probe shell curvature ($K$), the gradient ($\bar{A}$) and curvature ($G_{\mathrm{OES}}$) of the OES, and the odd-nucleon contrast ($C_\Delta$, $C$), with propagated uncertainties (Sec. II);

2.  compare them quantitatively with $\Delta^{(3,4,5)}$, $\delta_{2n}$ and $\delta V_{pn}$ on exact test surfaces and on data (Sec. IV);

3.  evaluate all filters on AME2026 and on the selected tables of four model families, with confidence intervals from resampling whole chains (Secs. III and V);

4.  compare AME2016, AME2020 and AME2026 to find out what the new mass inputs change (Sec. VI);

5.  state the resulting hypotheses and the measurements that would test them (Sec. VIII).

The accompanying analysis records the numerical checks and their scope. The filters can be added to CoN_PT \[64\].

# Theory: exact kernels and their meaning

## Conventions

$\mathrm{ME}(Z,N)$ is the atomic mass excess (keV) and $B(Z,N)=Z\,\mathrm{ME}({}^1\mathrm{H})+N\,\mathrm{ME}(n)-\mathrm{ME}(Z,N)$. Along an isotopic chain we suppress $Z$. The definitions follow CoN_PT \[64\]: $$\begin{aligned}
S_{2n}(N) &= \mathrm{ME}(N-2)+2\mathrm{ME}(n)-\mathrm{ME}(N), \\
D(N) &= \mathrm{ME}(N+1)-2\mathrm{ME}(N)+\mathrm{ME}(N-1), \\
\Delta^{(3)}(N) &= \tfrac{1}{2}(-1)^N D(N), \\
R_n(N) &= S_{2n}(N)-\tfrac{1}{2}\left[S_{2n}(N-1)+S_{2n}(N+1)\right], \\
R^{\mathrm{OES}}_n(N) &= (-1)^N R_n(N). 
\end{aligned}$$ Every filter $F$ below is linear, $F(Z,N)=\sum_k w_k\,\mathrm{ME}(Z+\delta z_k,N+\delta n_k)$; its *kernel* $\{w_k\}$ fixes its value on any mass table, its uncertainty and the list of masses it uses.

## The kernel of $R_n$ is a central third derivative

Inserting Eq. (1) into Eq. (3), the $\mathrm{ME}(n)$ terms cancel and $\mathrm{ME}(N-1)$ drops out: $$\begin{aligned}
R_n(N)&=\tfrac{1}{2}\big[\mathrm{ME}(N{+}1)-2\mathrm{ME}(N)\\
&\qquad+2\mathrm{ME}(N{-}2)-\mathrm{ME}(N{-}3)\big]\\
&=\tfrac{1}{2}\left[D(N)-D(N-2)\right].
\end{aligned}$$ Relative to $N-1$ the weights $(+\tfrac{1}{2},-1,+1,-\tfrac{1}{2})$ sit at offsets $(+2,+1,-1,-2)$ and are antisymmetric, so every even moment vanishes about $N-1$. The odd moments are $\sum w j^3=6$ and $\sum w j^5=30$, so a Taylor expansion gives (App. A 2) $$R_n(N)=\mathrm{ME}'''(N-1)+\tfrac{1}{4}\mathrm{ME}^{(5)}(N-1)+\mathcal{O}(\mathrm{ME}^{(7)}).$$ Equation (4) is therefore the textbook second-order central-difference stencil of $d^3\mathrm{ME}/dN^3$. Two consequences follow: any quadratic background gives exactly zero, and so does any odd--even term of constant amplitude, $(-1)^N a$, because $\sum_j w_j(-1)^j=0$.

## Identity with the three-point indicator

Multiplying Eq. (4) by $(-1)^N=(-1)^{N-2}$: $$\boxed{\;R^{\mathrm{OES}}_n(N)=\Delta^{(3)}(N)-\Delta^{(3)}(N-2)\;}$$ $R^{\mathrm{OES}}$ is the same-parity gradient of $\Delta^{(3)}$ over two neutrons. It is exactly as close to the pairing gap as $\Delta^{(3)}$ is, and no closer. A large or rising $R^{\mathrm{OES}}$ means that $\Delta^{(3)}$ changes quickly with $N$, not that the staggering is large. Summing Eq. (6) gives the telescoping sum rule $$\sum_{k=1}^{m}R^{\mathrm{OES}}_n(N+2k)=\Delta^{(3)}(N+2m)-\Delta^{(3)}(N),$$ which ties any average of $R^{\mathrm{OES}}$ along a same-parity subsequence to the end-point values of $\Delta^{(3)}$. Both relations hold on the full AME2026 table to float round-off (maximum deviations 7e-12 and 7e-12 keV; the kernel form agrees with the $S_{2n}$ definition to 1e-11 keV).

The parity of $N$ matters physically. At odd $N$, $\Delta^{(3)}$ is dominated by pairing; at even $N$ it also contains about half the single-particle level spacing at the Fermi surface \[21\]. $R^{\mathrm{OES}}$ at odd $N$ therefore tracks changes of the pairing gap, while at even $N$ it also tracks changes of the level density. Comparing the two subsequences is a physics test, not a consistency check.

## Reading the sign from measured masses

Figure 1 illustrates the two readings of the same four-mass combination. In Sn, the mean of $S_{2n}(82)$ and $S_{2n}(84)$ is 9294.70 keV. The measured $S_{2n}(83)=9738.18$ keV lies 443.48 keV above this line. Yet the odd-$N$ three-point indicator falls from 1059.74 to 616.26 keV. In Zr the midpoint is 11609.57 keV and $S_{2n}(59)=10822.61$ keV. The negative residual now corresponds to a rise from 423.62 to 1210.58 keV. The diagonal uncertainties are 3.18 and 11.26 keV, respectively. Multiplication by the parity sign leaves both the absolute value and its uncertainty unchanged.

The four-mass stencil omits $\mathrm{ME}(N-1)$. Drawing the two individual three-point values requires that fifth mass, which cancels on subtraction. Of 2151 eligible neutron residuals, 2141 admit both constructions directly. On these positions the midpoint and three-point calculations agree after parity adjustment to within $10^{-7}$ keV.

![image](figures/rn_geometry.png){width="5.8in"}

**Figure 1.** AME2026 worked examples. Top panels show $S_{2n}$ (blue), linear interpolation (dashed) and its midpoint (open circle). The signed vertical displacement gives $R_n$. Lower panels connect the odd-$N$ three-point values two neutrons apart. Their change gives $R_n^{\mathrm{OES}}$. The vertical scales of the upper panels differ.

## Controlled tests of the response

For even $N_0$, set $x=N-N_0$ and use the following mass excess in keV, $$m(x)=10x^2-\tfrac12[1+(-1)^N](1000+gx)+b\max(x,0).$$ Figure 2 isolates three effects. With $g=b=0$ the large constant gap leaves zero residual. With $g=60$ and $b=0$, $R_n$ alternates between $\pm120$ keV and the parity-adjusted increment is uniformly positive. A slope break with $g=0$ and $b=1000$ gives opposite 500 keV lobes at $x=0,2$. A localized peak in the three-point indicator therefore produces two extrema of the increment, even with constant pairing amplitude.

![image](figures/rn_controls.png){width="5.8in"}

**Figure 2.** Synthetic responses in a common vertical scale. Columns use $(g,b)=(0,0),(60,0),(0,1000)$ keV. Blue shows the separation-energy residual and orange the parity-adjusted increment.

## Frequency response

For a kernel $\{w_j\}$ along $N$ the response to $\mathrm{ME}\propto e^{ikN}$ is $H(k)=\sum_j w_j e^{ikj}$. For the second difference and for $R_n$ (centred at $N-1$), $$\begin{aligned}
|H_D(k)|&=4\sin^2\tfrac{k}{2},\\
|H_R(k)|&=2|\sin k|\,(1-\cos k)=4|\sin k|\sin^2\tfrac{k}{2}.
\end{aligned}$$ At small $k$, $|H_D|\simeq k^2$ and $|H_R|\simeq k^3$; at $k=\pi$ (a pure odd--even pattern) $|H_D|=4$ while $|H_R|=0$ (Fig. 3). Writing the staggering part as $(-1)^N a(N)$ moves its spectrum to $k=\pi+q$, where $|H_R(\pi+q)|=4|\sin q|\cos^2(q/2)\simeq4q$: in the "staggering frame" $R_n$ acts as a first derivative of the amplitude, which is Eq. (6) again.

![image](figures/fig1_kernels.png){width="5.8in"}

**Figure 3.** (a) Kernel weights on $\mathrm{ME}(N+j)$ for $\Delta^{(3)}$, $R_n$, $K$, $\bar{A}$ and $G_{\mathrm{OES}}$ (odd $N$ or $N_0$; weights of $\Delta^{(3)}$, $\bar{A}$ and $G_{\mathrm{OES}}$ flip sign for even parity). (b) Frequency response $|H(k)|$ for smooth input. Low-$k$ slopes give the order of background rejection ($\Delta^{(3)}\propto k^2$, $R_n,K\propto k^3$, $\bar{A}\propto k^4$, $G_{\mathrm{OES}}\propto k^5$); all filters except $\Delta^{(3)}$ vanish at $k=\pi$, i.e. they are blind to staggering of constant size.

## Separating shell curvature from odd--even gradient

Write $S_{2n}(N)=g(N)+(-1)^N A(N)$ with smooth background $g$ and staggering amplitude $A$. Then (App. A 4) $$R^{\mathrm{OES}}_n(N)=A_N+\tfrac{1}{2}(A_{N-1}+A_{N+1})-\tfrac{1}{2}(-1)^N\Delta^2 g_N .$$ The background enters with alternating sign, so sums and differences of neighbours separate the two effects. We define, at half-integer positions, $$\begin{aligned}
K(N+\tfrac{1}{2})&=R_n(N)+R_n(N+1)\\
&\simeq-\tfrac{1}{2}\left(\Delta^2g_N+\Delta^2g_{N+1}\right), \\
\bar{A}(N+\tfrac{1}{2})&=\tfrac{1}{2}\left[R^{\mathrm{OES}}_n(N)+R^{\mathrm{OES}}_n(N+1)\right] \\
&=\tfrac{1}{2}\big[\Delta^{(3)}(N+1)-\Delta^{(3)}(N-1)\\
&\qquad+\Delta^{(3)}(N)-\Delta^{(3)}(N-2)\big]. 
\end{aligned}$$ $K$ is OES-suppressed: staggering enters only through first differences of $A$ (staggering-frame response $\simeq 4q^2$). $\bar{A}$ is background-suppressed: $g$ enters only through a third difference divided by four (smooth-frame response $\simeq k^4/2$). The two kernels are orthogonal, $\sum_k w^K_k w^{\bar{A}}_k=0$, because the $K$ kernel is antisymmetric and the $\bar{A}$ kernel symmetric about $N-\tfrac{1}{2}$ (App. A 5). Uncorrelated mass errors of equal size therefore induce no correlation between $K$ and $\bar{A}$; for the actual, unequal errors the induced correlation is small but not zero, and it is evaluated in Sec. V G. For an even origin and local coordinate $x$, $K[x^3]=12$, $K[(-1)^N x^2]=8$ and $\bar{A}[x^4]=-12$. Thus changes of the staggering amplitude and sufficiently rapid smooth variations can populate both channels. The mass centers of $R$, the adjacent pair and $G_{\mathrm{OES}}$ are $N-1$, $N-1/2$ and $N+1/2$, respectively.

## The parity-balanced window $G_{\mathrm{OES}}$

$G_{\mathrm{OES}}(N_0)=\tfrac{1}{2}[R^{\mathrm{OES}}(N_0+2)+R^{\mathrm{OES}}(N_0+3)-R^{\mathrm{OES}}(N_0)-R^{\mathrm{OES}}(N_0+1)]$ compares the mean $R^{\mathrm{OES}}$ of a later pair with an earlier one. By Eq. (6), $$\begin{aligned}
G_{\mathrm{OES}}(N_0)&=\bar{A}(N_0+\tfrac{5}{2})-\bar{A}(N_0+\tfrac{1}{2})\\
&=\tfrac{1}{2}\left[\delta_2^2\Delta^{(3)}(N_0)+\delta_2^2\Delta^{(3)}(N_0+1)\right],
\\
\delta_2^2f(N)&=f(N+2)-2f(N)+f(N-2). 
\end{aligned}$$ $G_{\mathrm{OES}}$ is the curvature of $\Delta^{(3)}$ summed over both parities: $G_{\mathrm{OES}}>0$ means that $\Delta^{(3)}$ is accelerating. Its kernel spans eight nuclides $\mathrm{ME}(N_0-3)\ldots\mathrm{ME}(N_0+4)$ with weights $(-\tfrac{1}{4},\tfrac{3}{4},-\tfrac{1}{4},-\tfrac{5}{4},\tfrac{5}{4},\tfrac{1}{4},-\tfrac{3}{4},\tfrac{1}{4})$ for odd $N_0$ (all signs flip for even $N_0$).

## Odd-nucleon quenching and its gradient

An unpaired proton changes the neutron odd--even indicator. We define the odd-nucleon contrast of $\Delta^{(3)}$ and of its gradient, $$\begin{aligned}
C_\Delta(Z,N)&=\Delta^{(3)}_n(Z,N)\\
&\quad-\tfrac{1}{2}\left[\Delta^{(3)}_n(Z-1,N)+\Delta^{(3)}_n(Z+1,N)\right], \\
C(Z,N)&=R^{\mathrm{OES}}_n(Z,N)\\
&\quad-\tfrac{1}{2}\left[R^{\mathrm{OES}}_n(Z-1,N)+R^{\mathrm{OES}}_n(Z+1,N)\right]\\
&=C_\Delta(Z,N)-C_\Delta(Z,N-2). 
\end{aligned}$$ The last equality follows from Eq. (6) by linearity. For odd $Z$, $C_\Delta$ measures how much the odd proton quenches the neutron $\Delta^{(3)}$ relative to its even-$Z$ neighbours, and $C$ measures how fast that quenching changes with neutron number. Exchanging $N\leftrightarrow Z$ gives the odd-neutron analogues.

## Proton analogues

Exchanging $N\leftrightarrow Z$ and $\mathrm{ME}(n)\to\mathrm{ME}({}^1\mathrm{H})$ gives $S_{2p}$-based $R_p$, $R^{\mathrm{OES}}_p(Z)=\Delta^{(3)}_p(Z)-\Delta^{(3)}_p(Z-2)$, $K_p$, $\bar{A}_p$, $G_p$ and $C_p$ along isotonic chains. All identities carry over unchanged.

## Further exact identities

Three further identities connect the filters to quantities already shown on CoN_PT (proofs in App. A 8; each is verified numerically in the test suite).

#### Shell curvature and the two-neutron shell gap.

With the CoN_PT shell-gap indicator $\delta_{2n}(N)=S_{2n}(N)-S_{2n}(N+2)$, $$K(N+\tfrac12)=\tfrac12\left[\delta_{2n}(N)-\delta_{2n}(N-1)\right].$$ $K$ is half the step-one difference of the shell gap: a closure produces a dipole in $K$ because $\delta_{2n}$ peaks there.

#### Five-point indicator.

The five-point odd--even indicator in the binding-energy convention, $$\begin{gathered}
\Delta^{(5)}(N)=\tfrac{(-1)^N}{8}\big[B(N+2)-4B(N+1)\\
+6B(N)-4B(N-1)+B(N-2)\big],
\end{gathered}$$ is the smoothed three-point one, $$\Delta^{(5)}(N)=\tfrac14\left[\Delta^{(3)}(N-1)+2\Delta^{(3)}(N)+\Delta^{(3)}(N+1)\right],$$ so that differences of $\Delta^{(5)}$ are smoothed versions of $R^{\mathrm{OES}}$ and carry no information beyond it.

#### Odd-nucleon quenching is a mixed fourth difference.

Writing $\delta^2_x f(x)=f(x+1)-2f(x)+f(x-1)$, $$\begin{aligned}
C_{\Delta,n}(Z,N)&=-\tfrac14(-1)^N\,\delta^2_N\delta^2_Z\,\mathrm{ME}(Z,N),\\
C_{\Delta,n}(Z,N)&=(-1)^{N+Z}\,C_{\Delta,p}(Z,N).
\end{aligned}$$ The nine-point stencil is the outer product $(1,-2,1)\otimes(1,-2,1)/4$, which gives $\sum w^2=2.25$ (Table I). The neutron and proton forms of $C_\Delta$ are therefore one quantity for odd--odd and even--even nuclei and differ only in sign for odd-$A$ nuclei. $C_\Delta$ is the unit-step analogue of the proton--neutron interaction indicator $\delta V_{pn}$, which uses steps of two \[31\]. For an odd--odd centre (odd $N$) the stencil weights the mass excess of the odd--odd nucleus by $+1$, its four odd-$A$ neighbours by $-\tfrac12$ and the four even--even corners by $+\tfrac14$, i.e. it is a difference of the type used to estimate the residual interaction between the unpaired proton and the unpaired neutron. On AME2026 the identity holds for all 3131 nuclides where both forms are defined (largest difference 0 keV).

## Uncertainties

For any filter the variance is $w^{\mathsf T}Cw$ with $C$ the mass covariance matrix, reducing to $\sum_k w_k^2\sigma_k^2$ without correlations. Neighbouring filter values share masses (each $\mathrm{ME}$ enters four $R_n$ values), so combinations must be propagated through their own kernel, never by adding the variances of the $R_n$ values they combine; for $G_{\mathrm{OES}}$ with equal mass errors the naive sum understates $\sigma$ by a factor $\sqrt{4.5/2.5}=1.34$. Table I lists the kernels.

In the absence of all covariances report $\sigma_{\mathrm{diag}}=(\sum w_i^2\sigma_i^2)^{1/2}$ only as a diagonal approximation; the arbitrary-correlation upper bound is $\sigma_{\max}=\sum |w_i|\sigma_i$. The official AME2026 covariance matrix contains 1491 diagonal entries and 1,112,286 lower-triangle records, including non-ground-state/special entries. 1338 non-extrapolated ground-state diagonals match the mass IDs. Conversion from nano-u squared uses $(0.00093149410242\ {\mathrm{keV}})^2$. A stencil receives full propagation only if every matrix entry exists, the diagonal agrees within the documented 2% or 0.001-keV tolerance, and the submatrix passes a positive-semidefinite numerical check. Complete covariance is available for 3249 of 27,602 non-extrapolated non-$R$ rows; the median full-to-diagonal uncertainty ratio is 0.993 (5th--95th percentiles 0.368--1.002). No omitted matrix entry is set to zero. This does not resolve secondary-mass or cross-edition correlations.

**Table I.** Kernels of the filters (shown for an isotopic chain). $n$: number of masses; with equal mass errors $\sigma_m$, the filter uncertainty is $\sigma_m\sqrt{\sum w^2}$.

  Filter                       Masses used                    $n$   $\sum w^2$  Measures
  ---------------------------- ----------------------------- ----- ------------ ----------------------------------------------
  $\Delta^{(3)}$               $N\!-\!1,N,N\!+\!1$             3       1.50     odd--even indicator (pairing $+$ mean field)
  $R_n,\;R_n^{\mathrm{OES}}$   $N\!+\!1,N,N\!-\!2,N\!-\!3$     4       2.50     gradient of $\Delta^{(3)}$ over two neutrons
  $K$                          $N\!+\!2\ldots N\!-\!3$         6       3.00     shell curvature, OES-suppressed
  $\bar A$                     $N\!+\!2\ldots N\!-\!3$         6       1.75     OES gradient, background-suppressed
  $G_{\mathrm{OES}}$           $N_0\!-\!3\ldots N_0\!+\!4$     8       4.50     curvature of $\Delta^{(3)}$
  $C$                          12 nuclides, 3 chains          12       3.75     odd-nucleon contrast of the gradient

# Data and methods

## Data, models and statistical methods

#### Masses.

The primary data are the unrounded atomic mass excesses of AME2026  \[8, 9\]: 3723 ground states, of which 2687 are measured; values marked \# are extrapolated by the evaluators. AME2020 \[5, 6\] and AME2016 enter through NUBASE2020 \[7\] and NUBASE2016 \[65\], whose ground-state values are those of the corresponding AME but rounded. Rounding changes the 31159 clean filter values by 1.12 keV rms and at most 9.9 keV, never more than 0.18 of their uncertainty (tested on AME2026, rounded NUBASE2026 \[10\] against the unrounded table).

#### Selection.

A filter value is *clean* when every mass in its kernel is measured and $Z\ge8$: 2151 neutron and 1945 proton $R$ values, with median propagated uncertainties of 9.7 and 10.2 keV. Statistics over the chart use $A\ge40$ where stated.

#### Models.

For each of four model families we use the newest table that could be obtained and checked: WS4 \[44\] (macroscopic--microscopic, without the radial-basis-function correction), HFB-27 \[45\] (Skyrme--HFB, axial), FRDM-2012 \[46\] (finite-range droplet plus folded-Yukawa) and BSkG4 \[47\] (Skyrme--HFB on a 3D mesh). WS4, HFB-27 and FRDM-2012 are the RIPL-4 files \[66\]; BSkG4 is the table distributed with nucleardatapy 1.0.2. Newer members of two families exist (HFB-30--32; BSkG5 \[48\]) but their tables were not obtainable here. WS4 is still the latest version of its family; its radial-basis-function extension WS4+RBF lowers the mass rms to about 170 keV \[44\], but that correction is fitted to the measured masses themselves, so its filter values for measured nuclei would partly reproduce the data rather than test the model. Read independently, the four tables reproduce their published accuracies on the same 2457 AME2020 masses (Table II). The same kernels are applied to the model tables, and residuals are always of the filter (experiment $-$ model). The *zero-reference skill* is $1-\langle(F_{\mathrm{exp}}-F_{\mathrm{mod}})^2\rangle/\langle F_{\mathrm{exp}}^2\rangle$; a negative value means that the model does worse than predicting zero everywhere.

**Table II.** Mass rms (keV) of the four model tables against measured masses with $N,Z\ge8$ (number of masses in brackets).

                            WS4       HFB-27        FRDM-2012        BSkG4
  ---------------- ------------ ------------ ---------------- ------------
  AME2020 (2457)            295          518              606          633
  AME2026 (2591)         307.00       531.82           612.90       632.18
  published          295 \[66\]   518 \[66\]   560 \[46\]$^a$   633 \[47\]

\
$^a$ on 2149 AME2003 masses; the other published values refer to the same 2457 AME2020 masses.

#### Correlated samples and fits.

Filter values on one chain share masses, so every confidence interval comes from a chain (block) bootstrap \[67\]: whole isotopic (or isotonic) chains are resampled with replacement (4000 replicas for means, 1000 for zero-reference skills, 400 for the Theil--Sen line, 200 for the pairing-law refits). Fitted curves are shown with their 95% bootstrap bands. Rank (Spearman) correlations and Theil--Sen slopes \[68\] are used because the Pearson coefficient and least squares are dominated by a few light nuclei.

#### Smooth pairing law.

$\Delta^{(3)}$ values with $A\ge40$, $|N-Z|\ge4$ and at least three nucleons from a magic number are fitted separately for odd and even parity with $\Delta^{(3)}=c\,A^{-\alpha}(1-\beta I^2)$, $I=(N-Z)/A$. The fitted odd-parity law, differenced along chains, gives the gradient that a smooth pairing law would produce.

#### Edition comparison.

For two editions we classify every nuclide as measured in both, newly measured (extrapolated before), new, or measured before and extrapolated now. A measured mass is *revised* when it moved by more than $3\sigma_{\mathrm{old}}$ and by at least 0.5 keV; the floor removes shifts far below every filter uncertainty that, for the most precise light masses, can come from table rounding alone. A filter value carries *new information* when it is clean in the new edition and was not clean in the old one. For each such value the old edition supplies a prediction built from the evaluators' extrapolated masses (the \"old systematics\"), and $z_{\mathrm{sys}}=(F_{\mathrm{new}}-F_{\mathrm{old}})/(\sigma_{\mathrm{new}}^2+\sigma_{\mathrm{old}}^2)^{1/2}$. A value is a *candidate* when $|z_{\mathrm{sys}}|>2$ and all four models miss it in the same direction with $\min_m|z_m|>1$.

# Comparison with established mass filters

Local mass filters have a long history, and the filters of Sec. II should be judged against them. Three families are in common use.

#### Odd--even indicators.

The three-, four- and five-point formulas $$\begin{aligned}
\Delta^{(3)}(N) &= \tfrac12(-1)^N[\mathrm{ME}(N{+}1)-2\mathrm{ME}(N)+\mathrm{ME}(N{-}1)], \\
\Delta^{(4)}(N) &= \tfrac14(-1)^N\big[\mathrm{ME}(N{+}1)-3\mathrm{ME}(N)\\
&\qquad+3\mathrm{ME}(N{-}1)-\mathrm{ME}(N{-}2)\big], \\
\Delta^{(5)}(N) &= \tfrac18(-1)^{N+1}\big[\mathrm{ME}(N{+}2)-4\mathrm{ME}(N{+}1)\\
&\quad+6\mathrm{ME}(N)-4\mathrm{ME}(N{-}1)\\
&\quad+\mathrm{ME}(N{-}2)\big] 
\end{aligned}$$ are designed to measure the pairing gap \[19, 21, 20\]. Each returns $\Delta$ for a pure staggering surface $\mathrm{ME}=-\Delta[1+(-1)^N]/2$ (the normalisation used here), and the longer formulas remove more of the smooth background. At even $N$, $\Delta^{(3)}$ also contains the spacing of the single-particle levels near the Fermi surface \[21, 22\].

#### Shell-gap indicators.

The two-neutron shell gap $\delta_{2n}(N)=S_{2n}(N)-S_{2n}(N{+}2)=\mathrm{ME}(N{-}2)-2\mathrm{ME}(N)+\mathrm{ME}(N{+}2)$ \[1\] is a second difference over nuclei of one parity, so it is blind to any constant staggering. It peaks at magic numbers.

#### Double differences.

The double difference $\delta V_{pn}(Z,N)=-\tfrac14[\mathrm{ME}(Z,N)-\mathrm{ME}(Z,N{-}2)-\mathrm{ME}(Z{-}2,N)+\mathrm{ME}(Z{-}2,N{-}2)]$ \[31\] estimates the average interaction between the last two protons and the last two neutrons.

## Test protocol

Every filter in Table III is a fixed linear combination of masses, so its response to any mass surface can be computed exactly. We apply each filter to seven model surfaces:

-   a polynomial background in $N$;

-   a constant staggering of size $\Delta$;

-   a staggering whose size changes linearly along the chain, $\Delta(N)=\Delta_0+g(N-N_0)$ ("slope");

-   a staggering whose size changes quadratically, $\Delta(N)=\Delta_0+\tfrac c2(N-N_0)^2$ ("curvature");

-   a shell kink, in which $S_{2n}$ drops by 1 MeV at $N=M$;

-   a smooth proton--neutron term $aNZ$;

-   an odd--odd staggering $\varepsilon$, an extra binding of nuclei with both $N$ and $Z$ odd.

For each filter we also give its white-noise gain $\sqrt{\sum w^2}$, its frequency response $|H(k)|$ along a chain, and the cosine between its weights and the weights of every other filter at the same stored position. On AME2026 we then compare all filters with the clean-value selection and the four models of Sec. III A, using the same chain bootstrap. The complete tables of responses, kernel cosines, correlations and zero-reference skills are given in the Supplemental Material.

**Table III.** Established (top) and new (bottom) mass filters. Columns: $n_m$, number of masses; Bkg., highest polynomial degree in $N$ removed exactly (for the two-dimensional filters, the class of surfaces removed); $\Delta$, response to a constant staggering, in units of its size; Slope, response to a staggering whose size changes by $g$ per neutron, in units of $g$ (for the gap indicators it is carried by the local value $\Delta(N)$); Kink, peak response in keV to a 1 MeV drop of $S_{2n}$, with the number of responding positions in brackets; $\sqrt{\sum w^2}$, white-noise gain; $n$, number of clean AME2026 values; EV, range of zero-reference skill over WS4, HFB-27, FRDM-2012 and BSkG4. "lin. $N$ or $Z$": any surface linear in $N$ or in $Z$. $R_n$ is not listed: $R^{\mathrm OES}=(-1)^N R_n$, so its entries are the same except that its slope response alternates in sign ($\pm2$).

  Filter                      Measures                    $n_m$              Bkg.   $\Delta$         Slope       Kink   $\sqrt{\sum w^2}$    $n$                               EV
  --------------------------- ------------------------- ------- ----------------- ---------- ------------- ---------- ------------------- ------ --------------------------------
  $\Delta^{(3)}$ \[21, 20\]   pairing gap                     3                 1          1   $\Delta(N)$    250 (1)                1.22   2356                       0.90--0.96
  $\Delta^{(4)}$ \[19, 20\]   pairing gap                     4                 2          1   $\Delta(N)$    125 (2)                1.12   2246                       0.91--0.97
  $\Delta^{(5)}$ \[19, 20\]   pairing gap                     5                 3          1   $\Delta(N)$    125 (3)                1.05   2141                       0.92--0.97
  $\delta_{2n}$ \[1\]         shell gap, one parity           3                 1          0             0   1000 (3)                2.45   2170                       0.90--0.96
  $\delta V_{pn}$ \[31\]      smooth $pn$ interaction         4     $f(N){+}g(Z)$          0             0          0                0.50   2077                       0.96--0.98
  $R^{\mathrm OES}$           OES slope                       4                 2          0          $+2$    250 (2)                1.58   2151   $-$`<!-- -->`{=html}0.30--0.60
  $K$                         shell curvature                 6                 2          0             0    250 (4)                1.73   2040                       0.23--0.73
  $\bar A$                    OES slope, $\perp K$            6                 3          0          $+2$    125 (4)                1.32   2040   $-$`<!-- -->`{=html}0.69--0.49
  $G_{\mathrm OES}$           OES curvature                   8                 4          0             0    250 (6)                2.12   1848   $-$`<!-- -->`{=html}0.32--0.57
  $C_\Delta$                  odd--odd staggering             9   lin. $N$ or $Z$          0             0          0                1.50   1970                       0.11--0.80

![image](figures/fig12_filter_comparison.png){width="5.8in"}

**Figure 4.** Established versus new filters. (a) Frequency responses along a chain, each normalised to its maximum. The established odd--even indicators pass $k=\pi$, which is the staggering itself. $\delta_{2n}$ peaks at $k=\pi/2$. The new filters vanish at $k=\pi$ and are band-pass. (b) A synthetic chain with a smooth liquid-drop-like background, a shell kink at $N=82$ and a pairing gap that grows by 60 keV per neutron between $N=90$ and 100. $\Delta^{(3)}$ follows the gap and also responds to the kink. $\delta_{2n}$ responds to the kink on top of the offset set by the background curvature. $K$ responds only to the kink. $\bar A$ measures the growth of the gap. (c) Zero-reference skill of the four models on AME2026 for each filter, with 95% chain-bootstrap intervals (bars that extend below $-1.2$ are cut).

## What the established filters measure

The odd--even indicators measure the gap itself. They return exactly $\Delta$ for a constant staggering, and their AME2026 values have an rms of 1192 keV ($\Delta^{(3)}$) and a median of 992 keV away from closures. A change of the gap along a chain, the subject of this work, therefore appears only as a small difference between large numbers. At a closure, $\Delta^{(3)}$ also responds to the kink with 250 keV per MeV drop of $S_{2n}$, which is the known mixing of pairing and mean-field contributions \[21, 22\]. $\Delta^{(3)}$ and $\Delta^{(5)}$ are almost redundant on the data (Spearman $\rho$ = 0.87).

$\delta_{2n}$ rejects a constant staggering and a linear slope, but it removes only a linear background. The smooth curvature of the mass surface therefore leaves an offset: away from closures the median of $\delta_{2n}$ is 692 keV, against $-$`<!-- -->`{=html}9 keV for $K$. Because $\delta_{2n}$ uses one parity at a time, staggering whose size curves along the chain leaks into it unevenly: the leak is $-4c$ at even $N$ and $0$ at odd $N$, so it does not average out. Eq. (15) shows that $K=\tfrac12[\delta_{2n}(N)-\delta_{2n}(N{-}1)]$ is the derivative of $\delta_{2n}$ across the two parities. It removes the quadratic background, still rejects constant and linear staggering, and its leak from curvature, $\pm2c$, changes sign between neighbouring positions and cancels on average.

## What the new filters add

The comparison with the established filters gives four results.

#### The staggering is removed exactly, not subtracted with a model.

Every new filter returns zero for any constant staggering and for any smooth background up to degree 2 ($R^{\mathrm OES}$, $K$), 3 ($\bar A$) or 4 ($G_{\mathrm OES}$). Changes of the staggering and of shell structure therefore appear directly, without fitting a smooth mass formula first. Their rms values on AME2026 are 245 keV for $\bar A$, 340 keV for $R^{\mathrm OES}$ and 480 keV for $K$, compared with 1192 keV for $\Delta^{(3)}$.

#### The slope of the staggering is measured directly, and separately from shell curvature.

$R^{\mathrm OES}$ and $\bar A$ return $2g$ for a staggering whose size changes by $g$ per neutron. $K$ and $G_{\mathrm OES}$ return zero for the same surface. Of the established filters, only the difference of two $\Delta^{(3)}$ values measures this slope, and that difference is $R^{\mathrm OES}$ itself.

In frequency (Fig. 4a), a staggering whose size changes slowly fills sidebands close to $k=\pi$. There the response grows linearly with the distance from $k=\pi$ for $R^{\mathrm OES}$ and $\bar A$, but quadratically for $K$. This is why $R^{\mathrm OES}$ and $\bar A$ see the slope of the staggering while $K$ rejects it. The synthetic chain in Fig. 4b shows the separation directly:

-   $K$ responds only at the kink, with $\pm$`<!-- -->`{=html}250 keV;

-   $\bar A$ returns $2g=120$ keV in the region where the gap grows;

-   $\bar A$ also responds to the kink with 125 keV, which is why the $K$--$\bar A$ analysis of Sec. V G excludes the neighbourhood of closures.

#### An orthogonal pair.

Filters that one would naturally use together among the established ones share noise. The cosine between their weights is 0.67 for $\Delta^{(3)}$ and $\delta_{2n}$, and 0.71 for $\delta_{2n}$ and $K$. For $K$ and $\bar A$ it is exactly 0 at both parities, so errors of equal size in the masses give no correlation between them (Sec. V G). Over the whole chart, $K$ has weak pooled rank correlations with the established filters: $\rho$ = 0.00 with $\Delta^{(3)}$ and $\rho$ = 0.15 with $\delta_{2n}$.

#### The odd--odd staggering separately from the smooth $pn$ interaction.

$\delta V_{pn}$ returns $-a$ for a smooth term $aNZ$ and is blind to an odd--odd staggering $\varepsilon$. $C_\Delta$ is blind to any term linear in $N$ or $Z$, including $aNZ$, and returns $\pm\varepsilon$. A term proportional to $N^2Z^2$ survives. The pooled rank correlation between $C_\Delta$ and $\delta V_{pn}$ is 0.0057 over 1857 common positions. Stratification by $(Z\bmod2,N\bmod2)$ gives $+0.695$ (462), $+0.684$ (469), $-0.682$ (465), and $-0.684$ (461); multiplying the contrast by $(-1)^Z$ gives $+0.687$. Pooling masks parity structure. Neither a small pooled coefficient nor orthogonality of selected kernels proves independence.

## Discrimination between models

Figure 4c uses zero as reference. For a fixed accepted set, define residual $e_i=y_i-\hat y_i$, RMS residual, signed bias, and three descriptive scores$$Q_b=1-\frac{\langle e^2\rangle}{\langle(y-b)^2\rangle},$$where $b=0$, the sample mean, or the corresponding parity-class mean. These empirical references may use the target sample and are not trained predictors. Negative scores imply a larger mean-square residual than the chosen baseline. For neutron $\Delta_3$ (2340 common positions), zero-reference scores are 0.965, 0.897, 0.950 and 0.916, whereas mean-reference scores are 0.778, 0.348, 0.683 and 0.473. High positive means can inflate zero-reference skill.

The new filters separate the models. Their zero-reference skills run from $-$`<!-- -->`{=html}0.69 to 0.80, and for each filter the four models differ by at least 0.49. For $K$, WS4 explains 0.73 \[0.68, 0.77\] and HFB-27 0.23 \[0.03, 0.38\]. For $\bar A$, HFB-27 gives $-$`<!-- -->`{=html}0.69 \[$-$`<!-- -->`{=html}1.15, $-$`<!-- -->`{=html}0.36\]: it is worse than predicting zero. For $C_\Delta$, the range is from 0.11 (BSkG4) to 0.80 (WS4).

Intersecting the five new diagnostics $R^{\mathrm{OES}},K,\bar{A},G_{\mathrm{OES}},C$ gives 1614 neutron and 1348 proton locations. Neutron $K$ mean-reference scores are 0.730, 0.308, 0.539, 0.392, compared with $C$ scores 0.304, -1.482, -0.519, -0.787. For protons the respective $K$ scores are 0.632, 0.251, 0.437, 0.268 and $C$ scores 0.095, -2.135, -0.677, -0.921. All four models give larger zero-reference skill for $K$ than for the other four diagnostics on both supports. This ranking describes the available mass tables and may reflect different variance scales, shared residuals and model calibration.

The new filters come at a cost. They need 4--12 masses instead of 3--5, which reduces the number of clean values by up to a fifth ($\Delta^{(3)}$: 2356; $G_{\mathrm OES}$: 1848). Their noise gains, 1.32--2.12, lie between those of $\Delta^{(3)}$ (1.22) and $\delta_{2n}$ (2.45).

# Results on AME2026

## Following a feature through the neutron filters

In Fig. 5, the large positive and negative even-$N$ increments in Sn share the same $N=82$ three-point value. Their sum, $1276.4425-1789.7370=-513.2945$ keV, measures the net change from 80 to 84. In Pb the corresponding sum is only $1044.7275-1040.2120=4.5155$ keV. Thus comparable peak responses can coexist with very different changes across a closure. The shared peak cancels algebraically. The endpoint differences use six masses with weights $(-1,2,-1,1,-2,1)/2$ at offsets $(-3,-2,-1,1,2,3)$. Their diagonal standard uncertainties are 4.06 keV for Sn and 0.83 keV for Pb. The bounds allowing arbitrary correlations are 8.71 and 1.25 keV, respectively. In Zr, the odd-$N$ increment at 59 reaches $+786.96$ keV while the even-$N$ increment at 60 is $-21.17$ keV. Selecting only even nuclei would obscure the strongest local change. These chains illustrate response patterns and were selected for contrast.

![image](figures/rn_chains.png){width="5.8in"}

**Figure 5.** AME2026 three-point indicator, residual and parity-adjusted increment. Blue circles and orange squares connect even and odd neutron numbers separately. Vertical guides mark 82, 126 and 60. The last is a comparison coordinate. Bars on the two residual rows show diagonal uncertainties, often smaller than the symbols.

## Does the Sn--Pb contrast persist across chains?

$$\begin{aligned}
 T_n(Z;M)&=R_n^{\mathrm OES}(M)+R_n^{\mathrm OES}(M+2)\\
 &=\Delta^{(3)}_n(M+2)-\Delta^{(3)}_n(M-2).
\end{aligned}$$ Figure 6 compares the four closures. At fixed $Z$ the central term cancels exactly. Thus $T_n$ compares staggering at two even endpoints across the closure. It does not measure the central shell gap. The mass-excess weights at offsets $(-3,-2,-1,1,2,3)$ are $(-1,2,-1,1,-2,1)/2$. Direct evaluation agrees with the sum for all 60 chains with $Z\ge8$ and six nonextrapolated masses. In order of increasing $M$, the medians are $-412.6,-401.3,-207.6,+83.5$ keV. Different proton coverage precludes inferring a universal mass trend from these medians.

At $M=82$, Sn minus Te gives $-305.7$ keV. At $M=126$, Pb minus Po gives $-112.3$ keV. The respective diagonal standard uncertainties are 6.0 and 3.9 keV, with upper bounds of 16.7 and 8.2 keV allowing arbitrary correlations. Cd and Hg lack complete sets on the lower-$Z$ side. These comparisons are therefore one-sided. The small endpoint difference in Pb still distinguishes it from Po.

On the same 60 positions, unweighted rms errors for WS4, HFB-27, FRDM-2012 and BSkG4 are 270, 362, 303 and 375 keV, respectively, against 362 keV for a constant zero prediction. WS4 has the lowest aggregate error yet gives only $-73.5$ keV for Sn compared with the evaluated $-513.3$ keV. This descriptive comparison does not establish out-of-sample performance.

![image](figures/endpoint.png){width="5.8in"}

**Figure 6.** Endpoint differences at four neutron closures. Solid blue circles and dashed red squares connect even and odd $Z$, respectively. Thick bars show diagonal standard uncertainties and thin grey bars their upper bounds for arbitrary correlations. Vertical scales differ. Each $n$ counts chains.

## Chart maps

Figure 7 shows the four main filters for neutrons; the accompanying file *chart_p.pdf* gives the proton maps. The magic numbers appear in $R^{\mathrm{OES}}$ as pairs of extreme stripes, because $\Delta^{(3)}$ at a magic even number contains the shell gap, which enters $R^{\mathrm{OES}}$ at $M$ and $M+2$ with opposite signs. $K$ turns each closure into a dipole (Eq. 15) and shows weaker bands at the onset of deformation near $N\approx60$ and $N\approx90$. $\bar{A}$ is positive in the first neutrons after $N=50$, 82 and 126 and mostly negative inside open shells. $C$ is a fine-grained pattern of rms 150 keV with a 43 keV difference between parity means (mean $21$ keV for odd and $-22$ keV for even $Z$). The clean neutron rms values are 480 keV for $K$ and 245 keV for $\bar{A}$.

![image](figures/chart_n.png){width="5.8in"}

**Figure 7.** Neutron filters at tabulated integer $N$. The paired filters $K$ and $\bar A$ combine entries at $N$ and $N+1$, with mass kernels centered at $N-1/2$. Blue indicates negative values and red positive values, saturated at the scale limits. Grey marks nonextrapolated masses lacking a qualifying filter value. Dotted lines indicate shell closures.

## Mass dependence and a smooth pairing law

The fit below summarizes the selected sample. Parity, isospin and mass are correlated, and extrapolation beyond the fitted domain requires independent tests. The rms of $R^{\mathrm{OES}}$ falls with $A$ , far more slowly than a smooth pairing law would give: a power law fitted to $|R^{\mathrm{OES}}_n|$ for $A\ge40$ has exponent $-0.63$. A smooth $\Delta^{(3)}\approx12A^{-1/2}$ MeV would give gradients of about $-12$ keV at $A=100$ and $-4$ keV at $A=200$, 10 to 50 times smaller than observed: $R^{\mathrm{OES}}$ is dominated by local structure.

Even-parity $\Delta^{(3)}$ exceeds odd-parity $\Delta^{(3)}$ on average by a factor 1.22 for neutrons and 1.70 for protons (Fig. 8 ), as expected if the even-parity value carries a mean-field (level-spacing) term in addition to pairing \[21, 22\]; the even-parity law also falls faster with $A$. Differenced along isotopic chains, the odd-parity law predicts a mean $R^{\mathrm{OES}}_n$ of $-41.2$ keV against the observed $-35$ keV. Along isotonic chains it fails: it predicts $+40.2$ keV because adding protons lowers $I$, whereas the observed proton mean is $-5$ keV with a 68% interval of $[-10,0]$ keV.

![image](figures/fig6_pairing_law.png){width="5.8in"}

**Figure 8.** $\Delta^{(3)}$ against $A$ for odd (squares) and even (circles) parity, neutrons (a) and protons (b), at least three nucleons from a closure and $|N-Z|\ge4$. Curves: fitted $c\,A^{-\alpha}(1-\beta I^2)$ at the median $I$ of the fit sample; shaded bands: 95% intervals of the curve from 200 refits on chain-resampled data.

## Parity dependence beyond shell closures

Averaging $R^{\mathrm{OES}}$ over $M+3\ldots M+6$ beyond each magic number $M$ uses $\Delta^{(3)}$ only from $M+1$ upward, so the closure spike is excluded. Figure 9 and Table IV show the original chain summaries. We report $R^{\mathrm{OES}}$ within selected offsets $+3$ to $+6$ of a closure as an unweighted location mean, using 30,000 chain-block bootstrap replicates, adjacent-chain pairs as a sensitivity check, equal-chain averages and complete-window estimates. The $A\ge40$ all-chart means are -34.87 keV (neutron) and -4.69 keV (proton); removing these post-closure windows gives -47.46 and -22.56 keV, respectively. The post-closure reference is therefore not the all-chart mean.

For neutron closures 28, 50, 82 and 126 the estimated means are +54.4, +50.3, +55.7 and +21.9 keV with 55, 77, 88 and 45 positions. For proton closures 28, 50 and 82 they are +112.7, +79.3 and +72.6 keV with 80, 112 and 105 positions. The marginal interval for neutron 28 reaches approximately zero and the adjacent-chain interval includes zero; neutron 126 also includes zero. A conservative Bonferroni percentile adjustment over the 28 reported closure/window combinations for the primary window leaves positive lower bounds for neutron 50/82 and proton 50/82, but not neutron 28/126 or proton 28. Other windows can change inference; the procedure conditions on the observed chains and is not a complete treatment of spatial dependence.

The parity split shows what drives the rise. After $N=28$ it is carried by the odd-$N$ entries (108 keV against 2 keV for even $N$), consistent with pairing-gap changes. After $N=50$ it is dominated by the even-$N$ entries (76 against 25 keV), consistent with level spacing. After $N=82$ and after all three proton closures both parities rise together. The four models disagree with each other: WS4 has the wrong sign only after $N=28$; HFB-27 after $N=126$ and $Z=82$; FRDM-2012 after $N=50$, 82, 126 and $Z=50$; BSkG4 only after $N=126$, where the data do not fix the sign. HFB-27 and BSkG4 overshoot after $N=28$ and 50 by factors of 3--4.

![image](figures/closure_revised.png){width="5.8in"}

**Figure 9.** Mean increments at offsets 3 through 6. Thick segments give pointwise 95% chain-bootstrap intervals. Thin segments show Bonferroni-adjusted intervals for 28 comparisons. Panel (b) separates odd and even positions. Model means appear in Table IV.

**Table IV.** Post-closure mean $R^{\mathrm{OES}}$ (keV) over $x=M+3\ldots M+6$ with 68% chain-bootstrap intervals, split by the parity of $x$, and model means over the same nuclides.

  Closure                   $n$   chains                                mean \[68%\]                                      odd $x$                    even $x$                                    WS4                    HFB-27                FRDM-2012                    BSkG4
  ---------------------- ------ -------- --------------------------------------------------------------------------- ------------------ ----------------------------------- ------------------------ ------------------------- ------------------------ ------------------------
  $N=28$                     55       16                               +54 \[25, 84\]                                 +108 \[59, 158\]   +2 \[$-$`<!-- -->`{=html}36, 40\]    $-$`<!-- -->`{=html}37                      +208                      +41                     +176
  $N=50$                     77       22                               +50 \[42, 58\]                                  +25 \[11, 38\]             +76 \[69, 83\]                                 +28                      +186   $-$`<!-- -->`{=html}16                     +175
  $N=82$                     88       24                               +56 \[47, 65\]                                  +59 \[47, 72\]             +52 \[44, 60\]                                 +35                      +143    $-$`<!-- -->`{=html}5                     +109
  $N=126$                    45       13                                +22 \[2, 42\]                                  +42 \[23, 60\]    +1 \[$-$`<!-- -->`{=html}25, 27\]                       +22   $-$`<!-- -->`{=html}138   $-$`<!-- -->`{=html}58   $-$`<!-- -->`{=html}30
  $Z=28$                     80       25                              +113 \[79, 146\]                                +134 \[90, 175\]            +91 \[59, 124\]                                +60                      +236                       +1                     +180
  $Z=50$                    112       35                               +79 \[66, 91\]                                  +81 \[65, 98\]             +77 \[66, 88\]                                 +58                      +142   $-$`<!-- -->`{=html}22                     +145
  $Z=82$                    105       33                               +73 \[58, 87\]                                  +70 \[51, 88\]             +75 \[64, 86\]                                 +31    $-$`<!-- -->`{=html}12                      +16                     +140
  all ($n$) ($A\ge40$)     2013           $-$`<!-- -->`{=html}35 \[$-$`<!-- -->`{=html}38, $-$`<!-- -->`{=html}32\]                                                                                                                                     
  all ($p$) ($A\ge40$)     1803                      $-$`<!-- -->`{=html}5 \[$-$`<!-- -->`{=html}10, 0\]                                                                                                                                                

## Model comparison on matched samples

Figure 10 compares the filters with the four models over common sets. For every model, and for neutrons and protons alike, shell curvature $K$ is the best-reproduced filter and the odd-nucleon contrast $C$ the worst on the common five-filter support. The relative performance of $G_{\mathrm{OES}}$, $R^{\mathrm{OES}}$ and $\bar{A}$ varies by model. In quiet mass ranges, a residual rms exceeding the signal rms can arise from excess fluctuations, a phase mismatch or systematic bias. Figure 10b alone cannot distinguish these possibilities.

![image](figures/fig5_models.png){width="5.8in"}

**Figure 10.** (a) Zero-reference skill of each filter by each model (bars: neutrons with 68% chain-bootstrap intervals; dashes: protons). (b) rms of the $R^{\mathrm{OES}}_n$ residual versus $A$ for each model, with the rms of the experimental signal (black).

A window-by-window comparison of $G_{\mathrm{OES}}$ with the four models finds 5 windows that all four models miss in the same direction with $\min_m|z_m|>2$ (largest 2.63): Ca and Sc at $N=27$--30, Ca at $N=29$--32, Rb at $N=50$--53 and the proton window $Z=30$--33 at $N=39$. All straddle a closure, and in each the models underestimate how sharply $\Delta^{(3)}$ changes across it (Supplemental Material). Because about 3000 windows are tested and the model residuals are correlated, no individual window is claimed as an anomaly.

## Shell curvature and odd--even gradient: a weak, robust anticorrelation

Away from closures (position $N+\tfrac12$ more than three nucleons from every magic number, $A\ge40$) the neutron values of $K$ and $\bar{A}$ are anticorrelated (Fig. 11): Spearman $-$`<!-- -->`{=html}0.32 with a 95% chain-bootstrap interval of $-$`<!-- -->`{=html}0.39 to $-$`<!-- -->`{=html}0.26 ($n=1525$), Theil--Sen slope $-$`<!-- -->`{=html}0.32 (95%: $-$`<!-- -->`{=html}0.37 to $-$`<!-- -->`{=html}0.26). The association is weak: it accounts for about 10% of the rank variance. It is nevertheless robust: the coefficient is $-$`<!-- -->`{=html}0.30 for even and $-$`<!-- -->`{=html}0.34 for odd $N$, between $-$`<!-- -->`{=html}0.38 and $-$`<!-- -->`{=html}0.22 in each of four mass ranges, and negative within 88% of the 74 chains with at least eight points. Shifting the entire average sequence would destroy the adjacent-pair construction. The association is strongest in the shape-transition

regions ($N=56$--62, $Z=36$--42 and $N=86$--94, $Z=58$--66: $-$`<!-- -->`{=html}0.65, $n=128$) and remains at $-$`<!-- -->`{=html}0.26 without them. Protons show the same sign (Spearman $-0.27$, $n=1186$).

Let $E$ and $O$ be the even- and odd-index $R^{\mathrm{OES}}$ values in an adjacent pair. Irrespective of stored parity, $K=E-O$ and $\bar A=(E+O)/2$. Hence

$$\operatorname{Cov}(K,\bar A)=\tfrac12[\operatorname{Var}(E)-\operatorname{Var}(O)].$$

This identity holds regardless of correlations between $E$ and $O$. In the 1525 clean neutron pairs with $A\ge40$ and pair label more than three nucleons from conventional closures, $\sigma_E=118.326$ and $\sigma_O=156.657$ keV, giving covariance $-5270.126$ keV$^2$, Pearson $-0.2852$ and Spearman $-0.3231$. For WS4, HFB-27, FRDM-2012 and BSkG4, Spearman coefficients are $+0.438,-0.362,+0.020,-0.441$; the covariance sign in each model follows its parity variance difference.

A circular rotation of each contiguous unique odd-index sequence within an isotopic chain, with repeated pair assignments reconstructed, yields a mean rank coefficient of $-0.273$ (central 95% of 2500 rotations: $[-0.289,-0.257]$). It demonstrates that a strong negative association can survive removal of local alignment; the rotation is not a calibrated physical null or a significance test.

We estimate the contribution of diagonal mass noise. The $K$ and $\bar{A}$ kernels are orthogonal, so uncorrelated mass errors of *equal* size induce no covariance; with the actual, unequal AME2026 uncertainties the induced covariance $\sum_k w^K_k w^{\bar{A}}_k\sigma_k^2$ summed over the sample corresponds to a Pearson coefficient of $-$`<!-- -->`{=html}0.02, about 7% of the observed $-$`<!-- -->`{=html}0.29.

Where $S_{2n}$ bends upward ($K<0$, as at the onset of deformation) $\Delta^{(3)}$ tends to grow, and where $S_{2n}$ bends downward it tends to fall. HFB-27 ($-$`<!-- -->`{=html}0.36) and BSkG4 ($-$`<!-- -->`{=html}0.44) reproduce the anticorrelation, FRDM-2012 shows none (+0.02), and WS4 has the opposite sign (+0.44).

![image](figures/parity_revised.png){width="5.8in"}

**Figure 11.** All 1525 neutron pairs are shown without clipping. The histogram gives rank correlations from 2500 rotations of the unique odd-index sequences within chains, retaining repeated pair assignments. The red line marks the observed coefficient. The rotation ensemble illustrates sensitivity to alignment.

## Odd-nucleon quenching deepens next to doubly magic nuclei

The odd-nucleon contrast $C_\Delta$ (Eq. 13) is predominantly negative across the chart: an unpaired proton lowers the neutron $\Delta^{(3)}$ by about 230 to 430 keV on average, and an unpaired neutron does the same for protons (Fig. 12a). The chart-average quenching is weakest at and just beyond a closure, $-235$ keV at $d=N-M=1$ (68%: $-259$ to $-213$, $n=32$).

The chains next to doubly magic cores behave the opposite way (Fig. 12b, Table V). For Sb beyond $^{132}$Sn the quenching deepens from $-$`<!-- -->`{=html}242 keV at $N=82$ to $-$`<!-- -->`{=html}397 keV at $N=83$; for Bi beyond $^{208}$Pb from $-$`<!-- -->`{=html}209 keV at $N=126$ to $-$`<!-- -->`{=html}415 keV at $N=127$. Both then recover. In Bi the quench returns to $-117$ keV at $N=132$, about 300 keV within five neutrons. In Sb, AME2026 now provides measured masses of $^{137}$Sb ($\pm$`<!-- -->`{=html}6 keV; mainly JYFLTRAP \[69\], with a TITAN input) and $^{138}$Sb ($\pm$`<!-- -->`{=html}67 keV; a single TITAN input communicated privately to the evaluation) \[9\], and $C_\Delta$ recovers from $-$`<!-- -->`{=html}367 keV at $N=84$ to $-$`<!-- -->`{=html}252 keV at $N=86$ (+115 $\pm$ 37 keV), against +136 keV in Bi over the same two steps ($N=128\to130$). By Eq. (14) the recovery *is* a positive odd-proton contrast $C$: 53 $\pm$ 11 keV and 115 $\pm$ 37 keV for Sb at $N=85$ and 86, compared with $+125$ and $+136$ keV for Bi at $N=129$ and 130. Y beyond $N=50$ and Sc beyond $N=28$, whose proton cores are not closed, show no such deep quench. Among these four chains only Sb and Bi reach about $-400$ keV, against $-235$ keV for the chart average at $d=1$.

Simpson et al. \[70\] report TITAN mass excesses -60037(20) and -54379(68) keV for $^{137}$Sb and $^{138}$Sb. The archived AME2026 values are -60013.806(6.026) and -54380.515(67.068) keV. AME2026 Part I includes the TITAN $^{137}$Sb--$^{137}$Cs and $^{138}$Sb--$^{138}$Ba inputs under 26Si.A; Part II gives 9.5% influence for the $^{137}$Sb--$^{137}$Cs input and 90.5% for the $^{137}$Sb--$^{136}$Xe input. The $^{138}$Sb TITAN input is listed as secondary. Thus the AME-derived contrasts are not independent confirmation of the TITAN experiment. The same study reports even-$Z$ shell effects and emphasizes the difficulty of interpreting odd-$Z$ nuclei. Quantitative comparisons to explicit blocked HFB and shell-model configurations, including spin/parity assignments, are needed to distinguish deformation, shell evolution and residual interaction explanations. For Sb at $N=85,86$ the conservative bounds on $\sigma_C$ are 26.27 and 67.22 keV. For Bi at $N=130$ the bound is 10.13 keV. None of these stencils has full primary covariance coverage.

![image](figures/fig10_odd_nucleon_quenching.png){width="5.8in"}

**Figure 12.** Odd-nucleon quenching $C_\Delta$ versus distance past a closure. (a) Chart average over $M=28$, 50, 82, 126 (bands: 68% chain bootstrap). (b) Odd-$Z$ chains next to closed shells; Sb and Bi lie next to doubly magic cores.

**Table V.** Odd-proton quenching $C_\Delta$, its gradient $C_n$ and $R^{\mathrm{OES}}_n$ (keV) above $^{132}$Sn and $^{208}$Pb on AME2026 (measured masses only; uncertainties in brackets).

  $N$                                                 82                           83                            84                            85                            86
  ------------------------- ---------------------------- ---------------------------- ----------------------------- ----------------------------- -----------------------------
  $C_\Delta$(Sb)              $-$`<!-- -->`{=html}242(3)   $-$`<!-- -->`{=html}397(4)    $-$`<!-- -->`{=html}367(5)   $-$`<!-- -->`{=html}344(10)   $-$`<!-- -->`{=html}252(37)
  $C_n$(Sb)                   $-$`<!-- -->`{=html}111(8)   $-$`<!-- -->`{=html}221(4)    $-$`<!-- -->`{=html}125(5)                        53(11)                       115(37)
  $R^{\mathrm OES}_n$(Sn)                        1276(3)   $-$`<!-- -->`{=html}443(3)   $-$`<!-- -->`{=html}1790(4)                         5(15)                        22(30)
  $R^{\mathrm OES}_n$(Sb)                        1071(8)   $-$`<!-- -->`{=html}531(4)   $-$`<!-- -->`{=html}1667(4)                         59(7)                       143(34)
  $R^{\mathrm OES}_n$(Te)                        1087(5)   $-$`<!-- -->`{=html}177(3)   $-$`<!-- -->`{=html}1294(4)                          6(4)                         33(5)
  $N$                                                126                          127                           128                           129                           130
  $C_\Delta$(Bi)              $-$`<!-- -->`{=html}209(1)   $-$`<!-- -->`{=html}415(1)    $-$`<!-- -->`{=html}357(1)    $-$`<!-- -->`{=html}290(2)    $-$`<!-- -->`{=html}221(6)
  $C_n$(Bi)                   $-$`<!-- -->`{=html}120(5)   $-$`<!-- -->`{=html}371(3)    $-$`<!-- -->`{=html}148(2)                        125(2)                        136(6)

Figure 13 compares both sequences on the same energy scale.

![image](figures/recovery.png){width="5.8in"}

**Figure 13.** Same-parity increments beyond the two closures. Circles connect even neutron numbers and squares connect odd ones. Thick bars show diagonal standard uncertainties. Thin bars give upper bounds on the standard deviations for unknown correlations.

# What the new mass inputs change

## Overview

Table VI summarises the two transitions. AME2026 adds 140 newly measured masses and 165 new nuclides; 39 measured masses moved by more than $3\sigma_{\mathrm{old}}$ (and at least 0.5 keV). Between 125 and 169 values of each filter carry new information. Over the 1632 such values the mean $|z_{\mathrm{sys}}|$ is 0.58, below the value 0.80 expected for a unit normal: the evaluators' extrapolations were on the whole conservative. The headline results are stable between editions (Fig. 14c): six of the seven post-closure means of AME2026 lie inside the 68% interval of AME2020, and the $Z=50$ mean moves from 91 to 79 keV, just below its AME2020 interval of \[80, 104\] keV.

**Table VI.** Edition comparison. \"Old systematics\": the old-edition filter value built from extrapolated masses.

  Quantity                                                 AME2016$\to$`<!-- -->`{=html}2020   AME2020$\to$`<!-- -->`{=html}2026
  ------------------------------------------------------ ----------------------------------- -----------------------------------
  measured masses in both editions                                                      2476                                2539
  newly measured (was extrapolated)                                                       71                                 140
  new nuclides                                                                           122                                 165
  measured, now extrapolated                                                              22                                  11
  revised by $>3\sigma_{\mathrm old}$ and $\ge0.5$ keV                                    14                                  39
  excluded: $>3\sigma$ but $<0.5$ keV                                                      8                                   3
  clean $R^{\mathrm OES}$ changed by $>3\sigma$                                           25                                  59
  new-information values screened                                                        810                                1632
  with $|z_{\mathrm sys}|>2$                                                              15                                  47
  with $|z_{\mathrm sys}|>3$                                                               1                                   9
  mean $|z_{\mathrm sys}|$                                                              0.61                                0.58
  consensus candidates (independent)                                                       1                                   3

## A signal that was a state assignment: $^{162}$Tb

In the AME2016$\to$AME2020 screen (Supplemental Material) the largest departures from the old systematics clustered in Pm--Dy at $N=95$--99, and $G_{\mathrm{OES}}$ of Tb at $N_0=96$ was the only value also missed by all four models. AME2026 resolves the cluster. Its $^{162}$Tb ground state is +284 keV above the AME2020 value (142 $\sigma_{\mathrm{old}}$), because the state measured in the AME2020 input \[59\] has been re-assigned: AME2026 Part II notes that trends of the mass surface suggested $^{162}$Tb to be about 400 keV less bound, and that the isomer is re-assigned to the ground state \[9\]. Table VII follows the filters through the three editions. With the AME2020 assignment $\Delta^{(3)}_n$ of Tb at $N=97$ fell to 149 keV and $G_{\mathrm{OES}}$ rose to 562 keV; with AME2026 they are 434 and 206 keV, and $G_{\mathrm{OES}}$ now lies $1.3\sigma$ below the 2016 extrapolation. The filters had flagged a mis-assigned state, not pairing physics.

**Table VII.** $^{162}$Tb and the Tb filters it enters (keV) in three editions. $^{\#}$: uses an extrapolated mass.

  Quantity (keV)                                              AME2016                          AME2020                          AME2026
  --------------------------------- --------------------------------- -------------------------------- --------------------------------
  ME($^{162}$Tb)                      $-$`<!-- -->`{=html}65680.0(40)   $-$`<!-- -->`{=html}65879.5(2)   $-$`<!-- -->`{=html}65595.4(2)
  $\Delta^{(3)}_n$(Tb, $N$=97)                                349(40)                           149(3)                           434(3)
  $R^{\mathrm OES}_n$(Tb, $N$=97)         $-$`<!-- -->`{=html}312(40)       $-$`<!-- -->`{=html}511(3)       $-$`<!-- -->`{=html}227(3)
  $C_n$(Tb, $N$=97)                       $-$`<!-- -->`{=html}148(40)       $-$`<!-- -->`{=html}348(3)        $-$`<!-- -->`{=html}63(3)
  $G_{\mathrm OES}$(Tb, $N_0$=96)                      327(94)$^{\#}$                           562(4)                           206(3)

## The largest revisions are assignments too

Of the six largest AME2020$\to$AME2026 revisions, five come with an AME2026 note on which nuclear state was measured (Table VIII): $^{162}$Tb and $^{119}$Pd re-assigned to the ground state, the earlier $^{75}$Zn value assigned to the 127 keV isomer, $^{76}$Cu treated as a ground-state--isomer mixture, and the 2020 trap input for $^{67}$Fe set aside ($-80\sigma$, with an isomer at 403 keV). $^{145}$Tb moved by $+519$ keV after the evaluators concluded that the isomer previously assumed to be present was not. Each such change enters four $R$, eight $G_{\mathrm{OES}}$ and twelve $C$ values, so chart-wide filters are a sensitive, automatic consistency check of state assignments.

**Table VIII.** Largest AME2020$\to$AME2026 revisions of measured masses, with the reason given in AME2026 Part II.

  Nuclide               $\Delta$ME (keV)   $\sigma_{\mathrm old}$   $|\Delta|/\sigma_{\mathrm old}$ AME2026 Part II note
  ------------ ------------------------- ------------------------ --------------------------------- ------------------------------------------------------------
  $^{162}$Tb                        +284                      2.0                               142 isomer re-assigned to the ground state (input 20Or03)
  $^{67}$Fe      $-$`<!-- -->`{=html}307                      4.0                                77 2020 trap input flagged B ($-80\sigma$); isomer at 403 keV
  $^{75}$Zn      $-$`<!-- -->`{=html}125                      2.0                                62 earlier value assigned to the 127 keV isomer (26Mu04)
  $^{76}$Cu       $-$`<!-- -->`{=html}30                      0.9                                33 ground state + 64.8 keV isomer mixture treated
  $^{119}$Pd     $-$`<!-- -->`{=html}202                      8.0                                25 re-assigned to the ground state (24Ja10)
  $^{168}$Tb                         +34                      4.0                                 9 
  $^{145}$Tb                        +519                    110.0                                 5 mass-surface trends: isomer not present

## The AME2026 screen and its drivers

9 of the 1632 new-information values depart from the old systematics by more than $3\sigma$ (Fig. 14b ). Listing the masses that changed in each kernel shows where they come from. The proton window of Tb and the $\bar{A}_p$ of Ho at $N=80$ are driven by the $^{145}$Tb re-evaluation together with the new $^{149}$Tm mass; the Fe filters at $N=38$--40 by the revised $^{67}$Fe and the new $^{68}$Fe, which is 201 keV more bound than extrapolated; the Cm values at $N=150$ by the new $^{243}$Np and the revised $^{244}$Pu. The largest single changes of the AME2026 screen are therefore again tied to a few masses, two of them state re-assignments.

## Cases for independent mass checks

3 distinct values meet the candidate criterion (Table IX). $C_\Delta$ of $^{80}$Y appears once, because by Eq. (17) its neutron and proton forms are the same number. Two of the three lie at $N-Z=2$ ($^{80}$Y, $^{68}$As), where neutron--proton pairing and the Wigner energy act and all four models treat them phenomenologically. The third, $\bar{A}_p$ of $^{68}$Co, involves the re-evaluated $^{67}$Fe and the new $^{65}$Cr and should be re-examined after the next $^{67}$Fe measurement. In the AME2016$\to$AME2020 comparison the only candidate was the $^{162}$Tb artefact above. The signed deviations from the historical estimates are $-2.507,+2.210,+2.043$ for Co, Y and As. Only As agrees in sign with all model residuals as well. The smallest absolute model score for Y is 1.019. Shared inputs, unknown cross-edition covariance and the Wigner cusp limit interpretation of this retrospective screen.

**Table IX.** AME2026 candidates: new-information values with $|z_{\mathrm{sys}}|>2$ that all four models miss in the same direction with $\min|z_m|>1$.

  Nuclide     $N-Z$   filter                                new                     old syst.              $z$ vs model                                                     
  ----------- ------- ------------ ---------------------------- ----------------------------- ------------------------- ------------------------- ------------------------- -------------------------
  6-9                                                                                                               WS4                    HFB-27                 FRDM-2012                     BSkG4
  $^{68}$Co   14      $\bar A_p$                        917(15)                      1050(51)                      +1.5                      +1.3                      +3.3                      +1.9
  $^{80}$Y    2       $C_\Delta$     $-$`<!-- -->`{=html}642(8)   $-$`<!-- -->`{=html}856(96)   $-$`<!-- -->`{=html}1.8   $-$`<!-- -->`{=html}1.6   $-$`<!-- -->`{=html}1.6   $-$`<!-- -->`{=html}1.0
  $^{68}$As   2       $C_n$                            1170(27)                      1008(75)                      +4.7                      +3.2                      +5.0                      +3.7

![image](figures/fig11_editions_2020_2026.png){width="5.8in"}

**Figure 14.** AME2020$\to$AME2026. (a) Newly measured masses, new nuclides and revisions ($>3\sigma_{\mathrm{old}}$ and $\ge0.5$ keV). (b) $z_{\mathrm{sys}}$ of every new-information value against $A$; circles: also missed by all four models; the three largest $|z_{\mathrm{sys}}|$ are labelled. (c) Post-closure means in both editions (68% intervals).

# Smooth binding and local structure

The liquid-drop picture relates binding to nuclear size and composition. The early work of von Weizsäcker and Bethe and Bacher \[71, 72\] preceded the separation of macroscopic energy and shell corrections \[73\]. Royer studied alternative surface, isospin and charge terms \[74\]. We fit two explicit references without shell corrections to test whether an improvement in mass also transfers to local differences.

## Two complete binding-energy formulas

Let $Z$ count protons, $N$ neutrons, $A=N+Z$ nucleons and $I=(N-Z)/A$ the relative neutron excess. The pairing sign $P=[(-1)^Z+(-1)^N]/2$ is $+1$ for even--even nuclei, $-1$ for odd--odd nuclei and zero for odd $A$. With positive binding $B$ in MeV, the two fits are $$\begin{aligned}
B_5={}&a_v A-a_s A^{2/3}-a_c Z(Z-1)A^{-1/3}\\
 &-a_a AI^2+a_p P A^{-p},\\
B_9={}&a_v A-a_s A^{2/3}-a_c Z(Z-1)A^{-1/3}\\
 &-a_a AI^2+a_p P A^{-p}+a_{ss} A^{2/3} I^2\\
 &-a_W |I|+a_d Z^2/A-a_k A^{1/3}.
\end{aligned}$$

**Table X.** AME2026 coefficients and a worked example. Each term is $a_j X_j$. LD5 and LD9 refer to separate fits of Eqs. (20) and (21). A dash means absent. The last column gives signed LD9 contributions for $^{132}$Sn. Coefficients and energies are in MeV. The exponent $p$ is dimensionless.

    $a_j$    $X_j$               Physical origin                                            LD5         LD9    $^{132}$Sn
  ---------- ------------------- -------------------------------------------------- ----------- ----------- -------------
   $a_{v}$   $A$                 Volume: saturation of short-range binding            15.493147   16.368219   $+2160.605$
   $a_{s}$   $-A^{2/3}$          Surface: fewer neighbours at the boundary            17.100589   23.730274    $-615.203$
   $a_{c}$   $-Z(Z-1)A^{-1/3}$   Coulomb: proton-pair repulsion                        0.700655    0.740305    $-356.220$
   $a_{a}$   $-AI^2$             Bulk symmetry: neutron--proton imbalance             22.706357   31.875613    $-247.277$
   $a_{p}$   $P A^{-p}$          Pairing: extra even--even binding                    12.041588    6.371974      $+1.072$
   $a_{ss}$  $A^{2/3}I^2$        Surface symmetry: finite-size reduction of cost            ---   57.077711     $+86.963$
   $a_{W}$   $-|I|$              Wigner: cusp at equal neutron and proton numbers           ---   55.399266     $-13.430$
   $a_{d}$   $Z^2/A$             Charge correction: finite diffuseness                      ---    1.408071     $+26.668$
   $a_{k}$   $-A^{1/3}$          Curvature: next power in the size expansion                ---   -9.571030     $+48.732$
     $p$     ---                 Pairing exponent                                      0.500000    0.364956           ---

Use one column of Table X throughout a calculation. The five common coefficients are refitted. Nine counts linear terms, with a separate pairing exponent. Near constant density, radius scales as $A^{1/3}$ and area as $A^{2/3}$. The electrostatic cost scales as the number of proton pairs divided by radius. The two symmetry terms give a net cost $(a_a-a_{ss}A^{-1/3})AI^2$. The positive surface correction reduces that cost in finite nuclei. The Wigner term creates a cusp at $N=Z$. The charge correction allows for a diffuse proton surface. The curvature term is the next power in the size expansion. Its negative coefficient increases binding under our sign convention.

For $^{132}$Sn, $(Z,N)=(50,82)$, $P=1$ and $I=32/132$. The pairing contributions are 1.048 and 1.072 MeV in LD5 and LD9. Their similar magnitudes despite different $a_p$ illustrate why the exponent must accompany the amplitude. Summing the LD9 contributions gives 1091.909 MeV. We use atomic mass excesses in keV, $\mathrm{ME}=Z\mathrm{ME}({}^{1}\mathrm H)+N\mathrm{ME}(n)-1000B$, retaining electronic binding effects.

## Calibration and transfer

We minimize the equally weighted sum of squared mass residuals for 2457 AME2020 and 2592 AME2026 non-extrapolated ground states with $N,Z\geq8$, separately by edition. NUBASE cross-checks the ground states. Ten contiguous blocks of proton numbers define the 2020 validation folds. For each exponent we solve for the linear coefficients on nine blocks and predict the tenth in turn. We scanned $0\leq p\leq1$ in steps of 0.05 and refined the minimum by bounded minimization. LD5 retains the conventional $p=1/2$. Frozen 2020 coefficients give root-mean-square (rms) errors of 4.620 and 2.918 MeV on the 146 additional nuclei in 2026. This is a coverage test. The 2026 refits used below give 3.178 and 2.446 MeV on their training masses. The column-normalized LD9 design has condition number 1331. Its coefficients are correlated effective parameters. A thousand isotopic-chain bootstrap draws at fixed $p$ give standard errors of 0.25, 1.58 and 2.62 MeV for $a_v,a_s,a_k$, respectively.

## Which uncertainties change?

A filter is a weighted sum $F=\sum_i w_i m_i$ of atomic mass excesses $m_i$. We first add weights of repeated inputs and discard zero coefficients. For the AME2026 covariance matrix $C$ distributed by the Atomic Mass Data Center (AMDC), $$\begin{aligned}
u_d^2&=\sum_i w_i^2 u_i^2,\qquad u_c^2=\boldsymbol w^{\mathsf T} C\boldsymbol w,\\
u_c^2&=\sum_i w_i^2 C_{ii}+2\sum_{i<j} w_i w_j C_{ij}.
\end{aligned}$$ Here $u_i$ is the published mass uncertainty. Positive correlations reduce the variance for opposite signs and increase it for equal signs. We use the matrix diagonal in $u_c$ and the tabulated uncertainties in $u_d$. Their rounding can differ slightly. A missing matrix element leaves $u_c$ undefined. The models stay fixed. These are experimental uncertainties, excluding fitted-parameter uncertainty and model discrepancy.

The earlier 3249/27602 audit includes all proton numbers for seven filters in two directions. Requiring central $Z\geq8$ gives 3229/27063 for those filters. Table XI expands the set to 57662 rows with 10461 complete matrices. Rows overlap and include sign-related observables. For separation energies we include the neutron or hydrogen reference mass. $V_{1p1n}$ uses $-\mathrm{ME}(Z,N)+\mathrm{ME}(Z-1,N)+\mathrm{ME}(Z,N-1)-\mathrm{ME}(Z-1,N-1)$. The nine-point contrast $C_{\Delta,n}$ equals $(-1)^{Z+1}\delta_{np}$ in the convention of Ref. \[75\].

**Table XI.** AME2026 filter comparison in keV. Axis $n$ varies neutron number and $p$ varies proton number. Mixed operators appear once. $S_1,S_2$ remove one or two nucleons and $\delta_2$ denotes the two-nucleon gap. $L$ counts measured rows with central $Z\geq8$, $H$ those with complete AMDC entries. The next columns give median diagonal and covariance uncertainties on $H$, then the median paired ratio $r=u_c/u_d$. $J$ requires all nuclear inputs to have $Z,N\geq8$. $Q$ counts the intersection of $J$ and $H$. $E_i$ is the unweighted rms of LD$i$ minus data over the indicated set.

       $F$                     $L$   $H$   $u_d$   $u_c$     $r$    $J$   $E_5(J)$   $E_9(J)$   $Q$   $E_5(Q)$   $E_9(Q)$
  ---- -------------------- ------ ----- ------- ------- ------- ------ ---------- ---------- ----- ---------- ----------
   n   $\Delta^{(3)}$         2356   650    2.45    2.32   0.994   2341      383.7      330.2   647      322.9      307.2
   n   $\Delta^{(4)}$         2246   487    2.11    1.92   0.986   2231      348.7      295.9   484      282.4      253.1
   n   $\Delta^{(5)}$         2141   369    1.86    1.71   0.982   2126      335.4      282.7   368      261.9      233.8
   n   $R$                    2151   425    3.71    3.65   0.992   2136      318.7      313.4   424      314.0      319.2
   n   $R^{\mathrm{OES}}$     2151   425    3.71    3.65   0.992   2136      318.7      313.4   424      314.0      319.2
   n   $\delta_2$             2170   552    5.55    5.43   0.998   2155     1042.9      930.9   551     1011.5      955.7
   n   $K$                    2040   279    3.66    3.75   0.993   2025      448.3      422.9   279      412.3      390.5
   n   $\bar A$               2040   279    2.83    2.60   0.982   2025      229.7      230.4   279      211.4      211.6
   n   $G_{\mathrm{OES}}$     1848   163    4.79    4.49   0.988   1833      377.6      373.1   163      317.5      316.1
   n   $C$                    1773    36    5.77    5.65   0.972   1758      190.5      212.9    36       75.5       75.5
   n   $C_\Delta$             1970   106    3.39    3.23   0.978   1953      381.3      330.0   106      272.1      254.3
   pn  $\delta V_{pn}$        2077   405    1.40    1.37   0.999   2049      177.7      110.3   405      159.2       92.4
   pn  $V_{1p1n}$             2258   413    4.79    4.72   0.998   2235      456.3      382.1   411      396.8      375.5
   n   $T_n$                    60     6    2.71    2.24   0.982     60      312.8      309.7     6      293.2      303.7
   n   $S_1$                  2473   876    3.23    3.06   0.999   2458      777.1      622.1   873      711.5      644.2
   n   $S_2$                  2379   840    3.32    3.25   1.000   2364     1318.0     1046.7   837     1227.2     1099.0
   p   $\Delta^{(3)}$         2234   532    2.99    2.90   0.998   2215      371.3      315.6   530      354.1      291.8
   p   $\Delta^{(4)}$         2083   341    2.78    2.69   0.994   2056      311.2      267.3   338      317.1      255.4
   p   $\Delta^{(5)}$         1924   218    2.55    2.44   0.991   1900      292.0      248.8   216      296.2      249.6
   p   $R$                    1945   280    5.04    4.82   0.996   1910      351.0      344.7   277      300.8      275.9
   p   $R^{\mathrm{OES}}$     1945   280    5.04    4.82   0.996   1910      351.0      344.7   277      300.8      275.9
   p   $\delta_2$             1987   453    7.61    7.59   1.000   1963     1294.7      985.9   451     1153.0      950.6
   p   $K$                    1781   135    5.37    5.25   0.994   1749      480.5      453.7   133      427.7      332.5
   p   $\bar A$               1781   135    4.16    4.09   0.986   1749      251.9      251.4   133      223.7      164.2
   p   $G_{\mathrm{OES}}$     1488    71    6.23    6.17   0.974   1461      391.4      387.8    70      220.5      192.3
   p   $C$                    1686    32    7.04    6.54   0.960   1659      197.2      215.2    32      130.4      123.1
   p   $C_\Delta$             1970   106    3.39    3.23   0.978   1953      381.3      330.0   106      272.1      254.3
   p   $S_1$                  2401   804    3.56    3.45   0.999   2377      940.3      601.1   801      750.0      575.7
   p   $S_2$                  2304   763    4.06    4.01   1.000   2272     1612.9      982.6   759     1335.7      942.4

![image](figures/LD_cov.png){width="5.8in"}

**Figure 15.** AME2026 uncertainties and model errors. (a) Points are median paired ratios, bars the 5th to 95th percentiles across nuclei. (b,c) Percentage change $100(E_9/E_5-1)$ of the rms filter error for all eligible nuclei and the subset with complete AMDC entries. Negative values favour LD9. Mixed differences and neutron endpoints appear only once. The sample changes between panels, not the fitted coefficients.

## What the residuals show

For the 2136 neutron OES increments in the fit domain, LD5 and LD9 give 318.75 and 313.42 keV rms errors. At even $N$ the error falls from 393.82 to 353.56 keV, whereas at odd $N$ it rises from 221.81 to 268.35 keV. The combined improvement masks opposite trends. On the 424 increments with full covariance inside the fit domain, the ranking reverses (313.95 versus 319.19 keV). This is a sample-selection effect in Fig. 15. A change of error propagation alone leaves both central values and unweighted rms unchanged.

The signed endpoint change $T_n=\Delta_n^{(3)}(M+2)-\Delta_n^{(3)}(M-2)$ removes the central value at neutron closure $M$. For Sn at $M=82$ the measured change is $-513.29$ keV, compared with $-25.06$ and $-19.03$ keV. Both smooth fits miss the amplitude. For Pb at 126 the corresponding values are $+4.52$, $-12.09$ and $-9.88$ keV. Neither endpoint has full covariance. Of 60 chains only six qualify. In Ce at 82 the value stays $-113.01$ keV while its uncertainty falls from 2.97 to 1.67 keV. This example separates a change in experimental precision from the large residual between data and smooth binding.

# Discussion and tests of the observed patterns

None of the following is a model-independent discovery. Each is a systematic pattern that the four selected models describe poorly, stated with the measurement or calculation that would test it.

#### H1 What drives the post-closure increments?

The parity split suggests testing whether pairing and level spacing contribute differently at $N=28,50,82$. The evidence for a positive mean is weakest at $N=28,126$. *Test:* compute

the parity-split post-closure means (Table IV) with EDF and shell-model Hamiltonians.

#### H2 How does configuration mixing affect the contrast?

Next to $^{132}$Sn and $^{208}$Pb the odd proton and the odd neutron may occupy predominantly single-particle orbitals outside closed cores. If so, configuration mixing could have a smaller effect here than farther from closure. A larger binding of the odd--odd nucleus deepens the quench at $d=1$ (Sec. V H, Eq. 17); as neutrons are added, mixing spreads the interaction and the quench recovers. *Test:* shell-model calculations with and without the proton--neutron interaction for Bi at $N=127$--132 and Sb at $N=83$--86.

#### H3 Do Sb and Bi follow the same recovery pattern?

AME2026 gives positive increments at two points: $C(51,N)$ is positive at $N=85$ and 86 and $C_\Delta(51,N)$ recovers by +115 keV over two neutrons, comparable with Bi. The $N=86$ point rests on the $^{138}$Sb mass ($\pm$`<!-- -->`{=html}67 keV); $^{139}$Sb is still extrapolated. An enhanced $R^{\mathrm{OES}}_n$ of Sb is therefore not anomalous by itself: the decisive quantities are $C$ and $C_\Delta$ against Sn and Te at the same $N$. *Test:* improve $^{138}$Sb and measure $^{139,140}$Sb with their Sn and Te neighbours.

#### H4 Does deformation contribute to the parity asymmetry?

An independent test must distinguish deformation from the parity-variance identity. Compare the two parity dispersions and correlate the increments with independent quadrupole observables. *Test:* evaluate the same

statistic from deformed EDF tables with and without a density-dependent pairing term.

#### H5 How sensitive are the candidates to neutron--proton pairing?

Two of the three AME2026 candidates are at $N-Z=2$. *Test:* models with explicit isoscalar pairing should remove them; precision masses of the $N-Z=0$--2 neighbours of $^{80}$Y and $^{68}$As would sharpen the test.

#### Caveats.

\(1\) The tabulated errors use diagonal propagation. The additional covariance analysis covers primary inputs only. Chain resampling does not resolve all cross-chain dependence.

\(2\) The pairing-versus-level-spacing reading of the parity split rests on Refs. \[21, 22\]; deformation and shape coexistence also enter $\Delta^{(3)}$, notably near $N=60$ and 90. (3) The newest tables of two model families (HFB-30--32, BSkG5) could not be used. (4) The model tables are on a 1 keV grid (RIPL-4) or 0.1 keV grid (BSkG4), which is negligible for the filters.

# Conclusions and outlook

The two liquid-drop references in Sec. VII show why mass and local errors must be reported separately. At fixed inputs, covariance changes the uncertainty of a filter. Selecting only complete matrices also changes the nuclei being compared.

The primary result is a direct reading of $R_n$ in terms of the two-neutron change of $\Delta^{(3)}$. The Sn and Pb examples show why the signed sum across a closure should accompany the peak amplitudes. Both quantities can be reported directly from mass measurements.

We have treated the curvature residual of $S_{2n}$ and the filters derived from it as exact linear operators on the mass surface, compared them with the established mass filters, and applied them, with chain-resampled uncertainties, to the whole of AME2026 and to the selected tables of four model families. The main conclusions are:

1.  *Exact structure.* $R^{\mathrm{OES}}(N)=\Delta^{(3)}(N)-\Delta^{(3)}(N-2)$; its kernel is a central third-derivative stencil blind to constant staggering. $K$ is half the step-one difference of the two-neutron shell gap, $\Delta^{(5)}$ is a smoothed $\Delta^{(3)}$, and $C_\Delta$ is a mixed fourth difference whose neutron and proton forms coincide up to sign.

2.  *Orthogonality and parity.* The kernel inner product vanishes at equal position. The observed covariance follows the difference of the parity variances. Opposite signs in the four parity strata explain the small pooled correlation of $C_\Delta$ with $\delta V_{pn}$.

3.  *Closures.* The primary window retains positive adjusted lower bounds at $N,Z=50,82$. Parity differences motivate separate tests of blocking and level spacing.

4.  *Models.* Among the five matched filters, all four tables describe $K$ best by zero-reference skill. Centering also reveals substantial differences for conventional indicators.

5.  *Doubly magic cores.* Both Sb and Bi exhibit positive increments beyond the minimum. The Bi recovery is more precisely constrained.

6.  *New masses.* The edition comparisons identify sensitivity to state assignments. Two of three distinct screening flags lie at $N-Z=2$, where a Wigner contribution must be tested.

#### Outlook.

The most informative next measurements are $^{139,140}$Sb with their Sn and Te neighbours (and a more precise $^{138}$Sb), Bi and Po beyond $N=132$, the $N-Z=0$--2 neighbours of $^{80}$Y and $^{68}$As, and a new $^{67}$Fe ground-state mass. On the theory side, the parity-split post-closure means, the $K$--$\bar{A}$ statistic and the quenching profiles of Fig. 12 are compact benchmarks for energy-density functionals and shell-model Hamiltonians. The filters, with their kernels and uncertainties, can be added to the CoN_PT chart \[64\] so that every new mass is placed immediately in its chart-wide context.

# Derivations

## Kernel of $R_n$

From Eq. (1), $S_{2n}(N\pm1)=\mathrm{ME}(N\pm1-2)+2\mathrm{ME}(n)-\mathrm{ME}(N\pm1)$, so $$\begin{aligned}
&\tfrac{1}{2}[S_{2n}(N-1)+S_{2n}(N+1)]\\
&\quad=\tfrac{1}{2}[\mathrm{ME}(N-3)-\mathrm{ME}(N-1)\\
&\qquad\;+\mathrm{ME}(N-1)-\mathrm{ME}(N+1)]+2\mathrm{ME}(n)\\
&\quad=\tfrac{1}{2}[\mathrm{ME}(N-3)-\mathrm{ME}(N+1)]+2\mathrm{ME}(n).
\end{aligned}$$ Subtracting this from $S_{2n}(N)=\mathrm{ME}(N-2)-\mathrm{ME}(N)+2\mathrm{ME}(n)$ gives Eq. (4); $\mathrm{ME}(N-1)$ cancels. Expanding $D(N)-D(N-2)$ reproduces the same four terms, which proves the second form.

## Taylor expansion

With $x_0=N-1$ the weights $(\tfrac{1}{2},-1,1,-\tfrac{1}{2})$ sit at $j=(2,1,-1,-2)$. Then $\sum w_j j^m=0$ for even $m$ (antisymmetry), $\sum w_jj=\tfrac{1}{2}\cdot2-1-1+\tfrac{1}{2}\cdot2=0$, $\sum w_jj^3=4-1-1+4=6$ and $\sum w_jj^5=16-1-1+16=30$. Hence $R_n=\sum_m \mathrm{ME}^{(m)}(x_0)\sum_j w_jj^m/m!=\mathrm{ME}'''(x_0)+\tfrac{30}{120}\mathrm{ME}^{(5)}(x_0)+\ldots$, Eq. (5).

## Identity and sum rule

$(-1)^N R_n(N)=\tfrac{1}{2}(-1)^ND(N)-\tfrac{1}{2}(-1)^{N-2}D(N-2)=\Delta^{(3)}(N)-\Delta^{(3)}(N-2)$. Summing over $N+2,\ldots,N+2m$ telescopes to Eq. (7).

## Decomposition

With $S_{2n}=g+(-1)^NA$, $R_n(N)=g_N-\tfrac{1}{2}(g_{N-1}+g_{N+1})+(-1)^NA_N-\tfrac{1}{2}[(-1)^{N-1}A_{N-1}+(-1)^{N+1}A_{N+1}]
=-\tfrac{1}{2}\Delta^2g_N+(-1)^N[A_N+\tfrac{1}{2}(A_{N-1}+A_{N+1})]$. Multiplying by $(-1)^N$ gives Eq. (9). Adding $R_n(N)$ and $R_n(N+1)$ cancels the leading $A$ terms, leaving $K=-\tfrac{1}{2}(\Delta^2g_N+\Delta^2g_{N+1})+\tfrac{(-1)^N}{2}[A_N-A_{N+1}+A_{N-1}-A_{N+2}]$, in which $A$ enters only through differences. Adding $R^{\mathrm{OES}}(N)$ and $R^{\mathrm{OES}}(N+1)$ leaves the background as $-\tfrac{1}{4}(-1)^N(\Delta^2g_N-\Delta^2g_{N+1})$, a third difference of $g$.

## Orthogonality of $K$ and $\bar{A}$

About $N-\tfrac{1}{2}$ the $K$ weights at offsets $(+\tfrac{5}{2},\ldots,-\tfrac{5}{2})$ are $(\tfrac{1}{2},-\tfrac{1}{2},-1,1,\tfrac{1}{2},-\tfrac{1}{2})$, antisymmetric; the $\bar{A}$ weights are $(-1)^N(-\tfrac{1}{4},\tfrac{3}{4},-\tfrac{1}{2},-\tfrac{1}{2},\tfrac{3}{4},-\tfrac{1}{4})$, symmetric. The scalar product of an antisymmetric and a symmetric vector vanishes, so for uncorrelated equal mass errors $\mathrm{cov}(K,\bar{A})=\sigma_m^2\sum w^Kw^{\bar{A}}=0$.

## $G_{\mathrm{OES}}$ as curvature of $\Delta^{(3)}$

By Eq. (6), $R^{\mathrm{OES}}(N_0+2)-R^{\mathrm{OES}}(N_0)=\Delta^{(3)}(N_0+2)-2\Delta^{(3)}(N_0)+\Delta^{(3)}(N_0-2)$ and similarly for $N_0+3,N_0+1$; half their sum is Eq. (12). Collecting the kernels of the four $R_n$ values gives the eight weights quoted, with $\sum w^2=4.5$.

## Odd-nucleon contrast

$C=R^{\mathrm{OES}}(Z,N)-\tfrac{1}{2}[R^{\mathrm{OES}}(Z-1,N)+R^{\mathrm{OES}}(Z+1,N)]$; applying Eq. (6) to each term and regrouping gives $C_\Delta(Z,N)-C_\Delta(Z,N-2)$. Its kernel has twelve masses with $\sum w^2=3.75$.

## Proofs of the further identities

*Eq. (15).* $\delta_{2n}(N)-\delta_{2n}(N-1)=S_{2n}(N)-S_{2n}(N+2)-S_{2n}(N-1)+S_{2n}(N+1)$. From Eq. (3), $R_n(N)+R_n(N+1)=S_{2n}(N)+S_{2n}(N+1)-\tfrac12[S_{2n}(N-1)+S_{2n}(N+1)+S_{2n}(N)+S_{2n}(N+2)]
=\tfrac12[S_{2n}(N)+S_{2n}(N+1)-S_{2n}(N-1)-S_{2n}(N+2)]$, which is half the previous line.

*Eq. (16).* With $D(N)=\mathrm{ME}(N+1)-2\mathrm{ME}(N)+\mathrm{ME}(N-1)=-\delta^2_N B$ (the linear terms of $B$ cancel), $\tfrac14[\Delta^{(3)}(N-1)+2\Delta^{(3)}(N)+\Delta^{(3)}(N+1)]=\tfrac{(-1)^N}{8}[-D(N-1)+2D(N)-D(N+1)]=\tfrac{(-1)^N}{8}\delta^4_N B$, and $\delta^4_N B=B(N+2)-4B(N+1)+6B(N)-4B(N-1)+B(N-2)$.

*Eq. (17).* $\Delta^{(3)}_n(Z,N)=\tfrac12(-1)^N\delta^2_N\mathrm{ME}(Z,N)$, so $C_{\Delta,n}=\tfrac12(-1)^N\delta^2_N[\mathrm{ME}(Z,N)-\tfrac12\mathrm{ME}(Z-1,N)-\tfrac12\mathrm{ME}(Z+1,N)]=-\tfrac14(-1)^N\delta^2_N\delta^2_Z\mathrm{ME}$. The same steps with $N\leftrightarrow Z$ give $C_{\Delta,p}=-\tfrac14(-1)^Z\delta^2_Z\delta^2_N\mathrm{ME}$; the difference operators commute, hence $C_{\Delta,n}=(-1)^{N+Z}C_{\Delta,p}$.

# Data availability {#data-availability .unnumbered}

The evaluated masses are those of Refs. \[8, 9, 10, 6, 7, 65\] and the model tables those of Refs. \[44, 45, 46, 47, 66\]. The analysis code, which regenerates every number, table and figure of this paper, and the filter values for all nuclides are available from the author.

# References {#references .unnumbered}

\[1\] D. Lunney, J. M. Pearson, and C. Thibault, [Rev. Mod. Phys. **75**, 1021](https://doi.org/10.1103/RevModPhys.75.1021) (2003).

\[2\] K. Blaum, [Phys. Rep. **425**, 1](https://doi.org/10.1016/j.physrep.2005.10.011) (2006).

\[3\] J. Dilling, K. Blaum, M. Brodeur, and S. Eliseev, [Annu. Rev. Nucl. Part. Sci. **68**, 45](https://doi.org/10.1146/annurev-nucl-102711-094939) (2018).

\[4\] Z. Ge *et al.*, [arXiv:2611.21588](https://arxiv.org/abs/2611.21588) \[nucl-ex\] (2026).

\[5\] W. J. Huang *et al.*, [Chin. Phys. C **45**, 030002](https://doi.org/10.1088/1674-1137/abddb0) (2021).

\[6\] M. Wang *et al.*, [Chin. Phys. C **45**, 030003](https://doi.org/10.1088/1674-1137/abddaf) (2021).

\[7\] F. G. Kondev *et al.*, [Chin. Phys. C **45**, 030001](https://doi.org/10.1088/1674-1137/abddae) (2021).

\[8\] W. J. Huang *et al.*, [Chin. Phys. C **50**, 120002](https://doi.org/10.1088/1674-1137/aebcec) (2026).

\[9\] W. J. Huang *et al.*, [Chin. Phys. C **50**, 120003](https://doi.org/10.1088/1674-1137/aebceb) (2026).

\[10\] F. G. Kondev *et al.*, [Chin. Phys. C **50**, 120001](https://doi.org/10.1088/1674-1137/aebced) (2026).

\[11\] O. Sorlin and M.-G. Porquet, [Prog. Part. Nucl. Phys. **61**, 602](https://doi.org/10.1016/j.ppnp.2008.05.001) (2008).

\[12\] T. Otsuka *et al.*, [Rev. Mod. Phys. **92**, 015002](https://doi.org/10.1103/RevModPhys.92.015002) (2020).

\[13\] F. Wienholtz *et al.*, [Nature **498**, 346](https://doi.org/10.1038/nature12226) (2013).

\[14\] J. Hakala *et al.*, [Phys. Rev. Lett. **101**, 052502](https://doi.org/10.1103/PhysRevLett.101.052502) (2008).

\[15\] D. Atanasov *et al.*, [Phys. Rev. Lett. **115**, 232501](https://doi.org/10.1103/PhysRevLett.115.232501) (2015).

\[16\] R. Knöbel *et al.*, [Phys. Lett. B **754**, 288](https://doi.org/10.1016/j.physletb.2016.01.039) (2016).

\[17\] V. Manea *et al.*, [Phys. Rev. Lett. **124**, 092502](https://doi.org/10.1103/PhysRevLett.124.092502) (2020).

\[18\] D. Freire-Fernández *et al.*, [arXiv:2607.10894](https://arxiv.org/abs/2607.10894) \[nucl-ex\] (2026).

\[19\] A. S. Jensen, P. G. Hansen, and B. Jonson, [Nucl. Phys. A **431**, 393](https://doi.org/10.1016/0375-9474(84)90116-7) (1984).

\[20\] M. Bender, K. Rutz, P.-G. Reinhard, and J. A. Maruhn, [Eur. Phys. J. A **8**, 59](https://doi.org/10.1007/s10050-000-4504-z) (2000).

\[21\] W. Satuła, J. Dobaczewski, and W. Nazarewicz, [Phys. Rev. Lett. **81**, 3599](https://doi.org/10.1103/PhysRevLett.81.3599) (1998).

\[22\] J. Dobaczewski *et al.*, [Phys. Rev. C **63**, 024308](https://doi.org/10.1103/PhysRevC.63.024308) (2001).

\[23\] T. Duguet, P. Bonche, P.-H. Heenen, and J. Meyer, [Phys. Rev. C **65**, 014311](https://doi.org/10.1103/PhysRevC.65.014311) (2002).

\[24\] S. A. Changizi, C. Qi, and R. Wyss, [Nucl. Phys. A **940**, 210](https://doi.org/10.1016/j.nuclphysa.2015.04.010) (2015).

\[25\] Yu. A. Litvinov *et al.*, [Phys. Rev. Lett. **95**, 042501](https://doi.org/10.1103/PhysRevLett.95.042501) (2005).

\[26\] G. F. Bertsch *et al.*, [Phys. Rev. C **79**, 034306](https://doi.org/10.1103/PhysRevC.79.034306) (2009).

\[27\] D. Hove, A. S. Jensen, and K. Riisager, [Phys. Rev. C **88**, 064329](https://doi.org/10.1103/PhysRevC.88.064329) (2013).

\[28\] J. Hakala *et al.*, [Phys. Rev. Lett. **109**, 032501](https://doi.org/10.1103/PhysRevLett.109.032501) (2012).

\[29\] L. Coraggio, A. Covello, A. Gargano, and N. Itaco, [Phys. Rev. C **88**, 041304](https://doi.org/10.1103/PhysRevC.88.041304) (2013).

\[30\] M. Vilen *et al.*, [Phys. Rev. Lett. **120**, 262701](https://doi.org/10.1103/PhysRevLett.120.262701) (2018).

\[31\] J.-Y. Zhang, R. F. Casten, and D. S. Brenner, [Phys. Lett. B **227**, 1](https://doi.org/10.1016/0370-2693(89)91273-2) (1989).

\[32\] R. B. Cakirli, D. S. Brenner, R. F. Casten, and E. A. Millman, [Phys. Rev. Lett. **94**, 092501](https://doi.org/10.1103/PhysRevLett.94.092501) (2005).

\[33\] D. S. Brenner, R. B. Cakirli, and R. F. Casten, [Phys. Rev. C **73**, 034315](https://doi.org/10.1103/PhysRevC.73.034315) (2006).

\[34\] M. Stoitsov *et al.*, [Phys. Rev. Lett. **98**, 132502](https://doi.org/10.1103/PhysRevLett.98.132502) (2007).

\[35\] P. Van Isacker, D. D. Warner, and D. S. Brenner, [Phys. Rev. Lett. **74**, 4607](https://doi.org/10.1103/PhysRevLett.74.4607) (1995).

\[36\] W. Satuła *et al.*, [Phys. Lett. B **407**, 103](https://doi.org/10.1016/S0370-2693(97)00711-9) (1997).

\[37\] C. Qi, [Phys. Lett. B **717**, 436](https://doi.org/10.1016/j.physletb.2012.10.011) (2012).

\[38\] Y. P. Wang *et al.*, [Phys. Rev. Lett. **132**, 232501](https://doi.org/10.1103/PhysRevLett.132.232501) (2024).

\[39\] I. Mardor *et al.*, [Phys. Rev. C **103**, 034319](https://doi.org/10.1103/PhysRevC.103.034319) (2021).

\[40\] C. L. Brown *et al.*, [arXiv:2603.08908](https://arxiv.org/abs/2603.08908) \[nucl-ex\] (2026).

\[41\] G. T. Garvey and I. Kelson, [Phys. Rev. Lett. **16**, 197](https://doi.org/10.1103/PhysRevLett.16.197) (1966).

\[42\] G. T. Garvey *et al.*, [Rev. Mod. Phys. **41**, S1](https://doi.org/10.1103/RevModPhys.41.S1) (1969).

\[43\] J. Barea, A. Frank, J. G. Hirsch, and P. Van Isacker, [Phys. Rev. Lett. **94**, 102501](https://doi.org/10.1103/PhysRevLett.94.102501) (2005).

\[44\] N. Wang, M. Liu, X. Wu, and J. Meng, [Phys. Lett. B **734**, 215](https://doi.org/10.1016/j.physletb.2014.05.049) (2014).

\[45\] S. Goriely, N. Chamel, and J. M. Pearson, [Phys. Rev. C **88**, 061302](https://doi.org/10.1103/PhysRevC.88.061302) (2013).

\[46\] P. Möller, A. J. Sierk, T. Ichikawa, and H. Sagawa, [At. Data Nucl. Data Tables **109--110**, 1](https://doi.org/10.1016/j.adt.2015.10.002) (2016).

\[47\] G. Grams *et al.*, [Eur. Phys. J. A **61**, 35](https://doi.org/10.1140/epja/s10050-025-01503-x) (2025).

\[48\] G. Grams et al., Phys. Lett. B 879, 140590 (2026).

\[49\] A. Sobiczewski, Yu. A. Litvinov, and M. Palczewski, [At. Data Nucl. Data Tables **119**, 1](https://doi.org/10.1016/j.adt.2017.05.001) (2018).

\[50\] X.-Y. Qu *et al.*, [Nucl. Sci. Tech. **36**, 231](https://doi.org/10.1007/s41365-025-01821-1) (2025).

\[51\] L. Neufcourt, Y. Cao, W. Nazarewicz, and F. Viens, [Phys. Rev. C **98**, 034318](https://doi.org/10.1103/PhysRevC.98.034318) (2018).

\[52\] L. Neufcourt *et al.*, [Phys. Rev. Lett. **122**, 062502](https://doi.org/10.1103/PhysRevLett.122.062502) (2019).

\[53\] L. Neufcourt *et al.*, [Phys. Rev. C **101**, 044307](https://doi.org/10.1103/PhysRevC.101.044307) (2020).

\[54\] Z. M. Niu *et al.*, [Phys. Rev. C **94**, 054315](https://doi.org/10.1103/PhysRevC.94.054315) (2016).

\[55\] Z. M. Niu and H. Z. Liang, [Phys. Lett. B **778**, 48](https://doi.org/10.1016/j.physletb.2018.01.002) (2018).

\[56\] A. E. Lovell, A. T. Mohan, T. M. Sprouse, and M. R. Mumpower, [Phys. Rev. C **106**, 014305](https://doi.org/10.1103/PhysRevC.106.014305) (2022).

\[57\] M. R. Mumpower, T. M. Sprouse, A. E. Lovell, and A. T. Mohan, [Phys. Rev. C **106**, L021301](https://doi.org/10.1103/PhysRevC.106.L021301) (2022).

\[58\] X.-H. Wu and P. Zhao, [Sci. China Phys. Mech. Astron. **67**, 272011](https://doi.org/10.1007/s11433-023-2342-4) (2024).

\[59\] R. Orford *et al.*, [Phys. Rev. C **102**, 011303](https://doi.org/10.1103/PhysRevC.102.011303) (2020).

\[60\] L. Canete *et al.*, [Phys. Lett. B **853**, 138663](https://doi.org/10.1016/j.physletb.2024.138663) (2024).

\[61\] M. Hukkanen *et al.*, [Phys. Rev. C **107**, 014306](https://doi.org/10.1103/PhysRevC.107.014306) (2023).

\[62\] V. Manea, Ph.D. thesis, CSNSM Orsay, 2014, <https://tel.archives-ouvertes.fr/tel-01093204>.

\[63\] A. Jaries, Ph.D. thesis, University of Jyväskylä, 2025, <https://urn.fi/URN:ISBN:978-952-86-0671-0>.

\[64\] Z. Ge, *CoN_PT chart of nuclides*, <https://users.jyu.fi/~zgexy/CoN_PT/>, accessed December 2026.

\[65\] G. Audi *et al.*, [Chin. Phys. C **41**, 030001](https://doi.org/10.1088/1674-1137/41/3/030001) (2017).

\[66\] *Reference Input Parameter Library RIPL-4, nuclear mass tables provided by S. Goriely*, <https://github.com/IAEA-NDS/RIPL-4> (2024).

\[67\] B. Efron and R. J. Tibshirani, *An Introduction to the Bootstrap* (Chapman & Hall, 1993).

\[68\] P. K. Sen, [J. Am. Stat. Assoc. **63**, 1379](https://doi.org/10.1080/01621459.1968.10480934) (1968).

\[69\] O. Beliuskina *et al.*, [Phys. Rev. C **110**, 034325](https://doi.org/10.1103/PhysRevC.110.034325) (2024).

\[70\] R. Simpson et al., arXiv:2607.05647 (2026).

\[71\] C. F. von Weizsäcker, [Z. Phys. **96**, 431 (1935)](https://doi.org/10.1007/BF01337700).

\[72\] H. A. Bethe and R. F. Bacher, [Rev. Mod. Phys. **8**, 82 (1936)](https://doi.org/10.1103/RevModPhys.8.82).

\[73\] W. D. Myers and W. J. Swiatecki, [Nucl. Phys. **81**, 1 (1966)](https://doi.org/10.1016/0029-5582(66)90639-0).

\[74\] G. Royer, [On the coefficients of the liquid drop model mass formulae and nuclear radii](https://www.sciencedirect.com/science/article/pii/S0375947408004739), Nucl. Phys. A **807**, 105 (2008).

\[75\] B. S. Ishkhanov et al., [Chin. Phys. C **43**, 014104 (2019)](https://doi.org/10.1088/1674-1137/43/1/014104), Eq. (19).
