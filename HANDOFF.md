# Handoff: where the work stands and how to continue

**English** · [中文](HANDOFF%20ZH.md) · [Front page](README.md) · [Rules and commands for AI agents](AGENTS.md)

State: 24 December 2026, 22:50 (Helsinki). Branch: [claude/revision-2026-12-22](https://github.com/gezhuang0717/OES_202612/tree/claude/revision-2026-12-22). `main` has not been changed.

## State of each part

| Part | State | Open |
|---|---|---|
| Mass-filter paper (arXiv:2612.31895), revised | finished, waits for the author | [PDF](Revision%202026-12-22/manuscript/EN/OES_EN.pdf) · [中文](Revision%202026-12-22/manuscript/ZH/OES_ZH.pdf) · [changes since arXiv](Revision%202026-12-22/manuscript/Changes%20since%20arXiv%20version%20EN.pdf) · [front page](Revision%202026-12-22/README.md) |
| Book of mass filters and step-by-step guide | finished | [book](Revision%202026-12-22/Book%20of%20mass%20filters/Book%20of%20mass%20filters%20EN.pdf) · [guide](Revision%202026-12-22/Book%20of%20mass%20filters/Step%20by%20step%20EN.pdf) |
| N = Z paper | complete draft: 11 + 6 figures, 11 sections, 54 references | [PDF](N%20equals%20Z%20paper/manuscript/EN/NZ_EN.pdf) · [中文](N%20equals%20Z%20paper/manuscript/ZH/NZ_ZH.pdf) · [figures](N%20equals%20Z%20paper/Figure%20atlas%20EN.md) · [front page](N%20equals%20Z%20paper/README.md) |
| Website: 18 new 3D examples | described, not started | [brief](Revision%202026-12-22/Website%20brief.md) |

## Main results of the N = Z paper

| Result | Section | Table |
|---|---|---|
| α gap without the Wigner cusp: ⁵⁶Ni 5.31, ¹⁰⁰Sn 9.1 ± 0.3, ⁸⁰Zr 0.32 ± 0.02 MeV | III | [CSV](N%20equals%20Z%20paper/data/gaps%20along%20N%3DZ.csv) |
| Double closures are the sum of their parts within 0.35 MeV in five nuclei | III | [CSV](N%20equals%20Z%20paper/data/additivity.csv) |
| Wigner coefficient 47/A MeV up to ⁹⁶Cd | IV | [CSV](N%20equals%20Z%20paper/data/Wigner%20coefficient.csv) |
| ⁸⁶Tc, ⁹⁰Rh, ⁹⁴Ag, ⁹⁸In are 0.6–1.4 MeV more bound than in AME2026 | VI | [CSV](N%20equals%20Z%20paper/data/odd-odd%20N%3DZ%20masses.csv) |
| ⁸⁶Tc and ⁹⁸In live too long for these masses; cause unknown | VII | [CSV](N%20equals%20Z%20paper/data/masses%20from%20half-lives.csv) |
| ¹⁰⁰Sn: −56.54 ± 0.11 MeV, B(GT) = 4.6 ± 0.6 | VIII | [CSV](N%20equals%20Z%20paper/data/tin-100.csv) |
| Rejected decay energies of ⁹⁰Rh, ⁹⁴Ag, ⁹⁸In agree with isospin symmetry | IX | [CSV](N%20equals%20Z%20paper/data/decay%20energies%20not%20used%20by%20AME2026.csv) |

## Decisions for the author

1. N = Z paper: is the scope right, and are co-authors to be added? It now has one author.
2. Mass-filter paper: AI-use statement (he adds it), length of the abstract and contents.
3. May unpublished material be used in the N = Z paper? So far none is used.
4. Merge into `main`: only on his word.

## Next steps, ready to start

**A. More mass models in the N = Z paper** (requested 24 December, then paused by the author; ask before starting)
- 14 models lie in the public repository of the website, [static/data/massmodels](https://github.com/gezhuang0717/gezhuang0717.github.io/tree/main/static/data/massmodels): FRDM (2 versions), HFB-14, 17, 21, 24, 25, 26, 27, HFB-D1M, BSkG3, KTUY05, WS4, WS4+RBF. Each row is Z, N, mass excess in keV, β₂. Sources: [SOURCES.md](https://github.com/gezhuang0717/gezhuang0717.github.io/blob/main/tools/data/massmodels/SOURCES.md).
- The paper uses four models from [model_masses.csv](Revision%202026-12-22/inputs/model_masses.csv). Add columns there or read the JSON files in `masses.py`, extend the dictionary `MOD` in script 2, and compare α gap, Wigner coefficient, Ξ and the mass of ¹⁰⁰Sn. A table in the supplement is clearer than 14 lines in one panel.

**B. Shell-model calculations** (requested 24 December, then paused by the author; ask before starting)
- [KSHELL](https://doi.org/10.1016/j.cpc.2019.06.011) is open source (GPLv3): [github.com/GaffaSnobb/kshell](https://github.com/GaffaSnobb/kshell). It brings the interactions usda, usdb, kb3g, gxpf1a, jun45, jj44pna and sn100pn. It needs gfortran and LAPACK. It has been downloaded, not compiled; no result exists.
- Question 1: binding energies of N ≈ Z nuclei with and without T = 0 pairing, passed through the filters of the paper. Does the T = 0 term vanish at ⁵⁸Cu and ⁷⁸Y?
- Question 2: low-lying B(GT) from ⁶²Ge to ⁷⁴Sr. Does it rise fourfold?
- Start with the sd and pf shells, which run on a laptop, and test against published energies. Nuclei near ⁸⁰Zr need truncations or a cluster.

**C. Smaller points of the mass-filter paper**
- One sentence in the main text that points to Figs. S33 and S34.
- Ten references whose original passages have not been read: [list](Literature/evidence/full_text/outstanding.csv).
- A test of the programs on Windows and macOS. They have run on Linux only.

**D. Further physics**: 17 ideas with known values and the next step for each, [English](N%20equals%20Z%20paper/Further%20ideas%20EN.md) · [中文](N%20equals%20Z%20paper/Further%20ideas%20ZH.md).

## Continue with an AI

Give it access to this repository and send:

> Read AGENTS.md and HANDOFF.md on the branch claude/revision-2026-12-22. Then do step … Work on that branch only, run the checks, update both handoff files and push after each finished step. Send me the links.

## Continue by hand

| I want to | Do this |
|---|---|
| read the N = Z paper | [PDF](N%20equals%20Z%20paper/manuscript/EN/NZ_EN.pdf) |
| change a figure or a sentence | [Manual, sections 5 and 6](N%20equals%20Z%20paper/Manual%20EN.md) |
| calculate a filter myself | [Manual, section 3](N%20equals%20Z%20paper/Manual%20EN.md) |
| repeat everything | `sh "N equals Z paper/code/run all.sh"` |
| submit | [ZIP, N = Z paper](N%20equals%20Z%20paper/manuscript/EN/NZ_EN_submission.zip) · [ZIP, mass-filter paper](Revision%202026-12-22/manuscript/OES_EN_submission.zip) |

## Log

Newest first. Times are Helsinki time.

| Date | What was done | Commit |
|---|---|---|
| 24 Dec, 22:50 | AGENTS.md, handoff in English and Chinese, links on the front pages | this commit |
| 24 Dec, 22:42 | N = Z paper: decay energies used or rejected by AME2026, results without decay data (Sec. IX, Fig. 11, Table II); 133 checks | 9cecb12 |
| 24 Dec, 18:42 | N = Z paper: β decay, Gamow–Teller strength, ⁹⁴Ag, ¹⁰⁰Sn; open symbols for predicted values | 4258397 |
| 24 Dec, 14:47 | N = Z paper: first version with figures, data, programs, manuals | 8261634 |
| 24 Dec, 12:38 | Mass-filter paper: abstract gives both spread ratios | 4d1b2ed |
| 24 Dec, 03:51 | Marked changes against the arXiv version | 81d1da9 |
| 23 Dec | Whole-chart figures S27–S35, explanations, error bars, guide lines, book extended | [What changed](Revision%202026-12-22/What%20changed.md) |
| 22 Dec | Revision of the mass-filter paper, 3D examples, published cases, four models, book | [What changed](Revision%202026-12-22/What%20changed.md) |
| before | 17–20 December versions | [Older versions](Older%20versions.md) |
