# Nuclear masses along N = Z

**English** · [中文](README%20ZH.md)

A separate paper on nuclei with N ≈ Z. It asks how much of the extra binding comes from the Wigner energy, how much from proton–neutron pairs and how much from double magicity. Half-lives are added to test the masses and to extract Fermi and Gamow–Teller strengths. All values come from measured AME2026 masses; ⁸⁰Zr is taken from AME2026 only.

## Read first

| Document | English | 中文 |
|---|---|---|
| Paper, 1.2 ± 0.3 | [PDF](manuscript/EN/NZ_EN.pdf) · [TeX](manuscript/EN/NZ_EN.tex) · [ZIP](manuscript/EN/NZ_EN_submission.zip) | [PDF](manuscript/ZH/NZ_ZH.pdf) · [TeX](manuscript/ZH/NZ_ZH.tex) · [ZIP](manuscript/ZH/NZ_ZH_submission.zip) |
| Paper, 1.2(3) | [PDF](manuscript/EN/NZ_EN_parentheses.pdf) · [TeX](manuscript/EN/NZ_EN_parentheses.tex) · [ZIP](manuscript/EN/NZ_EN_parentheses_submission.zip) | [PDF](manuscript/ZH/NZ_ZH_parentheses.pdf) · [TeX](manuscript/ZH/NZ_ZH_parentheses.tex) · [ZIP](manuscript/ZH/NZ_ZH_parentheses_submission.zip) |
| All 21 figures with captions, data and programs | [Figure atlas](Figure%20atlas%20EN.md) | [图集](Figure%20atlas%20ZH.md) |
| How to repeat and change everything | [Manual](Manual%20EN.md) | [手册](Manual%20ZH.md) |
| Shell-model calculations with KSHELL: install, run, use | [Manual](shell%20model/Manual%20EN.md) · [front page](shell%20model/README.md) | [手册](shell%20model/Manual%20ZH.md) · [首页](shell%20model/README%20ZH.md) |
| Which papers were searched and read | [Literature](Literature%20EN.md) | [文献](Literature%20ZH.md) |
| More physics near N = Z | [Further ideas](Further%20ideas%20EN.md) | [更多想法](Further%20ideas%20ZH.md) |
| Status, next steps, rules for people and AI who continue | [Handoff](../HANDOFF.md) · [Agent rules](../AGENTS.md) | [交接说明](../HANDOFF%20ZH.md) |
| Every file with a description and link | [File list](File%20list.csv) | same file |

## Main results

| Result | Value | Status |
|---|---|---|
| α gap at N = Z, free of the Wigner cusp | ⁵⁶Ni 5.31 MeV, ¹⁰⁰Sn 9.1 ± 0.3 MeV, ⁸⁰Zr only 0.32 ± 0.02 MeV | measured masses |
| Is a double closure the sum of its proton and neutron parts? | equal to the neighboring ridges within 0.35 MeV for ¹⁶O, ²⁸Si, ⁴⁸Ca, ⁵⁶Ni, ²⁰⁸Pb, that is 1.1 ± 0.3 MeV more than a smooth liquid drop; not for ⁴⁰Ca and ³⁴Si | measured masses |
| Isospin ladder T = 0, 1, 2 | ratio 3.09 for A = 60–96 (T(T+1): 3); odd nuclei 2.58 ± 0.16 (T(T+1): 2.67) | T = 2 states measured up to A = 60 |
| Wigner coefficient | 47/A MeV up to ⁹⁶Cd | above A = 76 one mirror mass per nucleus |
| Shape of the Wigner cusp | confined to N = Z in the data; HFB-27 and BSkG4 contain the full strength but smear it over the neighbors; six models compared, the newest available of each family | [table](data/all%20mass%20models.csv) |
| T = 1 proton–neutron pairs | energy 152/A MeV; no broken pair | measured masses |
| T = 0 condensate | no sign up to A = 94 (7⁺ state of ⁹⁴Ag: d/W = 0.61 ± 0.09) | measured masses |
| Predicted masses of ⁸⁶Tc, ⁹⁰Rh, ⁹⁴Ag, ⁹⁸In | 0.6–1.4 MeV more bound than the AME2026 extrapolation | prediction, two methods (⁹⁸In: one) |
| Superallowed decays | ⁷⁸Y and ⁸²Nb with measured masses: strength 2.02 ± 0.20 and 1.75 ± 0.20 (expected 2). ⁹⁰Rh and ⁹⁴Ag agree with the predicted masses | half-lives limit the precision |
| ⁸⁶Tc and ⁹⁸In | live too long for the predicted masses; ⁹⁸In by 0.68 MeV in mass | open contradiction |
| Low-lying Gamow–Teller strength, T_z = −1 | 0.25 ± 0.03 at ⁶²Ge, 1.03 ± 0.24 at ⁷⁴Sr | 3.2 standard deviations, rests mainly on the half-life of ⁷⁴Sr |
| ¹⁰⁰Sn, comparison with other double closures | −56.71 ± 0.26 MeV (three estimates) | assumes that ¹⁰⁰Sn behaves like ⁵⁶Ni |
| ¹⁰⁰Sn, Gamow–Teller energies of 21 neighbors | −56.55 ± 0.13 MeV; mean of both −56.58 ± 0.11 MeV, B(GT) = 4.8 ± 0.7 | 2.2 standard deviations from AME2026 (−57.15 ± 0.24 MeV); the N = 50 gap favors AME2026 |
| β-decay energies in AME2026 | A = 76–90: 18 of 38 values too low, none too high, median −0.38 MeV; AME2026 uses none of them | test against measured masses |
| Rejected energies of ⁹⁰Rh, ⁹⁴Ag, ⁹⁸In | agree with isospin symmetry within 0.9, 1.2 and 0.3 standard deviations; the values that replace them treat these nuclei like ordinary odd–odd nuclei | measured with errors of 0.4–1.3 MeV |
| ⁷⁰Br | two mass relations support the rejection of the Penning-trap mass of 2009 (5 standard deviations) | a new measurement is needed |
| Without any decay energy | only δα(⁹⁶Cd) and three values at ¹⁰⁰Sn change | [table](data/what%20depends%20on%20100Sn.csv) |
| ¹²⁶Pd | the only missing mass for the same test at ¹³²Sn | proposed measurement |

In all figures a filled symbol is a measured value. An open symbol contains a predicted, extrapolated or mirror-derived mass, or shows a model.

## Limits

- The rule for double closures rests on five nuclei and is empirical. ⁴⁰Ca and ³⁴Si do not follow it.
- The calculated half-lives of ⁸⁶Tc (37 ms) and ⁹⁸In (23 ms) are shorter than the measured ones (55 and 30 ms). The cause is not known.
- ⁷⁰Br has an estimated mass in AME2026, because its measured value is rejected. The strengths of ⁷⁰Kr depend on it.
- For ¹⁰⁰Sn a single 1⁺ state is assumed to carry the whole strength.
- The masses of nuclei with N < Z beyond A = 79 are predictions from mirror nuclei with uncertainties near 0.1 MeV per unit of N − Z.
- The statement on the use of AI is not in the paper; it is left to the author.

## Folders

| Folder | Content |
|---|---|
| [manuscript](manuscript) | Finished papers, English and Chinese |
| [text](text) | Source text; numbers stand as placeholders and are filled in by script 3 |
| [figures](figures) | 21 figures as PDF and PNG |
| [data](data) | One table per quantity, column names in the first line |
| [inputs](inputs) | [six mass models](inputs/mass%20models.csv) with their [sources](inputs/mass%20models%20sources.csv); 184 β⁺ and electron-capture energies near N = Z with their labels, taken from Table I of AME2026 Part I |
| [results](results) | [numbers.json](results/numbers.json), [numbers beta.json](results/numbers%20beta.json) and [numbers decay.json](results/numbers%20decay.json), every number quoted in the text; [check.txt](results/check.txt), result of the independent check |
| [shell model](shell%20model/README.md) | KSHELL calculations of Gamow–Teller strength: scripts, inputs, results, [manual](shell%20model/Manual%20EN.md) |
| [code](code) | Programs 1, 1b, 1c and 2 to 6, run in this order by [run all.sh](code/run%20all.sh) |

The companion paper on all mass filters is in [Revision 2026-12-22](../Revision%202026-12-22/README.md).
