#!/usr/bin/env python3
"""
make_tables_v3.py -- the tables added in v3 (edition comparison, revisions with their AME2026
notes, the 162Tb case, screen drivers, Sb versus Bi, validation summary), in English or Chinese.
Every number comes from results_ame2026/v3_facts.json (scripts/make_v3_macros.py); only the
words differ between --lang en and --lang zh, so the two editions carry identical tables.

USAGE  python3 -I scripts/make_tables_v3.py --facts results_ame2026/v3_facts.json --out paper_v3/tables_en --lang en
"""
import argparse, os, json, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from oes.plotstyle import ELEMENTS   # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--facts", required=True); ap.add_argument("--out", required=True)
ap.add_argument("--lang", default="en", choices=["en", "zh"])
a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
X = json.load(open(a.facts)); f, L = X["facts"], X["lists"]
zh = a.lang == "zh"
t = lambda en, cn: cn if zh else en


def num(x, nd=0, sign=False):
    s = f"{x:+.{nd}f}" if sign else f"{x:.{nd}f}"
    return s.replace("-", "$-$")


def nuc(Z, N):
    return f"$^{{{Z + N}}}$" + ELEMENTS[Z]


def w(name, body):
    open(os.path.join(a.out, name), "w").write(body)


# ---------------------------------------------------------------- edition comparison
rows = [(t("measured masses in both editions", "两版均为测量值的质量"), "MeasBoth"),
        (t("newly measured (was extrapolated)", "新测量（原为外推）"), "NewMeas"),
        (t("new nuclides", "新增核素"), "NewNuc"),
        (t("measured, now extrapolated", "原为测量、现为外推"), "NowExtrap"),
        (t("revised by $>3\\sigma_{\\rm old}$ and $\\ge0.5$ keV", "修订 $>3\\sigma_{\\rm old}$ 且 $\\ge0.5$ keV"), "Revised"),
        (t("\\quad excluded: $>3\\sigma$ but $<0.5$ keV", "\\quad 剔除：$>3\\sigma$ 但 $<0.5$ keV"), "RevTiny"),
        (t("clean $R^{\\rm OES}$ changed by $>3\\sigma$", "变化 $>3\\sigma$ 的干净 $R^{\\rm OES}$ 值"), "RoesChanged"),
        (t("new-information values screened", "受检的新信息滤波值"), "ScreenN"),
        (t("\\quad with $|z_{\\rm sys}|>2$", "\\quad 其中 $|z_{\\rm sys}|>2$"), "ScreenTwo"),
        (t("\\quad with $|z_{\\rm sys}|>3$", "\\quad 其中 $|z_{\\rm sys}|>3$"), "ScreenThree"),
        (t("mean $|z_{\\rm sys}|$", "$|z_{\\rm sys}|$ 均值"), "ScreenMean"),
        (t("consensus candidates (independent)", "四模型同向偏离候选（独立）"), "CandIndep")]
b = "\\begin{tabular}{lrr}\n\\toprule\n" + t("Quantity", "量") + " & AME2016$\\to$2020 & AME2020$\\to$2026\\\\\n\\midrule\n"
for lab, k in rows:
    va, vb = f["Ea" + k], f["Eb" + k]
    fm = (lambda v: f"{v:.2f}") if k == "ScreenMean" else (lambda v: f"{int(v)}")
    b += f"{lab} & {fm(va)} & {fm(vb)}\\\\\n"
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_editions.tex", b)

# ---------------------------------------------------------------- revisions with AME2026 notes
NOTES = {(65, 97): ("isomer re-assigned to the ground state (input 20Or03)", "同质异能态被重新指认为基态（输入 20Or03）"),
         (26, 41): ("2020 trap input flagged B ($-80\\sigma$); isomer at 403 keV", "2020 年阱测输入标为 B（$-80\\sigma$）；403 keV 处有同质异能态"),
         (30, 45): ("earlier value assigned to the 127 keV isomer (26Mu04)", "旧值被指认为 127 keV 同质异能态（26Mu04）"),
         (29, 47): ("ground state + 64.8 keV isomer mixture treated", "按基态与 64.8 keV 同质异能态混合处理"),
         (46, 73): ("re-assigned to the ground state (24Ja10)", "重新指认为基态（24Ja10）"),
         (65, 80): ("mass-surface trends: isomer not present", "质量面趋势表明无同质异能态"),
         (65, 103): ("", ""), (8, 4): ("", "")}
b = ("\\begin{tabular}{lrrrl}\n\\toprule\n" + t("Nuclide", "核素") + " & $\\Delta$ME (keV) & $\\sigma_{\\rm old}$ & $|\\Delta|/\\sigma_{\\rm old}$ & "
     + t("AME2026 Part II note", "AME2026 第二部分注释") + "\\\\\n\\midrule\n")
rev = list(L["Eb_revised_top"][:6])
rev.append(L["Eb_rev_145Tb"])   # 145Tb: drives the Tb N=80 proton-window entry of the screen
for r in rev:
    note = NOTES.get((r["Z"], r["N"]), ("", ""))
    b += (f"{nuc(r['Z'], r['N'])} & {num(r['dME'], 0, True)} & {r['sig_old']:.1f} & {abs(r['z_old']):.0f} & "
          f"{t(*note) if note[0] else ''}\\\\\n")
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_revisions.tex", b)

# ---------------------------------------------------------------- the 162Tb case across three editions
mk = lambda k: f[k] if isinstance(f[k], str) else f[k]
b = "\\begin{tabular}{lrrr}\n\\toprule\n" + t("Quantity (keV)", "量 (keV)") + " & AME2016 & AME2020 & AME2026\\\\\n\\midrule\n"
b += "ME($^{162}$Tb) & " + " & ".join(f"{num(f['TbME' + s], 1)}({f['TbMEs' + s]:.0f})" for s in "abc") + "\\\\\n"
for lab, k in (("$\\Delta^{(3)}_n$(Tb, $N$=97)", "TbD"), ("$R^{\\rm OES}_n$(Tb, $N$=97)", "TbR"),
               ("$C_n$(Tb, $N$=97)", "TbC"), ("$G_{\\rm OES}$(Tb, $N_0$=96)", "TbG")):
    cells = []
    for s in "abc":
        v, e = f[k + s], f[k + "s" + s]
        star = "" if f.get(k + "m" + s, True) else "$^{\\#}$"
        cells.append(f"{num(v)}({e:.0f}){star}")
    b += lab + " & " + " & ".join(cells) + "\\\\\n"
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_tb162.tex", b)

# ---------------------------------------------------------------- AME2020 -> AME2026 screen with drivers
FS = {"Roes": "R^{\\rm OES}", "Abar": "\\bar A", "G": "G_{\\rm OES}", "C": "C", "K": "K", "CD": "C_\\Delta", "D3": "\\Delta^{(3)}"}


def fsym(filt, axis):
    """filter symbol with the n/p subscript, avoiding double subscripts (G_{OES,p}, C_{Delta,n})"""
    return {"G": "G_{{\\rm OES},%s}", "CD": "C_{\\Delta,%s}"}.get(filt, FS.get(filt, filt) + "_%s") % axis
b = ("\\begin{tabular}{llrrrl}\n\\toprule\n" + t("Filter at", "滤波器位置") + " & " + t("filter", "滤波器") + " & " + t("new", "新值")
     + " & " + t("old systematics", "旧版系统学") + " & $z_{\\rm sys}$ & " + t("masses that changed", "变化的质量") + "\\\\\n\\midrule\n")
for e in L["Eb_screen_top"][:9]:
    drv = ", ".join(f"{nuc(d['Z'], d['N'])} " + (t("new", "新测") if d["category"] == "newly measured" else
                    (t("new nuclide", "新核素") if d["category"] == "new nuclide" else t("rev.", "修订")))
                    + f" ({num(d['dME'], 0, True)})" for d in e["drivers"])
    b += (f"{nuc(e['Z'], e['N'])} & ${fsym(e['filt'], e['axis'])}$ & {num(e['new'])}({e['sig_new']:.0f}) & {num(e['old_systematics'])}({e['sig_old']:.0f}) & "
          f"{num(e['z_sys'], 2, True)} & {drv}\\\\\n")
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_screen.tex", b)

# ---------------------------------------------------------------- consensus candidates (independent)
b = ("\\begin{tabular}{lllrrrrrr}\n\\toprule\n" + t("Nuclide", "核素") + " & $N-Z$ & " + t("filter", "滤波器") + " & " + t("new", "新值") + " & "
     + t("old syst.", "旧系统学") + " & \\multicolumn{4}{c}{$z$ " + t("vs model", "相对模型") + "}\\\\\n\\cmidrule(lr){6-9}\n & & & & & WS4 & HFB-27 & FRDM-2012 & BSkG4\\\\\n\\midrule\n")
for c in L["Eb_candidates"]:
    sym = FS["CD"] if c["filt"] == "CD" else fsym(c["filt"], c["axis"])
    b += (f"{nuc(c['Z'], c['N'])} & {c['N'] - c['Z']} & ${sym}$ & {num(c['new'])}({c['sig_new']:.0f}) & {num(c['old_systematics'])}({c['sig_old']:.0f}) & "
          + " & ".join(num(c['z_' + m], 1, True) for m in ("WS4", "HFB-27", "FRDM-2012", "BSkG4")) + "\\\\\n")
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_candidates.tex", b)

# ---------------------------------------------------------------- Sb above 132Sn with AME2026 (measured masses only)
b = "\\begin{tabular}{lrrrrr}\n\\toprule\n$N$ & 82 & 83 & 84 & 85 & 86\\\\\n\\midrule\n"
S = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def cell(prefix, el, N):
    k = prefix + el + S[N % 26]
    return f"{num(f[k])}({f[k + 's']:.0f})" if k in f else "--"


b += "$C_\\Delta$(Sb) & " + " & ".join(cell("Qd", "Sb", N) for N in range(82, 87)) + "\\\\\n"
b += "$C_n$(Sb) & " + " & ".join(cell("Cc", "Sb", N) for N in range(82, 87)) + "\\\\\n"
for el in ("Sn", "Sb", "Te"):
    b += f"$R^{{\\rm OES}}_n$({el}) & " + " & ".join(cell("R", el, N) for N in range(82, 87)) + "\\\\\n"
b += "\\midrule\n$N$ & 126 & 127 & 128 & 129 & 130\\\\\n\\midrule\n"
b += "$C_\\Delta$(Bi) & " + " & ".join(cell("Qd", "Bi", N) for N in range(126, 131)) + "\\\\\n"
b += "$C_n$(Bi) & " + " & ".join(cell("Cc", "Bi", N) for N in range(126, 131)) + "\\\\\n"
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_sb.tex", b)

# ---------------------------------------------------------------- validation summary
_tl = [l for l in open(os.path.join(os.path.dirname(os.path.abspath(a.facts)), "test_log.txt")).read().splitlines() if l.startswith(("PASS", "FAIL"))]
rows = [(t("identity tests on synthetic and random mass surfaces", "合成与随机质量面上的恒等式检验"),
         f"{sum(l.startswith('PASS') for l in _tl)}/{len(_tl)} PASS"),
        (t("fact checks, AME2026 (ways A/B/C)", "事实核查，AME2026（方法 A/B/C）"), f"{f['FfPass']}/{f['FfN']} PASS, {f['FfNotRobust']} NOT ROBUST, {f['FfFail']} FAIL"),
        (t("fact checks, AME2020 (ways A/B/C)", "事实核查，AME2020（方法 A/B/C）"), f"{f['FePass']}/{f['FeN']} PASS, {f['FeNotRobust']} NOT ROBUST, {f['FeFail']} FAIL"),
        (t("$C_{\\Delta,n}=(-1)^{N+Z}C_{\\Delta,p}$ on AME2026", "AME2026 上的 $C_{\\Delta,n}=(-1)^{N+Z}C_{\\Delta,p}$"), t(f"{f['NCDboth']} nuclides, maximum numerical residual {f['DevCD']:.2g} keV", f"{f['NCDboth']} 个核素，最大数值残差 {f['DevCD']:.2g} keV")),
        (t("NUBASE rounding vs mass\\_1 (clean filter values)", "NUBASE 舍入与 mass\\_1 之比较（干净滤波值）"),
         t(f"{f['RoundN']} values: rms {f['RoundRms']:.1f}, max {f['RoundMax']:.1f} keV ($\\le{f['RoundZmax']:.2f}\\sigma$)",
           f"{f['RoundN']} 个值：均方根 {f['RoundRms']:.1f}，最大 {f['RoundMax']:.1f} keV（$\\le{f['RoundZmax']:.2f}\\sigma$）")),
        (t("figure layout audit (EN + ZH figures)", "图版式自动审查（英文与中文图）"), t(f"{f['NFigAudited']} figures, {f['NLayoutIssues']} issues", f"{f['NFigAudited']} 幅图，{f['NLayoutIssues']} 个问题"))]
b = "\\begin{tabular}{ll}\n\\toprule\n" + t("Check", "检查") + " & " + t("Result", "结果") + "\\\\\n\\midrule\n"
for lab, res in rows:
    b += f"{lab} & {res}\\\\\n"
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_validation.tex", b)

# ---------------------------------------------------------------- established versus new filters (scripts/compare_filters.py)
# Every number is read from filter_comparison.json next to the facts file; nothing is typed by hand.
FC = json.load(open(os.path.join(os.path.dirname(a.facts), "filter_comparison.json")))
SY, EX = FC["synthetic"], FC["explained"]
MODS = ("WS4", "HFB-27", "FRDM-2012", "BSkG4")
FROWS = [  # key, symbol, what it measures (en, zh), citation
    ("D3", "$\\Delta^{(3)}$", ("pairing gap", "对能隙"), "Satula1998,Bender2000"),
    ("D4", "$\\Delta^{(4)}$", ("pairing gap", "对能隙"), "Jensen1984,Bender2000"),
    ("D5", "$\\Delta^{(5)}$", ("pairing gap", "对能隙"), "Jensen1984,Bender2000"),
    ("d2n", "$\\delta_{2n}$", ("shell gap, one parity", "壳能隙（单一宇称）"), "Lunney2003"),
    ("dVpn", "$\\delta V_{pn}$", ("smooth $pn$ interaction", "平滑 $pn$ 相互作用"), "Zhang1989"),
    ("Roes", "$R^{\\rm OES}$", ("OES slope", "奇偶交错斜率"), None),
    ("K", "$K$", ("shell-gap difference", "壳能隙差分"), None),
    ("Abar", "$\\bar A$", ("OES increment, $\\perp K$", "奇偶交错增量，$\\perp K$"), None),
    ("G", "$G_{\\rm OES}$", ("curvature of $\\Delta^{(3)}$", "$\\Delta^{(3)}$ 的曲率"), None),
    ("CD", "$C_\\Delta$", ("odd-nucleon OES contrast", "奇核子 OES 对比"), None),
]


def slope_cell(k):
    s_ = SY[k]
    if abs(s_["oes_const"][0]) > 1e-6:                    # a gap indicator: the slope enters through the local Delta(N)
        return "$\\Delta(N)$"
    g0, g1 = s_["oes_gradient_per_g"]
    if abs(g0) < 1e-9 and abs(g1) < 1e-9:
        return "0"
    return f"${g0:+.0f}$" if abs(g0 - g1) < 1e-9 else f"$\\pm{abs(g0):.0f}$"


def bg_cell(k):
    if SY[k]["two_d"]:
        return "$f(N){+}g(Z)$" if k == "dVpn" else t("lin.\\ $N$ or $Z$", "$N$ 或 $Z$ 线性")
    return f"{SY[k]['poly_removed']}"


def kink_cell(k):
    s_ = SY[k]
    if s_["kink_max"] < 1e-6:
        return "0"
    return f"{s_['kink_max']:.0f} ({s_['kink_width']})"


b = ("{\\setlength{\\tabcolsep}{3.6pt}\\begin{tabular}{llrrrrrrrr}\n\\toprule\n"
     + t("Filter & Measures & $n_m$ & Bkg. & $\\Delta$ & Slope & Kink & $\\sqrt{\\sum w^2}$ & $n$ & $S_\\mu$\\\\\n",
         "滤波器 & 测量量 & $n_m$ & 本底 & $\\Delta$ & 斜率 & 拐折 & $\\sqrt{\\sum w^2}$ & $n$ & $S_\\mu$\\\\\n")
     + "\\midrule\n")
for i, (k, sym, (men, mzh), cite) in enumerate(FROWS):
    if k == "Roes":
        b += "\\midrule\n"
    s_ = SY[k]
    ref = f"~\\cite{{{cite}}}" if cite else ""
    v5p = os.path.join(os.path.dirname(a.facts), "v5.json")
    if os.path.exists(v5p):            # final version: mean-reference skill S_mu (zero-reference S0 overstates skill)
        ev = [json.load(open(v5p))["skill"]["per_filter"][k][m]["Smu"] for m in MODS]
    else:
        ev = [EX[k][m] for m in MODS]
    evc = f"{num(min(ev), 2)}--{num(max(ev), 2)}"
    b += (f"{sym}{ref} & {t(men, mzh)} & {s_['masses']} & {bg_cell(k)} & {s_['oes_const'][0] / 1000:.0f} & {slope_cell(k)} & {kink_cell(k)} & "
          f"{s_['noise_gain']:.2f} & {EX[k]['n']} & {evc}\\\\\n")
b += "\\bottomrule\n\\end{tabular}}\n"
w("tab_filters.tex", b)

# full per-model explained variance with 95% chain-bootstrap intervals and the noise ceiling (private report)
b = ("\\begin{tabular}{lrrrrrrr}\n\\toprule\n"
     + t("Filter & $n$ & rms (keV) & ceiling", "滤波器 & $n$ & rms (keV) & 上限") + " & " + " & ".join(MODS) + "\\\\\n\\midrule\n")
for k, sym, _, _ in FROWS:
    e = EX[k]
    cells = [f"{num(e[m], 2)} [{num(e[m + '_ci95'][0], 2)}, {num(e[m + '_ci95'][1], 2)}]" for m in MODS]
    b += f"{sym} & {e['n']} & {e['rms']:.0f} & {e['noise_ceiling']:.3f} & " + " & ".join(cells) + "\\\\\n"
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_filters_ev.tex", b)

# Spearman correlations of all one-dimensional filters on AME2026 (private report)
order = FC["order"]
SYMB = {**{k: s for k, s, _, _ in FROWS}, "R": "$R_n$"}
b = "\\begin{tabular}{l" + "r" * len(order) + "}\n\\toprule\n & " + " & ".join(SYMB[o] for o in order) + "\\\\\n\\midrule\n"
for o1 in order:
    b += SYMB[o1] + " & " + " & ".join(("--" if o1 == o2 else num(FC["spearman"][o1][o2], 2)) for o2 in order) + "\\\\\n"
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_filters_spearman.tex", b)

# kernel cosines at the stored position (both parities) and the exact responses to synthetic surfaces (private report)
CN = {"D3": "$\\Delta^{(3)}$", "D5": "$\\Delta^{(5)}$", "d2n": "$\\delta_{2n}$", "K": "$K$", "Abar": "$\\bar A$", "Roes": "$R^{\\rm OES}$",
      "R": "$R_n$", "G": "$G_{\\rm OES}$", "dVpn": "$\\delta V_{pn}$", "CD": "$C_\\Delta$", "C": "$C$"}
b = "\\begin{tabular}{lrr}\n\\toprule\n" + t("Pair & even $N$ & odd $N$", "滤波器对 & 偶 $N$ & 奇 $N$") + "\\\\\n\\midrule\n"
for pk, (c0, c1) in FC["cosines"].items():
    x_, y_ = pk.split("|")
    b += f"{CN[x_]}, {CN[y_]} & {num(c0, 3)} & {num(c1, 3)}\\\\\n"
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_filters_cos.tex", b)
b = ("\\begin{tabular}{lrrrrrr}\n\\toprule\n"
     + t("Filter & $\\Delta$ (even, odd) & slope & curvature & $aNZ$ & odd--odd $\\varepsilon$ & kink profile (keV)",
         "滤波器 & $\\Delta$（偶，奇） & 斜率 & 曲率 & $aNZ$ & 奇奇 $\\varepsilon$ & 拐折响应（keV）") + "\\\\\n\\midrule\n")
SYMB2 = {**SYMB, "R": "$R_n$", "C": "$C$"}
for k in list(SYMB2):
    s_ = SY[k]
    prof = [v for v in s_["kink_profile"] if abs(v) > 1e-9]
    b += (f"{SYMB2[k]} & {num(s_['oes_const'][0] / 1000, 0)}, {num(s_['oes_const'][1] / 1000, 0)} & "
          f"{num(s_['oes_gradient_per_g'][0], 1)}, {num(s_['oes_gradient_per_g'][1], 1)} & "
          f"{num(s_['oes_curv_per_c'][0], 1)}, {num(s_['oes_curv_per_c'][1], 1)} & {num(s_['pn_smooth'][0] / 10, 0)} & "
          f"{num(s_['odd_odd'][1] / 200, 0)} & " + (", ".join(num(v, 0) for v in prof) if prof else "0") + "\\\\\n")
b += "\\bottomrule\n\\end{tabular}\n"
w("tab_filters_synth.tex", b)

print("v3 tables written:", sorted(x for x in os.listdir(a.out) if x.startswith(("tab_ed", "tab_rev", "tab_tb", "tab_sc", "tab_ca", "tab_sb", "tab_va", "tab_fi"))))
