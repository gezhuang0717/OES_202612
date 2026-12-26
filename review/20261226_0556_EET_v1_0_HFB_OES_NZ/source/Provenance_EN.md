# Which HFB table was on the website?

[Restore the ten external files before rerunning the source audit](../RESTORE_EN.md)

26 December 2026 · [中文](Provenance_ZH.md) · [Input URLs and checksums](table_sources.json) · [Results](controls/validation.json)

**The old file labelled HFB-17 combines two model families.** The atomic mass excess and the deformation agree with HFB-24 below Z = 110 and HFB-27 from Z = 110 through 124, within the respective tabulation precision. Keep this file as a historical record. A global rename would introduce another false attribution.

| Legacy selection | Comparison table | Common nuclei | Identical masses | Within 5 keV | RMS difference (keV) | Identical β₂ |
|---|---|---:|---:|---:|---:|---:|
| Z = 8–109 | HFB-24, 8,392-row edition | 8,281 | 840 | 8,281 | 2.898 | 8,281 |
| Z = 110–124 | HFB-27, IAEA RIPL-4 | 1,704 | 1,256 | 1,704 | 1.556 | 1,704 |
| Full legacy table | Authentic HFB-17 | 8,387 | 8 | 67 | 1,093.520 | — |

The first two rows account for all 9,985 records. A check against HFB-24 alone misses the change of model at Z = 110. All 111 overlapping Z = 110 masses differ from the 8,392-row HFB-24 table by more than 15 keV. All 111 match the RIPL-4 HFB-27 table exactly. None of the 1,593 higher-Z legacy rows are in that HFB-24 edition. This establishes numerical identity at the stated precision. It cannot identify which program or person assembled the TALYS-derived file.

**Example.** For ¹⁰⁰Sn the old mass excess is −56.867 MeV. The HFB-24 website edition gives −56.870 MeV, whereas HFB-17 gives −55.240 MeV. Replacing the old prediction by HFB-17 raises the mass excess by 1.627 MeV. This difference is between theoretical predictions. It leaves the experimental mass unchanged.

## Independent tests

1. **HFB-17 / BSk17.** O2scl's HDF5 dataset identifies its source as `hfb17-plain`. Read the proton and neutron numbers directly and verify the field named “Atomic number” equals A = N + Z. Use the calculated mass excess in MeV and the quadrupole deformation. Of 8,389 distinct records, ²⁵⁵Db has a missing mass coded as 10⁹⁹. LISE++ also leaves this mass blank. The other 8,388 masses match the LISE++ table exactly after decoding its index as 1000Z + N and excluding 84 entries with N or Z below 8. LISE++ independently checks the masses only. The restored β₂ values come from O2scl. Exclude the missing mass and every stencil that requires it.
2. **HFB-24 / BSk24.** Every website mass in the 8,392-row edition equals the value in each of the external nucleardatapy, Jitr and NSEoS distributions. The first and last encode (Z,N), Jitr encodes (Z,A). They may share an original source. Direct retrieval from ULB was unavailable. The [ULB page whose URL ends in Hfb17](https://astro.ulb.ac.be/pmwiki/Brusslib/Hfb17) describes BSk24, so its URL cannot certify HFB-17. Do not copy the O2scl HDF5 bibliographic fields for either model. They point to earlier publications.
3. **Edition dependence.** The O2scl HFB-24 table has 8,388 rows. Only 2,158 of these equal the website edition exactly. RMS disagreement is 327.695 keV, reaching 4.090 MeV in ²⁹⁶Hs. Only the 8,392-row edition includes ⁹⁹–¹⁰²Ni among these two tables. Keep them separate. The reason for the differences is unresolved.
4. **HFB-27 / BSk27.** The 8,386-row website table agrees exactly with LISE++ and within 5 keV with RIPL-4 for all 8,386 masses. Its β₂ values match RIPL-4 everywhere it overlaps. The independent RIPL-4 website JSON reproduces all 10,175 raw theoretical masses and handles 196 unknown deformations (−99.999) as null. Read fixed columns 34–43 for the theoretical mass, never the nearby AME2020 measurement or its uncertainty. O2scl's 9,482-row HFB-27 has 8,385 common keys with the 8,386-row edition and just 3,212 identical masses. It is an alternative distribution, excluded from the manuscript checks.

### Which paper uses which numbers?

The complete nonblank HFB-27 columns in the two active manuscript files reproduce the [April 2024 IAEA RIPL-4 table supplied by S. Goriely](https://github.com/IAEA-NDS/RIPL-4/blob/ef97ec77008f2728da708221abfacf4ad01ef08a/masses/mass-hfb27.dat) exactly. OES uses all 8,507 predictions through Z = 110, and the N = Z draft all 5,545 through Z = 84. These are counts of available inputs, before any scientific cuts. The incorrect website HFB-17 file does not enter these columns. The N = Z data-source CSV should cite that exact RIPL-4 table and revision. The generic website model directory contains the separate 8,386-row HFB-27 edition with 62 missing keys on the N = Z input domain and differences up to 5 keV elsewhere.

## Historical and internal checks

Use neutral-atom mass excesses M in energy units. For each historical AME choose N,Z ≥ 8, rejecting `#` estimates and unavailable `*` mass excesses. The unweighted RMS is the square root of the mean of (M_AME − M_model)² over common keys, without subtracting the mean.

| AME | Table | Nuclei | Mean (keV) | RMS (keV) |
|---|---|---:|---:|---:|
| 2003 | HFB-17 | 2,149 | −19.022 | 581.206 |
| 2012 | HFB-24, O2scl | 2,353 | −11.615 | 549.060 |
| 2012 | HFB-24, website | 2,353 | −24.752 | 546.125 |

The first two reproduce the published 0.581 and 0.549 MeV within 0.5 keV at the precision cited. These are historical fit checks. They do not measure predictive uncertainty or provide an independent validation set. The HFB-24 publication RMS cannot be transferred verbatim to the website edition. On the AME2003 selection, the legacy prediction differs from HFB-24 by 2.850 keV RMS and from authentic HFB-17 by 352.801 keV RMS.

For each eligible O2scl row, compute Sₙ = M(Z,N−1) + 8071.31714 − M(Z,N), Sₚ = M(Z−1,N) + 7288.97059 − M(Z,N), and Qβ⁻ = M(Z,N) − M(Z+1,N−1), in keV. The constants are AME2012 neutron and hydrogen-atom mass excesses. Three rounded entries at 10 keV resolution allow a worst-case discrepancy of 15 keV, with 0.001 keV numerical margin. All 8,284 neutron, 8,140 proton and 8,040 β⁻ checks for HFB-17 pass. The maxima are 11.317, 11.029 and 10.000 keV. These verify parsing, signs and internal consistency. A tabulation tolerance is distinct from a model uncertainty.

## Reproduce locally

Tested on Linux with Python 3.12.16 and h5py 3.16.0. In this directory, run the following in a fresh virtual environment. Once dependencies are installed, all tests work offline.

```bash
python -m pip install h5py==3.16.0
python -m unittest -v test_provenance
python check_tables.py rerun
```

The [manifest](table_sources.json) gives the 19 input file hashes, repository blob IDs where applicable and source URLs. The four reference outputs in [controls](controls/) contain the full row mapping, recovered HFB-17, HFB-24 edition comparison and JSON statistics. Tests verify the hashes, reject altered bytes, duplicate keys and sentinel use, and check historical samples. A repeat run produced byte-identical output. Keep original input files and the mixed example table outside public deployment.

## References

- S. Goriely, N. Chamel and J. M. Pearson, [HFB-17, Phys. Rev. Lett. 102, 152503 (2009)](https://doi.org/10.1103/PhysRevLett.102.152503), [Table II](https://arxiv.org/pdf/0906.2607).
- The same authors, [HFB-22 to HFB-26, Phys. Rev. C 88, 024308 (2013)](https://doi.org/10.1103/PhysRevC.88.024308), and [HFB-27, Phys. Rev. C 88, 061302(R) (2013)](https://doi.org/10.1103/PhysRevC.88.061302).
- G. Audi, A. H. Wapstra and C. Thibault, [AME2003, Nucl. Phys. A 729, 337 (2003)](https://amdc.impcas.ac.cn/masstables/Ame2003/mass.mas03). M. Wang et al., [AME2012, Chinese Phys. C 36, 1603 (2012)](https://amdc.impcas.ac.cn/masstables/Ame2012/mass.mas12).
- [LISE++ index and units, p. 2](https://lise.frib.msu.edu/10_1/10_1_71_MassTables.pdf). IAEA RIPL-4, [HFB-27 format and source](mass-hfb27.readme), [licence and attribution](riplLicense.md). The RIPL-4 numerical data are attributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) subject to the supplied third-party terms. The raw table is unchanged. The analysis uses converted units, key selections and calculated differences.
