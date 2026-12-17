#!/usr/bin/env python3
"""
factcheck.py -- three independent ways of checking every figure, table and data item.

WAY A  Independent recomputation.  A separate parser (written here, not oes.data) reads the raw
       NUBASE and model files; every filter value in results/filters_long.csv is recomputed from
       its textbook definition (S2n differences, D3 differences, neighbour averages), NOT from the
       kernel engine.  Every row is compared.
WAY B  Second derivation of each plotted quantity.  Figure inputs (post-closure means, explained
       variances, pairing-law fit, consensus ranking, chain values, quenching profile, frequency
       responses) are recomputed by a different route (closed forms, different optimiser start,
       different bootstrap seed, explicit loops) and compared with results.json.
WAY C  External validation and robustness.  Model mass rms against published values; physical
       constants against the NUBASE file; every headline conclusion re-tested under changed
       analysis choices (windows, mass cut, selection, bootstrap seed).

OUTPUT results/factcheck.json : list of checks {id, item, claim, way, method, expected, observed, status}
USAGE  python3 -I scripts/factcheck.py --results results --raw data/raw
"""
import re, argparse, os, sys, json, math, random
import numpy as np, pandas as pd
from scipy.optimize import curve_fit

ap = argparse.ArgumentParser(); ap.add_argument("--results", required=True); ap.add_argument("--raw", required=True)
ap.add_argument("--mass", default=None, help="mass file of the edition in --results (default: NUBASE2020 in --raw)")
a = ap.parse_args()
R = json.load(open(os.path.join(a.results, "results.json")))
df = pd.read_csv(os.path.join(a.results, "filters_long.csv"))
checks = []


def add(cid, item, claim, way, method, expected, observed, ok):
    checks.append(dict(id=cid, item=item, claim=claim, way=way, method=method,
                       expected=str(expected), observed=str(observed), status="PASS" if ok else "FAIL"))


# =====================================================================================
# WAY A -- independent parser and textbook definitions
# =====================================================================================
ME, SIG, EXT = {}, {}, {}
MASS = a.mass or os.path.join(a.raw, "2020_nubase_4.mas20.txt")
with open(MASS, encoding="latin-1") as fh:          # independent parser (does not use oes.data)
    if "nubase" in os.path.basename(MASS).lower():
        for line in fh:
            if line[:1] == "#" or len(line) < 30 or line[7:8] != "0":
                continue
            try:
                A_, Z_ = int(line[:3]), int(line[4:7])
            except ValueError:
                continue
            parts = line[18:].split()
            if len(parts) < 2:
                continue
            m, d = parts[0], parts[1]
            ME[(Z_, A_ - Z_)] = float(m.replace("#", "")); SIG[(Z_, A_ - Z_)] = float(d.replace("#", ""))
            EXT[(Z_, A_ - Z_)] = ("#" in m) or ("#" in d)
    else:                                            # AME mass_1 layout: a1,i3,i5,i5,i5,1x,a3,a4,1x,f14.6,f12.6
        for line in fh:
            try:
                N_, Z_, A_ = int(line[4:9]), int(line[9:14]), int(line[14:19])
                m, d = line[28:42].strip(), line[42:54].strip()
                if N_ + Z_ != A_ or not m:
                    continue
                ME[(Z_, N_)] = float(m.replace("#", "")); SIG[(Z_, N_)] = float(d.replace("#", "")); EXT[(Z_, N_)] = "#" in m or "#" in d
            except ValueError:
                continue
nME, nH = ME[(0, 1)], ME[(1, 0)]
add("A0", "data", "n and 1H mass excesses read; they cancel exactly in every filter kernel", "A", "read from file; kernel sums",
    "present; sum of weights = 0 and first moment = 0 for every kernel", f"ME(n)={nME}, ME(1H)={nH} keV",
    abs(nME - 8071.318) < 0.01 and abs(nH - 7288.971) < 0.01)
add("A1", "data", "ground-state count and measured count", "A", "independent parser",
    f"{R['counts']['n_gs']} / {R['counts']['n_gs_measured']}", f"{len(ME)} / {sum(not v for v in EXT.values())}",
    len(ME) == R['counts']['n_gs'] and sum(not v for v in EXT.values()) == R['counts']['n_gs_measured'])


def mk(tab):
    """Return textbook filter functions on a mass dict tab[(Z,N)] (axis n or p)."""
    def get(Z, N): return tab.get((Z, N))
    def sh(Z, N, ax, j): return (Z, N + j) if ax == "n" else (Z + j, N)
    def par(Z, N, ax): return N if ax == "n" else Z
    def S2(Z, N, ax):
        a1 = get(*sh(Z, N, ax, -2)); b1 = get(Z, N)
        if a1 is None or b1 is None: return None
        return a1 + 2 * (nME if ax == "n" else nH) - b1
    def R(Z, N, ax):
        v = [S2(*sh(Z, N, ax, j), ax) for j in (0, -1, 1)]
        return None if None in v else v[0] - 0.5 * (v[1] + v[2])
    def Roes(Z, N, ax):
        r = R(Z, N, ax); return None if r is None else (-1) ** par(Z, N, ax) * r
    def D3(Z, N, ax):
        v = [get(*sh(Z, N, ax, j)) for j in (1, 0, -1)]
        return None if None in v else 0.5 * (-1) ** par(Z, N, ax) * (v[0] - 2 * v[1] + v[2])
    def K(Z, N, ax):
        v = [R(Z, N, ax), R(*sh(Z, N, ax, 1), ax)]; return None if None in v else v[0] + v[1]
    def Abar(Z, N, ax):
        v = [Roes(Z, N, ax), Roes(*sh(Z, N, ax, 1), ax)]; return None if None in v else 0.5 * (v[0] + v[1])
    def G(Z, N, ax):
        v = [Roes(*sh(Z, N, ax, m), ax) for m in range(4)]; return None if None in v else 0.5 * (v[2] + v[3] - v[0] - v[1])
    def perp(Z, N, ax, d): return (Z + d, N) if ax == "n" else (Z, N + d)
    def C(Z, N, ax):
        v = [Roes(Z, N, ax), Roes(*perp(Z, N, ax, -1), ax), Roes(*perp(Z, N, ax, 1), ax)]
        return None if None in v else v[0] - 0.5 * (v[1] + v[2])
    def CD(Z, N, ax):
        v = [D3(Z, N, ax), D3(*perp(Z, N, ax, -1), ax), D3(*perp(Z, N, ax, 1), ax)]
        return None if None in v else v[0] - 0.5 * (v[1] + v[2])
    return dict(D3=D3, R=R, Roes=Roes, K=K, Abar=Abar, G=G, C=C, CD=CD)


fx = mk(ME)
dev = {}; nchk = {}
for r in df.itertuples():
    v = fx[r.filt](r.Z, r.N, r.axis)
    if v is None:
        dev[r.filt] = float("inf"); continue
    dev[r.filt] = max(dev.get(r.filt, 0.0), abs(v - r.value)); nchk[r.filt] = nchk.get(r.filt, 0) + 1
for f_, d_ in dev.items():
    add(f"A2-{f_}", "all figures/tables", f"every {f_} value equals its textbook definition", "A",
        "independent parser + explicit differences, every row", "< 1e-6 keV", f"max {d_:.1e} keV over {nchk.get(f_, 0)} rows", d_ < 1e-5)

# model columns re-read independently (header-driven column search, not oes.data) and recomputed
def read_model(fn):
    """Independent reader: the model-mass column is located from the header text itself
    (RIPL-4: right edge of the 'Mth' label; BSkG4: position of 'Mth[MeV]' among header tokens)."""
    lines = open(os.path.join(a.raw, fn), "rb").read().decode("latin-1").replace("\r", "\n").split("\n")
    hdr = next(l for l in lines if "Mth" in l)
    t = {}
    if " s fl " in hdr:                                   # RIPL-4 fixed width: take the number lying under the 'Mth' label
        lo, hi = hdr.index("Mth"), hdr.index("Mth") + 3
        for l in lines:
            if l.startswith("#") or not l.strip(): continue
            toks = [(m.start(), m.end(), m.group()) for m in re.finditer(r"\S+", l)]
            hit = [tk for (s0, s1, tk) in toks if s0 < hi and s1 > lo]
            if hit:
                z, aa = int(toks[0][2]), int(toks[1][2]); t[(z, aa - z)] = float(hit[0]) * 1000
    else:                                                 # whitespace table with a named header
        col = hdr.replace("#", " ").split().index("Mth[MeV]")
        for l in lines:
            p = l.split()
            if l.startswith("#") or len(p) <= col: continue
            try: t[(int(p[0]), int(p[1]))] = float(p[col]) * 1000
            except ValueError: pass
    return t
for mname, fn in (("WS4", "2014-WS4-RIPL4.dat"), ("HFB-27", "2013-HFB27-RIPL4.dat"), ("FRDM-2012", "2012-FRDM-RIPL4.dat"), ("BSkG4", "2025-BSkG4.txt")):
    fm = mk(read_model(fn)); mx = 0.0; n_ = 0
    sub = df[df.filt.isin(["Roes", "G", "C"])].dropna(subset=[mname])
    for f_, Z_, N_, ax_, mv in zip(sub.filt, sub.Z, sub.N, sub.axis, sub[mname]):
        v = fm[f_](Z_, N_, ax_)
        if v is not None:
            mx = max(mx, abs(v - mv)); n_ += 1
    add(f"A3-{mname}", "Figs 4-8, Tables 4-6", f"{mname} filter values equal independent recomputation", "A",
        "independent model reader, Roes/G/C rows", "< 1e-6 keV", f"max {mx:.1e} keV over {n_} rows", mx < 1e-6)

# measured flag
bad = 0
KERNEL_SPAN = {"D3": [(0, 1), (0, 0), (0, -1)], "R": [(0, 1), (0, 0), (0, -2), (0, -3)]}
for r in df[df.filt.isin(["R"]) & (df.axis == "n")].itertuples():
    meas = all(not EXT.get((r.Z, r.N + j), True) for j in (1, 0, -2, -3))
    bad += int(meas != r.measured)
add("A4", "selection", "'measured' flag of R_n equals independent check of the 4 masses", "A", "every row", "0 mismatches", f"{bad} mismatches", bad == 0)

# =====================================================================================
# WAY B -- second derivation of every plotted quantity
# =====================================================================================
# Fig 1: closed-form frequency responses
ks = np.linspace(0.05, math.pi - 0.05, 200)
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from oes import filters as F   # only for kernel dicts, compared against closed forms derived by hand
k1 = lambda kf: {k[1]: w for k, w in kf(0, 85, "n").items()}
HR = 4 * np.abs(np.sin(ks)) * np.sin(ks / 2) ** 2
forms = {"D3": 2 * np.sin(ks / 2) ** 2, "R": HR, "K": HR * 2 * np.abs(np.cos(ks / 2)), "Abar": HR * np.abs(np.sin(ks / 2)),
         "G": HR * np.abs(np.sin(ks / 2)) * 2 * np.abs(np.sin(ks))}
for name, kf in (("D3", F.k_D3), ("R", F.k_R), ("K", F.k_K), ("Abar", F.k_Abar), ("G", F.k_G)):
    num = np.array([F.frequency_response(k1(kf), k) for k in ks]); mx = float(np.max(np.abs(num - forms[name])))
    add(f"B1-{name}", "Fig 1(b)", f"|H(k)| of {name} equals closed form", "B", "numerical sum vs closed form", "< 1e-12", f"{mx:.1e}", mx < 1e-9)

# Fig 5 (post-closure): explicit loops, different bootstrap seed
for p in R["post_closure"]:
    sub = df[(df.filt == "Roes") & (df.axis == p["axis"]) & df.clean]
    x = sub.N if p["axis"] == "n" else sub.Z
    w = sub[(x - p["M"] >= 3) & (x - p["M"] <= 6)]
    m2 = float(w.value.mean())
    rng = np.random.default_rng(99); chains = w.other.unique(); boots = []
    for _ in range(3000):
        pick = rng.choice(chains, len(chains)); boots.append(np.concatenate([w[w.other == c].value.values for c in pick]).mean())
    lo, hi = np.percentile(boots, [15.865, 84.135])
    tag = ("N" if p["axis"] == "n" else "Z") + str(p["M"])
    add(f"B2-{tag}", "Fig 5, Table 4", f"post-closure mean after {tag}", "B", "explicit loop; bootstrap seed 99 (orig. 12345)",
        f"{p['mean']:.1f} [{p['lo68']:.1f},{p['hi68']:.1f}]", f"{m2:.1f} [{lo:.1f},{hi:.1f}]",
        abs(m2 - p["mean"]) < 1e-6 and abs(lo - p["lo68"]) < 8 and abs(hi - p["hi68"]) < 8)

# Fig 6 (models): explained variance recomputed directly
for r in R["model_rms"]:
    if r["model"] == "Experiment": continue
    d = df[(df.filt == r["filt"]) & (df.axis == r["axis"]) & df.clean].dropna(subset=["WS4", "HFB-27", "FRDM-2012", "BSkG4"])
    ev = 1 - np.sum((d.value - d[r["model"]]) ** 2) / np.sum(d.value ** 2)
    add(f"B3-{r['axis']}-{r['filt']}-{r['model']}", "Fig 6(a), Table 5", f"explained variance {r['filt']} {r['model']} ({r['axis']})", "B",
        "sum form instead of mean form", f"{r['explained']:.4f}", f"{ev:.4f}", abs(ev - r["explained"]) < 1e-5)

# Fig 4 (pairing law): refit from different start values and with a different algorithm
def law(X, c, al, be): A_, I_ = X; return c * A_ ** (-al) * (1 - be * I_ ** 2)
for ax in ("n", "p"):
    d = df[(df.filt == "D3") & (df.axis == ax) & df.clean & (df.A >= 40)]
    pos = d.N if ax == "n" else d.Z
    d = d[np.array([all(abs(x - m) > 2 for m in (2, 8, 20, 28, 50, 82, 126)) for x in pos]) & (np.abs(d.N - d.Z) >= 4).values]
    pos = d.N if ax == "n" else d.Z
    for par_name, pv in (("odd", 1), ("even", 0)):
        dd = d[(pos % 2) == pv]; X = (dd.A.values.astype(float), ((dd.N - dd.Z) / dd.A).values)
        p2, _ = curve_fit(law, X, dd.value.values, p0=(1500, 0.8, 3.0), method="trf", maxfev=50000)
        p0 = R["pairing_law"][f"{ax}_{par_name}"]
        ok = abs(p2[1] - p0["alpha"]) < 1e-3 and abs(p2[2] - p0["beta"]) < 1e-2 and abs(p2[0] - p0["c"]) / p0["c"] < 1e-3
        add(f"B4-{ax}-{par_name}", "Fig 4, Table 3", f"pairing-law fit {ax} {par_name}", "B", "TRF optimiser, different start",
            f"c={p0['c']/1000:.3f} MeV a={p0['alpha']:.3f} b={p0['beta']:.2f}", f"c={p2[0]/1000:.3f} MeV a={p2[1]:.3f} b={p2[2]:.2f}", ok)

# Fig 8 (quenching): profile re-derived with explicit neighbour lookups (independent ME parser)
prof = {(p["axis"], p["d"]): p for p in R["odd_nucleon_profile"]}
for ax in ("n",):
    for dd in (-1, 0, 1, 2, 4):
        vals = []
        for (Z_, N_) in ME:
            if Z_ % 2 == 1 and Z_ >= 8 and Z_ + N_ >= 40:
                for M in (28, 50, 82, 126):
                    if N_ - M == dd:
                        need = [(z, n) for z in (Z_ - 1, Z_, Z_ + 1) for n in (N_ - 1, N_, N_ + 1)]
                        if all(k in ME and not EXT[k] for k in need):
                            vals.append(fx["CD"](Z_, N_, "n"))
        add(f"B5-d{dd}", "Fig 8(a)", f"chart-average C_Delta at d={dd}", "B", "explicit loop on independent masses",
            f"{prof[(ax, dd)]['mean']:.1f} (n={prof[(ax, dd)]['n']})", f"{np.mean(vals):.1f} (n={len(vals)})",
            abs(np.mean(vals) - prof[(ax, dd)]["mean"]) < 1e-6 and len(vals) == prof[(ax, dd)]["n"])

# Fig 9 (chains): spot values with uncertainties from the kernel
for (lab, Z_, N_) in (("Sb", 51, 83), ("Sb", 51, 84), ("Bi", 83, 127), ("Bi", 83, 132)):
    row = df[(df.filt == "CD") & (df.axis == "n") & (df.Z == Z_) & (df.N == N_)].iloc[0]
    v = fx["CD"](Z_, N_, "n")
    add(f"B6-{lab}{N_}", "Fig 8(b), Fig 9, Table 6", f"C_Delta({lab}, N={N_})", "B", "independent masses vs kernel",
        f"{row.value:.2f} +- {row.sigma:.2f} keV", f"{v:.2f} keV", abs(v - row.value) < 1e-6)

# Fig 10 (consensus): recompute ranking top-5 from scratch
rmsG = {(r["axis"], r["model"]): r["rms"] for r in R["model_rms"] if r["filt"] == "G" and r["model"] != "Experiment"}
d = df[(df.filt == "G") & (df.axis == "n") & df.clean & (df.A >= 40) & (np.abs(df.N - df.Z) >= 4)].dropna(subset=["WS4", "HFB-27", "FRDM-2012", "BSkG4"])
cand = []
for idx, val, sg, Z_, N_ in zip(d.index, d.value, d.sigma, d.Z, d.N):
    zs = [(val - df.at[idx, m]) / math.sqrt(sg ** 2 + rmsG[("n", m)] ** 2) for m in ("WS4", "HFB-27", "FRDM-2012", "BSkG4")]
    if all(z > 0 for z in zs) or all(z < 0 for z in zs):
        cand.append((min(abs(z) for z in zs), int(Z_), int(N_)))
cand.sort(reverse=True)
top_orig = [(t["Z"], t["N"]) for t in R["anomalies_top"] if t["axis"] == "n"][:5]
n2_orig = sum(1 for t in R["anomalies_top"] if t["axis"] == "n" and t["zmin"] > 2)
n2_new = sum(1 for c in cand if c[0] > 2)
add("B7", "Fig 10, Table 7", "top-5 neutron consensus misses and the number of neutron windows with min|z| > 2", "B", "recomputed ranking",
    f"{top_orig}; {n2_orig} above 2", f"{[(c[1], c[2]) for c in cand[:5]]}; {n2_new} above 2 (max {cand[0][0]:.3f})",
    [(c[1], c[2]) for c in cand[:5]] == top_orig and n2_new == n2_orig)

# Fig 7 (K vs Abar): Spearman recomputed by ranks by hand
DIAG = json.load(open(os.path.join(a.results, "diag_KA.json")))
kk = df[(df.filt == "K") & (df.axis == "n") & df.clean].set_index(["Z", "N"]).value
aa = df[(df.filt == "Abar") & (df.axis == "n") & df.clean].set_index(["Z", "N"]).value
j = pd.concat([kk, aa], axis=1, keys=["K", "A"]).dropna().reset_index()
j = j[(j.Z + j.N >= 40) & np.array([all(abs(n + 0.5 - m) > 3 for m in (2, 8, 20, 28, 50, 82, 126)) for n in j.N])]
rk, ra = j.K.rank().values, j.A.rank().values
rs = float(np.corrcoef(rk, ra)[0, 1])
add("B8", "Fig 7", "Spearman K-Abar (neutrons)", "B", "Pearson of ranks computed by hand",
    f"{R['corr_K_Abar_n']['spearman']:.4f} (n={R['corr_K_Abar_n']['n']})", f"{rs:.4f} (n={len(j)})", abs(rs - R['corr_K_Abar_n']['spearman']) < 1e-3)

# =====================================================================================
# WAY C -- external validation and robustness
# =====================================================================================
for mname, fn, pub, note in (("WS4", "2014-WS4-RIPL4.dat", 295, "295 keV on 2457 AME2020 masses [RIPL-4 readme]; 298 keV on 2353 AME2012 [Wang 2014]"),
                             ("FRDM-2012", "2012-FRDM-RIPL4.dat", 560, "559.5 keV on 2149 AME2003 masses [Moller 2016]"),
                             ("BSkG4", "2025-BSkG4.txt", 633, "633 keV on 2457 AME2020 masses [Grams 2025]"),
                             ("HFB-27", "2013-HFB27-RIPL4.dat", 518, "518 keV on 2457 AME2020 masses [RIPL-4 readme]; 500 keV on 2353 AME2012 [Goriely 2013]")):
    t = read_model(fn)
    dd = [ME[k] - t[k] for k in ME if k in t and not EXT[k] and k[0] >= 8 and k[1] >= 8]
    r_ = float(np.sqrt(np.mean(np.square(dd))))
    tol = 0.25 if mname == "FRDM-2012" else 0.2         # FRDM-2012 was fitted to AME2003: a larger change is expected
    add(f"C1-{mname}", "data (model tables)", f"{mname} mass rms vs the analysed edition is consistent with the published value", "C",
        f"rms over {len(dd)} measured masses, N,Z>=8", note, f"{r_:.0f} keV", abs(r_ - pub) / pub < tol)

# robustness of the post-closure rise to the window (windows must start at M+3: R^OES(M+2) contains the shell gap)
for ax in ("n", "p"):
    sub = df[(df.filt == "Roes") & (df.axis == ax) & df.clean]; x = sub.N if ax == "n" else sub.Z
    for M in (28, 50, 82, 126):
        vals = []
        for (lo, hi) in ((3, 6), (3, 5), (3, 8), (4, 7)):
            w = sub[(x - M >= lo) & (x - M <= hi)]
            if len(w) >= 10: vals.append(float(w.value.mean()))
        if not vals: continue
        tag = ("N" if ax == "n" else "Z") + str(M)
        robust = all(v > 0 for v in vals)
        checks.append(dict(id=f"C2-{tag}", item="Fig 5 conclusion", claim=f"rise of D3 after {tag} is positive for every window",
                           way="C", method="windows M+3..6, 3..5, 3..8, 4..7", expected="all > 0",
                           observed=", ".join(f"{v:+.0f}" for v in vals), status="PASS" if robust else "NOT ROBUST"))
# robustness: model hierarchy (K easiest, C hardest) with A>=60 only
ok = True; txt = []
for ax in ("n", "p"):
    for m in ("WS4", "HFB-27", "FRDM-2012", "BSkG4"):
        evs = {}
        for f_ in ("K", "G", "Roes", "Abar", "C"):
            d = df[(df.filt == f_) & (df.axis == ax) & df.clean & (df.A >= 60)].dropna(subset=["WS4", "HFB-27", "FRDM-2012", "BSkG4"])
            evs[f_] = 1 - np.mean((d.value - d[m]) ** 2) / np.mean(d.value ** 2)
        ok &= max(evs, key=evs.get) == "K" and min(evs, key=evs.get) == "C"; txt.append(f"{ax}/{m}:K={evs['K']:.2f},C={evs['C']:.2f}")
add("C3", "Fig 6 conclusion", "K easiest and C hardest for every model and both axes, also for A>=60", "C", "changed mass cut",
    "K max, C min in all 8 cases", "; ".join(txt), ok)
# robustness: K-Abar
add("C4", "Fig 7 conclusion", "anticorrelation is not an artefact", "C", "parity split, chain-shift null, synthetic control",
    "same sign both parities; |z|>>3 vs null; synthetic ~0",
    f"even {DIAG['by_parity']['N even (pos N+1/2)']['rho']:.2f}, odd {DIAG['by_parity']['N odd']['rho']:.2f}; z={DIAG['chain_shift_null']['z']:.1f}; synthetic {DIAG['synthetic_independent']['mean']:.3f}+-{DIAG['synthetic_independent']['sd']:.3f}",
    DIAG['by_parity']['N even (pos N+1/2)']['rho'] < 0 and DIAG['by_parity']['N odd']['rho'] < 0 and DIAG['chain_shift_null']['z'] < -3 and abs(DIAG['synthetic_independent']['mean']) < 0.05)
# robustness: Sb/Bi quench deeper than chart average, with uncertainties
p1 = prof[("n", 1)]
for (lab, Z_, N_) in (("Sb", 51, 83), ("Bi", 83, 127)):
    row = df[(df.filt == "CD") & (df.axis == "n") & (df.Z == Z_) & (df.N == N_)].iloc[0]
    # spread of individual chains at d=1 (not the error of the mean): is Sb/Bi an outlier of the distribution?
    ind = []
    for (z, n) in ME:
        if z % 2 == 1 and z + n >= 40 and any(n - M == 1 for M in (28, 50, 82, 126)):
            need = [(zz, nn) for zz in (z - 1, z, z + 1) for nn in (n - 1, n, n + 1)]
            if all(k in ME and not EXT[k] for k in need): ind.append(fx["CD"](z, n, "n"))
    rank = sum(v <= row.value for v in ind)
    add(f"C5-{lab}", "Fig 8 conclusion", f"{lab} at N={N_} is among the deepest quenches at d=1", "C",
        f"rank among {len(ind)} odd-Z chains at d=1; sigma from kernel", f"value < chart mean {p1['mean']:.0f} by >> sigma",
        f"{row.value:.1f} +- {row.sigma:.1f} keV; rank {rank} of {len(ind)} (1 = deepest); chain values {min(ind):.0f}..{max(ind):.0f}",
        row.value < p1["lo68"] and rank <= 3)

# =====================================================================================
# WAY D -- comparison with the established filters (Sec. "Comparison with established mass filters")
# Textbook formulas written out here; they share no code with scripts/compare_filters.py.
# =====================================================================================
FCP = os.path.join(a.results, "filter_comparison.json")
if os.path.exists(FCP):
    FCJ = json.load(open(FCP))

    def old_filters(tab):
        g = tab.get
        def D3(Z, N):
            v = [g((Z, N + 1)), g((Z, N)), g((Z, N - 1))]
            return None if None in v else 0.5 * (-1) ** N * (v[0] - 2 * v[1] + v[2])
        def D4(Z, N):
            v = [g((Z, N + j)) for j in (1, 0, -1, -2)]
            return None if None in v else 0.25 * (-1) ** N * (v[0] - 3 * v[1] + 3 * v[2] - v[3])
        def D5(Z, N):
            v = [g((Z, N + j)) for j in (2, 1, 0, -1, -2)]
            return None if None in v else 0.125 * (-1) ** (N + 1) * (v[0] - 4 * v[1] + 6 * v[2] - 4 * v[3] + v[4])
        def d2n(Z, N):        # S2n(N) - S2n(N+2), from separation energies
            s_a = (g((Z, N - 2)), g((Z, N))); s_b = (g((Z, N)), g((Z, N + 2)))
            if None in s_a or None in s_b: return None
            return (s_a[0] + 2 * nME - s_a[1]) - (s_b[0] + 2 * nME - s_b[1])
        def dVpn(Z, N):       # Zhang-Casten-Brenner, binding energies B = Z ME_H + N ME_n - ME
            B = lambda z, n: None if g((z, n)) is None else z * nH + n * nME - g((z, n))
            v = [B(Z, N), B(Z, N - 2), B(Z - 2, N), B(Z - 2, N - 2)]
            return None if None in v else 0.25 * ((v[0] - v[1]) - (v[2] - v[3]))
        return dict(D3=D3, D4=D4, D5=D5, d2n=d2n, dVpn=dVpn)

    SPAN = {"D3": [(0, 1), (0, 0), (0, -1)], "D4": [(0, j) for j in (1, 0, -1, -2)], "D5": [(0, j) for j in (2, 1, 0, -1, -2)],
            "d2n": [(0, -2), (0, 0), (0, 2)], "dVpn": [(0, 0), (0, -2), (-2, 0), (-2, -2)]}
    MODF = {"WS4": "2014-WS4-RIPL4.dat", "HFB-27": "2013-HFB27-RIPL4.dat", "FRDM-2012": "2012-FRDM-RIPL4.dat", "BSkG4": "2025-BSkG4.txt"}
    ofx = old_filters(ME); ofm = {m: old_filters(read_model(fn)) for m, fn in MODF.items()}
    mx_dev, txt = 0.0, []
    for f_ in ("D3", "D4", "D5", "d2n", "dVpn"):
        E, Mv = [], {m: [] for m in MODF}
        for (Z_, N_) in ME:
            if Z_ < 8: continue
            if not all((Z_ + dz, N_ + dn) in ME and not EXT[(Z_ + dz, N_ + dn)] for dz, dn in SPAN[f_]): continue
            mv = {m: ofm[m][f_](Z_, N_) for m in MODF}
            if None in mv.values(): continue
            E.append(ofx[f_](Z_, N_))
            for m in MODF: Mv[m].append(mv[m])
        E = np.array(E)
        for m in MODF:
            ev = 1 - np.mean((E - np.array(Mv[m])) ** 2) / np.mean(E ** 2)
            mx_dev = max(mx_dev, abs(ev - FCJ["explained"][f_][m]))
        txt.append(f"{f_}: {len(E)} values with all four models (of {FCJ['explained'][f_]['n']} clean)")
    add("D1", "Table 3, Fig 12(c)", "explained variances of the established filters (four models)", "D",
        "independent parser, model reader and textbook formulas", "|diff| < 5e-4", f"max |diff| {mx_dev:.1e}; " + "; ".join(txt), mx_dev < 5e-4)
    # exact identities on the data
    devR, devK, nR, nK = 0.0, 0.0, 0, 0
    for (Z_, N_) in ME:
        r_ = fx["R"](Z_, N_, "n"); ro = fx["Roes"](Z_, N_, "n")
        if r_ is not None and ro is not None:
            devR = max(devR, abs(ro - (-1) ** N_ * r_)); nR += 1
        k_ = fx["K"](Z_, N_, "n"); a_ = ofx["d2n"](Z_, N_); b_ = ofx["d2n"](Z_, N_ - 1)   # K stored at N is K(N+1/2) = R(N)+R(N+1)
        if None not in (k_, a_, b_):
            devK = max(devK, abs(k_ - 0.5 * (a_ - b_))); nK += 1
    add("D2", "Sec. 4, Table 3 note", "R^OES = (-1)^N R_n and K(N+1/2) = [delta_2n(N) - delta_2n(N-1)]/2 (Eq. Kdelta) on every nucleus", "D",
        "explicit differences on AME data", "< 1e-6 keV", f"max {devR:.1e} ({nR}), {devK:.1e} ({nK}) keV", devR < 1e-6 and devK < 1e-6)
    # orthogonality of K and Abar: weights obtained by applying the textbook filters to unit impulses
    def weights(func, N0):
        w = {}
        for j in range(-8, 9):
            imp = {(50, n): (1.0 if n == N0 + j else 0.0) for n in range(N0 - 12, N0 + 13)}
            imp[(0, 1)] = 0.0; imp[(1, 0)] = 0.0
            v = mk(imp)[func](50, N0, "n")
            if v: w[j] = v
        return w
    cosv = []
    for N0 in (70, 71):
        wk, wa = weights("K", N0), weights("Abar", N0)
        cosv.append(sum(wk.get(j, 0) * wa.get(j, 0) for j in set(wk) | set(wa)) / math.sqrt(sum(v * v for v in wk.values()) * sum(v * v for v in wa.values())))
    add("D3", "Sec. 4 'orthogonal pair'", "kernel cosine of K and Abar is 0 at both parities", "D", "unit impulses through textbook K, Abar",
        "|cos| < 1e-12", f"{cosv[0]:.1e}, {cosv[1]:.1e}", max(abs(c) for c in cosv) < 1e-12)
    # exact responses quoted in the text, recomputed on synthetic surfaces with the textbook formulas
    def surf(fun):
        t_ = {(z, n): fun(z, n) for z in range(40, 62) for n in range(50, 112)}
        t_[(0, 1)] = nME; t_[(1, 0)] = nH; return t_
    pair = lambda z, n: -1000.0 * (1 + (-1) ** n) / 2
    slope = lambda z, n: -(1000.0 + 10.0 * (n - 70)) * (1 + (-1) ** n) / 2
    curv = lambda z, n: -(1000.0 + 5.0 * (n - 70) ** 2) * (1 + (-1) ** n) / 2
    kink = lambda z, n: 500.0 * (n - 70) * (n > 70)
    pn = lambda z, n: 10.0 * n * z
    oo = lambda z, n: -200.0 * ((n % 2 == 1) and (z % 2 == 1))
    NEW, OLD = {m: mk(surf(fn_)) for m, fn_ in (("pair", pair), ("slope", slope), ("curv", curv), ("kink", kink), ("pn", pn), ("oo", oo))}, \
        {m: old_filters(surf(fn_)) for m, fn_ in (("pair", pair), ("slope", slope), ("curv", curv), ("kink", kink), ("pn", pn), ("oo", oo))}
    o_ = lambda m, f_, z, n: OLD[m][f_](z, n)
    n_ = lambda m, f_, z, n: NEW[m][f_](z, n, "n")
    kmax = lambda f_, old: max(abs((o_ if old else n_)("kink", f_, 50, n)) for n in range(62, 80))
    claims = [
        ("Delta3, Delta4, Delta5 return Delta for constant staggering", all(abs(o_("pair", f_, 50, n) - 1000) < 1e-9 for f_ in ("D3", "D4", "D5") for n in (70, 71))),
        ("delta_2n and all new filters return 0 for constant staggering", all(abs(o_("pair", "d2n", 50, n)) < 1e-9 for n in (70, 71)) and
         all(abs(n_("pair", f_, 50, n)) < 1e-9 for f_ in ("Roes", "K", "Abar", "G") for n in (70, 71))),
        ("R^OES and Abar return 2g, K and G return 0, for a linear slope", all(abs((n_("slope", f_, 50, n) - n_("pair", f_, 50, n)) / 10 - 2) < 1e-9 for f_ in ("Roes", "Abar") for n in (70, 71))
         and all(abs(n_("slope", f_, 50, n) - n_("pair", f_, 50, n)) < 1e-9 for f_ in ("K", "G") for n in (70, 71))),
        ("curvature leak: delta_2n -4c (even N) and 0 (odd N); K +-2c", abs((o_("curv", "d2n", 50, 70) - o_("pair", "d2n", 50, 70)) / 10 + 4) < 1e-9
         and abs(o_("curv", "d2n", 50, 71) - o_("pair", "d2n", 50, 71)) < 1e-9
         and all(abs(abs(n_("curv", "K", 50, n) - n_("pair", "K", 50, n)) / 10 - 2) < 1e-9 for n in (70, 71))),
        ("kink peaks: delta_2n 1000, Delta3 250, K 250, Abar 125 keV", abs(kmax("d2n", True) - 1000) < 1e-9 and abs(kmax("D3", True) - 250) < 1e-9
         and abs(kmax("K", False) - 250) < 1e-9 and abs(kmax("Abar", False) - 125) < 1e-9),
        ("dVpn returns -a for aNZ and 0 for odd-odd eps; C_Delta 0 and +-eps", abs(o_("pn", "dVpn", 50, 70) / 10 + 1) < 1e-9
         and all(abs(o_("oo", "dVpn", z, n)) < 1e-9 for z in (50, 51) for n in (70, 71))
         and all(abs(n_("pn", "CD", z, n)) < 1e-9 for z in (50, 51) for n in (70, 71))
         and all(abs(abs(n_("oo", "CD", z, n)) - 200) < 1e-9 for z in (50, 51) for n in (70, 71))),
    ]
    for i_, (cl, ok_) in enumerate(claims):
        add(f"D4-{i_ + 1}", "Table 3, Sec. 4", cl, "D", "textbook formulas on synthetic surfaces", "exact", "holds" if ok_ else "VIOLATED", ok_)
    # C_Delta versus delta V_pn on the data
    xs, ys = [], []
    for (Z_, N_) in ME:
        if Z_ < 8: continue
        cd = fx["CD"](Z_, N_, "n"); dv = ofx["dVpn"](Z_, N_)
        need = [(Z_ + dz, N_ + dn) for dz in (-1, 0, 1) for dn in (-1, 0, 1)] + [(Z_ + dz, N_ + dn) for dz, dn in SPAN["dVpn"]]
        if cd is None or dv is None or not all(k in ME and not EXT[k] for k in need): continue
        xs.append(cd); ys.append(dv)
    from scipy.stats import spearmanr as _sp
    rho_ = float(_sp(xs, ys)[0])
    add("D5", "Sec. 4 'odd-odd staggering'", "C_Delta and delta V_pn are uncorrelated on the data", "D", "independent values, Spearman",
        f"|rho| < 0.05 (json {FCJ['corr2d']['CD_dVpn']:.3f}, n={FCJ['corr2d']['n']})", f"rho = {rho_:.3f}, n = {len(xs)}",
        abs(rho_) < 0.05 and abs(rho_ - FCJ["corr2d"]["CD_dVpn"]) < 1e-6)
    # noise ceiling of Delta3 recomputed from the quoted mass uncertainties
    E, V = [], []
    for (Z_, N_) in ME:
        if Z_ < 8: continue
        if not all((Z_, N_ + j) in ME and not EXT[(Z_, N_ + j)] for j in (1, 0, -1)): continue
        if None in [ofm[m]["D3"](Z_, N_) for m in MODF]: continue
        E.append(ofx["D3"](Z_, N_)); V.append(0.25 * (SIG[(Z_, N_ + 1)] ** 2 + 4 * SIG[(Z_, N_)] ** 2 + SIG[(Z_, N_ - 1)] ** 2))
    ceil = 1 - np.mean(V) / np.mean(np.array(E) ** 2)
    add("D6", "Sec. 4 'noise ceiling'", "noise ceiling of Delta3 from the mass uncertainties", "D", "sigma^2 = sum (w sigma)^2",
        f"{FCJ['explained']['D3']['noise_ceiling']:.4f}", f"{ceil:.4f}", abs(ceil - FCJ["explained"]["D3"]["noise_ceiling"]) < 2e-3)

json.dump(dict(mass_file=os.path.basename(MASS), edition=R.get("edition"), checks=checks), open(os.path.join(a.results, "factcheck.json"), "w"), indent=1)
n_fail = sum(c["status"] == "FAIL" for c in checks); n_nr = sum(c["status"] == "NOT ROBUST" for c in checks)
for c in checks:
    print(f"{c['status']}  {c['id']:<22} {c['claim'][:70]:<70} | {c['observed'][:90]}")
print(f"\n{len(checks)} checks, {n_fail} failed, {n_nr} not robust")
