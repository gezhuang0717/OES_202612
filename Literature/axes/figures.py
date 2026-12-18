"""Build manuscript figures 2, 3 and 7. Use python figures.py en or python figures.py zh."""
import os,sys,json
from pathlib import Path
from types import SimpleNamespace
import numpy as np,pandas as pd
import style as P
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
os.chdir(Path(__file__).resolve().parent)
a=SimpleNamespace(lang=sys.argv[1],out=sys.argv[1].upper(),results='.')
Path(a.out).mkdir(exist_ok=True)
ED='AME2026'
df=pd.read_csv('chart.csv')
allnuc=set(map(tuple,pd.read_csv('background.csv').values))
def clean(filt,axis):return df[df.filt==filt]
P.use_style()
if a.lang == "zh":
    import matplotlib
    matplotlib.rcParams["font.family"] = ["Noto Sans CJK JP", "DejaVu Sans"]
    matplotlib.rcParams["axes.unicode_minus"] = True
    matplotlib.rcParams.update({"mathtext.fontset": "custom", "mathtext.rm": "Noto Sans CJK JP", "mathtext.it": "DejaVu Sans:italic",
                                "mathtext.bf": "DejaVu Sans:bold", "mathtext.sf": "Noto Sans CJK JP", "mathtext.fallback": "stixsans"})
ZH = {"frequency response": "频率响应", "normalised": "归一化", "neutron number": "中子数", "filter value (keV)": "滤波值 (keV)",
      "kink": "拐折", "pairing\nramp": "对能\n斜坡", "shell kink + growing pairing": "壳效应引起的折点＋增长的对关联",
      "model skill (AME2026)": "模型评分（AME2026）", "established": "已有", "new": "新",
      "skill relative to the data variance": "相对数据方差的技能", "open: zero-reference skill": "空心：零参考技能",
      "distance from closure": "与闭壳的距离", "mean": "平均", "neutron closures": "中子闭壳", "window means": "窗口均值",
      "below (M−5…M−2)": "闭壳前（M−5…M−2）", "above (M+3…M+6)": "闭壳后（M+3…M+6）", "reference": "参考",
      "95%": "95%", "Bonferroni (7)": "Bonferroni（7 个）", "models above": "模型（闭壳后）",
      "even-N increments, σ_E (keV)": "偶 N 增量 σ_E (keV)", "odd-N increments, σ_O (keV)": "奇 N 增量 σ_O (keV)",
      "spread by parity": "按宇称的弥散", "incoherent odd-neutron scatter": "奇中子能量的非相干涨落",
      "standard deviation": "标准差", "robust (MAD)": "稳健（MAD）", "none": "无",
      "ground-state spin test": "基态自旋检验", "even Z": "偶 Z", "odd Z": "奇 Z", "J^π changed": "J^π 改变", "J^π unchanged": "J^π 不变",
      "σ of odd-N increments (keV)": "奇 N 增量的 σ (keV)", "by parity class": "按核子数奇偶性分类", "parity-aligned sign": "宇称对齐符号",
      "mass number A": "质量数 A", "Change in OES contrast": "奇质子对比", "worst case": "最坏情形", "core": "核芯",
      "distribution of z_sys": "z_sys 分布", "unit normal": "标准正态", "number of filter values": "滤波值个数",
      "three candidates": "三个候选", "old systematics": "旧系统学", "models": "模型", "observed": "观测",
      "expected": "预期", "AME2026 data": "AME2026 数据", "(filled)": "（实心）", "(open)": "（空心）",
      "odd-neutron scatter": "奇中子能量涨落", "even": "偶", "odd": "奇", "pooled": "合并"}
T = (lambda s: ZH.get(s, s)) if a.lang == "zh" else (lambda s: s)
ZH.update({"neutron number N": "中子数 N", "distance from closure": "与壳闭合的距离", "window means": "窗口均值",
      "neutron closures": "中子壳闭合", "mean": "均值", "observed": "观测", "below": "下方", "above": "上方", "reference": "参考",
      "95%": "95%", "simultaneous (14)": "联合（14 个）", "models": "模型", "spread by parity": "按中子数奇偶性分组",
      "even-N increments, σ_E (keV)": "偶 N 增量 σ_E (keV)", "odd-N increments, σ_O (keV)": "奇 N 增量 σ_O (keV)",
      "signed contrast": "带符号的对比量", "neighbour correlation": "相邻关联", "correlation ρ₁ of neighbouring odd nuclei": "相邻奇核关联 ρ₁",
      "moment estimate": "矩估计", "largest mass uncertainty in the pair (keV)": "配对中最大的质量不确定度 (keV)",
      "uncertainty cuts": "不确定度截断", "all": "全部", "by parity class": "按核子数奇偶性分类", "data and null surfaces": "数据与零假设质量面",
      "negative at odd Z": "奇 Z 为负", "aligned ρ": "对齐 ρ", "partial ρ | A, I": "偏 ρ | A, I", "AME2026 data": "AME2026 数据",
      "white noise": "白噪声", "pairing": "对能", "odd-odd pn": "奇奇 pn", "shell": "壳", "Wigner": "Wigner", "all five": "五项之和",
      "LD": "液滴", "Change in OES contrast": "奇质子对比", "model − AME2026": "模型 − AME2026", "core": "核芯",
      "distribution of z_sys": "z_sys 分布", "unit normal": "标准正态", "number of filter values": "滤波值个数",
      "values beyond |z| = 2 by revised mass": "按修订质量归类的 |z| > 2 值", "first measured": "首次测量",
      "revised": "修订", "even": "偶", "odd": "奇", "fraction / correlation": "比例 / 相关系数", "worst case": "最坏情形",
      "measured masses only": "仅测量质量", "simultaneous": "联合"})
ZH.update({'Neutron number':'中子数','Proton number':'质子数','Shell-gap half-difference':'双中子壳隙半差','OES increment':'平均奇偶交错增量','Change in OES contrast':'奇偶交错对比量的变化','spread by parity':'按中子数奇偶性分组','Reference':'参照指标','OES diagnostics':'奇偶交错诊断量','Filter coordinate':'滤波坐标'})
T = (lambda s: ZH.get(s,s)) if a.lang=='zh' else (lambda s:s)
V5=X=json.load(open('v5.json'))
V6=json.load(open('v6.json'))
MMK={'WS4':'o','HFB-27':'s','FRDM-2012':'D','BSkG4':'^'}
MODELS = ["WS4", "HFB-27", "FRDM-2012", "BSkG4"]
MC = P.MODEL_COLORS
out=lambda x:os.path.join(a.out,x)
LAB = {"D4":r"$\Delta^{(4)}$", "D3": "$\\Delta^{(3)}$", "D5": "$\\Delta^{(5)}$", "d2n": "$\\delta_{2n}$", "dVpn": "$\\delta V_{pn}$", "Roes": "$R^{\\rm OES}$",
       "K": "$K$", "Abar": "$\\bar A$", "G": "$G_{\\rm OES}$", "CD": "$C_\\Delta$"}


# ------------------------------------------------------------------------------------------------ B
def figB():
    FC = json.load(open(os.path.join(a.results, "filter_comparison.json")))
    fig, axs = plt.subplots(1, 3, figsize=(P.WIDTH_FULL, 2.8), gridspec_kw=dict(width_ratios=[1.0, 0.95, 1.6]))
    ax = axs[0]; kq = np.array(FC["freq"]["k_over_pi"])
    sty = {"D3": ("0.35", "--"), "D5": ("0.6", "--"), "d2n": (P.OKABE["red"], ":"), "K": (P.OKABE["blue"], "-"),
           "Abar": (P.OKABE["green"], "-"), "Roes": (P.OKABE["orange"], "-")}
    for nm, (c, ls) in sty.items():
        h = np.array(FC["freq"]["H"][nm]); ax.plot(kq, h / h.max(), color=c, ls=ls, lw=1.2, label=LAB[nm])
    ax.set_xlabel("$k/\\pi$"); ax.set_ylabel(T("normalised") + " $|H(k)|$"); ax.set_ylim(-.04, 1.62); ax.set_xlim(-.025, 1.025)
    ax.set_xticks([0.25, 0.5, 0.75, 1]); ax.set_yticks([0, 0.5, 1])
    ax.legend(fontsize=6.2, loc="upper left", ncol=2, handlelength=1.4, columnspacing=0.6, borderaxespad=0.3)
    ax.set_title("(a) " + T("frequency response"), loc="left", fontsize=7.5)
    ax = axs[1]; dm = FC["demo"]; Nn = np.array(dm["N"])
    for nm, (c, ls) in (("D3", ("0.35", "--")), ("d2n", (P.OKABE["red"], ":")), ("K", (P.OKABE["blue"], "-")), ("Abar", (P.OKABE["green"], "-"))):
        ax.plot(Nn + (0.5 if nm in ("K", "Abar") else 0), np.array(dm[nm]), color=c, ls=ls, lw=1.1, marker="o" if ls == "-" else None, ms=2.0, label=LAB[nm])
    ax.axvline(82, color="0.5", lw=0.6, ls=":", gid="layout-ok")
    ax.axvspan(90, 100, color=P.OKABE["green"], alpha=0.08, lw=0, gid="layout-ok")
    ax.text(81.4, 2300, T("kink"), fontsize=6.2, color="0.35", ha="right", va="bottom")
    ax.text(95, 2300, T("pairing\nramp"), fontsize=6.2, color=P.OKABE["green"], ha="center", va="bottom", linespacing=1.0)
    ax.set_xticks(range(60,106,10))
    ax.set_xlabel(T("Filter coordinate") + " $x$"); ax.set_ylabel(T("filter value (keV)")); ax.set_xlim(Nn.min()-1, Nn.max()+1.5); ax.set_ylim(-400, 2700)
    ax.legend(fontsize=6.2, loc="center left", bbox_to_anchor=(0.0, 0.70), ncol=2, handlelength=1.6, columnspacing=0.8)
    ax.set_title("(b) " + T("shell kink + growing pairing"), loc="left", fontsize=7.5)
    ax = axs[2]; order = ["D3", "D4", "D5", "d2n", "dVpn", "Roes", "K", "Abar", "G", "CD"]; wd = 0.19
    SK = X["skill"]["per_filter"]
    lo_all = []
    for i, m in enumerate(MODELS):
        xs = np.arange(len(order)) + (i - 1.5) * wd
        smu = np.array([SK[f][m]["Smu"] for f in order]); c95 = np.array([SK[f][m]["Smu_ci95"] for f in order])
        s0 = np.array([SK[f][m]["S0"] for f in order])
        ax.bar(xs, smu, wd, color=MC[m], label=m, lw=0)
        ax.errorbar(xs, smu, yerr=[smu - c95[:, 0], c95[:, 1] - smu], fmt="none", ecolor="0.15", elinewidth=0.6)
        ax.plot(xs, s0, "o", mfc="white", mec=MC[m], ms=2.6, mew=0.7, zorder=4)
        lo_all.append(c95[:, 0].min())
    ymin = min(-0.2, np.floor(min(lo_all) * 10) / 10 - 0.05, -1.35)
    ax.axhline(0, color="0.2", lw=0.6); ax.axvline(4.5, color="0.4", lw=0.6, ls="--", gid="layout-ok")
    ax.set_xticks(range(len(order))); ax.set_xticklabels([LAB[f] for f in order], fontsize=6.8, rotation=45, ha="right", rotation_mode="anchor")
    ax.set_xlim(-0.55, len(order) - 0.45); ax.set_ylim(ymin, 1.32)
    cn = a.lang == "zh"
    ax.set_ylabel("模型评分" if cn else "Model score")
    ax.text(2, 1.18, T("Reference"), ha="center", fontsize=6.6, color="0.3"); ax.text(7, 1.18, T("OES diagnostics"), ha="center", fontsize=6.6, color="0.3")
    from matplotlib.patches import Patch
    from matplotlib.legend_handler import HandlerErrorbar
    from matplotlib.container import ErrorbarContainer
    models = [Patch(color=MC[m], label=m) for m in MODELS]
    lg=ax.legend(handles=models, fontsize=5.8, loc="upper left", bbox_to_anchor=(0.005,0.493), ncol=1, handlelength=0.85, handletextpad=0.35, columnspacing=0.7, borderaxespad=0.15, labelspacing=0.25)
    ax.add_artist(lg)
    keys=[Patch(facecolor="0.35",label=r"$S_\mu$ "+("相对均值" if cn else "vs mean")),
          Line2D([],[],marker="o",mec="0.2",mfc="white",linestyle="none",ms=3.0,label=r"$S_0$ "+("相对零值" if cn else "vs zero")),
          ax.errorbar([],[],yerr=[],fmt='none',ecolor='0.15',elinewidth=0.65,capsize=1.1,label=("95% 区间 " if cn else "95% CI ")+r"($S_\mu$)")]
    ax.legend(handles=keys,loc="lower left",bbox_to_anchor=(0.005,0.003),fontsize=6.0,handlelength=0.85,handletextpad=0.55,borderaxespad=0.2,labelspacing=0.35,handler_map={ErrorbarContainer:HandlerErrorbar(yerr_size=0.4)})
    ax.set_title("(c) " + ("模型评分（AME2026）" if cn else "Model scores (AME2026)"), loc="left", fontsize=7.5)
    fig.tight_layout(w_pad=1.6); P.save(fig, out("figB_comparison"))


# ------------------------------------------------------------------------------------------------ D
def maps(axis, stem):
    lab = "n" if axis == "n" else "p"; x_ = "N" if axis == "n" else "Z"
    specs = [("Roes", f"$R_{lab}^{{\\rm OES}}=\\Delta^{{(3)}}_{lab}({x_})-\\Delta^{{(3)}}_{lab}({x_}-2)$", 600),
             ("K", f"$K_{lab}$: " + T("Shell-gap half-difference"), 1500),
             ("Abar", f"$\\bar A_{lab}$: " + T("OES increment"), 400),
             ("C", f"$C_{lab}$: " + T("Change in OES contrast" if axis == "n" else "odd-neutron contrast"), 400)]
    fig, axs = plt.subplots(2, 2, figsize=(P.WIDTH_FULL, 5.15))
    for ax, (filt, title, vlim), pl in zip(axs.flat, specs, "abcd"):
        d = clean(filt, axis)
        x = d.N + (0.5 if (filt in ("K", "Abar") and axis == "n") else 0)
        y = d.Z + (0.5 if (filt in ("K", "Abar") and axis == "p") else 0)
        assert np.allclose(x,d.pos) and np.allclose(y,d.Z)
        mesh = P.chart_map(ax, zip(x, y, d.value), vlim, background=allnuc)
        ax.set_xlabel((T("Filter coordinate")+" $N+1/2$") if filt in ("K","Abar") else T("Neutron number")+" $N$"); ax.set_ylabel(T("Proton number") + " $Z$")
        ax.set_xlim(-1, max(160, x.max()+2)); ax.set_ylim(-1, max(112, y.max()+2)); ax.set_title(title, loc="left", fontsize=7.8)
        cb = fig.colorbar(mesh, ax=ax, fraction=0.035, pad=0.06, extend="both"); cb.set_label("keV", fontsize=7); cb.ax.tick_params(labelsize=6.5)
        P.panel_label(ax, f"({pl})", x=0.02, y=0.96); ax.tick_params(labelsize=6.8)
    fig.tight_layout(h_pad=0.6, w_pad=0.6, rect=(0, 0.015, 1, 1)); P.save(fig, out(stem))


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
figB()
maps("n","fig2_maps_neutron")
figE()
