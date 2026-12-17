#!/usr/bin/env python3
"""
diag_KA.py -- is the K-Abar anticorrelation (paper Fig. 7) physical, or an artefact?

Three independent checks (each answers a different way the correlation could be fake):
  1. Selection/parity: Spearman separately for even- and odd-N half-integer positions (the
     residual curvature leakage into Abar alternates in sign with N, so a leakage artefact
     would flip sign between parities), by mass region, and with the light region removed.
  2. Null by chain-shift: within every isotopic chain, Abar is circularly shifted by a random
     offset (>= 3 steps), destroying the K-Abar alignment but keeping each chain's
     autocorrelation and value distribution.  1000 surrogates -> p-value.
  3. Models: the same statistic computed on WS4, HFB-27, FRDM-2012, BSkG4 on the identical
     nuclide set.  A generic consequence of smooth shell + pairing structure would appear in
     all models; agreement or disagreement with experiment is itself informative.
Also: synthetic surface with uncorrelated random shell curvature and random staggering
amplitude through the exact kernels -> verifies the estimator gives ~0 when no physical link.

USAGE: python3 -I scripts/diag_KA.py --results results --raw data/raw
"""
import sys, argparse, os, sys, json
import numpy as np, pandas as pd
from scipy.stats import spearmanr
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from oes import filters as F, data as D   # noqa: E402

ap = argparse.ArgumentParser(); ap.add_argument("--results", required=True); ap.add_argument("--raw", required=True)
ap.add_argument("--mass", default=None, help="mass file of the edition (for the noise-induced correlation)")
a = ap.parse_args()
df = pd.read_csv(os.path.join(a.results, "filters_long.csv"))
MODELS = ["WS4", "HFB-27", "FRDM-2012", "BSkG4"]
MAG = (2, 8, 20, 28, 50, 82, 126)


def joined(axis="n"):
    c = lambda f: df[(df.filt == f) & (df.axis == axis) & df.clean].set_index(["Z", "N"])
    k, ab = c("K"), c("Abar")
    j = k[["value"] + MODELS].join(ab[["value"] + MODELS], lsuffix="_K", rsuffix="_A", how="inner").reset_index()
    pos = (j.N if axis == "n" else j.Z) + 0.5
    keep = (j.Z + j.N >= 40) & np.array([all(abs(x - m) > 3 for m in MAG) for x in pos])
    return j[keep].reset_index(drop=True)


out = {}
j = joined("n")
rho = lambda x, y: float(spearmanr(x, y)[0])
out["all"] = dict(n=len(j), rho=rho(j.value_K, j.value_A), rho2=rho(j.value_K, j.value_A) ** 2)

# ---- check 1: parity, regions
out["by_parity"] = {lab: dict(n=int(m.sum()), rho=rho(j.value_K[m], j.value_A[m]))
                    for lab, m in (("N even (pos N+1/2)", (j.N % 2 == 0)), ("N odd", (j.N % 2 == 1)))}
regions = {"A 40-99": (40, 100), "A 100-149": (100, 150), "A 150-199": (150, 200), "A 200+": (200, 400)}
out["by_A"] = {lab: dict(n=int(((j.Z + j.N >= lo) & (j.Z + j.N < hi)).sum()),
                         rho=rho(j.value_K[(j.Z + j.N >= lo) & (j.Z + j.N < hi)], j.value_A[(j.Z + j.N >= lo) & (j.Z + j.N < hi)]))
               for lab, (lo, hi) in regions.items()}
# transitional regions vs the rest (N=56-62 with Z=36-42; N=86-94 with Z=58-66)
tr = ((j.N.between(56, 62) & j.Z.between(36, 42)) | (j.N.between(86, 94) & j.Z.between(58, 66)))
out["transitional"] = dict(n=int(tr.sum()), rho=rho(j.value_K[tr], j.value_A[tr]))
out["without_transitional"] = dict(n=int((~tr).sum()), rho=rho(j.value_K[~tr], j.value_A[~tr]))
# per-chain sign consistency: fraction of chains (>=8 points) with negative within-chain rho
signs = []
for Z, g in j.groupby("Z"):
    if len(g) >= 8:
        signs.append(rho(g.value_K, g.value_A))
out["within_chain"] = dict(n_chains=len(signs), frac_negative=float(np.mean(np.array(signs) < 0)),
                           median_rho=float(np.median(signs)))

# ---- check 2: chain-shift null
rng = np.random.default_rng(2026)
obs = out["all"]["rho"]; null = []
groups = [g.index.values for _, g in j.groupby("Z")]
for _ in range(1000):
    shifted = j.value_A.values.copy()
    for ix in groups:
        n = len(ix)
        if n >= 7:
            s = rng.integers(3, n - 2)
            shifted[ix] = np.roll(j.value_A.values[ix], s)
    null.append(rho(j.value_K, shifted))
null = np.array(null)
out["chain_shift_null"] = dict(mean=float(null.mean()), sd=float(null.std()), p_two_sided=float(np.mean(np.abs(null) >= abs(obs))),
                               z=float((obs - null.mean()) / null.std()))

# ---- check 3: models on the same set
out["models"] = {m: dict(rho=rho(j[m + "_K"], j[m + "_A"])) for m in MODELS}

# ---- check 5: fit with uncertainty band, conditional medians, and the noise-induced correlation
def theil_sen(x, y):
    """median of pairwise slopes (pairs with equal x skipped) and median intercept"""
    x, y = np.asarray(x, float), np.asarray(y, float)
    i, k = np.triu_indices(len(x), 1); dx = x[k] - x[i]; ok = dx != 0
    b = float(np.median((y[k] - y[i])[ok] / dx[ok])); return b, float(np.median(y - b * x))

xK, yA, zc = j.value_K.values, j.value_A.values, j.Z.values
b0, a0 = theil_sen(xK, yA)
qs = np.quantile(xK, np.linspace(0, 1, 11)); qs[0] -= 1e-9; qs[-1] += 1e-9
cen = [float(np.median(xK[(xK > qs[i]) & (xK <= qs[i + 1])])) for i in range(10)]
med = [float(np.median(yA[(xK > qs[i]) & (xK <= qs[i + 1])])) for i in range(10)]
rng_f = np.random.default_rng(404); chains = np.unique(zc); bs, as_, rhos, meds = [], [], [], []
xg = np.linspace(-800, 800, 81)
for _ in range(400):
    pick = rng_f.choice(chains, size=len(chains), replace=True)
    idx = np.concatenate([np.where(zc == c)[0] for c in pick])
    b_, a_ = theil_sen(xK[idx], yA[idx]); bs.append(b_); as_.append(a_)
    rhos.append(rho(xK[idx], yA[idx]))
    meds.append([float(np.median(yA[idx][(xK[idx] > qs[i]) & (xK[idx] <= qs[i + 1])])) if np.any((xK[idx] > qs[i]) & (xK[idx] <= qs[i + 1])) else np.nan for i in range(10)])
bs, as_, meds = np.array(bs), np.array(as_), np.array(meds)
lines = as_[:, None] + bs[:, None] * xg[None, :]
out["fit"] = dict(theil_slope=b0, theil_intercept=a0,
                  slope_ci95=[float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))],
                  rho_ci95=[float(np.percentile(rhos, 2.5)), float(np.percentile(rhos, 97.5))],
                  band=dict(x=xg.tolist(), lo95=np.percentile(lines, 2.5, axis=0).tolist(), hi95=np.percentile(lines, 97.5, axis=0).tolist()),
                  bins=dict(K_median=cen, A_median=med, lo68=np.nanpercentile(meds, 16, axis=0).tolist(), hi68=np.nanpercentile(meds, 84, axis=0).tolist(),
                            n_per_bin=int(len(xK) // 10)), n_boot=400)
# noise: covariance of K and Abar induced by the mass uncertainties (kernels share masses).
# For equal uncorrelated errors it is exactly zero (orthogonal kernels); with the real, unequal
# errors it is not, so its size is computed here and compared with the observed covariance.
if a.mass:
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    from oes import data as D, filters as F
    T = D.read_any(a.mass); cv, vK, vA, rmax = [], [], [], 0.0
    for Z, N in zip(j.Z, j.N):
        kK, kA = F.k_K(Z, N, "n"), F.k_Abar(Z, N, "n")
        s2 = {k: T[(Z + k[0], N + k[1])].sigma ** 2 for k in set(kK) | set(kA)}
        c_ = sum(kK.get(k, 0) * kA.get(k, 0) * s2[k] for k in s2)
        vk_ = sum(w * w * s2[k] for k, w in kK.items()); va_ = sum(w * w * s2[k] for k, w in kA.items())
        cv.append(c_); vK.append(vk_); vA.append(va_)
        if vk_ > 0 and va_ > 0: rmax = max(rmax, abs(c_) / np.sqrt(vk_ * va_))
    out["noise"] = dict(mean_cov=float(np.mean(cv)), obs_cov=float(np.cov(xK, yA)[0, 1]),
                        r_noise=float(np.mean(cv) / (np.std(xK) * np.std(yA))),
                        noise_var_frac_K=float(np.mean(vK) / np.var(xK)), noise_var_frac_A=float(np.mean(vA) / np.var(yA)),
                        max_pointwise_noise_corr=float(rmax))

# ---- synthetic control through the exact kernels
syn = {}
NN = np.arange(0, 400)
vals = []
for trial in range(200):
    g = np.cumsum(np.cumsum(rng.normal(0, 150, len(NN))))           # random-walk curvature (keV)
    A = 600 + np.cumsum(rng.normal(0, 30, len(NN)))                 # independent slowly varying amplitude
    me = -g + ((-1) ** NN) * (-A / 2)                                # staggering with independent amplitude
    tab = {(50, int(n)): D.Entry(float(me[i]), 1.0, False) for i, n in enumerate(NN)}
    kv = [F.evaluate(tab, 50, int(n), F.k_K(50, int(n), "n"))[0] for n in range(10, 390)]
    av = [F.evaluate(tab, 50, int(n), F.k_Abar(50, int(n), "n"))[0] for n in range(10, 390)]
    vals.append(rho(kv, av))
out["synthetic_independent"] = dict(mean=float(np.mean(vals)), sd=float(np.std(vals)), n_trials=len(vals))

json.dump(out, open(os.path.join(a.results, "diag_KA.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
