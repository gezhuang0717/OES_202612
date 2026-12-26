# OES · 25 December pre-edit text and 26 December review

Every changed line in the clean assembled manuscripts. The full line is shown, including unchanged context. Line numbers refer to the unmarked sources.

[Before](../sources/OES_preedit_25Dec_EN.tex) · [Proposed](../sources/OES_review_26Dec_EN.tex) · [CSV](changes.csv) · [HTML](OES_changes_EN.html)

## O01 · Abstract · 摘要 · Estimated shares and a restricted null hypothesis

The paired depths test a valley. The lag test addresses independent equal-variance odd energies as the only contribution. Neither test identifies a microscopic cause.

[Before L31](../sources/OES_preedit_25Dec_EN.tex#L31) → [Proposed L31](../sources/OES_review_26Dec_EN.tex#L31)

~~~diff
-Along isotopic chains, odd-even staggering (OES) in binding energies decreases on average as $N$ approaches 50, 82, and 126 from below. Its evolution is quantified by the two-neutron increment $\Roes_n=\Dthree_n(N)-\Dthree_n(N-2)=(-1)^N R_n$, where $R_n$ is the two-neutron separation-energy residual. Using non-extrapolated AME2026 masses, the same chains are compared in mirrored intervals across each shell closure. The mean increment increases by 140, 128, and 164~keV, respectively, with simultaneous 95\% confidence intervals of $[55,226]$, $[69,187]$, and $[54,273]$~keV. This change measures how far the staggering next to a closure falls below its value farther away, and most of it arises below the closure. Away from shell closures and for $N-Z\geq4$, the standard deviation at odd $N$ is 1.40 times that at even $N$ (1480 pairs, 95\% interval 1.23--1.60; 1.32 for all 1525 pairs). Increments two neutrons apart are nearly uncorrelated, which excludes independent fluctuations of the odd-neutron energy. In 1002 of 1006 odd-$Z$ cases, neutron OES lies below the mean of the neighboring even-$Z$ chains. This suppression weakens beyond $^{208}$Pb. Evidence for recovery beyond $^{132}$Sn depends on mass correlations. For the 425 of 2151 increments with complete covariance data, the median ratio of full to diagonal standard uncertainties is 0.992. Of four global mass models, WS4 scores highest for all ten filters but underestimates the recovery in Sb and Bi. Five- and nine-term liquid-drop models give rms errors of $3.178\pm0.162$ and $2.446\pm0.125$~MeV on the 2592 AME2026 calibration masses. With AME2020 parameters held fixed, the errors on 146 additional nuclei are $4.620\pm0.693$ and $2.918\pm0.254$~MeV, respectively. Despite the lower mass rms error, the change in rms error for 2136 neutron OES increments between the two AME2026 fits is statistically unresolved ($-5.3$~keV, paired 95\% interval $[-34.7,24.4]$~keV), and neither fit improves on the mean increment.
+Along isotopic chains, odd-even staggering (OES) in binding energies decreases on average as $N$ approaches 50, 82, and 126 from below. Its evolution is quantified by the two-neutron increment $\Roes_n=\Dthree_n(N)-\Dthree_n(N-2)=(-1)^N R_n$, where $R_n$ is the two-neutron separation-energy residual. Using non-extrapolated AME2026 masses, the same chains are compared in mirrored intervals across each shell closure. The mean increment increases by 140, 128, and 164~keV, respectively, with simultaneous 95\% confidence intervals of $[55,226]$, $[69,187]$, and $[54,273]$~keV. This change measures how far the staggering next to a closure falls below its value farther away, with a larger estimated contribution below each closure. Away from shell closures and for $N-Z\geq4$, the standard deviation at odd $N$ is 1.40 times that at even $N$ (1480 pairs, 95\% interval 1.23--1.60; 1.32 for all 1525 pairs). The weak anticorrelation of successive odd-$N$ increments disfavors an explanation based solely on independent odd-neutron energies of equal variance. In 1002 of 1006 odd-$Z$ cases, neutron OES lies below the mean of the neighboring even-$Z$ chains. This suppression weakens beyond $^{208}$Pb. Evidence for recovery beyond $^{132}$Sn depends on mass correlations. For the 425 of 2151 increments with complete covariance data, the median ratio of full to diagonal standard uncertainties is 0.992. Of four global mass models, WS4 scores highest for all ten filters but underestimates the recovery in Sb and Bi. Five- and nine-term liquid-drop models give rms errors of $3.178\pm0.162$ and $2.446\pm0.125$~MeV on the 2592 AME2026 calibration masses. With AME2020 parameters held fixed, the errors on 146 additional nuclei are $4.620\pm0.693$ and $2.918\pm0.254$~MeV, respectively. Despite the lower mass rms error, the change in rms error for 2136 neutron OES increments between the two AME2026 fits is statistically unresolved ($-5.3$~keV, paired 95\% interval $[-34.7,24.4]$~keV), and neither fit improves on the mean increment.
~~~

## O02 · VI · How much comes from below

58%, 72% and 84% are sample shares. The paired statistic for the side difference is F−R, while F+R measures depth.

[Before L700](../sources/OES_preedit_25Dec_EN.tex#L700) → [Proposed L700](../sources/OES_review_26Dec_EN.tex#L700)

~~~diff
-\paragraph{Shape of the valley.} Table~\ref{tab:levels} separates the two sides. The fall from the outer to the inner positions below the closure supplies 58\%, 72\% and 84\% of the change at $N=50$, 82 and 126, respectively, and the rise above it the remainder. The crossing itself behaves differently at the three closures. Between the inner positions the mean $\Dthree_n$ drops by 498~keV at $N=50$ and by 89~keV at $N=82$, whereas it increases by 175~keV at $N=126$. The lower of the two inner pairs therefore lies above $N=50$ and $N=82$ but below $N=126$ (Fig.~\ref{fig:closures}a).
+\paragraph{Shape of the valley.} Table~\ref{tab:levels} separates the two sides. In the sample means, the fall from the outer to the inner positions below the closure supplies 58\%, 72\% and 84\% of the change at $N=50$, 82 and 126, respectively, and the rise above it the remainder. These fractions are point estimates. Establishing an asymmetry requires a separate paired test of the fall minus the rise. The crossing itself behaves differently at the three closures. Between the inner positions the mean $\Dthree_n$ drops by 498~keV at $N=50$ and by 89~keV at $N=82$, whereas it increases by 175~keV at $N=126$. The lower of the two inner pairs therefore lies above $N=50$ and $N=82$ but below $N=126$ (Fig.~\ref{fig:closures}a).
~~~

## O03 · VI · Recovery above a shell

A positive total also occurs for a large fall and a small negative rise. Among the three neutron closures the simultaneous intervals resolve the side difference only at 126.

[Before L818](../sources/OES_preedit_25Dec_EN.tex#L818) → [Proposed L818](../sources/OES_review_26Dec_EN.tex#L818)

~~~diff
-\paragraph{Summary.} The valley exists in every chain that can be compared across $N=50$, 82 or 126. Close to the closure the staggering is on average 12\%, 13\% and 21\% smaller than five or six neutrons away. Most of this decrease builds up while the last neutrons fill the shell, as expected when fewer and fewer levels remain open. Above the closure the staggering recovers only in part within six neutrons. The valley is what weaker pairing would produce, but $\Dthree$ also contains a contribution of the level spacing, so masses alone do not prove this cause (Sec.~\ref{sec:discussion}).
+\paragraph{Summary.} The valley exists in every chain that can be compared across $N=50$, 82 or 126. Close to the closure the staggering is on average 12\%, 13\% and 21\% smaller than five or six neutrons away. The point estimates favor a larger contribution from below. A positive valley depth alone does not establish a rise above the closure. The valley is what weaker pairing would produce, but $\Dthree$ also contains a contribution of the level spacing, so masses alone do not prove this cause (Sec.~\ref{sec:discussion}).
~~~

## O04 · VII · Paired-state assumption

The statement is an idealized ground-state description. A parity label alone does not determine the many-body state.

[Before L821](../sources/OES_preedit_25Dec_EN.tex#L821) → [Proposed L821](../sources/OES_review_26Dec_EN.tex#L821)

~~~diff
-This section asks where the mass surface is irregular, at even or at odd neutron number. In a nucleus with even $N$ all neutrons are paired, and each pair is spread over several levels. The energy depends on an average over these levels and changes smoothly from one isotope to the next. In a nucleus with odd $N$ one neutron occupies a single level. Its energy depends on which level this is and on how the level moves with the shape of the nucleus. One therefore expects the irregularities mainly at odd $N$. The filter itself introduces no such difference, because $\Roes$ has the same weights at both parities apart from the overall sign.
+This section asks where the mass surface is irregular, at even or at odd neutron number. In a simple paired ground state with even $N$, neutron pairs can occupy superpositions of several levels. The energy depends on an average over these levels and changes smoothly from one isotope to the next. In a nucleus with odd $N$ one neutron occupies a single level. Its energy depends on which level this is and on how the level moves with the shape of the nucleus. One therefore expects the irregularities mainly at odd $N$. The filter itself introduces no such difference, because $\Roes$ has the same weights at both parities apart from the overall sign.
~~~

## O05 · VII A · How the sample was selected

The stated selection reproduces all 1,525 archived pairs, including 62 restricted windows that touch a closure. The plotted midpoint differs from the center of the input masses by one neutron.

[Before L838](../sources/OES_preedit_25Dec_EN.tex#L838) → [Proposed L838](../sources/OES_review_26Dec_EN.tex#L838)

~~~diff
-\paragraph{Sample.} The six masses of an adjacent pair span $N-3$ to $N+2$, where $N$ is the lower neutron number. With $N-Z\geq4$ every input nucleus has more neutrons than protons, so that no pair contains the Wigner cusp at $N=Z$. This condition keeps 1480{} of the 1525{} pairs away from shell closures. It matters because 14 of the 20 pairs with the largest increments lie at $N-Z<4$, led by $^{68}$As (1283~keV at $N=35$). The restricted sample is used below. Table~\ref{tab:parityall} gives the same quantities for all pairs.
+\paragraph{Sample.} The six masses of an adjacent pair span $N-3$ to $N+2$, where $N$ is the lower neutron number. The archived sample is reproduced by requiring non-extrapolated inputs covered by all four models, $Z+N\geq40$, and $|N+1/2-M|>3$ for $M=8,20,28,50,82,126$. This cut uses the plotted midpoint. Some windows therefore still include a mass at a closure. With $N-Z\geq4$ every input nucleus has more neutrons than protons, so that no pair contains the Wigner cusp at $N=Z$. This condition keeps 1480{} of the 1525{} pairs away from shell closures. It matters because 14 of the 20 pairs with the largest increments lie at $N-Z<4$, led by $^{68}$As (1283~keV at $N=35$). The restricted sample is used below. Table~\ref{tab:parityall} gives the same quantities for all pairs.
~~~

## O06 · VII B · Meaning of the lag test

Adjacent differences share one term with opposite sign, giving −1/2 under this specific model. The observed −0.12 on 711 pairs is sensitive to curvature and other noise as well.

[Before L885](../sources/OES_preedit_25Dec_EN.tex#L885) → [Proposed L885](../sources/OES_review_26Dec_EN.tex#L885)

~~~diff
-\paragraph{Independent fluctuations are excluded.} Equation~\eqref{eq:gammas} converts the contrast into an amplitude $s_q$ only if the correlation of neighboring odd nuclei is known. This assumption can be tested. If the values $q_n$ of successive odd nuclei were independent and dominated the odd-$N$ increments, consecutive steps $q_n(N)-q_n(N-2)$ would share one value with opposite sign and have a correlation of $-\tfrac12$. The observed correlation of $\Roes$ two neutrons apart is $-0.12$ [$-$0.22, $-$0.01] at odd $N$ (711 pairs of values) and $-0.05$ [$-$0.18, 0.09] at even $N$ (644), as shown in Fig.~\ref{fig:parity}c. The odd-$N$ value excludes $-\tfrac12$. Successive increments are nearly uncorrelated, which is closer to a random walk of $q_n$ along the chain than to independent scatter about a smooth line. This points to odd-neutron energies that change coherently over several isotopes. The curvature of $S_Z$ in Eq.~\eqref{eq:qdecomp} also contributes, so the test constrains the sum of both terms. WS4 and FRDM-2012 give $-0.39$ and $-0.42$ at odd $N$, closer to independent scatter. HFB-27 gives $-0.30$ and BSkG4 $-0.08$.
+\paragraph{Lag correlation of the increments.} Equation~\eqref{eq:gammas} converts the contrast into an amplitude $s_q$ only if the correlation of neighboring odd nuclei is known. Consider the limiting case in which independent values of $q_n$ with a common variance account for the entire odd-$N$ increment. Then consecutive steps $q_n(N)-q_n(N-2)$ would share one value with opposite sign and have a correlation of $-\tfrac12$. The observed correlation of $\Roes$ two neutrons apart is $-0.12$ [$-$0.22, $-$0.01] at odd $N$ (711 pairs of values) and $-0.05$ [$-$0.18, 0.09] at even $N$ (644), as shown in Fig.~\ref{fig:parity}c. The odd-$N$ value excludes $-\tfrac12$. The weak anticorrelation constrains the increments. It cannot establish a random walk or determine the correlations of $q_n$ alone. The curvature of $S_Z$ in Eq.~\eqref{eq:qdecomp} also contributes, so the test constrains the sum of both terms. WS4 and FRDM-2012 give $-0.39$ and $-0.42$ at odd $N$, closer to independent scatter. HFB-27 gives $-0.30$ and BSkG4 $-0.08$.
~~~

## O07 · VII · Fig. 8 · Caption for the reference line

State both assumptions behind −1/2 so the reader can interpret the line without relying on the text.

[Before L902](../sources/OES_preedit_25Dec_EN.tex#L902) → [Proposed L902](../sources/OES_review_26Dec_EN.tex#L902)

~~~diff
-\caption{Parity-resolved OES increments away from shell closures. (a) Standard deviations at even ($\sigma_E$) and odd ($\sigma_O$) $N$ in keV for adjacent pairs with $N-Z\geq4$ (filled). Lines lead to the values for all pairs (open). Dashed curves have constant $Q_{\rm OES}$ in keV and the solid line marks equality. (b) Signed contrast $Q_{\rm OES}$ of Eq.~\eqref{eq:DQ} with 95\% intervals. Negative values mean $\sigma_O<\sigma_E$. The band repeats the AME2026 interval. (c) Correlation of $\Roes$ between nuclei two neutrons apart in the same chain at even (open) and odd (filled) $N$. The dashed line marks $-\tfrac12$, expected at odd $N$ for independent odd-neutron energies. (d) $\sigma_O/\sigma_E$ for pairs whose largest standard uncertainty among the six input masses is at or below the indicated limit (keV), with $N-Z\geq4$ (filled) and for all pairs (open). Numbers count the pairs with $N-Z\geq4$. Panels (b) and (c) use $N-Z\geq4$. All intervals are 95\% chain-bootstrap intervals. Masses from AME2026~\cite{AME2026b}. Model predictions from Refs.~\cite{WS4,HFB27,FRDM2012,BSkG4}. Bootstrap intervals need not be symmetric. Solid horizontal lines mark zero in (b) and (c) and equal spreads, $\sigma_O/\sigma_E=1$, in (d).}
+\caption{Parity-resolved OES increments away from shell closures. (a) Standard deviations at even ($\sigma_E$) and odd ($\sigma_O$) $N$ in keV for adjacent pairs with $N-Z\geq4$ (filled). Lines lead to the values for all pairs (open). Dashed curves have constant $Q_{\rm OES}$ in keV and the solid line marks equality. (b) Signed contrast $Q_{\rm OES}$ of Eq.~\eqref{eq:DQ} with 95\% intervals. Negative values mean $\sigma_O<\sigma_E$. The band repeats the AME2026 interval. (c) Correlation of $\Roes$ between nuclei two neutrons apart in the same chain at even (open) and odd (filled) $N$. The dashed line marks $-\tfrac12$, expected if independent odd-neutron energies of equal variance alone generate the odd-$N$ increments. (d) $\sigma_O/\sigma_E$ for pairs whose largest standard uncertainty among the six input masses is at or below the indicated limit (keV), with $N-Z\geq4$ (filled) and for all pairs (open). Numbers count the pairs with $N-Z\geq4$. Panels (b) and (c) use $N-Z\geq4$. All intervals are 95\% chain-bootstrap intervals. Masses from AME2026~\cite{AME2026b}. Model predictions from Refs.~\cite{WS4,HFB27,FRDM2012,BSkG4}. Bootstrap intervals need not be symmetric. Solid horizontal lines mark zero in (b) and (c) and equal spreads, $\sigma_O/\sigma_E=1$, in (d).}
~~~

## O08 · VII · Orbital changes and spin

The comparison lacks the power to rule out a spin effect. A change of blocked orbital is one candidate mechanism.

[Before L926](../sources/OES_preedit_25Dec_EN.tex#L926) → [Proposed L926](../sources/OES_review_26Dec_EN.tex#L926)

~~~diff
-\paragraph{Summary.} The staggering changes more irregularly at odd $N$ than at even $N$, by a factor of 1.40 in standard deviation. The irregularity is not random from one isotope to the next. It drifts over several isotopes, as would happen if the level of the odd neutron and its surroundings changed gradually. A change of the ground-state spin does not produce a measurably larger step. A mass model that describes only the average strength of pairing will miss this part of the mass surface.
+\paragraph{Summary.} The staggering changes more irregularly at odd $N$ than at even $N$, by a factor of 1.40 in standard deviation. The lag correlation is compatible with several mechanisms, including gradual changes of the blocked orbital. The spin comparison does not resolve a difference in spread. A mass model that describes only the average strength of pairing will miss this part of the mass surface.
~~~

## O09 · XI · Meaning of AME provenance and supplement links

A non-extrapolated evaluated mass may depend on several linked observations. Point readers to S33 for the four-model range and S34 for LD9 contrasts.

[Before L1232](../sources/OES_preedit_25Dec_EN.tex#L1232) → [Proposed L1232](../sources/OES_review_26Dec_EN.tex#L1232)

~~~diff
-New masses change the picture in two ways. They replace extrapolated values, which can move a filter by hundreds of keV, and they reduce uncertainties, which decides whether a small structure is real. This section follows three examples of this process: recent campaigns in Pt, Au and Ba, the region around $N=90$, and all filter values that became purely experimental between AME2020 and AME2026.
+New masses change the picture in two ways. They replace extrapolated values, which can move a filter by hundreds of keV, and they reduce uncertainties, which decides whether a small structure is real. This section follows three examples of this process: recent campaigns in Pt, Au and Ba, the region around $N=90$, and filter values with newly complete non-extrapolated inputs in AME2026. Figures~\ref{fig:S33} and~\ref{fig:S34} map, respectively, model spreads for observables missing one mass and proton--neutron contrasts relative to LD9.
~~~

## O10 · XII H2 · Discussion of the null model

Match the lag-test claim in VII. The stronger H2 heading still deserves a separate edit.

[Before L1393](../sources/OES_preedit_25Dec_EN.tex#L1393) → [Proposed L1393](../sources/OES_review_26Dec_EN.tex#L1393)

~~~diff
-the reference surface that remain correlated over several isotopes.} The observed correlation between nuclei two neutrons apart excludes independent fluctuations (Sec.~\ref{sec:KA}). The larger contrast in the self-consistent models may reflect the treatment of blocking. Smooth pairing terms alone may miss these variations. Test: the contrast from mass tables with different blocking treatments (equal filling, exact
+the reference surface that remain correlated over several isotopes.} The lag correlation disfavors the equal-variance independent-energy model alone (Sec.~\ref{sec:KA}). The larger contrast in the self-consistent models may reflect the treatment of blocking. Smooth pairing terms alone may miss these variations. Test: the contrast from mass tables with different blocking treatments (equal filling, exact
~~~

## O11 · XIII · Conclusion on the lag

Carry the same assumptions into the conclusion as into the abstract and VII.

[Before L1415](../sources/OES_preedit_25Dec_EN.tex#L1415) → [Proposed L1415](../sources/OES_review_26Dec_EN.tex#L1415)

~~~diff
-[1.23, 1.60]. The ratio stays between 1.40 and 1.55 after noise subtraction and across uncertainty cuts and is present for both parities of $Z$. All pairs, including those that touch the cusp at $N=Z$, give 1.32 [1.08, 1.60]. The larger odd-$N$ variance implies a negative covariance between $K$ and $\Ab$. Increments two neutrons apart are nearly uncorrelated, which excludes independent fluctuations of the odd-neutron energy. The self-consistent models give a larger contrast, WS4 gives the opposite sign, and the FRDM-2012 interval includes zero.
+[1.23, 1.60]. The ratio stays between 1.40 and 1.55 after noise subtraction and across uncertainty cuts and is present for both parities of $Z$. All pairs, including those that touch the cusp at $N=Z$, give 1.32 [1.08, 1.60]. The larger odd-$N$ variance implies a negative covariance between $K$ and $\Ab$. The weak anticorrelation of successive odd-$N$ increments disfavors an explanation based solely on independent odd-neutron energies of equal variance. The self-consistent models give a larger contrast, WS4 gives the opposite sign, and the FRDM-2012 interval includes zero.
~~~

## O12 · S4 · How to prioritize a mass measurement

For the ²⁰⁶Pt measurement completing the ²⁰⁴Pt gap the range is 2,182.3 keV but the closest pair is only 46.0 keV apart. Other input errors also contribute.

[Before L1948](../sources/OES_preedit_25Dec_EN.tex#L1948) → [Proposed L1948](../sources/OES_review_26Dec_EN.tex#L1948)

~~~diff
-Figure~\ref{fig:S33} shows which single new mass would separate the models most. It contains the nuclei listed in AME2026 without a measured mass that complete at least one value of $\delta_{2n}$ or $\delta_{2p}$ ($563$ nuclei) or of $\delta V_{pn}$ ($348$ nuclei). The color gives the largest difference between the four predictions. For $Z\ge28$ many of the largest values lie near $N=Z$. The mass of $^{82}$Mo would fix $\delta_{2n}$ at $^{84}$Mo, where the predictions differ by $2431$~keV, and $^{78}$Zr that at $^{80}$Zr with $2350$~keV. Part of this spread may come from the different treatment of the Wigner energy. On the neutron-rich side $^{206}$Pt and $^{207}$Au would complete the $N=126$ gap at $^{204}$Pt and $^{205}$Au, where the predictions differ by $2182$ and $2195$~keV. For $\delta V_{pn}$ the mass of $^{135}$In tests the value at $^{137}$Sb beyond $^{132}$Sn, with a spread of $352$~keV. The map does not consider production rates or half-lives.
+Figure~\ref{fig:S33} ranks missing masses by the range of four filter predictions. It contains the nuclei listed in AME2026 without a measured mass that complete at least one value of $\delta_{2n}$ or $\delta_{2p}$ ($563$ nuclei) or of $\delta V_{pn}$ ($348$ nuclei). The color gives the largest difference between the four predictions. For $Z\ge28$ many of the largest values lie near $N=Z$. The mass of $^{82}$Mo would fix $\delta_{2n}$ at $^{84}$Mo, where the predictions differ by $2431$~keV, and $^{78}$Zr that at $^{80}$Zr with $2350$~keV. Part of this spread may come from the different treatment of the Wigner energy. On the neutron-rich side $^{206}$Pt and $^{207}$Au would complete the $N=126$ gap at $^{204}$Pt and $^{205}$Au, where the predictions differ by $2182$ and $2195$~keV. For $\delta V_{pn}$ the mass of $^{135}$In tests the value at $^{137}$Sb beyond $^{132}$Sn, with a spread of $352$~keV. A large range may coexist with a nearly degenerate pair of predictions. A discrimination test also needs the uncertainties of the other masses, the attainable precision and the model discrepancies. The map does not consider production rates or half-lives.
~~~

## O13 · S4 · Fig. S33 · Specify the plotted range

A colored cell represents max minus min. The ranking is useful without implying that one experiment can select a unique model.

[Before L2081](../sources/OES_preedit_25Dec_EN.tex#L2081) → [Proposed L2081](../sources/OES_review_26Dec_EN.tex#L2081)

~~~diff
-\caption{Unmeasured masses that would best separate the models. Each colored cell is a nucleus without a measured mass whose measurement alone would complete (a) a shell gap $\delta_{2n}$ or $\delta_{2p}$ or (b) a value of $\delta V_{pn}$. The color gives the largest difference between the predictions of WS4~\cite{WS4}, HFB-27~\cite{HFB27}, FRDM-2012~\cite{FRDM2012} and BSkG4~\cite{BSkG4} for that quantity, on a logarithmic scale. Names mark the 14 largest values at $Z\ge28$. Numbered dashed lines outside the chart mark closed shells. Measured masses from Ref.~\cite{AME2026b}.}
+\caption{Range of model predictions for filters with one missing mass. Each colored cell is a nucleus without a measured mass whose measurement alone would complete (a) a shell gap $\delta_{2n}$ or $\delta_{2p}$ or (b) a value of $\delta V_{pn}$. The color gives the largest difference between the predictions of WS4~\cite{WS4}, HFB-27~\cite{HFB27}, FRDM-2012~\cite{FRDM2012} and BSkG4~\cite{BSkG4} for that quantity, on a logarithmic scale. Names mark the 14 largest values at $Z\ge28$. Numbered dashed lines outside the chart mark closed shells. Measured masses from Ref.~\cite{AME2026b}.}
~~~

## O14 · S5 · Fig. 8 · Reading the lag diagnostic

Curvature in the reference surface can also move the correlation away from −1/2.

[Before L2130](../sources/OES_preedit_25Dec_EN.tex#L2130) → [Proposed L2130](../sources/OES_review_26Dec_EN.tex#L2130)

~~~diff
-\noindent\textbf{Fig.~\ref{fig:parity}.} In (a) the distance above the solid line shows how much more irregular the odd-$N$ nuclei are. AME2026, HFB-27 and BSkG4 lie above the line and WS4 below. In (c) a value of $-\tfrac12$ would mean that the energy of the odd neutron jumps at random from one odd nucleus to the next. The data lie close to zero, so this energy drifts slowly. Panel (d) shows that the result is not caused by poorly known masses, because it remains when only precise masses are used.\par\smallskip
+\noindent\textbf{Fig.~\ref{fig:parity}.} In (a) the distance above the solid line shows how much more irregular the odd-$N$ nuclei are. AME2026, HFB-27 and BSkG4 lie above the line and WS4 below. In (c) the data depart from $-\tfrac12$, the prediction for differences of independent odd-neutron energies of equal variance. Curvature of the reference surface can also shift the correlation. Panel (d) shows that the result is not caused by poorly known masses, because it remains when only precise masses are used.\par\smallskip
~~~

## O15 · S5 · Fig. S10 · Four masses span five indices

Subtracting the two three-point indicators cancels the shared mass at N−1. The cusp can contribute without isolating the pairing interaction.

[Before L2146](../sources/OES_preedit_25Dec_EN.tex#L2146) → [Proposed L2146](../sources/OES_review_26Dec_EN.tex#L2146)

~~~diff
-\noindent\textbf{Fig.~\ref{fig:S10}.} The large values next to the diagonal come from the cusp at $N=Z$ and not from pairing. The filter spans four neutron numbers and mixes nuclei on both sides of the cusp. The extreme case is $^{68}$As with $1283.2\pm19.8$~keV. The main analysis therefore uses $N-Z\geq4$ where the cusp matters.\par\smallskip
+\noindent\textbf{Fig.~\ref{fig:S10}.} The cusp at $N=Z$ can generate large values near the diagonal. The filter uses four masses over five neutron numbers and can mix nuclei on both sides of the cusp. The extreme case is $^{68}$As with $1283.2\pm19.8$~keV. The main analysis therefore uses $N-Z\geq4$ where the cusp matters.\par\smallskip
~~~

## O16 · S5 · Fig. S32 · Interpret pooled slopes

Odd positions reduce single-particle contamination. Pooling different A cannot identify a causal change at fixed A.

[Before L2168](../sources/OES_preedit_25Dec_EN.tex#L2168) → [Proposed L2168](../sources/OES_review_26Dec_EN.tex#L2168)

~~~diff
-\noindent\textbf{Fig.~\ref{fig:S32}.} These are the cleanest pairing maps that masses allow, because only odd positions are used. In the insets both gaps fall with growing neutron excess. A neutron-rich nucleus thus pairs less than a nucleus of the same mass near $N=Z$. The lower curve belongs to nuclei with an odd number of the other nucleon, where the proton--neutron attraction reduces the zigzag.\par\smallskip
+\noindent\textbf{Fig.~\ref{fig:S32}.} Odd positions reduce sensitivity to level spacing. The fitted staggering decreases with neutron excess in the selected sample. This pooled trend does not isolate a change in pairing at fixed mass number. The lower curve belongs to nuclei with an odd number of the other nucleon, where the proton--neutron attraction reduces the zigzag.\par\smallskip
~~~

## O17 · S5 · Fig. S33 · Remove a universal precision target

At 100 keV only 64/563 gap cells and 9/348 proton–neutron cells pass the illustrative closest-pair screen. This assumes independent known input errors and omits model uncertainty.

[Before L2169](../sources/OES_preedit_25Dec_EN.tex#L2169) → [Proposed L2169](../sources/OES_review_26Dec_EN.tex#L2169)

~~~diff
-\noindent\textbf{Fig.~\ref{fig:S33}.} A dark cell is a nucleus whose mass would decide between the models. The four predictions differ there by up to several MeV, while a measurement to 0.1~MeV would be enough to choose. Many dark cells lie near $N=Z$ and next to closed shells far from stability. The figure ranks the interest of a mass, not the difficulty of measuring it.\par\smallskip
+\noindent\textbf{Fig.~\ref{fig:S33}.} A dark cell marks a large spread in filter predictions. To assess a proposed measurement, also compare the nearest two predictions with the total uncertainty. Many dark cells lie near $N=Z$ and next to closed shells far from stability. The figure ranks the interest of a mass, not the difficulty of measuring it.\par\smallskip
~~~
