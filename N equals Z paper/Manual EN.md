# Manual: from the download to every number and figure

[Front page](README.md) · [中文](Manual%20ZH.md)

## 1. Install

| Program | Used for | Windows | macOS / Linux |
|---|---|---|---|
| Python 3.10 or newer | all scripts | [python.org](https://www.python.org/downloads/) | [python.org](https://www.python.org/downloads/) or the package manager |
| TeX Live | papers | [tug.org/texlive](https://tug.org/texlive/) | [MacTeX](https://tug.org/mactex/) or the package manager |
| Font Noto Serif CJK | only to rebuild the font of the Chinese paper | — | `fonts-noto-cjk` |
| pandoc | only script 6 | [pandoc.org](https://pandoc.org/installing.html) | [pandoc.org](https://pandoc.org/installing.html) |

```
git clone https://github.com/gezhuang0717/OES_202612.git
cd OES_202612
git checkout claude/nz-paper-2026-12-25   # not needed after the branch has been merged into main
cd "N equals Z paper/code"
pip install -r requirements.txt
```

The scripts need the neighboring folders `LD2026` and `Revision 2026-12-22`, so clone the whole repository. The scripts were run on Linux. On Windows run the eight commands below one by one instead of `run all.sh`. Script 3 looks for the CJK font at a Linux path; on other systems compile the finished `NZ_ZH.tex` directly, its font is in the folder `fonts`.

## 2. Run

| Command | Reads | Writes |
|---|---|---|
| `python "1 analysis.py"` | AME2026, NUBASE2026, `inputs/mass models.csv` (14 models) | all tables in `data`, `results/numbers.json` |
| `python "1b beta decay.py"` | AME2026, NUBASE2026, results of script 1 | nine tables in `data`, `results/numbers beta.json` |
| `python "1c decay data in AME2026.py"` | `inputs/decay energies in AME2026.csv`, results of scripts 1 and 1b | four tables in `data`, `results/numbers decay.json` |
| `python "2 draw figures.py"` | `data`, `results` | `figures/Fig 1` to `Fig 11`, `Fig S1` to `Fig S7`, PDF and PNG |
| `python "3 build manuscript.py"` | `text`, `results`, `figures` | the four papers in `manuscript` |
| `python "4 check numbers.py"` | the raw AME2026 table | `results/check.txt` |
| `python "5 first look at further ideas.py"` | AME2026 | two tables `data/idea ...csv` |
| `python "6 atlas file list and ZIPs.py"` | everything above | figure atlas, file list, ZIPs |

`masses.py` is imported by the others. It reads the mass tables and defines the filters. Script 4 does not use it: it computes the same quantities from binding energies and α-decay energies, so an error in `masses.py` would show up.

To compile a paper by hand: `pdflatex NZ_EN.tex` three times in `manuscript/EN`, `xelatex NZ_ZH.tex` three times in `manuscript/ZH`.

## 3. Calculate a filter yourself

Example, the α gap of ⁵⁶Ni (Z = N = 28). Mass excesses from AME2026 in keV:

```python
from masses import *
M26[30,30], M26[26,26], M26[28,28]     # 60Zn, 52Fe, 56Ni: (value, uncertainty)
value(da(28,28))                       # (5312..., ...) keV
```

By hand: δα = ME(⁶⁰Zn) + ME(⁵²Fe) − 2 ME(⁵⁶Ni).

| Function | Quantity | Unit |
|---|---|---|
| `d2n(z,n)`, `d2p(z,n)` | two-neutron and two-proton gap | keV |
| `da(z,n)` | α gap, no Wigner cusp | keV |
| `rem(z,n)` | remainder of a double closure | keV |
| `dV(z,n)`, `dV1(z,n)` | double difference δVpn, even–even and odd–odd | keV |
| `W(z)` | Wigner coefficient at N = Z | keV |
| `rung(z,n)`, `dterm(z)` | odd–odd nucleus against its neighbors; T = 0 term | keV |
| `mirror(z,n)`, `analog(z)`, `ladder(z)` | predicted masses | keV |
| `halflife(z,m)` | superallowed half-life for the mass m | ms |
| `rate(Q,z,a)` | rate function f of positron decay and electron capture; Q in keV, z of the parent | — |

**Strength from a mass and a half-life.** Example ⁶²Ge, T½ = 73.5 ms, decay to the analog state (ground state of ⁶²Ga):

```python
Q=M26[32,30][0]-M26[31,31][0]          # 9697.6 keV
S=2*FT/(rate(Q,32,62)*0.0735)          # 2.40; the Fermi strength is 2
(S-2)/1.2754**2                        # 0.25, effective B(GT)
```

A result below 2 (below 1 for mirror nuclei) means that the mass or the half-life is wrong. For a transition to an excited state subtract its energy from Q and divide the half-life by the branching ratio: B(GT) = KGT·branch/(f·T½).

`value(filter, MODEL['WS4'])` gives the same quantity in a model. `MODEL` holds the six models drawn in the figures: WS4, HFB-27, FRDM-2012, BSkG4, HFB-D1M and KTUY05. `MODEL_ALL` holds all 14. To add a model, add a column to `inputs/mass models.csv` (mass excess in keV) and its name to `MODEL_ALL` in `masses.py`; to draw it, add it to `MODEL` and to `MOD` in script 2.

### Which decay energies does AME2026 use?

`inputs/decay energies in AME2026.csv` holds the 184 β⁺ and electron-capture energies with 38 ≤ A ≤ 106 and −4 ≤ N − Z ≤ 4 from Table I of AME2026 Part I. The column `label` has the meaning given there:

| Label | Meaning |
|---|---|
| 1, 2, 3 … | used in the adjustment |
| U | not used, too little weight |
| o | replaced by a newer result of the same group |
| B, C | rejected, conflicts with other data |
| D | rejected, the mass is replaced by an estimate from the trend of the neighbors |
| F | rejected, precision in doubt |

`data/decay energies against masses.csv` compares each value with the difference of the adopted masses. To read the table again from the published PDF (program `pdftotext` needed): `python "1c decay data in AME2026.py" <PDF of Chin. Phys. C 50, 120002>`. To see what changes with another mass of ¹⁰⁰Sn, change the line `T[50,50]=...` in script 1c; the result is `data/what depends on 100Sn.csv`.

## 4. Add a filter

A filter is a dictionary with one weight per nucleus. Add one line to `masses.py`:

```python
def my_filter(z,n):return {(z+2,n):1,(z,n):-2,(z-2,n):1}
```

Test its response to the Wigner cusp before you use it: `value(my_filter(40,40),{(z,n):(abs(n-z),0) for z in range(30,52) for n in range(30,52)})`. A result of 0 means that the cusp cancels.

## 5. Change a figure

Every figure is one function in `2 draw figures.py`: `f1` to `f11` and `s1` to `s7`. Figs. 12, S8 and S9 come from [shell model/code/3 analyze and draw.py](shell%20model/code/3%20analyze%20and%20draw.py). `python "2 draw figures.py" 5 S2` redraws only Figs. 5 and S2.

| To change | Where |
|---|---|
| colors, fonts, frame, legend | block `STYLE` at the top |
| title, axis label, range | `set_title`, `xlabel=`, `ylabel=`, `xlim=`, `ylim=` in the function |
| measured or predicted | `ame(...,True)` or `mfc='white'` gives an open symbol. Rule: filled = measured, open = predicted, extrapolated or model |
| magic-number lines | `shell(ax,(28,40,56,100))` |
| labels of nuclei | the tuples in front of `note(...)`: Z, A and the shift in points |
| models and their colors | dictionary `MOD` |
| 3D walls | function `walls`: it draws from the back to the front, so that a line at the back never crosses a wall in front; `view=(24,-62)` is the direction of view, `LITE` the colors |
| caption | `text/paper_EN.tex` and `text/paper_ZH.tex`, then script 3 |

## 6. Change the text

Edit the files in `text`. Numbers stand as `[[da56:2]]` (value with 2 decimals) or `[[da100:uda100:1]]` (value and uncertainty). The names are in `results/numbers.json`, `results/numbers beta.json` and `results/numbers decay.json`. Script 3 fills them in, so text and data cannot disagree. References are sorted in the order of citation.

## 7. Use other masses

Replace a value for a test: `t=dict(M26);t[50,50]=(-56488,160);value(da(50,50),t)`. To use a new mass table, put it in `LD2026/input` in the AME format and change its name in the line `A26,A20=...` of `masses.py`.
