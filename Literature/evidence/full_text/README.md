# Reference links and citation checks | 参考文献与引文核查

[100 sources](reference_links.csv) · [318 citation uses](claim_audit.csv) · [Excel with hyperlinks](references.xlsx) · [Bilingual context](citation_review.csv) · [Source checks](source_review.csv)

Each citation key in a grouped citation counts once. The register pairs the English and Chinese occurrences. A paper may support only part of a sentence. Excerpts are location aids. Review status applies only to the stated evidence. Candidate pages are keyword matches in the available version. Author manuscripts and preprints may differ from the journal version.

The source register groups 29 initial passage checks, 59 contextual checks and two web resources. The occurrence register adds more specific checks where available. The original passages remain unresolved for 10 sources covering 13 occurrences. These references are 5, 7, 13, 31, 49, 50, 60, 83, 84, 94. The link index includes records and abstracts where full texts were unavailable.

中英文稿共 100 项来源，318 处引文按引用键逐项对应。10 项来源涉及 13 处引文，尚未取得所需原文。检索页码仅用于定位。原始数据核对与论文论断核查分别记录。

[Exact identity checks](identities.txt) · [Python source](identities.py) · [IAEA HFB27 documentation](https://github.com/IAEA-NDS/RIPL-4/blob/9fab0be/masses/mass-hfb27.readme)

An input-table check verifies provenance. A source may supply only a method, a nuclide assignment or a measurement. A grouped citation can have distinct roles. Two publications in a group need not independently establish the full sentence.

## December 19 submission audit

The AME2026 authors report 142 newly determined masses. A separate comparison of the two mass tables finds 140 previously extrapolated and eight previously absent entries. The N,Z ≥ 8 fit excludes 9N and 18Mg. BSkG4 does not cover 28O. These three exclusions explain the 148 → 146 → 145 selections. All 148 additions match Fig. 2, with no exceptions in either direction. The reason for the text count of 142 is unknown. Run `python Literature/evidence/coverage.py` from the project root.

The LD9 AM26 Curvature row in UQ/data/history.csv gives 2.4456974617 MeV with bootstrap standard error 0.1249333399108745 MeV. The abstract and Table XXIII now use identical three-decimal precision. AME2026 Part I Table I flags the Fe-67 versus Kr-84 datum B. The evaluated ground-state spin and parity remain tentative in both editions.

## Follow-up on the 13 occurrences

[Outstanding occurrences](outstanding.csv) · [Ref. 49 erratum](https://doi.org/10.1103/PhysRevLett.95.119903) · [AME2026 calculation](n59.csv) · [Reproduction script](n59.py)

The erratum confirms extraction from the 2003 mass table. Its correction divides the plotted uncertainties by four and leaves the central values unchanged. No plotted uncertainty from that paper enters this study. For a four-pair difference divided by four, its variance scales by 1/16, including cross terms. The per-pair standard uncertainty is one half the common input uncertainty for four independent equal-precision masses. These two scaling statements refer to different denominators.

The Rinta-Antila thesis abstract independently confirms the measured zirconium range. At N = 59, the unrounded AME2026 mass excesses give −864(23), +115(9) and +641(2) keV for Zr, Mo and Ru, respectively. Parentheses denote standard uncertainties under diagonal propagation. The CSV uses keV throughout. These are current recalculations, independent of the historical article.

文献 49 的勘误明确指出，原图中的不确定度为正确值的四倍，中心值不变。本文未采用该图的不确定度。文献 31 的测量范围另由作者的学位论文摘要佐证。上述十篇文献的原文核查仍未完成。

## Changes checked against original sources

The review recovered Refs. 2, 3, 35, 47, 48, 52, 58, 59 and 63 and replaced the partial text for Ref. 1 with the complete review. Ref. 48, Eq. (6), is a four-pair difference with midpoint coordinates. The manuscript uses the per-pair convention in Ref. 51, Eq. (1). Ref. 58 defines the unit-step interaction. Ref. 85, Eq. (19), supplies the nine-point convention. The coefficient identities were tested on the full joint basis for all four parity classes.

Ref. 91 reports a steeper decline of the Ba two-neutron separation energy from N = 93. The negative gap at N = 89 concerns Sm in the present analysis. The AME2026 covariance statement now specifies the required mass-pair coverage.

The source registers are keyed to this revision. After changing TeX, recheck line-specific judgments. To rerun from the complete archive, restore the 597 project files to a directory named work next to citation_review before running the scripts.

## Evidence by occurrence

- Specific source evidence checked — 106
- Method in grouped citation — 5
- Original passage required — 13
- Evaluation scope checked — 15
- Context for shell interpretation — 3
- Regional evidence — 1
- Partial support — 1
- Evaluation provenance checked — 2
- Model identified, derived result separate — 4
- Experimental example plus inference — 3
- Mechanism in grouped citation — 2
- Convention and algebra checked — 5
- Evaluation identified, derived result separate — 60
- AME2026 row counts checked — 2
- Input file checked, derived result separate — 76
- Historical context — 1
- Six evaluated spin/parity entries checked — 1
- Calibration passage checked — 4
- Input rows checked in numbers.csv — 9
- Input status verified — 1
- Figure and table compared — 1
- Proposed extension — 1
- Web resource — 2

[Figure 10](numbers.csv) includes 18 mass excesses and standard uncertainties matched to GSI Supplementary Table 3, JYFLTRAP Table I and TITAN Table I. [Numerical anchors](anchors.txt) include AME2026 revision counts and evaluator codes. The private correspondence itself was unavailable.

The HFB-27 input table matches the IAEA repository. The original paper designates the model HFB-27* while the RIPL-4 documentation uses HFB27. The WS4, HFB-27 and FRDM(2012) Git blob identifiers are respectively `5968a64b0b7f858ac254c792e3e540d1556b6d05`, `8051750c62c3bee4f06007f162d9f8f6375a4489` and `368e2eef06110fe57a61f36ace2b0dc6145e09a8`. Model scores and intervals are calculations of this study.

Run `python index.py` in Literature/evidence/full_text with openpyxl to regenerate the links and audit from the saved CSVs and TeX. Repeating the original text searches requires legally obtained numbered text extractions for review.py and numbers.py. Full papers are excluded.

## All 100 references

|Ref.|Publication or resource|Links|Uses|Source review|
|---:|---|---|---:|---|
|1|Recent trends in the determination of nuclear masses|[DOI](https://doi.org/10.1103/RevModPhys.75.1021)|5|passage checked|
|2|High-accuracy mass spectrometry with stored ions|[DOI](https://doi.org/10.1016/j.physrep.2005.10.011)|1|passage checked|
|3|Penning-Trap Mass Measurements in Atomic and Nuclear Physics|[DOI](https://doi.org/10.1146/annurev-nucl-102711-094939) · [Record 2](https://www.annualreviews.org/content/journals/10.1146/annurev-nucl-102711-094939?crawler=true&mimetype=application%2Fpdf)|1|passage checked|
|4|Recent advances and precision measurements with the JYFLTRAP double Penning trap mass spectrometer|[Source](https://arxiv.org/abs/2611.21588) · [PDF](https://arxiv.org/pdf/2611.21588)|1|context checked|
|5|Schottky Mass Measurements of Cooled Proton-Rich Nuclei at the GSI Experimental Storage Ring|[DOI](https://doi.org/10.1103/PhysRevLett.78.4701)|1|unresolved|
|6|Masses of exotic calcium isotopes pin down nuclear forces|[DOI](https://doi.org/10.1038/nature12226) · [Record 2](https://lirias.kuleuven.be/retrieve/40aaeff3-d1df-444d-b3a0-c8a9aa733b59)|2|context checked|
|7|Experiments with Thermalized Rare Isotope Beams from Projectile Fragmentation: A Precision Mass Measurement of the Superallowed Beta Emitter 38Ca|[DOI](https://doi.org/10.1103/PhysRevLett.96.152501) · [Record 2](https://pubmed.ncbi.nlm.nih.gov/16712152/)|1|unresolved|
|8|High-Precision Mass Measurements of Neutron Deficient Silver Isotopes Probe the Robustness of the N=50 Shell Closure|[DOI](https://doi.org/10.1103/PhysRevLett.133.132503) · [PDF](https://arxiv.org/pdf/2401.07976#page=3) · [Record 3](https://jyx.jyu.fi/bitstreams/7d9048c2-0959-4ce4-85aa-4ccec25c7fe7/download)|1|passage checked|
|9|159Dy Electron-Capture: A New Candidate for Neutrino Mass Determination|[DOI](https://doi.org/10.1103/PhysRevLett.127.272301) · [Record 2](https://jyx.jyu.fi/bitstreams/1db25533-c3fc-4983-9359-6ac907e1a33a/download)|1|passage checked|
|10|Direct Mass Measurements of Short-Lived A=2Z-1 Nuclides 63Ge, 65As, 67Se, and 71Kr and Their Impact on Nucleosynthesis in the rp Process|[DOI](https://doi.org/10.1103/PhysRevLett.106.112501) · [Record 2](https://link.aps.org/accepted/10.1103/PhysRevLett.106.112501)|1|passage checked|
|11|Nuclear Structure of Dripline Nuclei Elucidated through Precision Mass Measurements of 23Si, 26P, 27,28S, and 31Ar|[DOI](https://doi.org/10.1103/PhysRevLett.133.222501) · [PDF](https://arxiv.org/pdf/2410.17701)|1|context checked|
|12|Precision Mass Measurements around 84Mo Rule Out ZrNb Cycle Formation in the Rapid Proton-Capture Process at Type I X-Ray Bursts|[DOI](https://doi.org/10.1103/2dyn-q7wp) · [PDF](https://arxiv.org/pdf/2504.12639)|1|context checked|
|13|Mass Measurements of Exotic 48-50Ar Isotopes: Probing Proton-Neutron Interaction of the Doubly Magic 52Ca and the Robustness of N=32 Subshell|[DOI](https://doi.org/10.1103/krq1-t8pr) · [Record 2](https://research.chalmers.se/en/publication/553515)|1|unresolved|
|14|The AME 2020 atomic mass evaluation (I). Evaluation of input data, and adjustment procedures|[DOI](https://doi.org/10.1088/1674-1137/abddb0) · [Record 2](https://iopscience.iop.org/article/10.1088/1674-1137/abddb0/pdf)|2|context checked|
|15|The AME 2020 atomic mass evaluation (II). Tables, graphs and references|[DOI](https://doi.org/10.1088/1674-1137/abddaf) · [Record 2](https://iopscience.iop.org/article/10.1088/1674-1137/abddaf/pdf)|10|context checked|
|16|The NUBASE2020 evaluation of nuclear physics properties |[DOI](https://doi.org/10.1088/1674-1137/abddae) · [Record 2](https://iopscience.iop.org/article/10.1088/1674-1137/abddae/pdf)|7|context checked|
|17|The AME2026 Atomic Mass Evaluation (I). Evaluation of input data and adjustment procedures|[DOI](https://doi.org/10.1088/1674-1137/aebcec) · [PDF](https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120002.pdf#page=320)|12|passage checked|
|18|The AME2026 Atomic Mass Evaluation(II). Tables, graphs, and references|[DOI](https://doi.org/10.1088/1674-1137/aebceb) · [PDF](https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120003.pdf#page=468)|43|passage checked|
|19|The NUBASE2026 Evaluation of Fundamental Nuclear Physics Properties|[DOI](https://doi.org/10.1088/1674-1137/aebced) · [PDF](https://amdc.impcas.ac.cn/masstables/Ame2026/Kondev_2026_Chinese_Phys._C_50_120001.pdf)|9|context checked|
|20|Nuclear magic numbers: New features far from stability|[DOI](https://doi.org/10.1016/j.ppnp.2008.05.001) · [Record 2](https://arxiv.org/abs/0805.2561)|2|context checked|
|21|Evolution of shell structure in exotic nuclei|[DOI](https://doi.org/10.1103/RevModPhys.92.015002) · [Record 2](https://arxiv.org/abs/1805.06501)|2|context checked|
|22|Probing the N=32 Shell Closure below the Magic Proton Number Z=20: Mass Measurements of the Exotic Isotopes 52,53K|[DOI](https://doi.org/10.1103/PhysRevLett.114.202501) · [Record 2](https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevLett.114.202501/fulltext)|1|passage checked|
|23|Masses of neutron-rich 52-54Sc and 54,56Ti nuclides: The N=32 subshell closure in scandium|[DOI](https://doi.org/10.1103/PhysRevC.99.064303) · [Record 2](https://arxiv.org/abs/1905.12577) · [PDF](https://arxiv.org/pdf/1905.12577)|1|context checked|
|24|Precision Mass Measurements of Neutron-Rich Scandium Isotopes Refine the Evolution of N=32 and N=34 Shell Closures|[DOI](https://doi.org/10.1103/PhysRevLett.126.042501) · [PDF](https://arxiv.org/pdf/2006.01302)|1|passage checked|
|25|Dawning of the N=32 Shell Closure Seen through Precision Mass Measurements of Neutron-Rich Titanium Isotopes|[DOI](https://doi.org/10.1103/PhysRevLett.120.062503) · [PDF](https://arxiv.org/pdf/1710.08537)|1|passage checked|
|26|Evolution of the N = 50 Shell Gap Energy towards Ni 78|[DOI](https://doi.org/10.1103/PhysRevLett.101.052502) · [Record 2](https://arxiv.org/abs/0806.4489)|1|passage checked|
|27|Precision Mass Measurements of Cd 129 – 131 and Their Impact on Stellar Nucleosynthesis via the Rapid Neutron Capture Process|[DOI](https://doi.org/10.1103/PhysRevLett.115.232501) · [Record 2](https://arxiv.org/abs/1512.05676)|1|context checked|
|28|First direct mass measurements of stored neutron-rich 129,130,131Cd isotopes with FRS-ESR|[DOI](https://doi.org/10.1016/j.physletb.2016.01.039) · [PDF](https://arxiv.org/pdf/1507.04470)|1|context checked|
|29|First Glimpse of the N=82 Shell Closure below Z=50 from Masses of Neutron-Rich Cadmium Isotopes and Isomers|[DOI](https://doi.org/10.1103/PhysRevLett.124.092502) · [Record 2](https://arxiv.org/abs/2001.05075)|2|context checked|
|30|Precision masses of neutron-rich platinum and gold nuclei reveal enhanced N=126 shell strength below doubly-magic 208Pb|[Source](https://arxiv.org/abs/2607.10894) · [PDF](https://arxiv.org/pdf/2607.10894)|5|passage checked|
|31|Direct mass measurements of neutron-rich zirconium isotopes up to 104Zr|[DOI](https://doi.org/10.1103/PhysRevC.70.011301)|1|unresolved|
|32|Extending the low-Z border of the A=100 region of deformation with precision mass spectrometry of 96-98Kr|[DOI](https://doi.org/10.1103/dhbh-12sc) · [PDF](https://arxiv.org/pdf/2509.05538)|1|context checked|
|33|The Z=82 shell closure in neutron-deficient Pb isotopes|[Source](https://arxiv.org/abs/nucl-th/0110057) · [DOI](https://doi.org/10.1140/epja/i2001-10024-8) · [PDF](https://arxiv.org/pdf/nucl-th/0110057)|1|context checked|
|34|Direct mapping of nuclear shell effects in the heaviest elements|[DOI](https://doi.org/10.1126/science.1225636) · [PDF](https://arxiv.org/pdf/1406.6477)|1|context checked|
|35|New mass relations and two- and four-nucleon correlations|[DOI](https://doi.org/10.1016/0375-9474%2884%2990116-7)|2|passage checked|
|36|Pairing gaps from nuclear mean-field models|[DOI](https://doi.org/10.1007/s10050-000-4504-z) · [Record 2](https://arxiv.org/abs/nucl-th/0005028)|7|context checked|
|37|Odd-Even Staggering of Nuclear Masses: Pairing or Shape Effect?|[DOI](https://doi.org/10.1103/PhysRevLett.81.3599) · [Record 2](https://arxiv.org/abs/nucl-th/9804060)|9|context checked|
|38|Odd-even staggering of binding energies as a consequence of pairing and mean-field effects|[DOI](https://doi.org/10.1103/PhysRevC.63.024308) · [Record 2](https://arxiv.org/abs/nucl-th/0003019)|7|context checked|
|39|Pairing correlations. Part 2. Microscopic analysis of odd-even mass staggering in nuclei|[DOI](https://doi.org/10.1103/PhysRevC.65.014311) · [Record 2](https://arxiv.org/abs/nucl-th/0105050)|1|context checked|
|40|Empirical pairing gaps, shell effects, and di-neutron spatial correlation in neutron-rich nuclei|[DOI](https://doi.org/10.1016/j.nuclphysa.2015.04.010) · [Record 2](https://arxiv.org/abs/1508.01946)|2|context checked|
|41|Isospin Dependence in the Odd-Even Staggering of Nuclear Binding Energies|[DOI](https://doi.org/10.1103/PhysRevLett.95.042501) · [Record 2](https://arxiv.org/abs/nucl-th/0508003)|2|context checked|
|42|Odd-even mass differences from self-consistent mean field theory|[DOI](https://doi.org/10.1103/PhysRevC.79.034306) · [Record 2](https://arxiv.org/abs/0812.0747)|2|context checked|
|43|Global phenomenological descriptions of nuclear odd-even mass staggering|[DOI](https://doi.org/10.1103/PhysRevC.88.064329) · [Record 2](https://arxiv.org/abs/1408.6166)|3|context checked|
|44|Precision Mass Measurements beyond 132Sn: Anomalous Behavior of Odd-Even Staggering of Binding Energies|[DOI](https://doi.org/10.1103/PhysRevLett.109.032501) · [Record 2](https://arxiv.org/abs/1203.0958)|2|context checked|
|45|Behavior of odd-even mass staggering around 132Sn|[DOI](https://doi.org/10.1103/PhysRevC.88.041304) · [Record 2](https://arxiv.org/abs/1307.5743)|1|context checked|
|46|Precision Mass Measurements on Neutron-Rich Rare-Earth Isotopes at JYFLTRAP: Reduced Neutron Pairing and Implications for r -Process Calculations|[DOI](https://doi.org/10.1103/PhysRevLett.120.262701) · [Record 2](https://arxiv.org/abs/1801.08940)|1|context checked|
|47|Is there neutron-proton pairing in medium heavy nuclei?|[DOI](https://doi.org/10.1016/0370-2693%2884%2991068-2)|2|passage checked|
|48|Empirical proton-neutron interaction energies. Linearity and saturation phenomena|[DOI](https://doi.org/10.1016/0370-2693%2889%2991273-2)|5|passage checked|
|49|Proton-Neutron Interactions and the New Atomic Masses|[DOI](https://doi.org/10.1103/PhysRevLett.94.092501) · [DOI](https://doi.org/10.1103/PhysRevLett.95.119903) · [PDF](https://journals.aps.org/prl/pdf/10.1103/PhysRevLett.95.119903)|2|unresolved|
|50|Valence proton-neutron interactions throughout the mass surface|[DOI](https://doi.org/10.1103/PhysRevC.73.034315)|2|unresolved|
|51|Empirical Proton-Neutron Interactions and Nuclear Density Functional Theory: Global, Regional, and Local Comparisons|[DOI](https://doi.org/10.1103/PhysRevLett.98.132502) · [Record 2](https://arxiv.org/abs/nucl-th/0611047)|2|context checked|
|52|Test of Wigner's Spin-Isospin Symmetry from Double Binding Energy Differences|[DOI](https://doi.org/10.1103/PhysRevLett.74.4607)|2|passage checked|
|53|On the origin of the Wigner energy|[DOI](https://doi.org/10.1016/S0370-2693%2897%2900711-9) · [Record 2](https://arxiv.org/abs/nucl-th/9702054)|2|context checked|
|54|Double binding energy differences: Mean-field or pairing effect?|[DOI](https://doi.org/10.1016/j.physletb.2012.10.011) · [Record 2](https://arxiv.org/abs/1210.2702)|1|context checked|
|55|Abnormal Bifurcation of the Double Binding Energy Differences and Proton-Neutron Pairing: Nuclei Close to N = Z Line from Ni to Rb|[DOI](https://doi.org/10.1103/PhysRevLett.132.232501) · [Record 2](https://arxiv.org/abs/2401.11426)|1|context checked|
|56|Mass measurements of As, Se, and Br nuclei, and their implication on the proton-neutron interaction strength toward the N=Z line|[DOI](https://doi.org/10.1103/PhysRevC.103.034319) · [Record 2](https://arxiv.org/abs/2011.13288)|1|context checked|
|57|Mass measurements of 179-184Yb identify an anomalous proton-neutron interaction|[Source](https://arxiv.org/abs/2603.08908) · [PDF](https://arxiv.org/pdf/2603.08908)|1|context checked|
|58|Odd-even staggering in the neutron-proton interaction and nuclear mass models|[DOI](https://doi.org/10.1103/PhysRevC.91.024314)|3|passage checked|
|59|New Nuclidic Mass Relationship|[DOI](https://doi.org/10.1103/PhysRevLett.16.197)|1|passage checked|
|60|Set of Nuclear-Mass Relations and a Resultant Mass Table|[DOI](https://doi.org/10.1103/RevModPhys.41.S1)|1|unresolved|
|61|Nuclear Masses Set Bounds on Quantum Chaos|[DOI](https://doi.org/10.1103/PhysRevLett.94.102501) · [Record 2](https://arxiv.org/abs/nucl-th/0502038)|1|context checked|
|62|Surface diffuseness correction in global mass formula|[DOI](https://doi.org/10.1016/j.physletb.2014.05.049) · [Record 2](https://arxiv.org/abs/1405.2616) · [Data](https://github.com/IAEA-NDS/RIPL-4/blob/9fab0be/masses/mass-ws4.dat)|21|passage checked|
|63|Hartree-Fock-Bogoliubov nuclear mass model with 0.50 MeV accuracy based on standard forms of Skyrme and pairing functionals|[DOI](https://doi.org/10.1103/PhysRevC.88.061302) · [Record 2](https://github.com/IAEA-NDS/RIPL-4/blob/9fab0be/masses/mass-hfb27.readme) · [Data](https://github.com/IAEA-NDS/RIPL-4/blob/9fab0be/masses/mass-hfb27.dat)|21|passage checked|
|64|Nuclear ground-state masses and deformations: FRDM(2012)|[DOI](https://doi.org/10.1016/j.adt.2015.10.002) · [Record 2](https://arxiv.org/abs/1508.06294) · [Data](https://github.com/IAEA-NDS/RIPL-4/blob/9fab0be/masses/mass-frdm12.dat)|21|context checked|
|65|Skyrme–Hartree–Fock–Bogoliubov mass models on a 3D mesh: IV. Improved description of the isospin dependence of pairing|[DOI](https://doi.org/10.1140/epja/s10050-025-01503-x) · [Record 2](https://arxiv.org/abs/2411.08007)|21|context checked|
|66|Skyrme-Hartree-Fock-Bogoliubov mass models on a 3D mesh: V. The N2LO extension of the Skyrme EDF|[DOI](https://doi.org/10.1016/j.physletb.2026.140590) · [Record 2](https://arxiv.org/abs/2601.05968)|2|context checked|
|67|Detailed illustration of the accuracy of currently used nuclear-mass models|[DOI](https://doi.org/10.1016/j.adt.2017.05.001) · [Record 2](https://arxiv.org/abs/1903.00886)|1|context checked|
|68|Benchmarking nuclear energy density functionals with new mass data|[DOI](https://doi.org/10.1007/s41365-025-01821-1) · [Record 2](https://arxiv.org/abs/2505.09914)|1|context checked|
|69|Bayesian approach to model-based extrapolation of nuclear observables|[DOI](https://doi.org/10.1103/PhysRevC.98.034318) · [Record 2](https://arxiv.org/abs/1806.00552)|1|context checked|
|70|Neutron Drip Line in the Ca Region from Bayesian Model Averaging|[DOI](https://doi.org/10.1103/PhysRevLett.122.062502) · [Record 2](https://arxiv.org/abs/1901.07632)|1|context checked|
|71|Quantified limits of the nuclear landscape|[DOI](https://doi.org/10.1103/PhysRevC.101.044307) · [Record 2](https://arxiv.org/abs/2001.05924)|1|context checked|
|72|Improved radial basis function approach with odd-even corrections|[DOI](https://doi.org/10.1103/PhysRevC.94.054315) · [Record 2](https://arxiv.org/abs/1607.02075)|1|context checked|
|73|Nuclear mass predictions based on Bayesian neural network approach with pairing and shell effects|[DOI](https://doi.org/10.1016/j.physletb.2018.01.002) · [Record 2](https://arxiv.org/abs/1801.04411)|1|context checked|
|74|Nuclear masses learned from a probabilistic neural network|[DOI](https://doi.org/10.1103/PhysRevC.106.014305) · [Record 2](https://arxiv.org/abs/2201.00676)|1|context checked|
|75|Physically interpretable machine learning for nuclear masses|[DOI](https://doi.org/10.1103/PhysRevC.106.L021301) · [Record 2](https://arxiv.org/abs/2203.10594)|1|context checked|
|76|Principal components of nuclear mass models|[DOI](https://doi.org/10.1007/s11433-023-2342-4) · [Record 2](https://arxiv.org/abs/2405.15487)|1|context checked|
|77|Spin-trap isomers in deformed, odd-odd nuclei in the light rare-earth region near N=98|[DOI](https://doi.org/10.1103/PhysRevC.102.011303) · [Record 2](https://par.nsf.gov/servlets/purl/10274521)|1|passage checked|
|78|Long-sought isomer turns out to be the ground state of 76Cu|[DOI](https://doi.org/10.1016/j.physletb.2024.138663) · [Record 2](https://arxiv.org/abs/2401.14018)|1|context checked|
|79|Odd-odd neutron-rich rhodium isotopes studied with the double Penning trap JYFLTRAP|[DOI](https://doi.org/10.1103/PhysRevC.107.014306) · [Record 2](https://arxiv.org/abs/2210.10674)|1|context checked|
|80|Penning-trap mass measurements of exotic rubidium and gold isotopes for a mean-field study of pairing and quadrupole correlations|[Source](https://theses.hal.science/tel-01093204) · [Record 2](https://theses.hal.science/tel-01093204/document)|1|context checked|
|81|Prominent Bump in the Two-Neutron Separation Energies of Neutron-Rich Lanthanum Isotopes Revealed by High-Precision Mass Spectrometry|[DOI](https://doi.org/10.1103/PhysRevLett.134.042501) · [Record 2](https://jyx.jyu.fi/bitstreams/1d98a831-6f7e-451b-aeff-269f5388cee5/download)|1|context checked|
|82|Zur Theorie der Kernmassen|[DOI](https://doi.org/10.1007/BF01337700) · [PDF](https://www.nssp.uni-saarland.de/lehre/Vorlesung/Kernphysik_SS19/History/Papers/Weizsaecker_Kernmassen.pdf)|2|context checked|
|83|Nuclear Structure, Vol. I. Single-Particle Motion|[Source](https://cir.nii.ac.jp/crid/1971712334830817292)|2|unresolved|
|84|The Nuclear Many-Body Problem|[DOI](https://doi.org/10.1007/978-3-642-61852-9)|1|unresolved|
|85|Empirical pairing gaps and neutron-proton correlations|[DOI](https://doi.org/10.1088/1674-1137/43/1/014104) · [PDF](https://arxiv.org/pdf/1810.11210)|1|context checked|
|86|The NUBASE2016 evaluation of nuclear properties|[DOI](https://doi.org/10.1088/1674-1137/41/3/030001) · [PDF](https://hepnp.ihep.ac.cn/fileZGWLC/journal/article/zgwlc/2017/3/PDF/20170301.pdf)|3|context checked|
|87|Bootstrap Methods: Another Look at the Jackknife|[DOI](https://doi.org/10.1214/aos/1176344552) · [PDF](https://blogs.helsinki.fi/bk-club/files/2012/05/Efron_Bootstrap_AS1979.pdf)|1|context checked|
|88|Shape coexistence in atomic nuclei|[DOI](https://doi.org/10.1103/RevModPhys.83.1467) · [PDF](https://eclass.uoa.gr/modules/document/file.php/PHYS221/%CE%94%CE%B9%CE%B1%CE%BB%CE%AD%CE%BE%CE%B5%CE%B9%CF%82-%CE%98%CE%9C/heyde2011.pdf)|1|passage checked|
|89|Characterization of the shape-staggering effect in mercury nuclei|[DOI](https://doi.org/10.1038/s41567-018-0292-8) · [Record 2](https://lirias.kuleuven.be/retrieve/8a11fb37-7091-4b93-aeb0-155d952cb665)|1|context checked|
|90|Interplay between Nuclear Shell Structure and Pairing around Doubly Magic 132Sn|[Source](https://arxiv.org/abs/2607.05647) · [PDF](https://arxiv.org/pdf/2607.05647)|1|passage checked|
|91|Probing the evolution of deformation beyond N=90 and the astrophysical r-process through high-precision mass measurements of neutron-rich 146–151Ba|[Source](https://arxiv.org/abs/2612.07157) · [PDF](https://arxiv.org/pdf/2612.07157)|4|passage checked|
|92|TITAN mass measurements of neutron-rich Cs, Ba and r-process lanthanide abundances|[Source](https://arxiv.org/abs/2608.05476) · [PDF](https://arxiv.org/pdf/2608.05476)|3|passage checked|
|93|Nuclear Physics A. Stationary States of Nuclei|[DOI](https://doi.org/10.1103/RevModPhys.8.82) · [Record 2](https://authors.library.caltech.edu/records/j7q0n-yw416)|1|context checked|
|94|Nuclear masses and deformations|[DOI](https://doi.org/10.1016/0029-5582%2866%2990639-0)|1|unresolved|
|95|On the coefficients of the liquid drop model mass formulae and nuclear radii|[DOI](https://doi.org/10.1016/j.nuclphysa.2008.04.002) · [PDF](https://arxiv.org/pdf/0804.1873)|1|context checked|
|96|Equation of state for nuclear matter with correlations and clustering|[PDF](https://events.ift.uni.wroc.pl/event/68/sessions/30/attachments/111/175/Roepke3Karpacz2021.pdf)|1|passage checked|
|97|The semi-empirical mass formula|[PDF](https://www.pp.rhul.ac.uk/~ptd/TEACHING/PH2510/nuclear-2-d.pdf)|1|passage checked|
|98|Coefficients and terms of the liquid drop model and mass formula|[DOI](https://doi.org/10.1103/PhysRevC.73.067302) · [Record 2](https://arxiv.org/abs/nucl-th/0608064) · [PDF](https://arxiv.org/pdf/nucl-th/0608064)|1|passage checked|
|99|Reference Input Parameter Library RIPL-4|[Source](https://github.com/IAEA-NDS/RIPL-4)|1|web resource|
|100|Chart of Nuclides and Periodic Table|[Source](https://users.jyu.fi/~zgexy/CoN_PT/)|1|web resource|
