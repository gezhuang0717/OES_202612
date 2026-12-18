from pathlib import Path
import pandas as pd,shutil,re
def read(n):return pd.read_csv('data/'+n+'.csv')
c=read('coefficients').set_index(['source','model']);s=read('summary');sn=read('Sn132');q=read('scores').set_index('model')
def pm(x,u,n=2):return f'\x24{x:.{n}f}\\pm{u:.{n}f}$'
for lang in ['EN','ZH']:
 def T(a,b):return a if lang=='EN' else b
 folder=Path(lang);folder.mkdir(exist_ok=True)
 orig=Path('../V45')/lang
 shutil.copytree(orig/'figures',folder/'figures',dirs_exist_ok=True)
 for file in orig.glob('*.tex'):
    src=file.read_text();new=[];state='';j=0;count=0
    for line in src.splitlines():
        if r'\label{ldparam}' in line:state='param';j=0
        if r'\label{covall}' in line:state='cov';j=0
        if r'\label{oldtrial}' in line:state='score';j=0
        if '15.56565 &' in line:state='old';j=0
        if r'\end{table' in line:
            if state=='cov':assert j==29
            if state=='param':assert j==9
            state=''
        if state and ' & ' in line and line.endswith(r'\\'):
            fields=line[:-2].split(' & ')
            if state in ['old','param'] and line.startswith('$a_{'):
                term=sn.term[j];a='AM26' if state=='param' else 'AM20'
                for k,model in enumerate(['Fixed','Curvature']):
                    row=c.loc[a,model]
                    if pd.notna(row[term]):fields[(3 if state=='param' else 1)+k]=pm(row[term],row[term+'_SE'],4 if j==2 else 3)
                if state=='param':fields[-1]=pm(sn.MeV[j],sn.term_SE_MeV[j],3)
                j+=1
            elif state=='param' and line.startswith('$p$'):
                fields[3]='0.5 '+T('(fixed)','（固定）');fields[4]='0.365 [0.30, 0.40]'
            elif state=='cov' and fields[0] in ['n','pn','p']:
                r=s[(s.total==int(fields[2]))&(s.covered==int(fields[3]))&(s.axis==fields[0][0] if fields[0]!='pn' else s.axis=='n')]
                r=r[abs(r.rms5-float(fields[8]))<.051].iloc[0]
                for pos,key in zip([8,9,11,12],['rms5','rms9','matched5','matched9']):
                    assert abs(float(fields[pos])-r[key])<.051
                    fields[pos]=pm(r[key],r[key+'_SE'],1)
                j+=1;count+=1
            elif state=='score':
                r=q.loc[['Fixed','LD5','Z2','Surface','Wigner','Extended','Curvature'][j]]
                fields[3]=pm(r.front_rms,r.front_rms_SE);fields[4]=pm(r.front_MAE,r.front_MAE_SE);j+=1
            line=' & '.join(fields)+r'\\'
        if r'\label{ldparam}' in line:
            line=line.replace(r'}\label',T(r' Errors are conditional standard errors. Brackets give the exponent sensitivity range.}',r' 误差为条件标准误，方括号为指数敏感性范围。}')+r'\label')
        if r'\label{covall}' in line:line=line.replace(r'}\label',T(r' The rms uncertainties describe resampling of chains at fixed fits.}',r' 均方根的不确定度来自固定拟合结果后的整链重采样。}')+r'\label')
        if '318.75' in line and '313.42' in line:
            new.append(T(r'\subsection{Uncertainty in the model comparison}',r'\subsection{模型比较的不确定度}'))
            new.append(T(r'For a signed basis vector $h$ the conditional fit variance is $h^{T}C_a h$. For a filter with weights $w_i$ on mass excesses, $h=-1000\sum_i w_i X_i$ in keV per MeV. We use 1000 whole-isotope-chain refits at fixed exponent to estimate the coefficient covariance $C_a$. For $^{132}$Sn the AME binding proxy is $1102.84318\pm0.00198$ MeV (diagonal inputs). The LD9 standard error is 0.592 MeV after coefficient correlations. Neither error accounts for missing shell physics. Shared calibration data preclude assuming independent errors for residuals.',r'对带符号基向量 $h$，拟合条件方差为 $h^{T}C_a h$。若质量过剩滤波权重为 $w_i$，则 $h=-1000\sum_i w_i X_i$，单位为 keV/MeV。固定指数后按整条同位素链重拟合 1000 次，估计系数协方差 $C_a$。以 $^{132}$Sn 为例，AME 原子质量换算结合能为 $1102.84318\pm0.00198$ MeV（对角传播）。计入参数相关后 LD9 标准误为 0.592 MeV。两者均未包含缺失的壳效应。拟合与实验共享数据，残差误差不能直接独立相加。'))
            new.append(T(r'We resample the fixed residuals 1000 times by central $Z$ for neutron and mixed filters and by central $N$ for proton filters. This measures sensitivity to chain composition. Shared masses across chains can induce additional dependence. The exponent range omits one validation block at a time from the score on the recorded trial grid, with fold predictions held fixed. This is a sensitivity check, not a confidence interval.',r'对固定残差重采样 1000 次，中子及混合滤波器按中心 $Z$ 分组，质子滤波器按中心 $N$ 分组，衡量链组成的影响。跨链共享质量仍可产生相关性。指数范围通过在已有试验点逐次去掉一个验证组重新评分得到，保持各折预测不变，仅表示敏感性。'))
            line+=' '+T(r'In 5000 paired chain draws the 95\% percentile interval for LD9 minus LD5 is $[-34.7,24.4]$ keV overall, $[-75.7,-10.8]$ keV at even $N$ and $[-1.3,95.0]$ keV at odd $N$. Only the even subset excludes zero in these marginal comparisons. No multiple-testing adjustment was applied.',r'整链配对抽样 5000 次后，LD9 减 LD5 的 95\% 百分位区间在全体、偶中子及奇中子样本上分别为 $[-34.7,24.4]$、$[-75.7,-10.8]$ 和 $[-1.3,95.0]$ keV。只有偶中子组区间不含零，未作多重检验校正。')
        if any(a in line for a in ['318.75','1091.909','4.620 ','3.178 ']) and ' & ' not in line:
            for a,b in [('318.75',16.96),('313.42',18.18),('313.95',27.34),('319.19',27.23),('393.82',22.66),('353.56',15.89),('221.81',14.24),('268.35',30.59),('1091.909',.592),('1.048',.158),('1.072',.127),('4.620',.693),('2.918',.254),('3.178',.169),('2.446',.134)]:
                line=line.replace(a,pm(float(a),b,len(a.split('.')[1])))
        if '222 ' in line and '268 keV' in line:
            line=line.replace('222 ',r'$222\pm14$ ').replace('268 keV',r'$268\pm31$ keV')
        new.append(line)
        if '318.75' in line and '313.42' in line:
            hist=read('history')
            caption=T('Fixed historical parameters and present refits. The first five columns of coefficients are in MeV. The exponent is dimensionless. The last three columns give mass rms in MeV and odd-centred three-point rms in keV (1185 AME2026 centres), with chain standard errors. Literature inputs are fixed as printed, with no assigned uncertainty. For our fits see Table~\\ref{ldparam}.','历史参数与本次拟合。前五个系数单位为 MeV，指数无量纲。末三列分别给出质量均方根误差（MeV）和 AME2026 的 1185 个奇中子中心三点差分均方根误差（keV），附整链标准误。文献参数按原值固定，未赋予误差。本次拟合参数见表~\\ref{ldparam}。')
            new.append(r'\begin{table*}[tb]\centering\scriptsize\setlength{\tabcolsep}{3pt}\caption{'+caption+r'}\label{histuq}\begin{tabular}{lrrrrrrrrr}\toprule '+T('Set','参数组')+r' & $a_v$ & $a_s$ & $a_c$ & $a_a$ & $a_p$ & $p$ & AME2020 & AME2026 & $D_3$\\\midrule')
            for idx,(title,r) in enumerate(zip(['R','T','G','LD5','LD9'],hist[hist.source=='AM26'].itertuples())):
                old=hist[(hist.source=='AM20')&(hist.model==r.model)].iloc[0]
                pars=[str(v) for v in [r.volume,r.surface,r.coulomb,r.symmetry,r.pair,r.p]] if idx<3 else [r'\multicolumn{6}{c}{'+T('Table','表')+r'~\ref{ldparam}}']
                new.append(' & '.join([title,*pars,pm(old.rms_MeV,old.rms_MeV_SE),pm(r.rms_MeV,r.rms_MeV_SE),pm(r.odd_D3_keV,r.odd_D3_keV_SE,1)])+r'\\')
            new.append(r'\bottomrule\end{tabular}\end{table*}')
            new.append(T(r'Table~\ref{histuq} uses the teaching examples of ',r'表~\ref{histuq} 中的教学参数取自 ')+r'\href{https://events.ift.uni.wroc.pl/event/68/sessions/27/attachments/110/170/Roepke_II.pdf}{G. R\"opke (R)}'+T(' and ',' 和 ')+r'\href{https://www.pp.rhul.ac.uk/~ptd/TEACHING/PH2510/nuclear-2-d.pdf}{P. Teixeira-Dias (T)}'+T(r'. For ',r'。对 ')+r'\href{https://arxiv.org/abs/nucl-th/0608064}{G. Royer and C. Gautier (G)}'+T(r', we omit the shell correction from their Eq.~(7). These are our recalculations. The LD fits have an in-sample advantage. The three-point residual is half the second difference along $N$, distinct from the OES increment. The historical comparison uses 5000 draws per sample. Small differences from 1000-draw standard errors reflect simulation noise.',r' 的式（7），此处移去壳修正。表中误差由本研究复算，本次模型有样本内拟合优势。三点残差取沿 $N$ 的二阶差分的一半，与奇偶交错增量不同。历史比较每组抽样 5000 次，与 1000 次抽样的标准误有小幅随机差异。'))

    assert count==29
    src='\n'.join(new).replace(r'\footnotesize\setlength{\tabcolsep}{3.2pt}',r'\scriptsize\setlength{\tabcolsep}{2pt}').replace(r'\footnotesize\setlength{\tabcolsep}{3pt}',r'\scriptsize\setlength{\tabcolsep}{2pt}').replace(r'\begin{tabular}{lrrrr}',r'\scriptsize\setlength{\tabcolsep}{2pt}\begin{tabular}{lrrrr}')
    src=src.replace('V45/data/filters.csv','UQ/data/filters.csv')
    (folder/file.name.replace('V45','UQ')).write_text(src)
