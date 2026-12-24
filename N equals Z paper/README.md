# Nuclear masses along N = Z

**English** · [中文](README%20ZH.md)

A separate paper on nuclei with N ≈ Z. It asks how much of the extra binding comes from the Wigner energy, how much from proton–neutron pairs and how much from double magicity. All values come from measured AME2026 masses; ⁸⁰Zr is taken from AME2026 only.

## Read first

| Document | English | 中文 |
|---|---|---|
| Paper, 1.2 ± 0.3 | [PDF](manuscript/EN/NZ_EN.pdf) · [TeX](manuscript/EN/NZ_EN.tex) · [ZIP](manuscript/EN/NZ_EN_submission.zip) | [PDF](manuscript/ZH/NZ_ZH.pdf) · [TeX](manuscript/ZH/NZ_ZH.tex) · [ZIP](manuscript/ZH/NZ_ZH_submission.zip) |
| Paper, 1.2(3) | [PDF](manuscript/EN/NZ_EN_parentheses.pdf) · [TeX](manuscript/EN/NZ_EN_parentheses.tex) · [ZIP](manuscript/EN/NZ_EN_parentheses_submission.zip) | [PDF](manuscript/ZH/NZ_ZH_parentheses.pdf) · [TeX](manuscript/ZH/NZ_ZH_parentheses.tex) · [ZIP](manuscript/ZH/NZ_ZH_parentheses_submission.zip) |
| All 13 figures with captions, data and programs | [Figure atlas](Figure%20atlas%20EN.md) | [图集](Figure%20atlas%20ZH.md) |
| How to repeat and change everything | [Manual](Manual%20EN.md) | [手册](Manual%20ZH.md) |
| More physics near N = Z | [Further ideas](Further%20ideas%20EN.md) | [更多想法](Further%20ideas%20ZH.md) |
| Every file with a description and link | [File list](File%20list.csv) | same file |

## Main results

| Result | Value | Status |
|---|---|---|
| α gap at N = Z, free of the Wigner cusp | ⁵⁶Ni 5.31 MeV, ¹⁰⁰Sn 9.1 ± 0.3 MeV, ⁸⁰Zr only 0.32 ± 0.02 MeV | measured masses |
| Is a double closure the sum of its proton and neutron parts? | yes within 0.35 MeV for ¹⁶O, ²⁸Si, ⁴⁸Ca, ⁵⁶Ni, ²⁰⁸Pb; no for ⁴⁰Ca and ³⁴Si | measured masses |
| Wigner coefficient | 47/A MeV up to ⁹⁶Cd; HFB-27 and BSkG4 give less than half | above A = 76 one mirror mass per nucleus |
| T = 1 proton–neutron pairs | energy 152/A MeV; no broken pair | measured masses |
| T = 0 condensate | no sign up to A = 82 | measured masses |
| Predicted masses of ⁸⁶Tc, ⁹⁰Rh, ⁹⁴Ag, ⁹⁸In | 0.6–1.4 MeV more bound than the AME2026 extrapolation | prediction, two methods (⁹⁸In: one) |
| ¹⁰⁰Sn | near −56.5 MeV if its closures add up | indication, 1.9 standard deviations |
| ¹²⁶Pd | the only missing mass for the same test at ¹³²Sn | proposed measurement |

## Limits

- The sum rule for double closures rests on five nuclei. ⁴⁰Ca and ³⁴Si do not follow it.
- The calculated half-lives of ⁸⁶Tc and ⁹⁸In are still shorter than the measured ones.
- The masses of nuclei with N < Z beyond A = 79 are predictions from mirror nuclei with uncertainties near 0.1 MeV per unit of N − Z.
- The statement on the use of AI is not in the paper; it is left to the author.

## Folders

| Folder | Content |
|---|---|
| [manuscript](manuscript) | Finished papers, English and Chinese |
| [text](text) | Source text; numbers stand as placeholders and are filled in by script 3 |
| [figures](figures) | 13 figures as PDF and PNG |
| [data](data) | One table per quantity, column names in the first line |
| [results](results) | [numbers.json](results/numbers.json), every number quoted in the text; [check.txt](results/check.txt), result of the independent check |
| [code](code) | Programs 1 to 6, run in this order by [run all.sh](code/run%20all.sh) |

The companion paper on all mass filters is in [Revision 2026-12-22](../Revision%202026-12-22/README.md).
