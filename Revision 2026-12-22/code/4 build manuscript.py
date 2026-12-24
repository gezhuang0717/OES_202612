"""Build OES_EN.tex and OES_ZH.tex of the 22 December 2026 revision from the 20 December submission.
Run after scripts 1-3:  python "4 build manuscript.py"
Inputs: ../../downloads/submission/20261220_all_figures/OES_*.tex, ../text/*, ../results/*
Then compile: in ../manuscript/EN run pdflatex OES_EN three times, in ../manuscript/ZH run xelatex OES_ZH three times.
Every table marked @@...@@ in ../text is filled from the CSV files, so numbers are never typed twice."""
import json,re,runpy,shutil,sys,zipfile
from pathlib import Path
import numpy as np,pandas as pd
B=Path(__file__).resolve().parents[1];R=B.parent;SRC=R/'downloads/submission/20261220_all_figures';OUT=B/'manuscript';OUT.mkdir(exist_ok=True)
J=json.load(open(B/'results/numbers.json'));C=lambda n:pd.read_csv(B/'results'/n)
SUP=runpy.run_path(str(B/'text/supplement.py'));ED=runpy.run_path(str(B/'text/edits.py'));EDIT,NOTE=ED['EDIT'],ED['NOTE'];LIN=runpy.run_path(str(B/'text/lines.py'))
i0=lambda x:f'{x:.0f}'.replace('-','$-$') if round(x) else '0'
iv=lambda a,b:'---' if a!=a else f'$[{a:.0f},{b:.0f}]$'
def tabular(cols,head,rows):return '\\begin{tabular}{'+cols+'}\n\\toprule\n'+head+'\\\\\n\\midrule\n'+'\\\\\n'.join(rows)+'\\\\\n\\bottomrule\n\\end{tabular}'
def tables(zh):
    N=lambda r:f"${'N' if r.axis=='n' else 'Z'}={r.M}$";T={}
    m=C('matched closures.csv');rows=[]
    for (a,M),q in m.groupby(['axis','M'],sort=False):
        o=q[q.window=='original'].iloc[0];r=q[q.window=='mirrored'].iloc[0]
        rows.append(' & '.join([N(r)]+[x for t in (r,o) for x in (str(t.n),i0(t['mean']),iv(t.t95_lo,t.t95_hi),iv(t.sim_lo,t.sim_hi))]))
    T['MATCHED']=tabular('lrrrrrrrr',('壳闭合 & $n$ & 镜像 & 95\\% & 联合 & $n$ & 备选 & 95\\% & 联合' if zh else 'Closure & $n$ & Mirrored & 95\\% & simult. & $n$ & Alternative & 95\\% & simult.'),rows)
    v=C('valley levels.csv')
    T['LEVELS']=tabular('lrrrrrrrrr',('壳闭合 & $n$ & $-6,-5$ & $-2,-1$ & $+1,+2$ & $+5,+6$ & 下降 & 回升 & 总和 & 跨越' if zh else 'Closure & $n$ & $-6,-5$ & $-2,-1$ & $+1,+2$ & $+5,+6$ & Fall & Rise & Sum & Step'),[' & '.join([N(r),str(r.n)]+[i0(x) for x in (r.outer_below,r.inner_below,r.inner_above,r.outer_above,r.fall_below,r.rise_above,r.outer_minus_inner,r.step)]) for r in v.itertuples()])
    s=C('single windows.csv');rows=[]
    for (a,M),q in s.groupby(['axis','M'],sort=False):
        rows.append(' & '.join([N(q.iloc[0])]+[x for t in q.itertuples() for x in (str(t.n),i0(t.mean),iv(t.t95_lo,t.t95_hi),iv(t.sim_lo,t.sim_hi))]))
    h=(' & \\multicolumn{4}{c}{下方，$M-5\\ldots M-2$} & \\multicolumn{4}{c}{上方，$M+3\\ldots M+6$}\\\\\n壳闭合 & $n$ & 均值 & 95\\% & 联合 & $n$ & 均值 & 95\\% & 联合' if zh else ' & \\multicolumn{4}{c}{below, $M-5\\ldots M-2$} & \\multicolumn{4}{c}{above, $M+3\\ldots M+6$}\\\\\nClosure & $n$ & mean & 95\\% & simult. & $n$ & mean & 95\\% & simult.')
    T['WINDOWS']=tabular('lrrrrrrrr',h,rows)
    def par(k):
        f=lambda x,n:f'{x:.{n}f}'.replace('-','$-$')
        return tabular('lrrrrrrrrr',('质量表' if zh else 'Table')+' & $\\sigma_E$ & $\\sigma_O$ & $\\sigma_O/\\sigma_E$ [95\\%] & $\\mathrm{Cov}(E,O)$ & $\\rho_P(K,\\Ab)$ & $\\rho_P^{\\rm calc}$ & $\\rho_S(K,\\Ab)$ & $D_{\\rm OES}$ & $Q_{\\rm OES}$ [95\\%]\\\\\n & keV & keV & & $10^3$keV$^2$ & & & & $10^3$keV$^2$ & keV',
        [' & '.join([n,f(t['sE'],0),f(t['sO'],0),f"{t['ratio']:.2f} [{t['ratio_ci'][0]:.2f}, {t['ratio_ci'][1]:.2f}]",f(t['cov']/1e3,1),f(t['rhoP'],3),f(t['rhoP_calc'],3),f(t['rhoS'],2),f(t['D']/1e3,1),f"{f(t['Q'],0)} [{f(t['Q_ci'][0],0)}, {f(t['Q_ci'][1],0)}]"]) for n,t in J[k]['tables'].items()])
    T['PARITY']=par('cut');T['PARITYALL']=par('all')
    a=J['cut']['ar1']
    T['SENS']=tabular('lrrrrr','$\\rho_1$ & $-$0.3 & 0.0 & 0.3 & 0.5 & 0.7',['$s_q$ (keV) & '+' & '.join(f'{x[0]:.0f}' for x in a.values()),('扣除噪声' if zh else 'noise-corrected')+' & '+' & '.join(f'{x[1]:.0f}' for x in a.values())])
    y=C('80Y contributions.csv');E={38:'Sr',39:'Y',40:'Zr'};g=y.var2020.sum()
    T['Y80']=tabular('lrrrrr',('核素 & 权重 & AME2020 & AME2026 & 对变化的贡献 & 方差占比 (\\%)' if zh else 'Nuclide & Weight & AME2020 & AME2026 & Contribution & Variance (\\%)'),[f"$^{{{r.Z+r.N}}}${E[r.Z]} & ${r.weight:+.2f}$ & ${r.ME2020:.3f}\\pm{r.u2020:.3f}${'$^*$' if r.extrapolated2020 else ''} & ${r.ME2026:.3f}\\pm{r.u2026:.3f}$ & ${r.shift:+.1f}$ & {100*r.var2020/g:.1f}" for r in y.itertuples()]+[f"{'总和' if zh else 'Sum'} & & & & ${y['shift'].sum():+.1f}$ & 100"])
    q=[('$\\delta_{2n}$, $^{32}$Mg','S17,a,gap,12,20'),('$\\delta_{2n}$, $^{46}$Ar','S17,b,gap,18,28'),('$\\delta_{2n}$, $^{52}$Ca','S17,c,gap,20,32'),('$\\delta_{2n}$, $^{54}$Ca','S17,d,gap,20,34'),('$\\delta_{2n}$, $^{56}$Ti','S17,d,gap,22,34'),('$\\delta_{2n}$, $^{68}$Ni','S17,e,gap,28,40'),('$\\delta_{2n}$, $^{82}$Ge','S17,f,gap,32,50'),('$\\delta_{2n}$, $^{130}$Cd','S17,g,gap,48,82'),('$\\delta_{2n}$, $^{252}$Fm','S17,i,gap,100,152'),('$\\delta_{2n}$, $^{254}$No','S17,i,gap,102,152'),
     ('$\\delta V_{pn}^{\\rm oo}$, $^{66}$As','S18,a,oo,33,33'),('$\\delta V_{pn}^{\\rm oo}$, $^{74}$Rb','S18,a,oo,37,37'),('$\\delta V_{pn}^{\\rm oo}$, $^{78}$Y','S18,a,oo,39,39'),('$\\delta V_{pn}$, $^{72}$Kr','S18,a,Vpn,36,36'),('$\\Dthree_n$, $^{159}$Sm','S20,b,D3,62,97'),('$\\Dthree_n$, $^{101}$Sn','S20,f,D3,50,51'),('$\\Dthree_n$, $^{183}$Hg','S20,h,D3,80,103')]
    T['CASES']=tabular('lrrrrrr',('量与核素' if zh else 'Quantity')+' & AME2020 & AME2026 & WS4 & HFB-27 & FRDM-2012 & BSkG4',[' & '.join([n]+[number(k.split(',')+[t],True) for t in ('AME2020','AME2026','WS4','HFB-27','FRDM-2012','BSkG4')]) for n,k in q])
    return T
BIB=dict(EN='''\\bibitem{JYUchart} Z.~Ge, \\href{https://users.jyu.fi/~zgexy/CoN_PT/}{Chart of Nuclides and Periodic Table}, University of Jyv\\"askyl\\"a (accessed 22 December 2026).
\\bibitem{JYUatlas} Z.~Ge, \\href{https://users.jyu.fi/~zgexy/oes/atlas.html}{OES: AME2026, six interactive examples}, University of Jyv\\"askyl\\"a (accessed 22 December 2026).
''',ZH='''\\bibitem{JYUchart} 葛壮，\\href{https://users.jyu.fi/~zgexy/CoN_PT/}{核素图与元素周期表}，于韦斯屈莱大学（访问日期：2026 年 12 月 22 日）。
\\bibitem{JYUatlas} 葛壮，\\href{https://users.jyu.fi/~zgexy/oes/atlas.html?lang=zh}{奇偶交错：AME2026，六个交互实例}，于韦斯屈莱大学（访问日期：2026 年 12 月 22 日）。
''')
CASEBIB='''\\bibitem{Hartley2018} D.~J. Hartley \\emph{et al.}, \\href{https://doi.org/10.1103/PhysRevLett.120.182502}{Phys.\\ Rev.\\ Lett.~\\textbf{120}, 182502} (2018).
\\bibitem{Patel2014} Z.~Patel \\emph{et al.}, \\href{https://doi.org/10.1103/PhysRevLett.113.262502}{Phys.\\ Rev.\\ Lett.~\\textbf{113}, 262502} (2014).
\\bibitem{Meisel2015} Z.~Meisel \\emph{et al.}, \\href{https://doi.org/10.1103/PhysRevLett.114.022501}{Phys.\\ Rev.\\ Lett.~\\textbf{114}, 022501} (2015).
\\bibitem{Michimasa2018} S.~Michimasa \\emph{et al.}, \\href{https://doi.org/10.1103/PhysRevLett.121.022506}{Phys.\\ Rev.\\ Lett.~\\textbf{121}, 022506} (2018).
\\bibitem{Mougeot2018} M.~Mougeot \\emph{et al.}, \\href{https://doi.org/10.1103/PhysRevLett.120.232501}{Phys.\\ Rev.\\ Lett.~\\textbf{120}, 232501} (2018).
\\bibitem{Welker2017} A.~Welker \\emph{et al.}, \\href{https://doi.org/10.1103/PhysRevLett.119.192502}{Phys.\\ Rev.\\ Lett.~\\textbf{119}, 192502} (2017).
\\bibitem{WangM2023} M.~Wang \\emph{et al.}, \\href{https://doi.org/10.1103/PhysRevLett.130.192501}{Phys.\\ Rev.\\ Lett.~\\textbf{130}, 192501} (2023).
\\bibitem{Chen2009} L.~Chen \\emph{et al.}, \\href{https://doi.org/10.1103/PhysRevLett.102.122503}{Phys.\\ Rev.\\ Lett.~\\textbf{102}, 122503} (2009).
\\bibitem{Chaudhuri2013} A.~Chaudhuri \\emph{et al.}, \\href{https://doi.org/10.1103/PhysRevC.88.054317}{Phys.\\ Rev.\\ C~\\textbf{88}, 054317} (2013).
\\bibitem{Guenaut2007} C.~Gu\\'enaut \\emph{et al.}, \\href{https://doi.org/10.1103/PhysRevC.75.044303}{Phys.\\ Rev.\\ C~\\textbf{75}, 044303} (2007).
\\bibitem{Mougeot2021} M.~Mougeot \\emph{et al.}, \\href{https://doi.org/10.1038/s41567-021-01326-9}{Nat.\\ Phys.~\\textbf{17}, 1099} (2021).
'''
BIB={k:v+CASEBIB for k,v in BIB.items()}
# Values of the appendix text: @{S17,panel,filter,Z,N[,table]} or @{S21,Z,N}, read from the CSV files behind the figures.
DP={k:pd.read_csv(B/'data for published cases'/f'{k}.csv') for k in ('S17','S18','S19','S20','S25','S26')};D3={p.stem:pd.read_csv(p) for p in (B/'data for 3D figures').glob('*.csv') if p.stem!='summary'}
def number(m,plain=False):
    a=m if isinstance(m,list) else m[1].split(',')
    if a[0] in DP:
        d=DP[a[0]];t=a[5] if len(a)>5 else 'AME2026';r=d[(d.panel==a[1])&(d['filter']==a[2])&(d.Z==int(a[3]))&(d.N==int(a[4]))&(d.table==t)]
        if plain and not len(r):return '---'
        assert len(r)==1,a;v,u=r.value_keV.iloc[0],r.sigma_diag_keV.iloc[0]
        if t not in ('AME2026','AME2020'):return f'${v:.0f}$'
    else:
        d=D3[a[0]];r=d[(d.Z==int(a[1]))&(d.N==int(a[2]))];assert len(r)==1,a;v,u=r.plotted_keV.iloc[0],r.sigma_diag_keV.iloc[0]
    return f'${v:.1f}\\pm{u:.1f}$'
WC=json.loads((B/'results/whole chart numbers.json').read_text(encoding='utf8'))
def whole(m):
    """@W{S29/vpb/0}: number of the whole-chart figures S27-S34, written by script 16. A pair is value and uncertainty; /abs drops the sign."""
    if '/find/' in m[1]:                               # S33/find/<quantity>/<nuclide>: spread of the models that this mass would decide
        *_,q,a=m[1].split('/');d=pd.read_csv(B/'data for the whole chart/S33.csv');A=int(re.match(r'\d+',a)[0]);Z=P3['EL'].index(a[len(str(A)):]);r=d[(d.quantity==q)&(d.Z==Z)&(d.N==A-Z)];return f'${r.plotted_keV.max():.0f}$'
    v=WC
    for k in m[1].split('/'):v=abs(v) if k=='abs' else v[int(k)] if isinstance(v,list) else v[k]
    return f'${v[0]}\\pm{v[1]}$' if isinstance(v,list) else f'${v}$'
put=lambda s:re.sub(r'@\{([^}]+)\}',number,s)
P3=runpy.run_path(str(B/'code/2 plot 3D examples.py'))
PH=runpy.run_path(str(B/'text/physics.py'))                                  # plain physics explanations, see that file
_F=pd.read_csv(B.parent/'UQ/data/filters.csv');FV={(a,b,int(z),int(n)):(v,u) for a,b,z,n,v,u in zip(_F['filter'],_F.axis,_F.Z,_F.N,_F.measured,_F['diag'])}
def removed(Z,N):
    a,b=FV.get(('D3','n',Z-1,N)),FV.get(('D3','n',Z+1,N));return None if a is None or b is None else -100*FV['CD','n',Z,N][0]/((a[0]+b[0])/2)
_R=[removed(Z,N) for (f,x,Z,N) in FV if f=='CD' and x=='n' and Z%2==1 and N%2==1 and N-Z>=4 and Z>=20];MEDIAN=float(np.median([x for x in _R if x is not None]))
def plain_values(s):
    def g(m):
        a=m[2].split(',');v,u=FV[a[0],a[3] if len(a)>3 else 'n',int(a[1]),int(a[2])]
        return f'${v:+.0f}$'.replace('+','') if m[1]=='N' else ('' if m[1]=='V' else '$')+f'{v:.1f}\\pm{max(u,.1):.1f}'+('' if m[1]=='V' else '$')
    s=re.sub(r'@([FNV])\{([A-Za-z0-9]+,\d+,\d+(?:,p)?)\}',g,s);s=re.sub(r'@P\{(\d+),(\d+)\}',lambda m:f'{removed(int(m[1]),int(m[2])):.0f}',s);return s.replace('@M\\%',f'{MEDIAN:.0f}\\%')
def guide(L):
    """Last appendix: figure S35, table of the filters and one explanation per figure."""
    z=L=='ZH';G=PH['GUIDE'];ref=lambda k:('图' if z else 'Fig.')+f'~\\ref{{{G[k][0]}}}';row=lambda k:f'\\noindent\\textbf{{{ref(k)}{"。" if z else "."}}} {G[k][1+z]}\\par\\smallskip\n'
    main=[k for k in G if not re.fullmatch(r'S\d\d|LD_cov',k)];sup=[k for k in G if k not in main and k!='S35']
    o=('\\clearpage\n\\section{滤波器与图的阅读指南}\\label{app:guide}\n本附录面向初次接触质量滤波器的读者，不含新结果，用通俗的语言说明各量的含义以及在每幅图中应注意什么。图~\\ref{fig:S35} 给出其背后的四种效应，表~\\ref{tab:guide} 列出每个滤波器所回答的问题。结论的数值与限定条件以正文为准。\n\n' if z else
     '\\clearpage\n\\section{Reading guide to the filters and figures}\\label{app:guide}\nThis appendix is written for readers who are new to mass filters. It contains no new results. It says in plain terms what each quantity means and what to look for in each figure. Figure~\\ref{fig:S35} shows the effects behind the filters, and Table~\\ref{tab:guide} lists the question that each filter answers. For the exact numbers and their limits the main text applies.\n\n')
    o+=f'\\begin{{figure}}[h!]\n\\centering\n\\includegraphics[width=.93\\textwidth]{{S35}}\n\\caption{{{PH["S35CAP"][z]}}}\n\\label{{fig:S35}}\n\\end{{figure}}\n'
    H=('滤波器','所回答的问题','正值','负值','实例（keV）') if z else ('Filter','Question','Positive','Negative','Example (keV)')
    o+='\\begin{table}[h!]\n\\centering\\footnotesize\\setlength{\\tabcolsep}{4pt}\n\\caption{'+('各滤波器所回答的问题、符号的含义以及 AME2026~\\cite{AME2026b} 中的实例（取整）。“锯齿”指 $S_n$ 的奇偶交错。带不确定度的数值见正文和图中。' if z else 'What each filter asks, what its sign means, and an example from AME2026~\\cite{AME2026b}, rounded to 1~keV. ``Zigzag\'\' stands for the odd--even staggering of $S_n$. Values with uncertainties are given in the text and figures.')+'}\n\\label{tab:guide}\n'
    w=(.105,.235,.17,.17,.24);o+='\\begin{tabular}{'+''.join(f'>{{\\raggedright\\arraybackslash}}p{{{x}\\textwidth}}' for x in w)+'}\n\\toprule\n'+' & '.join(H)+'\\\\\n\\midrule\n'
    o+='\\\\[2pt]\n'.join(' & '.join((r[0].replace('odd','奇').replace('even','偶') if z else r[0],*(r[5:9] if z else r[1:5]))) for r in PH['TABLE'])+'\\\\\n\\bottomrule\n\\end{tabular}\n\\end{table}\n\n'
    o+=('\\subsection{正文各图}\n' if z else '\\subsection{Figures of the main text}\n')+''.join(map(row,main))+('\\subsection{附录各图}\n' if z else '\\subsection{Figures of the appendices}\n')+''.join(map(row,sup));return plain_values(o)
def rms(f):
    """rms deviation of the four models from AME2026 over the two outlined chains"""
    c=P3['CASES'][f];d=D3[f];d=d[d.y.isin(c['pick'])]
    return [np.sqrt(np.nanmean([(P3['value'](P3['MOD'][k],c['f'],r.Z,r.N)[0]-r.AME2026_keV)**2 for r in d.itertuples()])) for k in P3['MODEL']]
def between(t,a,b):
    i=t.index(a);return i,t.index(b,i)
def sub(t,*pairs,n=None):
    for a,b in pairs:
        k=t.count(a);assert k>=1 and (n is None or k==n),(k,a[:90]);t=t.replace(a,b)
    return t
def cut(t,a,b,new=''):
    i,j=between(t,a,b);return t[:i]+new+t[j:],t[i:j]
sys.path.insert(0,str(B/'code'))
from restyle import paren
FITS=('3.178','2.446','4.620','2.918','318.7','313.4','50')                 # fits, bootstrap errors and an isomer energy keep +-
LDMEAS=('1102.84318','-513.29','+4.52','-988.7')                            # measured values quoted in the liquid-drop appendix
def parentheses(t):
    """Second version of the paper: AME values as 1093.2(41) instead of 1093.2 +- 4.1. Fit results keep +-."""
    i=t.rindex('\\label{ldsec}');j=t.index('\\label{app:cases}');n=[0]
    def f(m,ld):
        if (m[1] not in LDMEAS) if ld else m[1].lstrip('+-') in FITS:return m[0]
        n[0]+=1;return paren(m[1],m[2])
    X=lambda s,ld:re.sub(r'([+-]?\d+\.?\d*)\\pm\s*(\d+\.?\d*)',lambda m:f(m,ld),s)
    t=X(t[:i],False)+X(t[i:j],True)+X(t[j:],False);return t.replace('{S26}\n','{S26_parentheses}\n').replace('Uncertainties are diagonal.','Uncertainties are diagonal and given in parentheses, in the last quoted digits.').replace('不确定度取对角近似。','不确定度取对角近似，以括号给出末位数字的不确定度。'),n[0]
def build(L):
    zh=L=='ZH';t=(SRC/f'OES_{L}.tex').read_text(encoding='utf8').replace('\r\n','\n');X=lambda f:(B/'text'/f'{f}_{L}.tex').read_text(encoding='utf8')
    T=tables(zh);fill=lambda s:re.sub(r'@@(\w+)@@',lambda m:T[m[1]],s)
    # ---- front matter ----
    t,_=cut(t,'\\begin{abstract}','\\maketitle',X('abstract'))
    t=sub(t,('\\date{2026 年 12 月 19 日}','\\date{2026 年 12 月 22 日}')) if zh else sub(t,('\\date{19 December 2026}','\\date{22 December 2026}'),('\\author{Zhuang Ge}','\\author{Zhuang~Ge}'))
    # ---- cross-shell figure moves to the closure section; liquid-drop section moves behind the references ----
    i=t.rindex('\\begin{figure}[tb]',0,t.index('\\label{newendpoint}'));j=t.index('\\end{figure}',i)+len('\\end{figure}');T['ENDPOINT']=t[i:j];t=t[:i]+t[j:]
    head='\\section{平滑结合能与局部核结构}\\label{ldsec}' if zh else '\\section{Smooth binding and local structure}\\label{ldsec}'
    t,ld=cut(t,head,'\\section{讨论}' if zh else '\\section{Discussion}',X('smooth'))
    # ---- closures ----
    a='\\section{跨越壳闭合的奇偶交错}' if zh else '\\section{Odd--even staggering across shell closures}'
    b='\\section{奇偶交错的奇偶性相关涨落}' if zh else '\\section{Parity-dependent fluctuations of the odd--even staggering}'
    i,j=between(t,a,b);old=t[i:j];k=old.rindex('\\begin{table*}');assert 'tab:closrobust' in old[k:]
    t=t[:i]+fill(X('closures'))+old[k:]+t[j:]
    # ---- parity ----
    a='对于远离壳闭合的 1525{} 个相邻对' if zh else 'For the 1525{} pairs away from shell closures'
    t,_=cut(t,a,'\\paragraph{带符号的方差对比。}' if zh else '\\paragraph{A signed variance contrast.}',X('parity1'))
    if zh:t=sub(t,('$Q_{\\rm OES}=84$~keV [45, 113]。自洽质量表给出更大的对比：$D_{\\rm OES}$ 为数据的\n2.9{} 倍（HFB-27）和 2.3{} 倍（BSkG4）。WS4 给出负的对比，$Q_{\\rm OES}=-82$~keV，','$Q_{\\rm OES}=77$~keV [58, 94]。自洽质量表给出更大的对比：$D_{\\rm OES}$ 为数据的\n2.8{} 倍（HFB-27）和 2.0{} 倍（BSkG4）。WS4 给出负的对比，$Q_{\\rm OES}=-71$~keV [$-$84, $-$57]，'))
    else:t=sub(t,('$Q_{\\rm OES}=84$~keV [45, 113]','$Q_{\\rm OES}=77$~keV [58, 94]'),('2.9{} (HFB-27) and 2.3{} (BSkG4) times','2.8{} (HFB-27) and 2.0{} (BSkG4) times'),('$Q_{\\rm OES}=-82$~keV,','$Q_{\\rm OES}=-71$~keV [$-$84, $-$57],'))
    t,_=cut(t,'\\paragraph{该尺度取决于相邻奇核之间的相关。}' if zh else '\\paragraph{The scale depends on the correlation of neighbouring odd nuclei.}','\\section{奇质子抑制' if zh else '\\section{Odd-proton suppression',fill(X('parity2')))
    # ---- 80Y and 68As ----
    t=sub(t,*EDIT[L])
    # ---- float placement: tall figures may share a page with little text, so that figures stay near their sections ----
    t=sub(t,('\\begin{document}','\\setcounter{topnumber}{4}\\setcounter{dbltopnumber}{4}\\setcounter{totalnumber}{6}\n\\renewcommand{\\topfraction}{.95}\\renewcommand{\\dbltopfraction}{.95}\\renewcommand{\\bottomfraction}{.6}\\renewcommand{\\textfraction}{.04}\\renewcommand{\\floatpagefraction}{.8}\\renewcommand{\\dblfloatpagefraction}{.8}\n\\begin{document}'),n=1)
    i=t.index('{endpoint}');i=t.rindex('\\begin{figure}[tb]',0,i);j=t.index('\\end{figure}',i);t=t[:i]+'\\begin{figure*}[!t]'+t[i+18:j].replace('width=\\columnwidth','width=.55\\textwidth')+'\\end{figure*}'+t[j+12:]   # Fig. 7
    # ---- captions of the restyled figures ----
    t=sub(t,*ED['CAPTION'][L],n=1);t=sub(t,('\\ref{fig:K90}(b)','\\ref{fig:K90}(c)')) if not zh else sub(t,('\\ref{fig:K90}（b）','\\ref{fig:K90}（c）'))
    i=t.index('\\label{fig:K90}');i=t.rindex('\\caption{',0,i);t=t[:i]+'\\caption{'+ED['K90'][L].format(*(f'{x:.0f}' for x in rms('K90')))+'}\n'+t[t.index('\\label{fig:K90}'):]
    i=t.rindex('\\begin{figure*}',0,t.index('\\label{fig:K90}'));t=t[:i]+re.sub(r'\\begin\{figure\*\}\[[^\]]*\]',lambda m:'\\begin{figure*}[p]',t[i:],count=1)   # Fig. 12 fills a page
    # ---- notation: covariance matrix, background, slope, gain, pairing exponent ----
    for s,r in (('\\boldsymbol w^{\\mathsf T} C\\boldsymbol w','\\boldsymbol w^{\\mathsf T}\\boldsymbol\\Sigma\\boldsymbol w'),('w_i^2 C_{ii}','w_i^2\\Sigma_{ii}'),('w_i w_j C_{ij}','w_i w_j\\Sigma_{ij}'),('$C_{ii}$','$\\Sigma_{ii}$'),('\\boldsymbol\\Sigma_m=C$','\\boldsymbol\\Sigma_m=\\boldsymbol\\Sigma$')):t=sub(t,(s,r))
    t=re.sub(r'(?<![\\a-zA-Z])g_(N|\{N)',r'b_\1',t)
    t=sub(t,('S_{2n}(N)=g(N)+(-1)^N A(N)','S_{2n}(N)=b(N)+(-1)^N A(N)'),('S_{2n}=g+(-1)^NA','S_{2n}=b+(-1)^NA'),('\\Delta(N)=\\Delta_0+g(N-N_0)','\\Delta(N)=\\Delta_0+\\beta(N-N_0)'),('$2g=120$','$2\\beta=120$'),('return $2g$','return $2\\beta$') if not zh else ('$2g$','$2\\beta$'),(' g=\\sqrt{\\sum_i w_i^2}',' \\Gamma=\\sqrt{\\sum_i w_i^2}'),('\\frac{P(a)}{2g}','\\frac{P(a)}{2\\Gamma}'),('$g\\sigma$','$\\Gamma\\sigma$'))
    t=sub(t,*NOTE[L])
    ld=re.sub(r'A\^\{-p\}',r'A^{-\\kappa}',ld).replace('100^{-p}','100^{-\\kappa}').replace('$p$','$\\kappa$').replace('$p=1/2$','$\\kappa=1/2$').replace('0\\leq p\\leq1','0\\leq\\kappa\\leq1').replace('$p=0.47024$','$\\kappa=0.47024$').replace('h^{T}C_a h','h^{T}\\Sigma_a h').replace('$C_a$','$\\Sigma_a$')
    # In the filter table of the liquid-drop appendix p labels the proton axis, not the exponent.
    for u,w in ((r'\$\\kappa\$( varies proton)',r'$p$\1'),(r'\$\\kappa\$( ?表示沿质子| ?改变质子)',r'$p$\1')):ld=re.sub(u,w,ld)
    # ---- acknowledgments, data, references, supplement ----
    t=t.replace('\\appendix\n',X('acknowledgments')+'\n\\appendix\n',1)
    i,j=between(t,'\\section*{数据可用性}' if zh else '\\section*{Data availability}','\\begin{thebibliography}');t=t[:i]+X('data')+'\n'+t[j:]
    i=t.index('\\bibitem{JYUchart}');j=t.index('\\end{thebibliography}');t=t[:i]+BIB[L]+t[j:]
    def captions(S):
      figs=[]
      for k,(f,(et,er,zt,zr)) in enumerate(S.items()):
        er,zr=put(er),put(zr)
        w,b,fr,g=rms(f);x=SUP['MODEL'].get(f,('',''))
        er+=f' The rms deviations of WS4~\\cite{{WS4}}, HFB-27~\\cite{{HFB27}}, FRDM-2012~\\cite{{FRDM2012}} and BSkG4~\\cite{{BSkG4}} in the two chains are {w:.0f}, {b:.0f}, {fr:.0f} and {g:.0f}~keV.'+x[0]
        zr+=f'两条链中 WS4~\\cite{{WS4}}、HFB-27~\\cite{{HFB27}}、FRDM-2012~\\cite{{FRDM2012}} 和 BSkG4~\\cite{{BSkG4}} 的均方根偏差为 {w:.0f}、{b:.0f}、{fr:.0f} 和 {g:.0f}~keV。'+x[1].strip()
        c=(zt+'。'+SUP['COMMON'][1]) if zh else (et+'. '+SUP['COMMON'][0])
        c+=LIN['COMMON3D'][zh]+(LIN['DIAG'][zh] if f in('S09','S10','S11') else '')
        q=pd.read_csv(B/'data for 3D figures'/(f+'.csv'));pr=P3['CASES'][f]['f']=='RoesP';half=P3['CASES'][f]['f'] in('K','Abar')     # guide lines: text/numbers from guides.py
        m=P3['guides'].marks('Z' if pr else 'N',q.x.min()-.5,q.x.max()+.5,(q.y.min(),q.y.max()))
        tail=('' if not m else '，在 (c) 和 (d) 中位于两列之间' if zh and half else '，在 (c) 和 (d) 中框出该列，且仅画在相应元素处' if zh else '. In (c) and (d) they run between two columns' if half else '. In (c) and (d) they enclose the column, only for the elements concerned')
        c+=P3['guides'].describe(m,'Z' if pr else 'N',bool(zh),tail)
        if f in SUP['ASINH']:c+=(f"颜色按 $\\operatorname{{arsinh}}(x/{SUP['ASINH'][f]}\\,\\mathrm{{keV}})$ 标度。" if zh else f"Colors scale as $\\operatorname{{arsinh}}(x/{SUP['ASINH'][f]}\\,\\mathrm{{keV}})$, heights are linear. ")
        c+=(zr+'质量取自文献~\\cite{AME2026b,Wang2021}，可在文献~\\cite{JYUchart} 中交互绘制。') if zh else er+' Masses from Refs.~\\cite{AME2026b,Wang2021}. Interactive version in Ref.~\\cite{JYUchart}.'
        figs.append(f'\\begin{{figure*}}[p]\n\\centering\n\\includegraphics[width=.89\\textwidth]{{{f}}}\n\\caption{{{c}}}\n\\label{{fig:{f}}}\n\\end{{figure*}}\n')
      return ''.join(figs)
    sg=lambda m:(lambda v:f'${v[0]:.0f}\\pm{max(v[1],1):.0f}$')(P3['value'](P3['M26'],'gap',int(m[1]),int(m[2])))      # @G{Z,N}: two-neutron shell gap from the mass table
    s=re.sub(r'@G\{(\d+),(\d+)\}',sg,fill(X('supplement')))+put(fill(X('cases')));s=s.replace('%%CASEFIGURES%%',captions(SUP['CASE3D'])).replace('%%FIGURES%%',captions(SUP['S'])).replace('%%LIQUIDDROP%%',ld.replace(head,'\\section{'+('光滑结合能参考与协方差' if zh else 'Smooth binding references and covariance')+'}\\label{ldsec}'))
    s+=guide(L);s=re.sub(r'@V\{([^}]+)\}',lambda m:whole(m)[1:-1],s);s=re.sub(r'@W\{([^}]+)\}',whole,s)       # @V: the same without $
    t=t.replace('\\end{thebibliography}','\\end{thebibliography}\n\n'+s)
    # ---- order the bibliography by first citation ----
    i,j=between(t,'\\begin{thebibliography}{99}','\\end{thebibliography}');h='\\begin{thebibliography}{99}\n';items=re.split(r'(?=\\bibitem\{)',t[i+len(h):j].strip()+'\n');D={re.match(r'\\bibitem\{([^}]+)\}',x)[1]:x for x in items if x.strip()}
    seq=[];rest=t[:i]+t[j:]
    for m in re.finditer(r'\\cite\{([^}]+)\}',re.sub(r'(?m)(?<!\\)%.*$','',rest)):
        for k in m[1].split(','):
            if k.strip() not in seq:seq.append(k.strip())
    assert not set(seq)-set(D),set(seq)-set(D);un=[k for k in D if k not in seq];print(L,'references',len(seq),'uncited removed',un)
    t=t[:i]+h+''.join(D[k].rstrip('\n')+'\n' for k in seq)+t[j:]
    assert '@@' not in t and '%%' not in t
    lab=re.findall(r'\\label\{([^}]+)\}',t);ref=set(re.findall(r'\\(?:eq)?ref\{([^}]+)\}',t));assert len(lab)==len(set(lab)),[x for x in lab if lab.count(x)>1];assert not ref-set(lab),ref-set(lab)
    # ---- explain every line, band and marker (text/lines.py) ----
    t=sub(t,('\\usepackage{booktabs}\n','\\usepackage{booktabs}\n\\usepackage{array}\n'),n=1)
    t=sub(t,*LIN['SWAP'][L],n=1)
    t=re.sub(r'\\includegraphics\[[^\]]*\]\{figC_chains\}',lambda m:'\\includegraphics[width=.93\\textwidth]{figC_chains}',t)      # leaves room for the longer caption
    for f,x in LIN['ADD'].items():
        i=t.index('{'+f+'}');i=t.index('\\caption{',i)+8;d=0
        for j in range(i,len(t)):
            d+=(t[j]=='{')-(t[j]=='}')
            if d==0:break
        t=t[:j].rstrip()+('' if zh else ' ')+x[zh]+t[j:]
    i=t.index('\\label{fig:K90}');i=t.rindex('$x=90$',0,i);i=max(t.rfind('Dotted lines at',0,i),t.rfind('。',0,i)+1);assert i>9000;t=t[:i]+LIN['COMMON3D'][zh]+t[i:]
    # ---- plain physics explanations in the main text (text/physics.py) ----
    for where,a,b,en,ch in PH['INSERT']:
        a,x=(b,ch) if zh else (a,en);k=t.count(a);assert k==1,(k,a);i=t.index(a)
        if where=='after':i+=len(a)
        if where=='end':i=len(t[:i].rstrip())
        t=t[:i]+plain_values(x)+t[i:]
    t=sub(t,*[(a,plain_values(b)) for a,b in PH['FIX'][L]],n=1);assert not re.search(r'@[FNVPM]\{',t)
    if L=='EN':                                     # one spelling (American) throughout; the reference list is not touched
        i,j=t.index('\\begin{thebibliography}'),t.index('\\end{thebibliography}')
        def us(x):
            for a,b in (('eighbour','eighbor'),('olour','olor'),('ehaviour','ehavior'),('avour','avor'),('entred','entered'),('entres','enters'),('entre','enter'),('odelled','odeled'),('nalysed','nalyzed'),('ormalis','ormaliz'),('arametris','arametriz')):x=re.sub(r'(?<=\w)'+a if a[0]!='e' or a in('eighbour','ehaviour','entred','entres','entre') else a,b,x)
            return x
        t=us(t[:i])+t[i:j]+us(t[j:]).replace('``Color','``Colour')     # the button on the website is called Colour by
    (OUT/L).mkdir(exist_ok=True);(OUT/L/f'OES_{L}.tex').write_text(t,encoding='utf8')
    q,n=parentheses(t);(OUT/L/f'OES_{L}_parentheses.tex').write_text(q,encoding='utf8');print(L,n,'values in the parentheses version')
    with zipfile.ZipFile(SRC/f'OES_{L}_submission.zip') as z:
        for n in z.namelist():
            if n.startswith(('fonts/','figures/')) and not n.endswith('/'):
                p=OUT/L/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(z.read(n))
    F=OUT/L/'figures'
    for s in ('fig1_kernels','figB_comparison','fig2_maps_neutron','figC_chains','figC_models','figD6_closures','endpoint','figE6_parity','figF6_pn','figG6_odd_proton','figJ7_recent','K90','figI6_screen','LD_cov'):shutil.copy(B/'figures'/f'{s}_{L}.pdf',F/f'{s}.pdf')
    for s in [*SUP['S'],'S15',*DP,'S26_parentheses','S27','S28','S29','S30','S31','S32','S33','S34','S35',*SUP['CASE3D']]:shutil.copy(B/'figures'/f'{s}.pdf',F/f'{s}.pdf')
for L in ('EN','ZH'):build(L)
(B/'results/figure explanations.json').write_text(json.dumps({k:[plain_values(v[1]),plain_values(v[2])] for k,v in PH['GUIDE'].items()},ensure_ascii=False,indent=1),encoding='utf8')
