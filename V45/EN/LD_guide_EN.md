---
date: 18 December 2026
title: Liquid-drop terms and AMDC mass uncertainties
---

**Interactive data and plots.** Open the University of Jyväskylä (JYU) [Chart of Nuclides and Periodic Table](https://users.jyu.fi/~zgexy/CoN_PT/) \[1\] to select a nucleus and explore its isotopic chain. To reproduce a mass difference, open the [mass-filter calculator](https://gezhuang0717.github.io/oes/), enter $Z=50$, $N=83$ and select the neutron OES increment. The input masses, weights and chain plot give a central value of $-443.479$ keV. Check the coverage status when switching on AMDC covariance. The [per-nucleus data table](https://github.com/gezhuang0717/OES_202612/blob/main/V45/data/filters.csv) preserves the values used here.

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

**Table I.** AME2026 coefficients and a worked example. Each term is $a_j X_j$. LD5 and LD9 refer to separate fits of Eqs. (1) and (2). A dash means absent. The last column gives signed LD9 contributions for $^{132}$Sn. Coefficients and energies are in MeV. The exponent $p$ is dimensionless.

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

Use one column of Table I throughout a calculation. The five common coefficients are refitted. Nine counts linear terms, with a separate pairing exponent. Near constant density, radius scales as $A^{1/3}$ and area as $A^{2/3}$. The electrostatic cost scales as the number of proton pairs divided by radius. The two symmetry terms give a net cost $(a_a-a_{ss}A^{-1/3})AI^2$. The positive surface correction reduces that cost in finite nuclei. The Wigner term creates a cusp at $N=Z$. The charge correction allows for a diffuse proton surface. The curvature term is the next power in the size expansion. Its negative coefficient increases binding under our sign convention.

For $^{132}$Sn, $(Z,N)=(50,82)$, $P=1$ and $I=32/132$. The pairing contributions are 1.048 and 1.072 MeV in LD5 and LD9. Their similar magnitudes despite different $a_p$ illustrate why the exponent must accompany the amplitude. Summing the LD9 contributions gives 1091.909 MeV. We use atomic mass excesses in keV, $\mathrm{ME}=Z\mathrm{ME}({}^{1}\mathrm H)+N\mathrm{ME}(n)-1000B$, retaining electronic binding effects.

## Calibration and transfer

We minimize the equally weighted sum of squared mass residuals for 2457 AME2020 and 2592 AME2026 non-extrapolated ground states with $N,Z\geq8$, separately by edition. NUBASE cross-checks the ground states. Ten contiguous blocks of proton numbers define the 2020 validation folds. For each exponent we solve for the linear coefficients on nine blocks and predict the tenth in turn. We scanned $0\leq p\leq1$ in steps of 0.05 and refined the minimum by bounded minimization. LD5 retains the conventional $p=1/2$. Frozen 2020 coefficients give root-mean-square (rms) errors of 4.620 and 2.918 MeV on the 146 additional nuclei in 2026. This is an edition-coverage test. The four-model comparison uses 145 because it also requires predictions from all four tables. Presence in an evaluation does not by itself establish the measurement date or independence from model calibration. The 2026 refits used below give 3.178 and 2.446 MeV on their training masses. The column-normalized LD9 design has condition number 1331. Its coefficients are correlated effective parameters. A thousand isotopic-chain bootstrap draws at fixed $p$ give standard errors of 0.25, 1.58 and 2.62 MeV for $a_v,a_s,a_k$, respectively.

## Which uncertainties change?

A filter is a weighted sum $F=\sum_i w_i m_i$ of atomic mass excesses $m_i$. We first add weights of repeated inputs and discard zero coefficients. For the AME2026 covariance matrix $C$ distributed by the Atomic Mass Data Center (AMDC), $$\begin{aligned}
u_d^2&=\sum_i w_i^2 u_i^2,\qquad u_c^2=\boldsymbol w^{\mathsf T} C\boldsymbol w,\\
u_c^2&=\sum_i w_i^2 C_{ii}+2\sum_{i<j} w_i w_j C_{ij}.
\end{aligned}$$ Here $u_i$ is the published mass uncertainty. Positive correlations reduce the variance for opposite signs and increase it for equal signs. We use the matrix diagonal in $u_c$ and the tabulated uncertainties in $u_d$. Their rounding can differ slightly. We convert squared nano-u to squared keV with $(0.00093149410242)^2$ and require a positive-semidefinite submatrix. A missing matrix element leaves $u_c$ undefined. The models stay fixed. These are experimental uncertainties, excluding fitted-parameter uncertainty and model discrepancy.

Across all proton numbers, 3249 of 27602 rows for $D_3\equiv\Delta^{(3)},R^{\mathrm OES},K,\bar{A},G_{\mathrm OES},C_\Delta,C$ in both directions have full covariance. Requiring central $Z\geq8$ gives 3229/27063 for those filters. Table II expands the set to 57662 rows with 10461 complete matrices. Rows overlap and include sign-related observables. For separation energies we include the neutron or hydrogen reference mass. $V_{1p1n}$ uses $-\mathrm{ME}(Z,N)+\mathrm{ME}(Z-1,N)+\mathrm{ME}(Z,N-1)-\mathrm{ME}(Z-1,N-1)$. The nine-point contrast $C_{\Delta,n}$ equals $(-1)^{Z+1}\delta_{np}$ in the convention of Ref. \[6\].

**Table II.** AME2026 filter comparison in keV. Axis $n$ varies neutron number and $p$ varies proton number. Mixed operators appear once. $S_1,S_2$ remove one or two nucleons and $\delta_2$ denotes the two-nucleon gap. $L$ counts measured rows with central $Z\geq8$, $H$ those with complete AMDC entries. The next columns give median diagonal and covariance uncertainties on $H$, then the median paired ratio $r=u_c/u_d$. $J$ requires all nuclear inputs to have $Z,N\geq8$. $Q$ counts the intersection of $J$ and $H$. $E_i$ is the unweighted rms of LD$i$ minus data over the indicated set.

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

**Figure 1.** AME2026 uncertainties and model errors. (a) Points are median paired ratios, bars the 5th to 95th percentiles across nuclei. (b,c) Percentage change $100(E_9/E_5-1)$ of the rms filter error for all eligible nuclei and the subset with complete AMDC entries. Negative values favour LD9. Mixed differences and neutron endpoints appear only once. The sample changes between panels, not the fitted coefficients.

## What the residuals show

For the 2136 neutron OES increments in the fit domain, LD5 and LD9 give 318.75 and 313.42 keV rms errors. At even $N$ the error falls from 393.82 to 353.56 keV, whereas at odd $N$ it rises from 221.81 to 268.35 keV. The combined improvement masks opposite trends. On the 424 increments with full covariance inside the fit domain, the ranking reverses (313.95 versus 319.19 keV). This is a sample-selection effect in Fig. 1. A change of error propagation alone leaves both central values and unweighted rms unchanged.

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

**Table III.** Model selection in MeV. CV pools squared errors for omitted 2020 proton-number blocks before taking the square root. New gives rms for the 146 additional nuclei. MAE is their mean absolute error.

  Model            $p$       CV      New      MAE
  ----------- -------- -------- -------- --------
  LD5           0.5000   3.3570   4.6203   3.0566
  Free five     0.4465   3.3568   4.6264   3.0618
  Z2            0.4470   3.3313   4.6728   3.1147
  Surface       0.3796   2.9423   3.8052   2.7611
  Wigner        0.5470   2.7907   3.4361   2.7215
  Extended      0.4574   2.7211   2.9420   2.2827
  Curvature     0.3650   2.6630   2.9183   2.3131

The least CV error identifies Curvature. Extended has the smallest MAE on the new nuclei. The RMS advantage of Curvature over Extended is only 24 keV there. A change of loss can therefore change the preferred fit. No statistical separation of these two fits is inferred.

**Table IV.** How to transfer the coefficients across editions. The first two numeric columns give independent AME2020 fits at the fixed reference powers. The last two give conditional AME2026 chain-bootstrap standard errors for the coefficients in Table I. All units are MeV.

                    LD5        LD9       SE5       SE9
  ---------- ---------- ---------- --------- ---------
  $a_{v}$      15.56565   16.37415   0.06211   0.24940
  $a_{s}$      17.34069   23.74332   0.19473   1.57610
  $a_{c}$       0.70518    0.73994   0.00425   0.01031
  $a_{a}$      22.87917   32.08917   0.18144   0.93353
  $a_{p}$      12.41851    6.63830   1.81702   0.75245
  $a_{ss}$          ---   58.33572       ---   4.79540
  $a_{W}$           ---   57.36575       ---   7.89469
  $a_{d}$           ---    1.36459       ---   0.16207
  $a_{k}$           ---   -9.67814       ---   2.61825

The AME2020 and AME2026 curvature fits yield 2.41744 and 2.44570 MeV rms. Separate NUBASE fits give 2.41747 and 2.44573 MeV. On the 2446 common AME nuclei the corresponding refits yield 2.41921 and 2.41601 MeV. The additional 146 nuclei and 11 removals explain why a fixed sample matters. The 2026 training optimum for the nine-term exponent, 0.39703, lowers the rms by just 0.07 keV relative to the 2020-selected power.

To reproduce the calibration, install the pinned packages in LD2026/requirements.txt. Run fit.py there for seven model variants, profile_fit.py for free exponents and validate.py to check the scalar predictions. In results, coefficients.csv contains the 42 fixed or selected-power fits. The free_p.csv rows use separately optimized powers. The covariance files from that directory describe coefficient variation under chain resampling. They must never be substituted for AMDC mass covariance.

# References {#references .unnumbered}

\[1\] Z. Ge, [Chart of Nuclides and Periodic Table](https://users.jyu.fi/~zgexy/CoN_PT/), University of Jyväskylä, <https://users.jyu.fi/~zgexy/CoN_PT/> (accessed 18 December 2026).

\[2\] C. F. von Weizsäcker, [Z. Phys. **96**, 431 (1935)](https://doi.org/10.1007/BF01337700).

\[3\] H. A. Bethe and R. F. Bacher, [Rev. Mod. Phys. **8**, 82 (1936)](https://doi.org/10.1103/RevModPhys.8.82).

\[4\] W. D. Myers and W. J. Swiatecki, [Nucl. Phys. **81**, 1 (1966)](https://doi.org/10.1016/0029-5582(66)90639-0).

\[5\] G. Royer, [On the coefficients of the liquid drop model mass formulae and nuclear radii](https://www.sciencedirect.com/science/article/pii/S0375947408004739), Nucl. Phys. A **807**, 105 (2008).

\[6\] B. S. Ishkhanov et al., [Chin. Phys. C **43**, 014104 (2019)](https://doi.org/10.1088/1674-1137/43/1/014104), Eq. (19).
