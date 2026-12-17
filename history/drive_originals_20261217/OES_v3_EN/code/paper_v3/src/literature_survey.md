# Literature survey: linear mass filters (OES, S2n curvature, δV_pn, odd-nucleon quenching)

Compiled 2026-12-17 for `paper_v3`. Companion BibTeX file: `literature.bib` (verified items only).

## How this list was made and what "verified" means

- **Discovery:** 42 `WebSearch` calls (all "standard" except one "extended"), plus about 10 keyword
  queries to the INSPIRE-HEP REST API (thesis and author lookups). No discovery searches were run after
  that.
- **Verification:** each bibliographic field below was read from one of these:
  - an INSPIRE-HEP API record, fetched by DOI, arXiv number or author query. The record number is given
    as `INSPIRE <id>`, and the record is at `https://inspirehep.net/literature/<id>`;
  - the publisher page (IOPscience for the AME2026, NUBASE2026 and CPC 2025 items);
  - the arXiv abstract page;
  - a university or institutional repository page, or the thesis PDF itself.

  The exact source is named in each entry.
- **Description tags:**
  - `[A]`: the abstract was read during verification, and the description follows it.
  - `[R]`: the description comes from the verified title and record plus standard knowledge of the
    paper. Check it against the full text before quoting a specific claim.
- **Diacritics:** author names follow INSPIRE, with diacritics restored where the paper already uses them
  (Satuła, Möller, Knöbel).
- **Paper notation:** Δ3 = Δ⁽³⁾; R_n = S2n(N) − [S2n(N−1)+S2n(N+1)]/2; R^OES = Δ3(N) − Δ3(N−2); K =
  OES-free shell curvature; A_b = curvature-free OES gradient; G = curvature of Δ3; C_Δ = odd-nucleon
  quenching (mixed fourth difference).

### Cross-check of the references already in `en_back.tex`

These existing `\bibitem`s were checked against INSPIRE or the publisher and **agree** in authors,
journal, volume, page or article number, and year:

Jensen1984, Bender2000, Zhang1989, Lunney2003, AME2026a, AME2026b, NUBASE2026, Wang2021 (AME2020 II),
Kondev2021 (NUBASE2020), Satula1998, Dobaczewski2001, WS4, HFB27, FRDM2012, BSkG4, Orford2020,
Beliuskina2024, Atanasov2015, Knobel2016, Manea2020.

Notes on these:
1. Jensen1984 spans pp. 393–418. HFB-27 is listed by INSPIRE as article 061302, without "(R)".
2. AME2020 Part I (Huang et al., CPC 45, 030002) is **not** cited, although Part II is. Add it.
3. The text says AME2016 values enter "through NUBASE2016", but NUBASE2016 has no citation. The verified
   NUBASE2016 reference is Audi2017, below. The AME2016 papers themselves could not be verified; see the
   unverified list.
4. The publisher typesets the AME2026 titles as "The Ame2026 Atomic Mass Evaluation (I)/(II)".
5. BSkG5 (arXiv:2601.05968) was **not** verified here.

---

## 1. Odd–even staggering and pairing gaps from masses

**1.1 Satula1998 [A].** W. Satuła, J. Dobaczewski, W. Nazarewicz, "Odd-even staggering of nuclear masses:
pairing or shape effect?", *Phys. Rev. Lett.* **81**, 3599–3602 (1998).
- DOI 10.1103/PhysRevLett.81.3599; arXiv:nucl-th/9804060.
- Verified: INSPIRE 469566 and https://arxiv.org/abs/nucl-th/9804060.
- *What:* In light and medium-mass nuclei, the OES has two comparable components: pairing, and the
  deformed mean field (a Jahn–Teller-like shape effect, compared with metal clusters and grains).
- *Relation:* This is the basis for the paper's reading of the odd-/even-N parity split of Δ3. The
  curvature-free gradient A_b and the Δ3 curvature G separate the two parts with no model, and do so
  across the whole chart.

**1.2 Dobaczewski2001 [A].** J. Dobaczewski, P. Magierski, W. Nazarewicz, et al. (5 authors), "Odd-even
staggering of binding energies as a consequence of pairing and mean-field effects", *Phys. Rev. C*
**63**, 024308 (2001).
- DOI 10.1103/PhysRevC.63.024308; arXiv:nucl-th/0003019.
- Verified: INSPIRE 524794 and arXiv abstract.
- *What:* Separates the pairing and mean-field contributions to the OES. It introduces binding-energy
  "filters" that estimate the pairing strength and the effective single-particle spacing, and tests them
  on exactly solvable Hamiltonians in the weak- and strong-pairing limits.
- *Relation:* The closest methodological ancestor. The paper adds exact kernels, frequency responses and
  uncertainty propagation, and applies the filters to a whole mass evaluation and to four global models.

**1.3 Bender2000 [A].** M. Bender, K. Rutz, P.-G. Reinhard, J. A. Maruhn, "Pairing gaps from nuclear
mean-field models", *Eur. Phys. J. A* **8**, 59–75 (2000).
- DOI 10.1007/s10050-000-4504-z; arXiv:nucl-th/0005028.
- Verified: INSPIRE 527072 and arXiv abstract.
- *What:* Compares the 3-, 4- and 5-point mass-difference gaps with averaged pairing-potential matrix
  elements and with quasiparticle energies. The 5-point formula is the most robust; the other measures
  differ from it by up to about 30% in some nuclei.
- *Relation:* The paper's frequency-response analysis of the 3-, 4- and 5-point kernels explains this
  ranking as a trade-off: suppressing curvature leakage costs resolution.

**1.4 Duguet2002a [R].** T. Duguet, P. Bonche, P.-H. Heenen, J. Meyer, "Pairing correlations. Part 1.
Description of odd nuclei in mean field theories" (INSPIRE title), *Phys. Rev. C* **65**, 014310 (2002).
- DOI 10.1103/PhysRevC.65.014310; arXiv:nucl-th/0105049.
- Verified: INSPIRE 556990.
- *What:* Self-consistent treatment of odd nuclei (blocking, broken time-reversal symmetry) in
  Skyrme-HFB.
- *Relation:* The odd-A blocking and polarisation described here control how models reproduce C_Δ, the
  quantity the four models get worst.

**1.5 Duguet2002b [R].** T. Duguet, P. Bonche, P.-H. Heenen, J. Meyer, "Pairing correlations. Part 2.
Microscopic analysis of odd-even mass staggering in nuclei" (INSPIRE title), *Phys. Rev. C* **65**,
014311 (2002).
- DOI 10.1103/PhysRevC.65.014311; arXiv:nucl-th/0105050.
- Verified: INSPIRE 556991.
- *What:* A microscopic (Skyrme-HFB) analysis of which finite-difference OES formulas track the pairing
  gap, and of the mean-field and polarisation contributions to them.
- *Relation:* Supports the use of odd-centred Δ3 as the pairing-dominated quantity and even-centred Δ3 as
  mixed. The identity R^OES = Δ3(N) − Δ3(N−2) makes that mixing explicit.

**1.6 Jensen1984 [R].** A. S. Jensen, P. G. Hansen, B. Jonson, "New mass relations and two- and
four-nucleon correlations", *Nucl. Phys. A* **431**, 393–418 (1984).
- DOI 10.1016/0375-9474(84)90116-7.
- Verified: INSPIRE 1450542.
- *What:* Proposes finite-difference mass relations that isolate two-nucleon (pairing) and four-nucleon
  correlation energies, and studies their systematics.
- *Relation:* The classic precursor of linear mass filters. The paper's mixed fourth difference C_Δ is a
  four-nucleon-type combination on a unit-step stencil.

**1.7 Litvinov2005 [R].** Yu. A. Litvinov, T. J. Bürvenich, H. Geissel, et al., "Isospin dependence in
the odd-even staggering of nuclear binding energies", *Phys. Rev. Lett.* **95**, 042501 (2005).
- DOI 10.1103/PhysRevLett.95.042501; arXiv:nucl-th/0508003.
- Verified: INSPIRE 688875.
- *What:* Uses new storage-ring (GSI ESR) mass data to quantify how the OES depends on isospin, and
  compares the result with mean-field calculations.
- *Relation:* The isospin dependence of Δ3 is the background against which the paper's post-closure
  rises and odd-proton quenches are measured.

**1.8 Bertsch2009 [R].** G. F. Bertsch, C. A. Bertulani, W. Nazarewicz, et al. (5 authors), "Odd-even
mass differences from self-consistent mean field theory", *Phys. Rev. C* **79**, 034306 (2009).
- DOI 10.1103/PhysRevC.79.034306; arXiv:0812.0747.
- Verified: INSPIRE 804249.
- *What:* A global HFB survey of three-point OES with different pairing functionals, compared with
  experiment.
- *Relation:* A global model benchmark on one filter. The paper extends this to a hierarchy of filters
  and finds that models do best on shell curvature and worst on the odd-nucleon contrast.

**1.9 Hove2013 [A].** D. Hove, A. S. Jensen, K. Riisager, "Global phenomenological descriptions of
nuclear odd-even mass staggering", *Phys. Rev. C* **88**, 064329 (2013).
- DOI 10.1103/PhysRevC.88.064329; arXiv:1408.6166.
- Verified: INSPIRE 1312404 and arXiv abstract.
- *What:* A new OES parametrisation in which the staggering depends on neutron excess within
  shell-defined regions, with a clear change at Z=50. Separate odd and even fits are combined into one
  global expression, which beats two-term A⁻¹ forms.
- *Relation:* The region-by-region isospin dependence matches the paper's finding that Δ3 changes
  systematically across closures. The paper measures the change directly instead of fitting it.

**1.10 Changizi2015 [A].** S. A. Changizi, C. Qi, R. Wyss, "Empirical pairing gaps, shell effects, and
di-neutron spatial correlation in neutron-rich nuclei", *Nucl. Phys. A* **940**, 210–226 (2015).
- DOI 10.1016/j.nuclphysa.2015.04.010; arXiv:1508.01946.
- Verified: INSPIRE 1372670 and arXiv abstract.
- *What:* Compares four OES formulas using shell-model, seniority and Skyrme-HFB calculations. The simple
  three-point Δ_C⁽³⁾(N) is the best measure of neutron pairing in even-N nuclei: it largely removes
  mean-field and shell effects and is less affected by the Wigner term near N=Z.
- *Relation:* Directly relevant to the paper's choice of Δ3 centring. The paper quantifies the
  remaining shell contamination through K and R^OES.

**1.11 Hakala2012 [A].** J. Hakala, J. Dobaczewski, D. Gorelov, et al. (15 authors), "Precision mass
measurements beyond ¹³²Sn: anomalous behaviour of odd-even staggering of binding energies", *Phys. Rev.
Lett.* **109**, 032501 (2012).
- DOI 10.1103/PhysRevLett.109.032501; arXiv:1203.0958.
- Verified: INSPIRE 1092785 and arXiv abstract. Also in JYX: https://jyx.jyu.fi/handle/123456789/48621.
- *What:* JYFLTRAP masses of neutron-rich Cd, In, Sn, Sb and Te, four of them measured for the first
  time. The neutron OES drops sharply across N=82 in Sn, and no model of the time explained how this
  quenching depends on Z.
- *Relation:* The direct precedent for the paper's deep odd-proton quench of Δ3_n just beyond ¹³²Sn. C_Δ
  expresses that Z-dependence as one mixed fourth difference, and with AME2026 the same effect now
  appears in Sb as well as in Bi beyond ²⁰⁸Pb.

**1.12 Coraggio2013 [A].** L. Coraggio, A. Covello, A. Gargano, N. Itaco, "Behavior of odd-even mass
staggering around ¹³²Sn", *Phys. Rev. C* **88**, 041304 (2013).
- DOI 10.1103/PhysRevC.88.041304; arXiv:1307.5743.
- Verified: INSPIRE 1243923 and arXiv abstract.
- *What:* Shell-model calculations with low-momentum interactions derived from CD-Bonn reproduce the
  measured OES trend across N=82.
- *Relation:* A microscopic, non-global explanation of the ¹³²Sn quench. The paper's new Sb values are a
  test that such calculations could take on next.

**1.13 Hao2025 [R].** T. V. Nhan Hao, N. N. Bao Nguyen, D. Quang Tam, et al. (6 authors), "Odd-even mass
differences of well and rigidly deformed nuclei in the rare earth region: Test of a newly proposed fit
for average pairing matrix elements", *Chin. Phys. C* **49**, 034101 (2025).
- DOI 10.1088/1674-1137/ad8bb1; arXiv:2406.10783.
- Verified: IOPscience article page and INSPIRE 2799220.
- *What:* A Hartree–Fock-plus-BCS test against rare-earth OES of pairing matrix elements derived from
  averaged single-particle level densities. Its accuracy is comparable to a direct fit.
- *Relation:* A recent rare-earth OES benchmark in the region of the paper's ¹⁶²Tb case and of the
  shape-transition anticorrelation between K and A_b.

**1.14 Nishimura2026 [A].** D. Nishimura, T. Hasegawa, R. Prajapat, "Quantifying the nuclear mass
staggering behind the absence of stable isotopes of technetium and promethium", arXiv:2607.29081
[nucl-th] (2026).
- Preprint, v2 dated 3 Dec 2026, no journal reference.
- Verified: https://arxiv.org/abs/2607.29081 and INSPIRE 3185202.
- *What:* Finds the lowest-mass isobar for odd A from 17 to 209 using three-point mass parabolas and a
  five-point decomposition into a smooth trend plus odd-Z/odd-N staggering. The staggering shifts isobar
  mass differences by a few hundred keV near Tc and Pm.
- *Relation:* A very recent use of three- and five-point decompositions along isobars. It complements
  the paper's isotopic and isotonic kernels and shows that OES terms of a few hundred keV have
  observable consequences.

*Further verified items in this category (lower priority):*
- **Friedman2009.** W. A. Friedman, G. F. Bertsch, "Whence the odd-even staggering in nuclear binding?",
  *Eur. Phys. J. A* **41**, 109–113 (2009). DOI 10.1140/epja/i2009-10773-x; arXiv:0812.2006; INSPIRE
  810092. [R] Analyses what drives the OES beyond pairing.
- **Chen2015.** W. J. Chen, C. A. Bertulani, F. R. Xu, Y. N. Zhang, "Odd-even mass staggering with
  Skyrme-Hartree-Fock-Bogoliubov theory", *Phys. Rev. C* **91**, 047303 (2015).
  DOI 10.1103/PhysRevC.91.047303; arXiv:1503.03994; INSPIRE 1352151. [R]

---

## 2. Proton–neutron interaction indicators (δV_pn) and odd–odd differences

**2.1 Zhang1989 [R].** J.-Y. Zhang, R. F. Casten, D. S. Brenner, "Empirical proton-neutron interaction
energies. Linearity and saturation phenomena", *Phys. Lett. B* **227**, 1–5 (1989).
- DOI 10.1016/0370-2693(89)91273-2.
- Verified: INSPIRE 901338.
- *What:* Defines the empirical δV_pn as a double difference of binding energies in steps of two, and
  maps its linearity and saturation behaviour.
- *Relation:* The paper's C_Δ is a unit-step mixed fourth difference. It probes the same proton–neutron
  coupling, but on the odd–even scale instead of the two-step δV_pn stencil (see `en_identities.tex`).

**2.2 VanIsacker1995 [R].** P. Van Isacker, D. D. Warner, D. S. Brenner, "A test of Wigner's spin-isospin
symmetry from double binding energy differences", *Phys. Rev. Lett.* **74**, 4607–4610 (1995).
- DOI 10.1103/PhysRevLett.74.4607.
- Verified: INSPIRE 39702.
- *What:* Uses double binding-energy differences to test Wigner's SU(4) symmetry, including the enhanced
  N=Z values.
- *Relation:* Gives the Wigner-energy context for the paper's N−Z=0 and N−Z=2 outliers (two of the three
  new AME2026 departures are at N−Z=2).

**2.3 Cakirli2005 [R].** R. B. Cakirli, D. S. Brenner, R. F. Casten, E. A. Millman, "Proton-neutron
interactions and the new atomic masses", *Phys. Rev. Lett.* **94**, 092501 (2005).
- DOI 10.1103/PhysRevLett.94.092501.
- Verified: INSPIRE 707650.
- *What:* Updates the δV_pn systematics with the then-new mass evaluation and interprets them through the
  overlap of valence orbits.
- *Relation:* A precedent for re-running a mass filter on a new AME edition, as the paper does for
  2016 → 2020 → 2026.

**2.4 Brenner2006 [R].** D. S. Brenner, R. B. Cakirli, R. F. Casten, "Valence proton-neutron interactions
throughout the mass surface", *Phys. Rev. C* **73**, 034315 (2006).
- DOI 10.1103/PhysRevC.73.034315.
- Verified: INSPIRE 713128.
- *What:* A chart-wide δV_pn survey covering even-even, odd-A and odd-odd nuclei.
- *Relation:* A chart-wide map of a double difference. The paper does the same for K, A_b, G and C_Δ,
  and adds bootstrap uncertainties.

**2.5 Stoitsov2007 [A].** M. Stoitsov, R. B. Cakirli, R. F. Casten, W. Nazarewicz, W. Satuła, "Empirical
proton-neutron interactions and nuclear density functional theory: Global, regional and local
comparisons", *Phys. Rev. Lett.* **98**, 132502 (2007).
- DOI 10.1103/PhysRevLett.98.132502; arXiv:nucl-th/0611047.
- Verified: INSPIRE 731795 and arXiv abstract.
- *What:* Double differences computed with DFT for even-even nuclei are read as valence pn interactions
  and compared with data at global, regional and local scales. Agreement is excellent overall, and the
  discrepancies point to missing correlations.
- *Relation:* The template for the paper's model comparison. The paper runs it for four model families
  and several filters, and finds that the odd-nucleon contrast is the weakest point.

**2.6 Neidherr2009 [R].** D. Neidherr, G. Audi, D. Beck, et al. (22 authors), "Discovery of ²²⁹Rn and the
structure of the heaviest Rn and Ra isotopes from Penning-trap mass measurements", *Phys. Rev. Lett.*
**102**, 112501 (2009).
- DOI 10.1103/PhysRevLett.102.112501.
- Verified: INSPIRE 817414.
- *What:* ISOLTRAP masses of neutron-rich Rn and Ra, with mass differences (including δV_pn) used to
  discuss the structure of these nuclei.
- *Relation:* A δV_pn study north-east of ²⁰⁸Pb, the region where the paper sees the Bi quench and a
  window-dependent sign of the post-N=126 rise.

**2.7 Fu2011 [R].** G. J. Fu, Y. Lei, H. Jiang, et al. (6 authors), "Description and evaluation of
nuclear masses based on residual proton-neutron interactions", *Phys. Rev. C* **84**, 034311 (2011).
- DOI 10.1103/PhysRevC.84.034311.
- Verified: INSPIRE 940836.
- *What:* A local mass relation built from δV_pn systematics, used to predict and check masses.
- *Relation:* Local relations rely on filters being smooth. The paper's AME-edition comparison shows that
  isomer misassignments are the main way this smoothness breaks.

**2.8 Qi2012 [A].** C. Qi, "Double binding energy differences: Mean-field or pairing effect?", *Phys.
Lett. B* **717**, 436–440 (2012).
- DOI 10.1016/j.physletb.2012.10.011; arXiv:1210.2702.
- Verified: INSPIRE 1190031 and arXiv abstract.
- *What:* For even-even N≠Z nuclei, δV_pn is dominated by the pn monopole interaction. Isovector pn
  pairing matters mainly in N=Z nuclei and their odd-A neighbours.
- *Relation:* Helps decide whether a C_Δ anomaly is a monopole (shell) effect or a pairing effect.

**2.9 Bonatsos2013 [R].** D. Bonatsos, S. Karampagia, R. B. Cakirli, et al. (6 authors), "Emergent
collectivity in nuclei and enhanced proton-neutron interactions", *Phys. Rev. C* **88**, 054309 (2013).
- DOI 10.1103/PhysRevC.88.054309; arXiv:1310.7599.
- Verified: INSPIRE 1262561.
- *What:* Links regions of enhanced δV_pn to the onset of collectivity and deformation through the
  overlap of Nilsson orbits.
- *Relation:* Supports a structural reading of the paper's K–A_b anticorrelation near shape transitions.

**2.10 Mardor2021 [A].** I. Mardor, S. Ayet San Andrés, T. Dickel, et al. (56 authors), "Mass
measurements of As, Se, and Br nuclei, and their implication on the proton-neutron interaction strength
toward the N=Z line", *Phys. Rev. C* **103**, 034319 (2021).
- DOI 10.1103/PhysRevC.103.034319; arXiv:2011.13288.
- Verified: INSPIRE 1833597 and arXiv abstract.
- *What:* FRS Ion Catcher MR-TOF-MS masses of ⁶⁹As, ⁷⁰,⁷¹Se and ⁷¹Br. The pn-interaction restrengthening
  seen in odd-odd N=Z nuclei above Z=29 is hardly visible at N−Z=2 and absent at N−Z=4.
- *Relation:* Directly relevant to the paper's N−Z=2 departures and to the ⁶⁸As region.

**2.11 Wang2024 [A].** Y. P. Wang, Y. K. Wang, F. F. Xu, P. W. Zhao, J. Meng, "Abnormal bifurcation of
the double binding energy differences and proton-neutron pairing: Nuclei close to N=Z line from Ni to
Rb", *Phys. Rev. Lett.* **132**, 232501 (2024).
- DOI 10.1103/PhysRevLett.132.232501; arXiv:2401.11426.
- Verified: INSPIRE 2750121 and arXiv abstract.
- *What:* δV_pn splits between odd-odd and even-even N=Z nuclei from Ni to Rb. A relativistic density
  functional with nn, pn and pp pairing explains the split as stronger pn pairing in odd-odd N=Z nuclei.
- *Relation:* C_Δ is built so that its neutron and proton forms coincide for odd-odd and even-even
  nuclei, so it isolates exactly this odd-odd/even-even contrast. The region contains ⁶⁸As and ⁸⁰Y.

**2.12 Brown2026 [A].** C. L. Brown, J. Ash, B. Ashrafkhani, et al. (33 authors), "Mass measurements of
¹⁷⁹⁻¹⁸⁴Yb identify an anomalous proton-neutron interaction", arXiv:2603.08908 [nucl-ex] (2026).
- Preprint, no journal reference.
- Verified: https://arxiv.org/abs/2603.08908.
- *What:* First masses of six neutron-rich Yb isotopes. They show an unusually strong pn interaction in
  the hole-hole region below ²⁰⁸Pb that current mean-field models do not reproduce.
- *Relation:* The newest δV_pn anomaly, and further evidence that global models do worst on
  proton–neutron and odd-nucleon contrasts.

---

## 3. Shell gaps, S2n derivatives and reviews

**3.1 Lunney2003 [R].** D. Lunney, J. M. Pearson, C. Thibault, "Recent trends in the determination of
nuclear masses", *Rev. Mod. Phys.* **75**, 1021–1082 (2003).
- DOI 10.1103/RevModPhys.75.1021.
- Verified: INSPIRE 640830.
- *What:* A comprehensive review of mass-measurement techniques and mass models, including the use of
  derivatives of the mass surface (S2n, shell gaps, pairing indicators).
- *Relation:* The standard reference for using mass differences as probes of structure. The paper
  formalises these quantities as linear filters with known kernels.

**3.2 Blaum2006 [R].** K. Blaum, "High-accuracy mass spectrometry with stored ions", *Phys. Rep.* **425**,
1–78 (2006).
- DOI 10.1016/j.physrep.2005.10.011.
- Verified: INSPIRE 2962008.
- *What:* A review of Penning-trap and storage-ring mass spectrometry and its applications.
- *Relation:* Sets out the precision regime that makes second and fourth differences meaningful.

**3.3 Dilling2018 [R].** J. Dilling, K. Blaum, M. Brodeur, S. Eliseev, "Penning-trap mass measurements in
atomic and nuclear physics", *Annu. Rev. Nucl. Part. Sci.* **68**, 45–74 (2018).
- DOI 10.1146/annurev-nucl-102711-094939.
- Verified: INSPIRE 1701109.
- *What:* A review of Penning-trap mass measurements, including nuclear-structure applications.
- *Relation:* The experimental background for the JYFLTRAP, ISOLTRAP, TITAN and CPT inputs.

**3.4 Sorlin2008 [R].** O. Sorlin, M.-G. Porquet, "Nuclear magic numbers: New features far from
stability", *Prog. Part. Nucl. Phys.* **61**, 602–673 (2008).
- DOI 10.1016/j.ppnp.2008.05.001; arXiv:0805.2561.
- Verified: INSPIRE 785958.
- *What:* A review of how magic numbers evolve far from stability, including gaps derived from masses.
- *Relation:* Context for the paper's post-closure behaviour at N=28, 50, 82 and 126.

**3.5 Otsuka2020 [R].** T. Otsuka, A. Gade, O. Sorlin, T. Suzuki, Y. Utsuno, "Evolution of shell
structure in exotic nuclei", *Rev. Mod. Phys.* **92**, 015002 (2020).
- DOI 10.1103/RevModPhys.92.015002; arXiv:1805.06501.
- Verified: INSPIRE 1673676.
- *What:* A review of shell evolution driven by the monopole and tensor forces.
- *Relation:* The structural interpretation behind the closure-by-closure differences in K and Δ3.

**3.6 Bender2006 [R].** M. Bender, G. F. Bertsch, P.-H. Heenen, "Global study of quadrupole correlation
effects", *Phys. Rev. C* **73**, 034322 (2006).
- DOI 10.1103/PhysRevC.73.034322; arXiv:nucl-th/0508052.
- Verified: INSPIRE 690882.
- *What:* Global beyond-mean-field quadrupole correlation energies, and their effect on mass differences
  such as S2n and two-nucleon gaps near closures.
- *Relation:* Explains why curvature filters such as R_n and K contain correlation energy near closures
  and shape transitions. This is relevant to the K–A_b anticorrelation.

**3.7 Mo2014 [R].** Q. Mo, M. Liu, N. Wang, "Systematic study of shell gaps in nuclei", *Phys. Rev. C*
**90**, 024320 (2014).
- DOI 10.1103/PhysRevC.90.024320; arXiv:1408.4872.
- Verified: INSPIRE 1311868.
- *What:* A systematic study of shell gaps from mass differences, compared with Weizsäcker–Skyrme-type
  model systematics.
- *Relation:* Comes from the WS-model group. It is useful for interpreting WS4's opposite-sign K–A_b
  correlation.

**3.8 Hakala2008 [R].** J. Hakala, S. Rahaman, V.-V. Elomaa, et al. (15 authors), "Evolution of the N=50
shell gap energy towards ⁷⁸Ni", *Phys. Rev. Lett.* **101**, 052502 (2008).
- DOI 10.1103/PhysRevLett.101.052502; arXiv:0806.4489.
- Verified: INSPIRE 789298.
- *What:* JYFLTRAP masses that follow the N=50 shell gap derived from masses towards Z=28.
- *Relation:* A standard use of the two-neutron gap. K gives an OES-free version of the same curvature.

**3.9 Wienholtz2013 [R].** F. Wienholtz, D. Beck, K. Blaum, et al. (22 authors), "Masses of exotic calcium
isotopes pin down nuclear forces", *Nature* **498**, 346–349 (2013).
- DOI 10.1038/nature12226.
- Verified: INSPIRE 1239069.
- *What:* ISOLTRAP MR-TOF masses of ⁵³,⁵⁴Ca that establish the N=32 closure through the empirical
  two-neutron shell gap.
- *Relation:* A textbook example of a shell claim resting on an S2n derivative. The paper's
  frequency-response analysis shows what such derivatives pass and what they suppress.

**3.10 FreireFernandez2026 [R].** D. Freire-Fernández, R.-J. Chen, U. Ahmed, et al. (66 authors),
"Precision masses of neutron-rich platinum and gold nuclei reveal enhanced N=126 shell strength below
doubly-magic ²⁰⁸Pb", arXiv:2607.10894 (2026).
- Preprint.
- Verified: INSPIRE 3179848 (title truncated there; the full title is from the arXiv page listing).
- *What:* New Pt and Au masses showing a stronger N=126 shell below ²⁰⁸Pb.
- *Relation:* Relevant to the paper's finding that the sign of the post-N=126 Δ3 rise depends on the
  averaging window.

**3.11 Famiano2019 [R].** M. A. Famiano, "Nuclear mass measurements with radioactive ion beams", *Int. J.
Mod. Phys. E* **28**, 1930005 (2019).
- DOI 10.1142/S0218301319300054; arXiv:1906.05482.
- Verified: INSPIRE 1739772.
- *What:* A review of mass-measurement techniques with radioactive beams.
- *Relation:* General experimental background (lower priority).

---

## 4. Local mass relations, Garvey–Kelson and Wigner energy

**4.1 Garvey1966 [R].** G. T. Garvey, I. Kelson, "New nuclidic mass relationship", *Phys. Rev. Lett.*
**16**, 197–200 (1966).
- DOI 10.1103/PhysRevLett.16.197.
- Verified: INSPIRE 50903.
- *What:* The original Garvey–Kelson six-nucleus mass relation.
- *Relation:* GK relations are linear mass filters built to annihilate independent-particle terms. The
  paper's filters belong to the same family, but each has a stated physical target and a known kernel.

**4.2 Garvey1969 [R].** G. T. Garvey, W. J. Gerace, R. L. Jaffe, I. Talmi, I. Kelson, "Set of
nuclear-mass relations and a resultant mass table", *Rev. Mod. Phys.* **41**, S1–S80 (1969).
- DOI 10.1103/RevModPhys.41.S1.
- Verified: INSPIRE 59818.
- *What:* The systematic form of the GK relations and the mass table derived from them.
- *Relation:* As 4.1.

**4.3 Satula1997 [R].** W. Satuła, D. J. Dean, J. Gary, S. Mizutori, W. Nazarewicz, "The origin of the
Wigner energy" (INSPIRE title), *Phys. Lett. B* **407**, 103–109 (1997).
- DOI 10.1016/S0370-2693(97)00711-9; arXiv:nucl-th/9702054.
- Verified: INSPIRE 440767.
- *What:* Extracts the Wigner energy from double mass differences and traces it to isoscalar (T=0)
  proton–neutron correlations using shell-model calculations.
- *Relation:* The mass-filter route to the Wigner term. It applies to the paper's N=Z and N−Z=2
  behaviour of C_Δ.
- *Note:* Some indexers give the title as "On the origin of the Wigner energy". Check the journal's
  exact title before citing.

**4.4 Satula1999 [R].** W. Satuła, "Wigner energy, odd-even mass staggering and the time-odd
mean-fields", *AIP Conf. Proc.* **481**, 141–150 (1999).
- DOI 10.1063/1.59544; arXiv:nucl-th/9809089.
- Verified: INSPIRE 477077.
- *What:* Connects the Wigner energy, the OES and time-odd mean fields.
- *Relation:* Bears on the odd-nucleon quench C_Δ, which in models depends on time-odd and blocking
  terms.

**4.5 Barea2005 [R].** J. Barea, A. Frank, J. G. Hirsch, P. Van Isacker, "Nuclear masses set bounds on
quantum chaos", *Phys. Rev. Lett.* **94**, 102501 (2005).
- DOI 10.1103/PhysRevLett.94.102501; arXiv:nucl-th/0502038.
- Verified: INSPIRE 676732.
- *What:* Uses the small residuals of Garvey–Kelson relations to bound the chaotic, unpredictable part of
  nuclear masses.
- *Relation:* A related use of linear filters as noise probes. The paper's bootstrap noise floors and
  "mass noise" contributions to correlations are the counterpart.

**4.6 Morales2009 [R].** I. O. Morales, J. C. López Vieyra, J. G. Hirsch, A. Frank, "How good are the
Garvey-Kelson predictions of nuclear masses?", *Nucl. Phys. A* **828**, 113–124 (2009).
- DOI 10.1016/j.nuclphysa.2009.07.001; arXiv:0904.0419.
- Verified: INSPIRE 817110.
- *What:* Assesses how well GK relations extrapolate masses.
- *Relation:* A benchmark for local-relation predictivity, to compare with the paper's
  "predict-zero" baseline for C.

*Cross-references:* Jensen1984 (1.6), VanIsacker1995 (2.2) and Fu2011 (2.7) are also local mass
relations.

---

## 5. Global mass models and model comparisons on derived quantities

### 5a. The four models used in the paper (all verified)

**5.1 Wang2014 (WS4).** N. Wang, M. Liu, X. Wu, J. Meng, "Surface diffuseness correction in global mass
formula", *Phys. Lett. B* **734**, 215–219 (2014).
- DOI 10.1016/j.physletb.2014.05.049; arXiv:1405.2616.
- Verified: INSPIRE 1295648.

**5.2 Goriely2013 (HFB-27).** S. Goriely, N. Chamel, J. M. Pearson, "Hartree-Fock-Bogoliubov nuclear mass
model with 0.50 MeV accuracy based on standard forms of Skyrme and pairing functionals", *Phys. Rev. C*
**88**, 061302 (2013).
- DOI 10.1103/PhysRevC.88.061302.
- Verified: INSPIRE 1299207.

**5.3 Moller2016 (FRDM-2012).** P. Möller, A. J. Sierk, T. Ichikawa, H. Sagawa, "Nuclear ground-state
masses and deformations: FRDM(2012)", *At. Data Nucl. Data Tables* **109–110**, 1–204 (2016).
- DOI 10.1016/j.adt.2015.10.002; arXiv:1508.06294.
- Verified: INSPIRE 1389887.

**5.4 Grams2025 (BSkG4).** G. Grams, N. N. Shchechilin, A. Sanchez-Fernandez, et al. (6 authors),
"Skyrme–Hartree–Fock–Bogoliubov mass models on a 3D mesh: IV. Improved description of the isospin
dependence of pairing", *Eur. Phys. J. A* **61**, 35 (2025).
- DOI 10.1140/epja/s10050-025-01503-x; arXiv:2411.08007.
- Verified: INSPIRE 2847411.
- *Relation:* The paper finds that HFB-27 and BSkG4 reproduce the sign of the K–A_b anticorrelation and
  WS4 does not. BSkG4's isospin-dependent pairing is directly relevant to the odd-nucleon contrast.

### 5b. Comparisons, Bayesian averaging and machine learning

**5.5 Sobiczewski2018 [R].** A. Sobiczewski, Yu. A. Litvinov, M. Palczewski, "Detailed illustration of
the accuracy of currently used nuclear-mass models", *At. Data Nucl. Data Tables* **119**, 1–32 (2018).
- DOI 10.1016/j.adt.2017.05.001; arXiv:1903.00886.
- Verified: INSPIRE 1633870.
- *What:* A nuclide-by-nuclide and region-by-region accuracy comparison of widely used global mass models.
- *Relation:* Compares masses. The paper compares filters, which isolate the structure-carrying parts
  that mass rms values hide.

**5.6 Neufcourt2018 [R].** L. Neufcourt, Y. Cao, W. Nazarewicz, F. Viens, "Bayesian approach to
model-based extrapolation of nuclear observables", *Phys. Rev. C* **98**, 034318 (2018).
- DOI 10.1103/PhysRevC.98.034318; arXiv:1806.00552.
- Verified: INSPIRE 1676191.
- *What:* Bayesian (Gaussian-process and neural-network) emulation of the residuals of global models for
  a derived quantity, two-neutron separation energies.
- *Relation:* A model comparison on a derived quantity (S2n). The paper goes on to second and fourth
  differences.

**5.7 Neufcourt2019 [R].** L. Neufcourt, Y. Cao, W. Nazarewicz, E. Olsen, F. Viens, "Neutron drip line in
the Ca region from Bayesian model averaging", *Phys. Rev. Lett.* **122**, 062502 (2019).
- DOI 10.1103/PhysRevLett.122.062502; arXiv:1901.07632.
- Verified: INSPIRE 1716444.
- *What:* Bayesian model averaging of several global models for separation energies in the Ca region.
- *Relation:* Model weighting from derived quantities. The paper's per-filter skill scores could serve as
  such weights.

**5.8 Neufcourt2020 [R].** L. Neufcourt, Y. Cao, S. A. Giuliani, W. Nazarewicz, E. Olsen, et al. (6
authors), "Quantified limits of the nuclear landscape", *Phys. Rev. C* **101**, 044307 (2020).
- DOI 10.1103/PhysRevC.101.044307; arXiv:2001.05924.
- Verified: INSPIRE 1776001.
- *What:* Chart-wide Bayesian model averaging of separation energies to quantify the drip lines.
- *Relation:* As 5.7.

**5.9 Niu2016 [R].** Z. M. Niu, B. H. Sun, H. Z. Liang, Y. F. Niu, J. Y. Guo, "Improved radial basis
function approach with odd-even corrections", *Phys. Rev. C* **94**, 054315 (2016).
- DOI 10.1103/PhysRevC.94.054315; arXiv:1607.02075.
- Verified: INSPIRE 1474441.
- *What:* Adds explicit odd-even corrections to RBF residual learning for global models.
- *Relation:* Shows that model residuals keep an odd-even pattern, consistent with the paper's finding
  that the odd-nucleon contrast is reproduced worst.

**5.10 NiuLiang2018 [R].** Z. M. Niu, H. Z. Liang, "Nuclear mass predictions based on Bayesian neural
network approach with pairing and shell effects", *Phys. Lett. B* **778**, 48–53 (2018).
- DOI 10.1016/j.physletb.2018.01.002; arXiv:1801.04411.
- Verified: INSPIRE 1648057.
- *What:* A Bayesian neural network whose inputs explicitly include pairing and shell terms.
- *Relation:* Machine-learned masses should be tested on the paper's filters, which is a stricter test
  than mass rms.

**5.11 NiuLiang2022 [R].** Z. M. Niu, H. Z. Liang, "Nuclear mass predictions with machine learning
reaching the accuracy required by r-process studies", *Phys. Rev. C* **106**, L021303 (2022).
- DOI 10.1103/PhysRevC.106.L021303; arXiv:2208.04783.
- Verified: INSPIRE 2133844.
- *Relation:* As 5.10.

**5.12 Lovell2022 [R].** A. E. Lovell, A. T. Mohan, T. M. Sprouse, M. R. Mumpower, "Nuclear masses learned
from a probabilistic neural network", *Phys. Rev. C* **106**, 014305 (2022).
- DOI 10.1103/PhysRevC.106.014305; arXiv:2201.00676.
- Verified: INSPIRE 1999628.
- *What:* A probabilistic (mixture-density) neural network for masses with uncertainties.
- *Relation:* As 5.10.

**5.13 Mumpower2022 [R].** M. R. Mumpower, T. M. Sprouse, A. E. Lovell, A. T. Mohan, "Physically
interpretable machine learning for nuclear masses", *Phys. Rev. C* **106**, L021301 (2022).
- DOI 10.1103/PhysRevC.106.L021301; arXiv:2203.10594.
- Verified: INSPIRE 2055564.
- *Relation:* As 5.10.

**5.14 Wu2024 [R].** X.-H. Wu, P. Zhao, "Principal components of nuclear mass models", *Sci. China Phys.
Mech. Astron.* **67**, 272011 (2024).
- DOI 10.1007/s11433-023-2342-4; arXiv:2405.15487.
- Verified: INSPIRE 2789924.
- *What:* A principal-component analysis of the differences between global mass models.
- *Relation:* A complementary decomposition. The paper projects onto physically defined filters instead
  of statistical components.

**5.15 Qu2025 [R].** X.-Y. Qu, K.-M. Chen, C. Pan, Y.-Y. Yu, K.-Y. Zhang, "Benchmarking nuclear energy
density functionals with new mass data", *Nucl. Sci. Tech.* **36**, 231 (2025).
- DOI 10.1007/s41365-025-01821-1; arXiv:2505.09914.
- Verified: INSPIRE 2921435.
- *What:* Tests EDF predictions against newly measured masses.
- *Relation:* The closest recent analogue of the paper's AME2026-versus-model comparison, but done on
  masses instead of filters.

---

## 6. Precision mass measurements in the regions discussed

### 6a. Sn, Sb, Te beyond N=82

See also Hakala2012 (1.11) and Coraggio2013 (1.12).

**6.1 Beliuskina2024 [R].** O. Beliuskina, D. A. Nesterenko, A. Jaries, et al. (27 authors), "Mass
measurements in the ¹³²Sn region with the JYFLTRAP double Penning trap mass spectrometer", *Phys. Rev. C*
**110**, 034325 (2024).
- DOI 10.1103/PhysRevC.110.034325; arXiv:2401.12807.
- Verified: INSPIRE 2750600.
- *Relation:* The new JYFLTRAP input behind the paper's Sb quench and recovery beyond N=82 (already
  cited).

**6.2 VanSchelt2013 [R].** J. Van Schelt, D. Lascar, G. Savard, et al. (14 authors), "First results from
the CARIBU facility: Mass measurements on the r-process path", *Phys. Rev. Lett.* **111**, 061102 (2013).
- DOI 10.1103/PhysRevLett.111.061102; arXiv:1307.0429.
- Verified: INSPIRE 1240652.
- *What:* First CPT/CARIBU masses of neutron-rich fission fragments.
- *Relation:* CPT inputs to the ¹³²Sn region of AME2020 and AME2026.

**6.3 Valverde2024 [R].** A. A. Valverde, F. G. Kondev, B. Liu, et al. (15 authors), "Precise mass
measurements of A=133 isobars with the Canadian Penning Trap: Resolving the Q_β⁻ anomaly at ¹³³Te",
*Phys. Lett. B* **858**, 139037 (2024).
- DOI 10.1016/j.physletb.2024.139037; arXiv:2312.06903.
- Verified: INSPIRE 2735789.
- *What:* Resolves a Q-value anomaly in the A=133 chain next to ¹³²Sn.
- *Relation:* An example of a state or assignment problem distorting local mass differences near ¹³²Sn.

**6.4 Valverde2026 [R].** A. A. Valverde, S. Cupp, A. Gross, et al. (29 authors), "Exploration for
astromers near ¹³²Sn with the Canadian Penning Trap", *Phys. Rev. C* **113**, 065803 (2026).
- DOI 10.1103/p2lt-gchf; arXiv:2511.19673.
- Verified: INSPIRE 3086274.
- *Relation:* Isomer energies near ¹³²Sn, relevant to the paper's point that isomer assignments drive the
  largest changes between AME editions.

**6.5 Cannon2026 [A].** A. Cannon, W. S. Porter, A. A. Valverde, et al. (15 authors), "Precision mass
measurements of ¹³⁰Te, ¹³⁰Sn, and their impact on models for r-process nucleosynthesis",
arXiv:2603.05628 [nucl-ex] (2026).
- Preprint.
- Verified: https://arxiv.org/abs/2603.05628.
- *What:* CPT PI-ICR masses of ¹³⁰Te, ¹³⁰Sn and the ¹³⁰Sn isomer. The ¹³⁰Sn value is twice as precise as
  before.
- *Relation:* A new input at N=80 for R_n and K just below the ¹³²Sn closure.

### 6b. Cd near N=82 (all already cited in the paper)

**6.6 Atanasov2015 [R].** D. Atanasov, P. Ascher, K. Blaum, et al. (22 authors), "Precision mass
measurements of ¹²⁹⁻¹³¹Cd and their impact on stellar nucleosynthesis via the rapid neutron capture
process", *Phys. Rev. Lett.* **115**, 232501 (2015).
- DOI 10.1103/PhysRevLett.115.232501; arXiv:1512.05676.
- Verified: INSPIRE 1408369.

**6.7 Knobel2016 [R].** R. Knöbel, M. Diwisch, F. Bosch, et al. (35 authors), "First direct mass
measurements of stored neutron-rich ¹²⁹,¹³⁰,¹³¹Cd isotopes with FRS-ESR", *Phys. Lett. B* **754**,
288–293 (2016).
- DOI 10.1016/j.physletb.2016.01.039.
- Verified: INSPIRE 1517274.
- Note: the preprint arXiv:1507.04470 has a different title, "Direct mass measurements of Cd isotopes
  show strong shell gap at N=82" (INSPIRE 1383099).

**6.8 Manea2020 [R].** V. Manea, J. Karthein, D. Atanasov, et al. (21 authors), "First glimpse of the
N=82 shell closure below Z=50 from masses of neutron-rich cadmium isotopes and isomers", *Phys. Rev.
Lett.* **124**, 092502 (2020).
- DOI 10.1103/PhysRevLett.124.092502; arXiv:2001.05075.
- Verified: INSPIRE 1775726.
- *Relation:* Shell-gap and isomer issues below Z=50. These are the Cd windows the paper flags.

### 6c. The ²⁰⁸Pb region (Hg, Tl, Pb, Bi; beyond N=126)

See also Neidherr2009 (2.6) and FreireFernandez2026 (3.10).

**6.9 Weber2008 [R].** C. Weber, G. Audi, D. Beck, et al. (10 authors), "Atomic mass measurements of
short-lived nuclides around the doubly-magic ²⁰⁸Pb", *Nucl. Phys. A* **803**, 1–29 (2008).
- DOI 10.1016/j.nuclphysa.2007.12.014; arXiv:0801.2068.
- Verified: INSPIRE 777372.
- *What:* ISOLTRAP masses of nuclides around ²⁰⁸Pb.
- *Relation:* Inputs for the Bi odd-proton quench beyond ²⁰⁸Pb.

**6.10 Goodacre2021 [R].** T. Day Goodacre, A. V. Afanasjev, A. E. Barzakh, et al. (51 authors), "Charge
radii, moments, and masses of mercury isotopes across the N=126 shell closure", *Phys. Rev. C* **104**,
054322 (2021).
- DOI 10.1103/PhysRevC.104.054322; arXiv:2111.10468.
- Verified: INSPIRE 1972888.
- *Relation:* Hg masses across N=126, the Z<82 side of the paper's N=126 windows.

### 6d. Rare earths (Nd, Sm, Eu, Gd, Tb) and the N≈90 shape transition

**6.11 Vilen2018 [A].** M. Vilen, J. M. Kelly, A. Kankainen, et al. (19 authors), "Precision mass
measurements on neutron-rich rare-earth isotopes at JYFLTRAP: Reduced neutron pairing and implications
for r-process calculations", *Phys. Rev. Lett.* **120**, 262701 (2018); Erratum *Phys. Rev. Lett.*
**124**, 129901 (2020).
- DOI 10.1103/PhysRevLett.120.262701; arXiv:1801.08940.
- Verified: INSPIRE 1650875 and arXiv abstract.
- *What:* First masses of ¹⁵⁸Nd, ¹⁶⁰Pm, ¹⁶²Sm and ¹⁶⁴⁻¹⁶⁶Gd. The neutron pairing metric D_n is weaker than
  mass models predict.
- *Relation:* Independent evidence that models over-predict odd-even contrasts in deformed rare earths,
  the same direction as the paper's model hierarchy.

**6.12 Vilen2020 [R].** M. Vilen, J. M. Kelly, A. Kankainen, et al. (19 authors), "Exploring the mass
surface near the rare-earth abundance peak via precision mass measurements at JYFLTRAP", *Phys. Rev. C*
**101**, 034312 (2020).
- DOI 10.1103/PhysRevC.101.034312; arXiv:1908.05043.
- Verified: INSPIRE 1749617.
- *Relation:* Rare-earth inputs to AME2020 and AME2026 near the ¹⁶²Tb case.

**6.13 Orford2018 [R].** R. Orford, N. Vassh, J. A. Clark, et al. (16 authors), "Precision mass
measurements of neutron-rich neodymium and samarium isotopes and their role in understanding rare-earth
peak formation", *Phys. Rev. Lett.* **120**, 262702 (2018).
- DOI 10.1103/PhysRevLett.120.262702.
- Verified: INSPIRE 1680572.
- *Relation:* CPT rare-earth inputs.

**6.14 Orford2020 [R].** R. Orford, F. G. Kondev, G. Savard, et al. (14 authors), "Spin-trap isomers in
deformed, odd-odd nuclei in the light rare-earth region near N=98", *Phys. Rev. C* **102**, 011303
(2020).
- DOI 10.1103/PhysRevC.102.011303.
- Verified: INSPIRE 1808822.
- *Relation:* The AME2020 input whose state assignment AME2026 revises for ¹⁶²Tb (already cited). This is
  the paper's main isomer case.

**6.15 Rausch2026 [A].** S. Rausch, A. Kankainen, N. Ambrosio-Macias, et al. (13 authors), "Probing the
evolution of deformation beyond N=90 and the astrophysical r-process through high-precision mass
measurements of neutron-rich ¹⁴⁶⁻¹⁵¹Ba", arXiv:2612.07157 [nucl-ex] (2026).
- Preprint.
- Verified: https://arxiv.org/abs/2612.07157.
- *What:* JYFLTRAP PI-ICR masses of ¹⁴⁶⁻¹⁵¹Ba. S2n falls smoothly, and the sharp shape change near N=90
  is not clearly visible in it.
- *Relation:* Supports the paper's point that S2n alone hides shape transitions. The K/A_b split is
  designed to expose them.

### 6e. Fe and Co near N=40

**6.16 Izzo2018 [R].** C. Izzo, G. Bollen, M. Brodeur, et al. (15 authors), "Precision mass measurements
of neutron-rich Co isotopes beyond N=40", *Phys. Rev. C* **97**, 014309 (2018).
- DOI 10.1103/PhysRevC.97.014309; arXiv:1710.10499.
- Verified: INSPIRE 1633486.

**6.17 Porter2022 [R].** W. S. Porter, B. Ashrafkhani, J. Bergmann, et al. (35 authors), "Mapping the N=40
island of inversion: Precision mass measurements of neutron-rich Fe isotopes", *Phys. Rev. C* **105**,
L041301 (2022).
- DOI 10.1103/PhysRevC.105.L041301; arXiv:2203.10141.
- Verified: INSPIRE 2055544.

**6.18 Flayol2026 [R].** M. Flayol, P. Ascher, D. D. Dao, et al. (22 authors), "Island of inversion in
neutron-rich cobalt isotopes revealed from mass measurements", arXiv:2609.10754 (2026).
- Preprint.
- Verified: INSPIRE 3202357.

*Relation of 6.16–6.18:* The N=40 island of inversion is a shape-transition region where the paper's
K–A_b anticorrelation and its model dependence can be tested.

### 6f. N=Z nuclei (⁶⁸As, ⁸⁰Y region)

See also Mardor2021 (2.10) and Wang2024 (2.11).

**6.19 Hamaker2021 [R].** A. Hamaker, E. Leistenschneider, R. Jain, et al. (13 authors), "Precision mass
measurement of lightweight self-conjugate nucleus ⁸⁰Zr", *Nature Phys.* **17**, 1408–1412 (2021).
- DOI 10.1038/s41567-021-01395-w; arXiv:2108.13419.
- Verified: INSPIRE 1913923.
- *Relation:* An N=Z anchor next to ⁸⁰Y.
- *Gap:* no dedicated recent ⁸⁰Y mass paper was found within the search budget.

### 6g. Facility review

**6.20 Ge2026.** Z. Ge, N. Ambrosio-Macias, A. Candiello, et al. (25 authors), "Recent advances and
precision measurements with the JYFLTRAP double Penning trap mass spectrometer", arXiv:2611.21588
[nucl-ex] (2026).
- Preprint.
- Verified: INSPIRE 3230135.
- *Relation:* Summarises the JYFLTRAP inputs, including PI-ICR isomer separation, that feed AME2026.

---

## 7. Mass evaluations and isomer / ground-state assignment

### 7a. Evaluations

**7.1 Huang2026a (AME2026 I).** W. J. Huang, R. Chakma, M. Wang, F. G. Kondev, S. Naimi, "The Ame2026
Atomic Mass Evaluation (I). Evaluation of input data and adjustment procedures", *Chin. Phys. C* **50**,
120002 (2026).
- DOI 10.1088/1674-1137/aebcec.
- Verified: https://iopscience.iop.org/article/10.1088/1674-1137/aebcec. The DOI is also listed on the
  ANL atomic-mass-data page.

**7.2 Huang2026b (AME2026 II).** W. J. Huang, R. Chakma, M. Wang, F. G. Kondev, S. Naimi, "The Ame2026
Atomic Mass Evaluation (II). Tables, graphs, and references", *Chin. Phys. C* **50**, 120003 (2026).
- DOI 10.1088/1674-1137/aebceb.
- Verified: IOPscience article page.

**7.3 Kondev2026 (NUBASE2026).** F. G. Kondev, R. Chakma, W. J. Huang, M. Wang, S. Naimi, "The Nubase2026
evaluation of fundamental nuclear physics properties", *Chin. Phys. C* **50**, 120001 (2026).
- DOI 10.1088/1674-1137/aebced.
- Verified: IOPscience article page.
- The abstract says the evaluation covers ground states and isomers with half-lives generally above
  100 ns, and that values without data are estimated from systematic trends in neighbouring nuclei.

**7.4 Huang2021 (AME2020 I).** W. J. Huang, M. Wang, F. G. Kondev, G. Audi, S. Naimi, "The AME 2020
atomic mass evaluation (I). Evaluation of input data, and adjustment procedures", *Chin. Phys. C* **45**,
030002 (2021).
- DOI 10.1088/1674-1137/abddb0.
- Verified: INSPIRE 1850403.

**7.5 Wang2021 (AME2020 II).** M. Wang, W. J. Huang, F. G. Kondev, G. Audi, S. Naimi, "The AME 2020 atomic
mass evaluation (II). Tables, graphs and references", *Chin. Phys. C* **45**, 030003 (2021).
- DOI 10.1088/1674-1137/abddaf.
- Verified: INSPIRE 1850404.

**7.6 Kondev2021 (NUBASE2020).** F. G. Kondev, M. Wang, W. J. Huang, S. Naimi, G. Audi, "The NUBASE2020
evaluation of nuclear physics properties", *Chin. Phys. C* **45**, 030001 (2021).
- DOI 10.1088/1674-1137/abddae.
- Verified: INSPIRE 1850402.

**7.7 Audi2017 (NUBASE2016).** G. Audi, F. G. Kondev, M. Wang, W. J. Huang, S. Naimi, "The NUBASE2016
evaluation of nuclear properties", *Chin. Phys. C* **41**, 030001 (2017).
- DOI 10.1088/1674-1137/41/3/030001.
- Verified: INSPIRE 1519055.
- *Relation:* The paper takes AME2016 ground states through NUBASE2016, so cite this.

### 7b. Isomer and ground-state assignment in mass measurements

See also Orford2020 (6.14), Valverde2024 (6.3), Valverde2026 (6.4) and Manea2020 (6.8).

**7.8 Canete2024 [R].** L. Canete, S. Giraud, A. Kankainen, et al. (20 authors), "Long-sought isomer
turns out to be the ground state of ⁷⁶Cu", *Phys. Lett. B* **853**, 138663 (2024).
- DOI 10.1016/j.physletb.2024.138663; arXiv:2401.14018.
- Verified: INSPIRE 2751304.
- *Relation:* A clear case of a ground-state/isomer swap, the class of error the paper finds dominates
  edition-to-edition filter changes.

**7.9 Hukkanen2023 [R].** M. Hukkanen, W. Ryssens, P. Ascher, et al. (22 authors), "Odd-odd neutron-rich
rhodium isotopes studied with the double Penning trap JYFLTRAP", *Phys. Rev. C* **107**, 014306 (2023).
- DOI 10.1103/PhysRevC.107.014306; arXiv:2210.10674.
- Verified: INSPIRE 2167303.
- *What:* PI-ICR-resolved ground and isomeric states in odd-odd Rh, compared with HFB.
- *Relation:* Odd-odd state assignment feeds C_Δ directly.

**7.10 Nesterenko2023 [R].** D. A. Nesterenko, J. Ruotsalainen, M. Stryjczyk, et al. (29 authors),
"High-precision measurements of low-lying isomeric states in ¹²⁰⁻¹²⁴In with JYFLTRAP double Penning
trap", *Phys. Rev. C* **108**, 054301 (2023).
- DOI 10.1103/PhysRevC.108.054301; arXiv:2306.11505.
- Verified: INSPIRE 2670291.
- *Relation:* Isomer energies in odd-Z In next to Z=50, where proton-odd filters are evaluated.

**7.11 Cannarozzo2025 [R].** S. Cannarozzo, S. Pomp, A. Kankainen, et al. (17 authors), "Isomeric yield
ratios and mass spectrometry of Y and Nb isotopes in the neutron-rich N=60 region: the unusual case of
⁹⁸Y", *Phys. Lett. B* **871**, 140012 (2025).
- DOI 10.1016/j.physletb.2025.140012; arXiv:2504.11274.
- Verified: INSPIRE 2912107.
- *Relation:* The isomer issue at the N=60 shape transition, where K and A_b are anticorrelated.

---

## 8. Theses

**8.1 JariesPhD2025.** A. Jaries, "Precision mass spectrometry of neutron-rich rare-earth isotopes and
commissioning of HIBISCUS for preparation of exotic beams".
- Doctoral dissertation, University of Jyväskylä (Faculty of Mathematics and Science), defended
  5 June 2025.
- ISBN 978-952-86-0671-0; https://urn.fi/URN:ISBN:978-952-86-0671-0;
  https://jyx.jyu.fi/handle/123456789/101714.
- Verified: thesis.jyu.fi record and JYU dissertation news page.
- *What:* JYFLTRAP masses of 19 neutron-rich rare-earth isotopes, including first measurements in the La,
  Tb and Dy chains, and S2n systematics.
- *Relation:* The rare-earth (Tb) region of the paper's isomer case.

**8.2 HukkanenPhD2023.** M. Hukkanen, "Penning-trap mass spectrometry: commissioning of PIPERADE and
measurements of neutron-rich A = 100-120 nuclei at JYFLTRAP".
- PhD, University of Jyväskylä, 2023.
- https://urn.fi/URN:ISBN:978-951-39-9676-5; https://jyx.jyu.fi/handle/123456789/88213.
- Verified: INSPIRE 2820004.

**8.3 ManeaPhD2014.** V. Manea, "Penning-trap mass measurements of exotic rubidium and gold isotopes for a
mean-field study of pairing and quadrupole correlations".
- PhD, CSNSM Orsay, 2014. https://tel.archives-ouvertes.fr/tel-01093204.
- Verified: INSPIRE 1823986.
- *Relation:* The thesis closest in theme. It studies pairing (OES) and quadrupole correlations together
  from measured masses, the same link as the paper's K–A_b anticorrelation.

**8.4 LiuPhD2025.** B. Liu, "Towards high-precision mass measurements at the N=126 Factory".
- PhD dissertation, University of Notre Dame, defended 26 March 2025 (advisor M. Brodeur).
- https://curate.nd.edu/articles/thesis/Towards_High-Precision_Mass_Measurements_at_the_N_126_Factory/28766600.
- Verified: Notre Dame CurateND page.
- *What:* CPT masses (Rh, lanthanides) and preparations for N=126 measurements.

**8.5 RayThesis2022.** D. Ray, "Mass measurements of neutron-rich nuclides for the astrophysical r
process using the Canadian Penning trap mass spectrometer".
- Thesis, University of Manitoba, 2022. The degree type is not stated on the repository page.
- http://hdl.handle.net/1993/36953.
- Verified: MSpace record.
- *What:* 34 CPT masses, 7 of them new, including four Ce isotopes.

**8.6 OrfordMSc2014.** R. Orford, "Precision mass measurements of neutron-rich rare isotopes approaching
the r-process path with the Canadian Penning Trap mass spectrometer".
- MSc thesis, McGill University, December 2014.
- https://escholarship.mcgill.ca/downloads/9c67wq82z.
- Verified: thesis PDF title page and abstract.

**8.7 LeistenschneiderPhD2019.** E. Leistenschneider, "Dawning of nuclear magicity in N=32 seen through
precision mass spectrometry".
- PhD, University of British Columbia, October 2019 (TITAN).
- Verified: thesis PDF at https://titan.triumf.ca/research/publications/Leistenschneider_PhD_UBC_2019.pdf
  (TRIUMF-hosted copy; the UBC cIRcle pages were blocked to the fetcher).
- *Relation:* Shell-gap evidence from S2n derivatives at N=32.

**8.8 IzzoPhD2018.** C. J. Izzo, "Mass measurements of neutron-rich cobalt isotopes beyond N = 40 and the
development of a single ion Penning trap mass spectrometer for rare isotopes".
- PhD, Michigan State University, 2018.
- Verified: INSPIRE 2693069 (no repository URL in the record).

**8.9 FlayolPhD2024.** M. Flayol, "Development and characterisation of the double Penning trap PIPERADE
and mass measurements of neutron-rich isotopes near N=40".
- PhD, LP2I Bordeaux, 2024. https://tel.archives-ouvertes.fr/tel-04956605v1.
- Verified: INSPIRE 2899269.

**8.10 AlthubitiPhD2017.** N. A. Althubiti, "Tracking the neutron i13/2 orbital in the neutron-deficient
polonium isotopes with the high-precision ISOLTRAP mass spectrometer at CERN-ISOLDE".
- PhD, University of Manchester. The title page says 2017; the INSPIRE thesis date is 2018.
- CERN-THESIS-2017-414. Verified: INSPIRE 1820050 and the CERN-repository PDF.
- Also https://repository.cern/records/6kj46-93z40.
- *Relation:* ISOLTRAP isomer-state determination by mass measurement in the Po chain.

**8.11 RahamanPhD2005.** M. S. Rahaman, "First on-line mass measurements at SHIPTRAP and mass
determinations of neutron-rich Fr and Ra isotopes at ISOLTRAP".
- PhD, Universität Heidelberg, 2005. https://repository.gsi.de/record/55446.
- Verified: INSPIRE 1805661.
- *Relation:* ISOLTRAP masses north-east of ²⁰⁸Pb.

**8.12 DillingPhD2002** (lower priority). J. Dilling, "Direct mass measurement on exotic nuclei with
SHIPTRAP and ISOLTRAP".
- PhD, Heidelberg University, 2002. https://repository.gsi.de/record/205553.
- Verified: INSPIRE 1805596.

*Gap:* no thesis devoted specifically to OES, mass filters or shell gaps *from masses* (as opposed to
measurements) turned up in INSPIRE. The INSPIRE query for theses with "odd-even" or "staggering" plus
"mass" in the title returned 0 hits. ManeaPhD2014 comes closest.

---

## Unverified items (not in `literature.bib`)

| Item | Why unverified |
|---|---|
| M. Dworschak et al., "Restoration of the N=82 shell gap from direct mass measurements of ¹³²,¹³⁴Sn", PRL **100**, 072501 (2008) (expected) | Seen only in search listings (HAL, PubMed mirrors). The HAL page was bot-blocked, and an INSPIRE DOI lookup returned no record. |
| AME2016 Parts I and II (Huang et al. / Wang et al., CPC **41**, 030002 and 030003, 2017) | The AMDC page confirms only the journal, volume and article numbers. Titles and authors were not checked: INSPIRE title queries found NUBASE2016 only. |
| G. F. Bertsch, "Nuclear pairing: Basic phenomena revisited", arXiv:1203.5529, DOI 10.1142/9789814412490_0003 | arXiv number and DOI verified (INSPIRE 1094918), but the book title, editors and pages are missing from the record. |
| K. Kaneko, M. Hasegawa, "Proton-neutron interactions in N≈Z nuclei", arXiv:nucl-th/9906001 | INSPIRE 500981 has no journal publication. |
| R. Knöbel et al., *Eur. Phys. J. A* **52**, 138 (2016) ("New results from isochronous mass measurements of neutron-rich uranium fission fragments …") | Seen only as ADS and university listing titles in search results; not opened. |
| BSkG5, arXiv:2601.05968 (cited in the paper) | Not looked up in this survey. |
| Welker et al. 2017 (⁷⁹Cu, PRL 119, 192502); Kankainen–Äystö–Jokinen 2012 J. Phys. G review | Not reached within the search budget. |
| Notre Dame PhD thesis (2019, advisor M. Brodeur), "precision mass measurements of neutron-rich rare-earth isotopes … MR-TOF …", https://curate.nd.edu/show/zw12z320540 | The page does not show the author, and the exact title was not obtained. |
| JYX theses https://jyx.jyu.fi/jyx/Record/jyx_123456789_65448 ("Mass measurements and production of ions at IGISOL for the astrophysical r- and rp-processes") and jyx_123456789_58887 | JYX and thesis.jyu.fi returned server or robots errors, so the author, year and degree were not confirmed. |
| PhD theses of M. Vilén (JYU) and J. Hakala (JYU) | Not located on a verifiable page. INSPIRE thesis queries for these authors returned nothing. |
| Greifswald ePub 2009 docId 519; Heidelberg volltextserver 21444; UBC cIRcle items 1.0437099, 1.0383355, 1.0401807, 1.0447966; CERN-THESIS-2009-233 | All bot-blocked or served as binary, so no metadata could be read. |
| A dedicated ⁸⁰Y mass-measurement paper; recent direct Bi/Po/At masses beyond N=126 (other than Weber2008 and RahamanPhD2005) | Not found within the search budget. |

---

## Ten items most important for the introduction

1. **Satula1998.** The canonical statement that the OES mixes pairing and mean-field (shape) parts. It
   motivates separating them with filters.
2. **Dobaczewski2001.** Introduces binding-energy "filters" for pairing versus single-particle spacing.
   The paper is the chart-wide, kernel-exact continuation.
3. **Bender2000.** Compares the 3-, 4- and 5-point gap formulas (5-point most robust, others off by up to
   30%). The frequency-response analysis explains why.
4. **Changizi2015.** The modern verdict on which three-point centring isolates pairing. It supports the
   paper's Δ3 conventions and the R^OES identity.
5. **Zhang1989.** The definition of δV_pn as a two-step double difference. Needed to place C_Δ, the
   unit-step mixed fourth difference, among existing indicators.
6. **Stoitsov2007.** The template for testing a mass-difference filter against global DFT at global,
   regional and local scales. The paper does this for four model families and several filters.
7. **Hakala2012.** The experimental precedent for a Z-dependent quench of neutron OES just beyond ¹³²Sn,
   which models did not explain. The paper's Sb and Bi results generalise it.
8. **Wang2024 (PRL 132, 232501).** A recent high-profile odd-odd/even-even split of δV_pn along N=Z. It
   is exactly the contrast C_Δ isolates, and it supports the N−Z=2 discussion.
9. **Huang2026a, Huang2026b, Kondev2026 (AME2026, NUBASE2026).** The data the paper is built on. Cite
   them with AME2020 Parts I and II and NUBASE2016, the latter two currently missing from the paper's
   bibliography.
10. **Bender2006.** Shows that correlation energies contaminate mass-derived shell gaps near closures and
    transitions. It motivates an OES-free curvature K and a curvature-free OES gradient A_b.

Close alternates:
- **Vilen2018** (models overestimate neutron pairing in rare earths).
- **Orford2020** (the ¹⁶²Tb isomer input).
- **Neufcourt2018** (model comparison on S2n).
- **Lunney2003** (the general review, already cited).
