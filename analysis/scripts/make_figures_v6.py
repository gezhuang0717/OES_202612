#!/usr/bin/env python3
"""
make_figures_v6.py -- figures added after the second critical review (inputs: results_ame2026/v6*.csv, v6.json, v5*.csv,
v5.json; English or Chinese labels).  Every figure passes the automatic layout audit (oes/layoutcheck.py via plotstyle.save).

  figC_chains        six regions, three isotopic chains each: S2n, delta_2n, Delta3, R_n and R^OES (AME2026, measured only)
  figC_models        one chain per region: Delta3 and R^OES of AME2026 and the four models
  figD_closures      closure profiles and the 14 window means with ordinary and simultaneous intervals (Z = 82 marked)
  figE_parity        sigma_O vs sigma_E; signed contrast Q_OES; sensitivity of s_q to neighbour correlations; uncertainty cuts
  figF_pn            C_Delta vs delta V_pn by parity class; data against synthetic null surfaces
  figG_odd_proton    C_Delta next to 56Ni, 132Sn, 208Pb with models (distinct styles, off-scale arrows) and model residuals
  figI_screen        AME2020 -> AME2026 screen with the values beyond |z| = 2 traced to their revised input masses

USAGE  python3 -I scripts/make_figures_v6.py --results results_ame2026 --screen results/compare_2020_2026/screen.csv --out figures_v3 --lang en
"""
import argparse, os, sys, json
import numpy as np, pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from oes import plotstyle as P   # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from scipy.stats import norm     # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--results", required=True); ap.add_argument("--screen", required=True)
ap.add_argument("--out", required=True); ap.add_argument("--lang", default="en", choices=["en", "zh"])
ap.add_argument("--only", default="")
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True)
P.use_style()
if a.lang == "zh":
    import matplotlib
    matplotlib.rcParams["font.family"] = ["Noto Sans CJK JP", "DejaVu Sans"]
    matplotlib.rcParams["axes.unicode_minus"] = True
    matplotlib.rcParams.update({"mathtext.fontset": "custom", "mathtext.rm": "Noto Sans CJK JP", "mathtext.it": "DejaVu Sans:italic",
                                "mathtext.bf": "DejaVu Sans:bold", "mathtext.sf": "Noto Sans CJK JP", "mathtext.fallback": "stixsans"})
ZH = {"neutron number N": "中子数 N", "distance from closure": "与壳闭合的距离", "window means": "窗口均值",
      "neutron closures": "中子壳闭合", "mean": "均值", "observed": "观测", "below": "下方", "above": "上方", "reference": "参考",
      "95%": "95%", "simultaneous (14)": "联合（14 个）", "models": "模型", "spread by parity": "按宇称的离散",
      "even-N increments, σ_E (keV)": "偶 N 增量 σ_E (keV)", "odd-N increments, σ_O (keV)": "奇 N 增量 σ_O (keV)",
      "signed contrast": "带符号的对比量", "neighbour correlation": "相邻关联", "correlation ρ₁ of neighbouring odd nuclei": "相邻奇核关联 ρ₁",
      "moment estimate": "矩估计", "largest mass uncertainty in the pair (keV)": "配对中最大的质量不确定度 (keV)",
      "uncertainty cuts": "不确定度截断", "all": "全部", "by parity class": "按宇称类别", "data and null surfaces": "数据与零假设质量面",
      "negative at odd Z": "奇 Z 为负", "aligned ρ": "对齐 ρ", "partial ρ | A, I": "偏 ρ | A, I", "AME2026 data": "AME2026 数据",
      "white noise": "白噪声", "pairing": "对能", "odd-odd pn": "奇奇 pn", "shell": "壳", "Wigner": "Wigner", "all five": "五项之和",
      "LD": "液滴", "odd-proton contrast": "奇质子对比", "model − AME2026": "模型 − AME2026", "core": "核芯",
      "distribution of z_sys": "z_sys 分布", "unit normal": "标准正态", "number of filter values": "滤波值个数",
      "values beyond |z| = 2 by revised mass": "按修订质量归类的 |z| > 2 值", "first measured": "首次测量",
      "revised": "修订", "even": "偶", "odd": "奇", "fraction / correlation": "比例 / 相关系数", "worst case": "最坏情形",
      "measured masses only": "仅测量质量", "simultaneous": "联合"}
T = (lambda s: ZH.get(s, s)) if a.lang == "zh" else (lambda s: s)
V5 = json.load(open(os.path.join(a.results, "v5.json")))
V6 = json.load(open(os.path.join(a.results, "v6.json")))
MODELS = ["WS4", "HFB-27", "FRDM-2012", "BSkG4"]
MC = P.MODEL_COLORS
MLS = {"WS4": "-", "HFB-27": "--", "FRDM-2012": "-.", "BSkG4": ":"}
MMK = {"WS4": "o", "HFB-27": "s", "FRDM-2012": "D", "BSkG4": "^"}
EL = P.ELEMENTS
out = lambda stem: os.path.join(a.out, stem)
want = lambda n: (not a.only) or n in a.only.split(",")
CC = [P.OKABE["blue"], P.OKABE["orange"], P.OKABE["green"]]
CM = ["o", "s", "^"]


def nuc(Z, N):
    return f"$^{{{Z + N}}}${EL[Z]}"


# ------------------------------------------------------------------------------------------------ C
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from oes import data as massdata,filters as massfilters
mass=massdata.read_any(str(Path(__file__).resolve().parents[1]/'data/ame2026/mass_1.mas26'))
def propagated(points,col):
    u=[]
    for z,n,y in zip(points.Z,points.N,points[col]):
        if col=='S2n':
            k={(0,-2):1,(0,0):-1,(-z,1-n):2}
        elif col=='d2n':k={(0,-2):1,(0,0):-2,(0,2):1}
        else:k=massfilters.FILTERS['R' if col=='Rn' else col](z,n,'n')
        v=massfilters.evaluate(mass,z,n,k)
        assert v and v[2] and abs(v[0]-y)<.003,(z,n,col,y,v)
        u.append(v[1])
    return np.array(u)
CHN = pd.read_csv(os.path.join(a.results, "v6_chains.csv"))
REG = [("Ca, Ti, Cr", (20, 22, 24), (24, 38), (28, 32, 34)), ("Ni, Cu, Zn", (28, 29, 30), (30, 52), (40, 50)),
       ("Zr, Mo, Ru", (40, 42, 44), (50, 70), (50, 56, 60)), ("Sn, Sb, Te", (50, 51, 52), (66, 88), (82,)),
       ("Sm, Gd, Dy", (62, 64, 66), (82, 102), (82, 90)), ("Pb, Bi, Po", (82, 83, 84), (112, 134), (126,))]
ROWS = [("S2n", "$S_{2n}$ (MeV)", 1e-3, "measured2"), ("d2n", "$\\delta_{2n}$ (MeV)", 1e-3, "d2n_measured"),
        ("D3", "$\\Delta^{(3)}_n$ (keV)", 1, "all_measured"), ("Rn", "$R_n$ (keV)", 1, "all_measured"),
        ("Roes", "$R^{\\rm OES}_n$ (keV)", 1, "all_measured")]


def figC_chains():
    E = CHN[CHN.source == "AME2026"].copy()
    # S2n needs the masses at N and N-2 only
    key = {(z, n): m for z, n, m in zip(E.Z, E.N, E.measured)}
    E["measured2"] = [bool(key.get((z, n), False) and key.get((z, n - 2), False)) for z, n in zip(E.Z, E.N)]
    fig, axs = plt.subplots(len(ROWS), len(REG), figsize=(P.WIDTH_FULL, 7.9), sharex="col")
    for j, (reg, Zs, (n0, n1), mags) in enumerate(REG):
        for i, (col, lab, sc, mcol) in enumerate(ROWS):
            ax = axs[i, j]
            for k, Z in enumerate(Zs):
                s = E[(E.Z == Z) & (E.N >= n0) & (E.N <= n1) & E[mcol].astype(bool)].sort_values("N")
                ax.errorbar(s.N, s[col] * sc, yerr=propagated(s,col)*sc, fmt="-", capsize=1.2, elinewidth=.65, marker=CM[k], color=CC[k], ms=2.4, lw=0.7, label=EL[Z] if i == 0 else None)
            for m_ in mags:
                ax.axvline(m_ + (0.0 if col in ("S2n",) else 0.0), color="0.6", lw=0.5, ls="--", zorder=0)
            if col not in ("S2n",):
                ax.axhline(0, color="0.3", lw=0.4)
            ax.set_xlim(n0 - 0.5, n1 + 0.5)
            ax.tick_params(labelsize=6.2, pad=1.5)
            if j == 0:
                ax.set_ylabel(lab, fontsize=7.2)
            if i == len(ROWS) - 1:
                ax.set_xlabel("$N$", fontsize=7.2)
            if i == 0:
                ax.set_title(reg, fontsize=7.4, pad=12)
                ax.legend(fontsize=6.0, loc="lower left", bbox_to_anchor=(0.0, 1.0), ncol=3, frameon=False, handlelength=1.0,
                          columnspacing=0.6, handletextpad=0.3, borderaxespad=0.1)
    fig.tight_layout(h_pad=0.35, w_pad=0.25)
    P.save(fig, out("figC_chains"))


def figC_models():
    pick = [(20, (24, 38), (28, 32, 34)), (28, (30, 52), (40, 50)), (40, (50, 70), (50, 56, 60)), (50, (66, 88), (82,)),
            (64, (82, 102), (82, 90)), (82, (112, 134), (126,))]
    fig, axs = plt.subplots(2, 6, figsize=(P.WIDTH_FULL, 3.6), sharex="col")
    for j, (Z, (n0, n1), mags) in enumerate(pick):
        for i, (col, lab) in enumerate((("D3", "$\\Delta^{(3)}_n$ (keV)"), ("Roes", "$R^{\\rm OES}_n$ (keV)"))):
            ax = axs[i, j]
            e = CHN[(CHN.source == "AME2026") & (CHN.Z == Z) & (CHN.N >= n0) & (CHN.N <= n1) & CHN.all_measured.astype(bool)].sort_values("N")
            for m in MODELS:
                s = CHN[(CHN.source == m) & (CHN.Z == Z) & (CHN.N >= n0) & (CHN.N <= n1)].sort_values("N")
                s = s[s.N.isin(e.N)]
                ax.plot(s.N, s[col], MLS[m], color=MC[m], lw=0.9, label=m)
            ax.plot(e.N, e[col], "o", color="black", ms=2.6, zorder=6, label="AME2026")
            for m_ in mags:
                ax.axvline(m_, color="0.6", lw=0.5, ls="--", zorder=0)
            ax.axhline(0, color="0.3", lw=0.4)
            lo, hi = np.nanpercentile(e[col], 2), np.nanpercentile(e[col], 98)
            pad = 0.35 * (hi - lo) + 50
            ylo, yhi = lo - pad, hi + pad
            ax.set_ylim(ylo, yhi)
            # model values beyond the range: arrows at the frame
            for m in MODELS:
                s = CHN[(CHN.source == m) & (CHN.Z == Z) & CHN.N.isin(e.N)]
                for n_, v_ in zip(s.N, s[col]):
                    if v_ > yhi or v_ < ylo:
                        ax.plot(n_, yhi if v_ > yhi else ylo, "^" if v_ > yhi else "v", color=MC[m], ms=3.0, clip_on=False, zorder=7)
            ax.set_xlim(n0 - 0.5, n1 + 0.5)
            ax.tick_params(labelsize=6.2, pad=1.5)
            if j == 0:
                ax.set_ylabel(lab, fontsize=7.2)
            if i == 1:
                ax.set_xlabel("$N$", fontsize=7.2)
            if i == 0:
                ax.set_title(f"{EL[Z]} ($Z={Z}$)", fontsize=7.4)
    hs = [Line2D([], [], ls="none", marker="o", color="black", ms=3, label="AME2026")] + \
         [Line2D([], [], ls=MLS[m], color=MC[m], lw=1.0, label=m) for m in MODELS]
    fig.legend(handles=hs, fontsize=6.6, loc="lower center", ncol=5, frameon=False, bbox_to_anchor=(0.5, -0.005))
    fig.tight_layout(h_pad=0.4, w_pad=0.25, rect=(0, 0.05, 1, 1))
    P.save(fig, out("figC_models"))


# ------------------------------------------------------------------------------------------------ D
def figD():
    pr = pd.read_csv(os.path.join(a.results, "v5_closure_profiles.csv"))
    C5, C6 = V5["closures"], V6["closures"]
    fig = plt.figure(figsize=(P.WIDTH_FULL, 5.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.0], width_ratios=[1.25, 1.0])
    axs = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[1, :]), fig.add_subplot(gs[0, 1])]
    ax = axs[0]
    cols = {28: P.OKABE["orange"], 50: P.OKABE["blue"], 82: P.OKABE["green"], 126: P.OKABE["purple"]}
    ax.axvspan(-5.4, -1.6, color="0.92", lw=0, gid="layout-ok"); ax.axvspan(2.6, 6.4, color="0.92", lw=0, gid="layout-ok")
    rf = C5["reference"]["n"]
    ax.axhspan(rf["ci95"][0], rf["ci95"][1], color="0.6", alpha=0.35, lw=0, gid="layout-ok")
    yl = 330
    for i, M in enumerate((28, 50, 82, 126)):
        s = pr[(pr.axis == "n") & (pr.M == M) & (pr.d >= -7) & (pr.d <= 8)]
        off = (i - 1.5) * 0.12
        ins = s["mean"].abs() <= yl
        ax.errorbar(s.d[ins] + off, s["mean"][ins], yerr=[(s["mean"] - s.lo)[ins], (s.hi - s["mean"])[ins]], fmt="o", color=cols[M], ms=2.4,
                    elinewidth=0.6, label=f"$N={M}$")
        ax.plot(s.d + off, s["mean"].where(ins), "-", color=cols[M], lw=0.8)
        for dd_, vv_ in zip(s.d[~ins], s["mean"][~ins]):
            ax.plot(dd_ + off, np.sign(vv_) * (yl - 12), "^" if vv_ > 0 else "v", color=cols[M], ms=3.4, clip_on=False, zorder=6)
    ax.axhline(0, color="0.3", lw=0.5); ax.axvline(0, color="0.4", lw=0.6, ls=":", gid="layout-ok")
    ax.set_xlabel(T("distance from closure") + " $N-M$"); ax.set_ylabel("$R^{\\rm OES}_n$ (keV)")
    ax.set_xlim(-7.6, 8.6); ax.set_ylim(-yl, yl)
    ax.legend(fontsize=6.0, loc="lower right", ncol=2, handlelength=1.0, columnspacing=0.8, borderaxespad=0.3, framealpha=0.9)
    ax.set_title("(a) " + T("neutron closures"), loc="left", fontsize=7.5)
    ax = axs[1]
    order = [("n", 28), ("n", 50), ("n", 82), ("n", 126), ("p", 28), ("p", 50), ("p", 82)]
    R6 = {(r["axis"], r["M"], r["window"]): r for r in C6["rows"]}
    R5 = {(r["axis"], r["M"]): r for r in C5["rows"]}
    for ax_, lo, hi in (("n", -0.4, 3.4), ("p", 3.6, 6.4)):
        rr = C5["reference"][ax_]
        ax.fill_between([lo, hi], rr["ci95"][0], rr["ci95"][1], color="0.6", alpha=0.35, lw=0, gid="layout-ok")
    allv = []
    for i, key in enumerate(order):
        for k, (w, mf) in enumerate((("pre", "white"), ("post", "black"))):
            r = R6.get(key + (w,))
            if r is None:
                continue
            xx = i + (k - 0.5) * 0.30
            ax.plot([xx, xx], r["ci_sim"], color="0.55", lw=0.7, solid_capstyle="butt")
            ax.plot([xx, xx], r["ci95"], color="0.1", lw=1.8, solid_capstyle="butt")
            hl = key == ("p", 82) and w == "pre"
            ax.plot(xx, r["mean"], "o", mfc=mf, mec=P.OKABE["red"] if hl else "black", ms=3.8 if not hl else 4.6, mew=0.9 if not hl else 1.3, zorder=5)
            allv += r["ci_sim"]
            for j, mo in enumerate(MODELS):
                v = R5[key][f"{w}_chain_{mo}"]
                ax.plot(xx + (0.10 + 0.04 * j) * (1 if w == "post" else -1), v, "_", color=MC[mo], ms=4.0, mew=1.2, zorder=4)
                allv.append(v)
    ax.axhline(0, color="0.3", lw=0.5); ax.axvline(3.5, color="0.4", lw=0.6, ls="--", gid="layout-ok")
    ax.set_xticks(range(len(order))); ax.set_xticklabels([("$N$" if o[0] == "n" else "$Z$") + f"$={o[1]}$" for o in order], fontsize=6.8, rotation=0,
                                                          ha="center")
    ax.set_ylabel(T("window means") + " $R^{\\rm OES}$ (keV)")
    ax.set_ylim(max(min(allv) - 25, -400), 345); ax.set_xlim(-0.6, len(order) - 0.4)
    hs = [Line2D([], [], ls="none", marker="o", mfc="white", mec="black", ms=3.5, label=T("below") + " ($M-5\\ldots M-2$)"),
          Line2D([], [], ls="none", marker="o", mfc="black", mec="black", ms=3.5, label=T("above") + " ($M+3\\ldots M+6$)"),
          Line2D([], [], color="0.1", lw=1.8, label=T("95%")), Line2D([], [], color="0.55", lw=0.7, label=T("simultaneous (14)")),
          plt.Rectangle((0, 0), 1, 1, color="0.6", alpha=0.35, label=T("reference"))] + \
         [Line2D([], [], ls="none", marker="_", color=MC[m], ms=5, mew=1.3, label=m) for m in MODELS]
    ax.legend(handles=hs, fontsize=6.0, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=5, handlelength=1.1, columnspacing=0.9, borderaxespad=0.0)
    ax.set_title("(b) " + T("window means"), loc="left", fontsize=7.5)
    ax = axs[2]
    z82 = pd.DataFrame(C6["below_Z82"])
    ax.axvspan(101.5, 114.5, color=P.OKABE["red"], alpha=0.10, lw=0, gid="layout-ok")
    for k, (pz, mk, col) in enumerate(((77, "o", P.OKABE["orange"]), (78, "s", P.OKABE["blue"]), (79, "^", P.OKABE["green"]), (80, "D", P.OKABE["purple"]))):
        ax.plot(z82.N, [v[k] for v in z82["values"]], mk, color=col, ms=2.4, alpha=0.85, label=f"$Z={pz}$ ({EL[pz]})")
    ax.plot(z82.N, z82["mean"], "-", color="black", lw=1.1, label=T("mean"))
    ax.axhline(0, color="0.3", lw=0.5)
    ax.set_xlabel("$N$"); ax.set_ylabel("$R^{\\rm OES}_p$ (keV)"); ax.set_ylim(-420, 420); ax.set_xlim(95, 118)
    ax.legend(fontsize=6.0, loc="lower left", ncol=2, handlelength=0.9, columnspacing=0.5, borderaxespad=0.3, framealpha=0.9)
    ax.set_title("(c) $Z=77$–80 ($Z=82$, " + T("below") + ")", loc="left", fontsize=7.5)
    fig.tight_layout(w_pad=1.0, h_pad=1.2); P.save(fig, out("figD6_closures"))


# ------------------------------------------------------------------------------------------------ E
def figE():
    PR, P6 = V5["parity"], V6["parity"]
    pp = pd.read_csv(os.path.join(a.results, "v5_parity_pairs.csv"))
    rng = np.random.default_rng(7)
    fig, axs = plt.subplots(2, 2, figsize=(P.WIDTH_FULL, 4.9))
    ax = axs[0, 0]
    ss = np.linspace(64, 256, 300)
    for sq in (50, 100, 150):
        so = np.sqrt(ss ** 2 + 1.5 * sq ** 2)
        ax.plot(ss, so, color="0.75", lw=0.6, ls="--", zorder=1)
        k = np.argmin(abs(ss - 232)); ax.text(ss[k], so[k] + 3, f"$Q={sq}$", fontsize=6.0, color="0.45", rotation=33, ha="center", va="bottom",
                                              rotation_mode="anchor")
    ax.plot([64, 256], [64, 256], color="0.3", lw=0.7, zorder=1)
    ch = pp.Z.unique()
    for lab, cE, cO, col in [("AME2026", "E", "O", "black")] + [(m, f"E_{m}", f"O_{m}", MC[m]) for m in MODELS]:
        sE, sO = PR[lab]["sE"], PR[lab]["sO"]
        bs = []
        pairs={z:pp.loc[pp.Z==z,[cE,cO]].to_numpy() for z in ch}
        for _ in range(600):
            pick = rng.choice(ch, len(ch))
            sub = np.concatenate([pairs[z] for z in pick])
            bs.append(np.nanstd(sub,axis=0,ddof=1))
        bs = np.array(bs)
        ax.errorbar(sE, sO, xerr=[[sE - np.percentile(bs[:, 0], 2.5)], [np.percentile(bs[:, 0], 97.5) - sE]],
                    yerr=[[sO - np.percentile(bs[:, 1], 2.5)], [np.percentile(bs[:, 1], 97.5) - sO]], fmt="o" if lab == "AME2026" else MMK[lab],
                    color=col, ms=4 if lab == "AME2026" else 3.2, elinewidth=0.9 if lab == "AME2026" else 0.6, label=lab,
                    zorder=7 if lab == "AME2026" else 4)
    ax.set_xlim(60, 260); ax.set_ylim(60, 345)
    ax.set_xlabel(T("even-N increments, σ_E (keV)").replace("σ_E", "$\\sigma_E$").replace("N", "$N$", 1))
    ax.set_ylabel(T("odd-N increments, σ_O (keV)").replace("σ_O", "$\\sigma_O$").replace("N", "$N$", 1))
    ax.legend(fontsize=6.0, loc="upper left", handlelength=1.0, borderaxespad=0.3)
    ax.set_title("(a) " + T("spread by parity"), loc="left", fontsize=7.5)
    ax = axs[0, 1]
    labs = ["AME2026"] + MODELS
    for i, lab in enumerate(labs):
        r = P6["tables"][lab]; col = "black" if lab == "AME2026" else MC[lab]
        ax.errorbar(i, r["Q_OES"], yerr=[[r["Q_OES"] - r["Q_OES_ci95"][0]], [r["Q_OES_ci95"][1] - r["Q_OES"]]], fmt="o" if lab == "AME2026" else MMK[lab],
                    color=col, ms=4, elinewidth=1.0)
    ax.axhline(0, color="0.3", lw=0.6)
    ax.axhspan(P6["tables"]["AME2026"]["Q_OES_ci95"][0], P6["tables"]["AME2026"]["Q_OES_ci95"][1], color="0.85", lw=0, gid="layout-ok", zorder=0)
    ax.text(0.97, 0.97, "$Q_{\\rm OES}=\\mathrm{sgn}(D)\\sqrt{|D|}$,\n$D=\\frac{2}{3}(\\sigma_O^2-\\sigma_E^2)$", transform=ax.transAxes, fontsize=6.2,
            va="top", ha="right")
    ax.set_xticks(range(len(labs))); ax.set_xticklabels(labs, rotation=35, ha="right", rotation_mode="anchor", fontsize=6.6)
    ax.set_ylabel("$Q_{\\rm OES}$ (keV)"); ax.set_xlim(-0.5, len(labs) - 0.5); ax.set_ylim(-150, 285)
    ax.set_title("(b) " + T("signed contrast"), loc="left", fontsize=7.5)
    ax = axs[1, 0]
    r1 = np.linspace(-0.45, 0.85, 200)
    den = 1.5 - 2 * r1 + 0.5 * r1 ** 2
    for lab, col, ls in (("AME2026", "black", "-"), ("HFB-27", MC["HFB-27"], "--"), ("BSkG4", MC["BSkG4"], ":")):
        t_ = P6["tables"][lab]
        ax.plot(r1, np.sqrt(1.5 * t_["D_OES"] / den), ls, color=col, lw=1.1, label=lab)
    mo = P6["moment"]
    ax.errorbar(mo["rho1"], mo["sq"], xerr=[[mo["rho1"] - mo["rho1_ci95"][0]], [mo["rho1_ci95"][1] - mo["rho1"]]],
                yerr=[[mo["sq"] - mo["sq_ci95"][0]], [mo["sq_ci95"][1] - mo["sq"]]], fmt="o", color="black", mfc="white", ms=4.2, elinewidth=0.8,
                zorder=6, label=T("moment estimate"))
    for lab in ("HFB-27", "BSkG4"):
        mm = mo["models"][lab]
        ax.plot(mm["rho1"], mm["sq"], MMK[lab], color=MC[lab], mfc="white", ms=4.2, mew=1.0, zorder=6)
    ax.set_xlabel(T("correlation ρ₁ of neighbouring odd nuclei").replace("ρ₁", "$\\rho_1$")); ax.set_ylabel("$s_q$ (keV)")
    ax.set_xlim(-0.49, 0.95); ax.set_ylim(40, 490); ax.set_yscale("log")
    from matplotlib.ticker import FixedLocator, FixedFormatter, NullFormatter
    ax.yaxis.set_major_locator(FixedLocator([50, 100, 200, 400])); ax.yaxis.set_major_formatter(FixedFormatter(["50", "100", "200", "400"]))
    ax.yaxis.set_minor_formatter(NullFormatter())
    ax.legend(fontsize=6.0, loc="upper left", handlelength=1.6, borderaxespad=0.3)
    ax.set_title("(c) " + T("neighbour correlation"), loc="left", fontsize=7.5)
    ax = axs[1, 1]
    cu = [c for c in P6["cuts"]]
    xs = np.arange(len(cu))
    for i, c in enumerate(cu):
        ax.errorbar(i, c["ratio"], yerr=[[c["ratio"] - c["ratio_ci95"][0]], [c["ratio_ci95"][1] - c["ratio"]]], fmt="o", color="black", ms=3.8, elinewidth=0.9)
        ax.text(i, c["ratio_ci95"][1] + 0.03, f"{c['n']}", fontsize=6.0, ha="center", va="bottom", color="0.35")
    ax.axhline(1, color="0.3", lw=0.6)
    ax.set_xticks(xs); ax.set_xticklabels([f"$\\leq${c['cut']}" if c["cut"] else T("all") for c in cu], fontsize=6.6)
    ax.set_xlabel(T("largest mass uncertainty in the pair (keV)")); ax.set_ylabel("$\\sigma_O/\\sigma_E$")
    ax.set_ylim(0.6, 2.05); ax.set_xlim(-0.5, len(cu) - 0.5)
    ax.set_title("(d) " + T("uncertainty cuts"), loc="left", fontsize=7.5)
    fig.tight_layout(h_pad=1.0, w_pad=1.2); P.save(fig, out("figE6_parity"))


# ------------------------------------------------------------------------------------------------ F
def logticks(ax):
    from matplotlib.ticker import FixedLocator, NullFormatter, FixedFormatter
    tk = [100, 200, 500, 1000, 2000, 5000]
    ax.xaxis.set_major_locator(FixedLocator(tk)); ax.xaxis.set_major_formatter(FixedFormatter([str(t) for t in tk]))
    ax.xaxis.set_minor_formatter(NullFormatter())


def figF():
    V = pd.read_csv(os.path.join(a.results, "v5_pn.csv")); PN = V5["pn"]; NL = V6["odd_proton"]["null"]
    fig, axs = plt.subplots(1, 2, figsize=(P.WIDTH_FULL, 2.9), gridspec_kw=dict(width_ratios=[1, 1.15]))
    ax = axs[0]
    YA = (-1300, 1300)
    cls = [(0, 0, P.OKABE["blue"], "o"), (0, 1, P.OKABE["blue"], "s"), (1, 0, P.OKABE["orange"], "o"), (1, 1, P.OKABE["orange"], "s")]
    for zp, np_, col, mk in cls:
        s = V[(V.Z % 2 == zp) & (V.N % 2 == np_)]
        y = s.CD.values; x = s.dVpn.values
        ins = (y >= YA[0]) & (y <= YA[1])
        ax.plot(x[ins], y[ins], mk, color=col, ms=1.7, alpha=0.55, mew=0, rasterized=True)
        ax.plot(x[~ins], np.clip(y[~ins], *YA), "^", color=col, ms=2.6, clip_on=False, zorder=6)
    r_ = lambda k: f"{PN[k]['rho']:+.2f}".replace("-", "\u2212")
    ax.text(0.03, 0.97, ("even $Z$" if a.lang == "en" else "偶 $Z$") + f": $\\rho$ = {r_('Zeven_Neven')}, {r_('Zeven_Nodd')}", transform=ax.transAxes,
            ha="left", va="top", fontsize=6.2, color=P.OKABE["blue"])
    ax.text(0.03, 0.03, ("odd $Z$" if a.lang == "en" else "奇 $Z$") + f": $\\rho$ = {r_('Zodd_Neven')}, {r_('Zodd_Nodd')}", transform=ax.transAxes,
            ha="left", va="bottom", fontsize=6.2, color=P.OKABE["orange"])
    hs = [Line2D([], [], ls="none", marker="o", color="0.35", ms=3, label=T("even") + " $N$"),
          Line2D([], [], ls="none", marker="s", color="0.35", ms=3, label=T("odd") + " $N$")]
    ax.legend(handles=hs, fontsize=6.0, loc="center right", handlelength=0.8, borderaxespad=0.3, framealpha=0.9)
    ax.axhline(0, color="0.3", lw=0.5)
    ax.set_xscale("log"); ax.set_xlim(100, 5000); ax.set_ylim(*YA); logticks(ax)
    ax.set_xlabel("$\\delta V_{pn}$ (keV)"); ax.set_ylabel("$C_{\\Delta,n}$ (keV)")
    ax.set_title("(a) " + T("by parity class"), loc="left", fontsize=7.5)
    ax = axs[1]
    rows = [("AME2026 data", None), ("white noise", "white noise (100 keV)"), ("LD", "LD"), ("pairing", "pairing"), ("shell", "shell"),
            ("Wigner", "Wigner"), ("odd-odd pn", "odd-odd pn"), ("all five", "all five")]
    al = PN["aligned"]
    vals = []
    for lab, key in rows:
        if key is None:
            vals.append(((V5["odd_proton"]["n_oddZ"] - V5["odd_proton"]["n_pos_oddZ"]) / V5["odd_proton"]["n_oddZ"], al["rho"], al["partial_A_I"]))
        else:
            n_ = NL[key]
            vals.append((n_["frac_neg_oddZ"], n_.get("aligned", np.nan), n_.get("aligned_partial_A_I", np.nan)))
    y = np.arange(len(rows))[::-1]
    for k, (nm, col) in enumerate(((T("negative at odd Z").replace("Z", "$Z$"), "0.25"), (T("aligned ρ").replace("ρ", "$\\rho$"), P.OKABE["blue"]),
                                    (T("partial ρ | A, I").replace("ρ", "$\\rho$").replace("A, I", "$A,I$"), P.OKABE["orange"]))):
        ax.barh(y + (1 - k) * 0.26, [v[k] for v in vals], height=0.24, color=col, label=nm)
    ax.axvline(0, color="0.3", lw=0.5); ax.axvline(0.5, color="0.6", lw=0.5, ls=":", gid="layout-ok")
    ax.set_yticks(y); ax.set_yticklabels([T(r[0]) for r in rows], fontsize=6.6)
    ax.set_xlim(-1.05, 1.05); ax.set_xlabel(T("fraction / correlation"))
    ax.legend(fontsize=6.0, loc="upper center", bbox_to_anchor=(0.45, -0.17), ncol=3, handlelength=1.0, columnspacing=0.8, borderaxespad=0.0)
    ax.set_title("(b) " + T("data and null surfaces"), loc="left", fontsize=7.5)
    fig.tight_layout(w_pad=1.2); P.save(fig, out("figF6_pn"))


# ------------------------------------------------------------------------------------------------ G
def figG():
    Q = pd.read_csv(os.path.join(a.results, "v5_odd_proton.csv"))
    cores = [("56", 28, 28, (27, 29)), ("132", 50, 82, (49, 51)), ("208", 82, 126, (81, 83))]
    fig, axs = plt.subplots(2, 3, figsize=(P.WIDTH_FULL, 4.6), gridspec_kw=dict(height_ratios=[1.6, 1.0]), sharex="col")
    for j, (A, Zc, Nc, Zs) in enumerate(cores):
        ax = axs[0, j]
        d = Q[Q.core == int(A)]
        allv, ends = [], {}
        for Z, col, mk in ((Zs[0], "0.45", "s"), (Zs[1], "black", "o")):
            s = d[d.Z == Z].sort_values("N")
            ax.fill_between(s.d, s.value - s.sigma_bound, s.value + s.sigma_bound, color="0.4" if Z == Zs[1] else "0.7", alpha=0.18, lw=0, gid="layout-ok")
            ax.errorbar(s.d, s.value, yerr=s.sigma, fmt=mk + "-", color=col, mfc=col if Z == Zs[1] else "white", ms=3.4, lw=0.9, elinewidth=0.8, zorder=6)
            ends[Z] = s.iloc[-1]
            allv += list(s.value - s.sigma_bound) + list(s.value + s.sigma_bound)
        z0, z1 = ends[Zs[0]], ends[Zs[1]]
        close = abs(z0.d - z1.d) <= 1 and abs(z0.value - z1.value) < 150
        for Z, col in ((Zs[0], "0.45"), (Zs[1], "black")):
            e = ends[Z]
            dy = 0 if not close else (8 if e.value >= ends[Zs[1] if Z == Zs[0] else Zs[0]].value else -8)
            ax.annotate(EL[Z], (e.d, e.value), xytext=(6, dy), textcoords="offset points", fontsize=6.8, color=col, va="center", ha="left",
                        fontweight="bold" if Z == Zs[1] else "normal", zorder=8, bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))
        s = d[d.Z == Zs[1]].sort_values("N")
        span = max(allv) - min(allv)
        lo, hi = min(allv) - 0.25 * span, max(allv) + 0.45 * span
        for m in MODELS:
            ax.plot(s.d, s[m], MLS[m], color=MC[m], lw=1.0, zorder=4)
        # beyond the axes: arrows at the frame (the residual panels below show every model value in full)
        for m in MODELS:
            for dd_, v_ in zip(s.d, s[m]):
                if v_ > hi or v_ < lo:
                    ax.plot(dd_, hi if v_ > hi else lo, "^" if v_ > hi else "v", color=MC[m], ms=3.6, clip_on=False, zorder=7)
        ax.set_ylim(lo, hi)
        ax.axhline(0, color="0.3", lw=0.5); ax.axvline(0.5, color="0.5", lw=0.6, ls=":", gid="layout-ok")
        ax.set_title(f"$^{{{A}}}${EL[Zc]}", fontsize=7.8)
        if j == 0:
            ax.set_ylabel("$C_{\\Delta,n}$ (keV)")
        ax = axs[1, j]
        for m in MODELS:
            ax.plot(s.d, s[m] - s.value, MLS[m], marker=MMK[m], color=MC[m], lw=0.9, ms=2.6)
        ax.fill_between(s.d, -s.sigma_bound, s.sigma_bound, color="0.4", alpha=0.18, lw=0, gid="layout-ok")
        ax.axhline(0, color="0.3", lw=0.5); ax.axvline(0.5, color="0.5", lw=0.6, ls=":", gid="layout-ok")
        r_ = np.concatenate([s[m] - s.value for m in MODELS])
        pad_ = 0.08 * (r_.max() - r_.min())
        ax.set_ylim(r_.min() - pad_, r_.max() + 2.2 * pad_)          # full range: no model value is cut
        ax.set_xlabel(f"$N-{Nc}$")
        if j == 0:
            ax.set_ylabel(T("model − AME2026") + " (keV)")
        ax.text(0.02, 0.95, EL[Zs[1]], transform=ax.transAxes, fontsize=6.6, va="top", fontweight="bold")
    hs = [Line2D([], [], ls="-", marker="o", color="black", ms=3, lw=0.8, label=T("core") + " $Z+1$"),
          Line2D([], [], ls="-", marker="s", color="0.45", mfc="white", ms=3, lw=0.8, label=T("core") + " $Z-1$")] + \
         [Line2D([], [], color=MC[m], lw=1.0, ls=MLS[m], marker=MMK[m], ms=2.6, label=m) for m in MODELS] + \
         [plt.Rectangle((0, 0), 1, 1, color="0.4", alpha=0.18, label=T("worst case"))]
    fig.legend(handles=hs, fontsize=6.3, loc="lower center", ncol=7, frameon=False, bbox_to_anchor=(0.5, -0.005), columnspacing=0.8)
    fig.tight_layout(h_pad=0.5, w_pad=0.8, rect=(0, 0.045, 1, 1)); P.save(fig, out("figG6_odd_proton"))


# ------------------------------------------------------------------------------------------------ I
def figI():
    SC = pd.read_csv(a.screen); E5, E6 = V5["screen"], V6["screen"]
    TR = pd.read_csv(os.path.join(a.results, "v6_screen_trace.csv"))
    fig, axs = plt.subplots(1, 3, figsize=(P.WIDTH_FULL, 2.75), gridspec_kw=dict(width_ratios=[1.15, 1.05, 0.9]))
    ax = axs[0]
    z = SC.z_sys.dropna().values
    bins = np.arange(-6, 6.01, 0.25)
    assert np.max(abs(z))<6
    ax.hist(z, bins=bins, histtype="stepfilled", color="0.75", lw=0, label=T("observed") if "observed" in ZH else "observed")
    limit=np.sqrt(2*np.log(len(z)*0.25/np.sqrt(2*np.pi)))
    xx = np.linspace(-limit,limit,400)
    ax.plot(xx, len(z) * 0.25 * norm.pdf(xx), color=P.OKABE["red"], lw=1.0, label=T("unit normal"))
    ax.set_yscale("log"); ax.set_ylim(0.6, 1500); ax.set_xlim(-6, 6)
    ax.set_xlabel("$z_{\\rm sys}$"); ax.set_ylabel(T("number of filter values"))
    txt = (f"$|z|>2$: {E5['n_gt2']} ({E5['expected_gt2'] * E5['n']:.0f})\n$|z|>3$: {E5['n_gt3']} ({E5['expected_gt3'] * E5['n']:.1f})")
    ax.text(0.97, 0.96, txt, transform=ax.transAxes, ha="right", va="top", fontsize=6.0)
    ax.legend(fontsize=6.0, loc="upper left", handlelength=1.2, borderaxespad=0.3)
    ax.set_title("(a) " + T("distribution of z_sys").replace("z_sys", "$z_{\\rm sys}$"), loc="left", fontsize=7.5)
    ax = axs[1]
    g = TR.groupby(["dom_Z", "dom_N"]).agg(n2=("z_sys", "size"), n3=("z_sys", lambda v: int((abs(v) > 3).sum())), ext=("was_extrap_2020", "first"),
                                          dME=("dom_dME", "first")).reset_index().sort_values(["n2", "n3"], ascending=True)
    y = np.arange(len(g))
    ax.barh(y, g.n2, color=[P.OKABE["sky"] if e else "0.6" for e in g.ext], height=0.7)
    ax.barh(y, g.n3, color="black", height=0.32)
    ax.set_yticks(y); ax.set_yticklabels([f"$^{{{int(r.dom_Z + r.dom_N)}}}${EL[int(r.dom_Z)]}" for r in g.itertuples()], fontsize=6.2)
    for yy, r in zip(y, g.itertuples()):
        ax.text(r.n2 + 0.15, yy, f"{r.dME:+.0f}", va="center", fontsize=6.0, color="0.3")
    ax.set_xlim(0, g.n2.max() + 3.2); ax.set_xlabel(("values with $|z|>2$" if a.lang == "en" else "$|z|>2$ 的值个数"))
    hs = [plt.Rectangle((0, 0), 1, 1, color=P.OKABE["sky"], label=("new coverage" if a.lang=="en" else "新增覆盖")), plt.Rectangle((0, 0), 1, 1, color="0.6", label=T("revised")),
          plt.Rectangle((0, 0), 1, 1, color="black", label="$|z|>3$")]
    ax.legend(handles=hs, fontsize=6.0, loc="lower right", handlelength=1.0, borderaxespad=0.3)
    from matplotlib.ticker import MaxNLocator
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.set_title("(b) " + ("revised input masses" if a.lang == "en" else "修订的输入质量"), loc="left", fontsize=7.5)
    ax = axs[2]
    cands, seen = [], set()
    for z,n,f,axis in [(27,41,'Abar','p'),(39,41,'CD','p'),(33,35,'C','n')]:
        u=SC[(SC.Z==z)&(SC.N==n)&(SC.filt==f)&(SC.axis==axis)].iloc[0]
        assert bool(u.candidate)==(z!=33)
        cands.append(dict(Z=z,N=n,filt=f,axis=axis,z_sys=u.z_sys,z_models=[u['z_'+m] for m in MODELS]))
    ax.axvspan(1.59,2.50,color=".94",zorder=-1)
    for i, c in enumerate(cands):
        ax.plot(i - 0.15, c["z_sys"], "D", color="black", ms=4.2, zorder=5)
        for j, m in enumerate(MODELS):
            ax.plot(i + 0.08 + 0.07 * j, c["z_models"][j], MMK[m], color=MC[m], ms=3.2)
        f = {"Abar": "$\\bar A$", "CD": "$C_\\Delta$", "C": "$C$"}[c["filt"]]
        ax.text(i, 0.04, f"$^{{{c['Z'] + c['N']}}}${EL[c['Z']]}\n{f}$_{c['axis']}$", transform=ax.get_xaxis_transform(), ha="center", va="bottom", fontsize=6.0)
    ax.axhline(0, color="0.3", lw=0.5)
    for yv in (-2, 2):
        ax.axhline(yv, color="0.6", lw=0.5, ls=":", gid="layout-ok")
    ax.set_xticks([]); ax.set_xlim(-0.6, len(cands) - 0.4); ax.set_ylim(-6.5, 10.8); ax.set_yticks(range(-6, 7, 2)); ax.set_ylabel("$z$")   # headroom above z=6 holds the legend
    hs = [Line2D([], [], ls="none", marker="D", color="black", ms=3.6, label="AME2020")] + \
         [Line2D([], [], ls="none", marker=MMK[m], color=MC[m], ms=3, label=m) for m in MODELS]
    ax.legend(handles=hs, fontsize=6.0, loc="upper left", ncol=2, handlelength=0.8, columnspacing=0.5, borderaxespad=0.3,
              title=("AME2026 relative to" if a.lang == "en" else "AME2026 相对于"), title_fontsize=6.0)
    ax.set_title("(c) " + ("selected cases" if a.lang == "en" else "对比核素"), loc="left", fontsize=7.5)
    fig.tight_layout(w_pad=1.0); P.save(fig, out("figI6_screen"))


for n, f in (("figC_chains", figC_chains), ("figC_models", figC_models), ("figD", figD), ("figE", figE), ("figF", figF), ("figG", figG),
             ("figI", figI)):
    if want(n):
        f()
print("v6 figures written to", a.out)
