#!/usr/bin/env python3
"""
make_private_report.py -- the private (internal) technical report of v3, in English or Chinese.

It contains the complete paper of that language (all sections, figures, tables, derivations) followed by
supplementary appendices with everything else: data provenance and reader cross-checks, the identity-test log,
every fact check on AME2026 and AME2020, the figure layout audit, the full K-Abar and pairing-law diagnostics,
model residuals by mass range, both edition comparisons in full, all AME2020 figures, citation verification,
the corrections relative to v2, every numerical macro, and the software manual.

USAGE  python3 -I scripts/make_private_report.py --root . --lang en --out paper_v3/private_en
       (then scripts/build_private_v3.sh en compiles it and converts it to DOCX, HTML and MD)
Inputs: paper_v3/<lang>/oes_paper_v3_<lang>.tex, results*/, figures_v3*/, manual/MANUAL_v3_<lang>.md.
"""
import argparse, os, re, json, hashlib, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from oes import data as D                                  # noqa: E402
from oes.i18n_fc import translate_claim                    # noqa: E402
from oes.plotstyle import ELEMENTS                         # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("--root", default="."); ap.add_argument("--lang", default="en", choices=["en", "zh"]); ap.add_argument("--out", required=True)
a = ap.parse_args()
J = lambda *p: os.path.join(a.root, *p)
zh = a.lang == "zh"
t = lambda en, cn: cn if zh else en
os.makedirs(a.out, exist_ok=True)


def esc(s):
    """escape text from result files for LaTeX"""
    s = str(s)
    for x, y in (("\\", "\\textbackslash{}"), ("&", "\\&"), ("%", "\\%"), ("#", "\\#"), ("_", "\\_"), ("{", "\\{"), ("}", "\\}"),
                 ("~", "\\textasciitilde{}"), ("^", "\\textasciicircum{}"), ("<", "\\textless{}"), (">", "\\textgreater{}"), ("|", "\\textbar{}")):
        s = s.replace(x, y)
    return s


F26 = json.load(open(J("results_ame2026", "factcheck.json"))); F20 = json.load(open(J("results", "factcheck.json")))
X = json.load(open(J("results_ame2026", "v3_facts.json"))); f, L = X["facts"], X["lists"]
DG = json.load(open(J("results_ame2026", "diag_KA.json"))); R26 = json.load(open(J("results_ame2026", "results.json")))
S1 = json.load(open(J("results", "compare_2016_2020", "summary.json"))); S2 = json.load(open(J("results", "compare_2020_2026", "summary.json")))
E = []
w = E.append
STATUS = {"PASS": t("PASS", "通过"), "FAIL": t("FAIL", "失败"), "NOT ROBUST": t("NOT ROBUST", "不稳健")}
WHERE = {"A0": ["sec:data"], "A1": ["sec:data"], "A4": ["sec:data"], "A3": ["fig:post", "fig:models"], "B1": ["fig:kernels"],
         "B2": ["fig:post", "tab:post"], "B3": ["fig:models", "tab:models"], "B4": ["fig:law", "tab:law"], "B5": ["fig:quench"],
         "B6": ["fig:quench", "tab:sb"], "B7": ["fig:cons", "tab:anom"], "B8": ["fig:KA"], "C1": ["tab:modelrms"], "C2": ["fig:post"],
         "C3": ["fig:models"], "C4": ["fig:KA"], "C5": ["fig:quench"]}


def where(cid):
    p = cid.split("-")[0]
    if p == "A2":
        return t("all", "全部")
    return ", ".join(("Fig.~" if k.startswith("fig") else "Tab.~" if k.startswith("tab") else "Sec.~") + "\\ref{" + k + "}" for k in WHERE.get(p, []))


def brk(s):
    """escaped text with break points after separators, so long lists and paths wrap inside table cells"""
    s = esc(s)
    for x in (",", ";", "/", "=", "+"):
        s = s.replace(x, x + "\\allowbreak{}")
    return s


def tt_breakable(tex):
    """let \\texttt{...} (paths, file names) break after '/', '_' and '.'"""
    def f(m):
        body = m.group(1).replace("/", "/\\allowbreak{}").replace("\\_", "\\_\\allowbreak{}")
        return "\\texttt{" + body + "}"
    return re.sub(r"\\texttt\{((?:[^{}]|\{[^{}]*\})*)\}", f, tex)


def longtable(spec, head, rows, size="\\scriptsize"):
    w("{" + size + "\\setlength{\\tabcolsep}{3pt}\n\\begin{longtable}{" + spec + "}\n\\toprule\n" + " & ".join(head) + "\\\\\n\\midrule\n\\endhead")
    for r in rows:
        w(" & ".join(r) + "\\\\")
    w("\\bottomrule\n\\end{longtable}}\n")


# =========================================================== supplementary appendices
w("\\sloppy")
w("\\section{" + t("About this private report", "关于本内部报告") + "}\\label{app:private}")
w(t("This report is for the author's own use. It contains the complete paper (preceding sections) and, in the "
    "following appendices, every principle, check, intermediate result and figure behind it, so that each statement can be "
    "traced to its data and its verification without running the code. Its English and Chinese editions have identical content.",
    "本报告仅供作者本人使用。前面各节是完整论文；以下附录收录论文背后的全部原理、检查、中间结果与图，使每个结论无需运行代码即可追溯到其数据与核查。"
    "本报告的英文版与中文版内容完全相同。"))

# ---- data provenance and readers
w("\\section{" + t("Data provenance and readers", "数据来源与读取程序") + "}")
files = [("data/ame2026/mass_1.mas26", t("AME2026 masses, unrounded (primary)", "AME2026 质量，未舍入（主数据）")),
         ("data/ame2026/nubase_1.mas26", t("NUBASE2026, rounded (rounding test)", "NUBASE2026，已舍入（舍入检验）")),
         ("data/raw/2020_nubase_4.mas20.txt", "NUBASE2020 / AME2020"), ("data/raw/2016_nubase2016.txt", "NUBASE2016 / AME2016"),
         ("data/raw/2014-WS4-RIPL4.dat", "WS4, RIPL-4"), ("data/raw/2013-HFB27-RIPL4.dat", "HFB-27, RIPL-4"),
         ("data/raw/2012-FRDM-RIPL4.dat", "FRDM-2012, RIPL-4"), ("data/raw/2025-BSkG4.txt", "BSkG4, nucleardatapy 1.0.2")]
rows = []
for p, d in files:
    tab = D.read_theory(J(p)) if "raw/20" in p and ("RIPL" in p or "BSkG" in p) else D.read_any(J(p))
    rows.append(["\\texttt{" + esc(p) + "}", d, str(len(tab)), "\\texttt{" + hashlib.sha256(open(J(p), "rb").read()).hexdigest()[:16] + "}"])
longtable("p{0.30\\textwidth}p{0.24\\textwidth}rl", [t("File", "文件"), t("Content", "内容"), t("Entries", "条目"), "SHA-256 (16)"], rows, "\\footnotesize")
w(t("RIPL-4 files: github.com/IAEA-NDS/RIPL-4, commit 9fab0be (12 November 2026). Each model table is read by two independent "
    "readers (package reader with fixed columns; fact-check reader locating the column from the file header); they agree "
    "on every entry (check A3 and the reader test in the build log). Model accuracies against measured masses are given in "
    "Table~\\ref{tab:modelrms}.",
    "RIPL-4 文件来自 github.com/IAEA-NDS/RIPL-4，提交 9fab0be（2026 年 11 月 12 日）。每个模型表由两个独立的读取程序读取（软件包读取程序按固定列；"
    "事实核查读取程序按文件表头定位模型列），二者在每个条目上一致（检查 A3 及构建日志中的读取测试）。模型相对测量质量的精度见表~\\ref{tab:modelrms}。"))
w(t(f"Rounding test: {f['RoundN']} clean filter values evaluated on rounded NUBASE2026 and on unrounded mass\\_1.mas26 differ by "
    f"{f['RoundRms']:.2f}~keV rms and at most {f['RoundMax']:.1f}~keV, i.e.\\ at most {f['RoundZmax']:.2f} of their uncertainty.",
    f"舍入检验：{f['RoundN']} 个干净滤波值分别用已舍入的 NUBASE2026 与未舍入的 mass\\_1.mas26 计算，差值均方根 {f['RoundRms']:.2f}~keV，"
    f"最大 {f['RoundMax']:.1f}~keV，即不超过其不确定度的 {f['RoundZmax']:.2f} 倍。"))

# ---- identity tests
w("\\section{" + t("Identity tests", "恒等式检验") + "}")
w(t("tests/test\\_identities.py evaluates every identity of Sec.~\\ref{sec:theory} on synthetic and random mass surfaces:",
    "tests/test\\_identities.py 在合成与随机质量面上检验第~\\ref{sec:theory}~节的每个恒等式："))
rows = []
for line in open(J("results_ame2026", "test_log.txt")).read().splitlines():
    if line.startswith(("PASS", "FAIL")):
        st, rest = line[:4], line[6:]
        name, _, val = rest.partition("  ")
        rows.append([STATUS[st], "\\texttt{" + brk(name.strip()) + "}", esc(val.strip()[:70])])
longtable("lp{0.46\\textwidth}p{0.34\\textwidth}", [t("Status", "状态"), t("Identity", "恒等式"), t("Result", "结果")], rows, "\\footnotesize")

# ---- fact checks
for Fj, ed, lab in ((F26, "AME2026", "app:fc26"), (F20, "AME2020", "app:fc20")):
    w("\\section{" + t(f"All fact checks on {ed}", f"{ed} 上的全部事实核查") + "}\\label{" + lab + "}")
    st = [c["status"] for c in Fj["checks"]]
    w(t(f"{st.count('PASS')} of {len(st)} checks pass, {st.count('NOT ROBUST')} is not robust, {st.count('FAIL')} fail. "
        "Way A: independent parser and textbook definitions; way B: independent recomputation; way C: external facts and robustness.",
        f"{len(st)} 项检查中 {st.count('PASS')} 项通过，{st.count('NOT ROBUST')} 项不稳健，{st.count('FAIL')} 项失败。"
        "方法 A：独立解析器与教科书定义；方法 B：独立重算；方法 C：外部事实与稳健性。"))
    rows = [[esc(c["id"]), c["way"], where(c["id"]), esc(translate_claim(c["claim"], a.lang)), brk(str(c["expected"])[:60]), brk(str(c["observed"])[:70]),
             STATUS.get(c["status"], c["status"])] for c in Fj["checks"]]
    longtable("p{0.09\\textwidth}lp{0.09\\textwidth}p{0.23\\textwidth}p{0.14\\textwidth}p{0.17\\textwidth}l",
              ["ID", t("Way", "方法"), t("Where", "位置"), t("Claim", "结论"), t("Expected", "预期"), t("Observed", "实测"), t("Status", "状态")], rows)

# ---- layout audit
w("\\section{" + t("Figure layout audit", "图版式审查") + "}")
w(t("After rendering, oes.layoutcheck measures every text box (titles, labels, tick labels, annotations, legend entries; "
    "rotated text as rotated rectangles) and every data mark (markers, data lines, error bars) in display pixels, and reports "
    "text--text overlaps, text or legends covering data, and fonts below 6~pt. Labels of selected points are placed by a joint "
    "search that minimises covered data, crossings of reference lines and label--label overlaps. Every figure was also inspected visually.",
    "渲染后，oes.layoutcheck 以显示像素测量每个文字框（标题、轴标签、刻度标签、注释、图例条目；旋转文字按旋转矩形处理）与每个数据标记（标记点、数据线、误差棒），"
    "并报告文字相互重叠、文字或图例遮挡数据以及小于 6~pt 的字号。选定点的标签由联合搜索放置，使遮挡数据、穿越参考线及标签互相重叠最少。每幅图也都经过目视检查。"))
rows = []
for d, lab in (("figures_v3", "AME2026 EN"), ("figures_v3_zh", "AME2026 ZH"), ("figures_v3_ame2020", "AME2020 EN"), ("figures_v3_ame2020_zh", "AME2020 ZH")):
    rep = json.load(open(J(d, "layout_report.json")))
    for k in sorted(rep):
        rows.append([lab, "\\texttt{" + esc(k) + "}", str(len(rep[k]))])
longtable("llr", [t("Set", "图组"), t("Figure file", "图文件"), t("Issues", "问题数")], rows, "\\footnotesize")

# ---- K-Abar diagnostics
w("\\section{" + t("Shell curvature versus odd--even gradient: all diagnostics", "壳曲率与奇偶梯度：全部诊断") + "}")
rows = [[t("all values", "全部"), str(DG["all"]["n"]), f"{DG['all']['rho']:.3f}"]]
rows += [[esc(k), str(v["n"]), f"{v['rho']:.3f}"] for k, v in DG["by_parity"].items()]
rows += [["A " + esc(k), str(v["n"]), f"{v['rho']:.3f}"] for k, v in DG["by_A"].items()]
rows += [[t("shape-transition regions", "形状转变区"), str(DG["transitional"]["n"]), f"{DG['transitional']['rho']:.3f}"],
         [t("without them", "去除这些区域"), str(DG["without_transitional"]["n"]), f"{DG['without_transitional']['rho']:.3f}"]]
rows += [[m + t(" (same nuclides)", "（相同核素）"), "", f"{v['rho']:+.3f}"] for m, v in DG["models"].items()]
longtable("lrr", [t("Subset", "子集"), "n", "Spearman"], rows, "\\footnotesize")
ft, ns = DG["fit"], DG.get("noise", {})
w(t(f"Fit: Theil--Sen slope {ft['theil_slope']:.3f} (95\\%: {ft['slope_ci95'][0]:.3f} to {ft['slope_ci95'][1]:.3f}), "
    f"Spearman 95\\% interval {ft['rho_ci95'][0]:.3f} to {ft['rho_ci95'][1]:.3f} from {ft['n_boot']} chain-bootstrap replicas. "
    f"Within chains: {DG['within_chain']['n_chains']} chains, {100 * DG['within_chain']['frac_negative']:.0f}\\% negative. "
    f"Chain-shift null {DG['chain_shift_null']['mean']:.3f} $\\pm$ {DG['chain_shift_null']['sd']:.3f} (z = {DG['chain_shift_null']['z']:.1f}); "
    f"synthetic surfaces {DG['synthetic_independent']['mean']:.3f} $\\pm$ {DG['synthetic_independent']['sd']:.3f}. "
    f"Noise: mean induced covariance {ns.get('mean_cov', 0):.0f}~keV$^2$ against the observed {ns.get('obs_cov', 0):.0f}~keV$^2$, i.e.\\ a "
    f"Pearson contribution {ns.get('r_noise', 0):.3f}; noise variance fractions {100 * ns.get('noise_var_frac_K', 0):.1f}\\% ($K$) and "
    f"{100 * ns.get('noise_var_frac_A', 0):.1f}\\% ($\\bar A$).",
    f"拟合：Theil--Sen 斜率 {ft['theil_slope']:.3f}（95\\%：{ft['slope_ci95'][0]:.3f} 至 {ft['slope_ci95'][1]:.3f}），"
    f"Spearman 系数 95\\% 区间 {ft['rho_ci95'][0]:.3f} 至 {ft['rho_ci95'][1]:.3f}，基于 {ft['n_boot']} 次链自助抽样。"
    f"链内：{DG['within_chain']['n_chains']} 条链，{100 * DG['within_chain']['frac_negative']:.0f}\\% 为负。"
    f"链内平移零假设 {DG['chain_shift_null']['mean']:.3f} $\\pm$ {DG['chain_shift_null']['sd']:.3f}（z = {DG['chain_shift_null']['z']:.1f}）；"
    f"合成质量面 {DG['synthetic_independent']['mean']:.3f} $\\pm$ {DG['synthetic_independent']['sd']:.3f}。"
    f"噪声：诱导协方差均值 {ns.get('mean_cov', 0):.0f}~keV$^2$，观测协方差 {ns.get('obs_cov', 0):.0f}~keV$^2$，即对 Pearson 系数的贡献为 {ns.get('r_noise', 0):.3f}；"
    f"噪声方差占比 {100 * ns.get('noise_var_frac_K', 0):.1f}\\%（$K$）与 {100 * ns.get('noise_var_frac_A', 0):.1f}\\%（$\\bar A$）。"))

# ---- pairing law with bootstrap intervals
w("\\section{" + t("Pairing-law fits with bootstrap intervals", "对能定律拟合及自助区间") + "}")
rows = []
for k, v in R26["pairing_law"].items():
    if not isinstance(v, dict) or "c" not in v:
        continue
    ci = v.get("boot_ci95", {})
    rows.append([esc(k), f"{v['c']:.2f}", f"{v['alpha']:.3f}", f"[{ci.get('alpha', [0, 0])[0]:.3f}, {ci.get('alpha', [0, 0])[1]:.3f}]",
                 f"{v['beta']:.2f}", f"[{ci.get('beta', [0, 0])[0]:.2f}, {ci.get('beta', [0, 0])[1]:.2f}]", str(v["n"]), f"{v['rms_resid']:.0f}"])
longtable("lrrrrrrr", [t("Fit", "拟合"), "c", "$\\alpha$", "95\\%", "$\\beta$", "95\\%", "n", t("rms (keV)", "均方根 (keV)")], rows, "\\footnotesize")

# ---- residuals by A
w("\\section{" + t("Residual rms of $R^{\\rm OES}_n$ by mass range", "按质量区间的 $R^{\\rm OES}_n$ 残差均方根") + "}")
rows = [[r["bin"], str(r["n"]), f"{r['exp']:.0f}"] + [f"{r[m]:.0f}" for m in ("WS4", "HFB-27", "FRDM-2012", "BSkG4")] for r in L["rms_by_A_models"]]
longtable("lrrrrrr", ["A", "n", t("exp.", "实验"), "WS4", "HFB-27", "FRDM-2012", "BSkG4"], rows, "\\footnotesize")

# ---- editions in full
w("\\section{" + t("Edition comparisons in full", "版本比较全文") + "}")
for S, lab in ((S1, "AME2016 $\\to$ AME2020"), (S2, "AME2020 $\\to$ AME2026")):
    w("\\subsection{" + lab + "}")
    w(t("Largest revisions of measured masses ($>3\\sigma_{\\rm old}$ and $\\ge0.5$~keV):", "测量质量的最大修订（$>3\\sigma_{\\rm old}$ 且 $\\ge0.5$~keV）："))
    rows = [[f"$^{{{r['Z'] + r['N']}}}$" + ELEMENTS[r["Z"]], f"{r['dME']:+.1f}", f"{r['sig_old']:.1f}", f"{r['z_old']:+.1f}"]
            for r in S["revised_top"][:15]]
    longtable("lrrr", [t("Nuclide", "核素"), "$\\Delta$ME (keV)", "$\\sigma_{\\rm old}$", "$z$"], rows, "\\footnotesize")
    w(t("Largest departures of new-information values from the old systematics:", "新信息值相对旧版系统学的最大偏离："))
    rows = [[f"$^{{{e['Z'] + e['N']}}}$" + ELEMENTS[e["Z"]], esc(e["filt"]) + "$_" + e["axis"] + "$", f"{e['new']:.0f}({e['sig_new']:.0f})", f"{e['old_systematics']:.0f}({e['sig_old']:.0f})",
             f"{e['z_sys']:+.2f}", f"{e['zmin_models']:.2f}" if e.get("zmin_models") is not None else "", t("yes", "是") if e.get("models_same_sign") else ""]
            for e in S["screen_top_sys"][:12]]
    longtable("llrrrrl", [t("Position", "位置"), t("Filter", "滤波器"), t("new", "新值"), t("old syst.", "旧系统学"), "$z_{\\rm sys}$", t("min $|z_m|$", "最小 $|z_m|$"),
                          t("all models same sign", "四模型同号")], rows, "\\footnotesize")
H = L["Eb_headline"]
w(t("Post-closure means (keV, 68\\% interval) in AME2020 and AME2026:", "AME2020 与 AME2026 的闭壳后均值（keV，68\\% 区间）："))
rows = [[k, f"{H['AME2020']['post_closure'][k][0]:.1f} [{H['AME2020']['post_closure'][k][1]:.1f}, {H['AME2020']['post_closure'][k][2]:.1f}]",
         f"{H['AME2026']['post_closure'][k][0]:.1f} [{H['AME2026']['post_closure'][k][1]:.1f}, {H['AME2026']['post_closure'][k][2]:.1f}]"]
        for k in H["AME2020"]["post_closure"]]
longtable("lll", [t("Closure", "闭壳"), "AME2020", "AME2026"], rows, "\\footnotesize")

# ---- comparison with the established filters: complete tables
w("\\section{" + t("Comparison with established filters: complete tables", "与已有滤波器的比较：完整表格") + "}")
w(t("Generated by compare\\_filters.py (AME2026); every entry is re-derived independently by fact checks D1--D6.",
    "由 compare\\_filters.py（AME2026）生成；每个条目均由事实核查 D1--D6 独立重导。"))
for tb, cen, czh in (("tab_filters_synth", "Exact responses to synthetic surfaces: constant staggering (even, odd $N$), slope and curvature of the staggering (per unit), smooth $aNZ$ term, odd--odd staggering $\\varepsilon$ (per unit), and the response profile to a 1~MeV drop of $S_{2n}$.",
                      "对合成质量面的精确响应：常数奇偶交错（偶、奇 $N$）、奇偶交错的斜率与曲率（单位量）、平滑 $aNZ$ 项、奇奇交错 $\\varepsilon$（单位量），以及对 $S_{2n}$ 下降 1~MeV 的响应剖面。"),
                     ("tab_filters_cos", "Cosine between kernels at the stored position.", "存储位置处两权重核之间的余弦。"),
                     ("tab_filters_spearman", "Spearman correlations of the one-dimensional filters on AME2026 (whole chart).", "AME2026 上一维滤波器之间的 Spearman 相关（全图）。"),
                     ("tab_filters_ev", "Explained variance with 95\\% chain-bootstrap intervals and the noise ceiling.", "解释方差（95\\% 链自助区间）与噪声上限。")):
    w("\\begin{table}[h]\n\\centering\\scriptsize\n\\caption{" + t(cen, czh) + "}\n\\resizebox{\\ifdim\\width>\\textwidth\\textwidth\\else\\width\\fi}{!}{\\input{tables/" + tb + ".tex}}\n\\end{table}")
w("\\FloatBarrier")

# ---- literature and thesis survey
w("\\section{" + t("Literature and thesis survey (verification record)", "文献与学位论文调研（核实记录）") + "}")
w(t("The survey behind the introduction and the reference list. Every entry of the bibliography was verified against the record named here.",
    "引言与参考文献表所依据的调研（英文原文）。参考文献中的每一条均对照此处所列记录核实。"))
frag = subprocess.run(["pandoc", J("paper_v3", "src", "literature_survey.md"), "-t", "latex", "--shift-heading-level-by=1", "--columns=40"],
                      capture_output=True, text=True, env=dict(os.environ, LC_ALL="C.UTF-8")).stdout
frag = re.sub(r"\\(sub)*section\*?\{", lambda m: "\\" + ("sub" if m.group(0).count("sub") == 0 else "subsub") + "section*{", frag)
w(frag)

# ---- AME2020 figures
w("\\section{" + t("All figures on AME2020 (for comparison)", "AME2020 上的全部图（供比较）") + "}")
w(t("The same figures, computed from AME2020 with the same models; their captions are those of the corresponding AME2026 figures.",
    "以下各图用 AME2020 与相同模型计算；图题与对应的 AME2026 图相同。"))
FIG20 = [("fig1_kernels", "fig:kernels"), ("fig2_maps_neutron", "fig:mapn"), ("fig3_maps_proton", "fig:mapp"), ("fig6_pairing_law", "fig:law"),
         ("fig4_post_closure", "fig:post"), ("fig5_models", "fig:models"), ("fig9_K_vs_Abar", "fig:KA"), ("fig10_odd_nucleon_quenching", "fig:quench"),
         ("fig8_chains", "fig:chains"), ("fig7_consensus", "fig:cons"), ("fig12_filter_comparison", "fig:compare")]
for fn, ref in FIG20:
    w("\\begin{figure}[p]\n\\centering\n\\includegraphics[width=\\textwidth]{figures2020/" + fn + "}\n\\caption{" +
      t("AME2020 version of Fig.~\\ref{" + ref + "}.", "图~\\ref{" + ref + "} 的 AME2020 版本。") + "}\\label{fig:a20-" + fn + "}\n\\end{figure}")
w("\\FloatBarrier")

# ---- citations and corrections (same text as the fact-check report)
w("\\section{" + t("Citation verification", "参考文献核对") + "}")
CIT = [("AME2026 I, II; NUBASE2026", t("title pages of the supplied papers (CPC 50, 120001--120003)", "所提供论文的首页（CPC 50, 120001--120003）")),
       ("Orford et al., PRC 102, 011303 (2020)", t("AME2026 Part II references, key 2020Or03", "AME2026 第二部分参考文献，键 2020Or03")),
       ("Beliuskina et al., PRC 110, 034325 (2024)", t("AME2026 Part II references, key 2024Be25", "AME2026 第二部分参考文献，键 2024Be25")),
       ("WS4, PLB 734, 215 (2014)", t("arXiv:1405.2616 and library record", "arXiv:1405.2616 及图书馆记录")),
       ("HFB-27, PRC 88, 061302(R) (2013)", t("publisher PDF", "出版社 PDF")), ("FRDM-2012, ADNDT 109--110, 1 (2016)", t("LANL T-2 page", "LANL T-2 页面")),
       ("BSkG4, EPJA 61, 35 (2025)", t("EPJA page and INSPIRE", "EPJA 页面与 INSPIRE")), ("BSkG5, arXiv:2601.05968", t("arXiv page (not used)", "arXiv 页面（未使用）")),
       ("Satu{\\l}a 1998; Dobaczewski 2001; Jensen 1984; Bender 2000; Zhang 1989; Lunney 2003; Atanasov 2015; Kn\\\"obel 2016; Manea 2020; Sen 1968; Efron 1993",
        t("checked for v2; Satu{\\l}a spelling corrected in v3", "v2 已核对；v3 更正 Satu{\\l}a 拼写"))]
longtable("p{0.45\\textwidth}p{0.45\\textwidth}", [t("Reference", "文献"), t("How verified", "核对方式")], [[x, y] for x, y in CIT], "\\footnotesize")
w("\\section{" + t("Corrections and changes relative to version 2", "相对第二版的更正与改动") + "}")
md = open(J("deliver_v3", a.lang, "factcheck", f"factcheck_report_v3_{a.lang}.md")).read()
sec = md.split("# " + t("Corrections and changes relative to version 2", "相对第二版的更正与改动"))[1].split("\n# ")[0]
w("\\begin{itemize}")
for line in sec.splitlines():
    if line.startswith("- "):
        w("\\item " + esc(line[2:]).replace("\\textasciicircum{}", "\\^{}"))
w("\\end{itemize}")

# ---- all macros
w("\\section{" + t("Every numerical macro", "全部数值宏") + "}")
w(t("Every number in the paper is one of these macros, generated by run\\_analysis.py (numbers.tex) and make\\_v3\\_macros.py (numbers\\_v3.tex).",
    "论文中的每个数字都是以下宏之一，由 run\\_analysis.py（numbers.tex）与 make\\_v3\\_macros.py（numbers\\_v3.tex）生成。"))
pairs = []
for fn in ("numbers.tex", "numbers_v3.tex"):
    for m in re.finditer(r"\\newcommand\{\\(\w+)\}\{(.*)\}\s*$", open(J("paper_v3", fn)).read(), re.M):
        pairs.append(("\\texttt{" + m.group(1) + "}", "\\" + m.group(1)))
rows = []
for i in range(0, len(pairs), 2):
    chunk = pairs[i:i + 2] + [("", "")] * (2 - len(pairs[i:i + 2]))
    rows.append([c for p in chunk for c in p])
longtable("lr|lr", [t("macro", "宏"), t("value", "值")] * 2, rows, "\\scriptsize")

# ---- software manual
w("\\section{" + t("Software manual", "软件手册") + "}")
man = J("manual", f"MANUAL_v3_{a.lang}.md")
frag = subprocess.run(["pandoc", man, "-t", "latex", "--no-highlight", "--shift-heading-level-by=1", "--columns=40"],
                      capture_output=True, text=True, env=dict(os.environ, LC_ALL="C.UTF-8")).stdout
frag = re.sub(r"\\(sub)*section\*?\{", lambda m: "\\" + ("sub" if m.group(0).count("sub") == 0 else "subsub") + "section*{", frag)
frag = frag.replace("\\begin{verbatim}", "\\begin{Verbatim}[breaklines,breakanywhere,fontsize=\\small]").replace("\\end{verbatim}", "\\end{Verbatim}")
w(frag)
open(os.path.join(a.out, "supplement.tex"), "w").write(tt_breakable("\n".join(E)) + "\n")

# =========================================================== master document: the paper + the supplement
paper = open(J("paper_v3", a.lang + "_long", f"oes_paper_v3_{a.lang}_long.tex")).read()
pre, body = paper.split("\\begin{document}", 1)
pre = pre.replace("\\graphicspath{{figures/}}", "\\graphicspath{{figures/}{figures2020/}}")
pre = pre.replace("\\usepackage[T1]{fontenc}\n", "").replace("\\usepackage{lmodern}\n", "\\usepackage{fontspec}\n")
pre += "\\setmonofont{DejaVu Sans Mono}\n"   # body text keeps Latin Modern, so the paper's tables keep their width
pre += ("\\usepackage{longtable}\n\\usepackage{fvextra}\n\\usepackage{calc}\n\\usepackage{array}\n\\providecommand{\\tightlist}{\\setlength{\\itemsep}{0pt}\\setlength{\\parskip}{0pt}}\n"
        "\\providecommand{\\pandocbounded}[1]{#1}\n")
pre = re.sub(r"\\title\{", lambda m: "\\title{\\textbf{" + t("Private technical report", "内部技术报告") + "}\\\\[6pt]", pre, count=1)
body = body.replace("\\maketitle", "\\maketitle\n\\begin{center}\\fbox{\\parbox{0.9\\textwidth}{\\centering " +
                    t("Private report for the author's use -- not for distribution. Contains the complete paper and all supporting material (App.~\\ref{app:private} onward).",
                      "仅供作者本人使用的内部报告，请勿外传。包含完整论文及全部支撑材料（自附录~\\ref{app:private} 起）。") + "}}\\end{center}", 1)
# symbols outside Latin Modern (Greek, super/subscripts, arrows, math signs in the manual and the check listings)
# are typeset with DejaVu Serif through newunicodechar; CJK characters are left to ctex
supp = open(os.path.join(a.out, "supplement.tex")).read()
special = sorted({ch for ch in supp + body if ord(ch) > 0x17F and not (0x2E80 <= ord(ch) <= 0x9FFF or 0xFF00 <= ord(ch) <= 0xFFEF
                                                                         or 0x3000 <= ord(ch) <= 0x303F
                                                                         or 0x2000 <= ord(ch) <= 0x206F)})   # dashes/quotes: in LM; remapping them breaks microtype
pre += ("\\usepackage{newunicodechar}\n\\newfontfamily\\dejavusym{DejaVu Serif}\n\\AtBeginDocument{%\n" +
        "".join("\\newunicodechar{" + ch + "}{{\\dejavusym " + ch + "}}%\n" for ch in special) + "}\n")
i = body.index("\\input{bib_items}")
master = pre + "\\begin{document}" + tt_breakable(body[:i]) + "\\input{supplement.tex}\n\n" + body[i:]
name = f"private_report_v3_{a.lang}"
open(os.path.join(a.out, name + ".tex"), "w").write(master)
print("wrote", os.path.join(a.out, name + ".tex"), "and supplement.tex")
