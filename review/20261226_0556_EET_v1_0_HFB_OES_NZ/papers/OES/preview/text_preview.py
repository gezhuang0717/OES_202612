"""Generate separate text-only review PDFs if REVTeX 4.2, pdfLaTeX, XeLaTeX, xeCJK and Noto Serif/Sans CJK SC are available."""
from pathlib import Path
import sys,re, subprocess,tempfile,shutil
base=Path(__file__).parent.resolve()
for L,engine in [('EN','pdflatex'),('ZH','xelatex')]:
    if len(sys.argv)>1 and L!=sys.argv[1]:continue
    t=(base/f'OES_{L}_proposed.tex').read_text(encoding='utf-8')
    t=t.replace(r'\usepackage{array}',r'\usepackage{array}\makeatletter\let\switch@array\relax\makeatother')
    if L=='ZH':
        t=re.sub(r'(?m)^\\setCJK(main|sans|mono)font.*$',lambda m:'\\setCJK'+m[1]+'font{Noto '+('Serif' if m[1]=='main' else 'Sans')+' CJK SC}',t)
    t=t.replace(r'\begin{document}',r'''\begin{document}
\renewcommand{\includegraphics}[2][]{\fbox{\parbox{0.87\linewidth}{\centering\footnotesize '''+
('Figure omitted from the text review' if L=='EN' else '文字评阅版省略图件')+r'''\quad\texttt{\detokenize{#2}}}}}''',1)
    t=t.replace(r'\title{',r'\title{'+(r'Text review copy (figures omitted)\\' if L=='EN' else r'文字评阅稿（省略图件）\\'),1)
    path=base/f'OES_{L}_text_only.pdf'
    with tempfile.TemporaryDirectory() as wd:
        d=Path(wd);(d/'main.tex').write_text(t,encoding='utf-8')
        for k in range(3):
            run=subprocess.run([engine,'-no-shell-escape','-halt-on-error','-interaction=nonstopmode','main.tex'],cwd=wd,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            if run.returncode:
                print(run.stdout.decode('utf-8','replace')[-1750:]);raise SystemExit(run.returncode)
        log=(d/'main.log').read_text(encoding='utf-8',errors='replace')
        print(L, 'missing characters',log.count('Missing character:'),'undefined',log.count('undefined'),'overfull',log.count('Overfull'),'underfull',log.count('Underfull'))
        for l in log.splitlines():
            if 'Overfull' in l or 'Missing character' in l or 'undefined' in l:print(l)
        shutil.copyfile(d/'main.pdf',path)
