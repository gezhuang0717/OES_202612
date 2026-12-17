"""
figure_text.py -- English -> Simplified Chinese dictionary for every visible figure string.

T(s, lang): returns the Chinese string for lang == "zh" when s is in ZH, otherwise s unchanged.
Mathematical symbols ($...$) are kept inside the Chinese strings.  To add a translation, add
the exact English string (as passed to T() in make_figures.py) as a key.
"""
ZH = {
    "odd": "奇", "even": "偶", "weight": "权重", "on": "作用于", "wavenumber": "波数",
    "$k=\\pi$: pure\nodd–even\npattern": "$k=\\pi$：纯\n奇偶交错\n模式",
    "shell curvature (OES-free)": "壳曲率（无奇偶交错）",
    "OES gradient (curvature-free)": "奇偶交错梯度（无曲率）",
    "odd-proton contrast": "奇质子对比量", "odd-neutron contrast": "奇中子对比量",
    "Neutron number": "中子数", "Proton number": "质子数",
    ", measured masses only; grey: nuclides in the table but filter undefined or uses an extrapolated mass. Dashed lines: magic numbers.":
        "，仅用实验测量质量；灰色：表中核素但滤波器未定义或使用外推质量。虚线：幻数。",
    "exp. all (mean)": "实验 全部（均值）", "exp. odd parity": "实验 奇宇称", "exp. even parity": "实验 偶宇称",
    "sign depends\non window": "符号依赖\n于平均窗口",
    "mean": "平均", "over": "取于",
    "neutrons beyond": "中子：越过", "protons beyond": "质子：越过",
    "rest of chart (68% band)": "核素图其余部分（68% 区间）",
    "explained variance": "解释方差",
    "shaded: worse than predicting zero\nbars: neutrons, 68% chain-bootstrap CI;  dashes: protons":
        "阴影：比预测为零更差\n柱：中子，68% 链自举置信区间；短线：质子",
    "experiment (rms of signal)": "实验（信号均方根）", "residual": "残差",
    "mass number": "质量数", "neutrons": "中子", "protons": "质子", "curves at median": "曲线取中位数",
    "smallest |z| over 4 models": "四个模型中最小的 |z|",
    "blue-grey: windows built from measured masses\nlight grey: rest of the table": "蓝灰：由测量质量构成的窗口\n浅灰：表中其余核素",
    "Same-direction misses of $G_{\\rm OES}$ by all four models: 30 strongest of": "四个模型同向偏离的 $G_{\\rm OES}$ 窗口：最强的 30 个，共",
    "windows, none above $|z|=2$": "个窗口，无一超过 $|z|=2$",
    "window centre": "窗口中心", "above": "越过",
    "closure point(s) off-scale": "个闭壳点超出坐标范围",
    "filled: all masses measured (error bars smaller than symbols where not visible); open: uses at least one extrapolated (#) mass, uncertainty 100-700 keV, bars omitted. $C_n$ for odd $Z$ only.":
        "实心：全部质量为测量值（误差棒不可见处小于符号）；空心：至少用到一个外推（#）质量，不确定度 100–700 keV，未画误差棒。$C_n$ 仅对奇 $Z$ 给出。",
    "shape-transition regions": "形状相变区", "Theil–Sen slope": "Theil–Sen 斜率", "Spearman": "Spearman",
    "chain-shift null": "链内平移零假设", "observed": "观测值", "synthetic, no link (±1σ)": "无关联合成数据（±1σ）",
    "Theil–Sen fit": "Theil–Sen 拟合", "slope": "斜率", "band: 95%": "带：95%", "median": "中位数",
    "in 10 equal-count $K_n$ bins (68%)": "（$K_n$ 等计数 10 分箱，68%）", "bands: 95%": "带：95%",
    "null tests": "零假设检验", "relative frequency": "相对频数", "all": "全部", "N even": "偶 N", "N odd": "奇 N",
    "transitional": "相变区", "without transitional": "去除相变区", "subsets and models": "子集与模型",
    "of odd-$Z$ chains": "（奇 $Z$ 同位素链）", "of odd-$N$ chains": "（奇 $N$ 同中子素链）",
    "distance past closure": "越过闭壳的距离", "chart average over": "全图平均，",
    "chart average": "全图平均", "odd-$Z$ chains next to closed shells": "紧邻闭壳的奇 $Z$ 链",
    "recovers": "恢复", "in": "于", "newly measured": "新测量", "new nuclide": "新增核素", "revised": "修订",
    "also missed by all models": "四个模型亦同向偏离", "new values vs old systematics": "新测值与旧版系统学外推之比较",
    "post-closure rise in both editions": "两版中闭壳后的上升",
}


def T(s, lang="en"):
    if lang != "zh":
        return s
    return ZH.get(s, s)
