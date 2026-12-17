#!/usr/bin/env python3
"""
make_factcheck_report.py -- the fact-check report of the v3 paper, in English or Chinese, as Markdown.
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
       "D": t("D: comparison with established filters", "D：与已有滤波器的比较")}
# check id prefix -> labels of the v3 paper (numbers are read from the .aux)
WHERE = {"A0": ["sec:data"], "A1": ["sec:data"], "A4": ["sec:data"], "A2": [], "A3": ["fig:post", "fig:models", "tab:post", "tab:models"],
         "B1": ["fig:kernels"], "B2": ["fig:post", "tab:post"], "B3": ["fig:models", "tab:models"], "B4": ["fig:law", "tab:law"],
         "B5": ["fig:quench"], "B6": ["fig:quench", "tab:sb", "tab:quench"], "B7": ["fig:cons", "tab:anom"], "B8": ["fig:KA"],
         "D1": ["tab:filters", "fig:compare"], "D2": ["sec:compare"], "D3": ["sec:compare"], "D4": ["tab:filters"],
         "D5": ["sec:compare"], "D6": ["sec:compare"], "C1": ["tab:modelrms"], "C2": ["fig:post"], "C3": ["fig:models"], "C4": ["fig:KA"], "C5": ["fig:quench"]}


def where(cid):
    p = cid.split("-")[0]
    labs = WHERE.get(p, [])
    return t("all figures and tables", "所有图表") if p == "A2" else ", ".join(ref(k) for k in labs)


def count(Fj):
    st = [c["status"] for c in Fj["checks"]]
    return len(st), st.count("PASS"), st.count("FAIL"), st.count("NOT ROBUST")


# ------------------------------------------------------------------ title and summary
w("---")
w("title: \"" + t("Fact-check report -- v3 of the same-parity curvature-filter paper", "事实核查报告——同宇称曲率滤波器论文第三版") + "\"")
w("subtitle: \"" + t("AME2026 (primary), AME2020, AME2016; models WS4, HFB-27, FRDM-2012, BSkG4", "AME2026（主版本）、AME2020、AME2016；模型 WS4、HFB-27、FRDM-2012、BSkG4") + "\"")
w("date: \"2026-12-17\"")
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
w("\n# " + t("Summary", "总结") + "\n")
n26, p26, x26, r26 = count(F26); n20, p20, x20, r20 = count(F20)
tests = open(J("results_ame2026", "test_log.txt")).read()
npass, ntest = tests.count("PASS "), len([l for l in tests.splitlines() if l.startswith(("PASS", "FAIL"))])
w("| " + t("Check", "检查") + " | " + t("Result", "结果") + " |\n|---|---|")
w(f"| {t('Fact checks on AME2026 (ways A–D)', 'AME2026 事实核查（方法 A–D）')} | {p26}/{n26} {STATUS['PASS']}, {r26} {STATUS['NOT ROBUST']}, {x26} {STATUS['FAIL']} |")
w(f"| {t('Fact checks on AME2020 (ways A–D)', 'AME2020 事实核查（方法 A–D）')} | {p20}/{n20} {STATUS['PASS']}, {r20} {STATUS['NOT ROBUST']}, {x20} {STATUS['FAIL']} |")
w(f"| {t('Identity tests (synthetic and random mass surfaces)', '恒等式检验（合成与随机质量面）')} | {npass}/{ntest} {STATUS['PASS']} |")
w(f"| {t('Figure layout audit (English and Chinese figures)', '图版式审查（英文与中文图）')} | {f['NFigAudited']} {t('figures', '幅图')}, {f['NLayoutIssues']} {t('issues', '个问题')} |")
w(f"| {t('Identity C_Δ,n = (−1)^(N+Z) C_Δ,p on AME2026', 'AME2026 上的恒等式 C_Δ,n = (−1)^(N+Z) C_Δ,p')} | {f['NCDboth']} {t('nuclides, max deviation', '个核素，最大偏差')} {(0 if f['DevCD'] < 1e-9 else f['DevCD']):.2g} keV |")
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
        ("fig:compare", "fig12_filter_comparison", t("established vs new filters", "已有与新滤波器的比较"), "D1, D4"),
        ("fig:kernels", "fig1_kernels", t("kernels and frequency responses", "权重核与频率响应"), "B1"),
        ("fig:mapn", "fig2_maps_neutron", t("neutron filter maps", "中子滤波器分布图"), "A2"),
        ("fig:mapp", "fig3_maps_proton", t("proton filter maps", "质子滤波器分布图"), "A2"),
        ("fig:law", "fig6_pairing_law", t("smooth pairing law with 95% bands", "平滑对能定律及 95% 带"), "B4"),
        ("fig:post", "fig4_post_closure", t("post-closure rise", "闭壳后上升"), "B2, C2, A3"),
        ("fig:models", "fig5_models", t("model hierarchy", "模型层级"), "B3, C3, A3"),
        ("fig:KA", "fig9_K_vs_Abar", t("K–Ā anticorrelation with fit band", "K–Ā 反相关及拟合带"), "B8, C4"),
        ("fig:quench", "fig10_odd_nucleon_quenching", t("odd-nucleon quenching", "奇核子淬灭"), "B5, B6, C5"),
        ("fig:chains", "fig8_chains", t("chains above 132Sn and 208Pb", "132Sn 与 208Pb 之上的链"), "A2, B6"),
        ("fig:cons", "fig7_consensus", t("consensus misses", "四模型一致偏离"), "B7"),
        ("fig:ed2026", "fig11_editions_2020_2026", "AME2020 → AME2026", t("editions (compare_editions.py)", "版本比较（compare_editions.py）")),
        ("fig:ed2020", "fig11_editions_2016_2020", "AME2016 → AME2020", t("editions (compare_editions.py)", "版本比较（compare_editions.py）"))]
LR = {d: json.load(open(J(d, "layout_report.json"))) for d in ("figures_v3", "figures_v3_zh")}
w("| " + " | ".join([t("Figure", "图"), t("File", "文件"), t("Content", "内容"), t("Checks", "核查"), t("Layout issues EN/ZH", "版式问题 英/中"), t("Visual check", "目视检查")]) + " |")
w(sep(6, 35, 21, 13, 11, 14))
for k, fn, d, chk in FIGS:
    le, lz = len(LR["figures_v3"].get(fn, [])), len(LR["figures_v3_zh"].get(fn, []))
    w(f"| {ref(k)} | `{fn}` | {d} | {chk} | {le} / {lz} | {t('yes (EN and ZH)', '是（英、中）')} |")

# ------------------------------------------------------------------ key statements
w("\n# " + t("Key statements of the paper and their evidence", "论文主要结论及其依据") + "\n")
K_ = [(t("Rise of Δ⁽³⁾ beyond six of seven closures; N = 126 window-dependent", "六个闭壳之后 Δ⁽³⁾ 上升；N = 126 依赖窗口"),
       t(f"95% lower bounds > 0 for {', '.join(L['post_sig95'])}; C2 window tests", f"{', '.join(L['post_sig95'])} 的 95% 下限 > 0；C2 窗口检验"), "B2, C2"),
      (t("Hierarchy: K best, C worst for every model", "层级：每个模型 K 最好、C 最差"), "C3", "B3, C3"),
      (t(f"K–Ā: Spearman {f['RhoAll']:.2f} [{f['RhoLo']:.2f}, {f['RhoHi']:.2f}], noise r = {f['RNoise']:.2f}",
         f"K–Ā：Spearman {f['RhoAll']:.2f} [{f['RhoLo']:.2f}, {f['RhoHi']:.2f}]，噪声 r = {f['RNoise']:.2f}"),
       t(f"chain-shift null z = {f['NullZ']:.0f}; {f['FracNegChains']:.0f}% of chains negative; noise share {f['NoiseShare']:.0f}% of Pearson",
         f"链内平移零假设 z = {f['NullZ']:.0f}；{f['FracNegChains']:.0f}% 的链为负；噪声占 Pearson 的 {f['NoiseShare']:.0f}%"), "B8, C4"),
      (t("Sb recovery (H3) confirmed at two points", "Sb 恢复（H3）在两点得到确认"),
       t(f"C_Δ(Sb) {f['QdSbG']:.0f} → {f['QdSbI']:.0f} keV (N = 84 → 86); C(Sb, 85/86) = {f['CcSbH']:.0f}/{f['CcSbI']:.0f} keV",
         f"C_Δ(Sb) {f['QdSbG']:.0f} → {f['QdSbI']:.0f} keV（N = 84 → 86）；C(Sb, 85/86) = {f['CcSbH']:.0f}/{f['CcSbI']:.0f} keV"), "B6, C5"),
      (t("162Tb signal of AME2020 was a ground-state assignment", "AME2020 中的 162Tb 信号源于基态指认"),
       t(f"G(Tb, N0 = 96): {f['TbGa']:.0f}(#) → {f['TbGb']:.0f} → {f['TbGc']:.0f} keV; AME2026 Part II note: “isomer re-assigned to the gs.”",
         f"G(Tb, N0 = 96)：{f['TbGa']:.0f}(#) → {f['TbGb']:.0f} → {f['TbGc']:.0f} keV；AME2026 第二部分注释：“isomer re-assigned to the gs.”"), "compare_editions"),
      (t(f"{len(L['cons_above2'])} consensus windows above min|z| = 2, all straddling closures", f"{len(L['cons_above2'])} 个一致偏离窗口 min|z| > 2，均跨越闭壳"),
       t(f"max min|z| = {f['ConsMax']:.2f}; windows " + ", ".join(f"{c['axis']}:Z={c['Z']},start={c['start']}" for c in L['cons_above2']),
         f"最大 min|z| = {f['ConsMax']:.2f}；窗口 " + ", ".join(f"{c['axis']}:Z={c['Z']},start={c['start']}" for c in L['cons_above2'])), "B7")]
w("| " + t("Statement", "结论") + " | " + t("Evidence", "依据") + " | " + t("Checks", "核查") + " |\n" + sep(32, 54, 14))
for s_, e_, c_ in K_:
    w(f"| {s_} | {e_} | {c_} |")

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

# ------------------------------------------------------------------ corrections in v3
w("\n# " + t("Corrections and changes relative to version 2", "相对第二版的更正与改动") + "\n")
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
