# OES mass-filter paper: revision of 22–23 December 2026

**English** · [中文](README%20ZH.md)

Everything for the paper is in this folder: the manuscripts, every figure with its data and program, the statistics, a book that derives all filters, and a guide to redo it all. Masses are from AME2026.

## I want to …

| Task | Open |
|---|---|
| read the paper | [Paper, PDF](manuscript/EN/OES_EN.pdf) |
| see what changed | [What changed.md](What%20changed.md) · [changes since arXiv, PDF](manuscript/Changes%20since%20arXiv%20version%20EN.pdf) · [TEX](manuscript/Changes%20since%20arXiv%20version%20EN.tex) · [changes since 20 December, PDF](manuscript/Changes%20since%2020%20December%20EN.pdf) |
| see all figures | [Figure atlas](Figure%20atlas.md) |
| understand a filter | [Book of mass filters](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20EN.pdf) |
| redo a figure or everything | [Step-by-step guide](Book%20of%20mass%20filters/Step%20by%20step%20EN.pdf) |
| change a figure | [Manual](Manual%20EN.md) |
| get the numbers behind a figure | table of figures below |
| submit the paper | [ZIP](manuscript/OES_EN_submission.zip) |
| find any file | [File list.csv](File%20list.csv) |
| read the second paper, on nuclei near N = Z | [Nuclear masses along N = Z](../N%20equals%20Z%20paper/README.md) |

## Documents

| Document | Files |
|---|---|
| Paper, main version, 1093.2 ± 4.1 | [PDF](manuscript/EN/OES_EN.pdf) · [TEX](manuscript/EN/OES_EN.tex) · [ZIP](manuscript/OES_EN_submission.zip) |
| Paper, second version, 1093.2(41) | [PDF](manuscript/EN/OES_EN_parentheses.pdf) · [TEX](manuscript/EN/OES_EN_parentheses.tex) · [ZIP](manuscript/OES_EN_parentheses_submission.zip) |
| Book of mass filters | [PDF](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20EN.pdf) · [DOCX](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20EN.docx) · [HTML](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20EN.html) · [MD](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20EN.md) · [TEX](Book%20of%20mass%20filters/Book%20of%20mass%20filters%20EN.tex) |
| Step-by-step guide | [PDF](Book%20of%20mass%20filters/Step%20by%20step%20EN.pdf) · [DOCX](Book%20of%20mass%20filters/Step%20by%20step%20EN.docx) · [HTML](Book%20of%20mass%20filters/Step%20by%20step%20EN.html) · [MD](Book%20of%20mass%20filters/Step%20by%20step%20EN.md) · [TEX](Book%20of%20mass%20filters/Step%20by%20step%20EN.tex) |
| Manual for changing figures and text | [MD](Manual%20EN.md) |

## How to use the programs

Download, install the packages, and go to the code folder (details for Windows, macOS and Linux are in the step-by-step guide):

```
git clone --depth 1 --branch claude/revision-2026-12-22 https://github.com/gezhuang0717/OES_202612.git
cd OES_202612
pip install -r "Revision 2026-12-22/code/requirements.txt"
cd "Revision 2026-12-22/code"
```

| To | Type |
|---|---|
| calculate one filter, here K for ¹³²Sn | `python "11 calculate one filter.py" K 50 82` |
| redraw one figure, here S6 | `python "2 plot 3D examples.py" S06` |
| check all values | `python "12 independent check.py"` |
| redo everything | `sh "run all.sh"` |

## Figures: picture, data, program

Run the program in the folder `code`. Add the name in brackets to draw only that figure with programs 2 and 7.

| Fig. | What it shows | Picture | Data | Program |
|---|---|---|---|---|
| 1 | Weights and frequency response of the filters | [PDF](manuscript/EN/figures/fig1_kernels.pdf) · [PNG](figure%20previews/Figure%201.png) | [CSV](data%20for%20main%20figures/fig1_kernels.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 2 | OES filters compared with the usual indicators; model scores | [PDF](manuscript/EN/figures/figB_comparison.pdf) · [PNG](figure%20previews/Figure%202.png) | [CSV](data%20for%20main%20figures/figB_comparison.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 3 | Four filters on the nuclide chart | [PDF](manuscript/EN/figures/fig2_maps_neutron.pdf) · [PNG](figure%20previews/Figure%203.png) | [CSV](data%20for%20main%20figures/fig2_maps_neutron.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 4 | Six regions, three chains each, AME2026 | [PDF](manuscript/EN/figures/figC_chains.pdf) · [PNG](figure%20previews/Figure%204.png) | [CSV](data%20for%20main%20figures/figC_chains.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 5 | Six chains with the four models | [PDF](manuscript/EN/figures/figC_models.pdf) · [PNG](figure%20previews/Figure%205.png) | [CSV](data%20for%20main%20figures/figC_models.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 6 | Staggering around shell closures | [PDF](manuscript/EN/figures/figD6_closures.pdf) · [PNG](figure%20previews/Figure%206.png) | [CSV](data%20for%20main%20figures/figD6_closures.csv) | [3](code/3%20plot%20figures%206%208%20and%20S15.py) |
| 7 | Change T_n across the closures, 60 chains | [PDF](manuscript/EN/figures/endpoint.pdf) · [PNG](figure%20previews/Figure%207.png) | [CSV](data%20for%20main%20figures/endpoint.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 8 | Even N and odd N scatter differently | [PDF](manuscript/EN/figures/figE6_parity.pdf) · [PNG](figure%20previews/Figure%208.png) | [CSV](data%20for%20main%20figures/figE6_parity.csv) | [3](code/3%20plot%20figures%206%208%20and%20S15.py) |
| 9 | Odd-proton contrast against δVpn | [PDF](manuscript/EN/figures/figF6_pn.pdf) · [PNG](figure%20previews/Figure%209.png) | [CSV](data%20for%20main%20figures/figF6_pn.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 10 | Odd-proton contrast near ⁵⁶Ni, ¹³²Sn, ²⁰⁸Pb | [PDF](manuscript/EN/figures/figG6_odd_proton.pdf) · [PNG](figure%20previews/Figure%2010.png) | [CSV](data%20for%20main%20figures/figG6_odd_proton.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 11 | Effect of recent mass measurements | [PDF](manuscript/EN/figures/figJ7_recent.pdf) · [PNG](figure%20previews/Figure%2011.png) | [CSV](data%20for%20main%20figures/figJ7_recent.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| 12 | Shell-gap change near N = 90 [K90] | [PDF](manuscript/EN/figures/K90.pdf) · [PNG](figure%20previews/Figure%2012.png) | [CSV](data%20for%203D%20figures/K90.csv) | [2](code/2%20plot%203D%20examples.py) |
| 13 | AME2020 to AME2026: largest changes | [PDF](manuscript/EN/figures/figI6_screen.pdf) · [PNG](figure%20previews/Figure%2013.png) | [CSV](data%20for%20main%20figures/figI6_screen.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| S1 | Δ³ around N = 82 [S01] | [PDF](manuscript/EN/figures/S01.pdf) · [PNG](figure%20previews/Figure%20S1.png) | [CSV](data%20for%203D%20figures/S01.csv) | [2](code/2%20plot%203D%20examples.py) |
| S2 | Shell gap, S to Co (N = 28, 32) [S02] | [PDF](manuscript/EN/figures/S02.pdf) · [PNG](figure%20previews/Figure%20S2.png) | [CSV](data%20for%203D%20figures/S02.csv) | [2](code/2%20plot%203D%20examples.py) |
| S3 | OES increment around N = 50 [S03] | [PDF](manuscript/EN/figures/S03.pdf) · [PNG](figure%20previews/Figure%20S3.png) | [CSV](data%20for%203D%20figures/S03.csv) | [2](code/2%20plot%203D%20examples.py) |
| S4 | OES increment around N = 126 [S04] | [PDF](manuscript/EN/figures/S04.pdf) · [PNG](figure%20previews/Figure%20S4.png) | [CSV](data%20for%203D%20figures/S04.csv) | [2](code/2%20plot%203D%20examples.py) |
| S5 | K near N = 60 [S05] | [PDF](manuscript/EN/figures/S05.pdf) · [PNG](figure%20previews/Figure%20S5.png) | [CSV](data%20for%203D%20figures/S05.csv) | [2](code/2%20plot%203D%20examples.py) |
| S6 | Mean increment Ā near N = 90 [S06] | [PDF](manuscript/EN/figures/S06.pdf) · [PNG](figure%20previews/Figure%20S6.png) | [CSV](data%20for%203D%20figures/S06.csv) | [2](code/2%20plot%203D%20examples.py) |
| S7 | Odd-proton contrast around ¹³²Sn [S07] | [PDF](manuscript/EN/figures/S07.pdf) · [PNG](figure%20previews/Figure%20S7.png) | [CSV](data%20for%203D%20figures/S07.csv) | [2](code/2%20plot%203D%20examples.py) |
| S8 | Odd-proton contrast around ²⁰⁸Pb [S08] | [PDF](manuscript/EN/figures/S08.pdf) · [PNG](figure%20previews/Figure%20S8.png) | [CSV](data%20for%203D%20figures/S08.csv) | [2](code/2%20plot%203D%20examples.py) |
| S9 | δVpn near N = Z [S09] | [PDF](manuscript/EN/figures/S09.pdf) · [PNG](figure%20previews/Figure%20S9.png) | [CSV](data%20for%203D%20figures/S09.csv) | [2](code/2%20plot%203D%20examples.py) |
| S10 | OES increment near N = Z [S10] | [PDF](manuscript/EN/figures/S10.pdf) · [PNG](figure%20previews/Figure%20S10.png) | [CSV](data%20for%203D%20figures/S10.csv) | [2](code/2%20plot%203D%20examples.py) |
| S11 | ⁸⁰Y in AME2020 and AME2026 [S11] | [PDF](manuscript/EN/figures/S11.pdf) · [PNG](figure%20previews/Figure%20S11.png) | [CSV](data%20for%203D%20figures/S11.csv) | [2](code/2%20plot%203D%20examples.py) |
| S12 | Shell gap minus liquid drop LD9 [S12] | [PDF](manuscript/EN/figures/S12.pdf) · [PNG](figure%20previews/Figure%20S12.png) | [CSV](data%20for%203D%20figures/S12.csv) | [2](code/2%20plot%203D%20examples.py) |
| S13 | Proton OES increment around Z = 82 [S13] | [PDF](manuscript/EN/figures/S13.pdf) · [PNG](figure%20previews/Figure%20S13.png) | [CSV](data%20for%203D%20figures/S13.csv) | [2](code/2%20plot%203D%20examples.py) |
| S14 | Curvature G beyond N = 82 [S14] | [PDF](manuscript/EN/figures/S14.pdf) · [PNG](figure%20previews/Figure%20S14.png) | [CSV](data%20for%203D%20figures/S14.csv) | [2](code/2%20plot%203D%20examples.py) |
| S15 | Parity ratio against the N − Z limit | [PDF](manuscript/EN/figures/S15.pdf) · [PNG](figure%20previews/Figure%20S15.png) | [CSV](data%20for%20main%20figures/S15.csv) | [3](code/3%20plot%20figures%206%208%20and%20S15.py) |
| S16 | AME2026 uncertainties and liquid-drop errors | [PDF](manuscript/EN/figures/LD_cov.pdf) · [PNG](figure%20previews/Figure%20S16.png) | [CSV](data%20for%20main%20figures/LD_cov.csv) | [9](code/9%20draw%20other%20main%20figures.sh) |
| S17 | Shell gaps at nine neutron numbers [S17] | [PDF](manuscript/EN/figures/S17.pdf) · [PNG](figure%20previews/Figure%20S17.png) | [CSV](data%20for%20published%20cases/S17.csv) | [7](code/7%20plot%20published%20cases.py) |
| S18 | δVpn in published cases [S18] | [PDF](manuscript/EN/figures/S18.pdf) · [PNG](figure%20previews/Figure%20S18.png) | [CSV](data%20for%20published%20cases/S18.csv) | [7](code/7%20plot%20published%20cases.py) |
| S19 | Onset of deformation, N = 60 and 90 [S19] | [PDF](manuscript/EN/figures/S19.pdf) · [PNG](figure%20previews/Figure%20S19.png) | [CSV](data%20for%20published%20cases/S19.csv) | [7](code/7%20plot%20published%20cases.py) |
| S20 | Δ³ in published cases [S20] | [PDF](manuscript/EN/figures/S20.pdf) · [PNG](figure%20previews/Figure%20S20.png) | [CSV](data%20for%20published%20cases/S20.csv) | [7](code/7%20plot%20published%20cases.py) |
| S21 | Island of inversion, N = 20 [S21] | [PDF](manuscript/EN/figures/S21.pdf) · [PNG](figure%20previews/Figure%20S21.png) | [CSV](data%20for%203D%20figures/S21.csv) | [2](code/2%20plot%203D%20examples.py) |
| S22 | Deformed gap N = 152 [S22] | [PDF](manuscript/EN/figures/S22.pdf) · [PNG](figure%20previews/Figure%20S22.png) | [CSV](data%20for%203D%20figures/S22.csv) | [2](code/2%20plot%203D%20examples.py) |
| S23 | δVpn around ²⁰⁸Pb [S23] | [PDF](manuscript/EN/figures/S23.pdf) · [PNG](figure%20previews/Figure%20S23.png) | [CSV](data%20for%203D%20figures/S23.csv) | [2](code/2%20plot%203D%20examples.py) |
| S24 | Δ³ in the rare earths [S24] | [PDF](manuscript/EN/figures/S24.pdf) · [PNG](figure%20previews/Figure%20S24.png) | [CSV](data%20for%203D%20figures/S24.csv) | [2](code/2%20plot%203D%20examples.py) |
| S25 | Four models, chain by chain [S25] | [PDF](manuscript/EN/figures/S25.pdf) · [PNG](figure%20previews/Figure%20S25.png) | [CSV](data%20for%20published%20cases/S25.csv) | [7](code/7%20plot%20published%20cases.py) |
| S26 | Model errors as a heat map [S26] | [PDF](manuscript/EN/figures/S26.pdf) · [PNG](figure%20previews/Figure%20S26.png) | [CSV](data%20for%20published%20cases/S26.csv) | [7](code/7%20plot%20published%20cases.py) |
| S27 | Whole chart: neutron and proton shell gaps | [PDF](manuscript/EN/figures/S27.pdf) · [PNG](figure%20previews/Figure%20S27.png) | [CSV](data%20for%20the%20whole%20chart/S27.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S28 | Whole chart in 3D: shell gap and δVpn | [PDF](manuscript/EN/figures/S28.pdf) · [PNG](figure%20previews/Figure%20S28.png) | [CSV](data%20for%20the%20whole%20chart/S28.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S29 | Whole chart: Δ³ and δVpn | [PDF](manuscript/EN/figures/S29.pdf) · [PNG](figure%20previews/Figure%20S29.png) | [CSV](data%20for%20the%20whole%20chart/S29.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S30 | Whole chart: AME2020 to AME2026 | [PDF](manuscript/EN/figures/S30.pdf) · [PNG](figure%20previews/Figure%20S30.png) | [CSV](data%20for%20the%20whole%20chart/S30.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S31 | Whole chart: errors of the four models | [PDF](manuscript/EN/figures/S31.pdf) · [PNG](figure%20previews/Figure%20S31.png) | [CSV](data%20for%20the%20whole%20chart/S31.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S32 | Whole chart: neutron and proton pairing gaps | [PDF](manuscript/EN/figures/S32.pdf) · [PNG](figure%20previews/Figure%20S32.png) | [CSV](data%20for%20the%20whole%20chart/S32.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S33 | Whole chart: unmeasured masses that separate the models | [PDF](manuscript/EN/figures/S33.pdf) · [PNG](figure%20previews/Figure%20S33.png) | [CSV](data%20for%20the%20whole%20chart/S33.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S34 | Whole chart: δVpn minus liquid drop, data and models | [PDF](manuscript/EN/figures/S34.pdf) · [PNG](figure%20previews/Figure%20S34.png) | [CSV](data%20for%20the%20whole%20chart/S34.csv) | [16](code/16%20plot%20chart%20of%20nuclides.py) |
| S35 | Start here: the four effects behind the filters | [PDF](manuscript/EN/figures/S35.pdf) · [PNG](figure%20previews/Figure%20S35.png) | [CSV](data%20for%20published%20cases/S35.csv) | [17](code/17%20plot%20reading%20guide.py) |

## Programs

| Program | Does | Writes |
|---|---|---|
| [1 statistics.py](code/1%20statistics.py) | All statistics: closures, parity ratio, liquid drop, ⁸⁰Y | results/ |
| [2 plot 3D examples.py](code/2%20plot%203D%20examples.py) | Figs. 12, S1–S14, S21–S24 | figures/, data for 3D figures/ |
| [3 plot figures 6 8 and S15.py](code/3%20plot%20figures%206%208%20and%20S15.py) | Figs. 6, 8, S15 | figures/, data for main figures/ |
| [4 build manuscript.py](code/4%20build%20manuscript.py) | TeX files of the four manuscripts | manuscript/ |
| [5 check numbers.py](code/5%20check%20numbers.py) | 412 numbers in the text against the data | screen |
| [6 make model masses.py](code/6%20make%20model%20masses.py) | One table with the four models | inputs/model_masses.csv |
| [7 plot published cases.py](code/7%20plot%20published%20cases.py) | Figs. S17–S20, S25, S26 | figures/, data for published cases/ |
| [16 plot chart of nuclides.py](code/16%20plot%20chart%20of%20nuclides.py) | Figs. S27–S34, whole chart with magnified regions | figures/, data for the whole chart/ |
| [17 plot reading guide.py](code/17%20plot%20reading%20guide.py) | Fig. S35, the physics behind the filters | figures/, data for published cases/ |
| [8 atlas file list and ZIPs.py](code/8%20atlas%20file%20list%20and%20ZIPs.py) | Figure atlas, file list, submission ZIPs | Figure atlas.md, File list.csv |
| [9 draw other main figures.sh](code/9%20draw%20other%20main%20figures.sh) | Figs. 1–5, 7, 9–11, 13, S16 | figures/, data for main figures/ |
| [18 mark changes since arXiv version.py](code/18%20mark%20changes%20since%20arXiv%20version.py) | All changes against arXiv:2612.31895v1, TeX and PDF | manuscript/ |
| [10 build book.py](code/10%20build%20book.py) | Book of mass filters and step-by-step guide | Book of mass filters/ |
| [11 calculate one filter.py](code/11%20calculate%20one%20filter.py) | One filter for one nucleus, every step shown | screen |
| [12 independent check.py](code/12%20independent%20check.py) | Recalculates 242,785 values from the original mass tables with separate code | results/independent check.txt |
| [13 check tables and captions.py](code/13%20check%20tables%20and%20captions.py) | Tables, captions, English against Chinese | screen |
| [14 write READMEs.py](code/14%20write%20READMEs.py) | These front pages | README files |
| [restyle.py](code/restyle.py) | Common look: closed frame, ticks inside | used by 2, 3, 7, 9, 10 |
| [15 check error bars.py](code/15%20check%20error%20bars.py) | Measures every error bar in the drawn figures: symmetric, inside the frame, equal to the data | results/error bars.txt |
| [guides.py](code/guides.py) | Vertical guide lines of all figures: closed shells, gaps, onset of deformation | used by 2, 3, 4, 7, 10 and restyle.py |
| [colors.py](code/colors.py) | Color maps of all nuclide charts | used by 2, 7, 10 and restyle.py |
| [run all.sh](code/run%20all.sh) | Everything in the right order, about 4 minutes | all folders |

## Folders

Each folder has its own README that explains its files.

| Folder | Contents |
|---|---|
| [manuscript](manuscript/README.md) | The papers: PDF, TeX, submission ZIPs, marked changes |
| [Book of mass filters](Book%20of%20mass%20filters/README.md) | Book of derivations and step-by-step guide |
| [code](code/README.md) | All programs |
| [figures](figures/README.md) | All figures as PDF, English and Chinese |
| [figure previews](figure%20previews/README.md) | The same figures as PNG |
| [data for main figures](data%20for%20main%20figures/README.md) | Plotted values of Figs. 1–11, 13, S15, S16 |
| [data for 3D figures](data%20for%203D%20figures/README.md) | Plotted values of Figs. 12, S1–S14, S21–S24 |
| [data for published cases](data%20for%20published%20cases/README.md) | Plotted values of Figs. S17–S20, S25, S26, S35 |
| [data for the whole chart](data%20for%20the%20whole%20chart/README.md) | Plotted values of Figs. S27–S34, every nuclide |
| [inputs](inputs/README.md) | Input tables prepared for the programs |
| [results](results/README.md) | Results of the statistics and checks |
| [text](text/README.md) | Text blocks of the papers, book and guide |

## Checks

- Every filter value, uncertainty and model value in the figures was recalculated from the original mass tables with separate code: 242,785 values, no difference beyond rounding ([report](results/independent%20check.txt)).
- 412 numbers in the text and 542 in tables and captions agree with the data. English and Chinese contain the same numbers.
- The formulas in the book pass 76 checks ([list](Book%20of%20mass%20filters/checks.txt)).
- ⁸⁰Zr is taken from AME2026 only.

## Still open

- AI-use statement: Zhuang adds it. Shortening of the abstract and contents: decided later.
- The original passages of 10 references (13 uses) have not been read: [list](../Literature/evidence/full_text/outstanding.csv).
- Ready-made 3D pages on the website for the 18 new examples: [brief](Website%20brief.md).
