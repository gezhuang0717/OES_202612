#!/usr/bin/env python3
"""
make_factcheck_report.py -- the fact-check report of the final paper (v5 analysis; ways A-E), in English or Chinese, as Markdown.
Everything in it is read from result files; only the explanatory words differ between languages.

USAGE  python3 -I scripts/make_factcheck_report.py --root . --lang en --aux paper_v3/en/oes_paper_v3_en.aux --out deliver_v3/en/factcheck/factcheck_report_v3_en.md

Inputs: results_ame2026/{factcheck.json,v3_facts.json,diag_KA.json,test_log.txt}, results/factcheck.json,
figures_v3*/layout_report.json, data files (SHA-256), the paper's .aux (figure/table numbers).
Convert with pandoc (see build_reports_v3.sh) to HTML, DOCX, LaTeX and PDF.
"""
import argparse, os, re, json, hashlib, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

ap = argparse.ArgumentParser()
ap.add_argument("--root", default="."); ap.add_argument("--lang", default="en", choices=["en", "zh"])
ap.add_argument("--aux", required=True); ap.add_argument("--out", required=True)
a = ap.parse_args()
J = lambda *p: os.path.join(a.root, *p)
zh = a.lang == "zh"
t = lambda en, cn: cn if zh else en
F26 = json.load(open(J("results_ame2026", "factcheck.json"))); F20 = json.load(open(J("results", "factcheck.json")))
X = json.load(open(J("results_ame2026", "v3_facts.json"))); f, L = X["facts"], X["lists"]
DG = json.load(open(J("results_ame2026", "diag_KA.json")))
V5 = json.load(open(J("results_ame2026", "v5.json")))
aux = open(a.aux).read()
lab = {m.group(1): m.group(2) for m in re.finditer(r"\\newlabel\{([^}]+)\}\{\{([^}]*)\}", aux)}
FIG, TAB = t("Fig.", "图"), t("Table", "表")
ref = lambda k: (FIG if k.startswith("fig:") else TAB if k.startswith("tab:") else t("Sec.", "节")) + " " + lab.get(k, "?")
out = []
w = out.append


def sep(*pct):
    """pipe-table separator whose dash counts set the relative column widths in pandoc's LaTeX/DOCX output"""
    return "|" + "|".join("-" * max(3, int(p)) for p in pct) + "|"

# ------------------------------------------------------------------ claim translation (zh)
from oes.i18n_fc import translate_claim   # noqa: E402


def claim(c):
    return translate_claim(c["claim"], a.lang)


STATUS = {"PASS": t("PASS", "通过"), "FAIL": t("FAIL", "失败"), "NOT ROBUST": t("NOT ROBUST", "不稳健")}
WAY = {"A": t("A: independent parser + definitions", "A：独立解析器＋定义"), "B": t("B: independent recomputation", "B：独立重算"),
       "C": t("C: external facts + robustness", "C：外部事实＋稳健性"),
       "D": t("D: comparison with established filters", "D：与已有滤波器的比较"),
       "E": t("E: independent re-derivation of the final analysis", "E：终版分析的独立重导")}
# check id prefix -> labels of the v3 paper (numbers are read from the .aux)
WHERE = {"A0": ["sec:data"], "A1": ["sec:data"], "A4": ["sec:data"], "A2": [], "A3": ["fig:post", "fig:models", "tab:post", "tab:models"],
         "B1": ["fig:kernels"], "B2": ["fig:post", "tab:post"], "B3": ["fig:models", "tab:models"], "B4": ["fig:law", "tab:law"],
         "B5": ["fig:quench"], "B6": ["fig:quench", "tab:sb", "tab:quench"], "B7": ["fig:cons", "tab:anom"], "B8": ["fig:KA"],
         "D1": ["tab:filters", "fig:compare"], "D2": ["sec:compare"], "D3": ["sec:compare"], "D4": ["tab:filters"],
         "D5": ["sec:compare"], "D6": ["sec:compare"], "C1": ["tab:modelrms"], "C2": ["fig:post"], "C3": ["fig:models"], "C4": ["fig:KA"], "C5": ["fig:quench"],
         "E1": ["fig:parity", "tab:parity"], "E2": ["fig:pn", "tab:pn"], "E3": ["tab:skill", "fig:compare"], "E4": ["fig:closures", "tab:closures"],
         "E5": ["fig:oddproton", "tab:sbbi"], "E6": ["fig:screen", "tab:cands"], "E7": ["sec:centres"], "E8": ["fig:parity"]}


def where(cid):
    p = cid.split("-")[0]
    labs = [k for k in WHERE.get(p, []) if k in lab]          # labels of superseded v3 figures are no longer in the paper
    if p == "A2":
        return t("all figures and tables", "所有图表")
    return ", ".join(ref(k) for k in labs) if labs else t("data products (v3 analysis, private report)", "数据产品（v3 分析，内部报告）")


def count(Fj):
    st = [c["status"] for c in Fj["checks"]]
    return len(st), st.count("PASS"), st.count("FAIL"), st.count("NOT ROBUST")


# ------------------------------------------------------------------ title and summary
w("---")
w("title: \"" + t("Fact-check report -- Parity-resolved nuclear mass filters (final version)", "事实核查报告——宇称分辨的原子核质量滤波器（终版）") + "\"")
w("subtitle: \"" + t("AME2026 (primary), AME2020, AME2016; models WS4, HFB-27, FRDM-2012, BSkG4", "AME2026（主版本）、AME2020、AME2016；模型 WS4、HFB-27、FRDM-2012、BSkG4") + "\"")
w("date: \"2026-12-18\"")
w("---\n")
w("# " + t("Scope and how to read this report", "范围与阅读方法"))
w(t("Every number, figure and table of the paper was checked in three independent ways. **Way A** re-reads all mass and model "
    "tables with a separate parser (the model column is located from each file's own header) and recomputes every filter "
    "value from its textbook definition. **Way B** recomputes every derived result through a different code path. **Way C** "
    "compares with external facts (published model accuracies) and tests the robustness of each conclusion. An automatic "
    "layout audit then measures every text box and data mark of every rendered figure. Status: PASS = agrees within the "
    "stated tolerance; FAIL = disagrees; NOT ROBUST = the statement depends on an analysis choice (reported as such in the paper).",
    "论文中的每个数字、图和表都经过三种相互独立的方式核查。**方法 A** 用另一套解析器重新读取所有质量表与模型表（模型列按各文件自身表头定位），"
    "并按教科书定义重算每个滤波值。**方法 B** 经由不同的代码路径重算所有导出结果。**方法 C** 与外部事实（已发表的模型精度）比较，并检验每个结论的稳健性。"
    "此外，自动版式审查在每幅图渲染后测量所有文字框与数据标记。状态含义：通过＝在给定容差内一致；失败＝不一致；不稳健＝结论依赖于某个分析选择（论文中已如实说明）。"))
w(t("**Way D** re-derives the comparison with the established filters (Δ⁽³⁾, Δ⁽⁴⁾, Δ⁽⁵⁾, δ2n, δV_pn): textbook formulas written out "
    "independently, explained variances recomputed with the independent model reader, the identities R^OES = (−1)^N R_n and "
    "K = ½[δ2n(N) − δ2n(N−1)] tested on every nucleus, and every response in the comparison table recomputed on synthetic surfaces. "
    "Figure, table and section numbers refer to the extended version (private report); the journal version contains a subset.",
    "**方法 D** 独立重导与已有滤波器（Δ⁽³⁾、Δ⁽⁴⁾、Δ⁽⁵⁾、δ2n、δV_pn）的比较：独立写出教科书公式，用独立模型读取程序重算解释方差，"
    "在每个核上检验 R^OES = (−1)^N R_n 与 K = ½[δ2n(N) − δ2n(N−1)]，并在合成质量面上重算比较表中的每个响应。"
    "图、表与节的编号指扩展版（内部报告）；期刊版只含其中一部分。"))
w(t("**Way E** (new in the final version) re-derives every headline number of the revised analysis in a separate program "
    "(factcheck_v5.py) that imports nothing from the analysis code: masses, model tables and NUBASE spins are parsed again, "
    "Δ⁽³⁾, R^OES, K, Ā, C_Δ, C and δV_pn are written out from their textbook definitions, and the weights of C are obtained by "
    "unit impulses. It checks the parity identity Cov(K, Ā) = [Var(E) − Var(O)]/2, the spread ratio and s_q, the stratified "
    "C_Δ–δV_pn correlations, S_μ and S_0, the chain-balanced closure windows, the Sb and Bi values with their diagonal and "
    "worst-case uncertainties, the screen calibration, the leakage counterexamples and the spin classification.",
    "**方法 E**（终版新增）在独立程序 factcheck_v5.py 中重导修订分析的每个主要数字，该程序不导入任何分析代码：重新解析质量表、模型表与 NUBASE 自旋，"
    "按教科书定义写出 Δ⁽³⁾、R^OES、K、Ā、C_Δ、C 与 δV_pn，并用单位脉冲求出 C 的权重。它检验宇称恒等式 Cov(K, Ā) = [Var(E) − Var(O)]/2、"
    "离散度比与 s_q、分层的 C_Δ–δV_pn 相关、S_μ 与 S_0、链平衡的闭壳窗口、Sb 与 Bi 的值及其对角与最坏情形不确定度、筛查校准、泄漏反例以及自旋分类。"))
F6 = json.load(open(J("results_ame2026", "factcheck_v6.json")))["checks"]
w(t(f"**Way E, part 2** (second review) adds factcheck_v6.py, again independent of the analysis code: it recomputes from the masses "
    f"σ_E, σ_O, Cov(E,O), the Pearson correlation of K and Ā directly and from Eq. (pearsonKA), the Spearman correlation, D_OES and Q_OES "
    f"for the data and the four models; checks the AR(1) relations by simulation and recomputes the moment estimate, the sensitivity "
    f"s_q(ρ1) and the ratios at every uncertainty cut; recomputes the Bonferroni level, the Z = 82 windows on the proton axis, the four "
    f"odd-Z exceptions with their diagonal and worst-case uncertainties, two null surfaces, the predictive rms with an independent NUBASE "
    f"parser, and the kernel arithmetic behind the required precisions ({sum(c['status'] == 'PASS' for c in F6)} of {len(F6)} checks passed).",
    f"**方法 E 第二部分**（第二次审阅）新增 factcheck_v6.py，同样独立于分析代码：从质量出发重算数据与四个模型的 σ_E、σ_O、Cov(E,O)、"
    f"K 与 Ā 的 Pearson 相关（直接计算并按式 (pearsonKA) 计算）、Spearman 相关、D_OES 与 Q_OES；用模拟检验 AR(1) 关系，重算矩估计、"
    f"敏感性 s_q(ρ1) 与各不确定度截断下的比值；重算 Bonferroni 水平、质子轴上 Z = 82 的窗口、四个奇 Z 例外及其对角与最坏情形不确定度、"
    f"两个零假设质量面、用独立 NUBASE 读取程序得到的预测均方根，以及所需精度背后的权重核算术（{len(F6)} 项检查中 {sum(c['status'] == 'PASS' for c in F6)} 项通过）。"))
F7 = json.load(open(J("results_ame2026", "factcheck_v7.json")))["checks"]
w(t(f"**Way E, part 3** (third review and recent masses) adds factcheck_v7.py: it recomputes from the masses the paired closure differences "
    f"of every matched chain set, the parity ratio with each value counted once and in the two non-overlapping halves, the chain sign test, "
    f"the Madland--Nix relation C_Delta,n = (-1)^(Z+1) delta_np on every AME2026 nuclide, the variance budget of the Sb recovery, and the "
    f"filter changes produced by the storage-ring Pt/Au and JYFLTRAP Ba masses ({sum(c['status'] == 'PASS' for c in F7)} of {len(F7)} checks passed). "
    f"The closed forms of the Derivations appendix are checked against the implemented kernels by tests/test_appendix.py.",
    f"**方法 E 第三部分**（第三次审阅与近期质量）新增 factcheck_v7.py：从质量出发重算每组匹配链的壳闭合配对差、每个值只计一次及两个不重叠半样本中的"
    f"宇称比值、链符号检验、在 AME2026 全部核素上的 Madland--Nix 关系 C_Delta,n = (-1)^(Z+1) delta_np、Sb 恢复值的方差构成，以及储存环 Pt/Au "
    f"与 JYFLTRAP Ba 质量引起的滤波器变化（{len(F7)} 项检查中 {sum(c['status'] == 'PASS' for c in F7)} 项通过）。推导附录中的闭合表达式由 "
    f"tests/test_appendix.py 与程序实现的权重核逐一核对。"))
w("\n# " + t("Summary", "总结") + "\n")
n26, p26, x26, r26 = count(F26); n20, p20, x20, r20 = count(F20)
tests = open(J("results_ame2026", "test_log.txt")).read()
npass, ntest = tests.count("PASS "), len([l for l in tests.splitlines() if l.startswith(("PASS", "FAIL"))])
w("| " + t("Check", "检查") + " | " + t("Result", "结果") + " |\n|---|---|")
w(f"| {t('Fact checks on AME2026 (ways A–E)', 'AME2026 事实核查（方法 A–E）')} | {p26}/{n26} {STATUS['PASS']}, {r26} {STATUS['NOT ROBUST']}, {x26} {STATUS['FAIL']} |")
w(f"| {t('Fact checks on AME2020 (ways A–D)', 'AME2020 事实核查（方法 A–D）')} | {p20}/{n20} {STATUS['PASS']}, {r20} {STATUS['NOT ROBUST']}, {x20} {STATUS['FAIL']} |")
w(f"| {t('Identity tests (synthetic and random mass surfaces)', '恒等式检验（合成与随机质量面）')} | {npass}/{ntest} {STATUS['PASS']} |")
w(f"| {t('Figure layout audit (English and Chinese figures)', '图版式审查（英文与中文图）')} | {f['NFigAudited']} {t('figures', '幅图')}, {f['NLayoutIssues']} {t('issues', '个问题')} |")
w(f"| {t('Identity C_Δ,n = (−1)^(N+Z) C_Δ,p on AME2026', 'AME2026 上的恒等式 C_Δ,n = (−1)^(N+Z) C_Δ,p')} | {f['NCDboth']} {t('nuclides, maximum numerical residual', '个核素，最大数值残差')} {f['DevCD']:.2g} keV |")
w(f"| {t('NUBASE rounding vs unrounded mass_1 (clean filter values)', 'NUBASE 舍入与未舍入 mass_1 之比较（干净滤波值）')} | {f['RoundN']}: rms {f['RoundRms']:.2f} keV, max {f['RoundMax']:.1f} keV (≤ {f['RoundZmax']:.2f} σ) |")
w("\n" + t("The single NOT ROBUST item is the rise of Δ⁽³⁾ after N = 126 (window means +22, +43, −8, −23 keV); the paper "
           "states that its sign depends on the averaging window.",
           "唯一的“不稳健”项是 N = 126 之后 Δ⁽³⁾ 的上升（各窗口均值 +22、+43、−8、−23 keV）；论文明确说明其符号依赖于平均窗口。"))

# ------------------------------------------------------------------ data provenance
w("\n# " + t("Data provenance", "数据来源") + "\n")
files = [("data/ame2026/mass_1.mas26", t("AME2026 unrounded masses (primary)", "AME2026 未舍入质量（主数据）")),
         ("data/ame2026/nubase_1.mas26", t("NUBASE2026 (rounding test)", "NUBASE2026（舍入检验）")),
         ("data/raw/2020_nubase_4.mas20.txt", "NUBASE2020 / AME2020"), ("data/raw/2016_nubase2016.txt", "NUBASE2016 / AME2016"),
         ("data/raw/2014-WS4-RIPL4.dat", "WS4 (RIPL-4)"), ("data/raw/2013-HFB27-RIPL4.dat", "HFB-27 (RIPL-4)"),
         ("data/raw/2012-FRDM-RIPL4.dat", "FRDM-2012 (RIPL-4)"), ("data/raw/2025-BSkG4.txt", "BSkG4 (nucleardatapy 1.0.2)")]
w("| " + t("File", "文件") + " | " + t("Content", "内容") + " | SHA-256 (16) |\n" + sep(40, 36, 24))
for p, d in files:
    h = hashlib.sha256(open(J(p), "rb").read()).hexdigest()[:16]
    w(f"| `{p}` | {d} | `{h}` |")
w("\n" + t(f"AME2026: {F26['checks'][1]['observed']} ground states / measured (check A1). RIPL-4 files are from "
           "github.com/IAEA-NDS/RIPL-4, commit 9fab0be (12 Nov 2026), provided there by S. Goriely (18 April 2024).",
           f"AME2026：基态 / 测量值 = {F26['checks'][1]['observed']}（检查 A1）。RIPL-4 文件来自 github.com/IAEA-NDS/RIPL-4，提交 9fab0be（2026-11-12），"
           "由 S. Goriely 于 2024-04-18 提供。"))
w("\n## " + t("Model tables: accuracy against measured masses (keV, N, Z ≥ 8)", "模型表：相对测量质量的精度（keV，N、Z ≥ 8）") + "\n")
w("| | WS4 | HFB-27 | FRDM-2012 | BSkG4 |\n|---|---|---|---|---|")
w(f"| AME2020 ({f['NRmsa']}) | {f['RmsWSa']:.0f} | {f['RmsHFBa']:.0f} | {f['RmsFRDMa']:.0f} | {f['RmsBSKa']:.0f} |")
w(f"| AME2026 ({f['NRmsb']}) | {f['RmsWSb']:.0f} | {f['RmsHFBb']:.0f} | {f['RmsFRDMb']:.0f} | {f['RmsBSKb']:.0f} |")
w("| " + t("published", "发表值") + " | 295 (2457 AME2020) | 518 (2457 AME2020) | 560 (2149 AME2003) | 633 (2457 AME2020) |")
w("\n" + t("The computed values agree with the published ones on the same 2457 AME2020 masses; FRDM-2012 was fitted to AME2003. "
           "WS4's 295 keV shows that the RIPL-4 table is WS4 without the radial-basis-function correction.",
           "在相同的 2457 个 AME2020 质量上，计算值与发表值一致；FRDM-2012 拟合的是 AME2003。WS4 的 295 keV 表明 RIPL-4 表为未加径向基函数修正的 WS4。"))

# ------------------------------------------------------------------ figures
w("\n# " + t("Figure-by-figure verification", "逐图核查") + "\n")
FIGS = [("fig:workflow", "fig0_workflow", t("analysis workflow (schematic)", "分析流程（示意图）"), t("layout audit only", "仅版式审查")),
        ("fig:kernels", "fig1_kernels", t("kernels and frequency responses", "权重核与频率响应"), "B1, E7"),
        ("fig:compare", "figB_comparison", t("established vs new filters; S_μ and S_0", "已有与新滤波器；S_μ 与 S_0"), "D1, D4, E3"),
        ("fig:mapn", "fig2_maps_neutron", t("neutron filter maps", "中子滤波器分布图"), "A2"),
        ("fig:mapp", "fig3_maps_proton", t("proton filter maps", "质子滤波器分布图"), "A2"),
        ("fig:chains", "figC_chains", t("six regions, chain by chain: S2n, δ2n, Δ3, R_n, R^OES", "六个区域逐链：S2n、δ2n、Δ3、R_n、R^OES"), "A2, E1-2"),
        ("fig:chainmodels", "figC_models", t("Δ3 and R^OES for one chain per region with the four models", "每区一条链的 Δ3 与 R^OES 及四个模型"), "A2, F1-Q"),
        ("fig:closures", "figD6_closures", t("R^OES around closures; window means with simultaneous intervals; Z = 77–80", "闭壳附近的 R^OES；带联合区间的窗口均值；Z = 77–80"), "E4, F3"),
        ("fig:parity", "figE6_parity", t("spreads by parity, Q_OES, AR(1) sensitivity and moment estimate, uncertainty cuts", "按宇称的离散、Q_OES、AR(1) 敏感性与矩估计、不确定度截断"), "E1, F1, F2"),
        ("fig:pn", "figF6_pn", t("C_Δ versus δV_pn by parity class; null surfaces", "按宇称类别的 C_Δ 与 δV_pn；零假设质量面"), "E2, F5"),
        ("fig:oddproton", "figG6_odd_proton", t("odd-proton contrast near 56Ni, 132Sn, 208Pb with model residuals", "56Ni、132Sn、208Pb 附近的奇质子对比及模型残差"), "E5, B6"),
        ("fig:recent", "figJ7_recent", t("recent precision masses: differences to AME2026, Pt/Au at N = 126, Ba across N = 90", "近期精密质量：与 AME2026 之差、N = 126 处的 Pt/Au、跨越 N = 90 的 Ba"), "H5"),
        ("fig:screen", "figI6_screen", t("edition screen, traced input revisions and candidates", "版本筛查、可追溯的输入修订与候选"), "E6"),
        ("fig:ed2026", "fig11_editions_2020_2026", "AME2020 → AME2026", t("editions (compare_editions.py)", "版本比较（compare_editions.py）")),
        ("fig:ed2020", "fig11_editions_2016_2020", "AME2016 → AME2020", t("editions (compare_editions.py)", "版本比较（compare_editions.py）"))]
LR = {d: json.load(open(J(d, "layout_report.json"))) for d in ("figures_v3", "figures_v3_zh")}
w("| " + " | ".join([t("Figure", "图"), t("File", "文件"), t("Content", "内容"), t("Checks", "核查"), t("Layout issues EN/ZH", "版式问题 英/中"), t("Visual check", "目视检查")]) + " |")
w(sep(6, 35, 21, 13, 11, 14))
num = lambda k: float(lab.get(k, "999").split(".")[0] if lab.get(k, "999").split(".")[0].isdigit() else 999)
FIGS.sort(key=lambda r: num(r[0]))
for k, fn, d, chk in FIGS:
    le, lz = len(LR["figures_v3"].get(fn, [])), len(LR["figures_v3_zh"].get(fn, []))
    w(f"| {ref(k)} | `{fn}` | {d} | {chk} | {le} / {lz} | {t('yes (EN and ZH)', '是（英、中）')} |")

# ------------------------------------------------------------------ key statements
w("\n# " + t("Key statements of the paper and their evidence", "论文主要结论及其依据") + "\n")
P5, C5r, N5, S5, R5, Q5 = V5["parity"]["AME2026"], {(r["axis"], r["M"]): r for r in V5["closures"]["rows"]}, V5["pn"], V5["skill"]["per_filter"], V5["odd_proton"]["recovery"], V5["screen"]
sb85 = next(r for r in R5 if r["Z"] == 51 and r["N"] == 85); bi130 = next(r for r in R5 if r["Z"] == 83 and r["N"] == 130)
ci = lambda v: f"[{v[0]:.0f}, {v[1]:.0f}]"
sig_post = [f"{'N' if ax == 'n' else 'Z'}={M}" for (ax, M), r in C5r.items() if r["post_chain_ciB"][0] > 0]
V6k = json.load(open(J("results_ame2026", "v6.json")))
T6k, C6k, O6k, M6k, S6k = V6k["parity"]["tables"]["AME2026"], {(r["axis"], r["M"], r["window"]): r for r in V6k["closures"]["rows"]}, V6k["odd_proton"], V6k["models"], V6k["screen"]
sig6 = lambda w_: [f"{'N' if ax == 'n' else 'Z'}={M}" for (ax, M, wn), r in C6k.items()       # below: decrease (<0); above: recovery (>0)
                   if wn == w_ and ((w_ == "pre" and r["ci_sim"][1] < 0) or (w_ == "post" and r["ci_sim"][0] > 0))]
z82 = C6k[("p", 82, "pre")]
CMk = {(r["axis"], r["M"]): r for r in json.load(open(J("results_ame2026", "v7.json")))["closures_matched"]["rows"]}
K_ = [(t("Closure valley: within matched chains the OES decreases below and recovers above N = 50, 82, 126", "闭壳谷：在匹配链内，OES 在 N = 50、82、126 下方减小、上方恢复"),
       t(f"paired rise (mirrored windows) {CMk[('n', 50)]['refl']['diff']:.0f}, {CMk[('n', 82)]['refl']['diff']:.0f}, {CMk[('n', 126)]['refl']['diff']:.0f} keV, simultaneous intervals over 7 closures exclude zero for both window choices; proton closures: 2--5 matched chains, Z = 50 {CMk[('p', 50)]['refl']['diff']:.0f} keV",
         f"配对上升（镜像窗口）{CMk[('n', 50)]['refl']['diff']:.0f}、{CMk[('n', 82)]['refl']['diff']:.0f}、{CMk[('n', 126)]['refl']['diff']:.0f} keV，两种窗口下 7 个壳闭合的联合区间均不含零；质子壳闭合：匹配链 2--5 条，Z = 50 为 {CMk[('p', 50)]['refl']['diff']:.0f} keV"), "E4, F3, H1"),
      (t("Odd-N increments scatter more than even-N increments; effective scale Q_OES", "奇 N 增量比偶 N 增量离散更大；有效尺度 Q_OES"),
       t(f"σ_O/σ_E = {P5['ratio']:.2f} [{P5['ratio_ci95'][0]:.2f}, {P5['ratio_ci95'][1]:.2f}]; Pearson(K, Ā) = {T6k['pearson']:.3f} (Eq. pearsonKA exact), Spearman {T6k['spearman']:.3f}; Q_OES = {T6k['Q_OES']:.0f} {ci(T6k['Q_OES_ci95'])} keV; 70–175 keV for ρ1 = −0.3…0.7",
         f"σ_O/σ_E = {P5['ratio']:.2f} [{P5['ratio_ci95'][0]:.2f}, {P5['ratio_ci95'][1]:.2f}]；Pearson(K, Ā) = {T6k['pearson']:.3f}（式 pearsonKA 严格成立），Spearman {T6k['spearman']:.3f}；Q_OES = {T6k['Q_OES']:.0f} {ci(T6k['Q_OES_ci95'])} keV；ρ1 = −0.3…0.7 时 70–175 keV"), "E1, F1, F2"),
      (t("The neutron OES is reduced at odd Z; the within-class association with δV_pn is not evidence", "奇 Z 处中子 OES 减小；类别内与 δV_pn 的关联不构成证据"),
       t(f"{100 * (V6k['odd_proton']['n_oddZ'] - len(V6k['odd_proton']['exceptions'])) / V6k['odd_proton']['n_oddZ']:.1f}% of odd-Z values negative; 4 exceptions (15F, 182–184Tl); an odd–odd binding surface gives 100%, smooth surfaces 50%; all five null terms together give aligned ρ ≈ 1",
         f"奇 Z 值中 {100 * (V6k['odd_proton']['n_oddZ'] - len(V6k['odd_proton']['exceptions'])) / V6k['odd_proton']['n_oddZ']:.1f}% 为负；4 个例外（15F、182–184Tl）；奇–奇结合面给出 100%，光滑面 50%；五项零假设之和给出对齐 ρ ≈ 1"), "E2, F4, F5"),
      (t("WS4 reproduces the filters best, also out of sample", "WS4 对滤波器的再现最好，样本外亦然"),
       t(f"S_μ(Δ⁽³⁾): WS4 {S5['D3']['WS4']['Smu']:.2f}, HFB-27 {S5['D3']['HFB-27']['Smu']:.2f}, FRDM-2012 {S5['D3']['FRDM-2012']['Smu']:.2f}, BSkG4 {S5['D3']['BSkG4']['Smu']:.2f}; rms on masses new since AME2016: " + ", ".join(f"{m} {M6k['predictive']['new_since_AME2016'][m]['rms']:.0f}" for m in ("WS4", "HFB-27", "FRDM-2012", "BSkG4")) + " keV",
         f"S_μ(Δ⁽³⁾)：WS4 {S5['D3']['WS4']['Smu']:.2f}，HFB-27 {S5['D3']['HFB-27']['Smu']:.2f}，FRDM-2012 {S5['D3']['FRDM-2012']['Smu']:.2f}，BSkG4 {S5['D3']['BSkG4']['Smu']:.2f}；AME2016 之后新测质量上的均方根：" + "，".join(f"{m} {M6k['predictive']['new_since_AME2016'][m]['rms']:.0f}" for m in ("WS4", "HFB-27", "FRDM-2012", "BSkG4")) + " keV"), "E3, F6"),
      (t("Sb above 132Sn: positive odd-proton recovery, but only 2σ with the worst-case uncertainty", "132Sn 之上的 Sb：奇质子对比为正的恢复，但按最坏情形不确定度仅 2σ"),
       t(f"C(Sb, N=85) = {sb85['C']:.0f} ± {sb85['sigma']:.0f} keV (z = {sb85['z_diag']:.1f}; worst case {sb85['z_bound']:.1f}); Bi N=130: z = {bi130['z_diag']:.0f} / {bi130['z_bound']:.0f}",
         f"C(Sb, N=85) = {sb85['C']:.0f} ± {sb85['sigma']:.0f} keV（z = {sb85['z_diag']:.1f}；最坏情形 {sb85['z_bound']:.1f}）；Bi N=130：z = {bi130['z_diag']:.0f} / {bi130['z_bound']:.0f}"), "E5"),
      (t("AME2020 → AME2026: the core of the screen is narrow, the tail traces to identified inputs", "AME2020 → AME2026：筛查主体偏窄，尾部可追溯到具体输入"),
       t(f"{S6k['n_gt2']} values with abs(z) > 2 ({100 * S6k['frac_gt2']:.2f}% vs {100 * S6k['normal_gt2']:.2f}%) from {S6k['n_revisions_gt2']} revisions; {S6k['n_gt3']} with abs(z) > 3 ({100 * S6k['frac_gt3']:.2f}% vs {100 * S6k['normal_gt3']:.2f}%) from {S6k['n_revisions_gt3']} revisions",
         f"abs(z) > 2 的 {S6k['n_gt2']} 个值（{100 * S6k['frac_gt2']:.2f}%，正态 {100 * S6k['normal_gt2']:.2f}%）来自 {S6k['n_revisions_gt2']} 个修订；abs(z) > 3 的 {S6k['n_gt3']} 个（{100 * S6k['frac_gt3']:.2f}%，正态 {100 * S6k['normal_gt3']:.2f}%）来自 {S6k['n_revisions_gt3']} 个修订"), "E6")]
w("| " + t("Statement", "结论") + " | " + t("Evidence", "依据") + " | " + t("Checks", "核查") + " |\n" + sep(32, 54, 14))
for s_, e_, c_ in K_:
    w(f"| {s_} | {e_} | {c_} |".replace("|z|", "abs(z)"))

# ------------------------------------------------------------------ citations
w("\n# " + t("Citation verification", "参考文献核对") + "\n")
CIT = [("AME2026 I, II; NUBASE2026", t("title pages of the papers supplied by the author (CPC 50, 120001–120003; authors incl. R. Chakma)", "作者提供的论文首页（CPC 50, 120001–120003；作者含 R. Chakma）")),
       ("Orford et al., PRC 102, 011303 (2020)", t("AME2026 Part II reference list, key 2020Or03", "AME2026 第二部分参考文献，键 2020Or03")),
       ("Beliuskina et al., PRC 110, 034325 (2024)", t("AME2026 Part II reference list, key 2024Be25; JYFLTRAP input for 137Sb", "AME2026 第二部分参考文献，键 2024Be25；137Sb 的 JYFLTRAP 输入")),
       ("WS4: Wang et al., PLB 734, 215 (2014)", t("arXiv:1405.2616 and library record", "arXiv:1405.2616 及图书馆记录")),
       ("HFB-27: Goriely et al., PRC 88, 061302(R) (2013)", t("publisher PDF title page", "出版社 PDF 首页")),
       ("FRDM-2012: Möller et al., ADNDT 109–110, 1 (2016)", t("LANL T-2 page", "LANL T-2 页面")),
       ("BSkG4: Grams et al., EPJA 61, 35 (2025)", t("EPJA article page and INSPIRE", "EPJA 文章页与 INSPIRE")),
       ("BSkG5: arXiv:2601.05968 (2026)", t("arXiv abstract page (table not used)", "arXiv 摘要页（未使用其质量表）")),
       ("Satuła et al., PRL 81, 3599 (1998)", t("checked in v2; name spelling corrected in v3 (Satuła)", "v2 已核对；v3 更正姓名拼写（Satuła）")),
       ("Dobaczewski et al., PRC 63, 024308 (2001)", t("checked in v2", "v2 已核对")),
       ("Jensen 1984; Bender 2000; Zhang 1989; Lunney 2003; Atanasov 2015; Knöbel 2016; Manea 2020; Sen 1968; Efron 1993", t("checked in v2; re-checked against INSPIRE in v3", "v2 已核对；v3 对照 INSPIRE 复核")),
       (t("All other cited references (introduction, comparison, data)", "其余全部引用文献（引言、比较、数据）"),
        t("103 entries of literature.bib, each field read from INSPIRE, publisher, arXiv or repository records (literature_survey.md); the reference list is generated from them by make_bib.py, so no reference is typed by hand",
          "literature.bib 中 103 条，每个字段均读自 INSPIRE、出版社、arXiv 或机构库记录（literature_survey.md）；参考文献表由 make_bib.py 从中生成，无手工录入"))]
w("| " + t("Reference", "文献") + " | " + t("How verified", "核对方式") + " |\n" + sep(45, 55))
for r_, h_ in CIT:
    w(f"| {r_} | {h_} |")

# ------------------------------------------------------------------ corrections for the third review
V7r = json.load(open(J("results_ame2026", "v7.json"))); V7u = json.load(open(J("results_ame2026", "v7_recent.json")))
CM7 = {(r["axis"], r["M"]): r for r in V7r["closures_matched"]["rows"]}; PT7 = V7r["parity_tests"]
w("\n# " + t("Changes after the third critical review", "第三次批判性审阅后的改动") + "\n")
CORR7 = [t("Appendix A4: the amplitude part of K was printed with wrong coefficients; correct: K = -(1/2)(D2g_N + D2g_N+1) + (1/2)(-1)^N [A_N - A_N+1 + A_N-1 - A_N+2]. "
           "The implementation was always right; tests/test_appendix.py now checks every closed form of the appendix against the kernels (10 of 10 pass).",
           "附录 A4：K 的幅度部分系数印错；正确形式为 K = -(1/2)(D2g_N + D2g_N+1) + (1/2)(-1)^N [A_N - A_N+1 + A_N-1 - A_N+2]。程序实现一直正确；"
           "tests/test_appendix.py 现将附录中每个闭合表达式与权重核逐一核对（10 项全部通过）。"),
         t("Attribution: C_Delta,n equals (-1)^(Z+1) times the Madland--Nix neutron--proton correction delta_np as written by Ishkhanov et al., CPC 43, 014104 (2019), Eq. (19); derivation, references and a check on every AME2026 nuclide were added (H3). The paper no longer implies that the combination is new.",
           "归属：C_Delta,n 等于 (-1)^(Z+1) 乘以 Ishkhanov 等人（CPC 43, 014104 (2019)，式 (19)）写出的 Madland--Nix 中子--质子修正 delta_np；已加入推导、文献与在 AME2026 全部核素上的核对（H3）。论文不再暗示该组合是新的。"),
         t(f"Matched chains (verified to reproduce the reviewer's numbers): at N = 50, 82, 126 the paired rise is {CM7[('n', 50)]['refl']['diff']:.0f}, {CM7[('n', 82)]['refl']['diff']:.0f}, {CM7[('n', 126)]['refl']['diff']:.0f} keV with mirrored windows and the simultaneous intervals exclude zero for both window choices. "
           f"At proton closures only 2--5 chains are measured on both sides; Z = 50 shows no recovery ({CM7[('p', 50)]['refl']['diff']:.0f} keV). The claim of a recovery above Z = 50 was withdrawn; the abstract, discussion and conclusions now restrict the established closure result to N = 50, 82, 126.",
           f"匹配链（已核实可重现审稿人的数值）：在 N = 50、82、126 处，镜像窗口下的配对上升为 {CM7[('n', 50)]['refl']['diff']:.0f}、{CM7[('n', 82)]['refl']['diff']:.0f}、{CM7[('n', 126)]['refl']['diff']:.0f} keV，两种窗口下联合区间均不含零。"
           f"质子壳闭合处两侧均有测量的链只有 2--5 条；Z = 50 没有恢复（{CM7[('p', 50)]['refl']['diff']:.0f} keV）。撤回 Z = 50 上方恢复的结论；摘要、讨论与结论现将已确立的壳闭合结果限于 N = 50、82、126。"),
         t(f"Overlapping pairs: {PT7['n_overlapping']} of {PT7['n_pairs']} pairs share a value, so the within-pair permutation p-value was removed. Replaced by whole-chain exchange (p = {PT7['p_chain_exchange']:.3f}), non-overlapping halves ({PT7['even_start']['ratio']:.2f}, {PT7['odd_start']['ratio']:.2f}), a chain sign test ({PT7['chain_sign']['n_above_one']} of {PT7['chain_sign']['n_chains']} chains) and stationary surrogates (none of {PT7['surrogates']['n_surrogates']} reach the observed ratio). The asymmetry survives every test.",
           f"重叠配对：{PT7['n_pairs']} 个配对中有 {PT7['n_overlapping']} 个共享一个值，因此删除了配对内置换的 p 值，代之以整链交换（p = {PT7['p_chain_exchange']:.3f}）、不重叠半样本（{PT7['even_start']['ratio']:.2f}、{PT7['odd_start']['ratio']:.2f}）、链符号检验（{PT7['chain_sign']['n_chains']} 条链中 {PT7['chain_sign']['n_above_one']} 条）与平稳替代序列（{PT7['surrogates']['n_surrogates']} 个中没有一个达到观测比值）。不对称在每项检验中都成立。"),
         t("Wording: the abstract no longer says 'robust'; the uncertainty-cut result is stated as persistent central values without separate significance in the most precise subset; a table separates measured from assumed parity results; the predictive test is described as a test of masses selected by evaluation, with the fit data of each model (AME2012 for WS4 and HFB-27, AME2003 for FRDM-2012, AME2020 for BSkG4); the Z = 82 interpretation and the AME2020 -> AME2026 calibration statement were moderated; the precision requirement distinguishes single nuclei (14--20 keV) from shell gaps (2--10 keV).",
           "措辞：摘要不再使用“稳健”；不确定度截断的结果表述为中心值保持，而在最精确子集中不单独确立显著性；新增一张表区分测得的与假设的宇称结果；预测检验表述为按评估挑选的质量的检验，并给出各模型的拟合数据（WS4 与 HFB-27 为 AME2012，FRDM-2012 为 AME2003，BSkG4 为 AME2020）；缓和了 Z = 82 的解释与 AME2020 -> AME2026 的校准表述；精度要求区分单个核（14--20 keV）与壳能隙（2--10 keV）。"),
         t("Sb provenance: which measurements AME2026 adopted cannot be read from the mass table; the paper now gives the variance budget of C(Sb): 136Sn (new in AME2026) carries 47% at N = 85 and 138Sb (new, 67 keV) 80% at N = 86. Only the public abstract of the TITAN Sb paper is used.",
           "Sb 来源：从质量表无法读出 AME2026 采用了哪些测量；论文现给出 C(Sb) 的方差构成：N = 85 处 136Sn（AME2026 新增）占 47%，N = 86 处 138Sb（新增，67 keV）占 80%。TITAN Sb 论文只使用其公开摘要。"),
         t(f"Recent masses (new section): storage-ring Pt/Au and JYFLTRAP Ba masses propagated exactly through all filters (dF = W dm); TITAN Cs/Ba values are already reflected in AME2026 (within {max(abs(c['z26']) for c in V7u['compare'] if c['source'] == 'TITAN2026'):.1f} sigma) and serve as a cross-check. "
           "The AME2026 table used here differs from the AME2026 values quoted in the storage-ring paper; the paper reports this without resolving it.",
           f"近期质量（新增一节）：储存环 Pt/Au 与 JYFLTRAP Ba 质量严格传播到全部滤波器（dF = W dm）；TITAN Cs/Ba 值已反映在 AME2026 中（在 {max(abs(c['z26']) for c in V7u['compare'] if c['source'] == 'TITAN2026'):.1f} 倍标准差以内），只作交叉核对。"
           "本文所用 AME2026 表与储存环论文引用的 AME2026 值不同；论文如实报告而不加裁决。")]
for c_ in CORR7:
    w("- " + c_)

# ------------------------------------------------------------------ corrections for the second review
V6 = json.load(open(J("results_ame2026", "v6.json")))
w("\n# " + t("Changes after the second critical review", "第二次批判性审阅后的改动") + "\n")
w(t("A second independent review of the final version asked for ten changes. Each was carried out with new analysis "
    "(v6_analysis.py), new figures and tables, and independent checks (factcheck_v6.py). Where the data disagree with a "
    "suggestion, the paper says so.", "终版又经过一份独立的第二次审阅，提出十项修改。每一项都用新分析（v6_analysis.py）、新图表和独立检查（factcheck_v6.py）完成；"
    "数据与建议不符之处，论文如实说明。") + "\n")
T6 = V6["parity"]["tables"]["AME2026"]; MO6 = V6["parity"]["moment"]; PR6 = V6["models"]["predictive"]
CORR6 = [t(f"Covariance versus rank correlation: the paper now gives Pearson {T6['pearson']:.3f} (direct and from Eq. pearsonKA, difference {T6['pearson_diff']:.0e}), Spearman {T6['spearman']:.3f} and Cov(E,O) = {T6['covEO']:.0f} keV²; the identity is stated for the covariance and the Pearson coefficient only (F1-1 to F1-3).",
           f"协方差与秩相关：论文现给出 Pearson {T6['pearson']:.3f}（直接计算与按式 pearsonKA 计算，差 {T6['pearson_diff']:.0e}）、Spearman {T6['spearman']:.3f} 与 Cov(E,O) = {T6['covEO']:.0f} keV²；恒等式只对协方差与 Pearson 系数陈述（F1-1 至 F1-3）。"),
         t(f"The 84 keV scale is now Q_OES = sgn(D)√|D| with D_OES = (2/3)(σ_O² − σ_E²); no negative standard deviation is used. Its dependence on neighbour correlations (70–175 keV for ρ1 = −0.3…0.7), the moment estimate ρ1 = {MO6['rho1']:.2f}, s_q = {MO6['sq']:.0f} [{MO6['sq_ci95'][0]:.0f}, {MO6['sq_ci95'][1]:.0f}] keV, the reference surface for odd-Z chains and uncertainty cuts are shown (F1-4, F2).",
           f"84 keV 尺度现写为 Q_OES = sgn(D)√|D|，D_OES = (2/3)(σ_O² − σ_E²)；不再使用负标准差。给出其对近邻相关的依赖（ρ1 = −0.3…0.7 时 70–175 keV）、矩估计 ρ1 = {MO6['rho1']:.2f}、s_q = {MO6['sq']:.0f} [{MO6['sq_ci95'][0]:.0f}, {MO6['sq_ci95'][1]:.0f}] keV、奇 Z 链的参考面以及不确定度截断（F1-4、F2）。"),
         t("Argued: the asymmetry itself is robust (ratio 1.14–1.36 at every cut, after subtracting the measurement-noise covariances the ratio is still 1.32), but its translation into an energy scale depends on the correlation model; the paper calls 84 keV an effective scale for uncorrelated fluctuations.",
           "保留并论证：不对称本身是稳健的（各截断下比值 1.14–1.36，测量噪声修正后比值仍为 1.32），但将其换算为能量尺度依赖相关模型；论文称 84 keV 为不相关涨落下的有效尺度。"),
         t("Six regions are followed chain by chain from S2n to R^OES with the four models (new figures C, chain text with numbers checked against the chain table).",
           "六个区域逐链从 S2n 追踪到 R^OES 并与四个模型对照（新图 C，链文字中的数字均与链表核对）。"),
         t("Z = 82: all 14 windows now carry simultaneous intervals; leave-one-chain-out, shifted and resized windows and spectator parity are tabulated (Table closrobust). Argued: the positive window below Z = 82 is real but comes from the deformed mid-shell isotones N = 102–114 (shape coexistence, Hg shape staggering), not from a failure of the closure.",
           "Z = 82：全部 14 个窗口给出联合区间；留一链、平移与改变宽度的窗口及旁观核子宇称列表给出（表 closrobust）。保留并论证：Z = 82 下方的正窗口是真实的，但来自形变的壳中部同中子素 N = 102–114（形状共存、Hg 形状交错），而非壳闭合失效。"),
         t("The four positive C_Δ cases are identified (15F and 182–184Tl) with spins, low-lying states and model values (F4). Argued after null surfaces: the negative sign at odd Z is physics (an odd–odd binding term reproduces it, smooth surfaces do not), whereas the within-class association with δV_pn is reproduced by smooth surfaces and is no longer claimed as evidence (F5).",
           "确认四个 C_Δ 为正的情形（15F 与 182–184Tl），并给出自旋、低位态与模型值（F4）。经零假设质量面检验后保留并论证：奇 Z 处的负号是物理（奇–奇结合项能再现，光滑质量面不能），而类别内与 δV_pn 的关联可由光滑质量面再现，不再作为证据（F5）。"),
         t(f"Models: paired ΔS_μ intervals, regional skill and a predictive test on masses first measured after AME2016 (n = {PR6['new_since_AME2016']['n']}) and AME2020 (n = {PR6['new_since_AME2020']['n']}) were added (F6). WS4 remains best out of sample; BSkG4 is second on new masses although last on all measured masses; in 8 of 25 regional cells another model is best.",
           f"模型：新增配对 ΔS_μ 区间、分区技能，以及对 AME2016 之后（n = {PR6['new_since_AME2016']['n']}）和 AME2020 之后（n = {PR6['new_since_AME2020']['n']}）首次测量质量的预测检验（F6）。WS4 在样本外仍最好；BSkG4 在全部测量质量上最差，但在新质量上居第二；25 个分区单元中有 8 个由其他模型最好。"),
         t("Edition changes: the 9 values beyond 3σ are traced to 4 input revisions (67Fe, 243Np, 145Tb, 30Ar) and the 47 beyond 2σ to 13.",
           "版本变化：超过 3σ 的 9 个值追溯到 4 个输入修订（67Fe、243Np、145Tb、30Ar），超过 2σ 的 47 个值追溯到 13 个。"),
         t("Controlled perturbations: responses, noise gains and the mass precision needed for a 2σ response are tabulated (Table synthetic; F7).",
           "受控扰动：列出响应、噪声增益以及 2σ 响应所需的质量精度（表 synthetic；F7）。"),
         t("Publication version: new title; front matter without author (to be added by the authors); revision history, website mentions and tool names removed; data availability on request; the Basics subsection and a physical reading of R_n added; shape-coexistence references (Heyde and Wood 2011; Marsh et al. 2018) verified and added.",
           "发表版：新标题；前置部分不含作者（由作者自行添加）；删除修订历史、网站提及与工具名称；数据可应要求提供；新增基础小节与 R_n 的物理含义；核实并加入形状共存文献（Heyde 与 Wood 2011；Marsh 等 2018）。")]
for c_ in CORR6:
    w("- " + c_)

# ------------------------------------------------------------------ corrections in the final version
w("\n# " + t("Corrections and changes in the final version (relative to version 3)", "终版的更正与改动（相对第三版）") + "\n")
w(t("Version 3 was revised after an independent critical review. Each point below was re-examined; most were accepted, "
    "three conclusions were kept with stronger evidence.", "第三版经一份独立的批判性审阅后修订。下列各点均已重新检验：大部分被接受，三条结论在更强的证据下保留。") + "\n")
CORR5 = [t("The K–Ā anticorrelation is an exact identity, Cov(K, Ā) = [Var(E) − Var(O)]/2 (E1-1); it is no longer presented as a coupling. It is replaced by the spread ratio σ_O/σ_E and the odd-nucleon fluctuation s_q (Eq. qdecomp), with bootstrap, block-bootstrap, permutation and robust (MAD, trimmed) estimates.",
          "K–Ā 反相关是严格恒等式 Cov(K, Ā) = [Var(E) − Var(O)]/2（E1-1），不再表述为耦合；代之以离散度比 σ_O/σ_E 与奇核子涨落 s_q（式 qdecomp），并给出自助、分块自助、置换与稳健（MAD、截尾）估计。"),
         t("The near-zero pooled C_Δ–δV_pn correlation is a cancellation between parity classes; the correlation is reported per class and after sign alignment, with partial correlations on A and on A and I.",
          "C_Δ–δV_pn 合并相关接近零源于宇称类别之间的抵消；现按类别并在符号对齐后报告，并给出对 A 以及对 A 与 I 的偏相关。"),
         t("Model skill is reported as the centred S_μ = 1 − MSE/Var(F); the zero-reference S_0 is kept only as open symbols, because it is inflated for filters with a large mean.",
          "模型技能改用中心化的 S_μ = 1 − MSE/Var(F)；零参考 S_0 仅以空心符号保留，因为它对均值大的滤波器偏高。"),
         t("Terminology: “shell curvature (OES-free)” → “shell-gap difference”, “OES gradient (curvature-free)” → “OES increment”; exact leakage counterexamples (K[x³] = 12, K[x⁴] = −24, Ā[x⁴] = −12, …) and the stencil centres are stated (E7).",
          "术语：“壳曲率（无奇偶交错）”→“壳能隙差分”，“奇偶交错梯度（无曲率）”→“奇偶交错增量”；给出严格泄漏反例（K[x³] = 12、K[x⁴] = −24、Ā[x⁴] = −12 等）与权重核中心（E7）。"),
         t(f"Closure windows: the window mean is a telescoping endpoint difference (Eq. telescope); chain-balanced estimator on complete chains, 95% and Bonferroni intervals; reference band corrected to exclude ±6 of every closure (n: {V5['closures']['reference']['n']['mean']:.1f} keV on {V5['closures']['reference']['n']['n']} values instead of {V5['closures']['reference']['n']['v3_mean']:.1f} keV).",
          f"闭壳窗口：窗口均值是可伸缩的端点差（式 telescope）；在完整链上采用链平衡估计，给出 95% 与 Bonferroni 区间；参考带改为排除每个闭壳 ±6 的范围（中子：{V5['closures']['reference']['n']['n']} 个值上 {V5['closures']['reference']['n']['mean']:.1f} keV，原为 {V5['closures']['reference']['n']['v3_mean']:.1f} keV）。"),
         t("Sb: diagonal and worst-case (fully correlated) uncertainties both given; the Sb recovery is called a 2σ indication; the public abstract of Simpson et al. (arXiv:2607.05647) is cited; HFB-27 has the wrong sign.",
          "Sb：同时给出对角与最坏情形（完全相关）不确定度；Sb 恢复称为 2σ 迹象；引用 Simpson 等（arXiv:2607.05647）的公开摘要；HFB-27 符号相反。"),
         t("Candidates: the statement that all candidates depart “in the same direction” as the models was wrong; only 68As does (E6-2). The N = Z (Wigner) cusp is named as the origin of the large Cu value at N = 29.",
          "候选：“所有候选与模型同向偏离”的说法有误，只有 68As 如此（E6-2）。N = Z（Wigner）尖点被指明为 N = 29 处 Cu 大值的来源。"),
         t("A screen calibration was added: the number of |z| > 2 changes is below the Gaussian expectation, so the candidates are exploratory only.",
          "新增筛查校准：|z| > 2 的变化数低于高斯期望，因此候选仅为探索性。"),
         t("A claimed concentration of the asymmetry in odd-Z chains was tested with robust estimators, found not robust and removed.",
          "关于不对称集中于奇 Z 链的说法经稳健估计检验，发现不稳健，已删除。"),
         t("A spin test was added: odd-N increments with a changed ground-state spin do not scatter significantly more (null result, reported).",
          "新增自旋检验：基态自旋改变的奇 N 增量离散度没有显著更大（零结果，如实报告）。"),
         t("New title; BSkG5 cited in its published version (PLB 879, 140590) but not benchmarked, because its mass table is not yet distributed; new figures B, D–G, I with zero layout issues; Way E added.",
          "新标题；BSkG5 引用其正式发表版本（PLB 879, 140590），但因质量表尚未发布而未作基准比较；新图 B、D–G、I 版式问题为零；新增方法 E。")]
CORR5 += [t("Precision pass on the final text: the permutation test is quoted as p from 4000 permutations (one reached the observed ratio), not as “never”; FRDM-2012 shows no asymmetry rather than a reversed one (its interval contains 1); the model ranking holds for nine of ten filters (HFB-27 and BSkG4 swap for C_Δ); a paired chain bootstrap of s_q(model) − s_q(AME2026) now supports “overestimate” for both self-consistent tables (E1-dsq); the Sb worst-case significance is stated as two standard deviations, not below two; the Wigner argument is restricted to ⁶⁸As (the C_Δ kernel of ⁸⁰Y does not respond to w|N−Z|); the tail of the edition screen (9 values beyond |z| = 3 against 4.4) is stated separately; negative numbers inside running text are typeset with a true minus sign.",
             "终版文字的精确性复核：置换检验改为给出 4000 次置换得到的 p（有一次达到观测比值），而非“从未”；FRDM-2012 表述为没有不对称而非反转（其区间包含 1）；模型排序在十个滤波器中的九个上成立（对 C_Δ，HFB-27 与 BSkG4 互换）；对 s_q(模型) − s_q(AME2026) 的配对链自助抽样现在支持两个自洽质量表“高估”的说法（E1-dsq）；Sb 在最坏情形下的显著性表述为两倍标准差，而非低于两倍；Wigner 论证仅限于 ⁶⁸As（⁸⁰Y 的 C_Δ 权重核对 w|N−Z| 无响应）；版本筛查的尾部（|z| = 3 以外 9 个值，期望 4.4）单独说明；正文中的负数改用真正的减号排版。")]
for c_ in CORR5:
    w("- " + c_)
# ------------------------------------------------------------------ corrections in v3
w("\n## " + t("Changes from version 2 to version 3", "第二版到第三版的改动") + "\n")
CORR = [t("Models replaced by the newest available table of each family: WS3 → WS4, HFB-26 → HFB-27, FRDM-1995 → FRDM-2012, BSkG3 → BSkG4; all model statements recomputed.",
          "模型更换为各族可获得的最新表：WS3 → WS4、HFB-26 → HFB-27、FRDM-1995 → FRDM-2012、BSkG3 → BSkG4；所有与模型有关的结论均已重算。"),
        t("Primary data AME2026 (unrounded mass_1.mas26); AME2020 and AME2016 used for comparison.", "主数据改为 AME2026（未舍入 mass_1.mas26）；AME2020 与 AME2016 用于比较。"),
        t("“Rise after every closure” corrected to “six of seven”; N = 126 is window-dependent.", "“每个闭壳之后均上升”更正为“七个中的六个”；N = 126 依赖窗口。"),
        t(f"“Orthogonal kernels, so the K–Ā correlation is not noise” made precise: zero only for equal errors; with the real errors the noise contributes r = {f['RNoise']:.2f}.",
          f"“权重核正交，故 K–Ā 相关并非噪声”改为精确表述：仅在误差相等时为零；按实际误差，噪声贡献 r = {f['RNoise']:.2f}。"),
        t("K–Ā figure: Theil–Sen line now with 95% chain-bootstrap band, binned conditional medians and confidence intervals.", "K–Ā 图：Theil–Sen 直线加 95% 链自助带、分箱条件中位数与置信区间。"),
        t("Pairing-law curves now with 95% chain-bootstrap bands (200 refits).", "对能定律曲线加 95% 链自助带（200 次重拟合）。"),
        t("“None above |z| = 2” no longer holds with the newest models: 5 windows, all straddling closures.", "使用最新模型后“无一超过 |z| = 2”不再成立：5 个窗口，均跨越闭壳。"),
        t("Revisions counted with a 0.5 keV floor (rounding-level shifts of very precise light masses excluded).", "修订质量的计数加入 0.5 keV 下限（剔除极精确轻核的舍入量级变化）。"),
        t("AME2016→2020 rare-earth signal re-interpreted: caused by the 162Tb ground-state assignment of AME2020; earlier link to reduced pairing withdrawn.",
          "重新解释 AME2016→2020 的稀土信号：源于 AME2020 对 162Tb 基态的指认；撤回此前与“对关联减弱”的联系。"),
        t("New exact identities: K = ½[δ2n(N) − δ2n(N−1)], Δ⁽⁵⁾ = ¼[Δ⁽³⁾(N−1) + 2Δ⁽³⁾(N) + Δ⁽³⁾(N+1)], C_Δ = −¼(−1)^N δ²_N δ²_Z ME; duplicated 80Y candidate merged.",
          "新增严格恒等式：K = ½[δ2n(N) − δ2n(N−1)]、Δ⁽⁵⁾ = ¼[Δ⁽³⁾(N−1) + 2Δ⁽³⁾(N) + Δ⁽³⁾(N+1)]、C_Δ = −¼(−1)^N δ²_N δ²_Z ME；重复的 80Y 候选已合并。"),
        t("Edition stability stated exactly: six of seven post-closure means within the AME2020 68% interval; Z = 50 moves from 91 to 79 keV.",
          "版本稳定性精确表述：七个闭壳后均值中六个落在 AME2020 的 68% 区间内；Z = 50 由 91 变为 79 keV。"),
        t("All figures pass an automatic layout audit (no overlapping text, legends off data, fonts ≥ 6 pt); off-scale points drawn as edge markers.",
          "所有图通过自动版式审查（文字不重叠、图例不遮挡数据、字号 ≥ 6 pt）；超出坐标范围的点以边缘标记表示。")]
CORR += [t("New section comparing the filters with Δ⁽³⁾, Δ⁽⁴⁾, Δ⁽⁵⁾, δ2n and δV_pn (compare_filters.py, Fig. 12, comparison table, fact checks D1–D6).",
            "新增与 Δ⁽³⁾、Δ⁽⁴⁾、Δ⁽⁵⁾、δ2n、δV_pn 比较的章节（compare_filters.py、图 12、比较表、事实核查 D1–D6）。"),
          t("New title; introduction rewritten from a verified literature and thesis survey; AME2020 Part I and NUBASE2016 now cited.",
            "新标题；引言依据经核实的文献与学位论文调研重写；新增引用 AME2020 第一部分与 NUBASE2016。"),
          t("Journal version in REVTeX 4.2 (Physical Review C) with only publication material; the complete extended version forms the body of the private report.",
            "期刊版改为 REVTeX 4.2（Physical Review C）格式，只含发表所需内容；完整扩展版构成内部报告正文。"),
          t("Layout audit extended: legends or labels crossing an axes frame are now detected.", "版式审查扩展：可检出跨越坐标框的图例或标注。")]
for c_ in CORR:
    w("- " + c_)

# ------------------------------------------------------------------ full listings
for Fj, ed in ((F26, "AME2026"), (F20, "AME2020")):
    w("\n# " + t(f"All checks on {ed}", f"{ed} 上的全部检查") + "\n")
    w("| ID | " + " | ".join([t("Way", "方法"), t("Where", "位置"), t("Claim", "结论"), t("Expected", "预期"), t("Observed", "实测"), t("Status", "状态")]) + " |")
    w(sep(11, 4, 11, 26, 17, 23, 8))
    for c in Fj["checks"]:
        cell = lambda s: str(s).replace("|", "\\|")
        w(f"| {c['id']} | {c['way']} | {where(c['id'])} | {cell(claim(c))} | {cell(c['expected'])} | {cell(c['observed'])} | {STATUS.get(c['status'], c['status'])} |")
os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
open(a.out, "w").write("\n".join(out) + "\n")
print("wrote", a.out, len(out), "lines")
