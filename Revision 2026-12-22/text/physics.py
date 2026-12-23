r"""Plain physics explanations of the paper, English and Chinese. Used by script 4 (papers) and, for the figures, by script 8 (figure atlas).
INSERT  text added to the main paper: (where, English anchor, Chinese anchor, English text, Chinese text). where = 'before' or 'after' the anchor, 'end' = end of the paragraph before the anchor
FIX     sentences corrected in both papers
TABLE   the table "which filter answers which question"
GUIDE   one explanation per figure: file name -> (label, English, Chinese)
Values come from the checked table UQ/data/filters.csv: @F{D3,50,82} value and uncertainty in keV of filter D3 at Z=50, N=82 (add ,p for the proton direction); @N{...} the rounded value alone;
@P{51,83} percentage of the staggering that the odd proton removes, relative to the mean of the two neighboring chains; @M the median of that percentage."""
INSERT=[
# ---------------- introduction
('before','\\paragraph{From measurements to evaluated masses.}','\\paragraph{从实验测量到质量评价。}',
r"""\paragraph{Four signatures in the masses.} Four physical effects recur in this work, and each leaves a simple trace in the masses (Fig.~\ref{fig:S35}). First, neutrons gain energy by forming pairs. The last neutron is therefore bound more strongly at even $N$ than at odd $N$, and $S_n$ zigzags along a chain. The size of this zigzag is the odd--even staggering. Second, once a shell is full, the next neutron must enter a higher level, and the separation energies drop by about the energy gap. Third, a nucleus that becomes deformed gains binding, so that $S_{2n}$ rises where it would normally fall. Fourth, an unpaired proton and an unpaired neutron attract each other. An odd--odd nucleus thus recovers part of the energy that the unpaired neutron costs, and the zigzag is smaller in chains of odd $Z$. These effects amount to between 0.1 and several MeV, compared with a total binding energy of about 1000~MeV in a heavy nucleus. The filters remove the large smooth part and keep the small local one.

""",
r"""\paragraph{质量中的四种信号。} 本文反复涉及四种物理效应，每种都在质量中留下简单的痕迹（图~\ref{fig:S35}）。第一，中子配对可获得能量，因此最后一个中子在偶 $N$ 时比在奇 $N$ 时束缚得更紧，$S_n$ 沿同位素链呈锯齿状，锯齿的大小即奇偶交错。第二，壳层填满后，下一个中子必须进入更高的能级，分离能随之下降，降幅约等于能隙。第三，原子核发生形变时结合能增加，$S_{2n}$ 在本应下降处反而上升。第四，未配对的质子与未配对的中子相互吸引，奇奇核因此收回未配对中子所损失的部分能量，奇 $Z$ 链的锯齿较小。这些效应的大小在 0.1 至数 MeV 之间，而重核的总结合能约为 1000~MeV。滤波器去除巨大的光滑部分，保留微小的局域部分。

"""),
('end','\\section{Theory: exact kernels and their meaning}','\\section{理论：精确权重核及其含义}',
r" Appendix~\ref{app:guide} explains in plain terms what each filter and each figure shows.",r"附录~\ref{app:guide} 用通俗的语言说明每个滤波器和每幅图的含义。"),
# ---------------- frequency picture
('before','\\begin{figure*}[tb]\n\\centering\n\\includegraphics[width=\\textwidth]{fig1_kernels}','\\begin{figure*}[tb]\n\\centering\n\\includegraphics[width=\\textwidth]{fig1_kernels}',
r"""This picture can be read without formulas. A smooth trend of the masses is a slow oscillation, at small $k$. The alternation between even and odd $N$ is the fastest oscillation possible, at $k=\pi$. An alternation whose size changes slowly lies just beside $k=\pi$. $\Dthree$ transmits the alternation itself. $\Roes$, $\Ab$ and $\Goes$ block a constant alternation and transmit only its changes, much as a slope is insensitive to the height of a hill.

""",
r"""这一图像无需公式即可理解。质量的光滑趋势相当于缓慢振荡，对应小 $k$；奇偶 $N$ 之间的交替是可能的最快振荡，对应 $k=\pi$；幅度缓慢变化的交替则紧邻 $k=\pi$。$\Dthree$ 直接透过这种交替。$\Roes$、$\Ab$ 和 $\Goes$ 阻挡恒定的交替，只透过其变化，正如坡度与山的高度无关。

"""),
# ---------------- interpretation of the filters
('end','\\paragraph{Two-neutron separation-energy residual $R_n$.}','\\paragraph{双中子分离能残差 $R_n$。}',
r" The examples below use AME2026 and are collected in Table~\ref{tab:guide}.",r"以下实例均取自 AME2026，并汇总于表~\ref{tab:guide}。"),
('end','\\paragraph{Same-parity OES increment $\\Roes_n$.}','\\paragraph{同奇偶性奇偶交错增量 $\\Roes_n$。}',
r" In Sn, $R_n$ is @F{Roes,50,82}~keV at $N=82$ and @F{Roes,50,84}~keV at $N=84$. $S_{2n}$ first lies above the line through its neighbors and then below it, which is the kink made by a closure.",
r"Sn 中 $R_n$ 在 $N=82$ 处为 @F{Roes,50,82}~keV，在 $N=84$ 处为 @F{Roes,50,84}~keV：$S_{2n}$ 先高于相邻两点的连线，随后低于该连线，这就是闭壳造成的折点。"),
('end','\\paragraph{Shell-gap half-difference $K$.}','\\paragraph{双中子壳隙半差 $K$。}',
r" At a closure the even positions $M$ and $M+2$ are dominated by the peak of $\Dthree(M)$, which reflects the gap and not strong pairing. The odd position $M+1$ avoids this peak. There the increment is @F{Roes,50,83}~keV in Sn at $N=83$, so the staggering is weaker above the closure, and @F{Roes,82,127}~keV in Pb at $N=127$, where it is stronger.",
r"在闭壳处，偶数位置 $M$ 和 $M+2$ 主要反映 $\Dthree(M)$ 的峰，该峰来自壳隙而非强配对。奇数位置 $M+1$ 不受此峰影响：Sn 在 $N=83$ 处的增量为 @F{Roes,50,83}~keV，说明闭壳上方交错较弱；Pb 在 $N=127$ 处为 @F{Roes,82,127}~keV，说明闭壳上方交错较强。"),
('end','\\paragraph{Parity-averaged OES increment $\\Ab$.}','\\paragraph{奇偶平均交错增量 $\\Ab$。}',
r" The order of the signs tells a closure from the onset of deformation. At a closure the gap rises to a peak and falls again, so $K$ is first positive and then negative, @F{K,82,125} and @F{K,82,127}~keV at $x=125.5$ and 127.5 in Pb. All 49 chains with data on both sides of $N=50$, 82 or 126 follow this order. At the onset of deformation the gap passes through a minimum and the order is reversed, @F{K,62,89} and @F{K,62,90}~keV at $x=89.5$ and 90.5 in Sm.",
r"由符号的先后可区分闭壳与形变的开始。在闭壳处，壳隙先升到峰值再下降，$K$ 先正后负，Pb 在 $x=125.5$ 和 127.5 处为 @F{K,82,125} 和 @F{K,82,127}~keV。在 $N=50$、82 或 126 两侧均有数据的 49 条链全部遵循这一次序。在形变开始处，壳隙经过极小值，次序相反，Sm 在 $x=89.5$ 和 90.5 处为 @F{K,62,89} 和 @F{K,62,90}~keV。"),
('end','\\paragraph{Parity-averaged OES curvature $\\Goes$.}','\\paragraph{奇偶平均交错曲率 $\\Goes$。}',
r" In short, $\Ab$ tells whether the zigzag as a whole grows or shrinks. In Gd it is @F{Abar,64,89}~keV at $x=89.5$ and @F{Abar,64,90}~keV at 90.5. The staggering grows up to the onset of deformation and shrinks directly after it.",
r"简言之，$\Ab$ 表示锯齿整体是在增大还是减小。Gd 在 $x=89.5$ 处为 @F{Abar,64,89}~keV，在 90.5 处为 @F{Abar,64,90}~keV，即交错在形变开始之前增大，之后立即减小。"),
('end','\\paragraph{Transverse OES contrast $C_\\Delta$.}','\\paragraph{跨链奇偶交错对比量 $C_\\Delta$。}',
r" A maximum of the staggering gives a negative and a minimum a positive value, for example @F{G,62,89}~keV in Sm at $N_0=89$, where the staggering peaks.",
r"交错的极大值给出负值，极小值给出正值。例如 Sm 在 $N_0=89$ 处为 @F{G,62,89}~keV，该处交错达到极大。"),
('end','\\paragraph{Change in transverse OES contrast $C$.}','\\paragraph{跨链奇偶交错对比量的增量 $C$。}',
r" It measures how much of the zigzag an odd proton removes. In Sb at $N=83$ the value of @F{CD,51,83}~keV corresponds to @P{51,83}\% of the mean staggering of Sn and Te at the same $N$.",
r"该量表示奇质子使锯齿减小了多少。Sb 在 $N=83$ 处为 @F{CD,51,83}~keV，相当于同一 $N$ 处 Sn 与 Te 平均交错的 @P{51,83}\%。"),
('end','\\paragraph{Cross-shell OES difference $T_n$.}','\\paragraph{跨壳奇偶交错差 $T_n$。}',
r" In Bi, $C=@V{C,83,129}$~keV at $N=129$ means that the contrast has weakened from @F{CD,83,127} to @F{CD,83,129}~keV.",
r"Bi 在 $N=129$ 处 $C=@V{C,83,129}$~keV，表示对比量由 @F{CD,83,127} 减弱至 @F{CD,83,129}~keV。"),
# ---------------- comparison figure
('end','\\begin{figure*}[tb]\n\\centering\n\\includegraphics[width=\\textwidth]{figB_comparison}','\\begin{figure*}[tb]\n\\centering\n\\includegraphics[width=\\textwidth]{figB_comparison}',
r" The artificial chain in panel (b) contains only two effects, a closure at $N=82$ and a pairing gap that grows between $N=90$ and 100, so each filter can be judged by which of the two it shows. In panel (c) a score of 1 means a perfect prediction. A score of 0 means that the model does no better than quoting the average value, and a negative score that it does worse.",
r"(b) 中的人造同位素链只含两种效应，即 $N=82$ 处的闭壳和 $N=90$ 至 100 之间增大的对能隙，因此可直接看出各滤波器显示的是哪一种。(c) 中评分 1 表示完全准确，0 表示模型并不优于直接采用平均值，负值表示更差。"),
# ---------------- the chart
('before','\\begin{figure*}[tb]\n\\centering\n\\includegraphics[width=\\textwidth]{fig2_maps_neutron}','\\begin{figure*}[tb]\n\\centering\n\\includegraphics[width=\\textwidth]{fig2_maps_neutron}',
r"""The maps separate two kinds of structure by their shape. A closed neutron shell depends mainly on the number of neutrons. It appears at the same $N$ in many elements and forms a straight vertical stripe. Deformation depends on protons and neutrons together. Its onset appears only in a group of neighboring elements and forms a short, irregular patch. An isolated cell of strong color needs caution, because one inaccurate mass changes several neighboring cells in a fixed pattern (Sec.~\ref{sec:synthetic}). In Fig.~\ref{fig:mapn}(d) the strongest colors lie at light nuclei near $N=Z$, where the additional binding of the $N=Z$ nuclei enters the filter.

""",
r"""图中两类结构可由形状区分。中子闭壳主要取决于中子数，在许多元素中出现于同一 $N$，形成笔直的竖条。形变取决于质子和中子的共同作用，其开始只出现在一组相邻元素中，形成短而不规则的斑块。孤立的深色单元需谨慎对待，因为一个不准确的质量会按固定图样改变若干相邻单元（第~\ref{sec:synthetic}~节）。图~\ref{fig:mapn}（d）中颜色最深处位于 $N=Z$ 附近的轻核，$N=Z$ 核的附加结合能在此进入滤波量。

"""),
# ---------------- six regions
('end','\\paragraph{Ni, Cu, Zn ($N=40$, 50).}','\\paragraph{Ni、Cu、Zn（$N=40$、50）。}',
r" The gaps at $N=32$ and 34 are confined to elements near Ca. Their common explanation is that each proton added to the $f_{7/2}$ orbital attracts the neutrons in $f_{5/2}$ and lowers that orbital, which closes the gaps again in Ti and Cr~\cite{Otsuka2020}.",
r"$N=32$ 和 34 处的壳隙仅限于 Ca 附近的元素。通常的解释是，每增加一个 $f_{7/2}$ 质子，便吸引 $f_{5/2}$ 轨道上的中子并使该轨道下降，从而在 Ti 和 Cr 中重新填平壳隙~\cite{Otsuka2020}。"),
('end','\\paragraph{Zr, Mo, Ru ($N=56$, 60).}','\\paragraph{Zr、Mo、Ru（$N=56$、60）。}',
r" Cu has one proton outside the closed shell $Z=28$. This proton attracts the odd neutron and reduces the zigzag [Fig.~\ref{fig:S35}(e,f)].",
r"Cu 在 $Z=28$ 闭壳之外有一个质子，该质子吸引奇中子，使锯齿减小[图~\ref{fig:S35}(e)、(f)]。"),
('end','\\paragraph{Sn, Sb, Te ($N=82$).}','\\paragraph{Sn、Sb、Te（$N=82$）。}',
r" In simple terms, the neutron pair that leads to $^{101}$Zr is bound more strongly than the pair that leads to $^{99}$Zr, although it would normally be bound more weakly. The nucleus gains the difference by becoming deformed.",
r"简单地说，形成 $^{101}$Zr 的那一对中子本应比形成 $^{99}$Zr 的一对束缚得更弱，实际上却更紧，其差额来自原子核的形变。"),
('end','\\paragraph{Sm, Gd, Dy ($N=90$).}','\\paragraph{Sm、Gd、Dy（$N=90$）。}',
r" The weaker staggering above $N=82$ has been reproduced by shell-model calculations~\cite{Coraggio2013}. It is strongest near $Z=50$. In Ce the odd-$N$ values on the two sides, @F{D3,58,81} and @F{D3,58,83}~keV, are nearly equal.",
r"$N=82$ 上方较弱的交错已由壳模型计算重现~\cite{Coraggio2013}，在 $Z=50$ 附近最为明显。Ce 中两侧的奇 $N$ 数值 @F{D3,58,81} 和 @F{D3,58,83}~keV 几乎相等。"),
('end','\\paragraph{Pb, Bi, Po ($N=126$).}','\\paragraph{Pb、Bi、Po（$N=126$）。}',
r" The maximum does not require stronger pairing. At $N=89$ the odd nucleus is compared with a neighbor that still belongs to the weakly deformed side and with one that already gains deformation energy. The average of these two lies lower in energy, and the odd nucleus appears less bound.",
r"这一极大值并不需要更强的对关联。在 $N=89$ 处，奇核的两个邻核一个仍处于弱形变一侧，另一个已获得形变能，两者的平均能量较低，奇核因而显得束缚较弱。"),
('end','\\paragraph{Models.} Figure~\\ref{fig:chainmodels}','\\paragraph{模型。}图~\\ref{fig:chainmodels}',
r" The reason is the odd proton. It suppresses the staggering most strongly at $N=127$, and this suppression fades as more neutrons are added (Sec.~\ref{sec:cores}).",
r"其原因在于奇质子：它在 $N=127$ 处对交错的抑制最强，随着中子增加，这种抑制逐渐减弱（第~\ref{sec:cores}~节）。"),
# ---------------- closures
('after','\\section{Odd--even staggering across shell closures}\\label{sec:closures}\n','\\section{跨越壳闭合的奇偶交错}\\label{sec:closures}\n',
r"""This section asks whether the staggering weakens next to a closed shell. A simple picture suggests that it does [Fig.~\ref{fig:S35}(c)]. A pair gains energy by scattering between levels close to the Fermi surface. In the middle of a shell many such levels are open. Next to a closure the levels below the gap are almost full and those above it are far away, so the gain is smaller. The staggering should then form a valley around the closure. The closure itself is an exception, because $\Dthree(M)$ contains half of the gap and forms a peak inside the valley. The comparison has to avoid one pitfall. Different elements have been measured on the two sides of a closure, and a difference between them could be mistaken for an effect of the shell. The same chains are therefore used on both sides.

""",
r"""本节考察奇偶交错在闭壳附近是否减弱。简单的图像支持这一预期[图~\ref{fig:S35}(c)]：核子对通过在费米面附近的能级之间散射获得能量。在壳层中部，许多这样的能级是空的；紧邻闭壳时，能隙下方的能级几乎填满，上方的能级又相距很远，能量增益因此较小，交错应在闭壳两侧形成低谷。闭壳本身是例外，因为 $\Dthree(M)$ 包含壳隙的一半，在谷中形成一个峰。比较时须避免一个陷阱：闭壳两侧测量过的元素不同，元素之间的差别可能被误认为壳效应，因此两侧均采用同一组链。

"""),
('before','\\section{Parity-dependent fluctuations of the odd--even staggering}','\\section{奇偶交错的奇偶性相关涨落}',
r"""\paragraph{Summary.} The valley exists in every chain that can be compared across $N=50$, 82 or 126. Close to the closure the staggering is on average 12\%, 13\% and 21\% smaller than five or six neutrons away. Most of this decrease builds up while the last neutrons fill the shell, as expected when fewer and fewer levels remain open. Above the closure the staggering recovers only in part within six neutrons. The valley is what weaker pairing would produce, but $\Dthree$ also contains a contribution of the level spacing, so masses alone do not prove this cause (Sec.~\ref{sec:discussion}).

""",
r"""\paragraph{小结。} 凡能跨越 $N=50$、82 或 126 比较的链均呈现低谷。闭壳附近的交错比相距五至六个中子处平均小 12\%、13\% 和 21\%。这一减小大部分产生于最后几个中子填满壳层的过程中，与可用能级越来越少的预期一致。在闭壳上方六个中子以内，交错仅部分恢复。较弱的配对会产生这样的低谷，但 $\Dthree$ 还包含能级间距的贡献，因此仅凭质量不能证明这一成因（第~\ref{sec:discussion}~节）。

"""),
# ---------------- parity
('after','\\label{sec:KA}\n','\\label{sec:KA}\n',
r"""This section asks where the mass surface is irregular, at even or at odd neutron number. In a nucleus with even $N$ all neutrons are paired, and each pair is spread over several levels. The energy depends on an average over these levels and changes smoothly from one isotope to the next. In a nucleus with odd $N$ one neutron occupies a single level. Its energy depends on which level this is and on how the level moves with the shape of the nucleus. One therefore expects the irregularities mainly at odd $N$. The filter itself introduces no such difference, because $\Roes$ has the same weights at both parities apart from the overall sign.

""",
r"""本节考察质量面的不规则性出现在偶中子数还是奇中子数。偶 $N$ 核中所有中子均已配对，每一对分布在若干能级上，能量取决于这些能级的平均，在相邻同位素之间平滑变化。奇 $N$ 核中有一个中子占据单一能级，其能量取决于是哪一个能级，以及该能级如何随核的形状移动。因此预期不规则性主要出现在奇 $N$。滤波器本身不引入这种差别，因为除整体符号外，$\Roes$ 在两种奇偶性下的权重相同。

"""),
('before','\\section{Odd-proton suppression and proton--neutron correlations}','\\section{奇质子抑制与质子--中子关联}',
r"""\paragraph{Summary.} The staggering changes more irregularly at odd $N$ than at even $N$, by a factor of 1.40 in standard deviation. The irregularity is not random from one isotope to the next. It drifts over several isotopes, as would happen if the level of the odd neutron and its surroundings changed gradually. A change of the ground-state spin does not produce a measurably larger step. A mass model that describes only the average strength of pairing will miss this part of the mass surface.

""",
r"""\paragraph{小结。} 奇 $N$ 处交错的变化比偶 $N$ 处更不规则，标准差之比为 1.40。这种不规则性并非在相邻同位素之间随机出现，而是在若干同位素范围内缓慢漂移，正如奇中子的能级及其环境逐渐变化时所预期的那样。基态自旋的改变并未带来可测出的更大跳变。仅描述平均对关联强度的质量模型会遗漏质量面的这一部分。

"""),
# ---------------- odd proton
('after','\\label{sec:pn}\n','\\label{sec:pn}\n',
r"""This section asks what a single unpaired proton does to the neutron staggering. An odd neutron costs energy because it has no partner. If the proton number is odd as well, the two unpaired nucleons attract each other and return part of this cost [Fig.~\ref{fig:S35}(e,f)]. The neutron zigzag should then be smaller in a chain of odd $Z$ than in the two neighboring chains of even $Z$. $C_{\Delta,n}$ measures this difference directly, and a negative value at odd $Z$ means that the zigzag is reduced.

""",
r"""本节考察单个未配对质子对中子奇偶交错的影响。奇中子没有配对伙伴，因而损失能量。若质子数也为奇数，两个未配对核子相互吸引，可收回部分损失[图~\ref{fig:S35}(e)、(f)]。奇 $Z$ 链的中子锯齿因此应小于相邻两条偶 $Z$ 链。$C_{\Delta,n}$ 直接度量这一差别，奇 $Z$ 处为负表示锯齿减小。

"""),
('before','\\section{Local structure next to $^{132}$Sn and $^{208}$Pb}','\\section{$^{132}$Sn 和 $^{208}$Pb 附近的局域结构}',
r"""\paragraph{Summary.} An odd proton lowers the neutron staggering in all but four of the 1006 cases, by 308~keV on average. At odd $N$, for $Z\geq20$ and $N-Z\geq4$, the median reduction is @M\% of the staggering in the neighboring chains. The extra binding of odd--odd nuclei explains the sign. The correlation with $\delta V_{pn}$ adds little to this conclusion, because both quantities become smaller in heavier nuclei for reasons that have nothing to do with local structure.

""",
r"""\paragraph{小结。} 1006 例中除 4 例外，奇质子均使中子奇偶交错减小，平均减小 308~keV。对 $Z\geq20$、$N-Z\geq4$ 的奇 $N$ 核，减小量的中位数为相邻链交错的 @M\%。奇奇核的附加结合能解释了其符号。与 $\delta V_{pn}$ 的相关对此结论帮助不大，因为两者在较重的核中都变小，其原因与局域结构无关。

"""),
# ---------------- cores
('after','\\label{sec:cores}\n','\\label{sec:cores}\n',
r"""Nuclei just outside a doubly magic core are the simplest place to study the attraction between a proton and a neutron. In $^{134}$Sb and $^{210}$Bi one proton and one neutron move outside a nearly inert core, so the masses show the energy of a single proton--neutron pair almost undisturbed. With each further neutron the picture becomes less simple, because the added neutrons also pair with one another.

""",
r"""紧邻双幻核芯之外的核最便于研究质子与中子之间的吸引。在 $^{134}$Sb 和 $^{210}$Bi 中，一个质子和一个中子在近乎惰性的核芯外运动，质量因此几乎不受干扰地反映单个质子--中子对的能量。每增加一个中子，图像便复杂一分，因为新加入的中子之间也会配对。

"""),
('before','\\section{Global and regional model performance}','\\section{模型的全局与分区表现}',
r"""\paragraph{Summary.} One neutron beyond the core the odd proton removes @P{51,83}\% of the neutron staggering in Sb and @P{83,127}\% in Bi, measured against the neighboring even-$Z$ chains. These are among the largest fractions in the chart. The effect fades as neutrons are added. In Bi this recovery is firmly established. In Sb it depends on correlations between the masses that are not yet published. The four models disagree with the data and with each other on both the depth of the minimum and the recovery.

""",
r"""\paragraph{小结。} 在核芯外多一个中子处，与相邻偶 $Z$ 链相比，奇质子使 Sb 的中子奇偶交错减小 @P{51,83}\%，使 Bi 减小 @P{83,127}\%，属于核素图上最大的比例之列。随着中子增加，该效应逐渐减弱。这一恢复在 Bi 中已确切证实，在 Sb 中则取决于尚未公布的质量相关性。四个模型在极小值的深度和恢复程度上与数据不符，彼此之间也不一致。

"""),
# ---------------- models
('after','\\section{Global and regional model performance}\\label{sec:models}\n','\\section{模型的全局与分区表现}\\label{sec:models}\n',
r"""This section asks how well mass models describe differences between neighboring nuclei. A model can have small mass errors and still miss local structure, or the reverse. If its error is nearly the same in neighboring nuclei, the error cancels in a filter. If the error jumps from one nucleus to the next, the filter retains it. The mass rms and the filter scores therefore test different properties.

""",
r"""本节考察质量模型对相邻核之间差别的描述能力。质量误差小的模型仍可能给不出局域结构，反之亦然。若模型误差在相邻核中几乎相同，则在滤波量中相消；若误差在相邻核之间跳变，则保留在滤波量中。质量均方根误差与滤波评分因此检验的是不同的性质。

"""),
('before','\\section{AME2026 updates and priorities for precision measurements}','\\section{AME2026 的更新与精密测量的优先事项}',
r"""\paragraph{Summary.} WS4 is the most accurate model overall, for masses and for all ten filters. Even so, it fails in specific places, among them the parity contrast and the recovery beyond the doubly magic cores. No model predicts the two-neutron increments at $A=150$--200 better than their average value. A small mass error therefore does not guarantee the correct local structure.

""",
r"""\paragraph{小结。} 无论对质量还是对全部十个滤波量，WS4 总体上最准确。即便如此，它在某些特定之处仍不成功，例如奇偶性对比以及双幻核芯之外的恢复。对 $A=150$--200 的双中子增量，没有模型优于其平均值。质量误差小并不保证局域结构正确。

"""),
# ---------------- editions
('after','\\label{sec:editions}\n','\\label{sec:editions}\n',
r"""New masses change the picture in two ways. They replace extrapolated values, which can move a filter by hundreds of keV, and they reduce uncertainties, which decides whether a small structure is real. This section follows three examples of this process: recent campaigns in Pt, Au and Ba, the region around $N=90$, and all filter values that became purely experimental between AME2020 and AME2026.

""",
r"""新的质量以两种方式改变图像：取代外推值，这可使滤波值移动数百 keV；减小不确定度，这决定微小的结构是否真实。本节考察三个实例：Pt、Au 和 Ba 的近期测量，$N=90$ 附近的核区，以及从 AME2020 到 AME2026 成为纯实验值的全部滤波值。

"""),
('after','\\subsection{Evolution of the two-neutron shell gap near $N=90$}\n','\\subsection{$N=90$ 附近双中子壳隙的演化}\n',
r"""
Between $N=88$ and 92 the rare-earth nuclei change from weakly to strongly deformed. Each neutron pair added during this change gains deformation energy in addition to its usual binding. $S_{2n}$ then falls more slowly or even rises, and $\delta_{2n}$ passes through a minimum. In $K$ the minimum appears as a negative value followed by a positive one, the reverse of a closed shell.
""",
r"""
在 $N=88$ 与 92 之间，稀土核由弱形变转为强形变。在此过程中加入的每一对中子除通常的结合能外还获得形变能，$S_{2n}$ 因而下降变缓甚至上升，$\delta_{2n}$ 经过极小值。该极小值在 $K$ 中表现为先负后正，与闭壳相反。
"""),
# ---------------- discussion and conclusions
('after','\\label{sec:discussion}\n','\\label{sec:discussion}\n',
r"""
\paragraph{Physical picture.} The results fit one picture. The neutron staggering depends on how many levels are open to a pair, on the particular level that the odd neutron occupies, and on the attraction between the odd neutron and an odd proton. The first dependence accounts, at least qualitatively, for the valley around the closures. The second is a natural reason why odd-$N$ nuclei are more irregular than even-$N$ nuclei. The third lowers the staggering in odd-$Z$ chains, by the largest fraction next to doubly magic cores. The mass models describe the average size of these effects better than their changes, and they fail in different places. HFB-27 and BSkG4 exaggerate the rise of the staggering above several closures, FRDM-2012 shows no rise above $N=50$, 82 and 126, and WS4 reverses the order of the two parities. The local filters thus indicate which ingredient of a model needs attention, which the mass rms cannot do. The points below state how far this picture is supported.
""",
r"""
\paragraph{物理图像。} 以上结果可归入同一图像。中子奇偶交错取决于核子对可用能级的多少、奇中子所占据的特定能级，以及奇中子与奇质子之间的吸引。第一种依赖至少定性地解释了闭壳两侧的低谷；第二种可自然地解释奇 $N$ 核为何比偶 $N$ 核更不规则；第三种减小奇 $Z$ 链的交错，且在双幻核芯附近减小的比例最大。质量模型对这些效应平均大小的描述优于对其变化的描述，且各模型失效之处不同：HFB-27 和 BSkG4 夸大了若干闭壳上方交错的回升，FRDM-2012 在 $N=50$、82 和 126 上方没有回升，WS4 则颠倒了两种奇偶性的次序。局域滤波量因此能指出模型的哪个成分需要改进，而质量均方根误差做不到这一点。以下各段说明这一图像得到多大程度的支持。
"""),
('after','\\section{Conclusions}\\label{sec:conclusions}\n','\\section{结论}\\label{sec:conclusions}\n',
r"""Three physical results stand out. The neutron staggering is weaker next to $N=50$, 82 and 126 than farther away. The staggering changes more irregularly at odd than at even neutron number. An odd proton lowers the neutron staggering almost everywhere, and by the largest fraction just outside $^{132}$Sn and near $^{208}$Pb. None of the four mass models reproduces all three quantitatively.

""",
r"""三项物理结果最为突出。$N=50$、82 和 126 附近的中子奇偶交错弱于远离闭壳处。奇中子数处交错的变化比偶中子数处更不规则。奇质子几乎处处减小中子奇偶交错，且在紧邻 $^{132}$Sn 之外和 $^{208}$Pb 附近减小的比例最大。四个质量模型均不能定量重现全部三项结果。

"""),
]
FIX={'EN':[('The largest odd-proton suppression occurs near doubly magic cores.',r'In relative terms the odd-proton suppression is strongest next to doubly magic cores, where it reaches @P{83,127}\% in Bi at $N=127$, @P{81,125}\% in Tl at $N=125$ and @P{51,83}\% in Sb at $N=83$. In absolute terms it is largest in lighter nuclei near $N=Z$.')],
'ZH':[('奇质子抑制在双幻核芯附近最强。',r'就相对大小而言，奇质子抑制在双幻核芯附近最强，$N=127$ 处的 Bi、$N=125$ 处的 Tl 和 $N=83$ 处的 Sb 分别达到 @P{83,127}\%、@P{81,125}\% 和 @P{51,83}\%。就绝对大小而言，它在 $N=Z$ 附近的较轻核中最大。')]}
# filter, question, positive, negative, example; English and Chinese
TABLE=[
(r'$\delta_{2n}$',r'How large is the step in the binding of a neutron pair?',r'usual fall of $S_{2n}$, large at a closure',r'$S_{2n}$ rises: deformation sets in',r'@N{gap,50,82} at $^{132}$Sn, @N{gap,40,59} at $^{99}$Zr',
 r'中子对的束缚下降多少？',r'$S_{2n}$ 正常下降，闭壳处很大',r'$S_{2n}$ 上升：形变开始',r'$^{132}$Sn 处 @N{gap,50,82}，$^{99}$Zr 处 @N{gap,40,59}'),
(r'$\Dthree$, odd $N$',r'What does an unpaired neutron cost?',r'odd nucleus less bound (usual)',r'only odd--odd $N=Z$ nuclei',r'@N{D3,50,81} below and @N{D3,50,83} above $N=82$ in Sn',
 r'未配对中子损失多少能量？',r'奇核束缚较弱（通常情形）',r'仅见于 $N=Z$ 的奇奇核',r'Sn 中 $N=82$ 下方 @N{D3,50,81}，上方 @N{D3,50,83}'),
(r'$\Dthree$, even $N$',r'The same plus half the level spacing',r'usual; a peak marks a gap',r'not observed',r'@N{D3,50,82} at $^{132}$Sn',
 r'同上，另加能级间距的一半',r'通常情形；峰表示壳隙',r'未观察到',r'$^{132}$Sn 处 @N{D3,50,82}'),
(r'$\Roes$',r'Has the zigzag changed over two neutrons?',r'it has grown',r'it has shrunk',r'@N{Roes,50,83} in Sn at $N=83$, @N{Roes,82,127} in Pb at $N=127$',
 r'两个中子之间锯齿是否变化？',r'增大',r'减小',r'Sn 在 $N=83$ 处 @N{Roes,50,83}，Pb 在 $N=127$ 处 @N{Roes,82,127}'),
(r'$K$',r'Is the shell gap rising or falling?',r'rising',r'falling',r'@N{K,82,125} then @N{K,82,127} in Pb; @N{K,62,89} then @N{K,62,90} in Sm',
 r'壳隙在上升还是下降？',r'上升',r'下降',r'Pb：先 @N{K,82,125} 后 @N{K,82,127}；Sm：先 @N{K,62,89} 后 @N{K,62,90}'),
(r'$\Ab$',r'Does the zigzag as a whole grow or shrink?',r'grows',r'shrinks',r'@N{Abar,64,89} then @N{Abar,64,90} in Gd at $N=90$',
 r'锯齿整体增大还是减小？',r'增大',r'减小',r'Gd 在 $N=90$ 处：先 @N{Abar,64,89} 后 @N{Abar,64,90}'),
(r'$\Goes$',r'Is there a maximum or a minimum of the zigzag?',r'minimum',r'maximum',r'@N{G,62,89} in Sm at $N_0=89$',
 r'锯齿有极大值还是极小值？',r'极小值',r'极大值',r'Sm 在 $N_0=89$ 处 @N{G,62,89}'),
(r'$C_\Delta$, odd $Z$',r'How much does an odd proton change the zigzag?',r'larger than in even-$Z$ neighbors (4 of 1006)',r'smaller (usual)',r'@N{CD,51,83} in Sb at $N=83$, @N{CD,83,127} in Bi at $N=127$',
 r'奇质子使锯齿改变多少？',r'大于偶 $Z$ 邻链（1006 例中 4 例）',r'较小（通常情形）',r'Sb 在 $N=83$ 处 @N{CD,51,83}，Bi 在 $N=127$ 处 @N{CD,83,127}'),
(r'$T_n$',r'Is the zigzag larger above a closure than below?',r'larger above',r'smaller above',r'@N{End,50,82} in Sn, @N{End,82,126} in Pb',
 r'闭壳上方的锯齿是否大于下方？',r'上方较大',r'上方较小',r'Sn 为 @N{End,50,82}，Pb 为 @N{End,82,126}'),
(r'$\delta V_{pn}$',r'How strongly do the last protons and neutrons attract?',r'attraction (all measured cases)',r'not observed',r'@N{Vpn,82,126} at $^{208}$Pb, @N{Vpn,82,128} at $^{210}$Pb',
 r'最后的质子与中子吸引有多强？',r'吸引（全部实测情形）',r'未观察到',r'$^{208}$Pb 处 @N{Vpn,82,126}，$^{210}$Pb 处 @N{Vpn,82,128}')]

# figure file -> (label, English, Chinese)
GUIDE={
'fig1_kernels':('fig:kernels',r"In (b) slow trends of the masses lie on the left and the alternation between even and odd $N$ at the right edge. A filter responds where its curve is high. $\Dthree$ is highest at the right edge, so it measures the zigzag itself. All others fall to zero there, so they show only changes of the zigzag. A steeper rise on the left means that more of the smooth background is removed.",
r"(b) 中质量的缓慢趋势位于左侧，奇偶 $N$ 的交替位于右边缘，曲线高处即滤波器的响应所在。$\Dthree$ 在右边缘最高，因此度量锯齿本身；其余滤波器在该处为零，因此只显示锯齿的变化。左侧上升越陡，去除的光滑背景越多。"),
'figB_comparison':('fig:compare',r"Panel (b) is a test with a known answer. $\delta_{2n}$ sees the closure at $N=82$ on top of a constant offset, $K$ turns it into a positive and a negative spike, and $\Ab$ shows the slow growth of the pairing gap as a plateau. No filter shows only one effect. Panel (c) rates the models: 1 is perfect, 0 is no better than the average value, and below 0 is worse. The established indicators score higher because a large part of them is smooth and easy to predict.",
r"(b) 是已知答案的检验：$\delta_{2n}$ 在恒定偏移之上显示 $N=82$ 的闭壳，$K$ 将其变为一正一负两个尖峰，$\Ab$ 则以平台显示对能隙的缓慢增大。没有哪个滤波器只显示一种效应。(c) 为模型评分：1 为完全准确，0 不优于平均值，低于 0 则更差。常用指标的评分较高，因为它们有很大一部分是光滑且易于预言的。"),
'fig2_maps_neutron':('fig:mapn',r"Straight vertical stripes are closed neutron shells, at the same $N$ in many elements. The short patches near the arrows at $N=60$ and 90 are the onset of deformation, which appears only in some elements. In (b) a closure is red and then blue, whereas the onset of deformation is blue and then red. Large pale areas are regions where the binding changes smoothly.",
r"笔直的竖条为中子闭壳，在许多元素中位于同一 $N$。$N=60$ 和 90 箭头附近的短斑块为形变开始，仅见于部分元素。(b) 中闭壳先红后蓝，形变开始则先蓝后红。大片浅色区域的结合能变化平滑。"),
'figC_chains':('fig:chains',r"Read each column from top to bottom. $S_{2n}$ falls steadily, drops at a closure and rises at the onset of deformation. $\delta_{2n}$ turns the drop into a peak and the rise into a dip. $\Dthree$ gives the size of the zigzag, and its peak at a closed shell contains half of the gap. The last two rows show changes only. They are the same data, once with and once without the alternating sign.",
r"每列自上而下阅读。$S_{2n}$ 平稳下降，在闭壳处骤降，在形变开始处上升。$\delta_{2n}$ 将骤降变为峰，将上升变为谷。$\Dthree$ 给出锯齿的大小，其在闭壳处的峰包含壳隙的一半。最后两行只显示变化，两者为同一数据，区别仅在于是否带交替符号。"),
'figC_models':('fig:chainmodels',r"The curves follow the points where a large gap dominates and leave them where the signal comes from the odd neutron. Two places are clear: Ca beyond $N=28$, where the models give too large a zigzag at odd $N$, and Gd at $N=89$, where the measured increment of @F{Roes,64,89}~keV lies above all four curves. The strong oscillation of HFB-27 is a property of that model and has no counterpart in the data.",
r"在大壳隙主导之处曲线与数据点一致，在信号来自奇中子之处则偏离。有两处最为明显：Ca 在 $N=28$ 之后，模型给出的奇 $N$ 锯齿过大；Gd 在 $N=89$ 处，实测增量 @F{Roes,64,89}~keV 高于全部四条曲线。HFB-27 的强烈振荡是该模型自身的性质，数据中没有对应。"),
'figD6_closures':('fig:closures',r"Panel (a) shows the valley: the points sink towards the closure from the left and stay low just to the right of it. In (b) each open symbol is one element. A symbol above zero means that its zigzag is smaller near the closure than farther away. At $N=50$, 82 and 126 all symbols lie above zero. Panel (c) treats the two sides separately, and (d) shows that the unusual result below $Z=82$ comes from nuclei near the middle of the neutron shell.",
r"(a) 显示低谷：数据点自左向闭壳下沉，在其右侧仍保持较低。(b) 中每个空心符号为一种元素，位于零线以上表示闭壳附近的锯齿小于远离闭壳处；$N=50$、82 和 126 处全部符号均在零线以上。(c) 分别处理两侧。(d) 表明 $Z=82$ 下方的反常结果来自中子壳层中部附近的核。"),
'endpoint':('newendpoint',r"Each symbol compares the zigzag two neutrons above the closure with that two neutrons below. Below the zero line the staggering is weaker above the closure. This holds for most elements at $N=50$ and 82 and most strongly near $Z=50$. At $N=126$ the symbols scatter around zero. $^{208}$Pb and $^{132}$Sn thus behave differently, with @F{End,82,126} and @F{End,50,82}~keV.",
r"每个符号比较闭壳上方与下方各两个中子处的锯齿。位于零线以下表示闭壳上方的交错较弱，$N=50$ 和 82 处的多数元素如此，在 $Z=50$ 附近最强。$N=126$ 处的符号分布在零线两侧。$^{208}$Pb 与 $^{132}$Sn 的表现因此不同，分别为 @F{End,82,126} 和 @F{End,50,82}~keV。"),
'figE6_parity':('fig:parity',r"In (a) the distance above the solid line shows how much more irregular the odd-$N$ nuclei are. AME2026, HFB-27 and BSkG4 lie above the line and WS4 below. In (c) a value of $-\tfrac12$ would mean that the energy of the odd neutron jumps at random from one odd nucleus to the next. The data lie close to zero, so this energy drifts slowly. Panel (d) shows that the result is not caused by poorly known masses, because it remains when only precise masses are used.",
r"(a) 中数据点高出实线的距离表示奇 $N$ 核更不规则的程度，AME2026、HFB-27 和 BSkG4 在线上方，WS4 在下方。(c) 中若为 $-\tfrac12$，则表示奇中子的能量在相邻奇核之间随机跳变；数据接近零，说明该能量缓慢漂移。(d) 表明结果并非由不精确的质量引起，因为仅用精确质量时它依然存在。"),
'figF6_pn':('fig:pn',r"In (a) almost all odd-$Z$ points lie below zero: an odd proton reduces the neutron zigzag. The even-$Z$ points lie above zero because these chains are compared with odd-$Z$ neighbors. Panel (b) repeats the test on artificial masses. Among the single terms, only an extra binding of odd--odd nuclei gives the observed sign everywhere. The bars also show that smooth artificial masses produce a high correlation, so the correlation alone is no evidence for a common local cause.",
r"(a) 中几乎所有奇 $Z$ 点均在零线以下，即奇质子减小中子锯齿。偶 $Z$ 点在零线以上，因为它们是与奇 $Z$ 邻链比较的。(b) 在人造质量上重复同一检验：各单项中，只有奇奇核的附加结合能处处给出观测到的符号。图中还表明，光滑的人造质量也会产生很高的相关，因此仅凭相关不能证明存在共同的局域成因。"),
'figG6_odd_proton':('fig:oddproton',r"Follow the filled circles, the element with one proton more than the core. In Sb and Bi they fall to a sharp minimum one neutron beyond the core and then climb back. The open squares, with one proton fewer, behave in the opposite way: in Tl the reduction weakens from @F{CD,81,125}~keV at $N=125$ to @F{CD,81,127}~keV at $N=127$. A proton and a neutron in the same region of their shells attract strongly, a missing proton and an added neutron do not. The middle row shows that no model follows both the minimum and the recovery.",
r"先看实心圆，即比核芯多一个质子的元素：在 Sb 和 Bi 中，它们在核芯外多一个中子处降至尖锐的极小值，随后回升。空心方块（少一个质子）的行为相反：Tl 中的减小量由 $N=125$ 处的 @F{CD,81,125}~keV 减弱至 $N=127$ 处的 @F{CD,81,127}~keV。处于各自壳层相同区域的质子与中子强烈吸引，缺少的质子与新增的中子则不然。中间一行表明，没有模型能同时给出极小值和恢复过程。"),
'figJ7_recent':('fig:recent',r"The figure asks how much the conclusions depend on single campaigns. In (a) a point far from zero is a mass that would change AME2026. In the other panels the distance between the orange and the black or gray symbols is the effect on a filter. In Ba the changes are tens of keV and leave the signs of the structures near $N=90$ unchanged. The largest mass differences, above 100~keV, occur for three of the five Pt and Au nuclei.",
r"本图检验结论在多大程度上依赖单次测量。(a) 中远离零的点表示该质量会改变 AME2026。其余各图中，橙色符号与黑色或灰色符号之间的距离即对滤波量的影响。Ba 中的变化为数十 keV，不改变 $N=90$ 附近结构的符号。最大的质量差超过 100~keV，出现在五个 Pt、Au 核中的三个。"),
'K90':('fig:K90',r"In (c) the elements from Nd to Dy are blue on the left of the dotted line and red on the right. Their gap falls to a minimum at $N=89$ and recovers, the mark of a sudden change of shape. From Xe to Pr the red column is missing, so the change is weaker or more gradual there. Panels (e) and (f) show the two cases side by side, Ba without and Sm with the minimum. No model gives both the full dip and the full recovery in Sm.",
r"(c) 中从 Nd 到 Dy，点线左侧为蓝色，右侧为红色：其壳隙在 $N=89$ 处降至极小值后回升，这是形状突变的标志。从 Xe 到 Pr 没有红色一列，说明变化较弱或较平缓。(e)、(f) 并列给出两种情形：Ba 没有极小值，Sm 有。没有模型能同时给出 Sm 中完整的下降与回升。"),
'figI6_screen':('fig:screen',r"The histogram in (a) shows how far filter values moved when extrapolated masses were replaced by measured ones. It is narrower than the normal curve, which suggests that the AME2020 extrapolations were more accurate than their stated uncertainties. The few large changes in (b) come from a handful of masses, each of which enters several filters. Panel (c) shows the two nuclei that deserve a closer look. Their values moved by more than two standard deviations, and all four models lie on the same side of the new value.",
r"(a) 的直方图显示外推质量被实测质量取代后滤波值移动了多少。其分布窄于正态曲线，提示 AME2020 的外推比所给不确定度更准确。(b) 中少数较大的变化来自几个质量，每个质量进入多个滤波量。(c) 给出值得进一步研究的两个核：其数值移动超过两倍标准差，且四个模型均位于新值的同一侧。"),
'S01':('fig:S01',r"The high ridge at $N=82$ is the shell gap. For pairing, compare the odd positions on its two sides. In Sn they fall from @F{D3,50,81} to @F{D3,50,83}~keV, in Ce they stay the same, @F{D3,58,81} and @F{D3,58,83}~keV. The drop of the staggering is therefore strongest near $Z=50$.",
r"$N=82$ 处的高脊为壳隙。考察对关联应比较其两侧的奇数位置：Sn 中由 @F{D3,50,81} 降至 @F{D3,50,83}~keV，Ce 中保持不变，为 @F{D3,58,81} 和 @F{D3,58,83}~keV。交错的下降因此在 $Z=50$ 附近最强。"),
'S02':('fig:S02',r"The ridge at $N=28$ runs through many elements, the one at $N=32$ only through a few around Ca. In Ca the two gaps are @F{gap,20,28} and @F{gap,20,32}~keV with only @F{gap,20,30}~keV between them. In Cr nothing remains at $N=32$. The high value in Fe at $N=26$ has a different origin, the additional binding at $N=Z$.",
r"$N=28$ 的脊贯穿多种元素，$N=32$ 的脊仅限于 Ca 附近。Ca 的两个壳隙为 @F{gap,20,28} 和 @F{gap,20,32}~keV，其间仅为 @F{gap,20,30}~keV。Cr 在 $N=32$ 处已无信号。Fe 在 $N=26$ 处的高值来源不同，来自 $N=Z$ 的附加结合。"),
'S03':('fig:S03',r"The gap at $N=50$ produces a positive stripe at $N=50$ and a negative one at $N=52$. The quieter column between them carries the pairing information: at $N=51$ the increment is @F{Roes,36,51} in Kr and @F{Roes,40,51}~keV in Zr. The staggering is weaker just above the closure than just below it.",
r"$N=50$ 的壳隙在 $N=50$ 处产生正条纹，在 $N=52$ 处产生负条纹。两者之间的一列反映对关联：$N=51$ 处 Kr 为 @F{Roes,36,51}，Zr 为 @F{Roes,40,51}~keV，说明紧邻闭壳上方的交错弱于下方。"),
'S04':('fig:S04',r"The stripes at $N=126$ and 128 come from the gap. At $N=127$ the increment is positive in Pb, @F{Roes,82,127}~keV, and in Po, @F{Roes,84,127}~keV, in contrast to $N=51$ and 83. The odd nucleus just below $N=126$ has an unusually small staggering, so the step across the closure goes upwards. In Bi it is only @F{Roes,83,127}~keV, because the odd proton begins to act at the same place.",
r"$N=126$ 和 128 处的条纹来自壳隙。$N=127$ 处的增量在 Pb 中为 @F{Roes,82,127}~keV，在 Po 中为 @F{Roes,84,127}~keV，均为正，与 $N=51$ 和 83 相反。紧邻 $N=126$ 下方的奇核交错异常小，因此跨越闭壳时上升。Bi 中仅为 @F{Roes,83,127}~keV，因为奇质子在同一处开始起作用。"),
'S05':('fig:S05',r"In Zr the gap first rises towards the subshell at $N=56$, @F{K,40,56}~keV at $x=56.5$, then collapses, @F{K,40,58}~keV at 58.5, and recovers, @F{K,40,61}~keV at 61.5. Among the elements of even $Z$ this is the strongest onset of deformation in the chart. Two protons more, in Mo, the same sequence is much flatter, which shows how strongly the change of shape depends on the proton number.",
r"Zr 的壳隙先向 $N=56$ 子壳上升，$x=56.5$ 处为 @F{K,40,56}~keV，随后骤降，58.5 处为 @F{K,40,58}~keV，再回升，61.5 处为 @F{K,40,61}~keV。在偶 $Z$ 元素中，这是核素图上最强的形变开始。多两个质子的 Mo 中，同一序列平缓得多，说明形状变化强烈依赖质子数。"),
'S06':('fig:S06',r"Positive values left of $N=90$ and negative values right of it mean that the staggering grows up to the change of shape and shrinks afterwards. In Sm the values are @F{Abar,62,89} and @F{Abar,62,90}~keV at $x=89.5$ and 90.5. In Ba all values stay small, so there is no such maximum.",
r"$N=90$ 左侧为正、右侧为负，表示交错在形状变化之前增大，之后减小。Sm 在 $x=89.5$ 和 90.5 处为 @F{Abar,62,89} 和 @F{Abar,62,90}~keV。Ba 的数值始终较小，没有这样的极大值。"),
'S07':('fig:S07',r"Rows of even and odd $Z$ alternate in sign because each chain is compared with its two neighbors. Only the odd rows show the effect of the odd proton. It is largest where proton and neutron lie on the same side of the closed shells: in Sb above $N=82$, @F{CD,51,83}~keV, and in In below it, @F{CD,49,81}~keV. Across $N=82$ the value in In weakens to @F{CD,49,83}~keV.",
r"偶 $Z$ 与奇 $Z$ 各行符号交替，因为每条链均与两条邻链比较，只有奇 $Z$ 行显示奇质子的影响。质子与中子位于闭壳同一侧时影响最大：$N=82$ 上方的 Sb 为 @F{CD,51,83}~keV，下方的 In 为 @F{CD,49,81}~keV。跨越 $N=82$ 后，In 减弱至 @F{CD,49,83}~keV。"),
'S08':('fig:S08',r"The same rule holds at $^{208}$Pb. In Bi, one proton above the core, the value jumps from @F{CD,83,125} to @F{CD,83,127}~keV across $N=126$. In Tl, one proton below, it weakens from @F{CD,81,125} to @F{CD,81,127}~keV.",
r"$^{208}$Pb 处规律相同。核芯之上多一个质子的 Bi，跨越 $N=126$ 时由 @F{CD,83,125} 跃变至 @F{CD,83,127}~keV；少一个质子的 Tl 则由 @F{CD,81,125} 减弱至 @F{CD,81,127}~keV。"),
'S09':('fig:S09',r"The ridge follows $N=Z$. There protons and neutrons fill the same orbitals and interact most strongly. In Ge the value is @F{Vpn,32,32}~keV at $N=Z$ and @F{Vpn,32,34}~keV two neutrons further, a factor of two. This is the Wigner energy seen locally.",
r"脊沿 $N=Z$ 延伸，该处质子与中子填充相同的轨道，相互作用最强。Ge 在 $N=Z$ 处为 @F{Vpn,32,32}~keV，多两个中子处为 @F{Vpn,32,34}~keV，相差一倍。这就是 Wigner 能的局域表现。"),
'S10':('fig:S10',r"The large values next to the diagonal come from the cusp at $N=Z$ and not from pairing. The filter spans four neutron numbers and mixes nuclei on both sides of the cusp. The extreme case is $^{68}$As with @F{Roes,33,35}~keV. The main analysis therefore uses $N-Z\geq4$ where the cusp matters.",
r"对角线附近的大数值来自 $N=Z$ 处的尖点，而非对关联。该滤波器跨越四个中子数，混合了尖点两侧的核。极端情形为 $^{68}$As，达 @F{Roes,33,35}~keV。因此在尖点有影响的分析中，正文要求 $N-Z\geq4$。"),
'S11':('fig:S11',r"This figure shows what one new mass can do. With the extrapolated $^{80}$Zr mass of AME2020 the reduction in Y seemed to grow towards $N=Z$ and reached $-853\pm97$~keV in $^{80}$Y. With the measured mass the trend is reversed. The values are @F{CD,39,42}, @F{CD,39,41} and @F{CD,39,40}~keV at $N=42$, 41 and 40.",
r"本图说明一个新质量的作用。采用 AME2020 外推的 $^{80}$Zr 质量时，Y 中的减小量似乎向 $N=Z$ 增大，在 $^{80}$Y 处达到 $-853\pm97$~keV；采用实测质量后趋势反转，$N=42$、41 和 40 处分别为 @F{CD,39,42}、@F{CD,39,41} 和 @F{CD,39,40}~keV。"),
'S12':('fig:S12',r"After subtraction of a liquid drop, the slowly varying part disappears and the closure stands on a flat base. The gap appears at $N=81$, 82 and 83, because every pair of neutrons that straddles the closure feels it. The remaining height falls from Sn towards heavier elements: the gap is largest where the protons are closed as well.",
r"减去液滴之后，缓变部分消失，闭壳立于平坦的基底之上。壳隙出现在 $N=81$、82 和 83，因为凡跨越闭壳的中子对都会感受到它。剩余高度由 Sn 向较重元素降低，即质子也闭壳时壳隙最大。"),
'S13':('fig:S13',r"This is the proton counterpart. The stripes at $Z=82$ and 84 come from the proton gap. The interesting area is the block of positive values below $Z=82$ near the middle of the neutron shell, for example @F{Roes,79,106,p}~keV in Au at $N=106$. There spherical and deformed shapes lie close in energy, which may affect the proton staggering.",
r"这是质子对应的情形。$Z=82$ 和 84 处的条纹来自质子壳隙。值得注意的是 $Z=82$ 下方、中子壳层中部附近的一片正值，例如 $N=106$ 处的 Au 为 @F{Roes,79,106,p}~keV。该处球形与形变形状能量接近，可能影响质子交错。"),
'S14':('fig:S14',r"A deep negative value marks a sharp maximum of the staggering. In Sm it is @F{G,62,89}~keV at $N_0=89$, in Ba the value is positive, @F{G,56,89}~keV. The sharp maximum thus belongs to the elements in which the change of shape is sudden.",
r"很深的负值表示交错有尖锐的极大值。Sm 在 $N_0=89$ 处为 @F{G,62,89}~keV，Ba 则为正值 @F{G,56,89}~keV。尖锐的极大值因此只属于形状突变的元素。"),
'S15':('fig:paritysupp',r"The points in (a) are nearly level. The larger irregularity at odd $N$ therefore does not depend on how far from $N=Z$ the nuclei are chosen. Panel (b) shows why the paper quotes a contrast and not an energy of the odd neutron: that energy depends on an assumption about neighboring nuclei which the data do not fix.",
r"(a) 中各点几乎水平，说明奇 $N$ 处较大的不规则性与所选核距 $N=Z$ 的远近无关。(b) 说明本文为何给出对比量而非奇中子的能量：后者依赖于对相邻核相关性的假设，而数据不能确定这一假设。"),
'LD_cov':('ldfig',r"Points near 1 in (a) mean that ignoring correlations between masses changes the uncertainty of a typical filter value by only a few percent. The long bars are a warning that single nuclei can deviate strongly. Panels (b) and (c) show that a better liquid drop improves separation energies, shell gaps and $\Dthree$, which keep a smooth part, and hardly changes the increments, which do not.",
r"(a) 中接近 1 的点表示，忽略质量之间的相关仅使典型滤波值的不确定度改变百分之几；较长的横条则提醒个别核可能有很大偏差。(b)、(c) 表明，改进液滴公式可改善分离能、壳隙和 $\Dthree$ 等保留光滑部分的量，而几乎不影响不含光滑部分的增量。"),
'S17':('fig:S17',r"Each panel follows one neutron number through the elements. A closed shell gives high values everywhere, with a peak where the protons are closed too. At $N=20$ the gap collapses from @F{gap,16,20}~keV in S to @F{gap,12,20}~keV in Mg, so $N=20$ is no longer magic there. At $N=32$ and 34 only the elements around Ca show a gap. At $N=152$ the maximum lies at Fm, a gap of deformed nuclei.",
r"每个分图沿元素追踪一个中子数。闭壳处数值普遍较高，质子也闭壳时出现峰。$N=20$ 的壳隙由 S 的 @F{gap,16,20}~keV 骤降至 Mg 的 @F{gap,12,20}~keV，说明 $N=20$ 在该处不再是幻数。$N=32$ 和 34 处仅 Ca 附近的元素有壳隙。$N=152$ 处的极大值位于 Fm，为形变核的壳隙。"),
'S18':('fig:S18',r"Panels (a) and (b) contain the same nuclei. The two curves of (a) separate mainly because odd--odd and even--even nuclei are treated with different formulas. With one formula for both, in (b), they come together. Panels (c) and (d) show an exchange of roles across $N=82$ and 126: one element falls while its neighbor rises, because the added neutrons change from the same side as the protons to the other side, or the reverse.",
r"(a) 与 (b) 为相同的核。(a) 中两条曲线分开，主要是因为奇奇核与偶偶核采用了不同的公式；(b) 中采用同一公式，两者重合。(c)、(d) 显示跨越 $N=82$ 和 126 时的角色互换：一种元素下降而邻近元素上升，因为新加入的中子由与质子同侧变为异侧，或反之。"),
'S19':('fig:S19',r"In (a) and (b) look for the places where the curves stop falling. There each neutron pair gains extra energy because the nucleus becomes deformed. In (c) and (d) this appears as a dip below zero, deepest in Zr at $N=59$ and in Sm at $N=89$. In (e) and (f) the staggering has a maximum at the same place. This maximum reflects the change of shape and is no sign of stronger pairing.",
r"在 (a)、(b) 中寻找曲线停止下降之处：原子核发生形变，每对中子获得额外能量。这在 (c)、(d) 中表现为零线以下的谷，Zr 在 $N=59$、Sm 在 $N=89$ 处最深。(e)、(f) 中交错在同一位置有极大值，它反映形状变化，并不表示配对更强。"),
'S20':('fig:S20',r"The top row shows that the odd-$N$ staggering in the rare earths falls to about 0.5~MeV near $N=97$, lower than the models predict. Few levels are open next to the deformed gap at $N=98$, which is one possible reason. The middle row shows the region close to $^{100}$Sn. In the bottom row the dip at $^{183}$Hg accompanies the known alternation of its shape, while Pb shows no dip.",
r"上排表明，稀土核的奇 $N$ 交错在 $N=97$ 附近降至约 0.5~MeV，低于模型预言。$N=98$ 形变壳隙附近可用能级较少，这是可能的原因之一。中排给出 $^{100}$Sn 附近的核区。下排中 $^{183}$Hg 处的谷与已知的形状交替同时出现，而 Pb 没有谷。"),
'S21':('fig:S21',r"In Si and S the gap stays high up to $N=20$ and then drops, as it should at a closed shell. In Mg it is already small at $N=20$, and its minimum of @F{gap,12,19}~keV lies at $N=19$. In these nuclei a deformed state with neutrons lifted across the gap lies below the closed-shell state. This region is called the island of inversion~\cite{Sorlin2008,Otsuka2020}.",
r"Si 和 S 的壳隙直到 $N=20$ 均较高，随后下降，符合闭壳的特征。Mg 在 $N=20$ 处已很小，极小值 @F{gap,12,19}~keV 位于 $N=19$。在这些核中，中子跨越壳隙激发的形变态低于闭壳态，该区域称为反转岛~\cite{Sorlin2008,Otsuka2020}。"),
'S22':('fig:S22',r"The peak at $N=152$ in Fm, @F{gap,100,152}~keV against @F{gap,100,150}~keV at $N=150$, is about five times smaller than the gap in $^{132}$Sn. It is still important, because in such heavy nuclei the liquid drop alone provides little stability. The gap exists only for the deformed shape.",
r"Fm 在 $N=152$ 处的峰为 @F{gap,100,152}~keV，$N=150$ 处为 @F{gap,100,150}~keV，约为 $^{132}$Sn 壳隙的五分之一。它仍然重要，因为在如此重的核中，仅靠液滴几乎不能提供稳定性。该壳隙只存在于形变形状中。"),
'S23':('fig:S23',r"The map splits into four quarters around $^{208}$Pb. When protons and neutrons are both below or both above the closed shells the interaction is strong, @F{Vpn,82,126} and @F{Vpn,84,128}~keV. In the mixed quarters it is weak, @F{Vpn,82,128} and @F{Vpn,84,126}~keV. Orbitals in the same part of a shell resemble each other and overlap well.",
r"图在 $^{208}$Pb 周围分为四个象限。质子与中子同在闭壳以下或同在以上时相互作用较强，为 @F{Vpn,82,126} 和 @F{Vpn,84,128}~keV；在混合象限中较弱，为 @F{Vpn,82,128} 和 @F{Vpn,84,126}~keV。处于壳层相同部分的轨道彼此相似，重叠良好。"),
'S24':('fig:S24',r"Stripes at even $N$ stand above those at odd $N$, because even $N$ includes half of the level spacing. Along the odd positions the staggering in Sm falls from @F{D3,62,89}~keV at $N=89$ to @F{D3,62,97}~keV at $N=97$. In Er it falls less, to @F{D3,68,97}~keV. The weakest staggering thus lies in the neutron-rich lighter rare earths.",
r"偶 $N$ 条纹高于奇 $N$ 条纹，因为偶 $N$ 包含能级间距的一半。沿奇数位置，Sm 的交错由 $N=89$ 的 @F{D3,62,89}~keV 降至 $N=97$ 的 @F{D3,62,97}~keV；Er 下降较少，为 @F{D3,68,97}~keV。交错最弱的区域因此是较轻的丰中子稀土核。"),
'S25':('fig:S25',r"Each row tests one structure in four elements. In Zr, Sm and Gd the measured dip at the onset of deformation is deeper than in any model. Across $N=126$ all models have the right direction of the change in Pb and Po but underestimate its size. In Sn at $N=82$ FRDM-2012 even has the wrong direction.",
r"每行在四种元素中检验一种结构。Zr、Sm 和 Gd 中，实测的形变开始处的谷比任何模型都深。跨越 $N=126$ 时，所有模型在 Pb 和 Po 中给出的变化方向正确，但低估了其大小。在 $N=82$ 的 Sn 中，FRDM-2012 甚至方向相反。"),
'S26':('fig:S26',r"Read (a) by color along a row: a row of one color means that all models err in the same direction, which points to physics missing in all of them. Rows of mixed color show differences between the models. Panel (b) gives the size of the errors. Most lie above 100~keV, far more than the experimental uncertainties.",
r"(a) 沿行看颜色：整行同色表示所有模型偏向同一方向，提示它们共同缺少某种物理；颜色混杂的行反映模型之间的差别。(b) 给出误差大小，多数超过 100~keV，远大于实验不确定度。"),
'S27':('fig:S27',r"With the liquid drop removed, only shell effects remain. In (a) the red vertical stripes are the neutron closures and in (b) the red horizontal stripes the proton closures. The dark blue spots in (a) at $N=59$ and 89 mark the onset of deformation. The faint red areas between the closures are gaps of deformed nuclei.",
r"去除液滴后只剩壳效应。(a) 中的红色竖条为中子闭壳，(b) 中的红色横条为质子闭壳。(a) 中 $N=59$ 和 89 处的深蓝色斑点为形变开始。闭壳之间的淡红色区域为形变核的壳隙。"),
'S28':('fig:S28',r"The same information as a landscape. The closures at $N=50$, 82 and 126 stand like walls on an almost flat plain. In (b) the proton--neutron interaction falls slowly from light to heavy nuclei, because in a larger nucleus two given nucleons overlap less. The high edge at the left is the $N=Z$ line.",
r"以地形图表示同样的信息。$N=50$、82 和 126 的闭壳如墙一般立于近乎平坦的平原上。(b) 中质子--中子相互作用由轻核到重核缓慢减小，因为核越大，两个给定核子的重叠越小。左侧的高边缘为 $N=Z$ 线。"),
'S29':('fig:S29',r"In (a) the checkered pattern is the difference between even and odd positions, and the dark columns are the closures. The overall fading to the right shows that pairing weakens in heavier nuclei. In (b) the dark band at light nuclei follows $N=Z$, and the inset around $^{208}$Pb shows the four quarters of Fig.~\ref{fig:S23}.",
r"(a) 中的棋盘图样为偶数与奇数位置之差，深色列为闭壳；整体向右变淡，说明较重核的配对较弱。(b) 中轻核处的深色带沿 $N=Z$ 延伸，$^{208}$Pb 附近的插图显示图~\ref{fig:S23} 的四个象限。"),
'S30':('fig:S30',r"Panel (a) shows where the masses moved. Whole groups of neighbors share one color, as expected when their masses are linked by common measurements. Such common shifts cancel in the filters. Single dark cells do not cancel and change the local structure. Panel (b) shows where new precise measurements were made.",
r"(a) 显示质量在何处移动。成片的相邻核颜色相同，这在其质量通过共同测量相互关联时是预期的。这种共同移动在滤波量中相消；孤立的深色单元则不相消，会改变局域结构。(b) 显示何处进行了新的精密测量。"),
'S31':('fig:S31',r"A perfect model would be pale yellow everywhere. Vertical bands of red and blue next to the closures mean that a model places the gap correctly but gives it the wrong height or width. WS4 is palest overall and yet blue at the closures: it underestimates the gaps.",
r"完美的模型应处处呈浅黄色。闭壳旁的红蓝竖带表示模型给出的壳隙位置正确，但高度或宽度不符。WS4 总体颜色最浅，但在闭壳处为蓝色，即低估了壳隙。"),
'S32':('fig:S32',r"These are the cleanest pairing maps that masses allow, because only odd positions are used. In the insets both gaps fall with growing neutron excess. A neutron-rich nucleus thus pairs less than a nucleus of the same mass near $N=Z$. The lower curve belongs to nuclei with an odd number of the other nucleon, where the proton--neutron attraction reduces the zigzag.",
r"由于只采用奇数位置，这是质量所能给出的最纯净的对关联图。插图中两种能隙均随中子过剩增大而减小，即丰中子核的配对弱于相同质量数、接近 $N=Z$ 的核。较低的曲线对应另一种核子数为奇数的核，其质子--中子吸引使锯齿减小。"),
'S33':('fig:S33',r"A dark cell is a nucleus whose mass would decide between the models. The four predictions differ there by up to several MeV, while a measurement to 0.1~MeV would be enough to choose. Many dark cells lie near $N=Z$ and next to closed shells far from stability. The figure ranks the interest of a mass, not the difficulty of measuring it.",
r"深色格表示其质量可用于判别模型的核。四个预言在该处相差可达数 MeV，而测量精度达到 0.1~MeV 即足以区分。许多深色格位于 $N=Z$ 附近以及远离稳定线的闭壳附近。本图排列的是质量的重要性，而非测量的难度。"),
'S34':('fig:S34',r"Red blocks are regions where protons and neutrons occupy corresponding parts of their shells, blue blocks regions where they do not. Data and models agree on this large pattern. The sharp red spots in (a), at $^{132}$Sn, $^{208}$Pb and at the onset of deformation near $^{101}$Mo and $^{150}$Pr, are paler in (b).",
r"红色区域中质子与中子占据各自壳层的相应部分，蓝色区域则不然，数据与模型在这一大尺度图样上一致。(a) 中位于 $^{132}$Sn、$^{208}$Pb 以及 $^{101}$Mo 和 $^{150}$Pr 附近形变开始处的鲜明红点，在 (b) 中较淡。"),
'S35':('fig:S35',r"The upper row explains pairing and the shell gap with Sn, the lower row deformation with Zr and the odd proton with Sb. The sketches (c) and (f) are simplified. They show the idea behind the measured curves beside them and contain no data.",
r"上排以 Sn 说明对关联和壳隙，下排以 Zr 说明形变，以 Sb 说明奇质子的作用。(c)、(f) 为简化示意图，表示相邻实测曲线背后的概念，不含数据。"),
}
S35CAP=(r"The physical effects behind the filters. (a) One-neutron separation energy $S_n$ in Sn. Filled symbols mark even and open symbols odd $N$. (b) Three-point staggering $\Dthree_n$ in Sn, half the height of the zigzag in (a), drawn separately for even (filled) and odd (open) $N$. (c) Sketch of the single-particle levels near the last neutron pair in the middle of a shell (left) and next to a closure (right). Green arrows show levels into which a pair can scatter. (d) Two-neutron separation energy in Zr (circles) and Mo (squares). (e) $\Dthree_n$ at odd $N$ in Sn, Sb and Te. The arrow is the contrast $C_\Delta$ of Sb at $N=83$, measured from the mean of Sn and Te (short dashed line). (f) Sketch of the last protons (p) and neutrons (n) in an odd-$N$ nucleus with even $Z$ (left) and odd $Z$ (right). Dashed vertical lines mark the closed shell $N=82$, the dotted line the onset of deformation at $N=60$. Error bars give one diagonal standard uncertainty and are mostly smaller than the symbols. Masses from Ref.~\cite{AME2026b}.",
r"滤波器背后的物理效应。(a) Sn 的单中子分离能 $S_n$，实心为偶 $N$，空心为奇 $N$。(b) Sn 的三点奇偶交错 $\Dthree_n$，即 (a) 中锯齿高度的一半，偶 $N$（实心）和奇 $N$（空心）分别绘出。(c) 最后一对中子附近单粒子能级的示意图：壳层中部（左）和紧邻闭壳处（右），绿色箭头表示核子对可散射进入的能级。(d) Zr（圆）和 Mo（方块）的双中子分离能。(e) Sn、Sb 和 Te 在奇 $N$ 处的 $\Dthree_n$，箭头为 Sb 在 $N=83$ 处的对比量 $C_\Delta$，自 Sn 与 Te 的平均值（短虚线）量起。(f) 奇 $N$ 核中最后的质子 (p) 和中子 (n) 的示意图：偶 $Z$（左）和奇 $Z$（右）。竖直虚线为 $N=82$ 闭壳，点线为 $N=60$ 处形变开始。误差棒为一倍对角标准不确定度，多数小于符号。质量取自文献~\cite{AME2026b}。")
