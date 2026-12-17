#!/usr/bin/env python3
"""
compare_editions.py -- what do new mass inputs change, and do they reveal new structure?

USAGE
  python3 -I scripts/compare_editions.py --old data/raw/2016_nubase2016.txt --old-label AME2016 \
      --new data/raw/2020_nubase_4.mas20.txt --new-label AME2020 --theory-dir data/raw --out results/compare_2016_2020
  # AME2026, once the file is available:
  python3 -I scripts/compare_editions.py --old data/raw/2020_nubase_4.mas20.txt --old-label AME2020 \
      --new data/raw/nubase_1.mas26 --new-label AME2026 --theory-dir data/raw --out results/compare_2020_2026

WHAT IT DOES
 1. Mass-table diff: newly measured nuclides (# -> measured), nuclides new to the table, and
    measured masses revised by more than 3 sigma(old) AND by at least REV_MIN_KEV = 0.5 keV
    (smaller shifts are far below every filter uncertainty and, for the very precise light
    masses, can be produced by the rounding of the printed tables alone).
 2. Every filter (D3, R^OES, K, Abar, G, C, C_Delta; neutrons and protons) on both editions.
    A filter value is "new information" when it is clean (all masses measured) in the new edition
    but was not in the old one.
 3. Systematics test ("new physics screen"): for each new-information filter value, the old edition
    gives the value AME's smooth systematics predicted, with its (large) # uncertainty.  The new
    measured value is compared with it: z_sys = (new - old) / sqrt(sigma_old^2 + sigma_new^2).  It is also compared with
    the four models (z_m with the model's chart rms as uncertainty).  A value that deviates from the
    systematics AND from all four models in the same direction is a candidate for structure that
    neither smooth extrapolation nor global models anticipated.
 4. Headline results of the paper recomputed on both editions (by running run_analysis.py twice)
    and tabulated side by side.
 5. Figures: where the new information is, and the systematics test.
OUTPUTS in --out: mass_diff.csv, filter_diff.csv, screen.csv, headline.json, summary.json,
                  fig_compare_map.{pdf,png}, fig_compare_screen.{pdf,png}
"""
import argparse, os, sys, json, math, subprocess
import numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from oes import data as D, filters as F, plotstyle as P   # noqa: E402
import matplotlib.pyplot as plt                          # noqa: E402

ap = argparse.ArgumentParser()
for k in ("old", "new", "old-label", "new-label", "theory-dir", "out"):
    ap.add_argument("--" + k, required=True)
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True)
OLD, NEW = D.read_any(a.old), D.read_any(a.new)
MODELS = {m: D.read_theory(os.path.join(a.theory_dir, f)) for m, f in D.THEORY_FILES.items()}
LO, LN = a.old_label, a.new_label
S = {"old": LO, "new": LN}

# ---------------------------------------------------------------- 1. mass diff
rows = []
for k in sorted(set(OLD) | set(NEW)):
    o, n = OLD.get(k), NEW.get(k)
    cat = ("new nuclide" if o is None else "removed" if n is None else
           "newly measured" if (o.extrapolated and not n.extrapolated) else
           "now extrapolated" if (not o.extrapolated and n.extrapolated) else
           "measured both" if not n.extrapolated else "extrapolated both")
    dme = (n.me - o.me) if (o and n) else np.nan
    z = dme / o.sigma if (o and n and o.sigma > 0) else np.nan
    rows.append(dict(Z=k[0], N=k[1], A=k[0] + k[1], category=cat, me_old=o.me if o else np.nan, sig_old=o.sigma if o else np.nan,
                     me_new=n.me if n else np.nan, sig_new=n.sigma if n else np.nan, dME=dme, z_old=z))
md = pd.DataFrame(rows)
md.to_csv(os.path.join(a.out, "mass_diff.csv"), index=False, float_format="%.4f")
S["mass_categories"] = md.category.value_counts().to_dict()
REV_MIN_KEV = 0.5
md["revised"] = (md.category == "measured both") & (md.z_old.abs() > 3) & (md.dME.abs() >= REV_MIN_KEV)
S["revised_min_keV"] = REV_MIN_KEV
S["revised_gt3sigma_tiny_excluded"] = int(((md.category == "measured both") & (md.z_old.abs() > 3) & (md.dME.abs() < REV_MIN_KEV)).sum())
rev = md[md.revised]
S["revised_gt3sigma"] = int(len(rev))
S["revised_top"] = rev.reindex(rev.z_old.abs().sort_values(ascending=False).index).head(12)[["Z", "N", "dME", "sig_old", "sig_new", "z_old"]].round(2).to_dict("records")

# ---------------------------------------------------------------- 2. filters on both
frows = []
for (Z, N) in sorted(NEW):
    for axis in ("n", "p"):
        for name, kf in F.FILTERS.items():
            if name == "R":
                continue
            k = kf(Z, N, axis)
            en = F.evaluate(NEW, Z, N, k)
            if en is None or Z < 8:
                continue
            eo = F.evaluate(OLD, Z, N, k)
            rec = dict(axis=axis, filt=name, Z=Z, N=N, A=Z + N, new=en[0], sig_new=en[1], clean_new=en[2],
                       old=eo[0] if eo else np.nan, sig_old=eo[1] if eo else np.nan, clean_old=eo[2] if eo else False)
            for m, t in MODELS.items():
                mv = F.evaluate(t, Z, N, k); rec[m] = mv[0] if mv else np.nan
            frows.append(rec)
fd = pd.DataFrame(frows)
fd["new_info"] = fd.clean_new & ~fd.clean_old
fd["delta"] = fd.new - fd.old
fd.to_csv(os.path.join(a.out, "filter_diff.csv"), index=False, float_format="%.4f")
S["new_info_counts"] = fd[fd.new_info].groupby(["axis", "filt"]).size().to_dict()
S["new_info_counts"] = {f"{k[0]}:{k[1]}": int(v) for k, v in S["new_info_counts"].items()}
both = fd[fd.clean_new & fd.clean_old & (fd.filt == "Roes")]
S["Roes_changed_gt3sigma_both_clean"] = int((both.delta.abs() > 3 * np.sqrt(both.sig_old ** 2 + both.sig_new ** 2)).sum())

# ---------------------------------------------------------------- 3. new-physics screen
# model uncertainty = chart rms of the model residual of that filter (computed on the new edition)
mrms = {}
for (ax, f), g in fd[fd.clean_new].groupby(["axis", "filt"]):
    for m in MODELS:
        gg = g.dropna(subset=[m])
        mrms[(ax, f, m)] = float(np.sqrt(np.mean((gg.new - gg[m]) ** 2))) if len(gg) else np.nan
scr = []
for r in fd[fd.new_info & fd.filt.isin(["Roes", "G", "C", "CD", "Abar", "K"])].itertuples():
    if not (r.sig_old > 0) or np.isnan(r.old):
        continue
    zsys = (r.new - r.old) / math.sqrt(r.sig_old ** 2 + r.sig_new ** 2)
    zm = {m: (r.new - getattr(r, m.replace("-", "_"), np.nan)) / math.sqrt(r.sig_new ** 2 + mrms[(r.axis, r.filt, m)] ** 2)
          for m in MODELS if not np.isnan(fd.at[r.Index, m])}
    zm = {m: (r.new - fd.at[r.Index, m]) / math.sqrt(r.sig_new ** 2 + mrms[(r.axis, r.filt, m)] ** 2) for m in MODELS if not np.isnan(fd.at[r.Index, m])}
    allm = len(zm) == 4 and (all(z > 0 for z in zm.values()) or all(z < 0 for z in zm.values()))
    scr.append(dict(axis=r.axis, filt=r.filt, Z=r.Z, N=r.N, A=r.A, new=r.new, sig_new=r.sig_new, old_systematics=r.old,
                    sig_old=r.sig_old, z_sys=zsys, models_same_sign=allm, zmin_models=min(abs(z) for z in zm.values()) if zm else np.nan,
                    **{"z_" + m: v for m, v in zm.items()}))
sc = pd.DataFrame(scr)
if len(sc):
    sc["candidate"] = (sc.z_sys.abs() > 2) & sc.models_same_sign & (sc.zmin_models > 1)
    sc = sc.sort_values("z_sys", key=lambda s: -s.abs())
sc.to_csv(os.path.join(a.out, "screen.csv"), index=False, float_format="%.3f")
S["screen_n"] = int(len(sc))
S["screen_sys_gt2"] = int((sc.z_sys.abs() > 2).sum()) if len(sc) else 0
S["screen_sys_gt3"] = int((sc.z_sys.abs() > 3).sum()) if len(sc) else 0
S["candidates"] = sc[sc.candidate].head(20).round(2).to_dict("records") if len(sc) else []
S["screen_top_sys"] = sc.head(15).round(2).to_dict("records") if len(sc) else []
S["screen_mean_abs_zsys"] = float(sc.z_sys.abs().mean()) if len(sc) else None

# ---------------------------------------------------------------- 4. headline results on both editions
here = os.path.dirname(__file__)
heads = {}
for lab, f in ((LO, a.old), (LN, a.new)):
    od = os.path.join(a.out, "run_" + lab)
    subprocess.run([sys.executable, "-I", os.path.join(here, "run_analysis.py"), "--mass", f, "--theory-dir", a.theory_dir,
                    "--out", od, "--edition", lab, "--nboot", "1000"], check=True, stdout=subprocess.DEVNULL)
    r = json.load(open(os.path.join(od, "results.json")))
    ev = {f"{x['axis']}:{x['filt']}:{x['model']}": round(x["explained"], 3) for x in r["model_rms"] if x["model"] != "Experiment" and x["filt"] in ("K", "Roes", "C")}
    heads[lab] = dict(n_gs=r["counts"]["n_gs"], n_meas=r["counts"]["n_gs_measured"], n_R_clean_n=r["counts"]["n_R_clean_n"],
                      n_R_clean_p=r["counts"]["n_R_clean_p"],
                      post_closure={("N" if p["axis"] == "n" else "Z") + str(p["M"]): [round(p["mean"], 1), round(p["lo68"], 1), round(p["hi68"], 1), p["n"]] for p in r["post_closure"]},
                      explained=ev, spearman_KA_n=round(r["corr_K_Abar_n"]["spearman"], 3),
                      n_consensus_z2=r["n_consensus_z2"], smooth_vs_obs_n=[round(r["pairing_law"]["n_smooth_gradient_mean"], 1), round(r["pairing_law"]["n_observed_gradient_mean"], 1)],
                      CD={f"{lab2}{rec['N']}": round(rec["CD"], 1) for lab2 in ("Sb", "Bi") for rec in r["odd_nucleon_examples"][lab2]})
json.dump(heads, open(os.path.join(a.out, "headline.json"), "w"), indent=1)
S["headline"] = heads
json.dump(S, open(os.path.join(a.out, "summary.json"), "w"), indent=1, default=str)

# ---------------------------------------------------------------- 5. figures
P.use_style()
fig, axs = plt.subplots(1, 2, figsize=(P.WIDTH_FULL, 3.0))
ax = axs[0]
bg = set(NEW)
cats = {"newly measured": P.OKABE["red"], "new nuclide": P.OKABE["orange"]}
P.chart_map(ax, zip(md[md.category == "measured both"].N, md[md.category == "measured both"].Z, np.zeros((md.category == "measured both").sum())),
            1, cmap=__import__("matplotlib.colors", fromlist=["ListedColormap"]).ListedColormap(["#C9D3DD"]), background=bg)
for c, col in cats.items():
    d = md[md.category == c]
    ax.scatter(d.N, d.Z, s=4, color=col, marker="s", lw=0, label=f"{c} ({len(d)})", zorder=5)
d = md[md.revised]
ax.scatter(d.N, d.Z, s=10, facecolor="none", edgecolor="black", lw=0.6, label=f"revised >3$\\sigma$ ({len(d)})", zorder=6)
ax.legend(fontsize=6, loc="upper left", markerscale=2)
ax.set_title(f"(a) mass inputs: {LO} $\\to$ {LN}", loc="left", fontsize=8)
ax.set_xlim(-1, 160); ax.set_ylim(-1, 112)
ax = axs[1]
if len(sc):
    for f_, mk in (("Roes", "o"), ("C", "s"), ("G", "^")):
        d = sc[sc.filt == f_]
        ax.scatter(d.A, d.z_sys, s=9, marker=mk, alpha=0.6, label=f"{f_} ({len(d)})")
    cd = sc[sc.candidate]
    ax.scatter(cd.A, cd.z_sys, s=40, facecolor="none", edgecolor="black", lw=0.8, label=f"also missed by all models ({len(cd)})")
    for y in (-2, 2):
        ax.axhline(y, color="0.5", lw=0.5, ls="--")
    ax.set_xlabel("mass number $A$"); ax.set_ylabel(f"$z_{{\\rm sys}}$ = (new $-$ {LO} systematics)/$\\sigma$")
    ax.legend(fontsize=6, loc="upper right")
ax.set_title(f"(b) new measured filter values vs {LO} systematics", loc="left", fontsize=8)
fig.tight_layout()
P.save(fig, os.path.join(a.out, "fig_compare"))
print(json.dumps({k: v for k, v in S.items() if k not in ("headline", "screen_top_sys")}, indent=1, default=str))
print(json.dumps(heads, indent=1))
