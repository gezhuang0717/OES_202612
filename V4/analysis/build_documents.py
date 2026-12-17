"""Generate Markdown companions, HTML, Word, TeX and APS clean source.
Run from root with Python 3.12 and pandoc 3.1+; compile APS TeX via tectonic.
"""
from pathlib import Path
import subprocess as sp,re,shutil,os
root=Path(__file__).resolve().parents[2];V=root/'V4'
def run(cmd,cwd):
    print(' '.join(map(str,cmd)),flush=True);sp.run(list(map(str,cmd)),cwd=cwd,check=True)
def formats(p,lang,aps=False):
    d=p.parent;name=p.stem
    run(['pandoc',p.name,'--standalone','--mathml','--embed-resources','-t','html5','-o',name+'.html'],d)
    run(['pandoc',p.name,'-o',name+'.docx'],d)
    # Word default East Asian font via OOXML style; no app-specific dependency.
    from zipfile import ZipFile,ZIP_DEFLATED
    from lxml import etree
    doc=d/(name+'.docx');tmp=doc.with_suffix('.tmp')
    if lang=='ZH':
        W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
        with ZipFile(doc) as zi,ZipFile(tmp,'w',ZIP_DEFLATED) as zo:
            for info in zi.infolist():
                data=zi.read(info.filename)
                if info.filename=='word/styles.xml':
                    t=etree.fromstring(data)
                    for x in t.iter(W+'rFonts'):x.set(W+'eastAsia','Noto Serif CJK SC')
                    data=etree.tostring(t,encoding='UTF-8',xml_declaration=True,standalone=True)
                zo.writestr(info,data)
        tmp.replace(doc)
    if not aps:
        run(['pandoc',p.name,'--standalone','-t','latex','-V','geometry:margin=25mm','-V','fontsize=11pt','-V','mainfont=Latin Modern Roman','-V','CJKmainfont=Noto Serif CJK SC','-o',name+'.tex'],d)
        return
    md=p.read_text()
    metadata=md.split('---',2)[1]
    title=re.search(r'title: "(.*?)"',metadata).group(1)
    body=md.split('---',2)[2].strip()
    a=re.search(r'^## (?:Abstract|摘要)\s*\n(.*?)\n## ',body,re.M|re.S)
    abstract=a.group(1).strip()
    body=body[a.end()-3:] # start exact ## next heading (space)
    # Replace headings with first-level and remove manually numbered section prefix (REVTeX counts).
    body=re.sub(r'^## (?:[IVX]+\. |[一二三四五六七八九十]+、)?', '# ',body,flags=re.M)
    refhead='References' if lang=='EN' else '参考文献'
    main,refs=body.split('# '+refhead,1)
    # Real citations; preserve numeric range syntax and cite every entry in range.
    def cite(m):
        txt=m.group(1).replace('–','-');keys=[]
        for token in txt.split(','):
            token=token.strip()
            if '-' in token:
                a,b=map(int,token.split('-'));keys.extend(range(a,b+1))
            else:keys.append(int(token))
        return '\\cite{'+','.join('r'+str(k) for k in keys)+'}'
    main=re.sub(r'\[([0-9]+(?:[–,-]\s*[0-9]+)*)\](?!\()',cite,main)
    # use PDF figures in LaTeX (vector); Pandoc figure floats become full-width.
    main=main.replace('.png)', '.pdf)')
    convert=lambda x:sp.check_output(['pandoc','-f','markdown+raw_tex','-t','latex','--wrap=none'],input=x.encode(),cwd=d).decode()
    tex=convert(main);abs_tex=convert(abstract)
    tex=tex.replace('height=\\textheight','keepaspectratio')
    for old,new in [('\\[D(N)=m(N-1)-2m(N)+m(N+1),\\qquad \\Delta_3(N)=\\tfrac{s}{2} D(N).\\]', '\\[\\begin{aligned}D(N)&=m(N-1)-2m(N)+m(N+1),\\\\ \\Delta_3(N)&=\\tfrac{s}{2} D(N).\\end{aligned}\\]'), ('\\[R(N)=\\tfrac12[D(N)-D(N-2)],\\qquad r(N)=sR(N)=\\Delta_3(N)-\\Delta_3(N-2).\\]', '\\[\\begin{aligned}R(N)&=\\tfrac12[D(N)-D(N-2)],\\\\ r(N)&=sR(N)=\\Delta_3(N)-\\Delta_3(N-2).\\end{aligned}\\]'), ('\\[\\delta V_{pn}(Z,N)=-\\tfrac14[m(Z,N)-m(Z,N-2)-m(Z-2,N)+m(Z-2,N-2)].\\]', '\\[\\begin{aligned}\\delta V_{pn}(Z,N)=-\\tfrac14\\big[&m(Z,N)-m(Z,N-2)\\\\ &-m(Z-2,N)+m(Z-2,N-2)\\big].\\end{aligned}\\]')]: tex=tex.replace(old,new)
    tex=tex.replace('\\begin{figure}','\\begin{figure*}').replace('\\end{figure}','\\end{figure*}').replace('\\begin{figure}[','\\begin{figure*}[')
    # Pandoc emits tightlist and pandocbounded, define if needed.
    pre=r'''\documentclass[aps,prc,reprint,amsmath,amssymb,10pt,longbibliography]{revtex4-2}
\usepackage{graphicx}
\usepackage{hyperref}
\newcommand{\tightlist}{\setlength{\itemsep}{0pt}\setlength{\parskip}{0pt}}
\providecommand{\pandocbounded}[1]{#1}
'''
    if lang=='ZH':pre+=r'''\usepackage{fontspec}
\usepackage{xeCJK}
\setCJKmainfont{Noto Serif CJK SC}
'''
    pre+=r'''\begin{document}
\title{'''+title+'}\n'+r'\author{'+('Zhuang Ge' if lang=='EN' else '葛壮（Zhuang Ge）')+'}\n'+r'\affiliation{Department of Physics, University of Jyväskylä, P.O. Box 35, FI-40014 Jyväskylä, Finland}'+'\n'+r'\begin{abstract}'+'\n'+abs_tex+r'\end{abstract}'+'\n'+r'\maketitle'+'\n'
    bib=r'\begin{thebibliography}{15}'+'\n'
    entries={m[1]:m[2] for m in re.finditer(r'^\[(\d+)\] (.+)$',refs,re.M)}
    order=list(dict.fromkeys(k[1:] for citation in re.findall(r'\\cite\{([^}]+)\}',tex) for k in citation.split(',')))
    for key in order+sorted(set(entries)-set(order),key=int):
        bib+=r'\bibitem{r'+key+'} '+convert(entries[key]).strip()+'\n'
    bib+=r'\end{thebibliography}'+'\n'+r'\end{document}'+'\n'
    (d/(name+'.tex')).write_text(pre+tex+'\n'+bib)
for lang in ['EN','ZH']:
    p=V/lang/'paper'/f'OES_V4_{lang}.md'
    formats(p,lang)
    dest=V/lang/'APS_submission'/f'OES_V4_APS_clean_{lang}.md'
    shutil.copyfile(p,dest)
    formats(dest,lang,True)
    p=V/lang/'revision_report'/f'V4_revision_AND_supplement_{lang}.md'
    formats(p,lang)
    formats(V/lang/'APS_submission'/'supplement'/f'OES_V4_Supplement_{lang}.md',lang)
# Historical independent review multi-format companions.
p=root/'review/20261217_v3_independent_audit/CRITICAL_REFEREE_REPORT.md'
formats(p,'EN')
