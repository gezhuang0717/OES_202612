r"""Explanations of every line, band and marker that the captions did not explain. Used by script 4.
ADD: figure file -> (English, Chinese), appended to the caption.   SWAP: exact replacements inside existing captions.
DIAG: figures with N=Z lines. COMMON3D: added to the captions of the 3D figures and Fig. 12."""
ADD=dict(
fig1_kernels=(r"The dashed guides in (b) show the slopes $k^2$ and $k^3$, and the dotted line marks $k=\pi$, where the masses alternate between even and odd $N$.",r"（b）中虚线为 $k^2$ 和 $k^3$ 的斜率参考线，点线标出 $k=\pi$，即质量随奇偶 $N$ 交替的情形。"),
figB_comparison=(r"In (b) the dotted line marks the kink at $N=82$ and the shaded band the range $N=90$--100 in which the pairing gap grows. Bootstrap intervals in (c) need not be symmetric. In (c) the dashed line separates the established indicators (left) from the OES diagnostics (right).",r"（b）中点线标出 $N=82$ 的拐折，阴影带为对能隙增长的区间 $N=90$--100。（c）中的自助法区间不必对称，虚线左侧为已有指标，右侧为奇偶交错诊断量。"),
figC_chains=(r"Solid horizontal lines mark zero.",r"水平实线为零线。"),
figC_models=(r"The numbered vertical lines have the same meaning as in Fig.~\ref{fig:chains}. Lines at 50 (Zr) and 82 (Gd) lie next to the left frame. Solid horizontal lines mark zero.",r"带数字的竖线含义同图~\ref{fig:chains}。Zr 的 50 和 Gd 的 82 处虚线紧靠左边框。水平实线为零线。"),
figD6_closures=(r"Solid horizontal lines in (b)--(d) mark zero. The dashed vertical line in (a) marks the closure, $N=M$, and the widely dotted line in (d) $N=104$, the middle of the shell 82--126.",r"(b) 至 (d) 中水平实线为零线。(a) 中竖直虚线为壳闭合 $N=M$，(d) 中疏点线为 $N=104$，即 82--126 壳层的中点。"),
endpoint=(r"The solid horizontal line marks $T_n=0$, equal staggering below and above the closure. Numbered vertical lines mark proton numbers: dashed, the closed shells $Z=20$, 28, 50 and 82; dash-dotted, the subshells $Z=40$ at $N=50$ ($^{90}$Zr) and $Z=64$ at $N=82$ ($^{146}$Gd).",r"水平实线为 $T_n=0$，即壳闭合上下方的交错相等。带数字的竖线标出质子数：虚线为闭壳 $Z=20$、28、50 和 82，点划线为 $N=50$ 处的次壳层 $Z=40$（$^{90}$Zr）和 $N=82$ 处的 $Z=64$（$^{146}$Gd）。"),
figE6_parity=(r"Bootstrap intervals need not be symmetric. Solid horizontal lines mark zero in (b) and (c) and equal spreads, $\sigma_O/\sigma_E=1$, in (d).",r"自助法区间不必对称。水平实线在 (b) 和 (c) 中为零线，在 (d) 中表示离散相等，即 $\sigma_O/\sigma_E=1$。"),
figG6_odd_proton=(r"Solid horizontal lines mark zero.",r"水平实线为零线。"),
figJ7_recent=(r"Solid horizontal lines mark zero.",r"水平实线为零线。"),
figI6_screen=(r"The solid curve in (a) is the unit normal distribution scaled to the number of values, and the solid line in (c) marks zero.",r"（a）中实线为按总个数归一的标准正态分布，（c）中实线为零线。"),
S15=(r"The bootstrap intervals in (a) need not be symmetric. The solid line in (a) marks equal spreads. In (b) the solid, dashed and dotted curves are AME2026, HFB-27 and BSkG4.",r"(a) 中的自助法区间不必对称，水平实线表示离散相等。(b) 中实线、虚线和点线分别为 AME2026、HFB-27 和 BSkG4。"),
LD_cov=(r"Blue circles denote neutron and mixed filters, red squares proton filters.",r"蓝色圆为中子和混合滤波器，红色方形为质子滤波器。"),
S17=(r"These are $Z=20$, 28, 50 and 82, drawn where they fall inside a panel. Dash-dotted lines mark $Z=40$ at $N=50$, $Z=64$ at $N=82$ and $Z=100$ at $N=152$. An AME2020 square stands slightly to the right where an error bar is longer than the symbol.",r"即 $Z=20$、28、50 和 82，仅在位于图内时画出。点划线标出 $N=50$ 处的 $Z=40$、$N=82$ 处的 $Z=64$ 和 $N=152$ 处的 $Z=100$。误差棒长于符号时，AME2020 方块略向右移。"),
S18=(r"In (a) the upper measured points belong to odd--odd and the lower ones to even--even nuclei. The dashed lines mark $A=56$, that is $N=Z=28$, in (a) and (b), $N=82$ in (c) and $N=126$ in (d).",r"(a) 中上方的测量点为奇奇核，下方为偶偶核。虚线在 (a) 和 (b) 中标出 $A=56$，即 $N=Z=28$，在 (c) 中标出 $N=82$，在 (d) 中标出 $N=126$。"),
S20=(r"Numbered vertical lines: dashed, the closed shell $N=50$; dotted, the onset of deformation, $N=90$; dash-dotted, the gap near $N=98$ in Gd; dash-double-dotted, the proposed gap at $N=100$, which the masses do not support; widely dotted, $N=104$, the middle of the shell 82--126.",r"带数字的竖线：虚线为闭壳 $N=50$，点线为形变开始处 $N=90$，点划线为 Gd 中 $N=98$ 附近的壳隙，双点划线为已提出但未获质量支持的壳隙 $N=100$，疏点线为 $N=104$，即 82--126 壳层的中点。"),
S19=(r"The dotted lines mark the onset of deformation at $N=60$ and $N=90$, the dash-dotted lines the gaps at $N=56$ (Rb--Nb) and $N=98$ (Gd--Er), and the horizontal lines in (c) and (d) mark zero. Masses with extrapolated input are left out.",r"点线标出形变开始处 $N=60$ 和 $N=90$，点划线标出 $N=56$（Rb--Nb）和 $N=98$（Gd--Er）的壳隙，(c) 和 (d) 中的水平线为零线。涉及外推质量的位置未画出。"),
S25=(r"The dotted lines mark the onset of deformation at $N=60$ (first row) and 90 (second row), the dash-dotted lines the $N=56$ gap in Sr and Zr, and the dashed lines the closures $N=82$ (third row) and 126 (fourth row). The horizontal lines in (a)--(h) mark zero.",r"点线标出形变开始处 $N=60$（第一行）和 90（第二行），点划线标出 Sr 和 Zr 中 $N=56$ 的壳隙，虚线标出壳闭合 $N=82$（第三行）和 126（第四行）。(a)--(h) 中的水平线为零线。"),
S26=(r"White gaps separate, from top to bottom, shell gaps, $\delta_{2n}$ at the onset of deformation, $\delta V_{pn}$ and $\Delta^{(3)}_n$.",r"自上而下以空白分隔的四组依次为壳隙、形变开始处的 $\delta_{2n}$、$\delta V_{pn}$ 和 $\Delta^{(3)}_n$。"))
SWAP=dict(EN=[
("Dashed lines mark the neutron numbers discussed in the text.","Numbered vertical lines: dashed, the shell closures $N=28$, 50, 82 and 126; dash-dotted, gaps seen only in some elements, $N=32$ (K--Ti), 34 (Ca), 40 (Ni), 56 (Rb--Nb) and 98 (Gd--Er); dotted, the onset of deformation at $N=60$ and 90; dash-double-dotted, the gap proposed at $N=100$, which the masses do not support (Appendix~\\ref{app:three})."),
("Vertical dashed lines at magic neutron numbers run between columns in (b,c).","Dashed lines mark the magic numbers 8, 20, 28, 50, 82 and 126 of neutrons (vertical) and of protons up to 82 (horizontal). The vertical ones run between columns in (b,c). Arrows below the chart point to $N=60$ and 90, where deformation sets in near Zr and Sm."),
("Red denotes positive values and blue negative values. Only the colors saturate,","Red denotes positive and blue negative values, pale yellow values near zero. The color scale is an inverse hyperbolic sine, nearly linear below 100~keV and logarithmic above, so that small values stay visible. Only the colors saturate,"),
("Blue and orange denote even and odd $Z$, circles and squares even and odd $N$. Points show central values.","In (a) blue and orange denote even and odd $Z$, circles and squares even and odd $N$, and points show central values. In (b) black bars give the fraction, blue bars the correlation and orange bars the partial correlation. The dotted line marks the fraction 0.5 expected without a preferred sign. Solid lines mark zero."),
("Guides mark 126 in (b) and 90 in (c)--(f)","Vertical lines mark the closure $N=126$ (dashed) in (b) and the onset of deformation $N=90$ (dotted) in (c)--(f)"),
("The $\\pm2$ guides apply only to $z_{\\rm sys}$.","The dotted lines at $\\pm2$ are the screening threshold and apply only to $z_{\\rm sys}$."),
("Unity denotes equal uncertainties and zero denotes no change in rms error.","The dashed lines mark equal uncertainties (1) in (a) and an unchanged rms error (0) in (b) and (c)."),
],ZH=[
("虚线标示正文中讨论的中子数。","带数字的竖线：虚线为壳闭合 $N=28$、50、82 和 126；点划线为仅见于部分元素的壳隙 $N=32$（K--Ti）、34（Ca）、40（Ni）、56（Rb--Nb）和 98（Gd--Er）；点线为形变开始处 $N=60$ 和 90；双点划线为已提出但未获质量支持的壳隙 $N=100$（附录~\\ref{app:three}）。"),
("中子幻数处的竖虚线在（b、c）中位于两列之间。","虚线标出中子幻数（竖直）8、20、28、50、82、126 和至 82 为止的质子幻数（水平），其中竖直虚线在（b、c）中位于两列之间。图下方箭头指向 $N=60$ 和 90，即 Zr 和 Sm 附近形变开始处。"),
("红、蓝分别表示正、负值。","红、蓝分别表示正、负值，浅黄色表示接近零。色标为反双曲正弦，100~keV 以下近似线性，以上近似对数，使小数值也清晰可见。"),
("蓝、橙分别表示偶、奇 $Z$，圆和方形分别表示偶、奇 $N$。点为中心值。","（a）中蓝、橙分别表示偶、奇 $Z$，圆和方形分别表示偶、奇 $N$，点为中心值。（b）中黑色柱为所占比例，蓝色柱为相关系数，橙色柱为偏相关系数，点线为符号无偏向时的预期比例 0.5。实线为零线。"),
("竖线在（b）中位于 126，在（c）至（f）中位于 90","竖线在（b）中标出壳闭合 $N=126$（虚线），在（c）至（f）中标出形变开始处 $N=90$（点线）"),
("$\\pm2$ 阈值线仅适用于 $z_{\\rm sys}$。","$\\pm2$ 处的点线为筛选阈值，仅适用于 $z_{\\rm sys}$。"),
("比值为一表示不确定度相同，差值为零表示均方根误差不变。","虚线在（a）中表示不确定度相同（1），在（b、c）中表示均方根误差不变（0）。"),
])
COMMON3D=(r"Black outlines in (c) and (d) mark the chains of (e) and (f), cyan frames and rings the named positions. Solid horizontal lines in (e)--(h) mark zero. ",r"(c)、(d) 中黑框标出 (e)、(f) 所示的链，青色方框和圆圈标出已命名的位置。(e)--(h) 中水平实线为零线。")
DIAG=(r"In (c) and (d) the solid line is $N=Z$ and the dotted line $N-Z=4$. ",r"(c)、(d) 中实线为 $N=Z$，点线为 $N-Z=4$。")
