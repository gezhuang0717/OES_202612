# How to redo and change the revision

**New to this? Start with the [step-by-step guide](Book%20of%20mass%20filters/Step%20by%20step%20EN.pdf).** The formulas are derived in the [Book of mass filters](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20EN.pdf).

## Needs
Python 3.10 or newer with numpy, pandas, scipy, matplotlib and fonttools. TeX Live with REVTeX 4.2 and xeCJK. Clone the whole repository, because the scripts read `LD2026/input` and `UQ/data`.

## Redo everything
- Linux or macOS: `sh "Revision 2026-12-22/code/run all.sh"`. With the extra word `tex` only the manuscripts are rebuilt.
- Windows: open a terminal in `Revision 2026-12-22\code` and run the scripts in the order of their numbers, for example `python "1 statistics.py"`. Then run `pdflatex OES_EN` three times in `manuscript\EN` and `xelatex OES_ZH` three times in `manuscript\ZH`. Script 4 restores the older Chinese font files, which lack a few new characters: afterwards take the two files in `manuscript/ZH/fonts` from GitHub again, or run `make Chinese font subset.py` on Linux with fonts-noto-cjk.

| Script | Does | Writes |
|---|---|---|
| 1 statistics.py | parity contrast, closures, T_n, liquid-drop scores, 80Y | results/ |
| 2 plot 3D examples.py | Figs. 12 (K90), S1–S14 and S21–S24, each value recomputed from the AME2026 table and compared with UQ/data/filters.csv | figures/, data for 3D figures/ |
| 3 plot figures 6 8 and S15.py | Figs. 6, 8, S15 (6 and 8 in English and Chinese) | figures/ |
| 4 build manuscript.py | puts text/ and the tables into the 20 December TeX | manuscript/ |
| 5 check numbers.py | compares numbers quoted in the text and captions with the data files | screen |
| 6 make model masses.py FOLDER | collects WS4, HFB-27, FRDM-2012 and BSkG4 from the raw tables in downloads/research/OES_Models.zip (needed only to add a model) | inputs/model_masses.csv |
| 7 plot published cases.py | Figs. S17–S20, S25 (four models, chain by chain) and S26 (heat map of model errors) | figures/, data for published cases/ |
| 16 plot chart of nuclides.py | Figs. S27–S34: whole chart with magnified regions, 3D landscape, AME2020 to AME2026, model errors, pairing gaps, useful unmeasured masses, δVpn minus liquid drop. To magnify another region change its line `(title, first N, last N, first Z, last Z)` | figures/, data for the whole chart/ |
| 17 plot reading guide.py | Fig. S35: measured chains beside level sketches. The explanations of all figures are in `text/physics.py`: edit there, then run script 4 and script 8 | figures/, data for published cases/ |
| 8 atlas file list and ZIPs.py | figure atlas, file list and submission ZIPs, after the PDFs are compiled | Figure atlas.md, figure previews/, File list.csv, ZIPs |
| 9 draw other main figures.sh | Figs. 1–5, 7, 9–11, 13 and S16: runs the original scripts on temporary copies and applies the common style (needs a Unix shell; on Windows use Git Bash or WSL, and Noto Sans CJK for the Chinese figures) | figures/, data for main figures/ |
| 10 build book.py | checks all filter formulas, then builds the book and the step-by-step guide from `text/book_*.md` and `text/steps_*.md` (needs pandoc and xelatex) | Book of mass filters/ |
| 11 calculate one filter.py FILTER Z N | one filter with every mass, weight and product | screen |
| 12 independent check.py | recalculates every filter value from the original mass tables with separate code | results/independent check.txt |
| 13 check tables and captions.py | tables, captions, English against Chinese | screen |
| 14 write READMEs.py | front pages and folder READMEs | README files |
| restyle.py | the common frame: closed, black, ticks inside; writes the plotted values of the older scripts | used by scripts 2, 3, 7, 9 and 10 |

## Change something
- **Text**: edit the files in `text/` (`_EN`, `_ZH`), then run script 4. `edits.py` holds single replacements. Script 4 overwrites the TeX in `manuscript/`, so edit that TeX directly only when you no longer need script 4.
- **Region, chains, guide lines of a 3D figure**: the line of that figure in `CASES` of script 2. `Z=(a,b)`, `N=(a,b)` set the range, `pick` the two chains, `w` the width of the arsinh colour scale in keV (leave it out for a linear scale).
- **Styles in a 3D figure**: (a) columns, (b) ridges, (c) map with the critical points framed and named at its right edge, (d) local peak or dip = value(N) − ½[value(N−2) + value(N+2)], (e,f) chains with four models, (g,h) model minus AME2026. All are drawn in `draw()` of script 2, each under a comment with its letter; delete a block to drop a style. `critical(d,c,n=4)` sets how many points are named.
- **Vertical guide lines**: `guides.py` sets them for every figure. Each entry of the tables `N` and `Z` gives the number, the kind (C closed shell, G gap, D deformation, P proposed, M middle of the shell) and the elements it holds for. Add or remove an entry and run the plotting scripts again. The captions of the 3D figures follow automatically.
- **View, size, colours**: in script 2 `view_init(29,-59)` for (a) and `view_init(34,-68)` for (b), `figsize`, `PAL` (one palette per quantity: `D3`, `gap`, `Vpn`), `DIV` (signed values), `DEP` (map of local peaks and dips), all three in `colors.py`, `MODEL` (colour, line and marker of the four models, used by script 7 too).
- **Labels and titles of Figs. 6 and 8**: the `T('...')` strings and the dictionary `ZH` in script 3.
- **Explanations of lines, bands and symbols in all captions**: `text/lines.py`.
- **Captions of S1–S14 and S21–S24**: `text/supplement.py`. **Text and captions of Appendix S4 (S17–S20)**: `text/cases_EN.tex` and `cases_ZH.tex`.
- **Numbers in Appendix S4** are not typed. `@{S17,a,gap,12,20}` means figure S17, panel a, filter gap, Z = 12, N = 20, AME2026. Add `,AME2020`, `,WS4` or `,BSkG4` for another table. `@{S21,12,19}` reads a 3D data file (Z, N).
- **Figs. S17–S20**: each figure is one function `S17()` to `S20()` in script 7. The list `C` at its top holds (N, first Z, last Z) in S17 and (Z, first N, last N) in S20. In S18 and S19 change the element and range tuples. Change `ST` for the models and their line styles, `CH` for chain colours and markers, `set_xlabel`, `set_ylabel` and `set_title` for labels, `figsize` for the size, `fig.savefig` for the format.
- **Another model in the plots**: add its column to inputs/model_masses.csv (script 6) and one line to `MODEL` in script 2. Both scripts then draw it.
- **Main-text figures**: they keep their original look. Frame and ticks of all figures: `closed()` in `restyle.py`. Colours, labels, ranges and content are in the original script named in `Figure atlas.md`. Then run script 9. Fig. 12 is `K90` in script 2.
- **Two versions of the uncertainties**: `OES_EN.tex` and `OES_ZH.tex` are the main versions with 1093.2 ± 4.1. `OES_EN_parentheses.tex` and `OES_ZH_parentheses.tex` give AME values as 1093.2(41), and as integers when the uncertainty is 10 keV or more, 3824(12). Script 4 writes both from the same text, so never edit the second one. Fit results keep ±: list `FITS`. Model values have no uncertainty.
- **Cases of the book**: `text/examples.py`. `map` sets the region, `chains` the 1D curves, `cases` the texts. `<K,62,89>` inserts value and uncertainty. Then run script 10.
- **Spelling**: script 4 writes American spelling in the English paper.
- **Condition on N−Z**: `CUT=4` in script 1. Then update the text.

## Columns of the 3D data files
`Z, N`; `x, y` plotted coordinates (x = N+1/2 for K and the parity average); `AME2026_keV`, `sigma_diag_keV`; `AME2020_keV`, `sigma2020_diag_keV`, `AME2020_extrapolated`; `LD9_keV`; `plotted_keV`; `departure_keV` (value minus mean of the two same-parity neighbours); `WS4_keV`, `HFB27_keV`, `FRDM2012_keV`, `BSkG4_keV`; `named_in_map`. All values in keV, uncertainties one standard deviation from diagonal propagation.

## Columns of the main-figure data files
`panel`, `title`, `kind` (line, point, bar, error bar), `series`, `label`, `x`, `y`; `x_end`, `y_end` give the other end of an error bar or the far corner of a bar.

## Columns of the published-case data files
`panel`, `filter` (gap = δ2n, Vpn = two-step δVpn, oo = one-step odd–odd δVpn, S2n, D3 = Δ³), `table` (AME2026, AME2020, WS4, BSkG4), `Z`, `N`, `value_keV`, `sigma_diag_keV` (0 for models). Positions with extrapolated input are left out.

## Same plot on the JYU website
Open https://users.jyu.fi/~zgexy/CoN_PT/, choose the filter under "Colour by" (map) or "Quantity" (chain), choose measured AME inputs, press CSV. Ready 3D views: https://users.jyu.fi/~zgexy/oes/atlas.html
