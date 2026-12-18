#!/usr/bin/env python3
"""
v7_recent.py -- recent direct mass measurements as a test of the filters (sensitivity analysis, not a new evaluation).

Datasets (data/recent/recent_measurements.csv, values as quoted in the public arXiv full texts):
  GSI2026    203,204Pt and 204-206Au, storage ring (arXiv:2607.10894)
  JYFL2026   146-151Ba, JYFLTRAP PI-ICR (arXiv:2612.07157)
  TITAN2026  149-151Cs, 149-152Ba, MR-TOF-MS (arXiv:2608.05476)
For every measured nuclide the script compares the new value with AME2026 and AME2020. GSI and JYFLTRAP are separate substitution scenarios. TITAN is a cross-check.
Numerical agreement alone cannot establish inclusion in a mass adjustment.

Because every filter is a linear combination of masses, F = W m, the change of every filter is exact:
    dF = W dm,   Var(dF) = W (Sigma_new + Sigma_AME - Sigma_new,AME - Sigma_AME,new) W^T.
Here Sigma_new,AME is unknown and set to zero (independent measurements), and both Sigma are diagonal; this is stated in
the paper. AME2026 entries are never overwritten: each update is a separate table built in memory.

USAGE  python3 -I scripts/v7_recent.py --results results_ame2026
OUTPUT results_ame2026/v7_recent.json, v7_recent_changes.csv
"""
import argparse, csv, json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from oes import data as D, filters as F                                    # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--results", required=True)
ap.add_argument("--mass", default="data/ame2026/mass_1.mas26")
ap.add_argument("--old20", default="../LD2026/input/mass_1.mas20")
ap.add_argument("--recent", default="data/recent/recent_measurements.csv")
ap.add_argument("--raw", default="data/raw")
a = ap.parse_args()
J = lambda f: os.path.join(a.results, f)
T26, T20 = D.read_any(a.mass), D.read_any(a.old20)
TAB = {m: D.read_theory(os.path.join(a.raw, f)) for m, f in D.THEORY_FILES.items()}
EL = {54: "Xe", 55: "Cs", 56: "Ba", 57: "La", 77: "Ir", 78: "Pt", 79: "Au", 80: "Hg", 81: "Tl"}
rows = [r for r in csv.DictReader(l for l in open(a.recent) if not l.startswith("#"))]
OUT = dict(compare=[], updates={}, n126={}, ba={})

# ---------------------------------------------------------------- 1. comparison with AME2026 and AME2020
for r in rows:
    z, A = int(r["Z"]), int(r["A"]); n = A - z
    m, s = float(r["me_keV"]), float(r["sigma_keV"])
    e, o = T26[(z, n)], T20.get((z, n))
    OUT["compare"].append(dict(source=r["source"], Z=z, N=n, A=A, el=r["el"], me=m, sigma=s, me26=e.me, sig26=e.sigma, ext26=e.extrapolated,
                               me20=None if o is None else o.me, sig20=None if o is None else o.sigma, ext20=None if o is None else o.extrapolated,
                               d26=m - e.me, z26=(m - e.me) / np.hypot(s, e.sigma)))
src_rows = {}
for c in OUT["compare"]:
    src_rows.setdefault(c["source"], []).append(c)
OUT["status"] = {k: ("cross-check only" if k == "TITAN2026" else "separate sensitivity scenario") for k in src_rows}
OUT["max_abs_diagonal_ratio"] = {k:max(abs(c["z26"]) for c in v) for k,v in src_rows.items()}
# cross-facility check for 151Ba
j = next(c for c in OUT["compare"] if c["source"] == "JYFL2026" and c["A"] == 151 and c["el"] == "Ba")
t = next(c for c in OUT["compare"] if c["source"] == "TITAN2026" and c["A"] == 151 and c["el"] == "Ba")
OUT["ba151_jyfl_minus_titan"] = dict(d=j["me"] - t["me"], sigma=float(np.hypot(j["sigma"], t["sigma"])))

# ---------------------------------------------------------------- 2. updates: dF = W dm at every touched position
K1 = {"S2n": {-2: 1.0, 0: -1.0}, "D1n": {-1: 1.0, 0: -2.0, 1: 1.0}, "d2n": {-2: 1.0, 0: -2.0, 2: 1.0}}


def kern(name, Z, N):
    if name in K1:
        return {(0, d): w for d, w in K1[name].items()}
    return {"D3": F.k_D3, "R": F.k_R, "Roes": F.k_Roes, "K": F.k_K, "Abar": F.k_Abar, "G": F.k_G, "CD": F.k_CD, "C": F.k_C}[name](Z, N, "n")


FILT = ["S2n", "D1n", "D3", "d2n", "R", "Roes", "K", "Abar", "G", "CD", "C"]
const = lambda name: 2 * D.ME_NEUTRON if name == "S2n" else 0.0
changes = []
for src in ("GSI2026", "JYFL2026"):
    upd = dict(T26)
    newk = {}
    for c in src_rows[src]:
        upd[(c["Z"], c["N"])] = D.Entry(c["me"], c["sigma"], False)
        newk[(c["Z"], c["N"])] = c
    zs = sorted({k[0] for k in newk}); ns = sorted({k[1] for k in newk})
    recs = []
    for name in FILT:
        for Z in range(min(zs) - 1, max(zs) + 2):
            for N in range(min(ns) - 3, max(ns) + 4):
                kk = kern(name, Z, N)
                keys = [(Z + dz, N + dn) for (dz, dn) in kk]
                if not any(k in newk for k in keys) or any(k not in T26 for k in keys):
                    continue
                v0 = F.evaluate(T26, Z, N, kk); v1 = F.evaluate(upd, Z, N, kk)
                dF = v1[0] - v0[0]
                sd = float(np.sqrt(sum((kk[(k[0] - Z, k[1] - N)]) ** 2 * (upd[k].sigma ** 2 + T26[k].sigma ** 2) for k in keys if k in newk)))
                rec = dict(src=src, filt=name, Z=Z, N=N, el=EL.get(Z, str(Z)), ame=v0[0] + const(name), sig_ame=v0[1], new=v1[0] + const(name),
                           sig_new=v1[1], dF=dF, sig_dF=sd, z=dF / sd if sd > 0 else 0.0, experimental=bool(v1[2]),
                           models={m: (F.evaluate(TAB[m], Z, N, kk) or [None])[0] for m in TAB})
                for m in TAB:
                    if rec["models"][m] is not None:
                        rec["models"][m] += const(name)
                recs.append(rec)
    OUT["updates"][src] = recs
    changes += recs

# ---------------------------------------------------------------- 3. which N = 126 indicators are experimental
for Z in (78, 79, 80):
    d = {}
    for name in ("S2n", "D1n", "D3", "d2n", "R", "Roes", "K"):
        kk = kern(name, Z, 126)
        keys = [(Z + dz, 126 + dn) for (dz, dn) in kk]
        ext = sorted({f"{k[0] + k[1]}{EL[k[0]]}" for k in keys if k in T26 and T26[k].extrapolated})
        d[name] = dict(experimental=not ext, requires=ext)
    OUT["n126"][EL[Z]] = d
# 204Au cancels in R_n(126) of Au
OUT["au204_in_Rn126"] = (79, 125) in {(79 + dz, 126 + dn) for (dz, dn) in kern("R", 79, 126)}

# ---------------------------------------------------------------- 4. Ba chain N = 88..96, AME2020, AME2026, updated, models
upd = dict(T26)
for c in src_rows["JYFL2026"]:
    upd[(c["Z"], c["N"])] = D.Entry(c["me"], c["sigma"], False)
for name in ("D3", "Roes", "K", "Abar"):
    ser = []
    for N in range(86, 97):
        kk = kern(name, 56, N)
        r = {"N": N}
        for lab, tb in (("AME2020", T20), ("AME2026", T26), ("AME2026+JYFL", upd)):
            v = F.evaluate(tb, 56, N, kk)
            r[lab] = None if v is None else [v[0], v[1], bool(v[2])]
        for m in TAB:
            v = F.evaluate(TAB[m], 56, N, kk)
            r[m] = None if v is None else v[0]
        ser.append(r)
    OUT["ba"][name] = ser
# K and Abar at N = 93 (label N+1/2) use masses N-3..N+2 = 90..95: all six from the JYFLTRAP campaign
OUT["ba_K93_inputs"] = sorted(56 + 0 + n for n in range(90, 96))

json.dump(OUT, open(J("v7_recent.json"), "w"), indent=1, default=float)
with open(J("v7_recent_changes.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["src", "filter", "Z", "N", "el", "AME2026", "sigma", "updated", "sigma_upd", "dF", "sigma_dF", "z", "experimental"] + list(TAB))
    for r in changes:
        w.writerow([r["src"], r["filt"], r["Z"], r["N"], r["el"]] + [f"{r[k]:.2f}" for k in ("ame", "sig_ame", "new", "sig_new", "dF", "sig_dF", "z")]
                   + [r["experimental"]] + ["" if r["models"][m] is None else f"{r['models'][m]:.1f}" for m in TAB])
for c in OUT["compare"]:
    print(f"{c['source']:9s} {c['A']}{c['el']:2s} d26 {c['d26']:7.1f} z {c['z26']:5.1f}")
print("status", OUT["status"], "151Ba JYFL-TITAN", OUT["ba151_jyfl_minus_titan"])
for src in OUT["updates"]:
    big = sorted(OUT["updates"][src], key=lambda r: -abs(r["z"]))[:8]
    print(src, [(r["filt"], r["el"], r["N"], round(r["dF"], 1), round(r["z"], 1), r["experimental"]) for r in big])
print("N=126", {el: {k: v["requires"] for k, v in d.items()} for el, d in OUT["n126"].items()})
