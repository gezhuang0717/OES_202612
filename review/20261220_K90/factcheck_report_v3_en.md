---
title: "Fact-check report -- v3 of the same-parity curvature-filter paper"
subtitle: "AME2026 (primary), AME2020, AME2016; models WS4, HFB-27, FRDM-2012, BSkG4"
date: "2026-12-17"
---
# Figure 11 fact check

**Fact-check report v3 • Update of 20 December 2026**

**Decision.** Correct the interval in both captions before submission. The computed values, box centres and scale pass. The English caption on p. 28 and Chinese caption on p. 26 of the current paper both assign the change to the following gap pair. The same error occurs in the TeX files inside both submission ZIPs at e5b58e2.

## The regression test missing from v3

The earlier D2 test verifies an algebraic identity. A layout test can verify mark placement. Neither test checks whether the caption names the two operands correctly. For future releases require the stated endpoints to agree with the endpoints in the saved cell table.

$$x=N+1/2,\qquad K(x)=[\delta_{2n}(N)-\delta_{2n}(N-1)]/2.$$

**Correct wording.** Positive $K$ indicates an increase in the two-neutron gap from $N-1$ to $N$. The dashed line at $x=90$ separates the boxes centred at 89.5 and 90.5. The first box to its right compares the gaps at 89 and 90.

## Independent tests on the current edition

**Mass calculation • pass.** Requiring six non-extrapolated masses selects 130 of 143 positions. All 130 half-differences and their six-mass sums agree with K.csv within $10^{-6}$ keV. The largest absolute discrepancy between the gap calculation and the saved value is below $2\times10^{-11}$ keV.

**Uncertainties • pass within coverage.** Recomputed all 130 diagonal uncertainties, 44 complete covariance uncertainties, 13 even-gap differences and seven complete covariance uncertainties for those differences. All agree within $10^{-6}$ keV using the archived inputs. Missing covariance elements were left unknown.

**Vector artwork • pass.** In each language, checked 260 projected end faces, 130 coloured cells, 13 missing positions, 20 section markers and error bars, and three guides. The coordinate tolerance for projected faces and section points was 0.001 PDF point. The cell-centre tolerance was $10^{-5}$ axis unit. RGB component tolerance was $10^{-6}$. The attached figure matches the Chinese PDF byte for byte.

**Caption • fail.** Where the next box is available, a literal reading reverses the central sign in 41 of 117 cases. The largest discrepancy is 790.6 keV for Pm at 89.5. These comparisons overlap and carry no independent-trial interpretation.




# Visual and numerical controls

![Figure 11 with explicit cell centres](K90_centres.png)

**Candidate plate.** The ticks now identify box centres. Labels give rounded keV. Colour limits are $-520$ and $+520$ keV. All 130 central estimates fall inside the scale. Hatching denotes unavailable inputs. The plotted uncertainties in the Ba and Sm sections are diagonal standard uncertainties.

## Acceptance examples for a rebuilt submission

At $x=90.5$, Ba must show $-191.626\pm8.425$ keV and Sm $+280.270\pm1.505$ keV before rounding. At $x=91.5$ the corresponding values are $-80.0235$ and $+166.701$ keV. At $x=90$ there is no box centre. The guide must fall between the two adjacent columns.

The baseline check used the unmodified AME2026 table in LD2026/input, the K and gap tables and covariance blocks in OES3D/N90, and the English and Chinese submission archives in downloads/submission. Run audit.py, shift\_test.py and plot.py from this review directory. Keep the candidate figure and its matching caption together.

## Scope and outstanding evidence

The 17 December v3 record follows unchanged in scientific scope. Its 107 of 108 passes per evaluation and its figure checks refer to that version. This update tests Fig. 11 in the 19 December manuscript. The current citation register still lists 13 occurrences across ten references awaiting original passages. No new reference clearance or submission build is claimed here.


---


# Scope and how to read this report
Every number, figure and table of the paper was checked in three independent ways. **Way A** re-reads all mass and model tables with a separate parser (the model column is located from each file's own header) and recomputes every filter value from its textbook definition. **Way B** recomputes every derived result through a different code path. **Way C** compares with external facts (published model accuracies) and tests the robustness of each conclusion. An automatic layout audit then measures every text box and data mark of every rendered figure. Status: PASS = agrees within the stated tolerance; FAIL = disagrees; NOT ROBUST = the statement depends on an analysis choice (reported as such in the paper).
**Way D** re-derives the comparison with the established filters (Δ⁽³⁾, Δ⁽⁴⁾, Δ⁽⁵⁾, δ2n, δV_pn): textbook formulas written out independently, explained variances recomputed with the independent model reader, the identities R^OES = (−1)^N R_n and K = ½[δ2n(N) − δ2n(N−1)] tested on every nucleus, and every response in the comparison table recomputed on synthetic surfaces. Figure, table and section numbers refer to the extended version (private report); the journal version contains a subset.

# Summary

| Check | Result |
|---|---|
| Fact checks on AME2026 (ways A–D) | 107/108 PASS, 1 NOT ROBUST, 0 FAIL |
| Fact checks on AME2020 (ways A–D) | 107/108 PASS, 1 NOT ROBUST, 0 FAIL |
| Identity tests (synthetic and random mass surfaces) | 15/15 PASS |
| Figure layout audit (English and Chinese figures) | 28 figures, 0 issues |
| Identity C_Δ,n = (−1)^(N+Z) C_Δ,p on AME2026 | 3131 nuclides, max deviation 0 keV |
| NUBASE rounding vs unrounded mass_1 (clean filter values) | 31159: rms 1.12 keV, max 9.9 keV (≤ 0.18 σ) |

The single NOT ROBUST item is the rise of Δ⁽³⁾ after N = 126 (window means +22, +43, −8, −23 keV); the paper states that its sign depends on the averaging window.

# Data provenance

| File | Content | SHA-256 (16) |
|----------------------------------------|------------------------------------|------------------------|
| `data/ame2026/mass_1.mas26` | AME2026 unrounded masses (primary) | `475e2b8e092ccb12` |
| `data/ame2026/nubase_1.mas26` | NUBASE2026 (rounding test) | `ba2a259fac030247` |
| `data/raw/2020_nubase_4.mas20.txt` | NUBASE2020 / AME2020 | `a05ad6e7a441233c` |
| `data/raw/2016_nubase2016.txt` | NUBASE2016 / AME2016 | `d810e646bc24c76e` |
| `data/raw/2014-WS4-RIPL4.dat` | WS4 (RIPL-4) | `95f122e08bbe5824` |
| `data/raw/2013-HFB27-RIPL4.dat` | HFB-27 (RIPL-4) | `a263384708c67e00` |
| `data/raw/2012-FRDM-RIPL4.dat` | FRDM-2012 (RIPL-4) | `585e4875bebad3d7` |
| `data/raw/2025-BSkG4.txt` | BSkG4 (nucleardatapy 1.0.2) | `0fbda69eb0887f33` |

AME2026: 3723 / 2687 ground states / measured (check A1). RIPL-4 files are from github.com/IAEA-NDS/RIPL-4, commit 9fab0be (12 Nov 2026), provided there by S. Goriely (18 April 2024).

## Model tables: accuracy against measured masses (keV, N, Z ≥ 8)

| | WS4 | HFB-27 | FRDM-2012 | BSkG4 |
|---|---|---|---|---|
| AME2020 (2457) | 295 | 518 | 606 | 633 |
| AME2026 (2591) | 309 | 533 | 614 | 632 |
| published | 295 (2457 AME2020) | 518 (2457 AME2020) | 560 (2149 AME2003) | 633 (2457 AME2020) |

The computed values agree with the published ones on the same 2457 AME2020 masses; FRDM-2012 was fitted to AME2003. WS4's 295 keV shows that the RIPL-4 table is WS4 without the radial-basis-function correction.

# Figure-by-figure verification

| Figure | File | Content | Checks | Layout issues EN/ZH | Visual check |
|------|-----------------------------------|---------------------|-------------|-----------|--------------|
| Fig. 2 | `fig0_workflow` | analysis workflow (schematic) | layout audit only | 0 / 0 | yes (EN and ZH) |
| Fig. 3 | `fig12_filter_comparison` | established vs new filters | D1, D4 | 0 / 0 | yes (EN and ZH) |
| Fig. 1 | `fig1_kernels` | kernels and frequency responses | B1 | 0 / 0 | yes (EN and ZH) |
| Fig. 4 | `fig2_maps_neutron` | neutron filter maps | A2 | 0 / 0 | yes (EN and ZH) |
| Fig. 5 | `fig3_maps_proton` | proton filter maps | A2 | 0 / 0 | yes (EN and ZH) |
| Fig. 6 | `fig6_pairing_law` | smooth pairing law with 95% bands | B4 | 0 / 0 | yes (EN and ZH) |
| Fig. 7 | `fig4_post_closure` | post-closure rise | B2, C2, A3 | 0 / 0 | yes (EN and ZH) |
| Fig. 8 | `fig5_models` | model hierarchy | B3, C3, A3 | 0 / 0 | yes (EN and ZH) |
| Fig. 9 | `fig9_K_vs_Abar` | K–Ā anticorrelation with fit band | B8, C4 | 0 / 0 | yes (EN and ZH) |
| Fig. 10 | `fig10_odd_nucleon_quenching` | odd-nucleon quenching | B5, B6, C5 | 0 / 0 | yes (EN and ZH) |
| Fig. 11 | `fig8_chains` | chains above 132Sn and 208Pb | A2, B6 | 0 / 0 | yes (EN and ZH) |
| Fig. 12 | `fig7_consensus` | consensus misses | B7 | 0 / 0 | yes (EN and ZH) |
| Fig. 13 | `fig11_editions_2020_2026` | AME2020 → AME2026 | editions (compare_editions.py) | 0 / 0 | yes (EN and ZH) |
| Fig. 14 | `fig11_editions_2016_2020` | AME2016 → AME2020 | editions (compare_editions.py) | 0 / 0 | yes (EN and ZH) |

# Key statements of the paper and their evidence

| Statement | Evidence | Checks |
|--------------------------------|------------------------------------------------------|--------------|
| Rise of Δ⁽³⁾ beyond six of seven closures; N = 126 window-dependent | 95% lower bounds > 0 for N=28, N=50, N=82, Z=28, Z=50, Z=82; C2 window tests | B2, C2 |
| Hierarchy: K best, C worst for every model | C3 | B3, C3 |
| K–Ā: Spearman -0.32 [-0.39, -0.26], noise r = -0.02 | chain-shift null z = -16; 88% of chains negative; noise share 7% of Pearson | B8, C4 |
| Sb recovery (H3) confirmed at two points | C_Δ(Sb) -367 → -252 keV (N = 84 → 86); C(Sb, 85/86) = 53/115 keV | B6, C5 |
| 162Tb signal of AME2020 was a ground-state assignment | G(Tb, N0 = 96): 327(#) → 562 → 206 keV; AME2026 Part II note: “isomer re-assigned to the gs.” | compare_editions |
| 5 consensus windows above min$\lvert z\rvert$ = 2, all straddling closures | max min$\lvert z\rvert$ = 2.63; windows n:Z=20,start=27, n:Z=21,start=27, p:Z=30,start=30, n:Z=37,start=50, n:Z=20,start=29 | B7 |

# Citation verification

| Reference | How verified |
|---------------------------------------------|-------------------------------------------------------|
| AME2026 I, II; NUBASE2026 | title pages of the papers supplied by the author (CPC 50, 120001–120003; authors incl. R. Chakma) |
| Orford et al., PRC 102, 011303 (2020) | AME2026 Part II reference list, key 2020Or03 |
| Beliuskina et al., PRC 110, 034325 (2024) | AME2026 Part II reference list, key 2024Be25; JYFLTRAP input for 137Sb |
| WS4: Wang et al., PLB 734, 215 (2014) | arXiv:1405.2616 and library record |
| HFB-27: Goriely et al., PRC 88, 061302(R) (2013) | publisher PDF title page |
| FRDM-2012: Möller et al., ADNDT 109–110, 1 (2016) | LANL T-2 page |
| BSkG4: Grams et al., EPJA 61, 35 (2025) | EPJA article page and INSPIRE |
| BSkG5: arXiv:2601.05968 (2026) | arXiv abstract page (table not used) |
| Satuła et al., PRL 81, 3599 (1998) | checked in v2; name spelling corrected in v3 (Satuła) |
| Dobaczewski et al., PRC 63, 024308 (2001) | checked in v2 |
| Jensen 1984; Bender 2000; Zhang 1989; Lunney 2003; Atanasov 2015; Knöbel 2016; Manea 2020; Sen 1968; Efron 1993 | checked in v2; re-checked against INSPIRE in v3 |
| All other cited references (introduction, comparison, data) | 103 entries of literature.bib, each field read from INSPIRE, publisher, arXiv or repository records (literature_survey.md); the reference list is generated from them by make_bib.py, so no reference is typed by hand |

# Corrections and changes relative to version 2

- Models replaced by the newest available table of each family: WS3 → WS4, HFB-26 → HFB-27, FRDM-1995 → FRDM-2012, BSkG3 → BSkG4; all model statements recomputed.
- Primary data AME2026 (unrounded mass_1.mas26); AME2020 and AME2016 used for comparison.
- “Rise after every closure” corrected to “six of seven”; N = 126 is window-dependent.
- “Orthogonal kernels, so the K–Ā correlation is not noise” made precise: zero only for equal errors; with the real errors the noise contributes r = -0.02.
- K–Ā figure: Theil–Sen line now with 95% chain-bootstrap band, binned conditional medians and confidence intervals.
- Pairing-law curves now with 95% chain-bootstrap bands (200 refits).
- “None above |z| = 2” no longer holds with the newest models: 5 windows, all straddling closures.
- Revisions counted with a 0.5 keV floor (rounding-level shifts of very precise light masses excluded).
- AME2016→2020 rare-earth signal re-interpreted: caused by the 162Tb ground-state assignment of AME2020; earlier link to reduced pairing withdrawn.
- New exact identities: K = ½[δ2n(N) − δ2n(N−1)], Δ⁽⁵⁾ = ¼[Δ⁽³⁾(N−1) + 2Δ⁽³⁾(N) + Δ⁽³⁾(N+1)], C_Δ = −¼(−1)^N δ²_N δ²_Z ME; duplicated 80Y candidate merged.
- Edition stability stated exactly: six of seven post-closure means within the AME2020 68% interval; Z = 50 moves from 91 to 79 keV.
- All figures pass an automatic layout audit (no overlapping text, legends off data, fonts ≥ 6 pt); off-scale points drawn as edge markers.
- New section comparing the filters with Δ⁽³⁾, Δ⁽⁴⁾, Δ⁽⁵⁾, δ2n and δV_pn (compare_filters.py, Fig. 12, comparison table, fact checks D1–D6).
- New title; introduction rewritten from a verified literature and thesis survey; AME2020 Part I and NUBASE2016 now cited.
- Journal version in REVTeX 4.2 (Physical Review C) with only publication material; the complete extended version forms the body of the private report.
- Layout audit extended: legends or labels crossing an axes frame are now detected.

# All checks on AME2026

| ID | Way | Where | Claim | Expected | Observed | Status |
|-----------|----|-----------|--------------------------|-----------------|-----------------------|--------|
| A0 | A | Sec. 3 | n and 1H mass excesses read; they cancel exactly in every filter kernel | present; sum of weights = 0 and first moment = 0 for every kernel | ME(n)=8071.31807, ME(1H)=7288.971083 keV | PASS |
| A1 | A | Sec. 3 | ground-state count and measured count | 3723 / 2687 | 3723 / 2687 | PASS |
| A2-D3 | A | all figures and tables | every D3 value equals its textbook definition | < 1e-6 keV | max 1.6e-11 keV over 6850 rows | PASS |
| A2-R | A | all figures and tables | every R value equals its textbook definition | < 1e-6 keV | max 3.0e-11 keV over 6261 rows | PASS |
| A2-Roes | A | all figures and tables | every Roes value equals its textbook definition | < 1e-6 keV | max 3.0e-11 keV over 6261 rows | PASS |
| A2-K | A | all figures and tables | every K value equals its textbook definition | < 1e-6 keV | max 3.1e-11 keV over 5968 rows | PASS |
| A2-Abar | A | all figures and tables | every Abar value equals its textbook definition | < 1e-6 keV | max 5.0e-08 keV over 5968 rows | PASS |
| A2-CD | A | all figures and tables | every CD value equals its textbook definition | < 1e-6 keV | max 5.0e-08 keV over 6262 rows | PASS |
| A2-G | A | all figures and tables | every G value equals its textbook definition | < 1e-6 keV | max 5.0e-08 keV over 5385 rows | PASS |
| A2-C | A | all figures and tables | every C value equals its textbook definition | < 1e-6 keV | max 5.0e-08 keV over 5681 rows | PASS |
| A3-WS4 | A | Fig. 7, Fig. 8, Table 6, Table 7 | WS4 filter values equal independent recomputation | < 1e-6 keV | max 2.2e-11 keV over 16940 rows | PASS |
| A3-HFB-27 | A | Fig. 7, Fig. 8, Table 6, Table 7 | HFB-27 filter values equal independent recomputation | < 1e-6 keV | max 2.9e-11 keV over 16940 rows | PASS |
| A3-FRDM-2012 | A | Fig. 7, Fig. 8, Table 6, Table 7 | FRDM-2012 filter values equal independent recomputation | < 1e-6 keV | max 4.0e-11 keV over 16940 rows | PASS |
| A3-BSkG4 | A | Fig. 7, Fig. 8, Table 6, Table 7 | BSkG4 filter values equal independent recomputation | < 1e-6 keV | max 6.4e-11 keV over 16862 rows | PASS |
| A4 | A | Sec. 3 | 'measured' flag of R_n equals independent check of the 4 masses | 0 mismatches | 0 mismatches | PASS |
| B1-D3 | B | Fig. 1 | \|H(k)\| of D3 equals closed form | < 1e-12 | 2.2e-16 | PASS |
| B1-R | B | Fig. 1 | \|H(k)\| of R equals closed form | < 1e-12 | 8.9e-16 | PASS |
| B1-K | B | Fig. 1 | \|H(k)\| of K equals closed form | < 1e-12 | 8.9e-16 | PASS |
| B1-Abar | B | Fig. 1 | \|H(k)\| of Abar equals closed form | < 1e-12 | 8.9e-16 | PASS |
| B1-G | B | Fig. 1 | \|H(k)\| of G equals closed form | < 1e-12 | 1.3e-15 | PASS |
| B2-N28 | B | Fig. 7, Table 6 | post-closure mean after N28 | 54.4 [25.0,83.9] | 54.4 [25.0,85.1] | PASS |
| B2-N50 | B | Fig. 7, Table 6 | post-closure mean after N50 | 50.3 [42.4,57.8] | 50.3 [42.3,58.2] | PASS |
| B2-N82 | B | Fig. 7, Table 6 | post-closure mean after N82 | 55.7 [46.5,65.1] | 55.7 [46.5,64.7] | PASS |
| B2-N126 | B | Fig. 7, Table 6 | post-closure mean after N126 | 21.9 [2.0,41.8] | 21.9 [0.5,41.2] | PASS |
| B2-Z28 | B | Fig. 7, Table 6 | post-closure mean after Z28 | 112.7 [78.9,145.5] | 112.7 [78.3,143.9] | PASS |
| B2-Z50 | B | Fig. 7, Table 6 | post-closure mean after Z50 | 79.3 [66.2,91.5] | 79.3 [67.0,92.4] | PASS |
| B2-Z82 | B | Fig. 7, Table 6 | post-closure mean after Z82 | 72.6 [57.9,87.1] | 72.6 [58.4,86.7] | PASS |
| B3-n-Roes-WS4 | B | Fig. 8, Table 7 | explained variance Roes WS4 (n) | 0.5971 | 0.5971 | PASS |
| B3-n-Roes-HFB-27 | B | Fig. 8, Table 7 | explained variance Roes HFB-27 (n) | -0.3016 | -0.3016 | PASS |
| B3-n-Roes-FRDM-2012 | B | Fig. 8, Table 7 | explained variance Roes FRDM-2012 (n) | 0.3947 | 0.3947 | PASS |
| B3-n-Roes-BSkG4 | B | Fig. 8, Table 7 | explained variance Roes BSkG4 (n) | 0.1341 | 0.1341 | PASS |
| B3-n-Abar-WS4 | B | Fig. 8, Table 7 | explained variance Abar WS4 (n) | 0.4943 | 0.4943 | PASS |
| B3-n-Abar-HFB-27 | B | Fig. 8, Table 7 | explained variance Abar HFB-27 (n) | -0.6905 | -0.6905 | PASS |
| B3-n-Abar-FRDM-2012 | B | Fig. 8, Table 7 | explained variance Abar FRDM-2012 (n) | 0.2912 | 0.2912 | PASS |
| B3-n-Abar-BSkG4 | B | Fig. 8, Table 7 | explained variance Abar BSkG4 (n) | -0.0631 | -0.0631 | PASS |
| B3-n-G-WS4 | B | Fig. 8, Table 7 | explained variance G WS4 (n) | 0.5680 | 0.5680 | PASS |
| B3-n-G-HFB-27 | B | Fig. 8, Table 7 | explained variance G HFB-27 (n) | -0.3213 | -0.3213 | PASS |
| B3-n-G-FRDM-2012 | B | Fig. 8, Table 7 | explained variance G FRDM-2012 (n) | 0.3540 | 0.3540 | PASS |
| B3-n-G-BSkG4 | B | Fig. 8, Table 7 | explained variance G BSkG4 (n) | 0.0658 | 0.0658 | PASS |
| B3-n-K-WS4 | B | Fig. 8, Table 7 | explained variance K WS4 (n) | 0.7272 | 0.7272 | PASS |
| B3-n-K-HFB-27 | B | Fig. 8, Table 7 | explained variance K HFB-27 (n) | 0.2349 | 0.2349 | PASS |
| B3-n-K-FRDM-2012 | B | Fig. 8, Table 7 | explained variance K FRDM-2012 (n) | 0.5384 | 0.5384 | PASS |
| B3-n-K-BSkG4 | B | Fig. 8, Table 7 | explained variance K BSkG4 (n) | 0.4063 | 0.4063 | PASS |
| B3-n-C-WS4 | B | Fig. 8, Table 7 | explained variance C WS4 (n) | 0.2833 | 0.2833 | PASS |
| B3-n-C-HFB-27 | B | Fig. 8, Table 7 | explained variance C HFB-27 (n) | -1.6304 | -1.6304 | PASS |
| B3-n-C-FRDM-2012 | B | Fig. 8, Table 7 | explained variance C FRDM-2012 (n) | -0.5333 | -0.5333 | PASS |
| B3-n-C-BSkG4 | B | Fig. 8, Table 7 | explained variance C BSkG4 (n) | -0.7987 | -0.7987 | PASS |
| B3-p-Roes-WS4 | B | Fig. 8, Table 7 | explained variance Roes WS4 (p) | 0.5458 | 0.5458 | PASS |
| B3-p-Roes-HFB-27 | B | Fig. 8, Table 7 | explained variance Roes HFB-27 (p) | -0.3804 | -0.3804 | PASS |
| B3-p-Roes-FRDM-2012 | B | Fig. 8, Table 7 | explained variance Roes FRDM-2012 (p) | 0.3055 | 0.3055 | PASS |
| B3-p-Roes-BSkG4 | B | Fig. 8, Table 7 | explained variance Roes BSkG4 (p) | 0.0439 | 0.0439 | PASS |
| B3-p-Abar-WS4 | B | Fig. 8, Table 7 | explained variance Abar WS4 (p) | 0.4655 | 0.4655 | PASS |
| B3-p-Abar-HFB-27 | B | Fig. 8, Table 7 | explained variance Abar HFB-27 (p) | -0.6988 | -0.6988 | PASS |
| B3-p-Abar-FRDM-2012 | B | Fig. 8, Table 7 | explained variance Abar FRDM-2012 (p) | 0.1993 | 0.1993 | PASS |
| B3-p-Abar-BSkG4 | B | Fig. 8, Table 7 | explained variance Abar BSkG4 (p) | -0.1282 | -0.1282 | PASS |
| B3-p-G-WS4 | B | Fig. 8, Table 7 | explained variance G WS4 (p) | 0.4741 | 0.4741 | PASS |
| B3-p-G-HFB-27 | B | Fig. 8, Table 7 | explained variance G HFB-27 (p) | -0.3938 | -0.3938 | PASS |
| B3-p-G-FRDM-2012 | B | Fig. 8, Table 7 | explained variance G FRDM-2012 (p) | 0.2085 | 0.2085 | PASS |
| B3-p-G-BSkG4 | B | Fig. 8, Table 7 | explained variance G BSkG4 (p) | 0.0016 | 0.0016 | PASS |
| B3-p-K-WS4 | B | Fig. 8, Table 7 | explained variance K WS4 (p) | 0.6577 | 0.6577 | PASS |
| B3-p-K-HFB-27 | B | Fig. 8, Table 7 | explained variance K HFB-27 (p) | 0.2168 | 0.2168 | PASS |
| B3-p-K-FRDM-2012 | B | Fig. 8, Table 7 | explained variance K FRDM-2012 (p) | 0.4599 | 0.4599 | PASS |
| B3-p-K-BSkG4 | B | Fig. 8, Table 7 | explained variance K BSkG4 (p) | 0.3092 | 0.3092 | PASS |
| B3-p-C-WS4 | B | Fig. 8, Table 7 | explained variance C WS4 (p) | 0.3088 | 0.3088 | PASS |
| B3-p-C-HFB-27 | B | Fig. 8, Table 7 | explained variance C HFB-27 (p) | -1.6661 | -1.6661 | PASS |
| B3-p-C-FRDM-2012 | B | Fig. 8, Table 7 | explained variance C FRDM-2012 (p) | -0.2244 | -0.2244 | PASS |
| B3-p-C-BSkG4 | B | Fig. 8, Table 7 | explained variance C BSkG4 (p) | -0.7074 | -0.7074 | PASS |
| B4-n-odd | B | Fig. 6, Table 5 | pairing-law fit n odd | c=3.151 MeV a=0.204 b=7.64 | c=3.151 MeV a=0.204 b=7.64 | PASS |
| B4-n-even | B | Fig. 6, Table 5 | pairing-law fit n even | c=7.629 MeV a=0.351 b=6.61 | c=7.629 MeV a=0.351 b=6.61 | PASS |
| B4-p-odd | B | Fig. 6, Table 5 | pairing-law fit p odd | c=3.037 MeV a=0.217 b=6.92 | c=3.037 MeV a=0.217 b=6.92 | PASS |
| B4-p-even | B | Fig. 6, Table 5 | pairing-law fit p even | c=13.434 MeV a=0.447 b=1.66 | c=13.434 MeV a=0.447 b=1.66 | PASS |
| B5-d-1 | B | Fig. 10 | chart-average C_Delta at d=-1 | -347.6 (n=32) | -347.6 (n=32) | PASS |
| B5-d0 | B | Fig. 10 | chart-average C_Delta at d=0 | -237.8 (n=30) | -237.8 (n=30) | PASS |
| B5-d1 | B | Fig. 10 | chart-average C_Delta at d=1 | -235.4 (n=32) | -235.4 (n=32) | PASS |
| B5-d2 | B | Fig. 10 | chart-average C_Delta at d=2 | -279.5 (n=30) | -279.5 (n=30) | PASS |
| B5-d4 | B | Fig. 10 | chart-average C_Delta at d=4 | -312.8 (n=31) | -312.8 (n=31) | PASS |
| B6-Sb83 | B | Fig. 10, Table 8, Table 9 | C_Delta(Sb, N=83) | -396.77 +- 3.85 keV | -396.77 keV | PASS |
| B6-Sb84 | B | Fig. 10, Table 8, Table 9 | C_Delta(Sb, N=84) | -367.24 +- 4.79 keV | -367.24 keV | PASS |
| B6-Bi127 | B | Fig. 10, Table 8, Table 9 | C_Delta(Bi, N=127) | -415.10 +- 1.03 keV | -415.10 keV | PASS |
| B6-Bi132 | B | Fig. 10, Table 8, Table 9 | C_Delta(Bi, N=132) | -116.54 +- 16.49 keV | -116.54 keV | PASS |
| B7 | B | Fig. 12, Table 10 | top-5 neutron consensus misses and the number of neutron windows with min\|z\| > 2 | [(20, 27), (21, 27), (37, 50), (20, 29), (48, 80)]; 4 above 2 | [(20, 27), (21, 27), (37, 50), (20, 29), (48, 80)]; 4 above 2 (max 2.627) | PASS |
| B8 | B | Fig. 9 | Spearman K-Abar (neutrons) | -0.3231 (n=1525) | -0.3231 (n=1525) | PASS |
| C1-WS4 | C | Table 2 | WS4 mass rms vs the analysed edition is consistent with the published value | 295 keV on 2457 AME2020 masses [RIPL-4 readme]; 298 keV on 2353 AME2012 [Wang 2014] | 309 keV | PASS |
| C1-FRDM-2012 | C | Table 2 | FRDM-2012 mass rms vs the analysed edition is consistent with the published value | 559.5 keV on 2149 AME2003 masses [Moller 2016] | 614 keV | PASS |
| C1-BSkG4 | C | Table 2 | BSkG4 mass rms vs the analysed edition is consistent with the published value | 633 keV on 2457 AME2020 masses [Grams 2025] | 632 keV | PASS |
| C1-HFB-27 | C | Table 2 | HFB-27 mass rms vs the analysed edition is consistent with the published value | 518 keV on 2457 AME2020 masses [RIPL-4 readme]; 500 keV on 2353 AME2012 [Goriely 2013] | 533 keV | PASS |
| C2-N28 | C | Fig. 7 | rise of D3 after N28 is positive for every window | all > 0 | +54, +95, +73, +78 | PASS |
| C2-N50 | C | Fig. 7 | rise of D3 after N50 is positive for every window | all > 0 | +50, +32, +35, +56 | PASS |
| C2-N82 | C | Fig. 7 | rise of D3 after N82 is positive for every window | all > 0 | +56, +64, +54, +76 | PASS |
| C2-N126 | C | Fig. 7 | rise of D3 after N126 is positive for every window | all > 0 | +22, +43, -8, -23 | NOT ROBUST |
| C2-Z28 | C | Fig. 7 | rise of D3 after Z28 is positive for every window | all > 0 | +113, +131, +79, +104 | PASS |
| C2-Z50 | C | Fig. 7 | rise of D3 after Z50 is positive for every window | all > 0 | +79, +91, +64, +71 | PASS |
| C2-Z82 | C | Fig. 7 | rise of D3 after Z82 is positive for every window | all > 0 | +73, +74, +45, +45 | PASS |
| C3 | C | Fig. 8 | K easiest and C hardest for every model and both axes, also for A>=60 | K max, C min in all 8 cases | n/WS4:K=0.70,C=0.08; n/HFB-27:K=0.33,C=-2.40; n/FRDM-2012:K=0.57,C=-0.74; n/BSkG4:K=0.59,C=-0.36; p/WS4:K=0.61,C=0.14; p/HFB-27:K=0.34,C=-2.69; p/FRDM-2012:K=0.46,C=-0.59; p/BSkG4:K=0.47,C=-0.34 | PASS |
| C4 | C | Fig. 9 | anticorrelation is not an artefact | same sign both parities; \|z\|>>3 vs null; synthetic ~0 | even -0.30, odd -0.34; z=-16.4; synthetic 0.000+-0.086 | PASS |
| C5-Sb | C | Fig. 10 | Sb at N=83 is among the deepest quenches at d=1 | value < chart mean -235 by >> sigma | -396.8 +- 3.8 keV; rank 3 of 32 (1 = deepest); chain values -828..-61 | PASS |
| C5-Bi | C | Fig. 10 | Bi at N=127 is among the deepest quenches at d=1 | value < chart mean -235 by >> sigma | -415.1 +- 1.0 keV; rank 1 of 32 (1 = deepest); chain values -828..-61 | PASS |
| D1 | D | Table 3, Fig. 3 | explained variances of the established filters (four models) | \|diff\| < 5e-4 | max \|diff\| 2.2e-16; D3: 2340 values with all four models (of 2356 clean); D4: 2230 values with all four models (of 2246 clean); D5: 2125 values with all four models (of 2141 clean); d2n: 2154 values with all four models (of 2170 clean); dVpn: 2048 values with all four models (of 2077 clean) | PASS |
| D2 | D | Sec. 4 | R^OES = (-1)^N R_n and K(N+1/2) = [delta_2n(N) - delta_2n(N-1)]/2 (Eq. Kdelta) on every nucleus | < 1e-6 keV | max 0.0e+00 (3251), 7.3e-12 (3135) keV | PASS |
| D3 | D | Sec. 4 | kernel cosine of K and Abar is 0 at both parities | \|cos\| < 1e-12 | 0.0e+00, 0.0e+00 | PASS |
| D4-1 | D | Table 3 | Delta3, Delta4, Delta5 return Delta for constant staggering | exact | holds | PASS |
| D4-2 | D | Table 3 | delta_2n and all new filters return 0 for constant staggering | exact | holds | PASS |
| D4-3 | D | Table 3 | R^OES and Abar return 2g, K and G return 0, for a linear slope | exact | holds | PASS |
| D4-4 | D | Table 3 | curvature leak: delta_2n -4c (even N) and 0 (odd N); K +-2c | exact | holds | PASS |
| D4-5 | D | Table 3 | kink peaks: delta_2n 1000, Delta3 250, K 250, Abar 125 keV | exact | holds | PASS |
| D4-6 | D | Table 3 | dVpn returns -a for aNZ and 0 for odd-odd eps; C_Delta 0 and +-eps | exact | holds | PASS |
| D5 | D | Sec. 4 | C_Delta and delta V_pn are uncorrelated on the data | \|rho\| < 0.05 (json 0.006, n=1857) | rho = 0.006, n = 1857 | PASS |
| D6 | D | Sec. 4 | noise ceiling of Delta3 from the mass uncertainties | 0.9985 | 0.9985 | PASS |

# All checks on AME2020

| ID | Way | Where | Claim | Expected | Observed | Status |
|-----------|----|-----------|--------------------------|-----------------|-----------------------|--------|
| A0 | A | Sec. 3 | n and 1H mass excesses read; they cancel exactly in every filter kernel | present; sum of weights = 0 and first moment = 0 for every kernel | ME(n)=8071.3181, ME(1H)=7288.971064 keV | PASS |
| A1 | A | Sec. 3 | ground-state count and measured count | 3558 / 2550 | 3558 / 2550 | PASS |
| A2-D3 | A | all figures and tables | every D3 value equals its textbook definition | < 1e-6 keV | max 1.2e-11 keV over 6523 rows | PASS |
| A2-R | A | all figures and tables | every R value equals its textbook definition | < 1e-6 keV | max 2.6e-11 keV over 5934 rows | PASS |
| A2-Roes | A | all figures and tables | every Roes value equals its textbook definition | < 1e-6 keV | max 2.6e-11 keV over 5934 rows | PASS |
| A2-K | A | all figures and tables | every K value equals its textbook definition | < 1e-6 keV | max 2.3e-11 keV over 5641 rows | PASS |
| A2-Abar | A | all figures and tables | every Abar value equals its textbook definition | < 1e-6 keV | max 5.0e-08 keV over 5641 rows | PASS |
| A2-CD | A | all figures and tables | every CD value equals its textbook definition | < 1e-6 keV | max 5.0e-08 keV over 5938 rows | PASS |
| A2-G | A | all figures and tables | every G value equals its textbook definition | < 1e-6 keV | max 3.0e-11 keV over 5061 rows | PASS |
| A2-C | A | all figures and tables | every C value equals its textbook definition | < 1e-6 keV | max 5.0e-08 keV over 5357 rows | PASS |
| A3-WS4 | A | Fig. 7, Fig. 8, Table 6, Table 7 | WS4 filter values equal independent recomputation | < 1e-6 keV | max 3.6e-11 keV over 15988 rows | PASS |
| A3-HFB-27 | A | Fig. 7, Fig. 8, Table 6, Table 7 | HFB-27 filter values equal independent recomputation | < 1e-6 keV | max 1.8e-11 keV over 15988 rows | PASS |
| A3-FRDM-2012 | A | Fig. 7, Fig. 8, Table 6, Table 7 | FRDM-2012 filter values equal independent recomputation | < 1e-6 keV | max 4.0e-11 keV over 15988 rows | PASS |
| A3-BSkG4 | A | Fig. 7, Fig. 8, Table 6, Table 7 | BSkG4 filter values equal independent recomputation | < 1e-6 keV | max 6.4e-11 keV over 15940 rows | PASS |
| A4 | A | Sec. 3 | 'measured' flag of R_n equals independent check of the 4 masses | 0 mismatches | 0 mismatches | PASS |
| B1-D3 | B | Fig. 1 | \|H(k)\| of D3 equals closed form | < 1e-12 | 2.2e-16 | PASS |
| B1-R | B | Fig. 1 | \|H(k)\| of R equals closed form | < 1e-12 | 8.9e-16 | PASS |
| B1-K | B | Fig. 1 | \|H(k)\| of K equals closed form | < 1e-12 | 8.9e-16 | PASS |
| B1-Abar | B | Fig. 1 | \|H(k)\| of Abar equals closed form | < 1e-12 | 8.9e-16 | PASS |
| B1-G | B | Fig. 1 | \|H(k)\| of G equals closed form | < 1e-12 | 1.3e-15 | PASS |
| B2-N28 | B | Fig. 7, Table 6 | post-closure mean after N28 | 58.1 [24.4,90.5] | 58.1 [25.8,91.4] | PASS |
| B2-N50 | B | Fig. 7, Table 6 | post-closure mean after N50 | 50.7 [41.1,59.6] | 50.7 [41.8,59.1] | PASS |
| B2-N82 | B | Fig. 7, Table 6 | post-closure mean after N82 | 52.5 [42.7,62.4] | 52.5 [42.9,62.0] | PASS |
| B2-N126 | B | Fig. 7, Table 6 | post-closure mean after N126 | 23.2 [3.6,43.0] | 23.2 [2.3,42.3] | PASS |
| B2-Z28 | B | Fig. 7, Table 6 | post-closure mean after Z28 | 114.1 [78.8,148.5] | 114.1 [81.5,148.8] | PASS |
| B2-Z50 | B | Fig. 7, Table 6 | post-closure mean after Z50 | 91.2 [79.1,103.6] | 91.2 [79.5,103.6] | PASS |
| B2-Z82 | B | Fig. 7, Table 6 | post-closure mean after Z82 | 74.0 [59.0,88.9] | 74.0 [59.5,88.4] | PASS |
| B3-n-Roes-WS4 | B | Fig. 8, Table 7 | explained variance Roes WS4 (n) | 0.5968 | 0.5968 | PASS |
| B3-n-Roes-HFB-27 | B | Fig. 8, Table 7 | explained variance Roes HFB-27 (n) | -0.2789 | -0.2789 | PASS |
| B3-n-Roes-FRDM-2012 | B | Fig. 8, Table 7 | explained variance Roes FRDM-2012 (n) | 0.3872 | 0.3872 | PASS |
| B3-n-Roes-BSkG4 | B | Fig. 8, Table 7 | explained variance Roes BSkG4 (n) | 0.1278 | 0.1278 | PASS |
| B3-n-Abar-WS4 | B | Fig. 8, Table 7 | explained variance Abar WS4 (n) | 0.4996 | 0.4996 | PASS |
| B3-n-Abar-HFB-27 | B | Fig. 8, Table 7 | explained variance Abar HFB-27 (n) | -0.6894 | -0.6894 | PASS |
| B3-n-Abar-FRDM-2012 | B | Fig. 8, Table 7 | explained variance Abar FRDM-2012 (n) | 0.2736 | 0.2736 | PASS |
| B3-n-Abar-BSkG4 | B | Fig. 8, Table 7 | explained variance Abar BSkG4 (n) | -0.0544 | -0.0544 | PASS |
| B3-n-G-WS4 | B | Fig. 8, Table 7 | explained variance G WS4 (n) | 0.5697 | 0.5697 | PASS |
| B3-n-G-HFB-27 | B | Fig. 8, Table 7 | explained variance G HFB-27 (n) | -0.3411 | -0.3411 | PASS |
| B3-n-G-FRDM-2012 | B | Fig. 8, Table 7 | explained variance G FRDM-2012 (n) | 0.3366 | 0.3366 | PASS |
| B3-n-G-BSkG4 | B | Fig. 8, Table 7 | explained variance G BSkG4 (n) | 0.0755 | 0.0755 | PASS |
| B3-n-K-WS4 | B | Fig. 8, Table 7 | explained variance K WS4 (n) | 0.7217 | 0.7217 | PASS |
| B3-n-K-HFB-27 | B | Fig. 8, Table 7 | explained variance K HFB-27 (n) | 0.2502 | 0.2502 | PASS |
| B3-n-K-FRDM-2012 | B | Fig. 8, Table 7 | explained variance K FRDM-2012 (n) | 0.5302 | 0.5302 | PASS |
| B3-n-K-BSkG4 | B | Fig. 8, Table 7 | explained variance K BSkG4 (n) | 0.3947 | 0.3947 | PASS |
| B3-n-C-WS4 | B | Fig. 8, Table 7 | explained variance C WS4 (n) | 0.2054 | 0.2054 | PASS |
| B3-n-C-HFB-27 | B | Fig. 8, Table 7 | explained variance C HFB-27 (n) | -1.7244 | -1.7244 | PASS |
| B3-n-C-FRDM-2012 | B | Fig. 8, Table 7 | explained variance C FRDM-2012 (n) | -0.6682 | -0.6682 | PASS |
| B3-n-C-BSkG4 | B | Fig. 8, Table 7 | explained variance C BSkG4 (n) | -0.9347 | -0.9347 | PASS |
| B3-p-Roes-WS4 | B | Fig. 8, Table 7 | explained variance Roes WS4 (p) | 0.5328 | 0.5328 | PASS |
| B3-p-Roes-HFB-27 | B | Fig. 8, Table 7 | explained variance Roes HFB-27 (p) | -0.2707 | -0.2707 | PASS |
| B3-p-Roes-FRDM-2012 | B | Fig. 8, Table 7 | explained variance Roes FRDM-2012 (p) | 0.2948 | 0.2948 | PASS |
| B3-p-Roes-BSkG4 | B | Fig. 8, Table 7 | explained variance Roes BSkG4 (p) | 0.0270 | 0.0270 | PASS |
| B3-p-Abar-WS4 | B | Fig. 8, Table 7 | explained variance Abar WS4 (p) | 0.4495 | 0.4495 | PASS |
| B3-p-Abar-HFB-27 | B | Fig. 8, Table 7 | explained variance Abar HFB-27 (p) | -0.5742 | -0.5742 | PASS |
| B3-p-Abar-FRDM-2012 | B | Fig. 8, Table 7 | explained variance Abar FRDM-2012 (p) | 0.1907 | 0.1907 | PASS |
| B3-p-Abar-BSkG4 | B | Fig. 8, Table 7 | explained variance Abar BSkG4 (p) | -0.0703 | -0.0703 | PASS |
| B3-p-G-WS4 | B | Fig. 8, Table 7 | explained variance G WS4 (p) | 0.4494 | 0.4494 | PASS |
| B3-p-G-HFB-27 | B | Fig. 8, Table 7 | explained variance G HFB-27 (p) | -0.4373 | -0.4373 | PASS |
| B3-p-G-FRDM-2012 | B | Fig. 8, Table 7 | explained variance G FRDM-2012 (p) | 0.2108 | 0.2108 | PASS |
| B3-p-G-BSkG4 | B | Fig. 8, Table 7 | explained variance G BSkG4 (p) | 0.0744 | 0.0744 | PASS |
| B3-p-K-WS4 | B | Fig. 8, Table 7 | explained variance K WS4 (p) | 0.6430 | 0.6430 | PASS |
| B3-p-K-HFB-27 | B | Fig. 8, Table 7 | explained variance K HFB-27 (p) | 0.3123 | 0.3123 | PASS |
| B3-p-K-FRDM-2012 | B | Fig. 8, Table 7 | explained variance K FRDM-2012 (p) | 0.4566 | 0.4566 | PASS |
| B3-p-K-BSkG4 | B | Fig. 8, Table 7 | explained variance K BSkG4 (p) | 0.3141 | 0.3141 | PASS |
| B3-p-C-WS4 | B | Fig. 8, Table 7 | explained variance C WS4 (p) | 0.1476 | 0.1476 | PASS |
| B3-p-C-HFB-27 | B | Fig. 8, Table 7 | explained variance C HFB-27 (p) | -1.6646 | -1.6646 | PASS |
| B3-p-C-FRDM-2012 | B | Fig. 8, Table 7 | explained variance C FRDM-2012 (p) | -0.4053 | -0.4053 | PASS |
| B3-p-C-BSkG4 | B | Fig. 8, Table 7 | explained variance C BSkG4 (p) | -1.0558 | -1.0558 | PASS |
| B4-n-odd | B | Fig. 6, Table 5 | pairing-law fit n odd | c=2.991 MeV a=0.192 b=7.89 | c=2.991 MeV a=0.192 b=7.89 | PASS |
| B4-n-even | B | Fig. 6, Table 5 | pairing-law fit n even | c=7.265 MeV a=0.340 b=6.70 | c=7.265 MeV a=0.340 b=6.70 | PASS |
| B4-p-odd | B | Fig. 6, Table 5 | pairing-law fit p odd | c=2.894 MeV a=0.206 b=7.05 | c=2.894 MeV a=0.206 b=7.05 | PASS |
| B4-p-even | B | Fig. 6, Table 5 | pairing-law fit p even | c=13.403 MeV a=0.448 b=1.67 | c=13.403 MeV a=0.448 b=1.67 | PASS |
| B5-d-1 | B | Fig. 10 | chart-average C_Delta at d=-1 | -343.9 (n=29) | -343.9 (n=29) | PASS |
| B5-d0 | B | Fig. 10 | chart-average C_Delta at d=0 | -232.5 (n=29) | -232.5 (n=29) | PASS |
| B5-d1 | B | Fig. 10 | chart-average C_Delta at d=1 | -236.2 (n=29) | -236.2 (n=29) | PASS |
| B5-d2 | B | Fig. 10 | chart-average C_Delta at d=2 | -277.6 (n=26) | -277.6 (n=26) | PASS |
| B5-d4 | B | Fig. 10 | chart-average C_Delta at d=4 | -315.0 (n=27) | -315.0 (n=27) | PASS |
| B6-Sb83 | B | Fig. 10, Table 8, Table 9 | C_Delta(Sb, N=83) | -395.43 +- 4.02 keV | -395.43 keV | PASS |
| B6-Sb84 | B | Fig. 10, Table 8, Table 9 | C_Delta(Sb, N=84) | -367.73 +- 4.78 keV | -367.72 keV | PASS |
| B6-Bi127 | B | Fig. 10, Table 8, Table 9 | C_Delta(Bi, N=127) | -409.40 +- 3.20 keV | -409.40 keV | PASS |
| B6-Bi132 | B | Fig. 10, Table 8, Table 9 | C_Delta(Bi, N=132) | -112.15 +- 16.15 keV | -112.15 keV | PASS |
| B7 | B | Fig. 12, Table 10 | top-5 neutron consensus misses and the number of neutron windows with min\|z\| > 2 | [(20, 27), (21, 27), (37, 50), (20, 29), (48, 80)]; 4 above 2 | [(20, 27), (21, 27), (37, 50), (20, 29), (48, 80)]; 4 above 2 (max 2.625) | PASS |
| B8 | B | Fig. 9 | Spearman K-Abar (neutrons) | -0.3294 (n=1417) | -0.3294 (n=1417) | PASS |
| C1-WS4 | C | Table 2 | WS4 mass rms vs the analysed edition is consistent with the published value | 295 keV on 2457 AME2020 masses [RIPL-4 readme]; 298 keV on 2353 AME2012 [Wang 2014] | 295 keV | PASS |
| C1-FRDM-2012 | C | Table 2 | FRDM-2012 mass rms vs the analysed edition is consistent with the published value | 559.5 keV on 2149 AME2003 masses [Moller 2016] | 606 keV | PASS |
| C1-BSkG4 | C | Table 2 | BSkG4 mass rms vs the analysed edition is consistent with the published value | 633 keV on 2457 AME2020 masses [Grams 2025] | 633 keV | PASS |
| C1-HFB-27 | C | Table 2 | HFB-27 mass rms vs the analysed edition is consistent with the published value | 518 keV on 2457 AME2020 masses [RIPL-4 readme]; 500 keV on 2353 AME2012 [Goriely 2013] | 518 keV | PASS |
| C2-N28 | C | Fig. 7 | rise of D3 after N28 is positive for every window | all > 0 | +58, +102, +64, +72 | PASS |
| C2-N50 | C | Fig. 7 | rise of D3 after N50 is positive for every window | all > 0 | +51, +34, +35, +58 | PASS |
| C2-N82 | C | Fig. 7 | rise of D3 after N82 is positive for every window | all > 0 | +53, +60, +55, +80 | PASS |
| C2-N126 | C | Fig. 7 | rise of D3 after N126 is positive for every window | all > 0 | +23, +42, -6, -19 | NOT ROBUST |
| C2-Z28 | C | Fig. 7 | rise of D3 after Z28 is positive for every window | all > 0 | +114, +136, +74, +96 | PASS |
| C2-Z50 | C | Fig. 7 | rise of D3 after Z50 is positive for every window | all > 0 | +91, +108, +74, +75 | PASS |
| C2-Z82 | C | Fig. 7 | rise of D3 after Z82 is positive for every window | all > 0 | +74, +76, +46, +45 | PASS |
| C3 | C | Fig. 8 | K easiest and C hardest for every model and both axes, also for A>=60 | K max, C min in all 8 cases | n/WS4:K=0.70,C=-0.05; n/HFB-27:K=0.32,C=-2.70; n/FRDM-2012:K=0.55,C=-0.85; n/BSkG4:K=0.57,C=-0.44; p/WS4:K=0.58,C=-0.03; p/HFB-27:K=0.35,C=-3.02; p/FRDM-2012:K=0.45,C=-0.74; p/BSkG4:K=0.44,C=-0.46 | PASS |
| C4 | C | Fig. 9 | anticorrelation is not an artefact | same sign both parities; \|z\|>>3 vs null; synthetic ~0 | even -0.30, odd -0.35; z=-15.7; synthetic 0.002+-0.082 | PASS |
| C5-Sb | C | Fig. 10 | Sb at N=83 is among the deepest quenches at d=1 | value < chart mean -236 by >> sigma | -395.4 +- 4.0 keV; rank 3 of 29 (1 = deepest); chain values -837..-33 | PASS |
| C5-Bi | C | Fig. 10 | Bi at N=127 is among the deepest quenches at d=1 | value < chart mean -236 by >> sigma | -409.4 +- 3.2 keV; rank 2 of 29 (1 = deepest); chain values -837..-33 | PASS |
| D1 | D | Table 3, Fig. 3 | explained variances of the established filters (four models) | \|diff\| < 5e-4 | max \|diff\| 1.1e-16; D3: 2187 values with all four models (of 2201 clean); D4: 2078 values with all four models (of 2092 clean); D5: 1979 values with all four models (of 1993 clean); d2n: 2022 values with all four models (of 2036 clean); dVpn: 1915 values with all four models (of 1942 clean) | PASS |
| D2 | D | Sec. 4 | R^OES = (-1)^N R_n and K(N+1/2) = [delta_2n(N) - delta_2n(N-1)]/2 (Eq. Kdelta) on every nucleus | < 1e-6 keV | max 0.0e+00 (3086), 5.5e-12 (2970) keV | PASS |
| D3 | D | Sec. 4 | kernel cosine of K and Abar is 0 at both parities | \|cos\| < 1e-12 | 0.0e+00, 0.0e+00 | PASS |
| D4-1 | D | Table 3 | Delta3, Delta4, Delta5 return Delta for constant staggering | exact | holds | PASS |
| D4-2 | D | Table 3 | delta_2n and all new filters return 0 for constant staggering | exact | holds | PASS |
| D4-3 | D | Table 3 | R^OES and Abar return 2g, K and G return 0, for a linear slope | exact | holds | PASS |
| D4-4 | D | Table 3 | curvature leak: delta_2n -4c (even N) and 0 (odd N); K +-2c | exact | holds | PASS |
| D4-5 | D | Table 3 | kink peaks: delta_2n 1000, Delta3 250, K 250, Abar 125 keV | exact | holds | PASS |
| D4-6 | D | Table 3 | dVpn returns -a for aNZ and 0 for odd-odd eps; C_Delta 0 and +-eps | exact | holds | PASS |
| D5 | D | Sec. 4 | C_Delta and delta V_pn are uncorrelated on the data | \|rho\| < 0.05 (json -0.002, n=1749) | rho = -0.002, n = 1749 | PASS |
| D6 | D | Sec. 4 | noise ceiling of Delta3 from the mass uncertainties | 0.9978 | 0.9977 | PASS |
