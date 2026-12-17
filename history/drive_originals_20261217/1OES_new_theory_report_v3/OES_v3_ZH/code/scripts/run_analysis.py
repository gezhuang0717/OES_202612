#!/usr/bin/env python3
"""
run_analysis.py -- compute every filter over the chart and every number quoted in the paper.

USAGE
    python3 -I scripts/run_analysis.py --mass data/raw/2020_nubase_4.mas20.txt \
            --theory-dir data/raw --out results
    (AME2026: --mass nubase_1.mas26  or  --mass mass_1.mas26 ; edition label via --edition)

OUTPUTS (in --out)
    filters_long.csv      one row per (axis, filter, Z, N): value, sigma, measured, model values
    results.json          every derived number (nested, human-readable)
    numbers.tex           \newcommand macros used by the LaTeX paper (single source of truth)
    anomalies_G.csv       consensus-miss ranking of G_OES windows
    post_closure.csv      post-closure means, bootstrap CIs, parity split, models
    model_rms.csv         residual rms / explained variance per model, filter, axis

ANALYSES (section numbers refer to the paper)
    A  identity checks (kernel = S2 definition; Roes = D3(N)-D3(N-2); sum rule; Abar/K/G kernels)
    B  global statistics, rms vs A, power law
    C  post-closure rise with chain-bootstrap CIs and odd/even parity split
    D  model comparison (rms, explained variance with bootstrap CIs, rms vs A)
    E  consensus-miss search over G_OES windows
    F  smooth pairing-law fit to D3 (odd vs even parity) and the gradient it predicts
    G  odd-nucleon contrast C: global statistics and the regions above 132Sn / 208Pb
    H  correlation between shell curvature K and OES gradient Abar off closures
"""
import argparse, os, sys, json, math, csv
import numpy as np
import pandas as pd
from scipy.optimize import curve_fit

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from oes import data as D, filters as F, stats as S   # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--mass", required=True)
ap.add_argument("--theory-dir", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--edition", default="AME2020")
ap.add_argument("--nboot", type=int, default=4000)
args = ap.parse_args()
os.makedirs(args.out, exist_ok=True)

EXP = D.read_any(args.mass)
MODELS = {m: D.read_theory(os.path.join(args.theory_dir, f)) for m, f in D.THEORY_FILES.items()}
MAGIC = D.MAGIC
R = {}  # results

# ============================================================ build long table
rows = []
for (Z, N) in sorted(EXP):
    for axis in ("n", "p"):
        for name, kf in F.FILTERS.items():
            k = kf(Z, N, axis)
            ev = F.evaluate(EXP, Z, N, k)
            if ev is None:
                continue
            row = dict(axis=axis, filt=name, Z=Z, N=N, A=Z + N, value=ev[0], sigma=ev[1],
                       measured=ev[2], nmass=len(k))
            for m, tab in MODELS.items():
                mv = F.evaluate(tab, Z, N, k)
                row[m] = mv[0] if mv else np.nan
            rows.append(row)
df = pd.DataFrame(rows)
# positions: K and Abar live at N+1/2 (or Z+1/2); G windows are labelled by their start N0
df["pos"] = np.where(df.axis == "n", df.N, df.Z).astype(float)
df.loc[df.filt.isin(["K", "Abar"]), "pos"] += 0.5
df["other"] = np.where(df.axis == "n", df.Z, df.N)        # chain label (Z for isotopic)
df["clean"] = df.measured & (df.Z >= 8)
df.to_csv(os.path.join(args.out, "filters_long.csv"), index=False, float_format="%.7f")


def sel(filt, axis, clean=True, amin=0):
    d = df[(df.filt == filt) & (df.axis == axis)]
    if clean:
        d = d[d.clean]
    return d[d.A >= amin]


def near_magic(x, width):
    return any(abs(x - m) <= width for m in MAGIC)

# ============================================================ A. identities
dev_kernel = 0.0; dev_d3 = 0.0; dev_sum = 0.0
for (Z, N) in EXP:
    for axis, me_x in (("n", D.ME_NEUTRON), ("p", D.ME_HYDROGEN)):
        sh = (lambda j: (Z, N + j)) if axis == "n" else (lambda j: (Z + j, N))
        r = F.evaluate(EXP, Z, N, F.k_R(Z, N, axis))
        s0, sm, sp = (F.s2(EXP, *sh(j), axis, me_x) for j in (0, -1, 1))
        if r and None not in (s0, sm, sp):
            dev_kernel = max(dev_kernel, abs(r[0] - (s0 - 0.5 * (sm + sp))))
        ro = F.evaluate(EXP, Z, N, F.k_Roes(Z, N, axis))
        d0 = F.evaluate(EXP, Z, N, F.k_D3(Z, N, axis))
        d2 = F.evaluate(EXP, *sh(-2), F.k_D3(*sh(-2), axis))
        if ro and d0 and d2:
            dev_d3 = max(dev_d3, abs(ro[0] - (d0[0] - d2[0])))
        # sum rule: sum_{k=1..3} Roes(N+2k) = D3(N+6) - D3(N)
        terms = [F.evaluate(EXP, *sh(2 * k), F.k_Roes(*sh(2 * k), axis)) for k in (1, 2, 3)]
        d6 = F.evaluate(EXP, *sh(6), F.k_D3(*sh(6), axis))
        if d0 and d6 and all(terms):
            dev_sum = max(dev_sum, abs(sum(t[0] for t in terms) - (d6[0] - d0[0])))
norms = {name: F.kernel_norm2(kf(51, 85, "n")) for name, kf in F.FILTERS.items()}
ortho = max(abs(sum(w * F.k_Abar(51, n, "n").get(key, 0.0) for key, w in F.k_K(51, n, "n").items())) for n in (84, 85))
R["identities"] = dict(max_dev_kernel_keV=dev_kernel, max_dev_D3_keV=dev_d3,
                       max_dev_sumrule_keV=dev_sum, kernel_norm2=norms, K_Abar_kernel_dot=ortho,
                       nmass={name: len(kf(51, 85, "n")) for name, kf in F.FILTERS.items()},
                       G_kernel_oddN0=sorted([(k[1], w) for k, w in F.k_G(51, 85, "n").items()]))

# ============================================================ B. global statistics
R["counts"] = dict(n_gs=len(EXP), n_gs_measured=sum(not e.extrapolated for e in EXP.values()),
                   n_R_clean_n=int(len(sel("Roes", "n"))), n_R_clean_p=int(len(sel("Roes", "p"))),
                   median_sigma_R_n=float(sel("Roes", "n").sigma.median()),
                   median_sigma_R_p=float(sel("Roes", "p").sigma.median()))
bins = [(8, 40), (40, 80), (80, 120), (120, 160), (160, 200), (200, 300)]
R["rms_by_A"] = {ax: {f"{lo}-{hi - 1}": S.rms(sel("Roes", ax)[lambda d: (d.A >= lo) & (d.A < hi)].value)
                      for lo, hi in bins} for ax in ("n", "p")}
for ax in ("n", "p"):
    d = sel("Roes", ax, amin=40)
    R[f"global_{ax}"] = dict(mean=float(d.value.mean()), frac_pos=float((d.value > 0).mean()), n=int(len(d)),
                             rms_K=S.rms(sel("K", ax).value), rms_Abar=S.rms(sel("Abar", ax).value),
                             rms_Roes=S.rms(sel("Roes", ax).value))
    lp = np.polyfit(np.log(d.A), np.log(np.abs(d.value) + 1.0), 1)
    R[f"global_{ax}"]["powerlaw_exponent"] = float(lp[0])

# ============================================================ C. post-closure rise
post = []
for ax in ("n", "p"):
    d = sel("Roes", ax)
    for M in (28, 50, 82, 126):
        w = d[(d.pos - M >= 3) & (d.pos - M <= 6)]
        if len(w) < 10:
            continue
        rec = dict(axis=ax, M=M, n=len(w), other_min=int(w.other.min()), other_max=int(w.other.max()))
        est, l68, h68, l95, h95 = S.chain_bootstrap(w.value, w.other, n_boot=args.nboot)
        rec.update(mean=est, lo68=l68, hi68=h68, lo95=l95, hi95=h95, frac_pos=float((w.value > 0).mean()),
                   n_chains=int(w.other.nunique()))
        for par_name, par_val in (("odd", 1), ("even", 0)):
            ww = w[(w.pos.astype(int) % 2) == par_val]
            e2 = S.chain_bootstrap(ww.value, ww.other, n_boot=args.nboot)
            rec[f"{par_name}_mean"], rec[f"{par_name}_lo68"], rec[f"{par_name}_hi68"] = e2[0], e2[1], e2[2]
            rec[f"{par_name}_n"] = len(ww)
        for m in MODELS:
            rec[m] = float(w[m].mean())
        post.append(rec)
pd.DataFrame(post).to_csv(os.path.join(args.out, "post_closure.csv"), index=False, float_format="%.2f")
R["post_closure"] = post
for ax in ("n", "p"):
    d = sel("Roes", ax, amin=40)
    est = S.chain_bootstrap(d.value, d.other, n_boot=args.nboot)
    R[f"rest_{ax}"] = dict(mean=est[0], lo68=est[1], hi68=est[2])

# ============================================================ D. model comparison
mrows = []
for ax in ("n", "p"):
    for filt in ("Roes", "Abar", "G", "K", "C"):
        d = sel(filt, ax).dropna(subset=list(MODELS))
        rec0 = dict(axis=ax, filt=filt, model="Experiment", n=len(d), rms=S.rms(d.value))
        mrows.append(rec0)
        for m in MODELS:
            ev = S.explained_variance(d.value, d[m])
            # bootstrap CI over chains for explained variance
            vals = np.stack([d.value.values, d[m].values], 1)
            groups = d.other.values
            ug = np.unique(groups); idx = {g: np.where(groups == g)[0] for g in ug}
            rng = np.random.default_rng(7); bs = []
            for _ in range(1000):
                pick = rng.choice(ug, len(ug)); s_ = np.concatenate([idx[g] for g in pick])
                bs.append(S.explained_variance(vals[s_, 0], vals[s_, 1]))
            mrows.append(dict(axis=ax, filt=filt, model=m, n=len(d), rms=S.rms(d.value - d[m]),
                              explained=float(ev), ev_lo68=float(np.percentile(bs, 15.865)),
                              ev_hi68=float(np.percentile(bs, 84.135))))
pd.DataFrame(mrows).to_csv(os.path.join(args.out, "model_rms.csv"), index=False, float_format="%.4f")
R["model_rms"] = mrows
# rms vs A per model (neutron Roes)
abins = [(40, 70), (70, 100), (100, 130), (130, 160), (160, 190), (190, 220), (220, 260)]
d = sel("Roes", "n").dropna(subset=list(MODELS))
R["model_rms_vs_A"] = {lab: [S.rms((d[(d.A >= lo) & (d.A < hi)].value - (0 if lab == "Experiment" else d[(d.A >= lo) & (d.A < hi)][lab])))
                             for lo, hi in abins] for lab in ["Experiment"] + list(MODELS)}
R["model_rms_vs_A_bins"] = [f"{lo}-{hi - 1}" for lo, hi in abins]

# ============================================================ E. consensus misses
rmsG = {(r["axis"], r["model"]): r["rms"] for r in mrows if r["filt"] == "G"}
anom = []
for ax in ("n", "p"):
    d = sel("G", ax).dropna(subset=list(MODELS))
    d = d[(d.A >= 40) & (np.abs(d.N - d.Z) >= 4)]
    for _, r in d.iterrows():
        zs = [(r.value - r[m]) / math.sqrt(r.sigma ** 2 + rmsG[(ax, m)] ** 2) for m in MODELS]
        if all(z > 0 for z in zs) or all(z < 0 for z in zs):
            anom.append(dict(axis=ax, Z=int(r.Z), N=int(r.N), start=int(r.pos), G=r.value, sigma=r.sigma,
                             **{"d_" + m: r.value - r[m] for m in MODELS}, zmin=min(abs(z) for z in zs)))
    R[f"n_windows_{ax}"] = int(len(d))
anom.sort(key=lambda x: -x["zmin"])
pd.DataFrame(anom).to_csv(os.path.join(args.out, "anomalies_G.csv"), index=False, float_format="%.2f")
R["anomalies_top"] = anom[:15]
R["n_consensus_z2"] = sum(a["zmin"] > 2 for a in anom)
# expected number of all-same-sign windows under independence (2 * 0.5^4) for context
R["n_consensus_any"] = len(anom)

# ============================================================ F. smooth pairing law
def law(X, c, alpha, beta):
    A, I = X
    return c * A ** (-alpha) * (1.0 - beta * I ** 2)

fits = {}
for ax in ("n", "p"):
    d = sel("D3", ax, amin=40)
    d = d[[not near_magic(x, 2) for x in d.pos]]
    d = d[np.abs(d.N - d.Z) >= 4]
    for par_name, par_val in (("odd", 1), ("even", 0)):
        dd = d[(d.pos.astype(int) % 2) == par_val]
        X = (dd.A.values.astype(float), ((dd.N - dd.Z) / dd.A).values)
        p, cov = curve_fit(law, X, dd.value.values, p0=(5000, 0.5, 1.0), maxfev=20000)
        resid = dd.value.values - law(X, *p)
        fits[f"{ax}_{par_name}"] = dict(c=p[0], alpha=p[1], beta=p[2], perr=np.sqrt(np.diag(cov)).tolist(),
                                       n=len(dd), rms_resid=S.rms(resid), mean_D3=float(dd.value.mean()))
        # chain-bootstrap band of the fitted curve at the median isospin asymmetry of the fit sample
        # (whole isotopic chains for neutrons, isotonic chains for protons are resampled; 200 refits)
        Imed = float(np.median((d.N - d.Z) / d.A)); Ag = np.linspace(40, 260, 111)
        grp = dd.Z.values if ax == "n" else dd.N.values; ug = np.unique(grp)
        rng_b = np.random.default_rng(11 + par_val + (0 if ax == "n" else 2)); curves, pars = [], []
        for _ in range(200):
            pick = rng_b.choice(ug, size=len(ug), replace=True)
            idx = np.concatenate([np.where(grp == g_)[0] for g_ in pick])
            try:
                pb, _ = curve_fit(law, (X[0][idx], X[1][idx]), dd.value.values[idx], p0=p, maxfev=20000)
            except RuntimeError:
                continue
            pars.append(pb); curves.append(law((Ag, np.full_like(Ag, Imed)), *pb))
        curves, pars = np.array(curves), np.array(pars)
        fits[f"{ax}_{par_name}"].update(
            band=dict(A=Ag.tolist(), I=Imed, lo95=np.percentile(curves, 2.5, axis=0).tolist(), hi95=np.percentile(curves, 97.5, axis=0).tolist()),
            boot_ci95={k: [float(np.percentile(pars[:, i], 2.5)), float(np.percentile(pars[:, i], 97.5))] for i, k in enumerate(("c", "alpha", "beta"))},
            n_boot=int(len(pars)))
    # gradient predicted by the smooth (odd-parity) law on the clean Roes set, vs observed
    ro = sel("Roes", ax, amin=40)
    p = fits[f"{ax}_odd"]
    if ax == "n":
        g = law((ro.A.values.astype(float), ((ro.N - ro.Z) / ro.A).values), p["c"], p["alpha"], p["beta"]) - \
            law(((ro.A - 2).values.astype(float), ((ro.N - 2 - ro.Z) / (ro.A - 2)).values), p["c"], p["alpha"], p["beta"])
    else:
        g = law((ro.A.values.astype(float), ((ro.N - ro.Z) / ro.A).values), p["c"], p["alpha"], p["beta"]) - \
            law(((ro.A - 2).values.astype(float), ((ro.N - ro.Z + 2) / (ro.A - 2)).values), p["c"], p["alpha"], p["beta"])
    fits[f"{ax}_smooth_gradient_mean"] = float(np.mean(g))
    fits[f"{ax}_observed_gradient_mean"] = float(ro.value.mean())
    fits[f"{ax}_even_over_odd"] = fits[f"{ax}_even"]["mean_D3"] / fits[f"{ax}_odd"]["mean_D3"]
R["pairing_law"] = fits

# ============================================================ G. odd-nucleon contrast C
cres = {}
for ax in ("n", "p"):
    d = sel("C", ax, amin=40)
    perp_par = d.other % 2                     # parity of the perpendicular nucleon number
    cres[ax] = dict(n=int(len(d)), rms=S.rms(d.value),
                    mean_odd_perp=float(d[perp_par == 1].value.mean()),
                    mean_even_perp=float(d[perp_par == 0].value.mean()),
                    n_odd_perp=int((perp_par == 1).sum()))
    # sign-symmetrised: for even perpendicular number C measures the opposite contrast
    for lab, (zr, nr) in {"above_208Pb": ((83, 89), (127, 136)), "above_132Sn": ((51, 57), (83, 92)),
                          "above_100Sn": ((51, 57), (51, 58)), "above_78Ni": ((29, 33), (51, 56)),
                          "above_48Ca": ((21, 25), (29, 34))}.items():
        dd = d[(d.Z >= zr[0]) & (d.Z <= zr[1]) & (d.N >= nr[0]) & (d.N <= nr[1])]
        odd = dd[(dd.other % 2) == 1]
        cres[ax][lab] = dict(n=int(len(dd)), mean_odd_perp=float(odd.value.mean()) if len(odd) else None,
                             n_odd=int(len(odd)))
bi = df[(df.filt == "C") & (df.axis == "n") & (df.Z == 83) & (df.N.between(127, 134))]
cres["Bi_chain"] = bi[["N", "value", "sigma", "measured"]].to_dict("records")
at = df[(df.filt == "C") & (df.axis == "n") & (df.Z == 85) & (df.N.between(127, 134))]
cres["At_chain"] = at[["N", "value", "sigma", "measured"]].to_dict("records")
R["contrast"] = cres

# ============================================================ H. K vs Abar correlation
for ax in ("n", "p"):
    k = sel("K", ax).set_index(["Z", "N"]).value
    a = sel("Abar", ax).set_index(["Z", "N"]).value
    j = pd.concat([k, a], axis=1, keys=["K", "Abar"]).dropna().reset_index()
    pos = np.where(ax == "n", j.N, j.Z) + 0.5
    off = j[np.array([not near_magic(x, 3) for x in pos]) & (j.Z + j.N >= 40).values]
    from scipy.stats import theilslopes, spearmanr
    ts = theilslopes(off.Abar, off.K)
    # chain bootstrap of the Spearman coefficient (Pearson is reported but is outlier-sensitive)
    sp_est = S.chain_bootstrap(np.arange(len(off)), off.Z if ax == "n" else off.N,
                               stat=lambda ix: spearmanr(off.K.values[ix.astype(int)], off.Abar.values[ix.astype(int)])[0],
                               n_boot=1000)
    R[f"corr_K_Abar_{ax}"] = dict(n=int(len(off)), pearson=float(np.corrcoef(off.K, off.Abar)[0, 1]),
                                  spearman=float(spearmanr(off.K, off.Abar)[0]), spearman_lo68=sp_est[1],
                                  spearman_hi68=sp_est[2], theil_slope=float(ts[0]), theil_lo95=float(ts[2]),
                                  theil_hi95=float(ts[3]), theil_intercept=float(ts[1]))

# ============================================================ chains for the Sn / Pb regions
ch = df[(df.axis == "n") & (df.filt.isin(["Roes", "D3", "C"])) &
        (((df.Z.isin([50, 51, 52])) & df.N.between(76, 92)) | ((df.Z.isin([82, 83, 84, 85])) & df.N.between(120, 136)))]
ch.to_csv(os.path.join(args.out, "chains.csv"), index=False, float_format="%.3f")
gm = df[(df.axis == "n") & (df.filt == "G") & (((df.Z.isin([51, 52])) & (df.N == 85)) | ((df.Z.isin([83, 85])) & (df.N == 129)))]
R["matched_G"] = gm[["Z", "N", "value", "sigma", "measured", "WS4", "HFB-27"]].to_dict("records")

# ============================================================ write
R["edition"] = args.edition
json.dump(R, open(os.path.join(args.out, "results.json"), "w"), indent=1, default=lambda o: o if not isinstance(o, np.generic) else o.item())

# ---- LaTeX macros: one \newcommand per number used in the paper
def mac(name, val, fmt="{:.0f}"):
    return "\\newcommand{\\%s}{%s}\n" % (name, fmt.format(val) if not isinstance(val, str) else val)

L = "% Auto-generated by scripts/run_analysis.py -- do not edit by hand.\n"
L += mac("Edition", args.edition)
L += mac("NgS", R["counts"]["n_gs"]) + mac("NgSmeas", R["counts"]["n_gs_measured"])
L += mac("NRn", R["counts"]["n_R_clean_n"]) + mac("NRp", R["counts"]["n_R_clean_p"])
L += mac("SigRn", R["counts"]["median_sigma_R_n"], "{:.1f}") + mac("SigRp", R["counts"]["median_sigma_R_p"], "{:.1f}")
L += mac("DevKernel", "%.0e" % max(dev_kernel, 1e-15)) + mac("DevDthree", "%.0e" % max(dev_d3, 1e-15))
L += mac("DevSum", "%.0e" % max(dev_sum, 1e-15))
for ax, AX in (("n", "N"), ("p", "P")):
    g = R[f"global_{ax}"]
    L += mac(f"Mean{AX}", g["mean"], "{:.0f}") + mac(f"FracPos{AX}", 100 * g["frac_pos"], "{:.0f}")
    L += mac(f"RmsK{AX}", g["rms_K"]) + mac(f"RmsAbar{AX}", g["rms_Abar"]) + mac(f"RmsRoes{AX}", g["rms_Roes"])
    L += mac(f"PowExp{AX}", g["powerlaw_exponent"], "{:.2f}")
    L += mac(f"NWin{AX}", R[f"n_windows_{ax}"])
L += mac("NConsTwo", R["n_consensus_z2"]) + mac("NConsAny", R["n_consensus_any"])
fl = R["pairing_law"]
for key, AX in (("n", "N"), ("p", "P")):
    for par, PP in (("odd", "Odd"), ("even", "Even")):
        f_ = fl[f"{key}_{par}"]
        L += mac(f"Law{AX}{PP}C", f_["c"] / 1000, "{:.1f}") + mac(f"Law{AX}{PP}Alpha", f_["alpha"], "{:.2f}")
        L += mac(f"Law{AX}{PP}Beta", f_["beta"], "{:.1f}") + mac(f"Law{AX}{PP}Rms", f_["rms_resid"])
        L += mac(f"Law{AX}{PP}Mean", f_["mean_D3"]) + mac(f"Law{AX}{PP}Num", f_["n"])
    L += mac(f"Smooth{AX}", fl[f"{key}_smooth_gradient_mean"], "{:.1f}")
    L += mac(f"EvenOdd{AX}", fl[f"{key}_even_over_odd"], "{:.2f}")
    c = R["contrast"][key]
    L += mac(f"CRms{AX}", c["rms"]) + mac(f"CNum{AX}", c["n"])
    L += mac(f"COdd{AX}", c["mean_odd_perp"]) + mac(f"CEven{AX}", c["mean_even_perp"])
    kc = R[f"corr_K_Abar_{key}"]
    L += mac(f"CorrKA{AX}", kc["pearson"], "{:.2f}") + mac(f"SpearKA{AX}", kc["spearman"], "{:.2f}")
    L += mac(f"SpearKALo{AX}", kc["spearman_lo68"], "{:.2f}") + mac(f"SpearKAHi{AX}", kc["spearman_hi68"], "{:.2f}")
    L += mac(f"TheilKA{AX}", kc["theil_slope"], "{:.2f}") + mac(f"NKA{AX}", kc["n"])
open(os.path.join(args.out, "numbers.tex"), "w").write(L)
print(json.dumps({k: R[k] for k in ("identities", "counts", "global_n", "global_p", "pairing_law", "n_consensus_z2", "n_consensus_any", "corr_K_Abar_n", "corr_K_Abar_p")}, indent=1, default=str))
print("contrast", json.dumps({k: v for k, v in R["contrast"].items() if k in ("n", "p")}, indent=1))
for p in post: print({k: (round(v, 1) if isinstance(v, float) else v) for k, v in p.items()})
for r in mrows: print({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()})
for a in anom[:12]: print({k: (round(v, 1) if isinstance(v, float) else v) for k, v in a.items()})

# ============================================================ I. odd-nucleon suppression of D3 past closures
# CD(Z,N) = D3_n(Z,N) - [D3_n(Z-1,N) + D3_n(Z+1,N)]/2 for odd Z (axis n); analogous for protons.
# Averaged by distance d = N - M past each closure M, over all clean odd-Z chains.
d3 = df[(df.filt == "D3") & df.clean].set_index(["axis", "Z", "N"]).value
supp = []
for ax in ("n", "p"):
    for (Z, N), v in d3.loc[ax].items():
        perp_odd = (Z % 2 == 1) if ax == "n" else (N % 2 == 1)
        if not perp_odd or Z + N < 40:
            continue
        nb = [(Z - 1, N), (Z + 1, N)] if ax == "n" else [(Z, N - 1), (Z, N + 1)]
        if not all((ax,) + k in d3.index for k in nb):
            continue
        cd = v - 0.5 * sum(d3.loc[(ax,) + k] for k in nb)
        x = N if ax == "n" else Z
        for M in (28, 50, 82, 126):
            if 1 <= x - M <= 10 or -6 <= x - M <= 0:
                supp.append(dict(axis=ax, Z=Z, N=N, M=M, d=x - M, CD=cd))
sp = pd.DataFrame(supp)
sp.to_csv(os.path.join(args.out, "odd_nucleon_D3_contrast.csv"), index=False, float_format="%.2f")
prof = []
for ax in ("n", "p"):
    for dd in range(-6, 11):
        w = sp[(sp.axis == ax) & (sp.d == dd)]
        if len(w) < 4:
            continue
        e = S.chain_bootstrap(w.CD, w.Z if ax == "n" else w.N, n_boot=1000)
        prof.append(dict(axis=ax, d=dd, n=len(w), mean=e[0], lo68=e[1], hi68=e[2]))
R["odd_nucleon_profile"] = prof
spec = {}
for lab, (Z, Ns) in {"Sb": (51, range(78, 92)), "Bi": (83, range(120, 136)), "Y": (39, range(46, 60)), "Sc": (21, range(24, 36))}.items():
    w = sp[(sp.axis == "n") & (sp.Z == Z) & sp.N.isin(list(Ns))].drop_duplicates("N")
    spec[lab] = w[["N", "CD"]].to_dict("records")
R["odd_nucleon_examples"] = spec
json.dump(R, open(os.path.join(args.out, "results.json"), "w"), indent=1, default=lambda o: o if not isinstance(o, np.generic) else o.item())
L2 = ""
for p in prof:
    if p["d"] in (1, 2, 3, 4) :
        tag = ("N" if p["axis"] == "n" else "P") + ["One", "Two", "Three", "Four"][p["d"] - 1]
        L2 += mac(f"Supp{tag}", p["mean"]) + mac(f"Supp{tag}Lo", p["lo68"]) + mac(f"Supp{tag}Hi", p["hi68"]) + mac(f"Supp{tag}Num", p["n"])
for lab, Z in (("Sb", 51), ("Bi", 83)):
    for rec in spec[lab]:
        L2 += mac(f"CD{lab}{'ABCDEFGHIJKLMNOPQRSTUVWXYZ'[int(rec['N']) % 26]}", rec["CD"])  # e.g. CDBiX = N=127 -> letter index
open(os.path.join(args.out, "numbers.tex"), "a").write(L2)
for p in prof: print({k: (round(v, 1) if isinstance(v, float) else v) for k, v in p.items()})
print(json.dumps(spec))
