# OES v3 independent critical audit, 2026-12-17

The review concerns the user's submitted-for-review manuscript and Drive data.
No data or source in Drive was changed. The audit inputs below are exact
local copies of the user's Drive files. SHA256SUMS identifies them.

## Reproduce (Python 3.12.16 tested)
From this directory:
```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
sha256sum -c SHA256SUMS
python scripts/independent_audit.py
python scripts/extra_audit.py
python scripts/parity_audit.py
```

The first script independently parses AME2026 and evaluates the finite mass
kernels, compares 42,375 exported non-R rows with values, diagonal propagated
uncertainties, and flags, and recalculates post-closure bootstrap intervals,
quenching, and common-support results. The second independently parses all
four model mass tables, checks exported model values, evaluates zero- vs
mean-reference skill, common support, covariance upper bounds and Wigner
leakage. The third rebuilds the two correlation diagnostics and repeats
N=28 with one million resamples. Outputs are saved under outputs/.

Important: This is not a full AME covariance reconstruction; uncertainties
are diagonal unless an explicit upper bound is stated. The parity-marginal
permutation is an illustrative diagnostic, not a significance test preserving
the entire original mass-series covariance. The test log for the author's
identity suite was obtained separately from the original Drive code.
Model filters are evaluated only on the supplied tables; neither BSkG5
nor newer HFB tables were analyzed. The calculations do not alter any source
manuscript, Drive file, or Git repository.
