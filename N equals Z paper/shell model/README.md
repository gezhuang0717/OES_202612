# Gamow–Teller strength from the shell model

[Paper](../README.md) · **English** · [中文](README%20ZH.md) · **[Manual: install, prepare, run, use, change](Manual%20EN.md)**

The strengths that the paper extracts from masses and half-lives are calculated here with the open code [KSHELL](https://github.com/GaffaSnobb/kshell) ([paper](https://doi.org/10.1016/j.cpc.2019.06.011)). The results are Sec. X and Figs. 12, S8 and S9 of the paper.

## Results

| Question | Answer |
|---|---|
| Effective B(GT) of ⁴⁶Cr, ⁵⁰Fe, ⁵⁴Ni | calculated 0.39, 0.37, 0.36 with KB3G and the usual quenching q = 0.74; from mass and half-life 0.35, 0.42, 0.34. No parameter adjusted |
| ⁴²Ti, ⁵⁸Zn | 1.91 and 0.51, measured 1.31 and 0.39 ± 0.05 |
| ⁶²Ge, ⁶⁶Se | 1.08 and 0.76 with JUN45, measured 0.25 ± 0.03 and 0.49 ± 0.15. A closed ⁵⁶Ni core is not good enough |
| B(GT) of ¹⁰⁰Sn | 3.9 ± 0.4 = calculated ratio ¹⁰⁰Sn/⁹⁸Cd (1.35 ± 0.08) × measured ⁹⁸Cd (2.90 ± 0.22). Decay of 2019: 4.4 (0.5 standard deviations away). Decay of 2012: 9.3 (2.2 away) |
| Is the strength of ¹⁰⁰Sn in one state? | yes, 99% in the calculation |

## Files

| Place | Content |
|---|---|
| [code/1 install KSHELL.sh](code/1%20install%20KSHELL.sh) | downloads and compiles KSHELL |
| [code/shell_model.py](code/shell_model.py) | writes interactions, partitions and inputs, runs KSHELL, reads the results |
| [code/2 run KSHELL.py](code/2%20run%20KSHELL.py) | all runs of the paper, one line per nucleus |
| [code/3 analyze and draw.py](code/3%20analyze%20and%20draw.py) | tables and figures from the saved results, KSHELL not needed |
| [interactions](interactions) | the surface delta interactions made here |
| [runs](runs) | input, partition and shortened output of every run |
| [results/runs](results/runs) | one result file per run: energy, occupation numbers, strength function |
| [Tz=-1 effective strength.csv](results/Tz%3D-1%20effective%20strength.csv) | calculated and measured effective B(GT) |
| [ratio of tin-100 to cadmium-98.csv](results/ratio%20of%20tin-100%20to%20cadmium-98.csv) | the ratio for each interaction |
| [N=50 strengths.csv](results/N%3D50%20strengths.csv), [strength functions.csv](results/strength%20functions.csv) | all strengths |
| [checks.json](results/runs/checks.json) | tests: Ikeda sum rule, isospin symmetry, SU(4) limit |

## Can it be better?

KSHELL itself is not the limit. In order of benefit for the effort:

1. **Larger space for ⁵⁸Zn, ⁶²Ge and ⁶⁶Se:** f7/2 together with p3/2, f5/2, p1/2 and g9/2. Needs a cluster. It tests whether the small strength of ⁶²Ge comes from excitations of ⁵⁶Ni.
2. **Realistic interaction for ¹⁰⁰Sn:** calculated with the open codes NuHamil and imsrg++, which write files for KSHELL. Then the ratio to ⁹⁸Cd and the quenching factor are not needed.
3. **⁷⁰Kr and ⁷⁴Sr:** deformed nuclei with too many states for a full calculation. Monte Carlo shell model or a deformed mean field with QRPA.

Details are in [section 12 of the manual](Manual%20EN.md#12-limits-and-better-options).

## Limits

The surface delta interaction is schematic: only the ratio of neighboring nuclei is used. Its uncertainty covers four choices of the interaction, not a different space. The spaces of ⁵⁰Fe, ⁵⁴Ni, ⁵⁸Zn and ⁶⁶Se are truncated (Fig. S9).
