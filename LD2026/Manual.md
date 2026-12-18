---
title: "Liquid-drop analysis  /  Reproduction manual"
subtitle: "LD2026   •   Python 3.12   •   OES research series"
---

# Reproduce the study

Work in the LD2026 folder. Verify the distributed files before regenerating them. On Linux or macOS with Bash, use Python 3.12, Pandoc, XeLaTeX, a standard TeX Live installation and DejaVu fonts. On Windows use WSL with the same commands.

~~~bash
sha256sum -c SHA256SUMS
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
bash run.sh
~~~

The numerical stage needs no network after installation. For a numerical run without document software, run the three Python commands below, in order. The scripts overwrite generated outputs in this folder. Make a separate copy for variants.

~~~bash
python fit.py
python profile_fit.py
python validate.py
~~~

## Inputs and provenance

The four files in input are immutable snapshots. AME2020 mass_1.mas20 was recovered from the research workspace's 102Tc mass-astro bridge archive. The other three files come from the supplied OES_final_EN.zip under code/data. The AME2026 file is dated 24 October 2026. These are the snapshots used in the analysis. No preprint values were substituted. A live AMDC release comparison was not performed.

Cite the evaluation papers identified in the input headers. AME2020 is Huang et al. and Wang et al., Chinese Physics C 45, 030002 and 030003 (2021). NUBASE2020 is Kondev et al., 030001. The 2026 headers identify Huang et al. and Kondev et al., Chinese Physics C 50 (2026). See the [AMDC data portal](https://www-nds.iaea.org/amdc/). For the historical mass formula see C. F. von Weizsäcker, Z. Phys. 96, 431 (1935). The extended basis is the specification of this study.

# How each program works

1. **basis.py** reads AME columns 5–9, 10–14, 15–19, 29–42 and 43–54 for N, Z, A, mass excess and uncertainty. It checks the mass number and duplicate keys. NUBASE uses the zero state flag in column 8 and the two mass tokens following column 18. It preserves estimates in audit tables and excludes them from fits. Importing the module writes counts and audits.
2. **fit.py** holds out whole contiguous Z ranges. For each trial exponent, form the signed basis in the report and solve the linear problem from scratch within each training fold. One iteration row represents ten solves. Fold RMS values are diagnostics. Square them and weight by validation counts to reconstruct the pooled squared error. The last row evaluates the fixed-power reference with the LD5 basis. The grid and bounded search share a trace.
3. **fit.py** next solves the full and common sets and checks agreement with a pseudoinverse. Bootstrap draws use NumPy seed 20261218. Covariance matrices are in squared MeV, indexed by coefficient names. Use the complete matrix for linear combinations at fixed exponent. For a design row $x$, the conditional parameter variance of the prediction is $x C x^T$. It omits model discrepancy. The two figure pairs come from the final plotting section.
4. **profile_fit.py** repeats the exponent search separately for each table using training RMS. Its 24 minima are descriptive. A result from AME2026 cannot be used to predict the new 2026 subset.
5. **validate.py** rebuilds binding predictions with a separate scalar expression, checks RMS to one micro-MeV, tests held-out membership, verifies audit and fit counts and checks covariance eigenvalues. The test expects the archived samples. Revise these assertions for new data only after reviewing the changed rows.
6. **render.sh** builds five formats from each Markdown source. The prose and tables are a frozen account of the delivered run. If data or model settings change, revise the numerical text before publishing. The HTML embeds figures. Keep the figures directory alongside the TeX and Markdown files.

# Read and extend the results

Use the following CSV files in results. AM and NU denote AME and NUBASE. The suffix is the edition. The common sets are AME only.

- **counts, audit20, audit26** list cardinalities and matched masses. The audit difference is NUBASE minus AME in keV.
- **scores, iterations** record validation and frozen new-coverage errors. **coefficients** contains 42 fits at fixed or validation-selected powers. Empty fields denote absent terms.
- **free_p, profile_iterations** contain all coefficients at the separate minima and each trial. Copy a complete row including p.
- **predictions** lists fit or front sample, input uncertainty in keV and B, Bfit and resid in MeV. To obtain predicted mass excess, subtract 1000 times resid from ME_keV.
- **uncertainties, cov** provide conditional chain-bootstrap results for Fixed, LD5 and the selected specification. **local** lists complete-stencil RMS in keV. Parity zero is even.
- **validation.txt** records the executable checks. The SHA manifest verifies distributed bytes. PDF metadata and rendering can change on rebuild.

## Worked example and troubleshooting

For tin-132 use Z = 50 and N = 82. The pairing multiplier is +1. For the fixed fit the pairing contribution is $12.04159/\sqrt{132}$ MeV, about 1.048 MeV. Extract the full result with the following Python snippet.

~~~python
import pandas as pd
d = pd.read_csv("results/predictions.csv")
print(d.query("Z==50 and N==82 and source=='AM26' "
              "and model=='Fixed'")[["B","Bfit","resid"]])
~~~

If a reader fails, compare the input hash and check that fixed-width spacing and hash markers survived download. If a matrix loses rank, check the selected range for missing parity classes. If only rendering fails, retain the CSV files and run bash render.sh after installing the missing fonts or TeX packages. For a new exponent scan change the grid and bounds together. Keep the 2026 test set sealed until the analysis rule is fixed.
