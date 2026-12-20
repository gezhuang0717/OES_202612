from pathlib import Path
import subprocess as sp,re
P=Path(__file__).resolve().parent
def texpage(page):
 t=sp.check_output(['pandoc','-f','markdown','-t','latex','--wrap=none'],input=page.encode()).decode()
 t=re.sub(r'\\(sub)?section\{([^{}]+)\}.*',lambda m: r'\subsection*{'+m[2]+'}' if m[1] else r'\section*{'+m[2]+'}',t)
 return t
def make(stem):
 pages=(P/(stem+'.md')).read_text().split('@@')
 (P/(stem+'.tex')).write_text('\\begingroup\n\\setlength{\\parindent}{0pt}\\setlength{\\parskip}{5pt}\n'+'\n\\clearpage\n'.join(texpage(i) for i in pages)+'\n\\endgroup\n')
if __name__=='__main__':make('technical_review')
