# Shell-model calculations with KSHELL: manual

[中文](Manual%20ZH.md) · [Folder README](README.md) · [Paper](../README.md)

This manual starts from nothing and ends with a Gamow–Teller strength, a table and a figure. Everything was run on Linux (Ubuntu 24.04, gfortran 13, 2 processors, 15 GB). The steps for Windows and macOS follow the same commands but were not tested here.

**Contents:** [1 What KSHELL does](#1-what-kshell-does) · [2 Install](#2-install) · [3 First run in five minutes](#3-first-run-in-five-minutes) · [4 Files you need](#4-files-you-need) · [5 Prepare the inputs](#5-prepare-the-inputs) · [6 Run](#6-run) · [7 Read and use the results](#7-read-and-use-the-results) · [8 Repeat the results of the paper](#8-repeat-the-results-of-the-paper) · [9 Your own nucleus or interaction](#9-your-own-nucleus-or-interaction) · [10 Change the figures](#10-change-the-figures) · [11 Problems and answers](#11-problems-and-answers) · [12 Limits and better options](#12-limits-and-better-options)

## 1 What KSHELL does

The nucleus is an inert core plus valence nucleons in a few orbits. KSHELL writes the Hamiltonian in the basis of all allowed Slater determinants with a given M and finds the lowest states with the Lanczos method. For Gamow–Teller decay it does one step more: it applies the operator στ to the ground state of the parent and uses the result as the first Lanczos vector of the daughter. The Lanczos states then carry the exact total strength, the correct centroid and width, and after about 100 iterations also the correct lowest states.

- Paper of the code: N. Shimizu, T. Mizusaki, Y. Utsuno, Y. Tsunoda, Comput. Phys. Commun. 244, 372 (2019), https://doi.org/10.1016/j.cpc.2019.06.011
- Source used here: https://github.com/GaffaSnobb/kshell, version 41ea03a of 3 October 2025. The license is GPLv3 (stated in its README). The code is therefore not copied into this repository. Script 1 downloads it.

## 2 Install

**Linux (Ubuntu, Debian)**

```sh
sudo apt update
sudo apt install git gfortran make liblapack-dev libopenblas-dev python3 python3-numpy python3-scipy python3-pandas python3-matplotlib
cd "N equals Z paper/shell model/code"
sh "1 install KSHELL.sh" ~/kshell          # download and compile, about 1 minute
export KSHELL_DIR=~/kshell                  # add this line to ~/.bashrc to keep it
```

**Windows.** KSHELL needs a Linux environment. Open PowerShell as administrator, type `wsl --install`, restart, open "Ubuntu" from the start menu and follow the Linux steps. Your Windows files are under `/mnt/c/Users/<name>/`.

**macOS**

```sh
brew install gcc openblas git
export LIBS="-L$(brew --prefix openblas)/lib -lopenblas -lm"
sh "1 install KSHELL.sh" ~/kshell
export KSHELL_DIR=~/kshell
```

What the script does, if you prefer to do it by hand:

```sh
git clone https://github.com/GaffaSnobb/kshell ~/kshell
cd ~/kshell/src
make FC=gfortran FFLAGS="-O3 -march=native -fopenmp -fallow-argument-mismatch" LIBS="-llapack -lblas -lm"
cp kshell.exe transit.exe count_dim.exe ../bin/
```

Check: `ls ~/kshell/bin/*.exe` must list `kshell.exe`, `transit.exe` and `count_dim.exe`. The ending .exe is only a name; they are Linux programs.

## 3 First run in five minutes

Gamow–Teller strength of ⁴²Ti (two protons above ⁴⁰Ca) with the KB3G interaction, by hand:

```sh
mkdir ~/test42Ti; cd ~/test42Ti
cp $KSHELL_DIR/snt/kb3g.snt .
printf '0\n' | python3 $KSHELL_DIR/bin/gen_partition.py kb3g.snt parent.ptn 2 0 +      # 42Ti: 2 valence protons, 0 neutrons
printf '0\n' | python3 $KSHELL_DIR/bin/gen_partition.py kb3g.snt daughter.ptn 1 1 +    # 42Sc: 1 proton, 1 neutron
cat > parent.input <<'END'
&input
  fn_int = "kb3g.snt"
  fn_ptn = "parent.ptn"
  fn_save_wave = "parent.wav"
  mtot = 0
  is_double_j = .true.
  n_eigen = 1
  maxiter = 300
  max_lanc_vec = 200
  hw_type = 2
&end
END
$KSHELL_DIR/bin/kshell.exe parent.input > parent.log
cat > GT.input <<'END'
&input
  fn_int = "kb3g.snt"
  fn_ptn = "daughter.ptn"
  fn_ptn_init = "parent.ptn"
  fn_load_wave = "parent.wav"
  op_type_init = "GT"
  mtot = 2
  is_double_j = .true.
  n_eigen = 10
  maxiter = 1
  max_lanc_vec = 60
  hw_type = 2
&end
END
$KSHELL_DIR/bin/kshell.exe GT.input > GT.log
grep "<H>" parent.log                    # energy of the ground state: -19.89198 MeV
grep "sum rule Sum" GT.log               # total B(GT): 6.00000 = 3(Z-N), the Ikeda sum rule
grep "strength function" GT.log | tail   # iteration, state, energy, B(GT), part of the total
```

The same with the Python layer of this folder:

```sh
cd "N equals Z paper/shell model/code"
python3 -c "from shell_model import *; print(gamow_teller('42Ti test','kb3g.snt',(20,20),22,20))"
```

## 4 Files you need

| File | What it holds | Where it comes from |
|---|---|---|
| `X.snt` | Interaction: list of orbits, single-particle energies, two-body matrix elements | published ones in `$KSHELL_DIR/snt`; own ones from `write_sdi` in [shell_model.py](code/shell_model.py), saved in [interactions](interactions) |
| `X.ptn` | Partition: allowed occupation numbers of the orbits, that is the model space of one nucleus | `gen_partition.py` |
| `X.input` | Settings of one run | written by hand or by `kshell()` in shell_model.py |
| `X.wav` | Wave functions (binary, large) | written by KSHELL, needed only for the next step, then deleted |
| `X.log` | All results as text | output of `kshell.exe` |

Structure of an .snt file (first lines of KB3G):

```
4 4   20 20            number of proton and neutron orbits, Z and N of the core
1  0 3 7 -1            orbit number, n, l, 2j, 2tz (-1 proton, +1 neutron): 1 = proton 0f7/2
...
8 0                    number of one-body terms, method
1 1   -8.6000          orbit, orbit, single-particle energy (MeV)
...
518 1 42 -0.33333      number of two-body terms, method 1: scaled with (A/42)^(-1/3)
1 1 1 1  0  -1.92      a b c d J  <ab;J|V|cd;J> (MeV)
```

Interactions used here: KB3G (pf shell, https://doi.org/10.1016/S0375-9474(01)00967-8), GXPF1A (pf shell, https://doi.org/10.1140/epjad/i2005-06-032-2), JUN45 (f5/2 p g9/2 shell, https://doi.org/10.1103/PhysRevC.80.064323) and a surface delta interaction made by us for g9/2 d5/2 g7/2 d3/2 s1/2.

## 5 Prepare the inputs

**Valence numbers.** Subtract the core: ⁵⁸Zn with KB3G has 30−20 = 10 valence protons and 28−20 = 8 neutrons. The daughter of β⁺ decay has one proton less and one neutron more.

**Partition.** `gen_partition.py` asks questions on the screen:

```
python3 $KSHELL_DIR/bin/gen_partition.py kb3g.snt out.ptn 10 8 +
   truncation scheme ?   0 = none    1 = particle-hole    2 = hw
   (for 1)  orbit numbers, for example   2 3 4 6 7 8        all orbits above f7/2
            min and max number of particles in them, for example   0 4
            empty line to finish
```

- The last argument is the parity, `+` or `-`.
- The output file must not exist yet.
- The number after `max` controls the size. "t = 2" in this folder means at most two particles above the closed shell.
- The daughter needs one unit more than the parent (t+1), because στ itself can lift one particle. Otherwise the sum rule is violated.

**Size before the run:** `python3 $KSHELL_DIR/bin/count_dim.py kb3g.snt out.ptn`. Look at the row `dim. 0` (2M = 0). Memory is dimension × 4 bytes × max_lanc_vec.

| Dimension | Memory, 100 vectors | Time for 60 iterations, 2 processors |
|---:|---:|---:|
| 10⁵ | 0.04 GB | below 1 min |
| 10⁶ | 0.4 GB | 2–4 min |
| 2 × 10⁶ | 0.8 GB | 3–8 min |
| 6 × 10⁶ | 2.5 GB | 15 min |
| 10⁸ | 40 GB | not possible on a small computer; cluster |

These times were measured with one run at a time. Two runs at once on two processors take many times longer.

**Settings in the .input file**

| Name | Meaning | Used here |
|---|---|---|
| `fn_int`, `fn_ptn` | interaction and partition | |
| `fn_save_wave`, `fn_load_wave`, `fn_ptn_init` | save the state; load the start state and its partition | parent, then daughter |
| `mtot` | 2M of the basis; with `is_double_j = .true.` only states with J = M | 0 for 0⁺, 2 for 1⁺ |
| `n_eigen` | number of states wanted | 1 (parent), 10 (daughter) |
| `max_lanc_vec`, `maxiter` | Lanczos vectors kept, number of restarts | 200 and 300 for a converged state; 60–100 and 1 for a strength function |
| `op_type_init` | operator applied to the loaded state | `"GT"`; `"E2"`, `"M1"` also exist |
| `eff_charge`, `gl`, `gs` | effective charges and g factors, not used for Gamow–Teller | |
| `hw_type` | oscillator length, 2 = 45A^(−1/3)−25A^(−2/3) | not used for Gamow–Teller |

For excited states with any J: `is_double_j = .false.`, `mtot = 0`, `n_eigen = 10`.

## 6 Run

```sh
export OMP_NUM_THREADS=8            # number of processors
export OMP_STACKSIZE=512m           # without this large runs can stop with "segmentation fault"
$KSHELL_DIR/bin/kshell.exe parent.input > parent.log
```

A long run in the background: `nohup $KSHELL_DIR/bin/kshell.exe parent.input > parent.log 2>&1 &`. Look at it with `tail -f parent.log`.

## 7 Read and use the results

- **Energy:** the line with `<H>` gives the energy relative to the core in MeV, `J` and `T` (as 2J/2 and 2T/2). The interactions contain no Coulomb energy.
- **Occupation numbers:** `<p Nj>` and `<n Nj>`, in the order of the orbits.
- **Total strength:** `sum rule Sum_k B(GT…)`. It is \|⟨στ⟩\|² without quenching and without g_A².
- **Strength function:** lines `strength function  iteration  state  energy  B(GT)  part`. Use only the lines with the largest iteration number.
- **Energy relative to the analog state:** energy of the 1⁺ state minus the energy of the parent. The interaction conserves isospin, so the analog state in the daughter has the same energy as the parent. This holds only if both use the same space. In a truncated space the daughter has one more excitation, and the analog state must be calculated there: lowest J = 0 state with `mtot = 0` (function `analog` in script 2). Without this step the result for ⁵⁸Zn is wrong by a factor of four.
- **Half-life:** each state decays with the rate q² g_A² B(GT) f(Q−E) / 6144.5 s. The rate function f is `rate(Q, Z, A)` in [../code/masses.py](../code/masses.py). [Script 3](code/3%20analyze%20and%20draw.py) does this and gives the effective B(GT) that can be compared directly with mass and half-life.
- **Quenching:** calculated strengths are larger than measured ones, because the valence space is finite. For the pf shell q = 0.744 ± 0.015, q² = 0.55 (https://doi.org/10.1103/PhysRevC.53.R2602).
- **Uncertainty of the calculation:** script 3 adds four parts in quadrature: half the difference of two interactions in the same space (KB3G or JUN45 against GXPF1A), the change in the last truncation step, 4% for q², and the change when the decay energy varies by 1σ. The result is `results/theory with uncertainties.csv` and Fig. S9. The parts are estimates. To add a second interaction, copy a line in `R` and give the name the ending ` gx`.
- **Test an interaction first:** proton and neutron parts must be equal for N ≈ Z nuclei. In `jj44pna.snt` they differ (f5/2 at −14.9 and −9.2 MeV), and the 1⁺ states of ⁶²Ge come out 6 MeV too high.

## 8 Repeat the results of the paper

```sh
export KSHELL_DIR=~/kshell
cd "N equals Z paper/shell model/code"
python3 "2 run KSHELL.py"                    # all runs that have no result yet (about 2 hours)
python3 "2 run KSHELL.py" "42Ti" "62Ge"      # only these, also if they exist
python3 "3 analyze and draw.py"              # tables and figures, a few seconds, KSHELL not needed
python3 "4 list all runs.py"                 # table of all runs with links to inputs and outputs
```

| Folder | Content |
|---|---|
| [code](code) | the three scripts and `shell_model.py` |
| [interactions](interactions) | the interactions made here |
| [runs](runs) | input, partition and shortened output of every run |
| [results](results) | one JSON file per run in `results/runs`, tables as CSV |
| [../figures](../figures) | Figs. 12, S8 and S9 as PDF and PNG |

## 9 Your own nucleus or interaction

Another nucleus with an existing interaction: one line in the dictionary `R` of [script 2](code/2%20run%20KSHELL.py), for example

```python
R['44V']=dict(inter='kb3g.snt',core=(20,20),Z=23,N=21)                                  # full space
R['56Cu t3']=dict(inter='gxpf1a.snt',core=(20,20),Z=29,N=27,trunc=(P,0,3),trunc_d=(P,0,4))
```

The parent must have a 0⁺ ground state. For other spins set `mtot` to 2J in `kshell` and make one daughter run for each of J−1, J and J+1.

Another strength of the surface delta interaction: `write_sdi('my.snt', A0=0.3, A1=0.25, esp=(-6.5, 0, 0.17, 2.2, 1.6))`. A0 and A1 are the strengths for T = 0 and T = 1 in MeV. `esp` are the single-particle energies of ¹⁰⁰Sn for g9/2, d5/2, g7/2, d3/2, s1/2. The program converts them to the core ⁸⁰Zr.

An interaction from another group: copy its .snt file to `interactions`. Files in NuShellX format are converted by `$KSHELL_DIR/bin/nushell2snt.py`.

## 10 Change the figures

All figures come from [script 3](code/3%20analyze%20and%20draw.py). It reads only the saved results. Titles and axis names are the texts after `set_title`, `xlabel` and `ylabel`, colors are at the top (`INK`, `RED`, …), limits are `xlim` and `ylim`, and the quenching factor and its uncertainty are `Q1` and `uQ1`. Figures are saved as PDF and PNG in the folder `figures` of the paper (Figs. 12, S8 and S9).

## 11 Problems and answers

| What you see | Reason | What to do |
|---|---|---|
| `Rank mismatch` or `Type mismatch` during compilation | gfortran 10 or newer | keep `-fallow-argument-mismatch` in FFLAGS |
| `cannot find -llapack` | library missing | install `liblapack-dev libopenblas-dev` |
| `Segmentation fault` at the start | stack too small | `export OMP_STACKSIZE=512m; ulimit -s unlimited` |
| `Illegal instruction` | compiled on another computer | compile again, or `ARCH= sh "1 install KSHELL.sh"` |
| gen_partition stops or asks nothing | output file exists | delete it first |
| Killed without message | memory full | fewer `max_lanc_vec` or smaller truncation |
| Total B(GT) smaller than 3(Z−N) in a complete space | daughter truncated too much | give the daughter t+1 |
| The daughter run stops after `Norm : 1E-09` | the strength is zero (for example SU(4) symmetry) | this is the result, not an error |
| Lowest 1⁺ energies still change | too few iterations | `max_lanc_vec` 100–200 |

## 12 Limits and better options

- KSHELL itself is fast and well tested. The largest gain comes from a larger computer: it runs with MPI on many nodes, and its description gives a limit of tens of billions of basis states.
- The surface delta interaction is a simple model. It is good for ratios between neighboring nuclei and not for absolute energies. A realistic interaction for the space around ¹⁰⁰Sn is the most useful improvement. It can be calculated with open codes: NuHamil (matrix elements of nuclear forces, https://github.com/Takayuki-Miyagi/NuHamil-public) and imsrg++ (valence-space interaction and Gamow–Teller operator, https://github.com/ragnarstroberg/imsrg). imsrg++ writes files that KSHELL reads. With them the quenching factor is no longer needed.
- For heavier N = Z nuclei such as ⁷⁴Sr the space is too large for exact diagonalization. The Monte Carlo shell model, or a deformed mean field with QRPA, is then the better tool.
- Truncated results should be extrapolated: compare t = 2, 3 and 4 and state the difference as uncertainty.
