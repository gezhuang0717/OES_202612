"""
oes.i18n_fc -- Chinese wording of the fact-check claims (shared by the fact-check report and the
private report, so both editions use identical translations).  translate_claim(text, "zh") returns
the Chinese sentence; any claim without a template is returned unchanged (and should get one).
"""
import re

ZHT = [(r"n and 1H mass excesses read; they cancel exactly in every filter kernel", "读取中子与 1H 质量过剩；它们在每个滤波器权重核中严格相消"),
       (r"ground-state count and measured count", "基态数与测量值数"),
       (r"every (\S+) value equals its textbook definition", r"每个 \1 值等于其教科书定义"),
       (r"(\S+) filter values equal independent recomputation", r"\1 的滤波值与独立重算一致"),
       (r"'measured' flag of R_n equals independent check of the 4 masses", "R_n 的“测量”标记与对 4 个质量的独立检查一致"),
       (r"\|H\(k\)\| of (\S+) equals closed form", r"\1 的 |H(k)| 等于解析式"),
       (r"post-closure mean after (\S+)", r"\1 之后的闭壳后均值"),
       (r"explained variance (\S+) (\S+) \((\w)\)", r"解释方差 \1 \2（\3）"),
       (r"pairing-law fit (\w) (\w+)", lambda m: "对能定律拟合 " + m.group(1) + (" 奇" if m.group(2) == "odd" else " 偶")),
       (r"chart-average C_Delta at d=(-?\d+)", r"d=\1 处全图平均 C_Delta"),
       (r"top-5 neutron consensus misses and the number of neutron windows with min\|z\| > 2", "前 5 个中子一致偏离及 min|z|>2 的中子窗口数"),
       (r"Spearman (\S+)-(\S+) \(neutrons\)", r"\1-\2 的 Spearman 系数（中子）"),
       (r"(\S+) mass rms vs the analysed edition is consistent with the published value", r"\1 相对所分析版本的质量均方根与发表值一致"),
       (r"rise of (\S+) after (\S+) is positive for every window", r"\2 之后 \1 的上升在所有平均窗口下均为正"),
       (r"(\S+) easiest and (\S+) hardest for every model and both axes, also for A>=60", r"对所有模型与两个方向（含 A≥60）\1 最易、\2 最难"),
       (r"anticorrelation is not an artefact", "反相关并非人为效应"),
       (r"(\w+) at N=(\d+) is among the deepest quenches at d=1", r"N=\2 的 \1 属于 d=1 处最深的淬灭之列")]



def translate_claim(s, lang):
    if lang != "zh":
        return s
    for pat, rep in ZHT:
        if re.fullmatch(pat, s):
            return re.sub(pat, rep, s)
    return s
