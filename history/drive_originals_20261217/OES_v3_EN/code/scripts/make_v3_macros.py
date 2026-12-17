#!/usr/bin/env python3
"""
make_v3_macros.py -- every number quoted in the v3 papers and fact-check reports that is
not already in numbers.tex, computed from the result files (no number is typed by hand).

USAGE
  python3 -I scripts/make_v3_macros.py --root . --out paper_v3/numbers_v3.tex --json results_ame2026/v3_facts.json

INPUTS (all produced by the other scripts)
  results_ame2026/            run_analysis.py on AME2026 mass_1.mas26 (primary edition)
  results/                    run_analysis.py on AME2020 (NUBASE2020)
  results/compare_2016_2020/  compare_editions.py AME2016 -> AME2020 (+ run_AME2016/, run_AME2020/)
  results/compare_2020_2026/  compare_editions.py AME2020 -> AME2026
  figures_v3*/layout_report.json, results*/factcheck.json
  data/ame2026/{mass_1,nubase_1}.mas26   (rounding test)

OUTPUT
  LaTeX macros (letters only in names) and a JSON file with the same facts plus lists
  (largest revisions, screen drivers, candidates) used by make_factcheck_report.py.

How to modify: add a fact to FACTS with fact(name, value, fmt) -- it appears in both files.
"""
import argparse, os, sys, json, math
import numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from oes import data as D, filters as F          # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--root", default="."); ap.add_argument("--out", required=True); ap.add_argument("--json", required=True)
a = ap.parse_args()
J = lambda *p: os.path.join(a.root, *p)
MODELS = ["WS4", "HFB-27", "FRDM-2012", "BSkG4"]
FACTS, LISTS = {}, {}


def fact(name, value, fmt="{}"):
    """register a macro \\name{value} (formatted) and keep the raw value for the JSON"""
    assert name.isalpha(), name
    s = fmt.format(value) if not isinstance(value, str) else value
    FACTS[name] = (s.replace("-", "$-$") if (isinstance(value, (int, float)) and value < 0) else s, value)


R26 = json.load(open(J("results_ame2026", "results.json")))
R20 = json.load(open(J("results", "results.json")))
L26 = pd.read_csv(J("results_ame2026", "filters_long.csv"))
L20 = pd.read_csv(J("results", "filters_long.csv"))
L16 = pd.read_csv(J("results", "compare_2016_2020", "run_AME2016", "filters_long.csv"))
DG = json.load(open(J("results_ame2026", "diag_KA.json")))


def val(L, axis, filt, Z, N):
    r = L[(L.axis == axis) & (L.filt == filt) & (L.Z == Z) & (L.N == N)]
    return None if r.empty else r.iloc[0]

# ------------------------------------------------------------------ 1. editions
for tag, d in (("Ea", "compare_2016_2020"), ("Eb", "compare_2020_2026")):
    S = json.load(open(J("results", d, "summary.json")))
    mc = S["mass_categories"]
    fact(tag + "NewMeas", mc["newly measured"]); fact(tag + "NewNuc", mc["new nuclide"])
    fact(tag + "MeasBoth", mc["measured both"]); fact(tag + "NowExtrap", mc["now extrapolated"])
    fact(tag + "Revised", S["revised_gt3sigma"]); fact(tag + "RevTiny", S.get("revised_gt3sigma_tiny_excluded", 0))
    fact(tag + "ScreenN", S["screen_n"]); fact(tag + "ScreenTwo", S["screen_sys_gt2"]); fact(tag + "ScreenThree", S["screen_sys_gt3"])
    fact(tag + "ScreenMean", S["screen_mean_abs_zsys"], "{:.2f}")
    fact(tag + "RoesChanged", S["Roes_changed_gt3sigma_both_clean"])
    nin = S["new_info_counts"]
    fact(tag + "NewInfoMin", min(nin.values())); fact(tag + "NewInfoMax", max(nin.values()))
    # identical C_Delta entries on the n and p axes are one quantity (identity C_Dn = (-1)^(N+Z) C_Dp)
    seen, uniq = set(), []
    for c in S["candidates"]:
        key = (c["Z"], c["N"], c["filt"] if c["filt"] != "CD" else "CD", round(abs(c["new"]), 2))
        if key in seen:
            continue
        seen.add(key); uniq.append(c)
    fact(tag + "Cand", len(S["candidates"])); fact(tag + "CandIndep", len(uniq))
    LISTS[tag + "_candidates"] = uniq
    LISTS[tag + "_revised_top"] = S["revised_top"]
    LISTS[tag + "_screen_top"] = S["screen_top_sys"][:10]
    LISTS[tag + "_headline"] = S["headline"]

# drivers of the AME2020 -> AME2026 screen: which kernel masses changed?
md = pd.read_csv(J("results", "compare_2020_2026", "mass_diff.csv"))
md["revised"] = (md.category == "measured both") & (md.z_old.abs() > 3) & (md.dME.abs() >= 0.5)
mdi = md.set_index(["Z", "N"])
r145 = mdi.loc[(65, 80)]      # 145Tb: revision that drives the Tb N=80 proton-window entry of the screen
LISTS["Eb_rev_145Tb"] = {"Z": 65, "N": 80, "dME": round(float(r145.dME), 2), "sig_old": float(r145.sig_old), "z_old": round(float(r145.z_old), 2)}
for e in LISTS["Eb_screen_top"]:
    k = F.FILTERS[e["filt"]](e["Z"], e["N"], e["axis"])
    drv = []
    for (dz, dn), w in k.items():
        key = (e["Z"] + dz, e["N"] + dn)
        if key in mdi.index:
            r = mdi.loc[key]
            if r.category in ("newly measured", "new nuclide") or bool(r.get("revised", False)):
                drv.append({"Z": key[0], "N": key[1], "A": key[0] + key[1], "category": r.category if not bool(r.get("revised", False)) else "revised",
                            "dME": None if pd.isna(r.dME) else round(float(r.dME), 1), "w": w})
    e["drivers"] = drv

# ------------------------------------------------------------------ 2. 162Tb story
me = {}
for lab, f in (("a", "data/raw/2016_nubase2016.txt"), ("b", "data/raw/2020_nubase_4.mas20.txt"), ("c", "data/ame2026/mass_1.mas26")):
    t = D.read_any(J(f)); me[lab] = t
    e = t[(65, 97)]
    fact("TbME" + lab, e.me, "{:.1f}"); fact("TbMEs" + lab, e.sigma, "{:.1f}")
fact("TbShift", me["c"][(65, 97)].me - me["b"][(65, 97)].me, "{:+.0f}")
fact("TbShiftSig", (me["c"][(65, 97)].me - me["b"][(65, 97)].me) / me["b"][(65, 97)].sigma, "{:.0f}")
fact("TbShiftOld", me["b"][(65, 97)].me - me["a"][(65, 97)].me, "{:+.0f}")
for lab, L in (("a", L16), ("b", L20), ("c", L26)):
    for filt, N, nm in (("G", 96, "TbG"), ("D3", 97, "TbD"), ("C", 97, "TbC"), ("Roes", 97, "TbR")):
        r = val(L, "n", filt, 65, N)
        fact(nm + lab, float(r.value), "{:.0f}"); fact(nm + "s" + lab, float(r.sigma), "{:.0f}" if r.sigma >= 10 else "{:.1f}")
        FACTS[nm + "m" + lab] = ("measured" if r.measured else "extrapolated", bool(r.measured))

# ------------------------------------------------------------------ 3. Sb / Bi with AME2026
for Z, nm in ((51, "Sb"), (50, "Sn"), (52, "Te"), (83, "Bi")):
    for N in range(80, 136):
        for filt, tag in (("CD", "Qd"), ("C", "Cc"), ("Roes", "R")):
            r = val(L26, "n", filt, Z, N)
            if r is not None and bool(r.measured):
                s = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[N % 26]
                fact(tag + nm + s, float(r.value), "{:.0f}"); fact(tag + nm + s + "s", float(r.sigma), "{:.0f}")
sb84, sb86 = val(L26, "n", "CD", 51, 84), val(L26, "n", "CD", 51, 86)
bi128, bi130 = val(L26, "n", "CD", 83, 128), val(L26, "n", "CD", 83, 130)
fact("SbRecov", sb86.value - sb84.value, "{:+.0f}"); fact("SbRecovS", math.hypot(sb86.sigma, sb84.sigma), "{:.0f}")
fact("BiRecovTwo", bi130.value - bi128.value, "{:+.0f}")
fact("SbLastMeas", int(L26[(L26.axis == "n") & (L26.filt == "D3") & (L26.Z == 51) & L26.measured].N.max()))
for (Z, N), nm in (((51, 87), "SbA"), ((51, 88), "SbB")):
    e = me["c"].get((Z, N))
    FACTS[nm + "Extrap"] = ("extrapolated" if e is None or e.extrapolated else "measured", None if e is None else bool(e.extrapolated))
for N, s in ((86, "a"), (87, "b")):
    e = me["c"][(51, N)]; fact("SbMEs" + s, e.sigma, "{:.0f}")

# ------------------------------------------------------------------ 4. post-closure: model signs, robustness
post = pd.DataFrame(R26["post_closure"])
wrong = {}
for m in MODELS:
    lst = [f"{'N' if ax == 'n' else 'Z'}={M}" for ax, M, mv, ev in zip(post.axis, post.M, post[m], post["mean"]) if np.sign(mv) != np.sign(ev)]
    wrong[m] = lst
    fact({"WS4": "WrongWS", "HFB-27": "WrongHFB", "FRDM-2012": "WrongFRDM", "BSkG4": "WrongBSK"}[m], len(lst))
LISTS["post_wrong_sign"] = wrong
sig95 = [f"{'N' if ax == 'n' else 'Z'}={M}" for ax, M, lo in zip(post.axis, post.M, post.lo95) if lo > 0]
fact("NSigNinetyFive", len(sig95)); LISTS["post_sig95"] = sig95
for r in post.itertuples():
    nm = ("PostN" if r.axis == "n" else "PostZ") + {28: "a", 50: "b", 82: "c", 126: "d"}[r.M]
    fact(nm, r.mean, "{:.0f}"); fact(nm + "lo", r.lo68, "{:.0f}"); fact(nm + "hi", r.hi68, "{:.0f}")
    fact(nm + "loo", r.lo95, "{:.0f}"); fact(nm + "hii", r.hi95, "{:.0f}")
    fact(nm + "odd", r.odd_mean, "{:.0f}"); fact(nm + "even", r.even_mean, "{:.0f}")
over = {m: [round(float(post[m][i] / post["mean"][i]), 1) for i in range(len(post))] for m in MODELS}
LISTS["post_model_ratio"] = over

# ------------------------------------------------------------------ 5. rms of the R_n^OES residual by A bin
bins = [(40, 69), (70, 99), (100, 129), (130, 159), (160, 189), (190, 219), (220, 259)]
c = L26[(L26.axis == "n") & (L26.filt == "Roes") & (L26.clean)]
rmsA = []
for lo, hi in bins:
    d = c[c.A.between(lo, hi)]
    row = {"bin": f"{lo}-{hi}", "n": int(len(d)), "exp": float(np.sqrt((d.value ** 2).mean()))}
    for m in MODELS:
        dd = d.dropna(subset=[m]); row[m] = float(np.sqrt(((dd.value - dd[m]) ** 2).mean()))
    row["models_above_exp"] = [m for m in MODELS if row[m] > row["exp"]]
    rmsA.append(row)
LISTS["rms_by_A_models"] = rmsA
allabove = [r["bin"] for r in rmsA if len(r["models_above_exp"]) == 4]
LISTS["bins_all_models_above"] = allabove

# ------------------------------------------------------------------ 6. K-Abar diagnostics
fact("RhoAll", DG["all"]["rho"], "{:.2f}"); fact("RhoSq", 100 * DG["all"]["rho2"], "{:.0f}")
fact("RhoEven", DG["by_parity"]["N even (pos N+1/2)"]["rho"], "{:.2f}"); fact("RhoOdd", DG["by_parity"]["N odd"]["rho"], "{:.2f}")
ra = [v["rho"] for v in DG["by_A"].values()]
fact("RhoAmin", min(ra), "{:.2f}"); fact("RhoAmax", max(ra), "{:.2f}")
fact("RhoTrans", DG["transitional"]["rho"], "{:.2f}"); fact("NTrans", DG["transitional"]["n"])
fact("RhoNoTrans", DG["without_transitional"]["rho"], "{:.2f}")
fact("NChains", DG["within_chain"]["n_chains"]); fact("FracNegChains", 100 * DG["within_chain"]["frac_negative"], "{:.0f}")
fact("NullMean", DG["chain_shift_null"]["mean"], "{:.2f}"); fact("NullSd", DG["chain_shift_null"]["sd"], "{:.2f}")
fact("NullZ", DG["chain_shift_null"]["z"], "{:.0f}"); fact("SynthSd", DG["synthetic_independent"]["sd"], "{:.2f}")
for m, nm in (("WS4", "RhoWS"), ("HFB-27", "RhoHFB"), ("FRDM-2012", "RhoFRDM"), ("BSkG4", "RhoBSK")):  # newest models
    fact(nm, DG["models"][m]["rho"], "{:+.2f}")

FT = DG["fit"]
fact("RhoLo", FT["rho_ci95"][0], "{:.2f}"); fact("RhoHi", FT["rho_ci95"][1], "{:.2f}")
fact("SlopeTS", FT["theil_slope"], "{:.2f}"); fact("SlopeLo", FT["slope_ci95"][0], "{:.2f}"); fact("SlopeHi", FT["slope_ci95"][1], "{:.2f}")
if "noise" in DG:
    fact("RNoise", DG["noise"]["r_noise"], "{:.2f}"); fact("NoiseFrac", 100 * DG["noise"]["noise_var_frac_K"], "{:.0f}")
    fact("PearsonKA", R26["corr_K_Abar_n"]["pearson"], "{:.2f}")
    fact("NoiseShare", 100 * DG["noise"]["r_noise"] / R26["corr_K_Abar_n"]["pearson"], "{:.0f}")

# ------------------------------------------------------------------ 6b. model mass rms against AME2020 / AME2026
for ed, path, tag in (("AME2020", "data/raw/2020_nubase_4.mas20.txt", "a"), ("AME2026", "data/ame2026/mass_1.mas26", "b")):
    T_ = D.read_any(J(path))
    for m, f_ in D.THEORY_FILES.items():
        th = D.read_theory(J("data/raw", f_))
        dd = [T_[k].me - th[k].me for k in T_ if k in th and not T_[k].extrapolated and k[0] >= 8 and k[1] >= 8]
        nm = {"WS4": "WS", "HFB-27": "HFB", "FRDM-2012": "FRDM", "BSkG4": "BSK"}[m]
        fact("Rms" + nm + tag, float(np.sqrt(np.mean(np.square(dd)))), "{:.0f}"); fact("NRms" + tag, len(dd))
an = R26["anomalies_top"]
fact("ConsMax", max(x["zmin"] for x in an), "{:.2f}")
LISTS["cons_above2"] = [x for x in an if x["zmin"] > 2]
pl = R26["pairing_law"]
for k, nm in (("n_odd", "LawNOdd"), ("n_even", "LawNEven"), ("p_odd", "LawPOdd"), ("p_even", "LawPEven")):
    if "boot_ci95" in pl[k]:
        fact(nm + "AlphaLo", pl[k]["boot_ci95"]["alpha"][0], "{:.2f}"); fact(nm + "AlphaHi", pl[k]["boot_ci95"]["alpha"][1], "{:.2f}")
        fact(nm + "BetaLo", pl[k]["boot_ci95"]["beta"][0], "{:.1f}"); fact(nm + "BetaHi", pl[k]["boot_ci95"]["beta"][1], "{:.1f}")

# ------------------------------------------------------------------ 7. identity C_Dn = (-1)^(N+Z) C_Dp on data
cd = L26[L26.filt == "CD"].pivot_table(index=["Z", "N"], columns="axis", values="value").dropna()
sgn = np.array([(-1) ** ((z + n) % 2) for z, n in cd.index])
dev = float(np.max(np.abs(cd["n"].values - sgn * cd["p"].values)))
fact("NCDboth", len(cd)); FACTS["DevCD"] = ("0" if dev < 1e-9 else f"{dev:.0e}", dev)   # exact zero printed as 0

# ------------------------------------------------------------------ 8. NUBASE rounding (AME2026: rounded nubase_1 vs mass_1)
tm, tn = D.read_any(J("data/ame2026/mass_1.mas26")), D.read_any(J("data/ame2026/nubase_1.mas26"))
diffs, zs = [], []
for r in L26[L26.clean].itertuples():
    k = F.FILTERS[r.filt](r.Z, r.N, r.axis)
    v1, v2 = F.evaluate(tm, r.Z, r.N, k), F.evaluate(tn, r.Z, r.N, k)
    if v1 and v2:
        diffs.append(v2[0] - v1[0]); zs.append(abs(v2[0] - v1[0]) / max(v1[1], 1e-9))
diffs = np.array(diffs)
fact("RoundN", len(diffs)); fact("RoundRms", float(np.sqrt((diffs ** 2).mean())), "{:.2f}")
fact("RoundMax", float(np.abs(diffs).max()), "{:.1f}"); fact("RoundZmax", float(max(zs)), "{:.2f}")

# ------------------------------------------------------------------ 9. fact checks, tests, layout audit
for tag, d in (("Ff", "results_ame2026"), ("Fe", "results")):
    FC = json.load(open(J(d, "factcheck.json")))
    st = [c["status"] for c in FC["checks"]]
    fact(tag + "N", len(st)); fact(tag + "Pass", st.count("PASS")); fact(tag + "Fail", st.count("FAIL"))
    fact(tag + "NotRobust", st.count("NOT ROBUST"))
nlay, nissue = 0, 0
for d in ("figures_v3", "figures_v3_zh"):
    p = J(d, "layout_report.json")
    if os.path.exists(p):
        rep = json.load(open(p)); nlay += len(rep); nissue += sum(len(v) for v in rep.values())
fact("NFigAudited", nlay); fact("NLayoutIssues", nissue)

# ------------------------------------------------------------------ 10. established versus new filters (compare_filters.py)
FCa, FCb = json.load(open(J("results_ame2026", "filter_comparison.json"))), json.load(open(J("results", "filter_comparison.json")))
MODS = ("WS4", "HFB-27", "FRDM-2012", "BSkG4")
OLDF, NEWF = ("D3", "D4", "D5", "d2n", "dVpn"), ("Roes", "K", "Abar", "G", "CD")
EVb = FCa["explained"]
ev_old = [EVb[f][m] for f in OLDF for m in MODS]; ev_new = [EVb[f][m] for f in NEWF for m in MODS]
fact("FcEVOldLo", min(ev_old), "{:.2f}"); fact("FcEVOldHi", max(ev_old), "{:.2f}")
fact("FcEVNewLo", min(ev_new), "{:.2f}"); fact("FcEVNewHi", max(ev_new), "{:.2f}")
spread = lambda f: max(EVb[f][m] for m in MODS) - min(EVb[f][m] for m in MODS)
fact("FcSpreadOldMax", max(spread(f) for f in OLDF), "{:.2f}"); fact("FcSpreadNewMin", min(spread(f) for f in NEWF), "{:.2f}")
fact("FcCeilMin", min(EVb[f]["noise_ceiling"] for f in OLDF + NEWF), "{:.3f}")
for f_, tag in (("K", "K"), ("Abar", "A"), ("CD", "CD"), ("D3", "Dt"), ("d2n", "Dn"), ("dVpn", "Vpn"), ("G", "G"), ("Roes", "R")):
    for m, mt in zip(MODS, ("WS", "HFB", "FRDM", "BSkG")):
        fact(f"Fc{tag}{mt}", EVb[f_][m], "{:.2f}")
        fact(f"Fc{tag}{mt}Lo", EVb[f_][m + "_ci95"][0], "{:.2f}"); fact(f"Fc{tag}{mt}Hi", EVb[f_][m + "_ci95"][1], "{:.2f}")
    fact(f"Fc{tag}N", EVb[f_]["n"]); fact(f"Fc{tag}Rms", EVb[f_]["rms"], "{:.0f}")
    fact(f"Fc{tag}MedFar", EVb[f_]["median_far"], "{:.0f}")
fact("FcRhoCDVpn", FCa["corr2d"]["CD_dVpn"], "{:.3f}"); fact("FcRhoCDVpnN", FCa["corr2d"]["n"])
fact("FcRhoCDVpnOld", FCb["corr2d"]["CD_dVpn"], "{:.3f}")
SP = FCa["spearman"]
fact("FcRhoKDt", SP["K"]["D3"], "{:.2f}"); fact("FcRhoKDn", SP["K"]["d2n"], "{:.2f}"); fact("FcRhoDtDf", SP["D3"]["D5"], "{:.2f}")
fact("FcRhoKA", SP["K"]["Abar"], "{:.2f}"); fact("FcRhoDtDn", SP["D3"]["d2n"], "{:.2f}")
CO = FCa["cosines"]
fact("FcCosDtDn", abs(CO["D3|d2n"][0]), "{:.2f}"); fact("FcCosDnK", abs(CO["d2n|K"][0]), "{:.2f}"); fact("FcCosVpnCD", abs(CO["dVpn|CD"][0]), "{:.2f}")
fact("FcCosKA", abs(CO["K|Abar"][0]), "{:.0f}")
dmax = max(abs(FCa["explained"][f][m] - FCb["explained"][f][m]) for f in OLDF + NEWF for m in MODS)
fact("FcEVEditionMax", dmax, "{:.2f}")
SYN = FCa["synthetic"]
fact("FcKinkDn", SYN["d2n"]["kink_max"], "{:.0f}"); fact("FcKinkDt", SYN["D3"]["kink_max"], "{:.0f}"); fact("FcKinkK", SYN["K"]["kink_max"], "{:.0f}")
fact("FcKinkA", SYN["Abar"]["kink_max"], "{:.0f}")

# ------------------------------------------------------------------ write
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
with open(a.out, "w") as f:
    f.write("% Auto-generated by scripts/make_v3_macros.py -- do not edit by hand.\n")
    for k, (s, _) in sorted(FACTS.items()):
        f.write(f"\\newcommand{{\\{k}}}{{{s}}}\n")
json.dump({"facts": {k: v for k, (_, v) in FACTS.items()}, "lists": LISTS}, open(a.json, "w"), indent=1, default=float)
print(f"{len(FACTS)} macros -> {a.out}; lists: {', '.join(LISTS)}")
