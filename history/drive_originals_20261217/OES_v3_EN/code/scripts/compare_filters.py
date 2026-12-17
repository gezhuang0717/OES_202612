#!/usr/bin/env python3
"""
compare_filters.py -- quantitative comparison of the new filters with the established mass filters.

Established filters (definitions on atomic mass excesses ME; linear terms of B = Z ME_H + N ME_n - ME cancel):
  D3   three-point OES indicator   (-1)^N/2 [ME(N+1) - 2ME(N) + ME(N-1)]                 (Jensen 1984; Satula 1998)
  D4   four-point OES indicator    (-1)^N/4 [ME(N+1) - 3ME(N) + 3ME(N-1) - ME(N-2)]  * sign  (Jensen 1984; Bender 2000)
  D5   five-point OES indicator    (-1)^N/8 [ME(N+2) - 4ME(N+1) + 6ME(N) - 4ME(N-1) + ME(N-2)] (Jensen 1984; Bender 2000)
  d2n  two-neutron shell gap       S2n(N) - S2n(N+2) = ME(N-2) - 2ME(N) + ME(N+2)        (Lunney 2003; CoN_PT)
  dVpn proton-neutron interaction  -(1/4)[ME(Z,N) - ME(Z,N-2) - ME(Z-2,N) + ME(Z-2,N-2)] (Zhang, Casten, Brenner 1989)
New filters: R, Roes, K, Abar, G, CD, C (oes.filters).  OES indicators are normalised so that the pure pairing surface
ME = -Delta (1 + (-1)^N)/2 gives +Delta.

Tests (all exact, on synthetic surfaces): polynomial background removed, response to constant staggering, to a linear
staggering gradient, to a shell kink (unit drop of S2n at N = M), white-noise gain sqrt(sum w^2), maximum kernel overlap
(cosine, over all relative shifts) with the shell-curvature kernel K and with the gradient kernel Abar, and |H(k)|.
On AME2026: clean values of every filter, Spearman correlations between them, and the variance each model explains.

USAGE  python3 -I scripts/compare_filters.py --mass data/ame2026/mass_1.mas26 --raw data/raw --out results_ame2026
OUTPUT results_ame2026/filter_comparison.json
"""
import argparse, os, sys, json
import numpy as np, pandas as pd
from scipy.stats import spearmanr
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from oes import data as D, filters as F, stats as S     # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--mass", required=True); ap.add_argument("--raw", required=True); ap.add_argument("--out", required=True)
a = ap.parse_args()


# ------------------------------------------------------------------ kernels of the established filters
def k_D4(Z, N, axis="n"):
    s = (-1) ** (N % 2) / 4.0
    w = {1: 1, 0: -3, -1: 3, -2: -1}
    return {((0, d) if axis == "n" else (d, 0)): s * v for d, v in w.items()}


def k_D5(Z, N, axis="n"):
    s = (-1) ** (N % 2) / 8.0
    w = {2: 1, 1: -4, 0: 6, -1: -4, -2: 1}
    return {((0, d) if axis == "n" else (d, 0)): s * v for d, v in w.items()}


def k_d2n(Z, N, axis="n"):
    w = {-2: 1, 0: -2, 2: 1}
    return {((0, d) if axis == "n" else (d, 0)): float(v) for d, v in w.items()}


def k_dVpn(Z, N, axis="n"):
    return {(0, 0): -0.25, (0, -2): 0.25, (-2, 0): 0.25, (-2, -2): -0.25}


OLD = {"D3": F.k_D3, "D4": k_D4, "D5": k_D5, "d2n": k_d2n, "dVpn": k_dVpn}
NEW = {"R": F.k_R, "Roes": F.k_Roes, "K": F.k_K, "Abar": F.k_Abar, "G": F.k_G, "CD": F.k_CD, "C": F.k_C}
ALLK = {**OLD, **NEW}


def apply(kern, surf, Z, N):
    return sum(w * surf(Z + dz, N + dn) for (dz, dn), w in kern(Z, N, "n").items())


# normalise the OES indicators D4, D5 on the pure pairing surface (sign and scale)
pair = lambda Z, N: -1000.0 * (1 + (-1) ** (N % 2)) / 2
for nm in ("D4", "D5"):
    r_even, r_odd = apply(OLD[nm], pair, 50, 70), apply(OLD[nm], pair, 50, 71)
    sc = 1000.0 / r_even
    base = OLD[nm]
    OLD[nm] = (lambda b, c: (lambda Z, N, axis="n": {k: c * v for k, v in b(Z, N, axis).items()}))(base, sc)
    ALLK[nm] = OLD[nm]

# ------------------------------------------------------------------ exact synthetic tests (1D along N; Z fixed)
Z0, N0 = 50, 70
res = {}
for nm, k in ALLK.items():
    ker = k(Z0, N0, "n")
    two_d = any(dz != 0 for dz, _ in ker)
    r = {"masses": len(ker), "noise_gain": float(np.sqrt(sum(w * w for w in ker.values()))), "two_d": two_d}
    # smooth background: highest polynomial degree p in N (and Z) whose response vanishes
    deg = -1
    for p in range(0, 7):
        if abs(apply(k, lambda Z, N: (N / 10.0) ** p + (Z / 10.0) ** p, Z0, N0)) < 1e-9:
            deg = p
        else:
            break
    r["poly_removed"] = deg
    # constant OES (pure pairing surface, Delta = 1 MeV) at both parities
    r["oes_const"] = [round(apply(k, pair, Z0, N0), 3), round(apply(k, pair, Z0, N0 + 1), 3)]
    # linear OES gradient: Delta(N) = 1000 + g (N - N0) with g = 10 keV per neutron; response attributable to g
    gsurf = lambda Z, N: -(1000.0 + 10.0 * (N - N0)) * (1 + (-1) ** (N % 2)) / 2
    r["oes_gradient_per_g"] = [round((apply(k, gsurf, Z0, N0) - apply(k, pair, Z0, N0)) / 10.0, 3),
                               round((apply(k, gsurf, Z0, N0 + 1) - apply(k, pair, Z0, N0 + 1)) / 10.0, 3)]
    # OES curvature: Delta(N) = 1000 + (c/2) (N - N0)^2 with c = 10 keV; response attributable to c
    csurf = lambda Z, N: -(1000.0 + 5.0 * (N - N0) ** 2) * (1 + (-1) ** (N % 2)) / 2
    r["oes_curv_per_c"] = [round((apply(k, csurf, Z0, N0) - apply(k, pair, Z0, N0)) / 10.0, 3),
                           round((apply(k, csurf, Z0, N0 + 1) - apply(k, pair, Z0, N0 + 1)) / 10.0, 3)]
    # two-dimensional components: smooth p-n interaction a N Z (a = 10 keV) and odd-odd staggering eps (200 keV)
    pn = lambda Z, N: 10.0 * N * Z
    oo = lambda Z, N: -200.0 * ((N % 2 == 1) and (Z % 2 == 1))
    r["pn_smooth"] = [round(apply(k, pn, Z0 + dz, N0 + dn), 3) for dz, dn in ((0, 0), (1, 1))]
    r["odd_odd"] = [round(apply(k, oo, Z0 + dz, N0 + dn), 3) for dz, dn in ((0, 0), (1, 1), (0, 1), (1, 0))]
    # shell kink: S2n drops by 1 MeV between N = M and M + 2 (closure at M = 70); ME built from S2n
    M = 70
    def kink(Z, N):
        x = N - M
        return 500.0 * x * (x > 0)          # ME rises by 500 keV per neutron beyond M: S2n drops by 1 MeV
    prof = [apply(k, kink, Z0, n) for n in range(M - 5, M + 7)]
    r["kink_profile"] = [round(v, 3) for v in prof]
    r["kink_max"] = float(np.max(np.abs(prof))); r["kink_width"] = int(np.sum(np.abs(np.array(prof)) > 1e-9))
    res[nm] = r


# maximum kernel overlap (cosine over all relative shifts along N, both parities of the reference position)
def vec(k, Z, N):
    return {dn: w for (dz, dn), w in k(Z, N, "n").items() if dz == 0}


def overlap(ka, kb):
    best = 0.0
    for Na in (70, 71):
        A = vec(ka, 50, Na)
        for Nb in range(Na - 6, Na + 7):
            B = {dn + (Nb - Na): w for dn, w in vec(kb, 50, Nb).items()}
            num = sum(A.get(d, 0) * B.get(d, 0) for d in set(A) | set(B))
            den = np.sqrt(sum(v * v for v in A.values()) * sum(v * v for v in B.values()))
            if den > 0:
                best = max(best, abs(num) / den)
    return float(best)


for nm, k in ALLK.items():
    if not res[nm]["two_d"]:
        res[nm]["overlap_K"] = round(overlap(k, F.k_K), 3); res[nm]["overlap_Abar"] = round(overlap(k, F.k_Abar), 3)

# kernel cosine at the stored position (the position at which the analysis compares two filters), both parities
def cos0(ka, kb):
    out = []
    for N in (70, 71):
        A, B = ka(50, N, "n"), kb(50, N, "n")
        num = sum(A.get(d, 0) * B.get(d, 0) for d in set(A) | set(B))
        out.append(num / np.sqrt(sum(v * v for v in A.values()) * sum(v * v for v in B.values())))
    return [round(float(x), 3) for x in out]


PAIRS = [("D3", "d2n"), ("D3", "D5"), ("D3", "K"), ("D3", "Abar"), ("d2n", "K"), ("d2n", "Abar"), ("Roes", "K"), ("R", "K"),
         ("K", "Abar"), ("K", "G"), ("Abar", "G"), ("dVpn", "CD"), ("CD", "C")]
cosines = {f"{a_}|{b_}": cos0(ALLK[a_], ALLK[b_]) for a_, b_ in PAIRS}

# frequency responses |H(k)| (1D kernels; the (-1)^N factor is a shift by pi, removed by evaluating at the even position)
kk = np.linspace(1e-3, np.pi, 400)
H = {}
for nm, k in ALLK.items():
    if res[nm]["two_d"]:
        continue
    v = vec(k, 50, 70)
    H[nm] = [float(abs(sum(w * np.exp(1j * q * d) for d, w in v.items()))) for q in kk]

# ------------------------------------------------------------------ the separation demonstration (synthetic chain)
# smooth liquid-drop-like background + shell kink at N=82 + pairing whose size grows linearly beyond the closure
Ns = np.arange(60, 106)
bg = lambda N: -8000.0 * N + 9.0 * (N - 60) ** 2
# pairing gap 1.1 MeV that grows by 60 keV per neutron between N = 90 and 100 (a "pairing ramp" away from the kink)
gap = lambda N: 1100.0 + 60.0 * min(max(N - 90, 0), 10)
demo_surface = lambda Z, N: bg(N) + 450.0 * (N - 82) * (N > 82) - gap(N) * (1 + (-1) ** (N % 2)) / 2
demo = {"N": Ns.tolist()}
for nm in ("D3", "D5", "d2n", "R", "K", "Abar"):
    demo[nm] = [float(apply(ALLK[nm], demo_surface, 50, int(n))) for n in Ns]

# ------------------------------------------------------------------ AME2026: clean values of all filters, correlations, models
T = D.read_any(a.mass)
models = {m: D.read_theory(os.path.join(a.raw, f)) for m, f in D.THEORY_FILES.items()}
rows = []
for (Z, N), e in T.items():
    if Z < 8:                      # same clean definition as run_analysis.py: measured masses only, Z >= 8
        continue
    for nm, k in ALLK.items():
        v = F.evaluate(T, Z, N, k(Z, N, "n"))
        if not v or not v[2]:
            continue
        row = {"Z": Z, "N": N, "filt": nm, "value": v[0], "sigma": v[1]}
        for m, tab in models.items():
            mv = F.evaluate(tab, Z, N, k(Z, N, "n"))
            row[m] = mv[0] if mv else np.nan
        rows.append(row)
df = pd.DataFrame(rows)
MAGIC = np.array([8, 20, 28, 50, 82, 126])
far = lambda n: np.min(np.abs(MAGIC - n)) >= 4
expl = {}
for nm, g in df.groupby("filt"):
    expl[nm] = {"n": int(len(g)), "rms": float(np.sqrt((g.value ** 2).mean())),
                # largest explained variance attainable when the model is exact and only experimental noise remains
                "noise_ceiling": float(1 - (g.sigma ** 2).mean() / (g.value ** 2).mean()),
                "median_far": float(g[g.N.map(far)].value.median()), "median_abs_far": float(g[g.N.map(far)].value.abs().median())}
    for m in models:
        gg = g.dropna(subset=list(models)).reset_index(drop=True)   # same sample for every model, as in run_analysis.py
        ex, mo = gg.value.values, gg[m].values
        est, lo68, hi68, lo95, hi95 = S.chain_bootstrap(np.arange(len(gg)), gg.Z.values,
                                                        stat=lambda i: S.explained_variance(ex[i.astype(int)], mo[i.astype(int)]), n_boot=1000, seed=7)
        expl[nm][m] = float(est); expl[nm][m + "_ci95"] = [lo95, hi95]
# correlations at common positions (same Z, N); K and Abar live at N+1/2 and are compared there as stored
piv = df.pivot_table(index=["Z", "N"], columns="filt", values="value")
order = ["D3", "D4", "D5", "d2n", "R", "Roes", "K", "Abar", "G"]
piv = piv.copy()
def _rho(f1, f2):
    if f1 == f2:
        return 1.0
    d = piv[[f1, f2]].dropna()
    return float(spearmanr(d[f1].values, d[f2].values)[0])


corr = {f1: {f2: _rho(f1, f2) for f2 in order} for f1 in order}

# two-dimensional filters: C_Delta versus the established delta V_pn on the same nuclei
two = piv[["CD", "dVpn"]].dropna() if "dVpn" in piv else None
corr2d = {"CD_dVpn": float(spearmanr(two.CD.values, two.dVpn.values)[0]), "n": int(len(two))} if two is not None else {}
out = {"synthetic": res, "corr2d": corr2d, "cosines": cosines, "freq": {"k_over_pi": (kk / np.pi).tolist(), "H": H}, "demo": demo,
       "explained": expl, "spearman": corr, "order": order}
json.dump(out, open(os.path.join(a.out, "filter_comparison.json"), "w"), indent=1)
print("filter comparison written;", {k: (v["poly_removed"], v["oes_const"], v.get("overlap_K")) for k, v in res.items()})
