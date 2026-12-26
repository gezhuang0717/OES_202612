# Instructions for AI agents

For Claude, Codex, ChatGPT and any other assistant that continues this work. People may start with [HANDOFF.md](HANDOFF.md) ([中文](HANDOFF%20ZH.md)).

## Read in this order

1. This file: rules, commands, traps.
2. [HANDOFF.md](HANDOFF.md): what is finished, what is open, what to do next.
3. The front page of the paper you work on: [mass-filter paper](Revision%202026-12-22/README.md) or [N = Z paper](N%20equals%20Z%20paper/README.md).
4. The manual of that paper: [mass-filter paper](Revision%202026-12-22/Manual%20EN.md) or [N = Z paper](N%20equals%20Z%20paper/Manual%20EN.md).

## The two papers

| | Mass-filter paper | N = Z paper |
|---|---|---|
| Folder | [Revision 2026-12-22](Revision%202026-12-22) | [N equals Z paper](N%20equals%20Z%20paper) |
| Subject | Odd–even staggering as nuclear mass filters, arXiv:2612.31895 | Wigner energy, proton–neutron pairs, double magicity, β decay, ¹⁰⁰Sn |
| Source of the text | `text/`, assembled by `code/4 build manuscript.py` | `text/paper_EN.tex`, `text/paper_ZH.tex`, filled by `code/3 build manuscript.py` |
| Rebuild everything | `sh "Revision 2026-12-22/code/run all.sh"` | `sh "N equals Z paper/code/run all.sh"` (about 1 minute) |
| Independent check | `code/12 independent check.py`, `code/5 check numbers.py` | `code/4 check numbers.py` |
| Result of the check | `results/independent check.txt` must end with `PROBLEMS: 0` | `results/check.txt` must end with `PROBLEMS: 0` |

Do not edit the finished files in `manuscript/`. They are overwritten. Edit `text/`, `code/` or `inputs/` and rebuild.

## Rules set by the author

**Data**
- Use measured AME2026 masses. Extrapolated values (marked # in AME) are never used as data, only tested.
- ⁸⁰Zr is −54355.9 ± 1.5 keV from AME2026. The value published in 2021 is not used.
- Unpublished material (drafts of collaborations, proposals, referee reports) is neither used nor quoted, and its content is not written into this repository.
- No number is typed from memory. Every value comes from a table or a program, and every reference has a checked DOI or arXiv number.

**Figures**
- Filled symbol: measured. Open symbol: extrapolated, predicted, derived from a mirror nucleus, or a model.
- AME values carry uncertainties, models do not.
- 3D figures are drawn from the back to the front (`walls` in the N = Z paper, `guides.columns` in the mass-filter paper). A line at the back must not cross a surface in front.
- Common symbols only; no Ξ. One symbol has one meaning in the whole paper.
- Closed frame, ticks inside, several colors instead of one, labels that do not cover data.
- The caption explains every line, band, color and symbol, with the N, Z or A of each dashed line.
- Every figure ships with its table, its program and an entry in the figure atlas.

**Text**
- English and Chinese are separate files with the same content and the same numbers. American spelling.
- Main version 1.2 ± 0.3, second version 1.2(3). Both are built automatically.
- Do not add a statement on the use of AI. The author adds it himself.
- Mass-filter paper: do not shorten the abstract or the contents without his word. The label "100?" stays.
- Acknowledgments: Academy of Finland projects 354589, 345869 and 354968; EURO-LABS, grant agreement 101057511.

**Working**
- Push every finished step to `main` (author's rule of 25 December 2026: he does not look at branches). A different version goes into its own subfolder of `main`, never onto a separate branch. Before each push: checks pass, `git pull --ff-only` first, never force-push.
- After each finished step: rebuild, check, update the documents, commit, push, and give the author the links. Do not collect a day of work in one push.
- This repository is public. Nothing confidential goes into it.
- Names, links and manuals of private repositories never appear on public web pages.
- The disks of the author are read only unless he says otherwise.
- He runs the updater of the JYU website himself.
- File names are plain words that a person understands.

## Install

```
git clone https://github.com/gezhuang0717/OES_202612.git
cd OES_202612
pip install -r "Revision 2026-12-22/code/requirements.txt"
```

Also needed: TeX Live with REVTeX 4.2 and xeCJK, pandoc, and the font Noto Serif CJK for the Chinese papers. Keep the repository complete: the programs read `LD2026`, `UQ`, `Literature`, `analysis`, `V45` and `downloads/research`.

## How to change the N = Z paper

| Task | Steps |
|---|---|
| Change a sentence | edit `text/paper_EN.tex` and `text/paper_ZH.tex`, then scripts 3, 4, 6 |
| Quote a number | write `[[name:2]]` (2 decimals) or `[[name:uncertainty:2]]`; the names are in `results/numbers.json`, `numbers beta.json`, `numbers decay.json`, `numbers shell model.json` |
| Add a calculation | put it into script 1, 1b or 1c; save a table in `data/` and the quoted values in the JSON file |
| Add a figure | new function in script 2, entry in `ALL`; caption in both texts; entry in the dictionary `T` of script 6 |
| Add a reference | line in `text/references.tex`; script 3 stops if a reference is not cited or a citation has no reference |
| Add a folder | entry in the list `D` of script 6, otherwise the file list stops |
| Shell-model calculation | folder [shell model](N%20equals%20Z%20paper/shell%20model/README.md): one line in script 2, then its script 3; [manual](N%20equals%20Z%20paper/shell%20model/Manual%20EN.md) |
| Table of all shell-model runs | `python3 "4 list all runs.py"` in `shell model/code` after any new run |
| Add a mass model | column in `inputs/mass models.csv`, name in `MODEL_ALL` of `masses.py`; drawn in the figures only if it is the newest table of its family |
| Add a check | script 4; it must not import `masses.py`, so that errors there are found |

Order of the scripts: 1, 1b, 1c, 2, shell model/code/3, 3, 4, 5, 6. The functions for filters, mirror masses and decay rates are in `code/masses.py`.

## Before every push

1. Scripts end without error; `PROBLEMS: 0`; LaTeX shows 0 errors, 0 undefined, no overfull lines.
2. The changed pages and figures have been looked at.
3. English and Chinese texts contain the same numbers. In the N = Z paper three differences are known and harmless: `100` twice and `22` once.
4. Updated: README, Manual, Literature, Further ideas (English and Chinese), figure atlas and file list (script 6), and the log and open points in both handoff files.
5. No `__pycache__` folder. The broken-link list of script 6 is empty.
6. `git pull --ff-only origin main && git push origin HEAD:main`

## Known traps

- `code/masses.py` is imported from the folder of the scripts. If the variable `PYTHONSAFEPATH` is set, the import fails; unset it.
- The Coulomb energy per charge in the Gamow–Teller fit goes with A^(1/3), not A^(1/6).
- In the decay table of AME2026 a letter after the element name marks an isomer. Such rows are compared only after the excitation energy is subtracted. Lines of the form `53Co^i(IT)` end a block; an earlier version of script 1c read them as β decays.
- The mass of ¹⁰⁴Te follows that of ¹⁰⁰Sn through its α decay. `LINK` in `masses.py` handles this correlation.
- The decay energy of ⁷⁴Rb in AME2026 is itself derived from its half-life.
- `code/4 build manuscript.py` of the mass-filter paper restores an old Chinese font. Run `make Chinese font subset.py` afterwards, as `run all.sh` does.
- Shell model: in a truncated space the analog state must be calculated in the space of the daughter, otherwise ⁵⁸Zn is wrong by a factor of four.
- Shell model: do not use `jj44pna.snt` for N ≈ Z nuclei; its proton and neutron parts differ and isospin is not conserved.
- Do not use the legacy 9,985-row website HFB-17 file. Its values match HFB-24 below Z = 110 and HFB-27 from Z = 110. See [the verified editions](review/20261226_0556_EET_v1_0_HFB_OES_NZ/source/Provenance_EN.md). Keep the RIPL-4 HFB-27 inputs for the existing manuscripts.
- Crossref refuses many requests in a row. Wait a minute and try again.
