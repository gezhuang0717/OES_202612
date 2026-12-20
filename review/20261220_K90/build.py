"""Rebuild full English reports with the original v3 material preserved."""
from pathlib import Path
import subprocess as sp,sys,re,shutil,copy,os
from docx import Document
from docx.shared import Pt,Inches,RGBColor
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
from tempfile import TemporaryDirectory
import fitz
P=Path(__file__).resolve().parent
src=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P.parents[1]/'history/drive_originals_20261217/OES_v3_EN'
os.chdir(P)
def convert(s,fmt):
 return sp.check_output(['pandoc','-f','markdown','-t',fmt,'--wrap=none'],input=s.encode())
for folder,stem,front in [('factcheck','factcheck_report_v3_en','facts'),('private_report','private_report_v3_en','technical')]:
 old=src/folder/stem
 pages=(P/(front+'.md')).read_text().split('@@')
 md=old.with_suffix('.md').read_text()
 md=md.replace('is the step-one difference of the','is half the one-step difference of the').replace('min|z|',r'min$\lvert z\rvert$')
 a,b=md.split('\n---\n',1)
 b=b.replace('](./fig','](./figures/fig').replace('](./figures/figures2020/','](./figures2020/')
 Path(stem+'.md').write_text(a+'\n---\n'+'\n'.join(pages).replace('@FIG','![Figure 11 with explicit cell centres](K90_centres.png)')+'\n\n---\n\n'+b)
 tex=old.with_suffix('.tex').read_text()
 tex=re.sub(r'  \\ifXeTeX\s+\\usepackage\{xeCJK\}.*?\\fi','',tex,flags=re.S)
 tex=tex.replace(r'https://jyx.jyu.fi/jyx/Record/jyx\_123456789\_65448',r'\url{https://jyx.jyu.fi/jyx/Record/jyx_123456789_65448}')
 tex=tex.replace('is the step-one difference of the','is half the one-step difference of the')
 if folder=='factcheck':
  tex=tex.replace('5 consensus windows above min & z & = 2,\nall straddling closures',r'5 consensus windows above $\min |z|=2$, all straddling closures & Maximum $\min |z|=2.63$. Windows (axis, $Z$, start) are $(n,20,27)$, $(n,21,27)$, $(p,30,30)$, $(n,37,50)$ and $(n,20,29)$. & B7')
  tex=tex.replace(r'compare\_editions',r'compare\_\allowbreak{}editions').replace('ME(1H)=',r'ME(1H)=\allowbreak{}').replace(',C=',r',\allowbreak{}C=')
  tex=tex.replace('\nFigure\n', '\nFig.\n').replace('\nWay\n','\n'+r'{\footnotesize Way}'+'\n')
 heads=[]
 for page in pages:
  c=convert(page,'latex').decode()
  c=re.sub(r'\\(?:sub)?section\{([^{}]+)\}.*',lambda m: (r'\par\medskip{\sffamily\bfseries\color{auditink}'+(r'\Large ' if m[0].startswith(r'\section') else r'\normalsize ')+m[1]+r'\par}\smallskip'),c)
  c=c.replace('@FIG',r'\begin{center}\includegraphics[width=.98\linewidth]{K90_centres.pdf}\end{center}')
  heads.append(c)
 intro=r'''\usepackage{graphicx}
\definecolor{auditink}{RGB}{15,65,101}
\begin{document}
\pagenumbering{roman}
\begingroup
\pagestyle{plain}
\setlength{\parindent}{0pt}\setlength{\parskip}{4pt}
\fontsize{10.5}{13.5}\selectfont
'''+ '\n\\clearpage\n'.join(heads)+r'''
\clearpage\endgroup
\pagenumbering{arabic}
'''
 tex=tex.replace(r'\begin{document}',intro)
 Path(stem+'.tex').write_text(tex)
 # Retain all original Word equations, drawings, tables and relationships.
 d=Document(old.with_suffix('.docx'))
 anchor=d.paragraphs[0]._p
 with TemporaryDirectory() as work:
  pix=fitz.open('K90_centres.pdf')[0].get_pixmap(matrix=fitz.Matrix(2,2))
  pic=Path(work)/'plate.png';pix.save(str(pic))
  for page in pages:
   tmp=Path(work)/'page.docx';tmp.write_bytes(convert(page,'docx'))
   for p in Document(tmp).paragraphs:
    q=d.add_paragraph()
    if p.text=='@FIG':
     q.add_run().add_picture(str(pic),width=Inches(6.0))
     q.alignment=WD_ALIGN_PARAGRAPH.CENTER
    else:
     title=p.style.name.startswith('Heading')
     for child in list(p._p):
      if child.tag!=qn('w:pPr'):q._p.append(copy.deepcopy(child))
     for r in q.runs:
      r.font.name='Calibri' if title else 'Cambria'
      r.font.size=Pt((17 if p.style.name=='Heading 1' else 12) if title else 10.5)
      if title:r.font.bold=True;r.font.color.rgb=RGBColor(15,65,101)
    pf=q.paragraph_format;pf.space_after=Pt(5);pf.space_before=Pt(1);pf.line_spacing=1.04
    anchor.addprevious(q._p)
   anchor.addprevious(d.add_page_break()._p)
 if folder=='factcheck':
  row=d.tables[4].rows[-1]
  assert 'consensus windows' in row.cells[0].text
  for c,v in zip(row.cells,['5 consensus windows above min |z| = 2, all straddling closures','Maximum min |z| = 2.63. Windows (axis, Z, start) are (n,20,27), (n,21,27), (p,30,30), (n,37,50) and (n,20,29).','B7']):c.text=v
 else:
  from docx.oxml import OxmlElement
  oldp=d.paragraphs[-len(Document(old.with_suffix('.docx')).paragraphs):]
  for para in oldp:
   for run in para.runs:
    if 'is the step-one difference of the' in run.text:run.text=run.text.replace('is the step-one difference of the','is half the one-step difference of the')
  # LibreOffice collapses several Pandoc equation arrays. Keep the same math
  # elements in separate editable lines, including the original equation tags.
  for i in [37,41,54,62,66,70,82,88,126,265]:
   para=oldp[i]._p
   matrix=para.find('.//'+qn('m:m'))
   for row in matrix.findall(qn('m:mr')):
    q=d.add_paragraph()
    q.alignment=WD_ALIGN_PARAGRAPH.CENTER
    q.paragraph_format.space_after=Pt(1)
    eq=OxmlElement('m:oMath')
    for cell in row.findall(qn('m:e')):
     for node in list(cell):
      if node.tag!=qn('m:ePr'):eq.append(copy.deepcopy(node))
    q._p.append(eq)
    para.addprevious(q._p)
   para.getparent().remove(para)
  for i,breaks in [(272,[7,13]),(280,[11,14]),(282,[6])]:
   m=max(oldp[i]._p.findall('.//'+qn('m:oMath')),key=lambda v:len(''.join(j.text or '' for j in v.iter(qn('m:t')))))
   parts=list(m)
   for start,end in zip([0]+breaks,breaks+[len(parts)]):
    r=OxmlElement('w:r');r.append(OxmlElement('w:br'));m.addprevious(r)
    eq=OxmlElement('m:oMath')
    for node in parts[start:end]:eq.append(copy.deepcopy(node))
    m.addprevious(eq)
   m.getparent().remove(m)
 d.save(stem+'.docx')
