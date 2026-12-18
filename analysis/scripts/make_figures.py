#!/usr/bin/env python3
"""
make_figures.py -- every figure of the paper, from results/ produced by run_analysis.py,
diag_KA.py and compare_editions.py.  English or Chinese labels (--lang en|zh).

USAGE
    python3 -I scripts/make_figures.py --results results --out figures            # English
    python3 -I scripts/make_figures.py --results results --out figures_zh --lang zh  # Chinese
    python3 -I scripts/make_figures.py --results results --out figures --only fig9   # one figure

Each figure is written as <out>/figN_<name>.pdf (vector, fonts embedded) and .png (300 dpi).
Every visible string passes through T(), which looks it up in scripts/figure_text.py; a string
missing from the dictionary is shown in English (mathematical symbols are never translated).

Figures (file -> content)
  fig1_kernels                 kernel weights; frequency response |H(k)|
  fig2_maps_neutron            R_n^OES, K_n, Abar_n, C_n on the chart
  fig3_maps_proton             the same for protons
  fig4_post_closure            post-closure mean R^OES, CIs, parity split, models
  fig5_models                  explained variance per filter and model; residual rms vs A
  fig6_pairing_law             D3 vs A by parity with smooth-law fits
  fig7_consensus               windows missed by all models in the same direction
  fig8_chains                  D3, R^OES, C above 132Sn and 208Pb
  fig9_K_vs_Abar               K-Abar association with its three tests (subsets, null, models)
  fig10_odd_nucleon_quenching  C_Delta vs distance past closure
  fig11_editions               AME2016 -> AME2020: new inputs, systematics screen, stability
"""
import re, argparse, os, sys, json, math
import numpy as np
import pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from oes import plotstyle as P, filters as F   # noqa: E402
import matplotlib.pyplot as plt               # noqa: E402
from matplotlib.colors import ListedColormap  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--results", required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--only", default=None)
ap.add_argument("--lang", default="en", choices=["en", "zh"])
ap.add_argument("--compare", default="results/compare_2016_2020")
args = ap.parse_args()
sys.path.insert(0, os.path.dirname(__file__))
from figure_text import T as _T   # noqa: E402
T = (lambda s: _T(s, args.lang))
os.makedirs(args.out, exist_ok=True)
P.use_style()
if args.lang == "zh":
    import matplotlib
    # CJK font FIRST: non-math text inside $...$ strings is drawn with the default (first) family
    matplotlib.rcParams["font.family"] = ["Noto Sans CJK JP", "DejaVu Sans"]
    matplotlib.rcParams["axes.unicode_minus"] = True   # U+2212 falls back to DejaVu Sans if missing
    # text inside $...$ strings is drawn by mathtext: give it a CJK-capable roman font, keep DejaVu italics
    matplotlib.rcParams.update({"mathtext.fontset": "custom", "mathtext.rm": "Noto Sans CJK JP",
                                "mathtext.it": "DejaVu Sans:italic", "mathtext.bf": "DejaVu Sans:bold",
                                "mathtext.sf": "Noto Sans CJK JP", "mathtext.fallback": "stixsans"})
df = pd.read_csv(os.path.join(args.results, "filters_long.csv"))
R = json.load(open(os.path.join(args.results, "results.json")))
MODELS = ["WS4", "HFB-27", "FRDM-2012", "BSkG4"]
ED = R.get("edition", "AME2020")
allnuc = set(zip(df.N, df.Z))
GREYBLUE = ListedColormap(["#C9D3DD"])


def clean(filt, axis):
    return df[(df.filt == filt) & (df.axis == axis) & (df.clean)]


def out(name):
    return os.path.join(args.out, name)


# ---------------------------------------------------------------------------------
def fig1():
    kern = {"$\\Delta^{(3)}$ (" + T("odd") + " $N$)": {k[1]: w for k, w in F.k_D3(0, 85, "n").items()},
            "$R_n$": {k[1]: w for k, w in F.k_R(0, 85, "n").items()},
            "$K$": {k[1]: w for k, w in F.k_K(0, 85, "n").items()},
            "$\\bar A$ (" + T("odd") + " $N$)": {k[1]: w for k, w in F.k_Abar(0, 85, "n").items()},
            "$G_{\\rm OES}$ (" + T("odd") + " $N_0$)": {k[1]: w for k, w in F.k_G(0, 85, "n").items()}}
    cols = [P.OKABE[c] for c in ("grey", "blue", "orange", "green", "purple")]
    fig, axs = plt.subplots(1, 2, figsize=(P.WIDTH_FULL, 2.6), gridspec_kw=dict(width_ratios=[1.15, 1]))
    ax = axs[0]; nk = len(kern); width = 0.15
    for i, ((lab, k), c) in enumerate(zip(kern.items(), cols)):
        js = np.array(sorted(k)); ws = np.array([k[j] for j in js]); x = js + (i - (nk - 1) / 2) * width
        ax.vlines(x, 0, ws, color=c, lw=1.6); ax.plot(x, ws, "o", color=c, ms=2.8, label=lab)
    ax.axhline(0, color="0.3", lw=0.5)
    ax.set_xticks(range(-3, 5)); ax.set_xticklabels([f"$N{j:+d}$" if j else "$N$" for j in range(-3, 5)], fontsize=7)
    ax.set_ylabel(T("weight") + " $w_j$ " + T("on") + " ME$(N+j)$")
    ax.set_ylim(-1.45, 1.45); P.panel_label(ax, "(a)")
    ax = axs[1]; ks = np.geomspace(0.01, 0.995*math.pi, 900)
    for (lab, k), c in zip(kern.items(), cols):
        ax.plot(ks / math.pi, [F.frequency_response(k, x) for x in ks], color=c, label=lab)
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set_ylim(1e-11, 12); ax.set_xlim(0.0026, 1.2)
    ax.set_xlabel(T("wavenumber") + " $k/\\pi$"); ax.set_ylabel("$|H(k)|$")
    ax.axvline(1, color="0.5", lw=0.5, ls=":")
    ax.text(0.9, 5e-10, T("$k=\\pi$: pure\nodd–even\npattern"), fontsize=6, ha="right", va="bottom", color="0.35")
    # slope guides: k^2 above all curves (upper left), k^3 below all curves (lower middle)
    for slope, x0, y0, x1, lab, ha, tx in ((2, 0.0045, 4e-3, 0.027, "$\\propto k^2$", "left", "end"),
                                         (3, 0.06, 1.6e-8, 0.30, "$\\propto k^3$", "right", "start")):
        xx = np.array([x0, x1]); yy = y0 * (xx / x0) ** slope
        ax.plot(xx, yy, color="0.4", lw=0.6, ls="--", gid="layout-ok")
        if tx == "end":
            ax.text(x1 * 1.12, yy[1], lab, fontsize=6.5, color="0.3", va="center", ha="left")
        else:
            ax.text(x0 / 1.12, yy[0] * 1.4, lab, fontsize=6.5, color="0.3", va="center", ha="right")
    P.panel_label(ax, "(b)")
    h, l = axs[1].get_legend_handles_labels()
    fig.legend(h, l, ncol=5, loc="upper center", bbox_to_anchor=(0.5, 1.0), fontsize=6.6, handlelength=1.5,
               handletextpad=0.4, columnspacing=1.4)
    fig.tight_layout(w_pad=1.2, rect=(0, 0, 1, 0.9)); P.save(fig, out("fig1_kernels"))


def maps(axis, stem):
    lab = "n" if axis == "n" else "p"; x_ = "N" if axis == "n" else "Z"
    specs = [("Roes", f"$R_{lab}^{{\\rm OES}}=\\Delta^{{(3)}}_{lab}({x_})-\\Delta^{{(3)}}_{lab}({x_}-2)$", 600),
             ("K", f"$K_{lab}$: " + T("shell-gap difference"), 1500),
             ("Abar", f"$\\bar A_{lab}$: " + T("OES increment"), 400),
             ("C", f"$C_{lab}$: " + T("odd-proton contrast" if axis == "n" else "odd-neutron contrast"), 400)]
    fig, axs = plt.subplots(2, 2, figsize=(P.WIDTH_FULL, 5.15))
    for ax, (filt, title, vlim), pl in zip(axs.flat, specs, "abcd"):
        d = clean(filt, axis)
        x = d.N + (0.5 if (filt in ("K", "Abar") and axis == "n") else 0)
        y = d.Z + (0.5 if (filt in ("K", "Abar") and axis == "p") else 0)
        mesh = P.chart_map(ax, zip(x, y, d.value), vlim, background=allnuc)
        ax.set_xlabel(T("Neutron number") + " $N$"); ax.set_ylabel(T("Proton number") + " $Z$")
        ax.set_xlim(-1, max(160, x.max()+2)); ax.set_ylim(-1, max(112, y.max()+2)); ax.set_title(title, loc="left", fontsize=7.8)
        cb = fig.colorbar(mesh, ax=ax, fraction=0.035, pad=0.06, extend="both"); cb.set_label("keV", fontsize=7); cb.ax.tick_params(labelsize=6.5)
        P.panel_label(ax, f"({pl})", x=0.02, y=0.96); ax.tick_params(labelsize=6.8)
    fig.text(0.5, 0.005, ED + T(", measured masses only; grey: nuclides in the table but filter undefined or uses an extrapolated mass. Dashed lines: magic numbers."),
             ha="center", fontsize=6.3, color="0.3")
    fig.tight_layout(h_pad=0.6, w_pad=0.6, rect=(0, 0.015, 1, 1)); P.save(fig, out(stem))


def fig4():
    post = pd.DataFrame(R["post_closure"])
    fig, ax = plt.subplots(figsize=(P.WIDTH_FULL, 2.9)); xs = np.arange(len(post))
    labels = [("$N$" if a == "n" else "$Z$") + f"$={m}$" for a, m in zip(post.axis, post.M)]
    ax.axhspan(R["rest_n"]["lo68"], R["rest_n"]["hi68"], xmin=0, xmax=4 / 7, color=P.OKABE["sky"], alpha=0.25, lw=0)
    ax.axhspan(R["rest_p"]["lo68"], R["rest_p"]["hi68"], xmin=4 / 7, xmax=1, color=P.OKABE["sky"], alpha=0.25, lw=0)
    ax.axhline(0, color="0.3", lw=0.5)
    off = {"all": -0.22, "odd": -0.08, "even": 0.06}
    for key, mk, col, lab in (("all", "o", "black", "all (mean)"), ("odd", "s", "0.45", "odd parity"), ("even", "D", "0.45", "even parity")):
        mean = post["mean"] if key == "all" else post[f"{key}_mean"]
        lo = post["lo68"] if key == "all" else post[f"{key}_lo68"]; hi = post["hi68"] if key == "all" else post[f"{key}_hi68"]
        ax.errorbar(xs + off[key], mean, yerr=[mean - lo, hi - mean], fmt=mk, color=col, ms=4, lw=1.4,
                    mfc="white" if key == "even" else col, mew=1.0, capsize=0, label=T("exp. " + lab), zorder=4)
        if key == "all":
            ax.errorbar(xs + off[key], mean, yerr=[mean - post.lo95, post.hi95 - mean], fmt="none", color=col, lw=0.6, zorder=3)
    for i, m in enumerate(MODELS):
        ax.plot(xs + 0.17 + 0.05 * i, post[m], marker="_", ms=9, mew=1.6, ls="none", color=P.MODEL_COLORS[m], label=m)
    # mark the closure whose sign is window-dependent (fact-check C2)
    i126 = [i for i, (a_, m_) in enumerate(zip(post.axis, post.M)) if a_ == "n" and m_ == 126]
    for i in i126:
        ax.text(i - 0.22, post["hi68"][i] + 32, T("sign depends\non window"), fontsize=6.2, ha="center", va="bottom", color=P.OKABE["red"])
    ax.set_xticks(xs); ax.set_xticklabels(labels)
    ax.set_ylabel(T("mean") + " $R^{\\rm OES}$ " + T("over") + " $M+3\\ldots M+6$ (keV)")
    ax.axvline(3.5, color="0.6", lw=0.5)
    ax.text(1.5, 0.97, T("neutrons beyond") + " $N=M$", transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=7)
    ax.text(5.0, 0.97, T("protons beyond") + " $Z=M$", transform=ax.get_xaxis_transform(), ha="center", va="top", fontsize=7)
    from matplotlib.patches import Patch
    h, l = ax.get_legend_handles_labels()
    h.append(Patch(color=P.OKABE["sky"], alpha=0.35, lw=0)); l.append(T("rest of chart (68% band)"))
    ax.legend(h, l, ncol=5, fontsize=6.3, loc="lower left", bbox_to_anchor=(0, 1.0), handletextpad=0.3, columnspacing=1.0)
    ax.set_ylim(-140, 240); fig.tight_layout(); P.save(fig, out("fig4_post_closure"))


def fig5():
    mr = pd.DataFrame(R["model_rms"])
    fig, axs = plt.subplots(1, 2, figsize=(P.WIDTH_FULL, 2.75), gridspec_kw=dict(width_ratios=[1.25, 1]))
    ax = axs[0]; filts = ["K", "G", "Roes", "Abar", "C"]
    names = {"K": "$K$", "G": "$G_{\\rm OES}$", "Roes": "$R^{\\rm OES}$", "Abar": "$\\bar A$", "C": "$C$"}
    for axis in ("n", "p"):
        for i, m in enumerate(MODELS):
            sub = mr[(mr.axis == axis) & (mr.model == m)].set_index("filt").loc[filts]
            x = np.arange(len(filts)) + (i - 1.5) * 0.19
            if axis == "p":
                ax.plot(x, sub.explained, "_", color=P.MODEL_COLORS[m], ms=6, mew=1.2, zorder=5); continue
            ax.bar(x, sub.explained, width=0.17, color=P.MODEL_COLORS[m], alpha=0.85, label=m, zorder=3)
            ax.errorbar(x, sub.explained, yerr=[sub.explained - sub.ev_lo68, sub.ev_hi68 - sub.explained], fmt="none", color="0.15", lw=0.6, zorder=4)
    ax.axhline(0, color="0.2", lw=0.6); ax.set_xticks(range(len(filts))); ax.set_xticklabels([names[f] for f in filts])
    ax.set_ylabel(T("explained variance")); ax.set_ylim(-3.2, 1.05); ax.axhspan(-3.2, 0, color="0.93", zorder=0, lw=0)
    ax.text(0.015, 0.03, T("shaded: worse than predicting zero\nbars: neutrons, 68% chain-bootstrap CI;  dashes: protons"),
            transform=ax.transAxes, ha="left", va="bottom", fontsize=6, color="0.3")
    ax.legend(ncol=4, fontsize=6.3, loc="lower left", bbox_to_anchor=(0, 1.0), handletextpad=0.3, columnspacing=0.8)
    P.panel_label(ax, "(a)", x=-0.12, y=1.12)
    ax = axs[1]; bins = R["model_rms_vs_A_bins"]; xb = np.arange(len(bins))
    ax.plot(xb, R["model_rms_vs_A"]["Experiment"], "-", color="black", lw=1.6, label=T("experiment (rms of signal)"))
    for m in MODELS:
        ax.plot(xb, R["model_rms_vs_A"][m], "o-", color=P.MODEL_COLORS[m], ms=3, lw=0.9, label=f"{m} " + T("residual"))
    ax.set_xticks(xb); ax.set_xticklabels(bins, rotation=35, fontsize=6.5)
    ax.set_xlabel(T("mass number") + " $A$"); ax.set_ylabel("rms $R_n^{\\rm OES}$ (keV)")
    ax.legend(fontsize=6, loc="upper right", ncol=1, handlelength=1.6); ax.set_ylim(0, 640)
    P.panel_label(ax, "(b)", x=-0.17, y=1.12); fig.tight_layout(w_pad=1.0); P.save(fig, out("fig5_models"))


def fig6():
    fig, axs = plt.subplots(1, 2, figsize=(P.WIDTH_FULL, 2.7), sharey=True)
    law = lambda A, I, p: p["c"] * A ** (-p["alpha"]) * (1 - p["beta"] * I ** 2)
    for ax, axis, pl in ((axs[0], "n", "(a) " + T("neutrons") + ", $\\Delta^{(3)}_n$"), (axs[1], "p", "(b) " + T("protons") + ", $\\Delta^{(3)}_p$")):
        d = clean("D3", axis); d = d[d.A >= 40]; pos = d.N if axis == "n" else d.Z
        near = np.array([any(abs(x - m) <= 2 for m in (2, 8, 20, 28, 50, 82, 126)) for x in pos])
        d = d[~near & (np.abs(d.N - d.Z) >= 4).values]; pos = d.N if axis == "n" else d.Z
        Imed = float(np.median((d.N - d.Z) / d.A))
        for par, col, mk in ((1, P.OKABE["orange"], "s"), (0, P.OKABE["blue"], "o")):
            dd = d[(pos % 2) == par]
            ax.scatter(dd.A, dd.value / 1000, s=3, color=col, alpha=0.35, lw=0, marker=mk, rasterized=True)
            p = R["pairing_law"][f"{axis}_{'odd' if par else 'even'}"]; Ag = np.linspace(40, 260, 200)
            if "band" in p:   # 95% chain-bootstrap band of the fitted curve (200 refits on resampled chains)
                ax.fill_between(np.array(p["band"]["A"]), np.array(p["band"]["lo95"]) / 1000, np.array(p["band"]["hi95"]) / 1000,
                                color=col, alpha=0.3, lw=0, zorder=3)
            ax.plot(Ag, law(Ag, Imed, p) / 1000, color=col, lw=1.4, zorder=4,
                    label=T("odd" if par else "even") + f": ${p['c']/1000:.1f}\\,A^{{-{p['alpha']:.2f}}}(1-{p['beta']:.1f}I^2)$ MeV")
        ax.set_xlabel(T("mass number") + " $A$"); ax.set_ylim(0, 3.0); ax.set_xlim(38, 262)
        ax.set_title(pl, loc="left", fontsize=8)
        ax.legend(fontsize=6.2, loc="upper right", title=T("curves at median") + f" $I={Imed:.2f}$; " + T("bands: 95%"), title_fontsize=6.2)
    axs[0].set_ylabel("$\\Delta^{(3)}$ (MeV)"); fig.tight_layout(w_pad=0.6); P.save(fig, out("fig6_pairing_law"))


def fig7():
    an = pd.read_csv(os.path.join(args.results, "anomalies_G.csv")); an = an[an.axis == "n"].head(30)
    base = clean("G", "n")
    fig, ax = plt.subplots(figsize=(P.WIDTH_FULL, 3.6))
    P.chart_map(ax, zip(base.N + 1.5, base.Z, np.zeros(len(base))), 1, cmap=GREYBLUE, background=allnuc)
    sc = ax.scatter(an.N + 1.5, an.Z, c=an.zmin, s=8 + 10 * an.zmin, cmap="viridis", vmin=1.0, vmax=2.0, edgecolor="black", linewidths=0.3, zorder=5)
    cb = fig.colorbar(sc, ax=ax, fraction=0.022, pad=0.05); cb.set_label(T("smallest |z| over 4 models"), fontsize=7)
    ax.text(0.99, 0.02, T("blue-grey: windows built from measured masses\nlight grey: rest of the table"), transform=ax.transAxes, ha="right", va="bottom", fontsize=6, color="0.3")
    ax.set_xlim(10, 160); ax.set_ylim(8, 105)
    n2 = sum(1 for t_ in R["anomalies_top"] if t_["axis"] == "n" and t_["zmin"] > 2)   # computed, never typed
    ax.set_title(T("Same-direction misses of $G_{\\rm OES}$ by all four models: 30 strongest of") + f" {R['n_windows_n']} " + T("windows;") + f" {n2} " + T("with min$|z|>2$"),
                 fontsize=7.5, loc="left", pad=14)
    ax.set_xlabel(T("window centre") + " $N_0+3/2$"); ax.set_ylabel(T("Proton number") + " $Z$")
    fig.tight_layout()
    # the six strongest windows are labelled after the layout is final (collision-aware placement)
    P.place_labels(ax, [(t.N + 1.5, t.Z, f"{P.ELEMENTS[int(t.Z)]} $N$={int(t.N)}–{int(t.N) + 3}") for _, t in an.head(6).iterrows()],
                   fontsize=6.5, radii=(5, 9, 14, 20, 26))
    P.save(fig, out("fig7_consensus"))


def fig8():
    ch = pd.read_csv(os.path.join(args.results, "chains.csv"))
    fig, axs = plt.subplots(3, 2, figsize=(P.WIDTH_FULL, 5.6), sharex="col")
    regions = [((50, 51, 52), (78, 91), 82), ((82, 83, 84, 85), (122, 135), 126)]
    style = {50: ("o", P.OKABE["grey"]), 51: ("s", P.OKABE["blue"]), 52: ("^", P.OKABE["red"]), 82: ("o", P.OKABE["grey"]),
             83: ("s", P.OKABE["blue"]), 84: ("v", P.OKABE["green"]), 85: ("^", P.OKABE["red"])}
    el = {50: "Sn", 51: "Sb", 52: "Te", 82: "Pb", 83: "Bi", 84: "Po", 85: "At"}
    rows = [("D3", "$\\Delta^{(3)}_n$ (keV)", (-200, 1900)), ("Roes", "$R_n^{\\rm OES}$ (keV)", (-490, 460)), ("C", "$C_n$ (keV)", (-490, 460))]
    for ci, (Zs, nr, M) in enumerate(regions):
        for ri, (filt, ylab, yl) in enumerate(rows):
            ax = axs[ri, ci]
            for Z in Zs:
                if filt == "C" and Z % 2 == 0: continue
                d = ch[(ch.Z == Z) & (ch.filt == filt) & ch.N.between(*nr)]; mk, col = style[Z]
                dm = d[d.measured]; dx = d[~d.measured]
                ax.errorbar(dm.N, dm.value, yerr=dm.sigma, fmt=mk, color=col, ms=3.6, lw=0.7, label=el[Z])
                ax.plot(dx.N, dx.value, mk, color=col, mfc="white", ms=3.6, mew=0.8)
            ax.axvline(M + 0.5, color="0.6", lw=0.5, ls=":"); ax.axhline(0, color="0.4", lw=0.4); ax.set_ylim(*yl)
            if ci == 0: ax.set_ylabel(ylab)
            if ri == 0: ax.set_title((T("above") + " $^{132}$Sn" if M == 82 else T("above") + " $^{208}$Pb") + f" ({ED})", fontsize=8, loc="left")
            if ri == 2: ax.set_xlabel(T("Neutron number") + " $N$")
            ax.legend(fontsize=6.2, loc="upper right", ncol=4, handletextpad=0.2, columnspacing=0.6)
            P.panel_label(ax, "(" + "abcdef"[2 * ri + ci] + ")")
            cl = ch[ch.Z.isin(Zs) & (ch.filt == filt) & ch.N.between(*nr)]
            nclip = int(((cl.value > yl[1]) | (cl.value < yl[0])).sum())
            if nclip:   # draw off-scale points as edge arrows and say how many there are
                for Z in Zs:
                    c2 = cl[cl.Z == Z]; mk, col = style[Z]
                    for v_, n_ in zip(c2.value, c2.N):
                        if v_ > yl[1] or v_ < yl[0]:
                            yy = yl[1] - 0.035 * (yl[1] - yl[0]) if v_ > yl[1] else yl[0] + 0.035 * (yl[1] - yl[0])
                            ax.plot(n_, yy, "^" if v_ > yl[1] else "v", color=col, ms=3.2, mew=0, alpha=0.8)
                ax.set_title(f"{nclip} " + T("off-scale") + " (▲▼)", loc="right", fontsize=6.2, color="0.4", pad=2)
                if False: ax.text(0.98, 0.035, "", transform=ax.transAxes,
                        fontsize=6.2, color="0.4", ha="right")
    fig.text(0.5, 0.0, T("filled: all masses measured (error bars smaller than symbols where not visible); open: uses at least one extrapolated (#) mass, uncertainty 100-700 keV, bars omitted. $C_n$ for odd $Z$ only."),
             ha="center", fontsize=6.0, color="0.3")
    fig.tight_layout(h_pad=0.3, w_pad=0.8, rect=(0, 0.015, 1, 1)); P.save(fig, out("fig8_chains"))


def fig9():
    """(a) K vs Abar with Theil-Sen line, shape-transition points highlighted; (b) chain-shift null
    distribution vs observed; (c) Spearman by subset and in the four models."""
    DG = json.load(open(os.path.join(args.results, "diag_KA.json")))
    c = R["corr_K_Abar_n"]
    k = clean("K", "n").set_index(["Z", "N"]).value; a = clean("Abar", "n").set_index(["Z", "N"]).value
    j = pd.concat([k, a], axis=1, keys=["K", "Abar"]).dropna().reset_index()
    j = j[(j.Z + j.N >= 40) & np.array([all(abs(n + 0.5 - m) > 3 for m in (2, 8, 20, 28, 50, 82, 126)) for n in j.N])]
    tr = ((j.N.between(56, 62) & j.Z.between(36, 42)) | (j.N.between(86, 94) & j.Z.between(58, 66)))
    fig, axs = plt.subplots(1, 3, figsize=(P.WIDTH_FULL, 3.25), gridspec_kw=dict(width_ratios=[1.2, 0.9, 1.0]))
    ax = axs[0]
    # plotted range: 99.5th percentile of |K| and |Abar| (rounded up); values beyond it are counted in the legend
    xl = max(300.0, float(np.ceil(np.percentile(np.abs(j.K), 99.5) / 100) * 100))
    yl = max(200.0, float(np.ceil(np.percentile(np.abs(j.Abar), 99.5) / 50) * 50))
    nout = int(((j.K.abs() > xl) | (j.Abar.abs() > yl)).sum())
    ax.hexbin(j.K[~tr], j.Abar[~tr], gridsize=30, extent=(-xl, xl, -yl, yl), bins="log", cmap="Greys", mincnt=1, lw=0.1)
    ax.scatter(j.K[tr], j.Abar[tr], s=5, color=P.OKABE["orange"], lw=0, label=T("shape-transition regions") + f" ($n$={int(tr.sum())})", zorder=4)
    FT = DG["fit"]; bx = np.array(FT["band"]["x"])
    ax.fill_between(bx, FT["band"]["lo95"], FT["band"]["hi95"], color=P.OKABE["blue"], alpha=0.25, lw=0, zorder=3)
    lo_, hi_ = FT["slope_ci95"]
    ax.plot(bx, FT["theil_intercept"] + FT["theil_slope"] * bx, color=P.OKABE["blue"], lw=1.3, zorder=4,
            label=(T("Theil–Sen fit") + ", " + T("slope") + f" {FT['theil_slope']:.2f} [{lo_:.2f}, {hi_:.2f}]").replace("-", "−"))
    bn = FT["bins"]; bm = np.array(bn["A_median"])
    ax.errorbar(bn["K_median"], bm, yerr=[bm - np.array(bn["lo68"]), np.array(bn["hi68"]) - bm], fmt="D", ms=3.2, color="black",
                mfc="white", mew=0.9, lw=0.9, capsize=1.5, zorder=6, label=T("median") + " $\\bar A_n$ " + T("in 10 equal-count $K_n$ bins (68%)"))
    ax.axhline(0, color="0.5", lw=0.4); ax.axvline(0, color="0.5", lw=0.4)
    ax.set_xlim(-xl, xl); ax.set_ylim(-yl, yl)
    if nout:
        ax.plot([], [], " ", label=f"{nout} " + T("values outside the plotted range"))
    ax.set_xlabel("$K_n$ (keV)"); ax.set_ylabel("$\\bar A_n$ (keV)")
    ax.legend(fontsize=6.0, loc="upper left", bbox_to_anchor=(-0.02, -0.22), handletextpad=0.3, borderaxespad=0)
    rlo, rhi = DG["fit"]["rho_ci95"]
    ax.set_title("(a) $\\rho_{\\rm S}$ = " + f"{DG['all']['rho']:.2f} [{rlo:.2f}, {rhi:.2f}] (95%), ".replace("-", "−") + f"$n$={DG['all']['n']}", loc="left", fontsize=7.3)
    ax = axs[1]
    null = DG["chain_shift_null"]
    xs = np.linspace(-0.4, 0.15, 300)
    ax.fill_between(xs, np.exp(-0.5 * ((xs - null["mean"]) / null["sd"]) ** 2), color="0.75", lw=0, label=T("chain-shift null"))
    ax.axvline(DG["all"]["rho"], color=P.OKABE["red"], lw=1.4, label=T("observed"))
    ax.axvspan(DG["synthetic_independent"]["mean"] - DG["synthetic_independent"]["sd"], DG["synthetic_independent"]["mean"] + DG["synthetic_independent"]["sd"],
               color=P.OKABE["sky"], alpha=0.3, lw=0, label=T("synthetic, no link (±1σ)"))
    ax.set_yticks([]); ax.set_xlabel(T("Spearman") + " $\\rho$"); ax.set_xlim(-0.4, 0.15)
    ax.set_title("(b) " + T("null tests") + f": $z={null['z']:.0f}$", loc="left", fontsize=7.5)
    ax.set_ylabel(T("relative frequency"), fontsize=7)
    ax.legend(fontsize=6.2, loc="upper center", bbox_to_anchor=(0.5, -0.24), handletextpad=0.4)
    ax = axs[2]
    items = [(T("all"), DG["all"]["rho"], "black"), (T("N even").replace("N", "$N$"), DG["by_parity"]["N even (pos N+1/2)"]["rho"], "0.4"),
             (T("N odd").replace("N", "$N$"), DG["by_parity"]["N odd"]["rho"], "0.4")]
    items += [(lab.replace("A ", "$A$ "), v["rho"], "0.6") for lab, v in DG["by_A"].items()]
    items += [(T("transitional"), DG["transitional"]["rho"], P.OKABE["orange"]), (T("without transitional"), DG["without_transitional"]["rho"], "0.4")]
    items += [(m, DG["models"][m]["rho"], P.MODEL_COLORS[m]) for m in MODELS]
    yy = np.arange(len(items))[::-1]
    ax.barh(yy, [v for _, v, _ in items], color=[cc for _, _, cc in items], height=0.7)
    ax.set_yticks(yy); ax.set_yticklabels([l for l, _, _ in items], fontsize=6.2)
    ax.axvline(0, color="0.2", lw=0.6); ax.axhline(len(items) - 9.5, color="0.6", lw=0.5, ls=":")
    vmax_ = max(v for _, v, _ in items); vmin_ = min(v for _, v, _ in items)
    ax.set_xlabel(T("Spearman") + " $\\rho$"); ax.set_xlim(min(-0.7, vmin_ - 0.08), max(0.4, vmax_ + 0.1))
    ax.set_title("(c) " + T("subsets and models"), loc="left", fontsize=7.5)
    fig.tight_layout(w_pad=0.6); P.save(fig, out("fig9_K_vs_Abar"))


def fig10():
    prof = pd.DataFrame(R["odd_nucleon_profile"])
    fig, axs = plt.subplots(1, 2, figsize=(P.WIDTH_FULL, 2.75), sharey=False)
    ax = axs[0]
    for axis, col, mk, lab in (("n", "black", "o", T("neutrons") + ": $\\Delta^{(3)}_n$ " + T("of odd-$Z$ chains")),
                               ("p", P.OKABE["grey"], "s", T("protons") + ": $\\Delta^{(3)}_p$ " + T("of odd-$N$ chains"))):
        d = prof[prof.axis == axis]
        ax.fill_between(d.d, d.lo68, d.hi68, color=col, alpha=0.15, lw=0); ax.plot(d.d, d["mean"], mk + "-", color=col, ms=3, lw=1, label=lab)
    ax.axvline(0.5, color="0.5", lw=0.5, ls=":"); ax.axhline(0, color="0.4", lw=0.4)
    ax.set_xlabel(T("distance past closure") + " $d=x-M$"); ax.set_ylabel("$C_\\Delta$ (keV)")
    ax.set_title("(a) " + T("chart average over") + " $M$ = 28, 50, 82, 126", loc="left", fontsize=8)
    ax.legend(fontsize=6.3, loc="lower right"); ax.set_ylim(-770, 60)
    ax = axs[1]; ex = R["odd_nucleon_examples"]
    for lab, M, col, mk in (("Sb", 82, P.OKABE["blue"], "s"), ("Bi", 126, P.OKABE["red"], "D"), ("Y", 50, P.OKABE["green"], "^"), ("Sc", 28, P.OKABE["purple"], "v")):
        e = pd.DataFrame(ex[lab]); ax.plot(e.N - M, e.CD, mk + "-", color=col, ms=3.5, lw=1, label=f"{lab} ($M={M}$)")
    nd = prof[prof.axis == "n"]; ax.plot(nd.d, nd["mean"], "--", color="black", lw=0.8, label=T("chart average"))
    ax.axvline(0.5, color="0.5", lw=0.5, ls=":"); ax.axhline(0, color="0.4", lw=0.4)
    ax.set_xlabel(T("distance past closure") + " $d=N-M$")
    ax.set_title("(b) " + T("odd-$Z$ chains next to closed shells") + f" ({ED})", loc="left", fontsize=8)
    ax.legend(fontsize=6.3, loc="lower right", ncol=2, columnspacing=0.8, handletextpad=0.4)
    ax.set_ylim(-770, 230)   # headroom for the Bi recovery note
    bi = {int(r["N"]): r["CD"] for r in ex["Bi"]}
    if 127 in bi and 132 in bi:
        ax.annotate(f"Bi {T('recovers')} {bi[132] - bi[127]:+.0f} keV\n($d$ = 1 → 6)", (6.0, bi[132] + 18),
                    xytext=(6.9, 205), fontsize=6.3, ha="center", va="top",
                    arrowprops=dict(arrowstyle="->", lw=0.6, shrinkA=1, shrinkB=2))
    fig.tight_layout(w_pad=0.6); P.save(fig, out("fig10_odd_nucleon_quenching"))


def fig11():
    """Edition comparison (compare_editions.py output): (a) where new inputs are; (b) systematics screen;
    (c) stability of the post-closure means between editions."""
    cdir = args.compare
    if not os.path.exists(os.path.join(cdir, "summary.json")):
        print("fig11 skipped: no comparison results"); return
    S = json.load(open(os.path.join(cdir, "summary.json"))); md = pd.read_csv(os.path.join(cdir, "mass_diff.csv"))
    sc = pd.read_csv(os.path.join(cdir, "screen.csv")); LO, LN = S["old"], S["new"]
    sc["A"] = sc.Z + sc.N
    fig, axs = plt.subplots(1, 3, figsize=(P.WIDTH_FULL, 3.0), gridspec_kw=dict(width_ratios=[1.5, 1.0, 0.95]))
    ax = axs[0]
    mb = md[md.category == "measured both"]
    P.chart_map(ax, zip(mb.N, mb.Z, np.zeros(len(mb))), 1, cmap=GREYBLUE, background=set(zip(md.N, md.Z)), label_magic=False)
    for cat, col in (("newly measured", P.OKABE["red"]), ("new nuclide", P.OKABE["orange"])):
        d = md[md.category == cat]; ax.scatter(d.N, d.Z, s=3.5, color=col, marker="s", lw=0, label=T(cat) + f" ({len(d)})", zorder=5)
    d = md[md.revised] if "revised" in md else md[(md.category == "measured both") & (md.z_old.abs() > 3) & (md.dME.abs() >= 0.5)]
    ax.scatter(d.N, d.Z, s=11, facecolor="none", edgecolor="black", lw=0.6, label=T("revised") + f" >3σ ({len(d)})", zorder=6)
    ax.legend(fontsize=6.2, loc="upper center", bbox_to_anchor=(0.5, -0.27), markerscale=1.6, handletextpad=0.3)
    ax.set_xlim(-1, max(160, x.max()+2)); ax.set_ylim(-1, max(112, y.max()+2)); ax.set_xlabel("$N$"); ax.set_ylabel("$Z$")
    ax.set_title(f"(a) {LO} → {LN}", loc="left", fontsize=7.5)
    ax = axs[1]
    oth = sc[~sc.filt.isin(["Roes", "C", "G"])]
    ax.scatter(oth.A, oth.z_sys, s=4, marker=".", color="0.6", lw=0, label=f"$K$, $\\bar A$, $C_\\Delta$ ({len(oth)})")
    for f_, mk, col in (("Roes", "o", P.OKABE["blue"]), ("C", "s", P.OKABE["green"]), ("G", "^", P.OKABE["purple"])):
        d = sc[sc.filt == f_]; ax.scatter(d.A, d.z_sys, s=7, marker=mk, alpha=0.55, color=col, lw=0, label=f"${P.FILTER_SYMBOL[f_]}$ ({len(d)})")
    cd = sc[sc.candidate]
    ax.scatter(cd.A, cd.z_sys, s=40, facecolor="none", edgecolor="black", lw=0.8, label=T("also missed by all models") + f" ({len(cd)})")
    for y in (-2, 2): ax.axhline(y, color="0.5", lw=0.5, ls="--")
    top = sc.reindex(sc.z_sys.abs().sort_values(ascending=False).index).head(3)
    zl = max(3.6, float(sc.z_sys.abs().max()) + 1.6)
    ax.set_xlabel(T("mass number") + " $A$"); ax.set_ylabel("$z_{\\rm sys}$"); ax.set_ylim(-zl, zl)
    ax.set_xlim(0, 300)
    ax.legend(fontsize=6.2, loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, handletextpad=0.2, columnspacing=0.5)
    ax.set_title("(b) " + T("new values vs old systematics"), loc="left", fontsize=7.5)
    ax = axs[2]; H = S["headline"]; keys = list(H[LN]["post_closure"].keys()); x = np.arange(len(keys))
    for i, (lab, col, dx) in enumerate(((LO, "0.55", -0.12), (LN, "black", 0.12))):
        v = np.array([H[lab]["post_closure"][k] for k in keys])
        ax.errorbar(x + dx, v[:, 0], yerr=[v[:, 0] - v[:, 1], v[:, 2] - v[:, 0]], fmt="o" if i else "s", color=col, ms=3.2, lw=1.0, label=lab)
    ax.axhline(0, color="0.4", lw=0.4); ax.set_xticks(x); ax.set_xticklabels([k.replace("N", "N=").replace("Z", "Z=") for k in keys], rotation=60, fontsize=6.2)
    ax.set_ylabel(T("mean") + " $R^{\\rm OES}$ (keV)"); ax.legend(fontsize=6.2, loc="upper center", bbox_to_anchor=(0.5, -0.36))
    ax.set_title("(c) " + T("post-closure rise in both editions"), loc="left", fontsize=7.5)
    fig.tight_layout(w_pad=0.5)
    # label the three largest |z_sys| after the layout is final (collision-aware placement)
    P.place_labels(axs[1], [(t.A, t.z_sys, P.nuclide_label(t.Z, t.N) + "\n" + P.nuclide_label(t.Z, t.N, t.filt, t.axis).split(" ", 1)[1])
                            for _, t in top.iterrows()], fontsize=6.2, radii=(4, 8, 13, 19, 27, 36, 46))
    P.save(fig, out("fig11_editions_" + LO.replace("AME", "") + "_" + LN.replace("AME", "")))


def fig11_all():
    for cdir in args.compare.split(","):
        args_c = cdir
        global_compare = args.compare
        args.compare = cdir
        fig11()
        args.compare = global_compare



def wrap2(s, limit=16):
    """greedy word wrap for box labels: break at spaces (Latin) or after 、，： (Chinese) so that no line is
    wider than `limit` units; a Chinese character counts as 2 units because it is about twice as wide"""
    if "$" in s:
        return s
    wd = lambda x: sum(2 if ord(c) > 0x2E80 else 1 for c in x)
    toks = re.findall(r"[^ 、，：（]+[ 、，：]?|（[^）]*）", s) if any(ord(c) > 0x2E80 for c in s) else [w_ + " " for w_ in s.split()]
    lines, cur = [], ""
    for tk in toks:
        if cur and wd(cur + tk.rstrip()) > limit:
            lines.append(cur.rstrip()); cur = tk
        else:
            cur += tk
    lines.append(cur.rstrip())
    return "\n".join(l for l in lines if l)


def fig0():
    """Analysis workflow: inputs -> filters -> analyses -> statistics and validation -> outputs."""
    from matplotlib.patches import FancyBboxPatch
    cols = [(T("Inputs"), [T("AME2026 masses (unrounded)"), T("AME2020, AME2016 (NUBASE)"), T("WS4, HFB-27, FRDM-2012, BSkG4")]),
            (T("Filters"), [T("two independent readers"), T("exact kernels w(ΔZ, ΔN)"), "σ = (Σ w²σ²)$^{1/2}$", T("clean: all masses measured")]),
            (T("Analyses"), [T("chart maps"), T("pairing law"), T("post-closure rise"), T("model hierarchy"), T("K–Ā association"),
                              T("odd-nucleon quenching"), T("consensus misses"), T("edition comparison")]),
            (T("Statistics and checks"), [T("chain bootstrap (68%, 95%)"), T("Spearman, Theil–Sen + bands"), T("15 identity tests"),
                                          T("97 fact checks per edition"), T("figure layout audit")]),
            (T("Outputs"), [T("paper (EN, ZH)"), T("fact-check report"), T("private report"), T("manual and code")])]
    fig, ax = plt.subplots(figsize=(P.WIDTH_FULL, 3.35)); ax.set_xlim(0, 100); ax.set_ylim(0, 100); ax.axis("off")
    colw, gap, x = 17.4, 3.1, 0.5
    shades = [P.OKABE["sky"], P.OKABE["blue"], P.OKABE["green"], P.OKABE["orange"], P.OKABE["purple"]]
    for i, (head, items) in enumerate(cols):
        ax.add_patch(FancyBboxPatch((x, 2), colw, 84, boxstyle="round,pad=0.3,rounding_size=1.5", fc=shades[i], alpha=0.13, ec=shades[i], lw=0.9))
        ax.text(x + colw / 2, 93, head, ha="center", va="center", fontsize=7.2, fontweight="bold", color="0.1")
        n = len(items); h = 78 / n
        for k, it in enumerate(items):
            yc = 83 - (k + 0.5) * h
            ax.add_patch(FancyBboxPatch((x + 1.0, yc - h / 2 + 0.9), colw - 2.0, h - 1.8, boxstyle="round,pad=0.1,rounding_size=0.8",
                                        fc="white", ec=shades[i], lw=0.6))
            ax.text(x + colw / 2, yc, wrap2(it, 14), ha="center", va="center", fontsize=6.0, color="0.15", multialignment="center")
        if i < len(cols) - 1:
            ax.annotate("", xy=(x + colw + gap - 0.2, 44), xytext=(x + colw + 0.2, 44),
                        arrowprops=dict(arrowstyle="-|>", lw=1.0, color="0.35", mutation_scale=9))
        x += colw + gap
    P.save(fig, out("fig0_workflow"))


def fig12():
    """Established versus new filters: (a) |H(k)|, (b) separation on a synthetic chain, (c) variance explained by models."""
    X = json.load(open(os.path.join(args.results, "filter_comparison.json")))
    fig, axs = plt.subplots(1, 3, figsize=(P.WIDTH_FULL, 2.75), gridspec_kw=dict(width_ratios=[1.0, 0.95, 1.55]))
    ax = axs[0]; kq = np.array(X["freq"]["k_over_pi"])
    sty = {"D3": ("0.35", "--"), "D5": ("0.6", "--"), "d2n": (P.OKABE["red"], ":"), "K": (P.OKABE["blue"], "-"),
           "Abar": (P.OKABE["green"], "-"), "Roes": (P.OKABE["orange"], "-")}
    lab = {"D3": "$\\Delta^{(3)}$", "D5": "$\\Delta^{(5)}$", "d2n": "$\\delta_{2n}$", "K": "$K$", "Abar": "$\\bar A$", "Roes": "$R^{\\rm OES}$"}
    for nm, (c, ls) in sty.items():
        h = np.array(X["freq"]["H"][nm]); ax.plot(kq, h / h.max(), color=c, ls=ls, lw=1.2, label=lab[nm])
    ax.set_xlabel("$k/\\pi$"); ax.set_ylabel(T("normalised") + " $|H(k)|$"); ax.set_ylim(0, 1.62); ax.set_xlim(0, 1)
    ax.set_xticks([0.25, 0.5, 0.75, 1]); ax.set_yticks([0, 0.5, 1])
    ax.legend(fontsize=6.2, loc="upper left", ncol=2, handlelength=1.4, columnspacing=0.6, borderaxespad=0.3)
    ax.set_title("(a) " + T("frequency response"), loc="left", fontsize=7.5)
    ax = axs[1]; dm = X["demo"]; Nn = np.array(dm["N"])
    for nm, (c, ls) in (("D3", ("0.35", "--")), ("d2n", (P.OKABE["red"], ":")), ("K", (P.OKABE["blue"], "-")), ("Abar", (P.OKABE["green"], "-"))):
        ax.plot(Nn + (0.5 if nm in ("K", "Abar") else 0), np.array(dm[nm]), color=c, ls=ls, lw=1.1, marker="o" if ls == "-" else None, ms=2.0,
                label=lab[nm])
    ax.axvspan(90, 100, color=P.OKABE["green"], alpha=0.08, lw=0, gid="layout-ok")
    ax.axvline(82, color="0.5", lw=0.6, ls=":", gid="layout-ok")
    ax.set_xlabel(T("neutron number") + " $N$"); ax.set_ylabel(T("filter value (keV)"))
    ax.set_title("(b) " + T("shell kink + growing pairing"), loc="left", fontsize=7.5)
    ax.set_xlim(Nn.min(), Nn.max()); ax.set_ylim(-400, 2700)
    ax.text(81.4, 2300, T("kink"), fontsize=6.2, color="0.35", ha="right", va="bottom"); ax.text(95, 2300, T("pairing\nramp"), fontsize=6.2, color=P.OKABE["green"], ha="center", va="bottom", linespacing=1.0)
    ax.legend(fontsize=6.2, loc="center left", bbox_to_anchor=(0.0, 0.70), ncol=2, handlelength=1.6, columnspacing=0.8)
    ax = axs[2]; order = ["D3", "D5", "d2n", "dVpn", "Roes", "K", "Abar", "G", "CD"]
    names = {**lab, "G": "$G_{\\rm OES}$", "dVpn": "$\\delta V_{pn}$", "CD": "$C_\\Delta$"}
    mods = ["WS4", "HFB-27", "FRDM-2012", "BSkG4"]; wdt = 0.2
    for i, m in enumerate(mods):
        xs = np.arange(len(order)) + (i - 1.5) * wdt
        ev = np.array([X["explained"][f][m] for f in order]); ci = np.array([X["explained"][f][m + "_ci95"] for f in order])
        ax.bar(xs, ev, wdt, color=P.MODEL_COLORS.get(m, "0.5"), label=m, lw=0)
        lo = np.clip(ci[:, 0], -1.18, None)
        ax.errorbar(xs, ev, yerr=[ev - lo, ci[:, 1] - ev], fmt="none", ecolor="0.15", elinewidth=0.6, capsize=0)
    ax.axhline(0, color="0.2", lw=0.6); ax.axvline(3.5, color="0.4", lw=0.6, ls="--", gid="layout-ok")
    ax.set_xticks(range(len(order))); ax.set_xticklabels([names[f] for f in order], fontsize=6.8, rotation=45, ha="right", rotation_mode="anchor")
    ax.set_xlim(-0.55, len(order) - 0.45)
    ax.set_ylabel(T("explained variance")); ax.set_ylim(-1.2, 1.38)
    ax.text(1.5, 1.22, T("established"), ha="center", fontsize=6.6, color="0.3"); ax.text(6.0, 1.22, T("new"), ha="center", fontsize=6.6, color="0.3")
    ax.set_title("(c) " + T("models (AME2026)"), loc="left", fontsize=7.5)
    ax.legend(fontsize=6.0, loc="lower left", ncol=1, handlelength=1.0, handletextpad=0.4, borderaxespad=0.3)
    fig.tight_layout(w_pad=2.2); P.save(fig, out("fig12_filter_comparison"))

ALL = {"fig0": fig0, "fig12": fig12, "fig1": fig1, "fig2": lambda: maps("n", "fig2_maps_neutron"), "fig3": lambda: maps("p", "fig3_maps_proton"), "fig4": fig4,
       "fig5": fig5, "fig6": fig6, "fig7": fig7, "fig8": fig8, "fig9": fig9, "fig10": fig10, "fig11": fig11_all}
for key, fn in ALL.items():
    if args.only and key != args.only:
        continue
    fn(); print("wrote", key)
