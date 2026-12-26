from pathlib import Path
import re,sys,subprocess,shutil
f=Path(sys.argv[1]);lang=f.stem[-2:];art='arxiv' in f.stem
d=Path(lang)
if art and Path('ulem.sty').exists():shutil.copyfile('ulem.sty',d/'ulem.sty')
s=f.read_text()
s=re.sub(r'(?m)^(%DIF (?:DEL|ADD) \S+\.tex) .*$',r'\1',s)
s=s.replace(r'\usepackage{array}',r'\usepackage{array}\makeatletter\let\switch@array\relax\makeatother')
s=s.replace(r'\includegraphics[width=.88\textwidth]{figJ7_recent}',r'\includegraphics[width=.8785\textwidth]{figJ7_recent}')
if art:
    s=s.replace(r'.8785\textwidth]{figJ7_recent}',r'.848\textwidth]{figJ7_recent}')
    for old,new in [(r'.93\textwidth]{figC_chains}',r'.89\textwidth]{figC_chains}'),(r'.95\textwidth]{K90}',r'.90\textwidth]{K90}'),(r'\DIFdelend \DIFaddbegin \DIFadd{$\Delta^2 b_N=',r'\DIFdelend \allowbreak\DIFaddbegin \DIFadd{$\Delta^2 b_N=')]:
        assert old in s
        s=s.replace(old,new)
if lang=='ZH':
    s=re.sub(r'(?m)^\\setCJK(main|sans|mono)font.*$',lambda m:'\\setCJK'+m[1]+'font[ItalicFont=Noto '+('Serif' if m[1]=='main' else 'Sans')+' CJK SC]{Noto '+('Serif' if m[1]=='main' else 'Sans')+' CJK SC}',s)
    note=r'\mbox{2026} 年 12 月 26 日审阅稿，与修改前的 12 月 22 日稿比较。{\color{red}红色为删去文字}，{\color{blue}蓝色为新增文字}。'
else:
    note=r'\mbox{Review} of 26 December 2026 against '+('arXiv 2612.31895v1' if art else 'the 22 December draft')+r'. {\color{red}Red = removed.} {\color{blue}Blue = added.}'
s=re.sub(r'(?m)^\\date\{(.+)\}(.*)$',lambda m:r'\date{'+m[1]+r'\\[2pt]{\small '+note+'}}'+m[2],s)
s=s.replace(r'\begin{document}',r'\setlength{\emergencystretch}{2em}'+'\n'+r'\begin{document}')
(d/f).write_text(s)
for n in range(3):
    cmd=['pdflatex' if lang=='EN' else 'xelatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-recorder',f.name]
    if n<2:cmd.insert(1,'-draftmode' if lang=='EN' else '-no-pdf')
    p=subprocess.run(cmd,cwd=d,capture_output=True)
    print(f,n,p.returncode,flush=True)
    if p.returncode:print(p.stdout.decode('utf8','replace')[-1000:]);sys.exit(1)
log=(d/f.with_suffix('.log')).read_text(errors='replace')
print('\n'.join(l for l in log.splitlines() if any(q in l for q in ['Overfull','Missing character','undefined','Warning: Float too large','multiply defined','Rerun to get cross-references right','Output written'])))
