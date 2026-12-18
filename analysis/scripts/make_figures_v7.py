#!/usr/bin/env python3
"""
make_figures_v7.py -- figure of the recent-measurement analysis (v7_recent.json), English or Chinese labels.

  (a) measured minus AME2026, (b) Pt and Au, (c-f) Ba D3, Roes, K and Abar. TITAN is a cross-check.
USAGE  python3 -I scripts/make_figures_v7.py --results results_ame2026 --out figures_v3 --lang en
"""
import argparse, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from oes import plotstyle as P   # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--results", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--lang", default="en", choices=["en", "zh"])
a = ap.parse_args()
os.makedirs(a.out, exist_ok=True)
P.use_style()
if a.lang == "zh":
    import matplotlib
    matplotlib.rcParams["font.family"] = ["Noto Sans CJK JP", "DejaVu Sans"]
    matplotlib.rcParams["axes.unicode_minus"] = True
    matplotlib.rcParams.update({"mathtext.fontset": "custom", "mathtext.rm": "Noto Sans CJK JP", "mathtext.it": "DejaVu Sans:italic",
                                "mathtext.bf": "DejaVu Sans:bold", "mathtext.sf": "Noto Sans CJK JP", "mathtext.fallback": "stixsans"})
ZH = {"new mass $-$ AME2026 (keV)": "新质量 $-$ AME2026 (keV)", "storage ring (GSI)": "储存环 (GSI)",
      "JYFLTRAP": "JYFLTRAP", "TITAN": "TITAN", "AME2026": "AME2026",
      "AME2026 + GSI": "AME2026 + GSI", "AME2026 + JYFLTRAP": "AME2026 + JYFLTRAP", "AME2020": "AME2020",
      "open: needs an extrapolated mass": "空心：需用外推质量", "Pt": "Pt", "Au": "Au",
      "(a) recent measurements": "(a) 近期测量", "(b) Pt, Au across $N=126$": "(b) 跨越 $N=126$ 的 Pt、Au",
      "(c) Ba across $N=90$": "(c) 跨越 $N=90$ 的 Ba", "(d) Ba across $N=90$": "(d) 跨越 $N=90$ 的 Ba"}
T = (lambda s: ZH.get(s, s)) if a.lang == "zh" else (lambda s: s)
R = json.load(open(os.path.join(a.results, "v7_recent.json")))
MODELS = ["WS4", "HFB-27", "FRDM-2012", "BSkG4"]
MC = P.MODEL_COLORS
MLS = {"WS4": "-", "HFB-27": "--", "FRDM-2012": "-.", "BSkG4": ":"}
SC = {"GSI2026": P.OKABE["red"], "JYFL2026": P.OKABE["blue"], "TITAN2026": P.OKABE["green"]}
SL = {"GSI2026": "storage ring (GSI)", "JYFL2026": "JYFLTRAP", "TITAN2026": "TITAN"}

import numpy as np
fig=plt.figure(figsize=(7.15,8.05))
gs=fig.add_gridspec(3,2,height_ratios=[1,1.44,1.44],left=.09,right=.986,bottom=.092,top=.971,hspace=.41,wspace=.265)
axs=np.empty((3,2),dtype=object)
overview={}
for i,j in np.ndindex(3,2):
    if i==0:
        axs[i,j]=fig.add_subplot(gs[i,j])
    else:
        pair=gs[i,j].subgridspec(2,1,height_ratios=[2.15,1],hspace=.1)
        axs[i,j]=fig.add_subplot(pair[0])
        overview[axs[i,j]]=fig.add_subplot(pair[1],sharex=axs[i,j])
        axs[i,j].tick_params(labelbottom=False)

# (a)
ax = axs[0, 0]
C = R["compare"]
order = sorted(C, key=lambda c: ({"GSI2026": 0, "JYFL2026": 1, "TITAN2026": 2}[c["source"]], c["Z"], c["A"]))
for i, c in enumerate(order):
    s = (c["sigma"] ** 2 + c["sig26"] ** 2) ** 0.5
    open_ = c["source"] == "TITAN2026"
    ax.errorbar(i, c["d26"], yerr=s, fmt="o", ms=3.2, color=SC[c["source"]], mfc="white" if open_ else SC[c["source"]], lw=0.8,
                label=T(SL[c["source"]]) if c is next(x for x in order if x["source"] == c["source"]) else None)
ax.axhline(0, color="0.3", lw=0.5)
ax.set_xticks(range(len(order)))
ax.set_xticklabels([f"$^{{{c['A']}}}${c['el']}" for c in order], rotation=90, fontsize=6.2)
ax.set_ylabel(T("new mass $-$ AME2026 (keV)"), fontsize=7.4)
ax.margins(y=.22); ax.set_ylim(top=235)
ax.legend(fontsize=6.2, loc="upper right", handletextpad=0.3, borderaxespad=0.3)
ax.set_title(T("(a) recent measurements"), fontsize=7.6, loc="left")
# (b) R^OES of Pt and Au, N = 122..128
ax = axs[0, 1]
U = [r for r in R["updates"]["GSI2026"] if r["filt"] == "Roes" and r["Z"] in (78, 79)]
for Z, mk, el in ((78, "o", "Pt"), (79, "s", "Au")):
    rr = sorted([r for r in U if r["Z"] == Z], key=lambda r: r["N"])
    for k, (key, sk, col, lab, dx) in enumerate((("ame", "sig_ame", "0.25", "AME2026", -0.12), ("new", "sig_new", P.OKABE["orange"], "AME2026 + GSI", 0.12))):
        for r in rr:
            if not 124 <= r["N"] <= 127:                       # N >= 128 needs several extrapolated masses
                continue
            assert -1050<r[key]-r[sk]<=r[key]+r[sk]<1100
            ax.errorbar(r["N"] + dx, r[key], yerr=r[sk], fmt=mk, ms=3.0, color=col, mfc=col if r["experimental"] else "white", lw=0.7,
                        label=f"{T(el)}, {T(lab)}" if r is rr[0] else None)
ax.axhline(0, color="0.3", lw=0.5); ax.axvline(126, color="0.6", lw=0.5, ls="--", zorder=0)
ax.set_xlabel("$N$", fontsize=7.4); ax.set_ylabel("$R^{\\rm OES}_n$ (keV)", fontsize=7.4)
ax.set_ylim(-1050, 1100); ax.set_xlim(123.4, 127.6); ax.set_xticks(range(124,128))
ax.legend(fontsize=6.0, loc="lower left", ncol=2, handletextpad=0.3, columnspacing=0.8, borderaxespad=0.3,
          title=T("open: needs an extrapolated mass"), title_fontsize=6.0)
ax.set_title(T("(b) Pt, Au across $N=126$"), fontsize=7.6, loc="left")
# (c), (d) Ba
for ax, name, ylab, title, yl in ((axs[1, 0], "D3", "$\\Delta^{(3)}_n$ (keV)", "(c) Ba across $N=90$", None),
                                 (axs[1, 1], "Roes", "$R^{\\rm OES}_n$ (keV)", "(d) Ba across $N=90$", None), (axs[2,0],"K","$K$ (keV)","(e) Ba",None), (axs[2,1],"Abar",r"$\bar A$ (keV)","(f) Ba",None)):
    ser = R["ba"][name]
    shift=.5 if name in ("K","Abar") else 0
    sub=overview[ax]
    x=[v["N"]+shift for v in ser]
    for m in MODELS:
        target=sub if m=="HFB-27" else ax
        target.plot(x,[v[m] for v in ser],MLS[m],color=MC[m],lw=.95,label=m,
                    marker="." if target is sub else None,ms=3)
    sub.set_facecolor("#f6f7fa")
    sub.grid(axis="y",color=".87",lw=.4)
    sub.tick_params(labelsize=6.4)
    sub.set_ylabel("HFB-27 (keV)",fontsize=6.5,color=MC["HFB-27"])
    sub.axvline(90,color=".65",lw=.5,ls="--",zorder=0)
    if name!="D3": sub.axhline(0,color=".55",lw=.45,zorder=0)
    for v in ser:
        point=v["AME2026+JYFL"]
        if point and point[2]:
            sub.errorbar(v["N"]+shift,point[0],yerr=point[1],color="0.15",fmt="s",mfc=P.OKABE["orange"],mew=.35,ms=3,lw=.6)
    sub.margins(y=.18)
    bottom,top=sub.get_ylim()
    assert len(x)==11 and all(bottom<row["HFB-27"]<top for row in ser)
    for key,col,mk,dx,lab in (("AME2020","0.55","D",-.16,"AME2020"),("AME2026","0.1","o",0,"AME2026"),("AME2026+JYFL",P.OKABE["orange"],"s",.16,"AME2026 + JYFLTRAP")):
        pts=[v for v in ser if v[key] and v[key][2]]
        ax.errorbar([v["N"]+shift+dx for v in pts],[v[key][0] for v in pts],yerr=[v[key][1] for v in pts],fmt=mk,color=col,ms=3,capsize=1,lw=.7,label=T(lab))
    lo,hi={"D3":(700,1250),"Roes":(-380,210),"K":(-310,530),"Abar":(-380,190)}[name]
    ax.set_ylim(lo,hi)
    for v in ser:
        for key in ("AME2020","AME2026","AME2026+JYFL"):
            if v[key] and v[key][2]:
                y,u=v[key][:2]
                assert lo<y-u<=y+u<hi
        assert all(lo<v[m]<hi for m in MODELS if m!="HFB-27")
    if shift:
        ax.set_xticks([i+.5 for i in range(86,97,2)])
    ax.grid(axis="y",color=".9",linewidth=.4)
    ax.axvline(90, color="0.6", lw=0.5, ls="--", zorder=0)
    if name != "D3":
        ax.axhline(0, color="0.3", lw=0.5)
    sub.set_xlabel("$N+1/2$" if shift else "$N$", fontsize=7.4); ax.set_ylabel(ylab, fontsize=7.4);  ax.set_xlim(85.5+shift,96.5+shift)
    ax.set_title(T(title), fontsize=7.6, loc="left")
h, l = axs[1, 0].get_legend_handles_labels()
h2,l2=overview[axs[1,0]].get_legend_handles_labels()
fig.legend(h2+h, l2+l, fontsize=6.2, loc="lower center", ncol=7, handletextpad=0.3, columnspacing=0.9, handlelength=1.8,
           bbox_to_anchor=(0.5, 0.004), frameon=False)

P.save(fig, os.path.join(a.out, "figJ7_recent"))
print("figJ7_recent written to", a.out)
