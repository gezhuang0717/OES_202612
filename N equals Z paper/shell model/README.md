# Gamow–Teller strength from the shell model

[Paper](../README.md) · **English** · [中文](README%20ZH.md) · **[Manual: install, prepare, run, use, change](Manual%20EN.md)**

The strengths that the paper extracts from masses and half-lives are calculated here with the open code [KSHELL](https://github.com/GaffaSnobb/kshell) ([paper](https://doi.org/10.1016/j.cpc.2019.06.011)). The results are Sec. X and Figs. 12, S8 and S9 of the paper.

## From zero to every figure

Five steps. Steps 1 to 3 need KSHELL; steps 4 and 5 work without it, because every result is saved here.

| Step | Command (in the folder `code`) | Time | What you get |
|---|---|---|---|
| 0. Download | `git clone https://github.com/gezhuang0717/OES_202612.git` then `cd "OES_202612/N equals Z paper/shell model/code"` | 2 min | this folder |
| 1. Install KSHELL | `sh "1 install KSHELL.sh"` then `export KSHELL_DIR=~/kshell` | 1 min | the program `kshell.exe` ([Manual, section 2](Manual%20EN.md#2-install)) |
| 2. First run | `python3 "2 run KSHELL.py" "42Ti"` | 5 s | [results/runs/42Ti.json](results/runs/42Ti.json): total B(GT) = 6.00 |
| 3. All runs of the paper | `python3 "2 run KSHELL.py"` | 2 hours, 2 processors, 4 GB | 40 result files, [listed here with inputs and outputs](All%20runs%20EN.md) |
| 4. Tables and figures | `python3 "3 analyze and draw.py"` | 10 s | the tables in [results](results) and Figs. 12, S8, S9 |
| 5. Table of all runs | `python3 "4 list all runs.py"` | 1 s | [All runs EN.md](All%20runs%20EN.md), [all runs.csv](results/all%20runs.csv) |

How the inputs are written, what every line of an input file means, and how to calculate another nucleus: [Manual](Manual%20EN.md), sections 4, 5 and 9. The physics in one page: [section 1](Manual%20EN.md#1-what-kshell-does).

## Figure, program, data

| Figure | Shows | Drawn by | Reads | Redraw |
|---|---|---|---|---|
| [Fig. 12](../figures/Fig%2012.png) | theory with uncertainties against measured strength; ¹⁰⁰Sn against the decay energy | [3 analyze and draw.py](code/3%20analyze%20and%20draw.py) | [theory with uncertainties.csv](results/theory%20with%20uncertainties.csv), [strength functions.csv](results/strength%20functions.csv), [ratio of tin-100 to cadmium-98.csv](results/ratio%20of%20tin-100%20to%20cadmium-98.csv) | `python3 "3 analyze and draw.py"` |
| [Fig. S8](../figures/Fig%20S8.png) | calculated strength functions of seven nuclei | same | [strength functions.csv](results/strength%20functions.csv) | same |
| [Fig. S9](../figures/Fig%20S9.png) | truncation, second interaction and total uncertainty | same | [Tz=-1 effective strength.csv](results/Tz%3D-1%20effective%20strength.csv), [N=50 strengths.csv](results/N%3D50%20strengths.csv) | same |

Colors, titles, axis ranges and the quenching factor: [Manual, section 10](Manual%20EN.md#10-change-the-figures).

## Results

| Question | Answer |
|---|---|
| Effective B(GT) of ⁴⁶Cr, ⁵⁰Fe, ⁵⁴Ni | calculated 0.41 ± 0.02, 0.38 ± 0.02, 0.30 ± 0.06; from mass and half-life 0.35 ± 0.02, 0.42 ± 0.02, 0.34 ± 0.02. Quenching q = 0.744 ± 0.015, no parameter adjusted |
| ⁵⁸Zn | calculated 0.48 ± 0.14, measured 0.39 ± 0.05 |
| ⁴²Ti | calculated 2.04 ± 0.14, measured 1.31 ± 0.03. Excitations of ⁴⁰Ca are missing |
| ⁶²Ge | measured 0.25 ± 0.03. Closed ⁵⁶Ni core: 1.09 (JUN45), 0.71 (GXPF1A). At most one hole in f7/2: 0.33 (GXPF1A, not converged). **Excitations of ⁵⁶Ni explain most of the small strength** |
| ⁶⁶Se | 0.77 (JUN45), 0.63 (GXPF1A, closed f7/2), measured 0.49 ± 0.15 |
| Theory uncertainty | difference of two interactions, truncation, quenching, 1σ of the decay energy: [table](results/theory%20with%20uncertainties.csv), Fig. S9 |
| B(GT) of ¹⁰⁰Sn | 3.9 ± 0.4 = calculated ratio ¹⁰⁰Sn/⁹⁸Cd (1.35 ± 0.08) × measured ⁹⁸Cd (2.90 ± 0.22). Decay of 2019: 4.4 (0.5 standard deviations away). Decay of 2012: 9.3 (2.2 away) |
| Is the strength of ¹⁰⁰Sn in one state? | yes, 99% in the calculation |

## Files

| Place | Content |
|---|---|
| [code/1 install KSHELL.sh](code/1%20install%20KSHELL.sh) | downloads and compiles KSHELL |
| [code/shell_model.py](code/shell_model.py) | writes interactions, partitions and inputs, runs KSHELL, reads the results |
| [code/2 run KSHELL.py](code/2%20run%20KSHELL.py) | all runs of the paper, one line per nucleus |
| [code/3 analyze and draw.py](code/3%20analyze%20and%20draw.py) | tables and figures from the saved results, KSHELL not needed |
| [code/4 list all runs.py](code/4%20list%20all%20runs.py) | writes the table of all runs: [All runs EN.md](All%20runs%20EN.md), [all runs.csv](results/all%20runs.csv) |
| [interactions](interactions) | the surface delta interactions made here |
| [runs](runs) | input, partition and shortened output of every run |
| [results/runs](results/runs) | one result file per run: energy, occupation numbers, strength function |
| [Tz=-1 effective strength.csv](results/Tz%3D-1%20effective%20strength.csv) | calculated and measured effective B(GT) |
| [ratio of tin-100 to cadmium-98.csv](results/ratio%20of%20tin-100%20to%20cadmium-98.csv) | the ratio for each interaction |
| [theory with uncertainties.csv](results/theory%20with%20uncertainties.csv) | mean of the interactions, the four parts of the uncertainty, measured value |
| [N=50 strengths.csv](results/N%3D50%20strengths.csv), [strength functions.csv](results/strength%20functions.csv) | all strengths |
| [checks.json](results/runs/checks.json) | tests: Ikeda sum rule, isospin symmetry, SU(4) limit |

## Can it be better?

KSHELL itself is not the limit. In order of benefit for the effort:

1. **Larger space for ⁵⁸Zn, ⁶²Ge and ⁶⁶Se:** two and more holes in f7/2, together with p3/2, f5/2, p1/2 and g9/2. Needs a cluster. One hole already lowers ⁶²Ge from 0.71 to 0.33; the next step shows whether this is final.
2. **Realistic interaction for ¹⁰⁰Sn:** calculated with the open codes NuHamil and imsrg++, which write files for KSHELL. Then the ratio to ⁹⁸Cd and the quenching factor are not needed.
3. **⁷⁰Kr and ⁷⁴Sr:** deformed nuclei with too many states for a full calculation. Monte Carlo shell model or a deformed mean field with QRPA.

Details are in [section 12 of the manual](Manual%20EN.md#12-limits-and-better-options).

## Limits

The surface delta interaction is schematic: only the ratio of neighboring nuclei is used. Its uncertainty covers four choices of the interaction, not a different space. The spaces of ⁵⁰Fe, ⁵⁴Ni, ⁵⁸Zn, ⁶²Ge (GXPF1A) and ⁶⁶Se are truncated (Fig. S9). For ⁶⁶Se there is no truncation error, because only one space was calculated. The interaction `jj44pna.snt` that comes with KSHELL is not usable here: its proton and neutron parts differ and isospin is not conserved.
