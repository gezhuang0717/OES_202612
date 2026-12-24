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
git checkout claude/revision-2026-12-22
cd "N equals Z paper/code"
pip install -r requirements.txt
```

The scripts need the neighboring folders `LD2026` and `Revision 2026-12-22`, so clone the whole repository. The scripts were run on Linux. On Windows run the six commands below one by one instead of `run all.sh`. Script 3 looks for the CJK font at a Linux path; on other systems compile the finished `NZ_ZH.tex` directly, its font is in the folder `fonts`.

## 2. Run

| Command | Reads | Writes |
|---|---|---|
| `python "1 analysis.py"` | AME2026, NUBASE2026, four mass models | all tables in `data`, `results/numbers.json` |
| `python "2 draw figures.py"` | `data`, `results/numbers.json` | `figures/Fig 1.pdf` to `Fig S5.pdf` and PNG |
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
| `xi(z,n)` | remainder of a double closure | keV |
| `dV(z,n)`, `dV1(z,n)` | double difference δVpn, even–even and odd–odd | keV |
| `W(z)` | Wigner coefficient at N = Z | keV |
| `rung(z,n)`, `dterm(z)` | odd–odd nucleus against its neighbors; T = 0 term | keV |
| `mirror(z,n)`, `analog(z)`, `ladder(z)` | predicted masses | keV |
| `halflife(z,m)` | superallowed half-life for the mass m | ms |

`value(filter, MODEL['WS4'])` gives the same quantity in a model. The names are WS4, HFB-27, FRDM-2012 and BSkG4.

## 4. Add a filter

A filter is a dictionary with one weight per nucleus. Add one line to `masses.py`:

```python
def my_filter(z,n):return {(z+2,n):1,(z,n):-2,(z-2,n):1}
```

Test its response to the Wigner cusp before you use it: `value(my_filter(40,40),{(z,n):(abs(n-z),0) for z in range(30,52) for n in range(30,52)})`. A result of 0 means that the cusp cancels.

## 5. Change a figure

Every figure is one function in `2 draw figures.py`: `f1` to `f8` and `s1` to `s5`. `python "2 draw figures.py" 5 S2` redraws only Figs. 5 and S2.

| To change | Where |
|---|---|
| colors, fonts, frame, legend | block `STYLE` at the top |
| title, axis label, range | `set_title`, `xlabel=`, `ylabel=`, `xlim=`, `ylim=` in the function |
| magic-number lines | `shell(ax,(28,40,56,100))` |
| labels of nuclei | the tuples in front of `note(...)`: Z, A and the shift in points |
| models and their colors | dictionary `MOD` |
| caption | `text/paper_EN.tex` and `text/paper_ZH.tex`, then script 3 |

## 6. Change the text

Edit the files in `text`. Numbers stand as `[[da56:2]]` (value with 2 decimals) or `[[da100:uda100:1]]` (value and uncertainty). The names are in `results/numbers.json`. Script 3 fills them in, so text and data cannot disagree. References are sorted in the order of citation.

## 7. Use other masses

Replace a value for a test: `t=dict(M26);t[50,50]=(-56488,160);value(da(50,50),t)`. To use a new mass table, put it in `LD2026/input` in the AME format and change its name in the line `A26,A20=...` of `masses.py`.
