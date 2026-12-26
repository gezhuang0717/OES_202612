# Handoff: where the work stands and how to continue

**English** · [中文](HANDOFF%20ZH.md) · [Front page](README.md) · [Rules and commands for AI agents](AGENTS.md)

State: 26 December 2026 (Helsinki). Everything is on `main` (author's rule of 25 December: always push to `main`, versions in subfolders, no side branches).

## State of each part

| Part | State | Open |
|---|---|---|
| [OES and N ≈ Z • TeX diffs v1.1](review/20261226_0717_EET_v1_1_OES_NZ_TeX_diffs/README.md) | For review. Original manuscripts retained. S9 proof separate. | [arXiv v1 → 26 Dec](review/20261226_0717_EET_v1_1_OES_NZ_TeX_diffs/OES/EN/OES_arxiv_EN.pdf) · [OES ZIP](review/20261226_0717_EET_v1_1_OES_NZ_TeX_diffs/OES_TeX_v1_1.zip) · [N ≈ Z ZIP](review/20261226_0717_EET_v1_1_OES_NZ_TeX_diffs/NZ_TeX_v1_1.zip) · [Decisions](review/20261226_0717_EET_v1_1_OES_NZ_TeX_diffs/Decisions_EN.md) |
| [HFB provenance and manuscript review v1.0](review/20261226_0556_EET_v1_0_HFB_OES_NZ/README_EN.md) | Author review pending. Original drafts retained. Site unchanged. | [OES](review/20261226_0556_EET_v1_0_HFB_OES_NZ/papers/OES/OES_review_EN.md) · [N ≈ Z](review/20261226_0556_EET_v1_0_HFB_OES_NZ/papers/NZ/NZ_review_EN.md) · [patch](review/20261226_0556_EET_v1_0_HFB_OES_NZ/corrections/website.patch) · [readback](review/20261226_0556_EET_v1_0_HFB_OES_NZ/verification/README.md) |
| Mass-filter paper (arXiv:2612.31895), revised | finished, waits for the author | [PDF](Revision%202026-12-22/manuscript/EN/OES_EN.pdf) · [中文](Revision%202026-12-22/manuscript/ZH/OES_ZH.pdf) · [changes since arXiv](Revision%202026-12-22/manuscript/Changes%20since%20arXiv%20version%20EN.pdf) · [front page](Revision%202026-12-22/README.md) |
| Book of mass filters and step-by-step guide | finished | [book](Revision%202026-12-22/Book%20of%20mass%20filters/Book%20of%20mass%20filters%20EN.pdf) · [guide](Revision%202026-12-22/Book%20of%20mass%20filters/Step%20by%20step%20EN.pdf) |
| N = Z paper | complete draft: 12 + 9 figures, 12 sections, 68 references; [shell-model part](N%20equals%20Z%20paper/shell%20model/README.md) | [PDF](N%20equals%20Z%20paper/manuscript/EN/NZ_EN.pdf) · [中文](N%20equals%20Z%20paper/manuscript/ZH/NZ_ZH.pdf) · [figures](N%20equals%20Z%20paper/Figure%20atlas%20EN.md) · [front page](N%20equals%20Z%20paper/README.md) |
| Website: 18 new 3D examples | described, not started | [brief](Revision%202026-12-22/Website%20brief.md) |

## Main results of the N = Z paper

| Result | Section | Table |
|---|---|---|
| α gap without the Wigner cusp: ⁵⁶Ni 5.31, ¹⁰⁰Sn 9.1 ± 0.3, ⁸⁰Zr 0.32 ± 0.02 MeV | III | [CSV](N%20equals%20Z%20paper/data/gaps%20along%20N%3DZ.csv) |
| Double closures equal the sum of the neighboring ridges within 0.35 MeV in five nuclei, 1.1 ± 0.3 MeV more than a liquid drop | III | [CSV](N%20equals%20Z%20paper/data/additivity.csv) |
| Wigner coefficient 47/A MeV up to ⁹⁶Cd | IV | [CSV](N%20equals%20Z%20paper/data/Wigner%20coefficient.csv) |
| The Wigner cusp is confined to N = Z; HFB-27 and BSkG4 smear it; six models compared | IV | [CSV](N%20equals%20Z%20paper/data/all%20mass%20models.csv) |
| ⁸⁶Tc, ⁹⁰Rh, ⁹⁴Ag, ⁹⁸In are 0.6–1.4 MeV more bound than in AME2026 | VI | [CSV](N%20equals%20Z%20paper/data/odd-odd%20N%3DZ%20masses.csv) |
| ⁸⁶Tc and ⁹⁸In live too long for these masses; cause unknown | VII | [CSV](N%20equals%20Z%20paper/data/masses%20from%20half-lives.csv) |
| ¹⁰⁰Sn: −56.58 ± 0.11 MeV, B(GT) = 4.8 ± 0.7 | VIII | [CSV](N%20equals%20Z%20paper/data/tin-100.csv) |
| Rejected decay energies of ⁹⁰Rh, ⁹⁴Ag, ⁹⁸In agree with isospin symmetry | IX | [CSV](N%20equals%20Z%20paper/data/decay%20energies%20not%20used%20by%20AME2026.csv) |
| Shell model: strengths of ⁴⁶Cr, ⁵⁰Fe, ⁵⁴Ni within 16% and 2σ, theory with uncertainties; the small strength of ⁶²Ge comes mostly from excitations of ⁵⁶Ni; ¹⁰⁰Sn B(GT) = 3.9 ± 0.4 | X | [CSV](N%20equals%20Z%20paper/shell%20model/results/Tz%3D-1%20effective%20strength.csv) |

## Decisions for the author

1. N = Z paper: is the scope right, and are co-authors to be added? It now has one author.
2. Mass-filter paper: AI-use statement (he adds it), length of the abstract and contents.
3. The repository is public. Should it be? It also holds working notes, reviews and an inventory of files.
4. Push every finished step to `main`.

## Next steps, ready to start

**A. BSkG5.** The newest mass model of the BSkG family (Phys. Lett. B 879, 140590, https://doi.org/10.1016/j.physletb.2026.140590) is published, but its table was not obtainable here. With the table from the supplement of the paper: add a column to [mass models.csv](N%20equals%20Z%20paper/inputs/mass%20models.csv), replace BSkG4 in `MODEL` of `masses.py` and in `MOD` of script 2.

**B. Shell model, larger spaces.** The [first results](N%20equals%20Z%20paper/shell%20model/README.md) exist. Next: two holes in f7/2 for ⁶²Ge (GXPF1A, `62Ge t8 gx`) and one for ⁶⁶Se, then g9/2 in addition (cluster needed); a realistic interaction for ¹⁰⁰Sn from NuHamil and imsrg++. Still open: binding energies with and without T = 0 pairing, passed through the filters of the paper (does the T = 0 term vanish at ⁵⁸Cu and ⁷⁸Y?).

**E. Website data.** The [26 December v1.0 audit](review/20261226_0556_EET_v1_0_HFB_OES_NZ/source/Provenance_EN.md) confirms agreement with HFB-24 within 15 keV for 2,588 of 2,592 unflagged evaluated nuclei. At 5 keV tolerance the old file matches HFB-24 for 8,281 rows at Z = 8–109 and RIPL-4 HFB-27 for 1,704 at Z = 110–124. A global rename would misidentify the latter. The candidate restores 8,388 finite HFB-17 masses, leaving ²⁵⁵Db blank. Both papers’ active HFB-27 columns passed exact checks. Author review of the website patch and the two manuscript proposals remains open. Recalculate historical exports made with the mixed table. The site is unchanged.

**C. Smaller points of the mass-filter paper**
- One sentence in the main text that points to Figs. S33 and S34.
- Ten references whose original passages have not been read: [list](Literature/evidence/full_text/outstanding.csv).
- A test of the programs on Windows and macOS. They have run on Linux only.

**D. Further physics**: 17 ideas with known values and the next step for each, [English](N%20equals%20Z%20paper/Further%20ideas%20EN.md) · [中文](N%20equals%20Z%20paper/Further%20ideas%20ZH.md).

## Continue with an AI

Give it access to this repository and send:

> Read AGENTS.md and HANDOFF.md on `main`. Then do step … Push to `main`, run the checks, update both handoff files and push after each finished step. Send me the links.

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
| 2026-12-26 07:17 EET | TeX review v1.1. Seven marked manuscripts, twelve source pairs verified both ways. S9 repair separate from v1.0. | [OES and N ≈ Z • TeX diffs v1.1](review/20261226_0717_EET_v1_1_OES_NZ_TeX_diffs/README.md) |
| 26 Dec, 05:56 EET | HFB and manuscript review v1.0 opened. Three reversible patches. Both original drafts retained. Review the N ≈ Z ratio 2.96–3.19, α-linked errors and OES Fig. S33 selection. | [record](review/20261226_0556_EET_v1_0_HFB_OES_NZ/RELEASE.md) |
| 25 Dec | N = Z paper: the 16 suggested corrections checked, new symbols, six newest mass models and a comparison of 14, measured T = 2 states, three estimates for ¹⁰⁰Sn, sources of the masses, shell-model calculations with KSHELL and their manuals. Both papers: 3D figures drawn from the back to the front | main |
| 25 Dec, later | Shell model with uncertainties: second interaction (GXPF1A) for every nucleus, larger spaces, ⁶²Ge with a hole in f7/2, Q_EC bands for ¹⁰⁰Sn; Figs. 12 and S9 redrawn; label "this work"; 166 checks, 0 problems | main |
| 25 Dec, evening | Front pages: table of all versions, newest first, with PDFs, file lists and atlases (EN, ZH) | main |
| 25 Dec, evening | Mass models: only the newest available table of each family (WS4, FRDM-2012, BSkG4, HFB-27, HFB-D1M, KTUY05); the eight older versions moved to a separate input file and no longer used. Open: tables of HFB-31/32 and BSkG5 | main |
| 25 Dec, evening | Shell model "from zero": five-step table, figure–program–data table, page of all 40 runs with links to inputs and outputs (script 4), link on the top front page. Fresh-download test passed: install 33 s, ⁴²Ti and ⁴⁶Cr reproduced exactly, all tables identical | main |
| 24 Dec, 22:50 | AGENTS.md, handoff in English and Chinese, links on the front pages | 8f2db3a |
| 24 Dec, 22:42 | N = Z paper: decay energies used or rejected by AME2026, results without decay data (Sec. IX, Fig. 11, Table II); 133 checks | 9cecb12 |
| 24 Dec, 18:42 | N = Z paper: β decay, Gamow–Teller strength, ⁹⁴Ag, ¹⁰⁰Sn; open symbols for predicted values | 4258397 |
| 24 Dec, 14:47 | N = Z paper: first version with figures, data, programs, manuals | 8261634 |
| 24 Dec, 12:38 | Mass-filter paper: abstract gives both spread ratios | 4d1b2ed |
| 24 Dec, 03:51 | Marked changes against the arXiv version | 81d1da9 |
| 23 Dec | Whole-chart figures S27–S35, explanations, error bars, guide lines, book extended | [What changed](Revision%202026-12-22/What%20changed.md) |
| 22 Dec | Revision of the mass-filter paper, 3D examples, published cases, four models, book | [What changed](Revision%202026-12-22/What%20changed.md) |
| before | 17–20 December versions | [Older versions](Older%20versions.md) |
