#!/usr/bin/env python3
"""
make_tables.py -- write every LaTeX table of the paper from results/results.json.

USAGE   python3 -I scripts/make_tables.py --results results --out paper/tables
Each table is a self-contained tabular (booktabs) in its own .tex file, \\input by the paper.
No number is typed by hand: edit the analysis, rerun, and the tables follow.
"""
import argparse, os, json, sys
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from oes.plotstyle import ELEMENTS  # noqa: E402
ap = argparse.ArgumentParser(); ap.add_argument("--results", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--lang", default="en", choices=["en", "zh"])
a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)

# Chinese edition: the same tables with translated headers/labels (numbers untouched).
# Replacements are applied longest-first to the finished LaTeX of each table.
ZH = [("odd--even indicator (pairing $+$ mean field)", "奇偶指标（对关联 $+$ 平均场）"),
      ("gradient of $\\Delta^{(3)}$ over two neutrons", "$\\Delta^{(3)}$ 隔两个中子的梯度"),
      ("shell curvature, OES-free", "壳曲率，不含奇偶效应"), ("OES gradient, curvature-free", "奇偶梯度，不含曲率"),
      ("curvature of $\\Delta^{(3)}$", "$\\Delta^{(3)}$ 的曲率"), ("odd-nucleon contrast of the gradient", "梯度的奇核子对比"),
      ("12 nuclides, 3 chains", "12 个核素，3 条链"), ("Masses used", "所用质量"), ("Measures", "测量对象"), ("Filter", "滤波器"),
      ("$A$ range", "$A$ 范围"), ("explained variance (residual rms, keV)", "解释方差（残差均方根，keV）"),
      ("exp.\\ rms", "实验均方根"), ("mean [68\\%]", "均值 [68\\%]"), ("odd $x$", "奇 $x$"), ("even $x$", "偶 $x$"),
      ("rest ($n$)", "其余（中子）"), ("rest ($p$)", "其余（质子）"), ("Closure", "闭壳"), ("chains", "链数"),
      ("mean $\\Delta^{(3)}$ (keV)", "$\\Delta^{(3)}$ 均值 (keV)"), ("rms resid.\\ (keV)", "残差均方根 (keV)"),
      ("Nucleon", "核子"), ("parity", "宇称"), ("exp.\\,$-$\\,model (keV)", "实验\\,$-$\\,模型 (keV)"), ("Chain", "链"),
      ("window", "窗口"), ("chart mean", "全图平均"), ("Axis", "方向"), ("rms $R_n^", "均方根 $R_n^"), ("rms $R_p^", "均方根 $R_p^"),
      (" & neutron & ", " & 中子 & "), ("neutron & ", "中子 & "), ("proton & ", "质子 & "), (" & odd & ", " & 奇 & "), (" & even & ", " & 偶 & "),
      ("min$|z|$", "最小$|z|$"), ("exp.", "实验")]
ZH.sort(key=lambda t: -len(t[0]))
R = json.load(open(os.path.join(a.results, "results.json")))
MODELS = ["WS4", "HFB-27", "FRDM-2012", "BSkG4"]


def w(name, body):
    if a.lang == "zh":
        for en, zh in ZH:
            body = body.replace(en, zh)
    open(os.path.join(a.out, name), "w").write(body)


def sgn(x, nd=0):
    s = f"{x:+.{nd}f}"
    return s.replace("-", "$-$")


# T1 kernels
nm, n2 = R["identities"]["nmass"], R["identities"]["kernel_norm2"]
rows = [("D3", "$\\Delta^{(3)}$", "$N\\!-\\!1,N,N\\!+\\!1$", "odd--even indicator (pairing $+$ mean field)"),
        ("Roes", "$R_n,\\;R_n^{\\mathrm{OES}}$", "$N\\!+\\!1,N,N\\!-\\!2,N\\!-\\!3$", "gradient of $\\Delta^{(3)}$ over two neutrons"),
        ("K", "$K$", "$N\\!+\\!2\\ldots N\\!-\\!3$", "shell curvature, OES-free"),
        ("Abar", "$\\bar A$", "$N\\!+\\!2\\ldots N\\!-\\!3$", "OES gradient, curvature-free"),
        ("G", "$G_{\\mathrm{OES}}$", "$N_0\\!-\\!3\\ldots N_0\\!+\\!4$", "curvature of $\\Delta^{(3)}$"),
        ("C", "$C$", "12 nuclides, 3 chains", "odd-nucleon contrast of the gradient")]
b = "\\begin{tabular}{llccl}\n\\toprule\nFilter & Masses used & $n$ & $\\sum w^2$ & Measures\\\\\n\\midrule\n"
for k, lab, ms, meas in rows:
    b += f"{lab} & {ms} & {nm[k]} & {n2[k]:.2f} & {meas}\\\\\n"
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_kernels.tex", b)

# T2 rms by A
b = "\\begin{tabular}{lrr}\n\\toprule\n$A$ range & rms $R_n^{\\mathrm{OES}}$ (keV) & rms $R_p^{\\mathrm{OES}}$ (keV)\\\\\n\\midrule\n"
for k in R["rms_by_A"]["n"]:
    b += f"{k.replace('-', '--')} & {R['rms_by_A']['n'][k]:.0f} & {R['rms_by_A']['p'][k]:.0f}\\\\\n"
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_rms_A.tex", b)

# T3 post-closure
b = ("\\begin{tabular}{lrrcccrrrr}\n\\toprule\nClosure & $n$ & chains & mean [68\\%] & odd $x$ & even $x$ & WS4 & HFB-27 & FRDM-2012 & BSkG4\\\\\n"
     "\\midrule\n")
for p in R["post_closure"]:
    lab = ("$N=" if p["axis"] == "n" else "$Z=") + f"{p['M']}$"
    f = lambda m, lo, hi: f"{sgn(m)} [{lo:.0f}, {hi:.0f}]".replace("-", "$-$")
    b += (f"{lab} & {p['n']} & {p['n_chains']} & {f(p['mean'], p['lo68'], p['hi68'])} & {f(p['odd_mean'], p['odd_lo68'], p['odd_hi68'])}"
          f" & {f(p['even_mean'], p['even_lo68'], p['even_hi68'])} & " + " & ".join(sgn(p[m]) for m in MODELS) + "\\\\\n")
for ax, lab in (("n", "rest ($n$)"), ("p", "rest ($p$)")):
    r = R[f"rest_{ax}"]
    ci = f"[{r['lo68']:.0f}, {r['hi68']:.0f}]".replace("-", "$-$")
    b += f"{lab} ($A\\ge40$) & {R['global_' + ax]['n']} & & {sgn(r['mean'])} {ci} & & & & & &\\\\\n"
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_post_closure.tex", b)

# T4 model hierarchy (neutrons and protons)
mr = pd.DataFrame(R["model_rms"])
names = {"K": "$K$", "G": "$G_{\\mathrm{OES}}$", "Roes": "$R^{\\mathrm{OES}}$", "Abar": "$\\bar A$", "C": "$C$"}
b = "\\begin{tabular}{llrr" + "r" * 4 + "}\n\\toprule\n & & & exp.\\ rms & \\multicolumn{4}{c}{explained variance (residual rms, keV)}\\\\\n"
b += "\\cmidrule(lr){5-8}\nAxis & Filter & $n$ & (keV) & WS4 & HFB-27 & FRDM-2012 & BSkG4\\\\\n\\midrule\n"
for ax in ("n", "p"):
    for f in ("K", "G", "Roes", "Abar", "C"):
        e = mr[(mr.axis == ax) & (mr.filt == f) & (mr.model == "Experiment")].iloc[0]
        cells = []
        for m in MODELS:
            r = mr[(mr.axis == ax) & (mr.filt == f) & (mr.model == m)].iloc[0]
            cells.append(f"{r.explained:+.2f} ({r.rms:.0f})".replace("-", "$-$"))
        b += f"{'neutron' if ax == 'n' else 'proton'} & {names[f]} & {int(e.n)} & {e.rms:.0f} & " + " & ".join(cells) + "\\\\\n"
    if ax == "n":
        b += "\\midrule\n"
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_models.tex", b)

# T5 pairing law
b = "\\begin{tabular}{llrrrrrr}\n\\toprule\nNucleon & parity & $n$ & $c$ (MeV) & $\\alpha$ & $\\beta$ & mean $\\Delta^{(3)}$ (keV) & rms resid.\\ (keV)\\\\\n\\midrule\n"
for ax in ("n", "p"):
    for par in ("odd", "even"):
        f = R["pairing_law"][f"{ax}_{par}"]; e = f["perr"]
        b += (f"{'neutron' if ax == 'n' else 'proton'} & {par} & {f['n']} & {f['c']/1000:.2f}$\\pm${e[0]/1000:.2f} & "
              f"{f['alpha']:.3f}$\\pm${e[1]:.3f} & {f['beta']:.2f}$\\pm${e[2]:.2f} & {f['mean_D3']:.0f} & {f['rms_resid']:.0f}\\\\\n")
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_pairing_law.tex", b)

# T6 anomalies
el = {35: "Br", 34: "Se", 33: "As", 48: "Cd", 19: "K", 20: "Ca", 31: "Ga", 65: "Tb", 30: "Zn", 21: "Sc", 26: "Fe", 23: "V", 22: "Ti", 39: "Y", 36: "Kr", 29: "Cu"}
b = "\\begin{tabular}{llrrrrrrr}\n\\toprule\nChain & window & $G_{\\mathrm{exp}}$ (keV) & \\multicolumn{4}{c}{exp.\\,$-$\\,model (keV)} & min$|z|$\\\\\n"
b += "\\cmidrule(lr){4-7}\n & & & WS4 & HFB-27 & FRDM-2012 & BSkG4 & \\\\\n\\midrule\n"
for t in R["anomalies_top"][:12]:
    if t["axis"] == "n":
        ch, win = f"{ELEMENTS[int(t['Z'])]} ($Z$={t['Z']})", f"$N$={t['start']}--{t['start'] + 3}"
    else:
        ch, win = f"$N$={t['N']}", f"$Z$={t['start']}--{t['start'] + 3}"
    b += (f"{ch} & {win} & {sgn(t['G'])}$\\pm${t['sigma']:.0f} & " + " & ".join(sgn(t['d_' + m]) for m in MODELS)
          + f" & {t['zmin']:.2f}\\\\\n")
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_anomalies.tex", b)

# T7 odd-nucleon quenching examples
ex = R["odd_nucleon_examples"]
b = "\\begin{tabular}{lrrrrrrrr}\n\\toprule\n$d=N-M$ & $-2$ & $-1$ & 0 & 1 & 2 & 3 & 4 & 5\\\\\n\\midrule\n"
for lab, M in (("Sb", 82), ("Bi", 126), ("Y", 50), ("Sc", 28)):
    vals = {int(r["N"]) - M: r["CD"] for r in ex[lab]}
    b += f"{lab} ($M$={M}) & " + " & ".join((sgn(vals[d]) if d in vals else "--") for d in range(-2, 6)) + "\\\\\n"
prof = pd.DataFrame(R["odd_nucleon_profile"]); pn = prof[prof.axis == "n"].set_index("d")
b += "chart mean & " + " & ".join(sgn(pn.loc[d, "mean"]) for d in range(-2, 6)) + "\\\\\n"
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_quenching.tex", b)
print("tables written:", sorted(os.listdir(a.out)))
