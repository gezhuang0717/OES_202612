# Figure atlas: nuclear masses along N = Z

[Front page](README.md) · [中文](Figure%20atlas%20ZH.md)

Every figure is drawn by [code/2 draw figures.py](code/2%20draw%20figures.py); `python "2 draw figures.py" 5` redraws only Fig. 5.

## Fig. 1: Weights and response of the eight filters

![Figure 1](figures/Fig%201.png)

Filters used in this work. (a)–(h) Weights of the masses, with the central nucleus at $(N_0,Z_0)$. The dashed line is $N=Z$. Red and blue squares carry positive and negative weights. (i) Response of each filter to one unit of the term named on the left, for a filter placed at $N=Z$. A zero in the first row means that the Wigner cusp cancels exactly. The last row gives the smooth part of a liquid drop at $A=80$ in MeV, calculated with the parameters of Ge2026 without symmetry, pairing and Wigner terms.

Data: none; the weights are defined in code/masses.py · [PDF](figures/Fig%201.pdf) · function `f1()`

## Fig. 2: Three gaps at N = Z

![Figure 2](figures/Fig%202.png)

\(a\) Two-neutron gap (circles), two-proton gap (squares) and $\alpha$ gap (diamonds) of even–even $N=Z$ nuclei from AME2026. The dashed curve is the contribution $4W$ of the Wigner energy to $\delta_{2n}$ and $\delta_{2p}$ for $W=47/A$ MeV. Vertical dashed lines mark $A=28$, 40, 56 and 100. In the gray range at least one of the two usual gaps needs a proton-rich mass that has not been measured. (b) Left bars: sum of the two usual gaps. Right bars: the proton–neutron interaction of Eq. (4). Their difference, printed above, is the $\alpha$ gap in MeV. Most uncertainties are smaller than the symbols.

Data: [gaps along N=Z.csv](data/gaps%20along%20N%3DZ.csv) · [PDF](figures/Fig%202.pdf) · function `f2()`

## Fig. 3: Alpha gap: map, walls and chains

![Figure 3](figures/Fig%203.png)

The $\alpha$ gap of even–even nuclei. (a) Map. The diagonal dashed line is $N=Z$. Horizontal and vertical dashed lines follow $Z$ or $N=8$, 14, 20, 28 and 50. Black frames mark the crossings discussed in the text, and the violet frame marks $^{80}$Zr. The color scale is linear near zero and logarithmic beyond. (b) The same values as walls at constant $N-Z$. (c) Chains of constant $N-Z$. Vertical dashed lines mark $Z=28$ and 50. The dotted line is the smooth liquid drop at $N=Z$. (d) Enlarged part between the closures. The shaded band contains $^{76}$Sr and $^{80}$Zr. Peaks that leave the panel belong to $N=50$. Error bars smaller than the symbols are not visible.

Data: [alpha gap map.csv](data/alpha%20gap%20map.csv), [gaps along N=Z.csv](data/gaps%20along%20N%3DZ.csv) · [PDF](figures/Fig%203.pdf) · function `f3()`

## Fig. 4: Is a double closure the sum of two?

![Figure 4](figures/Fig%204.png)

\(a\) $\alpha$ gap of doubly magic nuclei against the sum of the proton and neutron ridges next to them. The dashed line marks equality and the band $\pm0.35$ MeV. (b) Remainder $R_\alpha$ of Eq. (5) in AME2026 (filled circles) and in six mass models (open symbols). The dashed line and the band have the same meaning as in (a). Red bars show a smooth liquid drop, the value without shell closures. The distance from the red bar to the circle is the binding gained by the double closure. The model tables start at $Z=8$ and do not contain all neighbors of $^{16}$O, and HFB-D1M lacks a neighbor of $^{100}$Sn. $^{80}$Zr is shown for comparison. Where no error bar is visible it is smaller than the symbol.

Data: [additivity.csv](data/additivity.csv) · [PDF](figures/Fig%204.pdf) · function `f4()`

## Fig. 5: Wigner coefficient up to 96Cd

![Figure 5](figures/Fig%205.png)

\(a\) Wigner coefficient of Eq. (6) multiplied by $A$. Circles use measured masses only. Open diamonds use one mass derived from a mirror nucleus. Open symbols connected by lines are mass models. The orange line is $47$ MeV \[Satula1997\], and the band shows the mean and standard deviation of the measured values for $20\leq A\leq76$. (b) Proton–neutron double difference of even–even (circles) and odd–odd (squares) $N=Z$ nuclei. Open symbols contain a predicted mass. The dotted curve $\kappa/A$ follows from $T(T+1)$ with $\kappa=76$ MeV. Vertical dashed lines mark $A=28$, 40, 56 and 100.

Data: [Wigner coefficient.csv](data/Wigner%20coefficient.csv), [proton-neutron double difference.csv](data/proton-neutron%20double%20difference.csv) · [PDF](figures/Fig%205.pdf) · function `f5()`

## Fig. 6: Proton-neutron pairs and isospin ladder

![Figure 6](figures/Fig%206.png)

\(a\) Energy of odd–odd nuclei above the mean of their even–even neighbors with the same $N-Z$: $T=1$ states (circles) and $T=0$ states (diamonds) at $N=Z$, and ground states at $N=Z+2$ (squares). The curve and the band show $152/A$ MeV and the scatter of the data for $46\leq A\leq82$. (b) The $T=0$ term $d$ of Eq. (8) in units of $W$. The dashed line is the SU(4) value 1 and the dotted line the earlier estimate 0.56 quoted in Satula1997. Red bars are new. The value of $^{94}$Ag uses the $7^+$ state \[Virtanen2026\]; its error bar is shown. (c) Ratio of the excitation energies of the $T=2$ and $T=1$ states at $N=Z$. Horizontal lines are the ratios for $T^2$, $T(T+1)$ and $T(T+4)$. Filled circles use measured energies only. Open circles use a $T=2$ energy derived from the analog nucleus and, for $A\geq68$ except $A=76$ and 80, the curve in (a) for $T=1$. Their error bars are mainly common to all points. Vertical dashed lines in (a) and (c) mark $A=28$, 40 and 56.

Data: [isospin rungs.csv](data/isospin%20rungs.csv), [pair staggering at constant N-Z.csv](data/pair%20staggering%20at%20constant%20N-Z.csv), [isospin parameter x.csv](data/isospin%20parameter%20x.csv) · [PDF](figures/Fig%206.pdf) · function `f6()`

## Fig. 7: Isospin symmetry, predicted masses, half-lives

![Figure 7](figures/Fig%207.png)

\(a\) Curvature $c$ of the $T=1$ triplets. Circles are measured, open squares contain at least one extrapolated AME2026 value. The dashed line is a linear fit to the measured triplets with $A\geq26$. (b) Masses of odd–odd $N=Z$ nuclei relative to the prediction adopted here. Open triangles show the two methods separately, open squares the extrapolated AME2026 values. In the shaded range no mass is measured. (c) Half-lives of superallowed Fermi decays: measured (circles), calculated with the predicted masses (open diamonds) and with the extrapolated AME2026 masses (open squares). A symbol without error bar in (c) is a calculated value or has an uncertainty smaller than the symbol.

Data: [triplet curvature.csv](data/triplet%20curvature.csv), [odd-odd N=Z masses.csv](data/odd-odd%20N%3DZ%20masses.csv) · [PDF](figures/Fig%207.pdf) · function `f7()`

## Fig. 8: Strength from a mass and a half-life

![Figure 8](figures/Fig%208.png)

Transition strength obtained from a mass and a half-life, Eq. (12). (a) Odd–odd $N=Z$ nuclei with a $0^+$, $T=1$ parent state. The dashed line is the Fermi strength 2. In the gray range the measured half-life is longer than the assumed mass allows. At $A\geq86$ the symbols of each nucleus are shifted sideways for clarity. (b) Strength in excess of the Fermi strength $B_{\rm F}$, divided by $g_A^2$. Open symbols contain an extrapolated mass ($^{70}$Kr, because of its daughter $^{70}$Br) or a mass predicted here from the mirror nucleus ($A\geq91$). Nuclei with uncertainties above 0.5 are omitted. Vertical dashed lines mark $A=40$ and 56.

Data: [beta strength in half-lives.csv](data/beta%20strength%20in%20half-lives.csv), [masses from half-lives.csv](data/masses%20from%20half-lives.csv) · [PDF](figures/Fig%208.pdf) · function `f8()`

## Fig. 9: Mass of 100Sn and what is measured near N = Z

![Figure 9](figures/Fig%209.png)

\(a\) Mass excess of $^{100}$Sn. The value of AME2026 corresponds to the $\beta$-decay energy of Hinke2012. The second point follows from the decay energy of Lubos2019 and the $^{100}$In mass of Mougeot2021. Open diamonds are the estimates of this work from the comparison with other double closures, from Gamow–Teller energies and their mean (band). The lower six open symbols are mass models. (b) Nuclei near $N=Z$. The green scale gives the uncertainty of measured AME2026 masses. Orange cells are predicted here from isospin symmetry, and the red frames mark the odd–odd $N=Z$ nuclei of Table I.

Data: [tin-100.csv](data/tin-100.csv), [proton-rich masses from mirror nuclei.csv](data/proton-rich%20masses%20from%20mirror%20nuclei.csv), [odd-odd N=Z masses.csv](data/odd-odd%20N%3DZ%20masses.csv) · [PDF](figures/Fig%209.pdf) · function `f9()`

## Fig. 10: Gamow-Teller decay near 100Sn

![Figure 10](figures/Fig%2010.png)

Gamow–Teller decay near $^{100}$Sn. (a) Energy of Eq. (14) for 21 nuclei from Ru to Sn, after the Coulomb and odd-particle parts of the fit are removed. The dashed line is the fit. Crosses are predictions of a fit without these five nuclei. The open diamond is the prediction for $^{100}$Sn. Gray symbols, shifted sideways, are the values from the measured endpoints of Hinke2012 (2012) and \[Lubos2019\] (2019). (b) $B$(GT) of $^{100}$Sn as a function of its mass for $T_{1/2}=1.17$ s (curve). Horizontal error bars are the uncertainties of the masses, vertical ones follow from them. The band is the ab initio range of Gysbers2019. (c) Ratio of the single-particle strength to $B$(GT) for the even–even $N=50$ nuclei.

Data: [Gamow-Teller energies.csv](data/Gamow-Teller%20energies.csv), [tin-100.csv](data/tin-100.csv), [hindrance at N=50.csv](data/hindrance%20at%20N%3D50.csv) · [PDF](figures/Fig%2010.pdf) · function `f10()`

## Fig. 11: Decay energies in AME2026: used and rejected

![Figure 11](figures/Fig%2011.png)

Decay energies in AME2026. (a) Measured $\beta^+$ and electron-capture energies minus the energies from adopted masses, for nuclei with $|N-Z|\leq4$. The labels B, C, D and F are explained in the text. In the gray range the measured energies are systematically too low. Values replaced by the same group and values with uncertainties above 0.7 MeV are omitted. (b) Decay energies of Park2019 and \[Lubos2019\] (circles and diamonds) and the values adopted in AME2026 (squares), relative to the energies from measured masses (left) or from the masses predicted here (middle and right). The band is the weighted mean of the five nuclei on the left. (c) Energy of odd–odd nuclei above the mean of their even–even neighbors with the same $N-Z$. Circles are measured $T=1$ states at $N=Z$. Squares joined by lines are ground states at $N=Z+2$, averaged over $A\pm2$. The dashed curve is $152/A$ MeV. (d) Mass of $^{70}$Br. The dashed line is the largest mass allowed by the half-life, where the strength $B_{\rm eff}$ of Eq. (12) equals 2. Open symbols contain an estimated or predicted mass.

Data: [decay energies against masses.csv](data/decay%20energies%20against%20masses.csv), [decay energies not used by AME2026.csv](data/decay%20energies%20not%20used%20by%20AME2026.csv), [trend values against pairs.csv](data/trend%20values%20against%20pairs.csv), [what depends on 100Sn.csv](data/what%20depends%20on%20100Sn.csv) · [PDF](figures/Fig%2011.pdf) · function `f11()`

## Fig. 12: Gamow-Teller strength in the shell model

![Figure 12](figures/Fig%2012.png)

Gamow–Teller strength in the shell model. (a) Effective $B$(GT) of nuclei with $T_z=-1$. Circles: from mass and half-life, as in Fig. 8(b). Open symbols: calculated with KB3G (squares), JUN45 (diamonds) and GXPF1A (triangles), with the quenching factor $q=0.744$. Red bars and boxes: mean of the calculations and its total uncertainty (Appendix A). (b) Calculated strength functions of $^{100}$Sn and $^{98}$Cd without quenching, drawn with a width of 0.3 MeV. The energy is counted from the $1^+$ state with the largest strength. (c) The curve gives the $B$(GT) of $^{100}$Sn that belongs to each decay energy at the measured half-life. Vertical lines and bands: decay energies with $1\sigma$ uncertainty from Hinke2012 (2012, solid) and \[Lubos2019\] (2019, dashed) and from the mass of this work (dotted). Horizontal line and band: measured strength of $^{98}$Cd multiplied by the calculated ratio, with $1\sigma$ uncertainty. The square marks the decay energy that belongs to it.

Data: [theory with uncertainties.csv](shell%20model/results/theory%20with%20uncertainties.csv), [Tz=-1 effective strength.csv](shell%20model/results/Tz%3D-1%20effective%20strength.csv), [ratio of tin-100 to cadmium-98.csv](shell%20model/results/ratio%20of%20tin-100%20to%20cadmium-98.csv), [strength functions.csv](shell%20model/results/strength%20functions.csv), [tin-100.csv](data/tin-100.csv) · [PDF](figures/Fig%2012.pdf) · [program](shell%20model/code/3%20analyze%20and%20draw.py)

## Fig. S1: The same nuclei seen with and without the cusp

![Figure S1](figures/Fig%20S1.png)

The same nuclei seen by two filters. Each wall is a chain of even–even nuclei with constant $N-Z$. (a) The double difference $\delta V_{pn}$ is almost twice as large at $N=Z$ (red) as at $N-Z=2$. This step is the Wigner cusp. (b) In the $\alpha$ gap the chain with $N=Z$ joins the others without a step, and only the closures at $Z$ or $N=28$ and 50 stand out. For $^{80}$Zr to $^{100}$Sn, (a) uses one mirror-derived mass per nucleus at $N=Z$.

Data: [proton-neutron double difference.csv](data/proton-neutron%20double%20difference.csv), [alpha gap map.csv](data/alpha%20gap%20map.csv) · [PDF](figures/Fig%20S1.pdf) · function `s1()`

## Fig. S2: Coulomb slope and nuclei with N < Z

![Figure S2](figures/Fig%20S2.png)

\(a\) Coulomb slope $b(A)$ of measured mirror pairs minus the smooth fit. The band is the scatter of the data. Vertical dashed lines mark $A=40$ and 56, where the slope jumps because the last proton enters a new shell. (b) AME2026 mass excess of nuclei with $N<Z$ minus the value obtained from the mirror nucleus. The error bars combine both uncertainties. Measured nuclei (filled) scatter around zero. Most extrapolated nuclei (open) between $A=78$ and 92 lie below zero and are thus more bound in AME2026 than isospin symmetry suggests.

Data: [mirror slopes.csv](data/mirror%20slopes.csv), [proton-rich masses from mirror nuclei.csv](data/proton-rich%20masses%20from%20mirror%20nuclei.csv) · [PDF](figures/Fig%20S2.pdf) · function `s2()`

## Fig. S3: Proton capture and alpha separation energy

![Figure S3](figures/Fig%20S3.png)

\(a\) Separation energies that control proton capture at the $N=Z$ waiting points: $S_p$ of the nucleus with one more proton (circles) and $S_{2p}$ of the nucleus with two more protons (diamonds). Open symbols contain a mirror-derived mass. Below the horizontal line the captured protons are unbound. (b) $\alpha$ separation energy of the $N=Z$ nuclei. A small value, as at $^{72}$Kr and $^{84}$Mo, favors $(p,\alpha)$ and $(\gamma,\alpha)$ reactions. Uncertainties not visible are smaller than the symbols.

Data: [capture energies.csv](data/capture%20energies.csv) · [PDF](figures/Fig%20S3.pdf) · function `s3()`

## Fig. S4: Alpha gap: models minus AME2026, 3D

![Figure S4](figures/Fig%20S4.png)

Deviation of the $\alpha$ gap in six mass models from AME2026, in MeV, for chains with $N-Z=0$ (red) to 8 (violet). Gray lines mark zero. Values beyond $\pm3$ MeV are drawn at the limit. The rms value of each panel refers to all nuclei shown.

Data: [alpha gap map.csv](data/alpha%20gap%20map.csv) · [PDF](figures/Fig%20S4.pdf) · function `s4()`

## Fig. S5: Odd-odd staggering in 3D; alpha gap in the models

![Figure S5](figures/Fig%20S5.png)

\(a\) Energy $P$ of odd–odd ground states above their even–even neighbors, Eq. (7), for $N-Z=0$ (front) to 6 (back). At $N=Z$ the bars fall below those of the neighboring chain from $A=62$ on, because the proton and the neutron form a $T=1$ pair. (b) $\alpha$ gap at $N=Z$ in AME2026 and in six mass models. Vertical dashed lines mark $A=28$, 40, 56 and 100.

Data: [pair staggering at constant N-Z.csv](data/pair%20staggering%20at%20constant%20N-Z.csv), [gaps along N=Z.csv](data/gaps%20along%20N%3DZ.csv) · [PDF](figures/Fig%20S5.pdf) · function `s5()`

## Fig. S6: Fermi strengths, lower limit of B(GT), N = 50 gap

![Figure S6](figures/Fig%20S6.png)

\(a\) Fermi strength of the analog transitions of $^{62}$Ge and $^{70}$Kr: published values (squares) \[Orrigo2021,Vitez2022\] and values with AME2026 masses (circles). The dashed line is the expected value 2. Open symbols contain an extrapolated mass. (b) Smallest Gamow–Teller strength of even–even $N=Z$ nuclei that is compatible with mass and half-life. It would be the total strength if all of it lay at the daughter ground state. (c) Gap $\ME(Z,50)-2\,\ME(Z,52)+\ME(Z,54)$. The dashed line is a fit to $Z=42$–48. The two symbols at Sn differ only in the mass of $^{100}$Sn.

Data: [strengths of 62Ge and 70Kr.csv](data/strengths%20of%2062Ge%20and%2070Kr.csv), [smallest Gamow-Teller strength.csv](data/smallest%20Gamow-Teller%20strength.csv), [gap above N=50.csv](data/gap%20above%20N%3D50.csv) · [PDF](figures/Fig%20S6.pdf) · function `s6()`

## Fig. S7: Shape of the Wigner cusp; 14 mass models

![Figure S7](figures/Fig%20S7.png)

\(a\) Double difference $\delta V_{pn}$ of even–even nuclei multiplied by $A$, as a function of $N-Z$. Each point is the mean of the nuclei with $Z=30$–46. Filled circles are AME2026 values. The values for $N<Z$ (open circles) are the mirror images of those for $N>Z$, because the proton-rich masses are not measured. Open symbols are mass models. (b) Fourteen mass models, ordered by the rms deviation from all measured masses with $Z,N\geq8$. The columns are the rms deviation (MeV), the mean deviation at $N=Z$ (model minus experiment, MeV), the rms deviation of $\delta_\alpha$ at $N=Z$ (MeV), the Wigner coefficient $A\,W$ (MeV, mean for $A=60$–96, data 46), the total strength of the cusp relative to AME2026 (1 means complete), and the mass excess of $^{100}$Sn (MeV, this work $-56.6$). Darker cells lie farther from the data. Asterisks mark the six models drawn in the figures.

Data: [shape of the cusp.csv](data/shape%20of%20the%20cusp.csv), [all mass models.csv](data/all%20mass%20models.csv) · [PDF](figures/Fig%20S7.pdf) · function `s7()`

## Fig. S8: Calculated strength functions, T_z = -1

![Figure S8](figures/Fig%20S8.png)

Calculated Gamow–Teller strength functions of the nuclei with $T_z=-1$, multiplied by $q^2=0.744^2$. Blue: KB3G. Orange: JUN45. Each line is one Lanczos state. Only the lowest states are converged; the higher ones represent the distribution. The dashed line at zero is the analog state. The gray range lies above the decay energy to the analog state and cannot be reached by $\beta$ decay.

Data: [strength functions.csv](shell%20model/results/strength%20functions.csv) · [PDF](figures/Fig%20S8.pdf) · [program](shell%20model/code/3%20analyze%20and%20draw.py)

## Fig. S9: Shell model: uncertainties

![Figure S9](figures/Fig%20S9.png)

Uncertainty of the shell-model calculations. (a)–(d) Effective $B$(GT) for different truncations with KB3G (squares), GXPF1A (triangles) and JUN45 (diamond). Their error bars contain the quenching factor and the $1\sigma$ uncertainty of the decay energy. Red: mean and total uncertainty. Black line and gray band: value from mass and half-life with $1\sigma$ uncertainty, which includes the decay energy. In (d) six particles correspond to a closed $f_{7/2}$ shell and seven to at most one hole. (e) Calculated ratio of the strengths of $^{100}$Sn and $^{98}$Cd for four strengths of the surface delta interaction, for the total strength (diamonds) and for the main group within 1.5 MeV (circles). Red line and band: mean and uncertainty used in the text. Dashed line: filled shells.

Data: [theory with uncertainties.csv](shell%20model/results/theory%20with%20uncertainties.csv), [Tz=-1 effective strength.csv](shell%20model/results/Tz%3D-1%20effective%20strength.csv), [N=50 strengths.csv](shell%20model/results/N%3D50%20strengths.csv) · [PDF](figures/Fig%20S9.pdf) · [program](shell%20model/code/3%20analyze%20and%20draw.py)
