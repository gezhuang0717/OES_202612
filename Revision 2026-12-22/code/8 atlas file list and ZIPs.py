"""Last step after the PDFs are compiled. Makes:
  ../Figure atlas.md with ../figure previews/*.png   every figure of the paper, its caption, script, data and command
  ../File list.csv                                   every file with a description and its GitHub link
  ../manuscript/OES_EN_submission.zip and _ZH        TeX, PDF, figures (and fonts) for the journal
Run:  python "8 atlas file list and ZIPs.py"         (needs pdftoppm from poppler for the previews)"""
import csv,re,subprocess,zipfile
from pathlib import Path
from urllib.parse import quote
B=Path(__file__).resolve().parents[1];PRE=B/'figure previews';PRE.mkdir(exist_ok=True)
WEB='https://github.com/gezhuang0717/OES_202612/blob/claude/revision-2026-12-22/Revision%202026-12-22/'
S2,S3,S7='code/2 plot 3D examples.py','code/3 plot figures 6 8 and S15.py','code/7 plot published cases.py'
S9='code/9 draw other main figures.sh'
ORIGIN={'fig1_kernels':'analysis/scripts/make_figures.py','fig2_maps_neutron':'Literature/axes/figures.py','figB_comparison':'Literature/axes/figures.py','figC_chains':'analysis/scripts/make_figures_v6.py','figC_models':'Literature/plots/redraw.py','figF6_pn':'Literature/plots/redraw.py',
 'figG6_odd_proton':'Literature/plots/redraw.py','figI6_screen':'analysis/scripts/make_figures_v6.py','figJ7_recent':'analysis/scripts/make_figures_v7.py','endpoint':'analysis/endpoint.py','LD_cov':'V45/atlas.py'}
def source(f):
    if re.fullmatch(r'S(0\d|1[0-4]|2[1-4])',f):return S2,f'data for 3D figures/{f}.csv',f'python "2 plot 3D examples.py" {f}'
    if re.fullmatch(r'S(17|18|19|20|25|26)',f):return S7,f'data for published cases/{f}.csv',f'python "7 plot published cases.py" {f}'
    if f=='S35':return 'code/17 plot reading guide.py','data for published cases/S35.csv','python "17 plot reading guide.py"'
    if re.fullmatch(r'S(2[7-9]|3[0-4])',f):return 'code/16 plot chart of nuclides.py',f'data for the whole chart/{f}.csv',f'python "16 plot chart of nuclides.py" {f}'
    if f in('figD6_closures','figE6_parity','S15'):return S3,f'data for main figures/{f}.csv','python "3 plot figures 6 8 and S15.py"'
    if f=='K90':return S2,'data for 3D figures/K90.csv','python "2 plot 3D examples.py" K90'
    return S9,f'data for main figures/{f}.csv','sh "9 draw other main figures.sh"'
def braces(t,i):
    d=0
    for j in range(i,len(t)):
        d+=(t[j]=='{')-(t[j]=='}')
        if d==0:return t[i+1:j]
def plain(s):
    s=s.replace('Interactive version in Ref.~\\cite{JYUchart}','Interactive version: https://users.jyu.fi/~zgexy/CoN_PT/').replace('可在文献~\\cite{JYUchart} 中交互绘制','可在 https://users.jyu.fi/~zgexy/CoN_PT/ 交互绘制')
    s=re.sub(r'~?\\cite\{[^}]*\}','',s);s=re.sub(r'(?:Eq\.|Fig\.|Sec\.|Table|Appendix|式|图|表)?~?\\(?:eq)?ref\{([^}]*)\}',r'[\1]',s)
    for a,b in (('\\Dthree','\\Delta^{(3)}'),('\\Roes','R^{\\mathrm{OES}}'),('\\Goes','G_{\\mathrm{OES}}'),('\\Ab','\\bar{A}'),('\\ME','\\mathrm{ME}'),('--','–')):s=s.replace(a,b)
    s=re.sub(r'(?<!/)~',' ',s)
    s=re.sub(r'\\(?:emph|textit|textbf)\{([^}]*)\}',r'\1',s);s=re.sub(r'[ \t]*(?:in |from |取自|文献)?\s*Refs?\.\s*(?=[.,])','',s);return re.sub(r'\s+',' ',s).strip()
tex={L:re.sub(r'(?m)(?<!\\)%.*$','',(B/f'manuscript/{L}/OES_{L}.tex').read_text(encoding='utf8')) for L in ('EN','ZH')};cap={L:{} for L in tex};order=[]
for L,t in tex.items():
    for m in re.finditer(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}',t):
        f=Path(m[1]).stem;i=t.index('\\caption{',m.end());cap[L][f]=plain(braces(t,i+8))
        if L=='EN':order.append(f)
EXPL=__import__('json').loads((B/'results/figure explanations.json').read_text(encoding='utf8'))
out=['# Figure atlas · 图集','','Every figure of the 22 December revision with a plain explanation, caption, script, data and command. New to mass filters? Start with [Figure S35](#figure-s35). Commands run in `code/`. The manuals explain how to change a plot: [English](Manual%20EN.md) · [中文](Manual%20ZH.md). 全部图及其图注、程序、数据和命令。命令在 `code/` 中运行。','','| Figure | Script | Data | Command |','|---|---|---|---|'];body=[];main=0
for f in order:
    s,d,c=source(f)
    if re.fullmatch(r'S\d\d',f):n=f'S{int(f[1:])}'
    elif f=='LD_cov':n='S16'
    else:main+=1;n=str(main)
    p=B/f'manuscript/EN/figures/{f}.pdf';subprocess.run(['pdftoppm','-r','130','-png','-singlefile',str(p),str(PRE/f'Figure {n}')],check=True)
    a=f'figure-{n.lower()}';link=f'[{s.split("/")[-1]}]({quote(s)})';dl=f'[{d}]({quote(d)})' if (B/d).exists() else d
    out.append(f'| [{n}](#{a}) | {link} | {dl} | '+f'`{c}`'+(f' (original: [{ORIGIN[f]}](../{quote(ORIGIN[f])}))' if f in ORIGIN else '')+' |')
    body+=['',f'## Figure {n}','',f'![Figure {n}](figure%20previews/Figure%20{n}.png)','','**What it shows.** '+plain(EXPL[f][0]),'','**图的含义。** '+plain(EXPL[f][1]),'','*Caption.* '+cap['EN'][f],'','*图注。* '+cap['ZH'].get(f,''),'',f'Script: {link} · Data: {dl} · PDF: [{f}.pdf](manuscript/EN/figures/{f}.pdf)']
(B/'Figure atlas.md').write_text('\n'.join(out+body)+'\n',encoding='utf8')
for L in ('EN','ZH'):
    M=B/'manuscript'/L
    for v in ('','_parentheses'):                       # main version with +-, second version with 1093.2(41)
        if not (M/f'OES_{L}{v}.pdf').exists():continue
        with zipfile.ZipFile(B/f'manuscript/OES_{L}{v}_submission.zip','w',zipfile.ZIP_DEFLATED) as z:
            used={Path(x).stem for x in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}',(M/f'OES_{L}{v}.tex').read_text(encoding='utf8'))}
            for p in [M/f'OES_{L}{v}.tex',M/f'OES_{L}{v}.pdf',*sorted((M/'figures').glob('*.pdf')),*sorted((M/'fonts').glob('*'))]:
                if p.parent.name!='figures' or p.stem in used:z.write(p,p.relative_to(M))
DESC=[('code/18','Marks every change since arXiv:2612.31895v1 and makes the TeX and PDF'),('manuscript/Changes since arXiv','All changes since arXiv:2612.31895v1, blue added, red removed'),('manuscript/arXiv 2612.31895v1','TeX source of the paper as published on arXiv, 19 December 2026'),('code/17','Draws the teaching figure S35 of the reading guide'),('text/physics','Plain physics explanations of the paper and of every figure'),('results/figure explanations','Explanation of every figure as shown in the paper and the atlas'),('code/16','Draws the whole-chart maps S27-S34'),('data for the whole chart','Plotted values of one whole-chart figure, every nuclide'),('results/whole','Numbers quoted in the text on the whole chart'),('code/12','Recalculates all filter values from the original mass tables'),('code/13','Checks tables, captions and both languages'),('code/14','Writes the READMEs'),('text/lines','Explanations of lines, bands and symbols in the captions'),('README','Front page'),('What changed','List of all changes'),('code/10','Checks all filter formulas and builds the book and the step-by-step guide'),('code/11','Calculates one filter for one nucleus or chain, step by step'),('code/req','Python packages needed'),('text/book','Text of the book of mass filters'),('text/examples','Worked cases of the book: regions, chains and explanations'),('text/steps','Text of the step-by-step guide'),('Book of mass filters/figures','Book figure of one filter, or its values as CSV'),('Book of mass filters/Book','Book of mass filters: explanations, derivations, examples, exercises'),('Book of mass filters/Step','Step-by-step guide from download to every plot'),('Book of mass filters/checks','List of the checked identities and values'),('Book of mass filters/weights','Exact weights of every filter for even and odd N'),('code/1','Statistics of the parity contrast, closures and liquid-drop scores'),('code/2','Draws Figs. 12, S1-S14 and S21-S24'),('code/3','Draws Figs. 6, 8 and S15'),('code/4','Builds both TeX manuscripts'),('code/5','Checks every quoted number'),('code/6','Collects the four model mass tables'),('code/7','Draws Figs. S17-S20, S25 and S26'),('code/8','Makes the atlas, this list and the ZIPs'),('code/9','Draws Figs. 1-5, 7, 9-11, 13 and S16 in the common style'),('code/restyle','Common look and colours of the figures; writes the plotted values'),('data for main','Plotted values of a main-text figure or S15, S16'),('code/make','Chinese font subset'),('code/run','Runs all steps'),('data for 3D','Plotted values of a 3D figure'),('data for pub','Plotted values of a published-case figure'),('figure previews','PNG preview used by the atlas'),('figures/','Vector figure made by the scripts'),('inputs/model_masses','Mass excesses of WS4, HFB-27, FRDM-2012 and BSkG4 (keV)'),('inputs/','Input table for script 1 or 3'),('results/','Result table of script 1'),('text/','Text block, caption or replacement used by script 4'),('manuscript/','Manuscript file, figure or font')]
fs=[p for p in sorted(B.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.suffix not in('.aux','.log','.out') and not p.name.endswith('Notes.bib')]
with open(B/'File list.csv','w',newline='',encoding='utf-8-sig') as g:
    w=csv.writer(g);w.writerow(['File','What it is','Link'])
    for p in fs:
        r=p.relative_to(B).as_posix();w.writerow([r,next((d for k,d in DESC if r.startswith(k)),'Guide or note'),WEB+quote(r)])
print(len(order),'figures in the atlas,',len(fs),'files listed')
