"""Fill the numbers into the texts and make the papers. Run: python "3 build manuscript.py"
Text: ../text/paper_EN.tex, paper_ZH.tex, supplement_*.tex, references.tex. Numbers: ../results/numbers.json (script 1), numbers beta.json (script 1b) and numbers decay.json (script 1c).
Placeholders in the text: [[name:2]] a number with 2 decimals, [[name:uncertainty:2]] value and uncertainty, [[Wmod.WS4:0]] an entry of a list.
Result: ../manuscript/EN/NZ_EN.tex and .pdf, ../manuscript/ZH/NZ_ZH.tex and .pdf (1.2 +- 0.3), and the same with _parentheses (1.2(3)).
Needs TeX Live with REVTeX 4.2 and xeCJK, fonttools, and the font Noto Serif CJK for the Chinese version."""
import json,re,shutil,subprocess,sys
from decimal import Decimal as Dc,ROUND_HALF_UP
from masses import *
K=json.loads((P/'results/numbers.json').read_text(encoding='utf8'));K.update(json.loads((P/'results/numbers beta.json').read_text(encoding='utf8')));K.update(json.loads((P/'results/numbers decay.json').read_text(encoding='utf8')));K.update(json.loads((P/'results/numbers shell model.json').read_text(encoding='utf8')))
K['SnAMEk'],K['uSnAMEk'],K['uQa104k']=K['SnAME']*1e3,K['uSnAME']*1e3,K['uQa104']*1e3
K['SnD']=(K['Sn']-K['SnAME'])/math.hypot(K['uSn'],K['uSnAME']);K['FT']=FT
for i in (86,98):K[f'Dmb{i}']=(K[f'ad{i}']-K[f'mb{i}'])/1e3
K['sig98'],K['sig98c']=((K[a]-K['mb98'])/math.hypot(K['u'+a],K['umb98']) for a in ('an98','ad98'));K['ad98m'],K['mb98m']=K['ad98']/1e3,K['mb98']/1e3
K['sigGT']=(K['G74Sr']-K['G62Ge'])/math.hypot(K['uG74Sr'],K['uG62Ge']);K['drop70']=100*(1-K['G70b']/K['G70old']);K['gtrmsk'],K['btrmsk']=K['gtrms']*1e3,K['btrms']*1e3
for k,q in (('b','A<76'),('m','76<=A<=90'),('a','A>90')):K['n'+k],K['low'+k],K['high'+k],K['med'+k]=(K[q][i] for i in ('n','low','high','median'))
K['nall'],K['medm'],K['worst']=K['nb']+K['nm']+K['na'],K['medm']/1e3,-K['worst']/1e3;K['QP98'],K['uQP98']=K['ad98']/1e3-M26[48,50][0]/1e3,K['uad98']/1e3;K['QA98']=(A26[49,49][0]-M26[48,50][0])/1e3
def rnd(x,d):return str(Dc(repr(float(x))).quantize(Dc(1).scaleb(-d),ROUND_HALF_UP))
def pair(v,u,d,par):
    a,b=rnd(v,d),rnd(u,d)
    return f'{a}({int(Dc(b).scaleb(d))})' if par else f'{a}\\pm{b}'
def table(zh,par):
    t=pd.read_csv(P/'data/odd-odd N=Z masses.csv',encoding='utf-8-sig').set_index('A');y=pd.read_csv(P/'data/proton-rich masses from mirror nuclei.csv',encoding='utf-8-sig').set_index('nucleus');R=[]
    for a in (86,90,94,98):r=t.loc[a];R.append(f"$^{{{a}}}${EL[a//2]} & ${pair(r.analog,r.u_analog,0,par)}$ & "+(f"${pair(r.ladder,r.u_ladder,0,par)}$" if a!=98 else f"[${pair(r.ladder,r.u_ladder,0,par)}$]")+f" & $\\mathbf{{{pair(r.adopted,r.u_adopted,0,par)}}}$ & ${pair(r.AME2026,r.u_AME2026,0,par)}$")
    R.append('\\midrule')
    for n in ('78Zr','82Mo','86Ru','90Pd','94Cd','98Sn'):r=y.loc[n];R.append(f"$^{{{n[:2]}}}${n[2:]} & ${pair(r['mirror value'],r.u,0,par)}$ & --- & $\\mathbf{{{pair(r['mirror value'],r.u,0,par)}}}$ & ${pair(r.AME2026,r.u_AME2026,0,par)}$")
    h=('Nuclide','analog','rung','adopted','AME2026') if not zh else ('核素','相似核','阶梯','采用值','AME2026')
    return '\\begin{tabular}{lcccc}\\toprule\n'+' & '.join(h)+'\\\\\\midrule\n'+'\\\\\n'.join(R).replace('\\midrule\\\\\n','\\midrule\n')+'\\\\\\bottomrule\n\\end{tabular}'
def table2(zh,par):
    t=pd.read_csv(P/'data/decay energies not used by AME2026.csv',encoding='utf-8-sig');R=[]
    for r in t.itertuples():d=1 if r.u>1000 else 2;a=r.Z+r.N;R.append(f"$^{{{a}}}${EL[r.Z]} & {r.label} & ${pair(r._4/1e3,r.u/1e3,d,par)}$ & ${pair(r._7/1e3,r.u_AME2026/1e3,2,par)}$ & ${pair(r._9/1e3,r._10/1e3,2,par)}$")
    h=('Nuclide','label','measured','AME2026','this work') if not zh else ('核素','标记','实测','AME2026','本文')
    return '\\begin{tabular}{lcccc}\\toprule\n'+' & '.join(h)+'\\\\\\midrule\n'+'\\\\\n'.join(R)+'\\\\\\bottomrule\n\\end{tabular}'
def table3(zh,par):
    al='$\\alpha$ decay' if not zh else '$\\alpha$ 衰变';be='$\\beta$ decay' if not zh else '$\\beta$ 衰变';pr='private' if not zh else '私人通信';tr='trap' if not zh else '离子阱';mr='MR-TOF';sr='storage ring' if not zh else '储存环';R=[]
    for z,n,m_,r in ((32,30,sr,'Wang2023'),(34,32,sr,'Wang2023'),(36,34,sr,'Wang2023'),(38,36,mr,'Hockenbery2025'),(38,38,mr,'Hockenbery2025'),(40,40,tr,pr),(42,42,mr,'Kimura2025'),(44,44,mr,'Kimura2025'),(46,46,mr,'Hou2026'),(47,48,tr,'Ge2024'),(48,48,mr,'Lange2026'),(49,51,mr,'Mougeot2021,Nies2023'),(50,50,be,'Hinke2012'),(50,51,tr,'Ireland2026'),(52,52,al,'Auranen2018')):
        v,u=M26[z,n];d=1 if u<2 else 0;R.append(f"$^{{{z+n}}}${EL[z]} & ${pair(v,u,d,par)}$ & {m_} & "+(r if r==pr else f"\\cite{{{r}}}"))
    h=('Nuclide','mass excess','method','Ref.') if not zh else ('核素','质量过剩','方法','文献')
    return '\\begin{tabular}{lccc}\\toprule\n'+' & '.join(h)+'\\\\\\midrule\n'+'\\\\\n'.join(R)+'\\\\\\bottomrule\n\\end{tabular}'
def fill(t,zh,par):
    def f(m):
        q=m[1].split(':')
        if q==['TABLE1']:return table(zh,par)
        if q==['TABLE2']:return table2(zh,par)
        if q==['TABLE3']:return table3(zh,par)
        g=lambda k:K[k] if '.' not in k else K[k.split('.')[0]][k.split('.',1)[1]]
        return rnd(g(q[0]),int(q[1])) if len(q)==2 else pair(g(q[0]),g(q[1]),int(q[2]),par)
    t=re.sub(r'\[\[(.+?)\]\]',f,t)
    if par:t=re.sub(r'(-?\d+(\.\d+)?)\\pm(\d+(?:\.\d+)?)',lambda m:f"{m[1]}({int(Dc(m[3]).scaleb(len(m[2] or '.')-1))})",t)
    return t
PRE=r'''\documentclass[prc,reprint,superscriptaddress,amsmath,amssymb,floatfix,nofootinbib]{revtex4-2}
@FONT@\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{enumitem}
\usepackage{xcolor}
\usepackage{microtype}
\usepackage[colorlinks=true,linkcolor=blue!50!black,citecolor=blue!50!black,urlcolor=blue!50!black]{hyperref}
\hypersetup{pdftitle={@PDF@},pdfauthor={Zhuang Ge}}
\graphicspath{{figures/}}
\newcommand{\ME}{\mathrm{ME}}
\setlist{leftmargin=1.5em,itemsep=1pt,topsep=2pt}
@ZH@\setcounter{topnumber}{4}\setcounter{dbltopnumber}{4}\setcounter{totalnumber}{6}
\renewcommand{\topfraction}{.95}\renewcommand{\dbltopfraction}{.95}\renewcommand{\bottomfraction}{.6}\renewcommand{\textfraction}{.04}\renewcommand{\floatpagefraction}{.8}\renewcommand{\dblfloatpagefraction}{.8}
\begin{document}
\title{@TITLE@}
\author{@AUTHOR@}
\email{zhuang.z.ge@jyu.fi}
\affiliation{Department of Physics, University of Jyv\"askyl\"a, P.O.\ Box 35, FI-40014 Jyv\"askyl\"a, Finland}
\date{25 December 2026}
'''
ZHF=r'''\usepackage{xeCJK}
\setCJKmainfont[Path=fonts/,BoldFont=NZPaperSC-Bold.otf,ItalicFont=NZPaperSC-Regular.otf,BoldItalicFont=NZPaperSC-Bold.otf]{NZPaperSC-Regular.otf}
\setCJKsansfont[Path=fonts/,BoldFont=NZPaperSC-Bold.otf]{NZPaperSC-Regular.otf}
\setCJKmonofont[Path=fonts/]{NZPaperSC-Regular.otf}
'''
ZHN=r'''\renewcommand{\figurename}{图}\renewcommand{\tablename}{表}\renewcommand{\appendixname}{附录}\renewcommand{\acknowledgmentsname}{致谢}
\makeatletter\def\Dated@name{日期：}\makeatother
'''
def build(L,par):
    zh=L=='ZH';rd=lambda n:(P/'text'/n).read_text(encoding='utf8')
    h=PRE.replace('@FONT@',ZHF if zh else '\\usepackage[T1]{fontenc}\n\\usepackage{lmodern}\n').replace('@ZH@',ZHN if zh else '').replace('@AUTHOR@','葛壮 (Zhuang~Ge)' if zh else 'Zhuang~Ge')
    h=h.replace('@TITLE@','沿 $N=Z$ 的原子核质量：\\\\用质量滤波器分离 Wigner 能、质子--中子对关联与双幻性' if zh else 'Nuclear masses along $N=Z$:\\\\Wigner energy, proton--neutron pairing and double magicity separated by mass filters')
    h=h.replace('@PDF@','沿 N=Z 的原子核质量：用质量滤波器分离 Wigner 能、质子-中子对关联与双幻性' if zh else 'Nuclear masses along N=Z: Wigner energy, proton-neutron pairing and double magicity separated by mass filters')
    if zh:h='% !TEX TS-program = XeLaTeX\n% !TEX encoding = UTF-8 Unicode\n'+h.replace('\\date{25 December 2026}','\\date{2026 年 12 月 25 日}')
    body=fill(rd(f'paper_{L}.tex'),zh,par);bib=rd('references.tex');it=dict(re.findall(r'(?m)^\\bibitem\{(.+?)\}(.*)$',bib));o=[]          # references in the order of citation
    for c in re.findall(r'\\cite\{(.+?)\}',body):o+=[k for k in c.split(',') if k not in o]
    assert set(o)==set(it),set(o)^set(it);bib='\\begin{thebibliography}{99}\n'+'\n'.join('\\bibitem{'+k+'}'+it[k] for k in o)+'\n\\end{thebibliography}\n'
    t=h+body+'\n'+bib+fill(rd(f'supplement_{L}.tex'),zh,par)+'\\end{document}\n'
    n=f'NZ_{L}'+('_parentheses' if par else '');(P/'manuscript'/L/(n+'.tex')).write_text(t,encoding='utf8');return n,t
def fonts(text):
    from fontTools.ttLib import TTCollection
    from fontTools import subset
    D=P/'manuscript/ZH/fonts';D.mkdir(exist_ok=True)
    for w in ('Regular','Bold'):
        f=TTCollection(f'/usr/share/fonts/opentype/noto/NotoSerifCJK-{w}.ttc').fonts[2];s=subset.Subsetter(subset.Options(layout_features=['*'],name_IDs=['*'],notdef_outline=True));s.populate(unicodes=sorted({ord(c) for c in text if ord(c)>31}|set(range(32,127))));s.subset(f)
        for n in f['name'].names:
            r={1:'NZ Paper SC',2:w,3:f'NZPaperSC-{w}',4:f'NZ Paper SC {w}',6:f'NZPaperSC-{w}',16:'NZ Paper SC',17:w}.get(n.nameID)
            if r:n.string=r
        f['CFF '].cff.fontNames[0]=f'NZPaperSC-{w}';f.save(D/f'NZPaperSC-{w}.otf')
    shutil.copy(R/'Revision 2026-12-22/manuscript/ZH/fonts/OFL.txt',D/'OFL.txt')
if __name__=='__main__':
    for L in ('EN','ZH'):
        F=P/'manuscript'/L/'figures';F.mkdir(parents=True,exist_ok=True)
        for f in (P/'figures').glob('Fig *.pdf'):shutil.copy(f,F/f.name.replace(' ','_'))
        J=[build(L,p) for p in (False,True)]
        if L=='ZH':fonts(''.join(t for _,t in J))
        for n,_ in J:
            for i in range(3):subprocess.run(['xelatex' if L=='ZH' else 'pdflatex','-interaction=nonstopmode',n+'.tex'],cwd=P/'manuscript'/L,capture_output=True)
            l=(P/'manuscript'/L/(n+'.log')).read_text(encoding='latin1')
            print(n,re.search(r'Output written.*',l.replace('\n',' '))[0][:70],'| errors',len(re.findall(r'(?m)^!',l)),'undefined',len(re.findall('undefined',l)),'overfull',[m for m in re.findall(r'Overfull \\hbox \((\d+)\.',l) if int(m)>4],'missing',len(re.findall('Missing char',l)))
            for x in ('.aux','.log','.out','Notes.bib'):(P/'manuscript'/L/(n+x)).unlink(missing_ok=True)
