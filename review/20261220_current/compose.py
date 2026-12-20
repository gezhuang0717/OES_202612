from pathlib import Path
import re,sys,subprocess as sp
P=Path(__file__).resolve().parent
R=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P.parents[1]
src=(R/'Literature/EN/OES_EN.tex').read_text()
cap=next(x[1:] for x in (R/'review/20261220_K90/Fig11.patch').read_text().splitlines() if x.startswith('+\\caption{Changes'))
old=src.split('\\includegraphics[width=.95\\textwidth]{K90}\n')[1].split('\n')[0]
assert 'from $N$ to $N+1$' in old
src=src.replace(old,cap)
pre=r'''\documentclass[a4paper,11pt]{article}
\usepackage[margin=19mm,top=21mm,bottom=22mm]{geometry}
\usepackage{fontspec,amsmath,amssymb,adjustbox,placeins,caption,fancyhdr}
\usepackage{titlesec}
\setlength{\headheight}{14pt}
\usepackage{microtype}
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{enumitem}
\usepackage{xcolor}
\definecolor{blueink}{HTML}{143F63}
\usepackage[colorlinks=true,linkcolor=blueink,citecolor=blueink,urlcolor=blueink]{hyperref}
\titleformat{\section}{\Large\bfseries\sffamily\color{blueink}}{\thesection}{.6em}{}
\titleformat{\subsection}{\large\bfseries\sffamily\color{blueink}}{\thesubsection}{.6em}{}
\pagestyle{fancy}\fancyhf{}
\fancyhead[L]{\small\sffamily Parity-resolved nuclear mass filters}
\fancyhead[R]{\small\sffamily Technical report \quad 20 December 2026}
\fancyfoot[C]{\thepage}
\renewcommand{\thetable}{\Roman{table}}
\captionsetup{font=small,labelfont=bf}
\setlength{\emergencystretch}{3em}
\setlength{\parindent}{1.2em}
\renewcommand{\topfraction}{.93}\renewcommand{\textfraction}{.05}
\renewcommand{\floatpagefraction}{.70}
'''
s=pre+src[src.index(r'\graphicspath'):]
s=re.sub(r'\\author\{Zhuang Ge\}.*?\\begin\{abstract\}',lambda m:r'''\author{Zhuang Ge\\\small Department of Physics, University of Jyv\"askyl\"a, Finland\\\small\texttt{zhuang.z.ge@jyu.fi}}
\date{19 December 2026}
\maketitle
\begin{abstract}''',s,flags=re.S)
s=s.replace('\\end{abstract}\n\\maketitle','\\end{abstract}')
s=s.replace('figure*}','figure}').replace('table*}','table}').replace('[tb]','[htbp]').replace('[t]','[htbp]')
s=s.replace(r'\begin{tabular}',r'\begin{adjustbox}{max width=\linewidth}\begin{tabular}').replace(r'\end{tabular}',r'\end{tabular}\end{adjustbox}')
s=s.replace(r'\includegraphics[width=',r'\includegraphics[height=.69\textheight,keepaspectratio,width=')
s=s.replace(r'\section{',r'\FloatBarrier\section{')
s=s.replace(r'\begin{document}',r'''\begin{document}
\pagenumbering{roman}
\input{technical_review.tex}
\clearpage
\pagenumbering{arabic}''')
(P/'private_report_current_en.tex').write_text(s)
