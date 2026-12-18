from pathlib import Path
import re,shutil
for lang in ['EN','ZH']:
 def T(en,zh):return en if lang=='EN' else zh
 d=Path(lang);d.mkdir(exist_ok=True);old=Path('../UQ')/lang
 shutil.copytree(old/'figures',d/'figures',dirs_exist_ok=True)
 s=next(old.glob('OES*.tex')).read_text()
 def span(a,b,x):
    global s
    i=s.index(a);j=s.index(b,i);s=s[:i]+x+s[j:]
 s=s.replace(r'\date{',r'''\email{zhuang.z.ge@jyu.fi}
\affiliation{Department of Physics, University of Jyv\"askyl\"a, P.O.\ Box 35, FI-40014 Jyv\"askyl\"a, Finland}
\date{''')
 span(r'\begin{abstract}',r'\end{abstract}',r'\begin{abstract}'+'\n'+T(r'''The three-point odd--even staggering (OES) indicator contains contributions from pairing and shell structure. We ask how its change along a nuclear chain can be distinguished from a change in the two-nucleon shell gap. The residual $R_n$ measures the departure of the two-neutron separation energy from local linearity. Multiplication by $(-1)^N$ gives exactly the change in the three-point indicator from $N-2$ to $N$. We evaluate these filters on non-extrapolated AME2026 masses and compare four global mass models. Across 1525 adjacent pairs away from shell closures, the ratio of odd- to even-neutron standard deviations of the increments is 1.32 (95\% interval 1.08--1.61). In 1002 of 1006 odd-$Z$ cases the neutron OES is smaller than the mean of the two adjacent even-$Z$ chains. The suppression weakens beyond $^{208}$Pb. The evidence beyond $^{132}$Sn depends more strongly on mass correlations. Extending the liquid-drop model from five to nine terms reduces the mass rms error from $3.178\pm0.169$ to $2.446\pm0.134$ MeV. For 2136 neutron OES increments the difference in rms errors, LD9 minus LD5, is $-5.3$ keV (paired 95\% interval $[-34.7,24.4]$ keV). The gain in global accuracy therefore does not establish an overall improvement in local OES increments.''',r'''三点奇偶交错（OES）指标同时包含配对和壳结构的贡献。本文研究如何区分该指标沿核素链的变化与双核子壳隙的变化。双中子分离能残差 $R_n$ 衡量分离能偏离局域线性趋势的程度。乘以 $(-1)^N$ 后，所得结果严格等于三点指标从 $N-2$ 到 $N$ 的增量。我们采用 AME2026 非外推质量，并与四种全局质量模型比较。在远离闭壳的 1525 对相邻核中，奇中子与偶中子增量的标准差之比为 1.32（95\% 区间为 1.08--1.61）。在 1006 个奇 $Z$ 样本中，有 1002 个核的中子奇偶交错小于相邻两条偶 $Z$ 链的均值。越过 $^{208}$Pb 后，这种抑制减弱。在 $^{132}$Sn 之外，证据强度对质量相关性更为敏感。液滴模型从五项扩展至九项后，质量均方根误差从 $3.178\pm0.169$ 降至 $2.446\pm0.134$ MeV。对于 2136 个中子奇偶交错增量，九项与五项模型的均方根误差之差为 $-5.3$ keV（配对抽样的 95\% 区间为 $[-34.7,24.4]$ keV）。因此，全局质量精度提高尚不足以说明局域增量的预测整体改善。''')+'\n')
 i=s.index(r'\subsection',s.index(r'\label{sec:theory}'))
 intro=T(r'\subsection{Choosing a filter}'+ '\n'+ 'Several observables are exact combinations of established mass differences. We name each for the physical comparison it makes.',r'\subsection{如何选择质量滤波器}'+'\n'+'若干观测量由已有质量差分严格组合而成。以下名称根据各观测量所作的物理比较给出。')
 for line in Path('names.txt').read_text().splitlines():
    sym,e,z,body,cn=line.split('|')
    intro+='\n\n'+r'\paragraph{'+T(e,z)+' '+sym+T('.','。')+'}\n'+T(body,cn)
 s=s[:i]+intro+'\n\n'+s[i:]
 i=s.index(r'\subsection',s.index(r'\label{eq:identity}'))
 s=s[:i]+T(r'''\paragraph{Example at $^{133}$Sn.}
At $Z=50$, $\Dthree_n$ falls from $1059.738\pm2.228$ keV at $N=81$ to $616.259\pm2.666$ keV at $N=83$. Thus $\Roes_n(83)=-443.479\pm3.181$ keV, whereas $R_n(83)=+443.479\pm3.181$ keV. The shared $N=82$ mass cancels. Adding the two quoted variances would count it twice. Here the errors use diagonal propagation. The conservative bound on the increment uncertainty is 5.995 keV.

''',r'''\paragraph{以 $^{133}$Sn 为例。}
固定 $Z=50$，$\Dthree_n$ 从 $N=81$ 时的 $1059.738\pm2.228$ keV 降至 $N=83$ 时的 $616.259\pm2.666$ keV。因此 $\Roes_n(83)=-443.479\pm3.181$ keV，而 $R_n(83)=+443.479\pm3.181$ keV。两个三点指标中的 $N=82$ 质量严格相消，直接相加方差会将其重复计入。这里采用对角传播，增量标准不确定度的保守上界为 5.995 keV。

''')+s[i:]
 i=s.index(r'$C$ & ',s.index(r'\label{tab:kernels}'));j=s.index(r'\bottomrule',i)
 s=s[:i]+T(r'''$C_\Delta$ & three adjacent chains & 9 & 2.25 & transverse OES contrast\\
$C$ & three adjacent chains & 12 & 3.75 & change in transverse OES contrast\\
$T_n$ & $M\pm1,M\pm2,M\pm3$ & 6 & 3.00 & cross-shell OES difference\\
''',r'''$C_\Delta$ & 相邻三条链 & 9 & 2.25 & 跨链奇偶交错对比量\\
$C$ & 相邻三条链 & 12 & 3.75 & 跨链奇偶交错对比量的增量\\
$T_n$ & $M\pm1,M\pm2,M\pm3$ & 6 & 3.00 & 跨壳奇偶交错差\\
''')+s[j:]
 for l in Path('changes.txt').read_text().splitlines():
    a,b=l.split('=>')
    s=s.replace(a.replace('@@','\n'),b.replace('@@','\n'))
 if lang=='EN':
    span('A filter value is called clean','Ground-state spins',r'''A clean value requires a central $Z\geq8$ and no extrapolated input. Here measured denotes a non-extrapolated evaluated mass, which may be inferred through the mass network. Coverage comparisons use the ground-state files of NUBASE2020~\cite{Kondev2021} and NUBASE2016~\cite{Audi2017}. The liquid-drop calibration also reads AME2020 directly~\cite{Huang2021,Wang2021}.
''')
    span(r'\paragraph{Predictive test.}', 'On these sets',r'''\paragraph{Coverage across evaluations.} Among masses covered by all four models, 203 were absent or extrapolated in the 2016 reference file and 145 in the 2020 file. Both samples have non-extrapolated AME2026 values. This criterion does not determine the original measurement date or rule out overlap with model calibration. ''')
    span('The TITAN measurements','Next to $^{56}$Ni',r'''TITAN reported measurements of $^{137,138}$Sb~\cite{Simpson2026}. We use the evaluated AME2026 masses for these two nuclei without adding the published values as independent inputs. ''')
    span(r'\paragraph{A single mass.}',r'\begin{table*}',r'''\paragraph{A single mass.} For the eight one-dimensional filters in Table~\ref{tab:synthetic}, a 50~keV shift of one mass produces peak absolute responses of 37.5--100~keV. Equal independent mass uncertainties of about 14--20~keV give a nominal $2\sigma$ response. A physical shift and a measurement bias of the same magnitude have identical filter responses. Distinguishing them requires independent evidence.

''')
    span('The complete tables of responses','\\begin{table*}',r'''The \href{https://github.com/gezhuang0717/OES_202612/blob/main/Submission/evidence/filter_comparison.json}{numerical supplement} gives responses, kernel cosines and correlations.

''')
    span('The analysis code, which',r'\begin{thebibliography}',r'''The \href{https://github.com/gezhuang0717/OES_202612/tree/main/UQ}{numerical archive} contains filter values, separate experimental and fitted uncertainties, and paired comparisons. The \href{https://github.com/gezhuang0717/OES_202612/tree/main/LD2026}{calibration archive} contains the input tables and fitting code.

''')
 else:
    span('若某个滤波器值的权重核','基态自旋',r'''筛选条件为中心核 $Z\geq8$ 且所有输入质量均非外推值。本文的“测量质量”指非外推评价值，可由质量关系网络间接确定。跨评价比较采用 NUBASE2020~\cite{Kondev2021} 和 NUBASE2016~\cite{Audi2017} 的基态记录。液滴模型拟合另直接读取 AME2020~\cite{Huang2021,Wang2021}。
''')
    span(r'\paragraph{预测检验。}', '在这两个集合上',r'''\paragraph{不同评价的覆盖范围。} 在四种模型均有预测的 AME2026 非外推质量中，有 203 个在 2016 年参考文件中缺失或为外推值，按 2020 年参考文件筛选则得到 145 个。该条件无法确定最初的测量日期，也无法排除样本与模型拟合数据重叠。''')
    span('TITAN 对','在 $^{56}$Ni 附近',r'''TITAN 报道了 $^{137,138}$Sb 的质量测量~\cite{Simpson2026}。本文采用两核的 AME2026 评价质量，未将该实验值作为独立输入重复计入。''')
    span(r'\paragraph{单个质量。}',r'\begin{table*}',r'''\paragraph{单个质量。} 对表~\ref{tab:synthetic} 中八个一维滤波器，单个质量偏移 50~keV 时，绝对响应峰值为 37.5--100~keV。在各质量误差独立且相等时，约 14--20~keV 的质量标准不确定度对应名义上的 $2\sigma$ 响应。物理位移与同样大小的测量偏差给出相同响应，区分二者需要独立证据。

''')
    span('响应、权重核余弦、相关性',r'\begin{table*}',r'''\href{https://github.com/gezhuang0717/OES_202612/blob/main/Submission/evidence/filter_comparison.json}{补充数据}给出响应、权重向量夹角的余弦及相关系数。

''')
    span('分析代码（可重新生成',r'\begin{thebibliography}',r'''\href{https://github.com/gezhuang0717/OES_202612/tree/main/UQ}{数值数据}包括逐核滤波值、实验与拟合不确定度以及配对比较结果。\href{https://github.com/gezhuang0717/OES_202612/tree/main/LD2026}{拟合资料}包括输入表与拟合代码。

''')
 body,bib=s.split(r'\begin{thebibliography}')
 entries=dict(re.findall(r'\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\\end\{thebibliography\})',bib,re.S))
 entries['Weizsacker1935']=entries.pop('LDW35')
 entries['BSkG5']=entries.pop('BSkG5pub').strip()+r' \href{https://arxiv.org/abs/2601.05968}{arXiv:2601.05968}.'
 body=body.replace('LDW35','Weizsacker1935').replace('BSkG5pub','BSkG5')
 entries.update(dict(Efron=r'B. Efron, \href{https://doi.org/10.1214/aos/1176344552}{Ann. Stat. \textbf{7}, 1 (1979)}.',RG=r'G. Royer and C. Gautier, \href{https://arxiv.org/abs/nucl-th/0608064}{arXiv:nucl-th/0608064}, Eqs.~(5) and (7).',Ropke=r'G. R\"opke, \href{https://events.ift.uni.wroc.pl/event/68/sessions/27/attachments/110/170/Roepke_II.pdf}{Karpacz lectures, Part II} (2021), slide 5.',PTD=r'P. Teixeira-Dias, \href{https://www.pp.rhul.ac.uk/~ptd/TEACHING/PH2510/nuclear-2-d.pdf}{The semi-empirical mass formula}, PH2510, Royal Holloway, University of London, p.~1.'))
 for url,key in [('Roepke_II.pdf','Ropke'),('nuclear-2-d.pdf','PTD'),('abs/nucl-th/0608064','RG')]:
    body,n=re.subn(r'\\href\{[^}]*'+re.escape(url)+r'\}\{([^}]*)\}',lambda m:m[1]+r'~\cite{'+key+'}',body)
    assert n==1
 body=body.replace(r'\paragraph{Statistics.}',r'\paragraph{Statistics.} We use a bootstrap~\cite{Efron} with chains as sampling units.').replace(r'\paragraph{统计。}',r'\paragraph{统计。}我们采用以核素链为抽样单位的自助法~\cite{Efron}。')
 order=list(dict.fromkeys(k.strip() for group in re.findall(r'\\cite\{([^}]*)\}',body) for k in group.split(',')))
 assert set(order)==set(entries),(set(entries)-set(order),set(order)-set(entries))
 s=body+r'\begin{thebibliography}{99}'+'\n'+'\n'.join(r'\bibitem{'+k+'} '+entries[k].strip() for k in order)+r'''
\end{thebibliography}
\end{document}
'''
 (d/('OES_'+lang+'.tex')).write_text(s)
