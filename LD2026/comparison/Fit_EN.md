# From evaluated masses to liquid-drop coefficients

# Calibration and data lineage

The OES paper uses AM26 for its final coefficients. AM20 sets the nine-term exponent. NU20 and NU26 repeat the fits separately on NUBASE ground states. The evaluations share mass information, so pooling them would count nuclei twice. The archived files have been rerun locally. Their identity with a later live release has not been checked.

AM20 = mass_1.mas20 · NU20 = 2020_nubase_4.mas20.txt

AM26 = mass_1.mas26 · NU26 = nubase_1.mas26

In basis.py, read selects state digit 0 for NUBASE. Exclude missing masses, any estimate marker (#) in mass or uncertainty, and nuclei with either N or Z below 8. The 2020 count falls from 3558 to 2550 to 2457. For 2026 it falls from 3723 to 2687 to 2592. Compare audit20.csv and audit26.csv by proton number Z and neutron number N. The maximum absolute AME–NUBASE mass-excess differences after cuts are 4.978 and 4.994 keV.

$$B_i=(Z\Delta_H+N\Delta_n-\Delta_i)/1000.$$

Each mass excess is in keV from the same file. The atomic binding proxy B in MeV retains electronic binding effects. For tin-132, AM26 gives 50 × 7288.971083 + 82 × 8071.31807 + 76546.541 keV, or 1102.843177 MeV. LD9 gives 1091.909 MeV. The residual is about −10.934 MeV near a double shell closure.

# What is fitted

$$A=N+Z,\quad I=(N-Z)/A,\quad q=[(-1)^N+(-1)^Z]/2.$$

$$\begin{aligned}B_5(p)&=a_v A-a_s A^{2/3}-a_c Z(Z-1)A^{-1/3}\\ &\quad-a_a AI^2+a_p q A^{-p},\\ B_9(p)&=B_5(p)+a_{ss} A^{2/3}I^2-a_W|I|\\ &\quad+a_d Z^2/A-a_k A^{1/3}.\end{aligned}$$

Every term is refitted jointly within its model. The first five represent bulk saturation, missing surface neighbors, Coulomb repulsion, neutron–proton imbalance and pairing. The extensions describe surface asymmetry, the cusp near equal N and Z, a finite charge distribution and curvature. The negative fitted curvature coefficient adds binding in this convention.

$$\hat a(p)=\arg\min_a\sum_i[(X(p)a)_i-B_i]^2.$$

Each row of X contains the signed factors multiplying the coefficients. At fixed p, solve uses unweighted least squares in one linear solve. For LD5 select Fixed with p = 0.5. The code label LD5 is a different trial with p = 0.44647148. For LD9 select Curvature. Its nine linear coefficients are conditional on an extra tuned exponent.

fit.py splits sorted AM20 proton numbers into ten contiguous blocks. For each of six bases it evaluates 21 exponents from 0 to 1 in steps of 0.05, then refines by bounded scalar minimization. Each fold fits nine blocks and predicts the tenth. Pool all held-out squared errors before taking the RMS. iterations.csv records 220 evaluations including the fixed check. The minimum gives p = 0.36495604 and 2.663 MeV. Frozen AM20 coefficients score 2.918 MeV on 146 additional nuclei. The overlap is 2446 nuclei and 11 leave the cuts.

# Historical comparison

R denotes G. Röpke, T denotes P. Teixeira-Dias, and G denotes G. Royer and C. Gautier [1–3]. R and T are teaching examples. G uses Eq. (7) with pairing from Eq. (5) and omits the shell correction solely for this test. Their reported 1.17 MeV includes shells on 1522 nuclei. The following RMS values are our calculations.

$$\begin{array}{lrrrrrr}&a_v&a_s&a_c&a_a&a_p&p\\\hline R&15.75&17.8&0.711&23.7&11.18&0.5\\ T&15.5&16.8&0.72&23.0&34.0&0.75\\ G&15.7827&17.9042&0.72404&23.7193&11.0&0.5\\ 5&15.4931&17.1006&0.70066&22.7064&12.0416&0.5\\ 9&16.3682&23.7303&0.7403&31.8756&6.372&0.36496\end{array}$$

Coefficients in MeV, p dimensionless. Rows 5 and 9 are AM26 fits. Compare the absolute pairing contribution P at A = 100 for even–even nuclei. Columns 20 and 26 give mass RMS in MeV on each AME sample. The final column gives the AM26 RMS in keV of half the second neutron difference of residuals at 1185 odd centers with both neighbors.

$$\begin{array}{lrrrr}&P&20&26&D_3\\\hline R&1.118&7.407&7.387&340.21\\ T&1.075&9.134&9.221&443.74\\ G&1.100&3.870&4.029&340.44\\ 5&1.204&3.078&3.178&354.92\\ 9&1.187&2.417&2.446&333.31\end{array}$$

The historical coefficients stay fixed. Rows 5 and 9 are refitted per edition and have an in-sample advantage. The local three-point error decreases less than the global error. This test does not measure the change between neighboring OES values.

# Coefficient stability and execution

$$\begin{array}{lrr}&5&9\\\hline v&15.4931\pm0.0621&16.3682\pm0.2494\\ s&17.1006\pm0.1947&23.7303\pm1.5761\\ c&0.7007\pm0.0042&0.7403\pm0.0103\\ a&22.7064\pm0.1814&31.8756\pm0.9335\\ p&12.0416\pm1.8170&6.3720\pm0.7525\\ ss&\cdots&57.0777\pm4.7954\\ W&\cdots&55.3993\pm7.8947\\ d&\cdots&1.4081\pm0.1621\\ k&\cdots&-9.5710\pm2.6183\end{array}$$

AM26 values and standard errors in MeV use 1000 resamples of whole isotope chains at fixed p. uncertainties.csv gives percentile intervals. The scaled LD9 condition number is 1331. Interpret correlated coefficients jointly. Filter uncertainties from AMDC are propagated separately.

In LD2026 use Python 3.12. Run the following in order.

~~~
python -m pip install -r requirements.txt
python fit.py
python profile_fit.py
python validate.py
python benchmark.py
~~~

profile_fit.py explores free exponents for each full sample, outside prediction scoring. validate.py checks 42 fits, 24 profiles and 21 prediction sets. benchmark.py checks eight solutions by pivoted QR and writes results/benchmark.csv. Compare results/coefficients.csv with V45/data/coefficients.csv before running compare.py and verify.py from V45. A mismatch calls for checking inputs, package versions and model labels before updating the paper.

# Sources

[1] [G. Röpke, Karpacz lectures II (2021), slide 5](https://events.ift.uni.wroc.pl/event/68/sessions/27/attachments/110/170/Roepke_II.pdf)

[2] [P. Teixeira-Dias, PH2510, Royal Holloway, p. 1](https://www.pp.rhul.ac.uk/~ptd/TEACHING/PH2510/nuclear-2-d.pdf)

[3] [G. Royer and C. Gautier, nucl-th/0608064, Eqs. (5), (7)](https://arxiv.org/pdf/nucl-th/0608064)

[4] [AMDC, AME and NUBASE. See input headers for edition citations](https://www-nds.iaea.org/amdc/)