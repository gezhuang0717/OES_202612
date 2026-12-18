"""Redraw the four mass-filter comparisons. See README.md for inputs."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from types import SimpleNamespace
import argparse, os, sys, json
import numpy as np, pandas as pd
from matplotlib.lines import Line2D  # noqa: E402
MAGIC = (8, 20, 28, 50, 82, 126)
WIDTH_FULL = 6.4      # inches = text width of the paper (A4, 2.3 cm margins) -> fonts print at their nominal size
WIDTH_HALF = 3.4      # inches, one column

# Okabe-Ito colour-blind-safe palette for categorical series
OKABE = {"black": "#000000", "orange": "#E69F00", "sky": "#56B4E9", "green": "#009E73",
         "yellow": "#F0E442", "blue": "#0072B2", "red": "#D55E00", "purple": "#CC79A7",
         "grey": "#7F7F7F"}
MODEL_COLORS = {"WS4": OKABE["blue"], "HFB-27": OKABE["red"], "FRDM-2012": OKABE["green"],
                "BSkG4": OKABE["purple"], "Experiment": "#000000"}


def use_style():
    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 8, "axes.labelsize": 8.5,
        "axes.titlesize": 8.5, "legend.fontsize": 7, "xtick.labelsize": 7.5,
        "ytick.labelsize": 7.5, "axes.linewidth": 0.6, "xtick.major.width": 0.6,
        "ytick.major.width": 0.6, "xtick.direction": "in", "ytick.direction": "in",
        "xtick.top": True, "ytick.right": True, "lines.linewidth": 1.0,
        "lines.markersize": 3.5, "errorbar.capsize": 1.5, "legend.frameon": False,
        "savefig.dpi": 300, "figure.dpi": 150, "pdf.fonttype": 42, "ps.fonttype": 42,
        "mathtext.fontset": "dejavusans", "axes.titlepad": 4,
    })
ELEMENTS = ("n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr "
            "Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu "
            "Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg "
            "Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og").split()

def save(fig,stem):
    fig.canvas.draw()
    for i,ax in enumerate(fig.axes):
        x0,x1=ax.get_xlim()
        y0,y1=ax.get_ylim()
        # Auxiliary reference lines use blended transforms and are excluded.
        for artist in ax.lines:
            if artist.get_transform()!=ax.transData:continue
            pts=artist.get_xydata()
            pts=pts[np.isfinite(pts).all(axis=1)]
            if len(pts):
                assert ((pts[:,0]>x0)&(pts[:,0]<x1)&(pts[:,1]>y0)&(pts[:,1]<y1)).all(),(stem,i,pts.min(0),pts.max(0))
        for bar in ax.collections:
            if isinstance(bar,matplotlib.collections.LineCollection):
                for seg in bar.get_segments():
                    if len(seg):assert np.all((seg[:,1]>y0)&(seg[:,1]<y1)),(stem,i,seg)
        print(os.path.basename(stem),i+1,round(y0,3),round(y1,3))
    for ext in ['pdf','png']:fig.savefig(stem+'.'+ext,dpi=300,bbox_inches='tight',pad_inches=.05)
    plt.close(fig)
P=SimpleNamespace(**globals().copy())

ap = argparse.ArgumentParser()
ap.add_argument("--results", required=True)
ap.add_argument("--out", required=True); ap.add_argument("--lang", default="en", choices=["en", "zh"])

ap.add_argument("--fig9",action="store_true")
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True)
P.use_style()
if a.lang == "zh":
    from matplotlib import font_manager
    from fontTools.ttLib import TTFont
    import tempfile
    temp=tempfile.TemporaryDirectory()
    face=os.path.join(temp.name,'sc.otf')
    TTFont('/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc',fontNumber=2).save(face)
    font_manager.fontManager.addfont(face)
    matplotlib.rcParams["font.family"] = ["Noto Sans CJK SC", "DejaVu Sans"]
    matplotlib.rcParams["axes.unicode_minus"] = True
    matplotlib.rcParams.update({"mathtext.fontset": "custom", "mathtext.rm": "Noto Sans CJK SC", "mathtext.it": "DejaVu Sans:italic",
                                "mathtext.bf": "DejaVu Sans:bold", "mathtext.sf": "Noto Sans CJK SC", "mathtext.fallback": "stixsans"})
ZH = {"neutron number N": "中子数 N", "distance from closure": "与壳闭合的距离", "window means": "窗口均值",
      "neutron closures": "中子壳闭合", "mean": "均值", "observed": "观测", "below": "下方", "above": "上方", "reference": "参考",
      "95%": "95%", "simultaneous (14)": "联合（14 个）", "models": "模型", "spread by parity": "按宇称的离散",
      "even-N increments, σ_E (keV)": "偶 N 增量 σ_E (keV)", "odd-N increments, σ_O (keV)": "奇 N 增量 σ_O (keV)",
      "signed contrast": "带符号的对比量", "neighbour correlation": "相邻关联", "correlation ρ₁ of neighbouring odd nuclei": "相邻奇核关联 ρ₁",
      "moment estimate": "矩估计", "largest mass uncertainty in the pair (keV)": "配对中最大的质量不确定度 (keV)",
      "uncertainty cuts": "不确定度截断", "all": "全部", "by parity class": "按核子数奇偶性分类", "data and null surfaces": "数据与零假设质量面",
      "negative at odd Z": "奇 Z 为负", "aligned ρ": "对齐 ρ", "partial ρ | A, I": "偏 ρ | A, I", "AME2026 data": "AME2026 数据",
      "white noise": "白噪声", "pairing": "对能", "odd-odd pn": "奇奇 pn", "shell": "壳", "Wigner": "Wigner", "all five": "五项之和",
      "LD": "液滴", "odd-proton contrast": "奇质子对比", "model − AME2026": "模型 − AME2026", "core": "核芯",
      "distribution of z_sys": "z_sys 分布", "unit normal": "标准正态", "number of filter values": "滤波值个数",
      "values beyond |z| = 2 by revised mass": "按修订质量归类的 |z| > 2 值", "first measured": "首次测量",
      "revised": "修订", "even": "偶", "odd": "奇", "fraction / correlation": "比例 / 相关系数", "upper bound": "上界",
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
def figC_models():
    pick = [(20, (24, 38), (28, 32, 34)), (28, (30, 52), (40, 50)), (40, (50, 70), (50, 56, 60)), (50, (66, 88), (82,)),
            (64, (82, 102), (82, 90)), (82, (112, 134), (126,))]
    fig, axs = plt.subplots(2, 6, figsize=(7, 4.3), sharex="col")
    for j, (Z, (n0, n1), mags) in enumerate(pick):
        for i, (col, lab) in enumerate((("D3", "$\\Delta^{(3)}_n$ (keV)"), ("Roes", "$R^{\\rm OES}_n$ (keV)"))):
            ax = axs[i, j]
            e = CHN[(CHN.source == "AME2026") & (CHN.Z == Z) & (CHN.N >= n0) & (CHN.N <= n1) & CHN.all_measured.astype(bool)].sort_values("N")
            for m in MODELS:
                s = CHN[(CHN.source == m) & (CHN.Z == Z) & (CHN.N >= n0) & (CHN.N <= n1)].sort_values("N")
                s = s[s.N.isin(e.N)]
                ax.plot(s.N, s[col], MLS[m], color=MC[m], lw=0.9, label=m)
            ax.errorbar(e.N, e[col], yerr=propagated(e,col), fmt="o-", capsize=1.3, elinewidth=.7, lw=.65, color="black", ms=2.6, zorder=6, label="AME2026")
            for m_ in mags:
                ax.axvline(m_, color="0.6", lw=0.5, ls="--", zorder=0)
            ax.axhline(0, color="0.3", lw=0.4)
            ax.margins(y=.13)
            ax.autoscale_view(scalex=False)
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
    fig = plt.figure(figsize=(7, 6.2))
    gs = fig.add_gridspec(2, 2, height_ratios=[1.0, 1.0], width_ratios=[1.25, 1.0])
    axs = [fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[1, :]), fig.add_subplot(gs[0, 1])]
    ax = axs[0]
    cols = {28: P.OKABE["orange"], 50: P.OKABE["blue"], 82: P.OKABE["green"], 126: P.OKABE["purple"]}
    ax.axvspan(-5.4, -1.6, color="0.92", lw=0, gid="layout-ok"); ax.axvspan(2.6, 6.4, color="0.92", lw=0, gid="layout-ok")
    rf = C5["reference"]["n"]
    ax.axhspan(rf["ci95"][0], rf["ci95"][1], color="0.6", alpha=0.35, lw=0, gid="layout-ok")

    for i, M in enumerate((28, 50, 82, 126)):
        s = pr[(pr.axis == "n") & (pr.M == M) & (pr.d >= -7) & (pr.d <= 8)]
        ins = np.isfinite(s["mean"])
        off = (i - 1.5) * 0.12

        ax.errorbar(s.d[ins] + off, s["mean"][ins], yerr=[(s["mean"] - s.lo)[ins], (s.hi - s["mean"])[ins]], fmt="o", color=cols[M], ms=2.4,
                    elinewidth=0.6, label=f"$N={M}$")
        ax.plot(s.d + off, s["mean"].where(ins), "-", color=cols[M], lw=0.8)
    ax.axhline(0, color="0.3", lw=0.5); ax.axvline(0, color="0.4", lw=0.6, ls=":", gid="layout-ok")
    ax.set_xlabel(T("distance from closure") + " $N-M$"); ax.set_ylabel("$R^{\\rm OES}_n$ (keV)")
    ax.set_xticks(range(-6,9,2)); ax.set_xlim(-7.6, 8.6); ax.margins(y=.14)
    ax.legend(fontsize=6.0, loc="upper center", bbox_to_anchor=(.5,-.21), ncol=4, handlelength=1.0, columnspacing=0.8, borderaxespad=0.3, framealpha=0.9)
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
    ax.set_ylim(min(allv)-55,max(allv)+55); ax.set_xlim(-0.6, len(order) - 0.4)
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
    ax.set_xlabel("$N$"); ax.set_ylabel("$R^{\\rm OES}_p$ (keV)"); ax.margins(y=.18); ax.set_xlim(z82.N.min()-1, z82.N.max()+1)
    ax.legend(fontsize=6.0, loc="upper center", bbox_to_anchor=(.5,-.21), ncol=3, handlelength=0.9, columnspacing=0.5, borderaxespad=0.3, framealpha=0.9)
    ax.set_title("(c) $Z=77$–80 ($Z=82$, " + T("below") + ")", loc="left", fontsize=7.5)
    fig.tight_layout(w_pad=1.0, h_pad=1.2); P.save(fig, out("figD6_closures"))


# ------------------------------------------------------------------------------------------------ E
def logticks(ax):
    from matplotlib.ticker import FixedLocator, NullFormatter, FixedFormatter
    tk = [100, 200, 500, 1000, 2000, 5000]
    ax.xaxis.set_major_locator(FixedLocator(tk)); ax.xaxis.set_major_formatter(FixedFormatter([str(t) for t in tk]))
    ax.xaxis.set_minor_formatter(NullFormatter())


def figF():
    V = pd.read_csv(os.path.join(a.results, "v5_pn.csv")); PN = V5["pn"]; NL = V6["odd_proton"]["null"]
    fig, axs = plt.subplots(1, 2, figsize=(7, 3.8), gridspec_kw=dict(width_ratios=[1, 1.15]))
    ax = axs[0]
    YA = (V.CD.min()-430,V.CD.max()+430)
    cls = [(0, 0, P.OKABE["blue"], "o"), (0, 1, P.OKABE["blue"], "s"), (1, 0, P.OKABE["orange"], "o"), (1, 1, P.OKABE["orange"], "s")]
    for zp, np_, col, mk in cls:
        s = V[(V.Z % 2 == zp) & (V.N % 2 == np_)]
        y = s.CD.values; x = s.dVpn.values
        ins = (y >= YA[0]) & (y <= YA[1])
        ax.plot(x[ins], y[ins], mk, color=col, ms=1.7, alpha=0.55, mew=0, rasterized=True)
        assert ins.all()
    r_ = lambda k: f"{PN[k]['rho']:+.2f}".replace("-", "\u2212")
    ax.text(0.03, 0.97, ("even $Z$" if a.lang == "en" else "偶 $Z$") + f": $\\rho$ = {r_('Zeven_Neven')}, {r_('Zeven_Nodd')}", transform=ax.transAxes,
            ha="left", va="top", fontsize=6.2, color=P.OKABE["blue"])
    ax.text(0.03, 0.03, ("odd $Z$" if a.lang == "en" else "奇 $Z$") + f": $\\rho$ = {r_('Zodd_Neven')}, {r_('Zodd_Nodd')}", transform=ax.transAxes,
            ha="left", va="bottom", fontsize=6.2, color=P.OKABE["orange"])
    hs = [Line2D([], [], ls="none", marker="o", color="0.35", ms=3, label=T("even") + " $N$"),
          Line2D([], [], ls="none", marker="s", color="0.35", ms=3, label=T("odd") + " $N$")]
    ax.legend(handles=hs, fontsize=6.0, loc="lower left", bbox_to_anchor=(0.01,.70), handlelength=0.8, borderaxespad=0.3, framealpha=0.9)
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
    fig, axs = plt.subplots(3, 3, figsize=(7, 6.7), gridspec_kw=dict(height_ratios=[1.1,1.1,1]), sharex="col")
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
        ax.set_xlim(d.d.min()-.65,d.d.max()+2.1)
        ax.margins(y=.16)
        ax.set_title("$^{"+A+"}$"+EL[Zc]+"     "+EL[Zs[0]]+" / "+EL[Zs[1]],fontsize=8)
        for k in (1,2):
            ax=axs[k,j]
            offset=0 if k==1 else s.value
            ax.fill_between(s.d,s.value-offset-s.sigma_bound,s.value-offset+s.sigma_bound,color="0.45",alpha=.22,lw=0)
            for m in MODELS:
                ax.plot(s.d,s[m]-offset,MLS[m],color=MC[m],marker=MMK[m],ms=2.65,lw=.95)
            if k==1:ax.plot(s.d,s.value,"o-",color="black",ms=3,lw=.95,zorder=6)
            ax.margins(y=.17)
            ax.text(.96,.92,EL[Zs[1]],ha="right",va="top",transform=ax.transAxes,fontsize=7,fontweight="bold")
        for ax in axs[:,j]:
            ax.axvline(0,color="0.55",lw=.65,ls=":",zorder=0)
            ax.axhline(0,color="0.55",lw=.55,zorder=0)
            ax.set_xticks(np.arange(np.ceil(d.d.min()/2)*2,d.d.max()+1,2))
            ax.grid(axis="y",color=".91",linewidth=.4)
            ax.tick_params(labelsize=7)
        axs[2,j].set_xlabel(f"$N-{Nc}$")
        if j==0:
            for ax,lab in zip(axs[:,0],["AME2026","模型与实验" if a.lang=="zh" else "Models and data",T("model − AME2026")]):
                ax.set_ylabel(lab+" (keV)",fontsize=7.6)
    hs = [Line2D([], [], ls="-", marker="o", color="black", ms=3, lw=0.8, label=T("core") + " $Z+1$"),
          Line2D([], [], ls="-", marker="s", color="0.45", mfc="white", ms=3, lw=0.8, label=T("core") + " $Z-1$")] + \
         [Line2D([], [], color=MC[m], lw=1.0, ls=MLS[m], marker=MMK[m], ms=2.6, label=m) for m in MODELS] + \
         [plt.Rectangle((0, 0), 1, 1, color="0.4", alpha=0.18, label=T("upper bound")+r" $\pm\sigma_{\max}$")]
    fig.legend(handles=hs, fontsize=6.3, loc="lower center", ncol=7, frameon=False, bbox_to_anchor=(0.5, -0.005), columnspacing=0.8)
    fig.tight_layout(h_pad=0.5, w_pad=0.8, rect=(0, 0.045, 1, 1)); P.save(fig, out("figG6_odd_proton"))

figG()
if not a.fig9:
    figC_models()
    figD()
    figF()
