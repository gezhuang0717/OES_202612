"""Adapted from Revision 2026-12-22/code/18 mark changes since arXiv version.py.
Run via build.py with a clean temporary work directory. All inputs are read only.
""" 
import re,shutil,subprocess
from pathlib import Path
D=Path.cwd()
OLD,SHORT,LONG,OUT=D/'input/OES_v1_EN.tex','arXiv:2612.31895v1','arXiv:2612.31895v1 (19 December 2026)','OES_arxiv_EN'
NEW=D/'input/OES_EN_proposed.tex'
old,new=(p.read_text(encoding='utf8') for p in(OLD,NEW))
W=D/'compare'; W.mkdir(exist_ok=True); shutil.copytree(D/'EN/figures', W/'figures',dirs_exist_ok=True)

def latexdiff(a,b,*opt):
    (W/'a.tex').write_text(a,encoding='utf8');(W/'b.tex').write_text(b,encoding='utf8')
    r=subprocess.run(['latexdiff','--graphics-markup=none','--math-markup=whole',*opt,'a.tex','b.tex'],cwd=W,capture_output=True)
    assert r.returncode==0,r.stderr.decode()[-500:]
    return r.stdout.decode('utf8')
def tables(t):
    r={}
    for m in re.finditer(r'\\begin\{(table\*?)\}.*?\\end\{\1\}',t,re.S):
        r[re.search(r'\\label\{([^}]*)\}',m[0])[1]]=m[0]
    return r
def caption(t):
    i=t.index(r'\caption{')+9;j=i;n=1
    while n:
        n+={'{':1,'}':-1}.get(t[j],0) if t[j-1]!='\\' else 0
        j+=1
    return i,j-1
def grid(t):
    """Split the body of a table into its rows; each row is a list of cells."""
    m=re.search(r'(\\begin\{tabular\}\{(?:[^{}]|\{[^{}]*\})*\})(.*)(\\end\{tabular\})',t,re.S)
    return m,[re.split(r'(?<!\\)&',r) for r in m[2].split('\\\\')]
RULE=re.compile(r'^((?:\s|\\(?:toprule|midrule|bottomrule|addlinespace|hline)(?:\[[^]]*\])?|\\cmidrule(?:\([lr]+\))?\{[^}]*\})*)(.*?)(\s*)$',re.S)
core=lambda c:RULE.match(c)[2]
plain=lambda c:re.sub(r'[\s${}]','',core(c))
def blue(c):
    a,b,z=RULE.match(c).groups()
    if not b:return c
    m=re.match(r'(\\multicolumn\{\d+\}\{[^}]*\}\{)(.*)\}$',b,re.S)
    return a+(m[1]+r'\color{blue}'+m[2]+'}' if m else r'{\color{blue}'+b+'}')+z

# 1. text, equations, figure captions, references
d=latexdiff(old,new,'--config',r'PICTUREENV=(?:picture|DIFnomarkup|table|tabular|longtable)[\w\d*@]*')

# 2. tables
O,N=tables(old),tables(new);numbers=[];marked=0
for k,t in N.items():
    if k in O and O[k]==t:continue
    if k not in O:
        u=re.sub(r'(\\begin\{table\*?\}(?:\[[^]]*\])?)',lambda m:m[1]+r'\color{blue}',t,count=1)
    else:
        (m,rows),(mo,ro)=grid(t),grid(O[k])
        before={plain(r[0]):r for r in ro}; changed=False; aligned=[*map(len,rows)]==[*map(len,ro)]
        for j,r in enumerate(rows):
            p=ro[j] if aligned else before.get(plain(r[0])); same=p is not None and len(p)==len(r)
            for i,c in enumerate(r):
                if plain(c) and (plain(c)!=plain(p[i]) if same else plain(c) not in {plain(x) for x in p or []}):
                    changed|=bool(re.search(r'\d',core(c))); r[i]=blue(c)
        u=t[:m.start(2)]+'\\\\'.join('&'.join(r) for r in rows)+t[m.end(2):]
        if changed:numbers.append(k)
        (a,b),(ao,bo)=caption(u),caption(O[k])
        if u[a:b].split()!=O[k][ao:bo].split():
            wrap='\\documentclass{article}\n\\begin{document}\nSTART %s STOP\n\\end{document}\n'
            c=latexdiff(wrap%O[k][ao:bo],wrap%u[a:b]); c=re.search(r'START(.*)STOP',c[c.index(r'\begin{document}'):],re.S)[1]
            c=re.sub(r'\\DIF(add|del)(begin|end)? ?',lambda m:'' if m[2] else m[0],c)
            u=u[:a]+c.replace(r'\DIFadd{',r'\DIFaddFL{').replace(r'\DIFdel{',r'\DIFdelFL{').strip()+u[b:]
    assert d.count(t)==1,k
    d=d.replace(t,u);marked+=1

# 3. labels and references that latexdiff leaves twice or not at all
seen=set()
def once(m):
    if m[1] in seen:return ''
    seen.add(m[1]);return m[0]
lines=d.split('\n')
for i,x in enumerate(lines):          # a removed equation keeps no label
    if r'\DIFdel{' in x and r'\label{' in x and '%DIFDELCMD' not in x:lines[i]=re.sub(r'\\label\{[^}]*\}','',x)
d='\n'.join(lines)
have=lambda t:set(re.findall(r'\\label\{([^}]*)\}',re.sub(r'(?m)(?<!\\)%.*$','',t)))
for k in have(old)-have(d):
    d=re.sub(r'%DIFDELCMD < \\label\{'+re.escape(k)+r'\} %%%',lambda m:r'\label{'+k+'}%',d)
i=d.index(r'\begin{thebibliography}');keys=set()
bib=d[i:]
for m in reversed(list(re.finditer(r'\\bibitem\{([^}]*)\}',bib))):   # an entry that moved: its old copy gets no number
    inside=bib.rfind(r'\DIFdelbegin',0,m.start())>bib.rfind(r'\DIFdelend',0,m.start())
    if inside:bib=bib[:m.start()]+r'\item[]'+bib[m.end():]
d=d[:i]+bib

# formulas of more than 40 characters inside the text: colour only, because a struck-out formula cannot break at the line end
def longmath(t):
    out='';i=0
    for m in re.finditer(r'\\DIF(add|del)(FL)?\{',t):
        if m.start()<i:continue
        k=m.end();n=1
        while n:
            if t[k] in '{}' and t[k-1]!='\\':n+=1 if t[k]=='{' else -1
            k+=1
        arg=t[m.end():k-1];parts=re.split(r'(?<!\\)(\$[^$]*\$)',arg)
        if any(x.startswith('$') and len(x)>40 for x in parts) and all(x.count('{')==x.count('}') for x in parts):
            put=lambda x:'' if not x else (r'{\color{%s}'%('blue' if m[1]=='add' else 'red')+x+'}' if x.startswith('$') and len(x)>40 else m[0]+x+'}')
            out+=t[i:m.start()]+''.join(map(put,parts));i=k
    return out+t[i:]
i=d.index(r'\begin{document}');d=d[:i]+longmath(d[i:])

# 4. arXiv form of the tables whose numbers changed, with their arXiv table numbers
(W/'arxiv.tex').write_text(old.replace(r'\usepackage{array}',r'\usepackage{array}\makeatletter\let\switch@array\relax\makeatother'),encoding='utf8')
subprocess.run(['pdflatex','-no-shell-escape','-draftmode','-interaction=nonstopmode','arxiv.tex'],cwd=W,capture_output=True,timeout=300,check=True)
aux=(W/'arxiv.aux').read_text(encoding='latin1')
num={k:re.search(r'\\newlabel\{'+re.escape(k)+r'\}\{\{(.*?)\}\{',aux)[1] for k in numbers}
nfig=len(re.findall(r'\\begin\{figure',old))
END='\n\\clearpage\\onecolumngrid\n\\section*{Note on this comparison}\nThis file compares the present version with '+LONG+'. Blue text was added and red text was removed. Long formulas in the text are marked by colour alone. In tables, blue cells are new or changed. Figures appear in their present form only. All '+str(nfig)+' earlier figures were redrawn, and their captions are marked. Equation and reference numbers are those of the present version. The tables below are the earlier form of each table whose numbers changed.\\par\n'
for k in numbers:
    t=O[k];a,b=caption(t)
    body=re.sub(r'\\label\{[^}]*\}','',t[:a-9]+t[b+1:])
    body=re.sub(r'\\(?:begin|end)\{table\*?\}(?:\[[^]]*\])?','',body).strip()
    END+='\n\\bigskip\\noindent\\begin{minipage}{\\textwidth}\\color{red}\\centering\n{\\small\\parbox{.92\\textwidth}{TABLE '+num[k]+' of '+SHORT+'. '+t[a:b]+'}\\par}\\medskip\n'+body+'\n\\end{minipage}\\par\n'
d=d.replace(r'\end{document}',END+r'\end{document}')
d=d.replace(r'\graphicspath{{figures/}}',r'\graphicspath{{figures/}{EN/figures/}}')
d=re.sub(r'(?m)^%DIF (DEL|ADD) [ab]\.tex.*$',lambda m:'%DIF '+m[1]+(' '+OLD.name if m[1]=='DEL' else ' OES_EN_proposed.tex'),d)
(D/(OUT+'.tex')).write_text(d,encoding='utf8')


print(marked,numbers,num)
