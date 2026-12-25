---
title: "Step by step: reproduce every plot and number"
subtitle: "From the GitHub download to the finished manuscript, on Windows, macOS and Linux"
date: "22 December 2026"
lang: en
---

# What you will get

If you follow all steps, your computer will recompute the filter values from the AME2026 mass table, all statistics, all 39 figures of the manuscript in English and Chinese, the plotted data as CSV files, the book of mass filters, and the manuscript PDFs. Every step says what you should see. You can stop after any step.

| I want to … | Read |
|---|---|
| look at one filter for one nucleus | Steps 1–3, then 4 |
| redraw one figure | Steps 1–3, then 6 |
| change a title, colour or range | Step 7 |
| redo everything | Steps 1–10 |
| understand the formulas | the [Book of mass filters](Book%20of%20mass%20filters%20EN.pdf) |

# Step 1: install the programs

**Needed for all plots:** Git and Python 3.11 or newer.
**Needed for the PDFs only:** TeX Live (or MacTeX), pandoc and poppler.

**Windows**

1. Install Git from <https://git-scm.com> and keep the default answers. This also installs *Git Bash*.
2. Install Python from <https://www.python.org>. On the first page tick **Add python.exe to PATH**.
3. For the PDFs, install TeX Live from <https://tug.org/texlive/> and pandoc from <https://pandoc.org>.
4. For the scripts that end in `.sh`, install Ubuntu once: open PowerShell as administrator, type `wsl --install`, and restart. Inside Ubuntu use the Linux commands of this guide.

**macOS**

```
brew install git python pandoc poppler
brew install --cask mactex font-noto-sans-cjk-sc
```

**Linux (Ubuntu, Debian) and Ubuntu inside Windows**

```
sudo apt install git python3 python3-venv unzip
sudo apt install pandoc poppler-utils fonts-noto-cjk
sudo apt install texlive-publishers texlive-xetex
sudo apt install texlive-lang-chinese texlive-latex-extra
```

# Step 2: download the repository

Open a terminal (Windows: *Git Bash*) in the folder where you keep your work.

```
git clone --depth 1 --branch claude/revision-2026-12-22 \
  https://github.com/gezhuang0717/OES_202612.git
cd OES_202612
```

The repository is private, so GitHub asks you to sign in. The download needs about 1.3 GB of disk space.

**You should see** the folders `Revision 2026-12-22`, `LD2026`, `UQ` and others. Always keep the whole repository together, because the scripts read their input from several folders.

| Input | File |
|---|---|
| AME2026 masses | `LD2026/input/mass_1.mas26` |
| AME2020 masses | `LD2026/input/mass_1.mas20` |
| Liquid-drop fits LD5 and LD9, uncertainties, filter table | `UQ/data/` |
| WS4, HFB-27, FRDM-2012, BSkG4 masses in one table | `Revision 2026-12-22/inputs/model_masses.csv` |
| Original model tables | `downloads/research/OES_Models.zip` |

# Step 3: prepare Python

A virtual environment keeps the packages of this project apart from everything else.

**Windows (Git Bash)**

```
python -m venv oes_python
source oes_python/Scripts/activate
pip install -r "Revision 2026-12-22/code/requirements.txt"
```

**macOS and Linux**

```
python3 -m venv oes_python
source oes_python/bin/activate
pip install -r "Revision 2026-12-22/code/requirements.txt"
```

Then go to the code folder. All following commands are typed there.

```
cd "Revision 2026-12-22/code"
```

File names contain spaces, so always write them in quotation marks. In a new terminal, repeat the `source …` line. If `python` is not found, type `python3`.

# Step 4: calculate one filter

```
python "11 calculate one filter.py" K 50 82
```

**You should see** six masses with their weights, and in the last line `1719.9` with uncertainty `3.5` for AME2026, followed by AME2020 and the four models. For a whole chain give two neutron numbers:

```
python "11 calculate one filter.py" gap 20 28 34
```

The names of all filters are shown by `python "11 calculate one filter.py" list`.

# Step 5: recompute the statistics

```
python "1 statistics.py"
```

This gives the numbers of the closure, parity and liquid-drop sections. They are written to `results/`. The random numbers start from fixed seeds, so the intervals are the same each time.

**Where the filter table comes from.** `UQ/data/filters.csv` holds all filter values with uncertainties. `10 build book.py` recalculates the neutron filters directly from the AME2026 mass table and compares them with this file. To repeat the older steps as well (liquid-drop fits and covariances) run, in this order,

```
cd ../../LD2026
python fit.py
python profile_fit.py
cd ../UQ
python analysis.py
python paired.py
cd "../Revision 2026-12-22/code"
```

This overwrites files in `LD2026/results` and `UQ/data`. To get the originals back, type `git checkout -- ../../LD2026 ../../UQ`.

# Step 6: draw the figures

| Figures | Command |
|---|---|
| S1–S14, S21–S24 and 12 | `python "2 plot 3D examples.py"` |
| only one of them, for example S6 | `python "2 plot 3D examples.py" S06` |
| Fig. 12 | `python "2 plot 3D examples.py" K90` |
| 6, 8 and S15 | `python "3 plot figures 6 8 and S15.py"` |
| S17–S20, S25, S26 | `python "7 plot published cases.py"` |
| S27–S34 | `python "16 plot chart of nuclides.py"` |
| S35 | `python "17 plot reading guide.py"` |
| only S18 | `python "7 plot published cases.py" S18` |
| 1–5, 7, 9–11, 13 and S16 | `sh "9 draw other main figures.sh"` |

Script 9 needs a Unix shell: macOS, Linux, or Ubuntu inside Windows. The others run everywhere.

**You should see** new PDF files in `../figures/`. The plotted numbers are in `../data for 3D figures/`, `../data for published cases/` and `../data for main figures/`, one CSV per figure. `Figure atlas.md` shows each figure with its caption, script and data file.

**To draw the same plot in Excel or Origin**, open the CSV file and plot `N` against `AME2026_keV`, with `sigma_diag_keV` as error bar. The columns are explained in `Manual EN.md`.

# Step 7: change a figure

1. Open the script in a text editor, for example VS Code or IDLE.
2. Find the figure. In script 2 each figure is one line of `CASES`. In script 7 each is a function `S17()` to `S26()`. In script 16 the lists after `chart(` set the magnified regions: title, first and last N, first and last Z.
3. Change what you need:

| Change | Where |
|---|---|
| range of $Z$ and $N$ | `Z=(a,b)`, `N=(a,b)` in script 2 |
| the two chains drawn in panels e and f | `pick` in script 2 |
| colours of the models | `MODEL` in script 2 |
| colour maps | `PAL`, `DIV`, `DEP` in `colors.py`, used by every nuclide chart |
| axis labels and titles | `set_xlabel`, `set_ylabel`, `set_title` |
| viewing angle of a 3D panel | `view_init(height, rotation)` |
| size | `figsize`, in inches |
| file format | the ending of the name in `savefig`, for example `.png` or `.svg` |

4. Save and run the command from step 6. If the result is wrong, `git checkout -- "2 plot 3D examples.py"` restores the original.

**A new region as an exercise.** Copy the line of S06 in `CASES`, give it a new name such as `S30`, set your own ranges, and run `python "2 plot 3D examples.py" S30`.

# Step 8: build the manuscripts

```
sh "run all.sh" tex
```

This puts the text in `../text/` and the tables into the TeX files and compiles four PDFs: English and Chinese, each with ± and with uncertainties in parentheses. By hand, on any system:

```
python "4 build manuscript.py"
cd ../manuscript/EN
pdflatex OES_EN
pdflatex OES_EN
pdflatex OES_EN
cd ../ZH
xelatex OES_ZH
xelatex OES_ZH
xelatex OES_ZH
cd ../../code
```

If some Chinese characters are missing after script 4, type `git checkout -- ../manuscript/ZH/fonts` and compile again.

# Step 9: check

```
python "5 check numbers.py"
```

**You should see** the number of checked values and `0` problems. The script compares numbers quoted in the text and captions with the calculated files. To see which files differ from the downloaded ones, type `git status`. PDF files always differ, because they contain the date. A CSV file should not differ, or only in the last digit.

# Step 10: everything at once

```
sh "run all.sh"
```

On a Linux computer with two processor cores this takes about 4 minutes. The figures and manuscripts were tested on 22 December 2026 with a fresh download in an empty folder: 39 figures, 412 checked numbers, 0 problems. macOS and Windows were not tested.

# If something goes wrong

| Message | Solution |
|---|---|
| `No module named …` | The environment is not active. Repeat the `source …` line of step 3. |
| `can't open file` | You are in the wrong folder, or the quotation marks are missing. |
| `No such file … mass_1.mas26` | Part of the repository is missing. Clone it again as a whole. |
| `UnicodeDecodeError` or `UnicodeEncodeError` on Windows | Type `export PYTHONUTF8=1` in Git Bash, then repeat the command. |
| Empty boxes instead of Chinese in a figure | Install Noto Sans CJK (step 1), then delete the matplotlib cache folder shown by `python -c "import matplotlib;print(matplotlib.get_cachedir())"`. |
| `revtex4-2.cls not found` | Install `texlive-publishers`, or the package `revtex` in the TeX Live manager. |
| `sh: command not found` | Use Git Bash or Ubuntu, not the Windows command prompt. |

# All scripts

| Script | Purpose |
|---|---|
| 1 statistics.py | statistics and tables |
| 2 plot 3D examples.py | 3D figures and Fig. 12 |
| 3 plot figures 6 8 and S15.py | closures, parity contrast, liquid drop |
| 4 build manuscript.py | TeX files from text and tables |
| 5 check numbers.py | numbers in the text against the data |
| 6 make model masses.py | one table from the original model files |
| 7 plot published cases.py | published cases and model comparison |
| 8 atlas file list and ZIPs.py | figure atlas, file list, submission packages |
| 9 draw other main figures.sh | remaining main figures |
| 10 build book.py | this guide and the book, with all checks of the formulas |
| 11 calculate one filter.py | one filter, step by step |
| run all.sh | scripts 1–5 and 7–10 |
