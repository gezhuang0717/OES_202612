---
date: 18 December 2026
title: Liquid-drop terms and AMDC mass uncertainties
---

**Interactive data and plots.** Open the University of Jyväskylä (JYU) [Chart of Nuclides and Periodic Table](https://users.jyu.fi/~zgexy/CoN_PT/) \[1\] to select a nucleus and explore its isotopic chain. To reproduce a mass difference, open the [mass-filter calculator](https://gezhuang0717.github.io/oes/), enter $Z=50$, $N=83$ and select the neutron OES increment. The input masses, weights and chain plot give a central value of $-443.479$ keV. Check the coverage status when switching on AMDC covariance. The [per-nucleus data table](https://github.com/gezhuang0717/OES_202612/blob/main/UQ/data/filters.csv) preserves the values used here.

# Smooth binding and local structure

The liquid-drop picture relates binding to nuclear size and composition. The early work of von Weizsäcker and Bethe and Bacher \[2, 3\] preceded the separation of macroscopic energy and shell corrections \[4\]. Royer studied alternative surface, isospin and charge terms \[5\]. We fit two explicit references without shell corrections to test whether an improvement in mass also transfers to local differences.

## Two complete binding-energy formulas

Let $Z$ count protons, $N$ neutrons, $A=N+Z$ nucleons and $I=(N-Z)/A$ the relative neutron excess. The pairing sign $P=[(-1)^Z+(-1)^N]/2$ is $+1$ for even--even nuclei, $-1$ for odd--odd nuclei and zero for odd $A$. With positive binding $B$ in MeV, the two fits are $$\begin{aligned}
B_5={}&a_v A-a_s A^{2/3}-a_c Z(Z-1)A^{-1/3}\\
 &-a_a AI^2+a_p P A^{-p},\\
B_9={}&a_v A-a_s A^{2/3}-a_c Z(Z-1)A^{-1/3}\\
 &-a_a AI^2+a_p P A^{-p}+a_{ss} A^{2/3} I^2\\
 &-a_W |I|+a_d Z^2/A-a_k A^{1/3}.
\end{aligned}$$

**Table I.** AME2026 coefficients and a worked example. Each term is $a_j X_j$. LD5 and LD9 refer to separate fits of Eqs. (1) and (2). A dash means absent. The last column gives signed LD9 contributions for $^{132}$Sn. Coefficients and energies are in MeV. The exponent $p$ is dimensionless. Errors are conditional standard errors. Brackets give the exponent sensitivity range.

    $a_j$    $X_j$               Physical origin                                                    LD5                    LD9            $^{132}$Sn
  ---------- ------------------- -------------------------------------------------- ------------------- ---------------------- ---------------------
   $a_{v}$   $A$                 Volume: saturation of short-range binding             $15.493\pm0.062$       $16.368\pm0.249$   $2160.605\pm32.920$
   $a_{s}$   $-A^{2/3}$          Surface: fewer neighbours at the boundary             $17.101\pm0.195$       $23.730\pm1.576$   $-615.203\pm40.860$
   $a_{c}$   $-Z(Z-1)A^{-1/3}$   Coulomb: proton-pair repulsion                       $0.7007\pm0.0042$      $0.7403\pm0.0103$    $-356.220\pm4.960$
   $a_{a}$   $-AI^2$             Bulk symmetry: neutron--proton imbalance              $22.706\pm0.181$       $31.876\pm0.934$    $-247.277\pm7.242$
   $a_{p}$   $P A^{-p}$          Pairing: extra even--even binding                     $12.042\pm1.817$        $6.372\pm0.752$       $1.072\pm0.127$
   $a_{ss}$  $A^{2/3}I^2$        Surface symmetry: finite-size reduction of cost                    ---       $57.078\pm4.795$      $86.963\pm7.306$
   $a_{W}$   $-|I|$              Wigner: cusp at equal neutron and proton numbers                   ---       $55.399\pm7.895$     $-13.430\pm1.914$
   $a_{d}$   $Z^2/A$             Charge correction: finite diffuseness                              ---        $1.408\pm0.162$      $26.668\pm3.069$
   $a_{k}$   $-A^{1/3}$          Curvature: next power in the size expansion                        ---       $-9.571\pm2.618$     $48.732\pm13.331$
     $p$     ---                 Pairing exponent                                           0.5 (fixed)   0.365 \[0.30, 0.40\]                   ---

Use one column of Table I throughout a calculation. The five common coefficients are refitted. Nine counts linear terms, with a separate pairing exponent. Near constant density, radius scales as $A^{1/3}$ and area as $A^{2/3}$. The electrostatic cost scales as the number of proton pairs divided by radius. The two symmetry terms give a net cost $(a_a-a_{ss}A^{-1/3})AI^2$. The positive surface correction reduces that cost in finite nuclei. The Wigner term creates a cusp at $N=Z$. The charge correction allows for a diffuse proton surface. The curvature term is the next power in the size expansion. Its negative coefficient increases binding under our sign convention.

For $^{132}$Sn, $(Z,N)=(50,82)$, $P=1$ and $I=32/132$. The pairing contributions are $1.048\pm0.158$ and $1.072\pm0.127$ MeV in LD5 and LD9. Their similar magnitudes despite different $a_p$ illustrate why the exponent must accompany the amplitude. Summing the LD9 contributions gives $1091.909\pm0.592$ MeV. We use atomic mass excesses in keV, $\mathrm{ME}=Z\mathrm{ME}({}^{1}\mathrm H)+N\mathrm{ME}(n)-1000B$, retaining electronic binding effects.

## Calibration and transfer

We minimize the equally weighted sum of squared mass residuals for 2457 AME2020 and 2592 AME2026 non-extrapolated ground states with $N,Z\geq8$, separately by edition. NUBASE cross-checks the ground states. Ten contiguous blocks of proton numbers define the 2020 validation folds. For each exponent we solve for the linear coefficients on nine blocks and predict the tenth in turn. We scanned $0\leq p\leq1$ in steps of 0.05 and refined the minimum by bounded minimization. LD5 retains the conventional $p=1/2$. Frozen 2020 coefficients give root-mean-square (rms) errors of $4.620\pm0.693$ and $2.918\pm0.254$ MeV on the 146 additional nuclei in 2026. This is an edition-coverage test. The four-model comparison uses 145 because it also requires predictions from all four tables. Presence in an evaluation does not by itself establish the measurement date or independence from model calibration. The 2026 refits used below give $3.178\pm0.169$ and $2.446\pm0.134$ MeV on their training masses. The column-normalized LD9 design has condition number 1331. Its coefficients are correlated effective parameters. A thousand isotopic-chain bootstrap draws at fixed $p$ give standard errors of 0.25, 1.58 and 2.62 MeV for $a_v,a_s,a_k$, respectively.

## Which uncertainties change?

A filter is a weighted sum $F=\sum_i w_i m_i$ of atomic mass excesses $m_i$. We first add weights of repeated inputs and discard zero coefficients. For the AME2026 covariance matrix $C$ distributed by the Atomic Mass Data Center (AMDC), $$\begin{aligned}
u_d^2&=\sum_i w_i^2 u_i^2,\qquad u_c^2=\boldsymbol w^{\mathsf T} C\boldsymbol w,\\
u_c^2&=\sum_i w_i^2 C_{ii}+2\sum_{i<j} w_i w_j C_{ij}.
\end{aligned}$$ Here $u_i$ is the published mass uncertainty. Positive correlations reduce the variance for opposite signs and increase it for equal signs. We use the matrix diagonal in $u_c$ and the tabulated uncertainties in $u_d$. Their rounding can differ slightly. We convert squared nano-u to squared keV with $(0.00093149410242)^2$ and require a positive-semidefinite submatrix. A missing matrix element leaves $u_c$ undefined. The models stay fixed. These are experimental uncertainties, excluding fitted-parameter uncertainty and model discrepancy.

Across all proton numbers, 3249 of 27602 rows for $D_3\equiv\Delta^{(3)},R^{\mathrm OES},K,\bar{A},G_{\mathrm OES},C_\Delta,C$ in both directions have full covariance. Requiring central $Z\geq8$ gives 3229/27063 for those filters. Table II expands the set to 57662 rows with 10461 complete matrices. Rows overlap and include sign-related observables. For separation energies we include the neutron or hydrogen reference mass. $V_{1p1n}$ uses $-\mathrm{ME}(Z,N)+\mathrm{ME}(Z-1,N)+\mathrm{ME}(Z,N-1)-\mathrm{ME}(Z-1,N-1)$. The nine-point contrast $C_{\Delta,n}$ equals $(-1)^{Z+1}\delta_{np}$ in the convention of Ref. \[6\].

**Table II.** AME2026 filter comparison in keV. Axis $n$ varies neutron number and $p$ varies proton number. Mixed operators appear once. $S_1,S_2$ remove one or two nucleons and $\delta_2$ denotes the two-nucleon gap. $L$ counts measured rows with central $Z\geq8$, $H$ those with complete AMDC entries. The next columns give median diagonal and covariance uncertainties on $H$, then the median paired ratio $r=u_c/u_d$. $J$ requires all nuclear inputs to have $Z,N\geq8$. $Q$ counts the intersection of $J$ and $H$. $E_i$ is the unweighted rms of LD$i$ minus data over the indicated set. The rms uncertainties describe resampling of chains at fixed fits.

       $F$                     $L$   $H$   $u_d$   $u_c$     $r$    $J$          $E_5(J)$          $E_9(J)$   $Q$           $E_5(Q)$          $E_9(Q)$
  ---- -------------------- ------ ----- ------- ------- ------- ------ ----------------- ----------------- ----- ------------------ -----------------
   n   $\Delta^{(3)}$         2356   650    2.45    2.32   0.994   2341    $383.7\pm25.1$    $330.2\pm15.5$   647     $322.9\pm18.2$    $307.2\pm18.3$
   n   $\Delta^{(4)}$         2246   487    2.11    1.92   0.986   2231    $348.7\pm25.3$    $295.9\pm13.6$   484     $282.4\pm18.9$    $253.1\pm14.3$
   n   $\Delta^{(5)}$         2141   369    1.86    1.71   0.982   2126    $335.4\pm24.9$    $282.7\pm13.2$   368     $261.9\pm18.8$    $233.8\pm14.1$
   n   $R$                    2151   425    3.71    3.65   0.992   2136    $318.7\pm17.1$    $313.4\pm17.6$   424     $314.0\pm26.9$    $319.2\pm27.1$
   n   $R^{\mathrm{OES}}$     2151   425    3.71    3.65   0.992   2136    $318.7\pm17.1$    $313.4\pm17.6$   424     $314.0\pm26.9$    $319.2\pm27.1$
   n   $\delta_2$             2170   552    5.55    5.43   0.998   2155   $1042.9\pm59.8$    $930.9\pm40.6$   551    $1011.5\pm86.6$    $955.7\pm68.7$
   n   $K$                    2040   279    3.66    3.75   0.993   2025    $448.3\pm25.0$    $422.9\pm21.4$   279     $412.3\pm52.3$    $390.5\pm48.3$
   n   $\bar A$               2040   279    2.83    2.60   0.982   2025    $229.7\pm12.9$    $230.4\pm13.7$   279     $211.4\pm24.1$    $211.6\pm24.1$
   n   $G_{\mathrm{OES}}$     1848   163    4.79    4.49   0.988   1833    $377.6\pm23.0$    $373.1\pm20.7$   163     $317.5\pm57.5$    $316.1\pm57.5$
   n   $C$                    1773    36    5.77    5.65   0.972   1758    $190.5\pm18.2$    $212.9\pm26.3$    36       $75.5\pm8.5$      $75.5\pm8.9$
   n   $C_\Delta$             1970   106    3.39    3.23   0.978   1953    $381.3\pm20.6$    $330.0\pm13.4$   106     $272.1\pm20.2$    $254.3\pm13.1$
   pn  $\delta V_{pn}$        2077   405    1.40    1.37   0.999   2049    $177.7\pm22.7$    $110.3\pm10.6$   405     $159.2\pm25.5$     $92.4\pm11.4$
   pn  $V_{1p1n}$             2258   413    4.79    4.72   0.998   2235    $456.3\pm29.1$    $382.1\pm18.9$   411     $396.8\pm30.3$    $375.5\pm38.6$
   n   $T_n$                    60     6    2.71    2.24   0.982     60    $312.8\pm27.8$    $309.7\pm25.3$     6     $293.2\pm81.1$    $303.7\pm83.8$
   n   $S_1$                  2473   876    3.23    3.06   0.999   2458    $777.1\pm40.9$    $622.1\pm21.0$   873     $711.5\pm32.7$    $644.2\pm26.7$
   n   $S_2$                  2379   840    3.32    3.25   1.000   2364   $1318.0\pm69.6$   $1046.7\pm34.4$   837    $1227.2\pm57.9$   $1099.0\pm38.6$
   p   $\Delta^{(3)}$         2234   532    2.99    2.90   0.998   2215    $371.3\pm18.9$    $315.6\pm11.8$   530     $354.1\pm24.1$    $291.8\pm16.0$
   p   $\Delta^{(4)}$         2083   341    2.78    2.69   0.994   2056    $311.2\pm16.2$     $267.3\pm9.7$   338     $317.1\pm23.9$    $255.4\pm17.7$
   p   $\Delta^{(5)}$         1924   218    2.55    2.44   0.991   1900    $292.0\pm15.3$     $248.8\pm9.4$   216     $296.2\pm27.4$    $249.6\pm21.1$
   p   $R$                    1945   280    5.04    4.82   0.996   1910    $351.0\pm19.6$    $344.7\pm19.2$   277     $300.8\pm32.0$    $275.9\pm28.0$
   p   $R^{\mathrm{OES}}$     1945   280    5.04    4.82   0.996   1910    $351.0\pm19.6$    $344.7\pm19.2$   277     $300.8\pm32.0$    $275.9\pm28.0$
   p   $\delta_2$             1987   453    7.61    7.59   1.000   1963   $1294.7\pm86.7$    $985.9\pm44.9$   451   $1153.0\pm101.3$    $950.6\pm72.6$
   p   $K$                    1781   135    5.37    5.25   0.994   1749    $480.5\pm27.3$    $453.7\pm24.5$   133     $427.7\pm72.8$    $332.5\pm44.7$
   p   $\bar A$               1781   135    4.16    4.09   0.986   1749    $251.9\pm14.5$    $251.4\pm14.9$   133     $223.7\pm40.1$    $164.2\pm19.0$
   p   $G_{\mathrm{OES}}$     1488    71    6.23    6.17   0.974   1461    $391.4\pm25.8$    $387.8\pm24.0$    70     $220.5\pm32.7$    $192.3\pm28.1$
   p   $C$                    1686    32    7.04    6.54   0.960   1659    $197.2\pm17.2$    $215.2\pm24.9$    32     $130.4\pm36.4$    $123.1\pm31.7$
   p   $C_\Delta$             1970   106    3.39    3.23   0.978   1953    $381.3\pm19.0$    $330.0\pm12.5$   106     $272.1\pm24.2$    $254.3\pm19.2$
   p   $S_1$                  2401   804    3.56    3.45   0.999   2377    $940.3\pm61.7$    $601.1\pm18.4$   801     $750.0\pm37.2$    $575.7\pm24.3$
   p   $S_2$                  2304   763    4.06    4.01   1.000   2272   $1612.9\pm94.1$    $982.6\pm30.4$   759    $1335.7\pm67.7$    $942.4\pm36.9$

![image](figures/LD_cov.png){width="5.8in"}

**Figure 1.** AME2026 uncertainties and model errors. (a) Points are median paired ratios, bars the 5th to 95th percentiles across nuclei. (b,c) Percentage change $100(E_9/E_5-1)$ of the rms filter error for all eligible nuclei and the subset with complete AMDC entries. Negative values favour LD9. Mixed differences and neutron endpoints appear only once. The sample changes between panels, not the fitted coefficients.

## What the residuals show

## Uncertainty in the model comparison

For a signed basis vector $h$ the conditional fit variance is $h^{T}C_a h$. For a filter with weights $w_i$ on mass excesses, $h=-1000\sum_i w_i X_i$ in keV per MeV. We use 1000 whole-isotope-chain refits at fixed exponent to estimate the coefficient covariance $C_a$. For $^{132}$Sn the AME binding proxy is $1102.84318\pm0.00198$ MeV (diagonal inputs). The LD9 standard error is 0.592 MeV after coefficient correlations. Neither error accounts for missing shell physics. Shared calibration data preclude assuming independent errors for residuals. We resample the fixed residuals 1000 times by central $Z$ for neutron and mixed filters and by central $N$ for proton filters. This measures sensitivity to chain composition. Shared masses across chains can induce additional dependence. The exponent range omits one validation block at a time from the score on the recorded trial grid, with fold predictions held fixed. This is a sensitivity check, not a confidence interval. For the 2136 neutron OES increments in the fit domain, LD5 and LD9 give $318.75\pm16.96$ and $313.42\pm18.18$ keV rms errors. At even $N$ the error falls from $393.82\pm22.66$ to $353.56\pm15.89$ keV, whereas at odd $N$ it rises from $221.81\pm14.24$ to $268.35\pm30.59$ keV. The combined improvement masks opposite trends. On the 424 increments with full covariance inside the fit domain, the ranking reverses ($313.95\pm27.34$ versus $319.19\pm27.23$ keV). This is a sample-selection effect in Fig. 1. A change of error propagation alone leaves both central values and unweighted rms unchanged. In 5000 paired chain draws the 95% percentile interval for LD9 minus LD5 is $[-34.7,24.4]$ keV overall, $[-75.7,-10.8]$ keV at even $N$ and $[-1.3,95.0]$ keV at odd $N$. Only the even subset excludes zero in these marginal comparisons. No multiple-testing adjustment was applied.

**Table III.** Fixed historical parameters and present refits. The first five columns of coefficients are in MeV. The exponent is dimensionless. The last three columns give mass rms in MeV and odd-centred three-point rms in keV (1185 AME2026 centres), with chain standard errors. Literature inputs are fixed as printed, with no assigned uncertainty. For our fits see Table I.

  Set       $a_v$     $a_s$     $a_c$     $a_a$   $a_p$    $p$         AME2020         AME2026            $D_3$
  ----- --------- --------- --------- --------- ------- ------ --------------- --------------- ----------------
  R         15.75      17.8     0.711      23.7   11.18    0.5   $7.41\pm0.24$   $7.39\pm0.24$   $340.2\pm16.6$
  T          15.5      16.8      0.72      23.0    34.0   0.75   $9.13\pm0.50$   $9.22\pm0.50$   $443.7\pm34.5$
  G       15.7827   17.9042   0.72404   23.7193    11.0    0.5   $3.87\pm0.20$   $4.03\pm0.22$   $340.4\pm15.6$
  LD5     Table I                                                $3.08\pm0.15$   $3.18\pm0.16$   $354.9\pm21.1$
  LD9     Table I                                                $2.42\pm0.13$   $2.45\pm0.12$   $333.3\pm18.8$

Table III uses the teaching examples of [G. Röpke (R)](https://events.ift.uni.wroc.pl/event/68/sessions/27/attachments/110/170/Roepke_II.pdf) and [P. Teixeira-Dias (T)](https://www.pp.rhul.ac.uk/~ptd/TEACHING/PH2510/nuclear-2-d.pdf). For [G. Royer and C. Gautier (G)](https://arxiv.org/abs/nucl-th/0608064), we omit the shell correction from their Eq. (7). These are our recalculations. The LD fits have an in-sample advantage. The three-point residual is half the second difference along $N$, distinct from the OES increment. The historical comparison uses 5000 draws per sample. Small differences from 1000-draw standard errors reflect simulation noise.

The signed endpoint change in Fig. 2 $T_n=\Delta_n^{(3)}(M+2)-\Delta_n^{(3)}(M-2)$ removes the central value at neutron closure $M$. For Sn at $M=82$ the measured change is $-513.29$ keV, compared with $-25.06$ and $-19.03$ keV. Both smooth fits miss the amplitude. For Pb at 126 the corresponding values are $+4.52$, $-12.09$ and $-9.88$ keV. Neither endpoint has full covariance. Of 60 chains only six qualify. In Ce at 82 the value stays $-113.01$ keV while its uncertainty falls from 2.97 to 1.67 keV. This example separates a change in experimental precision from the large residual between data and smooth binding.

![image](figures/endpoint.png){width="5.8in"}

**Figure 2.** Signed change $T_n$ between the even neutron numbers $M-2$ and $M+2$ on 60 chains at $M=28,50,82,126$. Blue circles and red squares distinguish even and odd $Z$. Thick bars use diagonal mass uncertainties and thin bars give the arbitrary-correlation upper bound. Only six endpoint combinations permit full AMDC propagation. The Sn and Pb comparison tests the net change after cancellation of the central three-point value.

# Reading and reproducing the results

#### Data trail.

The archived AME2026 unrounded table dated 24 October 2026 supplies mass excesses. The AME2026 and NUBASE2026 evaluations are identified by their source headers (Huang et al., and Kondev et al., Chin. Phys. C 50, 2026). The input archive and earlier fits are in the companion LD2026 directory. The coefficient rows named Fixed and Curvature with source AM26 specify LD5 and LD9. The legacy row named LD5 there uses a different, optimized exponent and is excluded here.

#### How to compute an entry.

Look up the ground state at each required $(Z,N)$ and exclude extrapolated values. For a fixed $Z$, let $m_j$ denote the mass excess at $N+j$. The separation energies are $S_j=m_{-j}+j m_n-m_0$ for $j=1,2$ with free neutron excess $m_n$. For a proton chain replace the neutron with hydrogen and vary $Z$. Define $D_3=(-1)^N(m_{-1}-2m_0+m_1)/2$. The four-point value averages $D_3(N-1)$ and $D_3(N)$, and the five-point value uses weights $(1,2,1)/4$ on three consecutive $D_3$ values centred at $N$. The gap is $S_2(N)-S_2(N+2)$.

The residual $R=m_1/2-m_0+m_{-2}-m_{-3}/2$ removes a quadratic background. Write $U=(-1)^N R=D_3(N)-D_3(N-2)$. Then $K=R(N)+R(N+1)$, $\bar A=[U(N)+U(N+1)]/2$, and $G_{\mathrm{OES}}=\bar A(N+2)-\bar A(N)$ using the left integer as pair index. Subtract the average of the two adjacent chains from $D_3$ or $U$ to obtain $C_\Delta$ or $C$. The two-step $\delta V_{pn}$ uses the unit-step mixed difference with both steps doubled and the result divided by four. The endpoint $T_n$ sums $U(M)$ and $U(M+2)$ before propagating errors.

#### Replicating the comparison.

Use Python 3.12 with NumPy, pandas and matplotlib. Run `python compare.py`, `python verify.py`, `python atlas.py`, then `bash build.sh`. Tectonic and Noto CJK fonts build the papers. To regenerate the sparse covariance file, pass the archived covariance.mas26 path to the comparison script. The script checks its SHA-256, matches ground states by $10000A+10Z$ and multiplies each covariance by $(0.00093149410242)^2$ to obtain squared keV. It checks every input uncertainty within the larger of 0.001 keV or two percent, and tests the matrix eigenvalues. Missing entries remain blank. The sparse file retains all entries required by the analyzed kernels, not arbitrary future combinations.

In the filter CSV, measured denotes the evaluated filter, diag and full denote $u_d,u_c$, and bound is $\sum_i |w_i|u_i$. The absolute residual divided by either uncertainty measures the size of the discrepancy in units of experimental precision. It is not a significance test of a fitted model. The uncertainty bars exclude model errors and correlations between different rows. Neither prescription performs a covariance-weighted refit.

#### Example of the covariance calculation.

Take the Ce chain ($Z=58$) at $M=82$. Use mass excesses at offsets $(-3,-2,-1,1,2,3)$ in this order. The endpoint weights are $(-1,2,-1,1,-2,1)/2$. The middle mass at $M$ cancels before error propagation. Squaring the two rounded error estimates gives $2.97^2=8.82$ and $1.67^2=2.79$ in squared keV. The cross terms therefore remove about 6.03 squared keV, up to rounding of the inputs. The rms columns in the table compare unweighted differences. A reader interested in correlated fits across several endpoints also needs the off-diagonal entries between rows of the transformation matrix $W$, because their joint covariance is $WCW^{\mathsf T}$.

#### When to use each reference.

Use LD5 for a transparent smooth control. Use LD9 to test sensitivity to finite-size and isospin terms. For odd-$N$ increments report both. Neither model includes a discontinuous change in shell occupancy. A residual in either fit may also reflect deformation or changes of the blocked orbital. The $N$ parity here means even or odd neutron number and is distinct from the spatial parity in a nuclear spin assignment.

# How the reference models were chosen

A coefficient is the multiplier in MeV. Its contribution is that multiplier times the signed, dimensionless basis function. The following comparison gives the original calibration history. In the first two rows only the pairing exponent rule differs. Z2 substitutes $Z^2$ for $Z(Z-1)$ in the Coulomb term. The remaining rows return to $Z(Z-1)$ and add terms successively. Surface adds $a_{ss}$, Wigner adds $a_W$, Extended adds $a_d$ and Curvature adds $a_k$. Each addition triggers a complete refit.

**Table IV.** Model selection in MeV. CV pools squared errors for omitted 2020 proton-number blocks before taking the square root. New gives rms for the 146 additional nuclei. MAE is their mean absolute error.

  Model            $p$       CV             New             MAE
  ----------- -------- -------- --------------- ---------------
  LD5           0.5000   3.3570   $4.62\pm0.69$   $3.06\pm0.42$
  Free five     0.4465   3.3568   $4.63\pm0.69$   $3.06\pm0.42$
  Z2            0.4470   3.3313   $4.67\pm0.68$   $3.11\pm0.44$
  Surface       0.3796   2.9423   $3.81\pm0.40$   $2.76\pm0.33$
  Wigner        0.5470   2.7907   $3.44\pm0.27$   $2.72\pm0.25$
  Extended      0.4574   2.7211   $2.94\pm0.26$   $2.28\pm0.22$
  Curvature     0.3650   2.6630   $2.92\pm0.25$   $2.31\pm0.22$

The least CV error identifies Curvature. Extended has the smallest MAE on the new nuclei. The RMS advantage of Curvature over Extended is only 24 keV there. A change of loss can therefore change the preferred fit. No statistical separation of these two fits is inferred.

**Table V.** How to transfer the coefficients across editions. The first two numeric columns give independent AME2020 fits at the fixed reference powers. The last two give conditional AME2026 chain-bootstrap standard errors for the coefficients in Table I. All units are MeV.

                             LD5                 LD9       SE5       SE9
  ---------- ------------------- ------------------- --------- ---------
  $a_{v}$       $15.566\pm0.054$    $16.374\pm0.281$   0.06211   0.24940
  $a_{s}$       $17.341\pm0.169$    $23.743\pm1.781$   0.19473   1.57610
  $a_{c}$      $0.7052\pm0.0037$   $0.7399\pm0.0115$   0.00425   0.01031
  $a_{a}$       $22.879\pm0.156$    $32.089\pm1.011$   0.18144   0.93353
  $a_{p}$       $12.419\pm1.655$     $6.638\pm0.733$   1.81702   0.75245
  $a_{ss}$                   ---    $58.336\pm5.016$       ---   4.79540
  $a_{W}$                    ---    $57.366\pm8.373$       ---   7.89469
  $a_{d}$                    ---     $1.365\pm0.208$       ---   0.16207
  $a_{k}$                    ---    $-9.678\pm2.967$       ---   2.61825

The AME2020 and AME2026 curvature fits yield 2.41744 and 2.44570 MeV rms. Separate NUBASE fits give 2.41747 and 2.44573 MeV. On the 2446 common AME nuclei the corresponding refits yield 2.41921 and 2.41601 MeV. The additional 146 nuclei and 11 removals explain why a fixed sample matters. The 2026 training optimum for the nine-term exponent, 0.39703, lowers the rms by just 0.07 keV relative to the 2020-selected power.

To reproduce the calibration, install the pinned packages in LD2026/requirements.txt. Run fit.py there for seven model variants, profile_fit.py for free exponents and validate.py to check the scalar predictions. In results, coefficients.csv contains the 42 fixed or selected-power fits. The free_p.csv rows use separately optimized powers. The covariance files from that directory describe coefficient variation under chain resampling. They must never be substituted for AMDC mass covariance.

# References {#references .unnumbered}

\[1\] Z. Ge, [Chart of Nuclides and Periodic Table](https://users.jyu.fi/~zgexy/CoN_PT/), University of Jyväskylä, <https://users.jyu.fi/~zgexy/CoN_PT/> (accessed 18 December 2026).

\[2\] C. F. von Weizsäcker, [Z. Phys. **96**, 431 (1935)](https://doi.org/10.1007/BF01337700).

\[3\] H. A. Bethe and R. F. Bacher, [Rev. Mod. Phys. **8**, 82 (1936)](https://doi.org/10.1103/RevModPhys.8.82).

\[4\] W. D. Myers and W. J. Swiatecki, [Nucl. Phys. **81**, 1 (1966)](https://doi.org/10.1016/0029-5582(66)90639-0).

\[5\] G. Royer, [On the coefficients of the liquid drop model mass formulae and nuclear radii](https://www.sciencedirect.com/science/article/pii/S0375947408004739), Nucl. Phys. A **807**, 105 (2008).

\[6\] B. S. Ishkhanov et al., [Chin. Phys. C **43**, 014104 (2019)](https://doi.org/10.1088/1674-1137/43/1/014104), Eq. (19).
