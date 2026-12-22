# How to redo and change the revision

## Needs
Python 3.10 or newer with numpy, pandas, scipy, matplotlib and fonttools. TeX Live with REVTeX 4.2 and xeCJK. Clone the whole repository, because the scripts read `LD2026/input` and `UQ/data`.

## Redo everything
- Linux or macOS: `sh "Revision 2026-12-22/code/run all.sh"`. With the extra word `tex` only the manuscripts are rebuilt.
- Windows: open a terminal in `Revision 2026-12-22\code` and run the scripts in the order of their numbers, for example `python "1 statistics.py"`. Then run `pdflatex OES_EN` three times in `manuscript\EN` and `xelatex OES_ZH` three times in `manuscript\ZH`. Script 4 restores the older Chinese font files, which lack a few new characters: afterwards take the two files in `manuscript/ZH/fonts` from GitHub again, or run `make Chinese font subset.py` on Linux with fonts-noto-cjk.

| Script | Does | Writes |
|---|---|---|
| 1 statistics.py | parity contrast, closures, T_n, liquid-drop scores, 80Y | results/ |
| 2 plot 3D examples.py | Figs. S1–S14, each value recomputed from the AME2026 table and compared with UQ/data/filters.csv | figures/, data for 3D figures/ |
| 3 plot figures 6 8 and S15.py | Figs. 6, 8, S15 (6 and 8 in English and Chinese) | figures/ |
| 4 build manuscript.py | puts text/ and the tables into the 20 December TeX | manuscript/ |
| 5 check numbers.py | compares numbers quoted in the text with results/ | screen |

## Change something
- **Text**: edit the files in `text/` (`_EN`, `_ZH`), then run script 4. `edits.py` holds single replacements. Script 4 overwrites the TeX in `manuscript/`, so edit that TeX directly only when you no longer need script 4.
- **Region, chains, guide lines of a 3D figure**: the line of that figure in `CASES` of script 2. `Z=(a,b)`, `N=(a,b)` set the range, `pick` the two chains, `guide` the dashed lines, `w` the width of the arsinh colour scale in keV (leave it out for a linear scale).
- **View, size, colours**: `view_init(29,-59)`, `figsize`, `DIV` and `SEQ` in script 2.
- **Labels and titles of Figs. 6 and 8**: the `T('...')` strings and the dictionary `ZH` in script 3.
- **Captions of S1–S14**: `text/supplement.py`.
- **Condition on N−Z**: `CUT=4` in script 1. Then update the text.

## Columns of the 3D data files
`Z, N`; `x, y` plotted coordinates (x = N+1/2 for K and the parity average); `AME2026_keV`, `sigma_diag_keV`; `AME2020_keV`, `sigma2020_diag_keV`, `AME2020_extrapolated`; `LD9_keV`; `plotted_keV`. All values in keV, uncertainties one standard deviation from diagonal propagation.

## Same plot on the JYU website
Open https://users.jyu.fi/~zgexy/CoN_PT/, choose the filter under "Colour by" (map) or "Quantity" (chain), choose measured AME inputs, press CSV. Ready 3D views: https://users.jyu.fi/~zgexy/oes/atlas.html
