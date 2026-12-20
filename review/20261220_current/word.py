"""Generate the private report from the current manuscript companions, replacing Fig. 11 only."""
from pathlib import Path
import copy,subprocess as sp,sys,re,io,fitz
from docx import Document
from docx.shared import Pt,Mm,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH as Align
P=Path(__file__).resolve().parent
R=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P.parents[1]
src=R/'Literature/EN'
stem=P/'private_report_current_en'
tex=stem.with_suffix('.tex').read_text()
cap=tex.split('{K90}\n\\caption{')[1].split('\n')[0][:-1].replace(r'~\cite{AME2026b}',' [18]').replace('$--','$–')
md=(src/'OES_EN.md').read_text()
front=(P/'technical_review.md').read_text()
a,b=md.split('\n---\n',1)
b=re.sub(r'^\*\*Figure 11\.\*\* .*$',lambda m:'**Figure 11.** '+cap,b,flags=re.M)
stem.with_suffix('.md').write_text(a+'\n---\n\n'+front.replace('@@','\n---\n')+'\n\n---\n\n# Parity-resolved nuclear mass filters\n\n'+b)
def frommd(t):return Document(io.BytesIO(sp.check_output(['pandoc','-f','markdown','-t','docx'],input=t.encode())))
d=Document(src/'OES_EN.docx')
sec=d.sections[0]
sec.page_width=Mm(216);sec.page_height=Mm(297)
sec.left_margin=sec.right_margin=Mm(17)
sec.top_margin=sec.bottom_margin=Mm(20)
para=next(p for p in d.paragraphs if p.text.startswith('Figure 11.'))
para.clear()
for el in frommd('**Figure 11.** '+cap).paragraphs[0]._p:
 if el.tag!=qn('w:pPr'):para._p.append(copy.deepcopy(el))
shape=d.inline_shapes[10];rel=shape._inline.graphic.graphicData.pic.blipFill.blip.embed
part=d.part.related_parts[rel]
part._blob=fitz.open(P/'figures/K90.pdf')[0].get_pixmap(matrix=fitz.Matrix(2.4,2.4)).tobytes('png')
shape.width=Mm(180);shape.height=Mm(180*6.45/10.4)
oldp=d.paragraphs
for i,breaks in [(426,[7,13]),(434,[11,14]),(436,[6])]:
 m=max(oldp[i]._p.findall('.//'+qn('m:oMath')),key=lambda v:len(''.join(j.text or '' for j in v.iter(qn('m:t')))))
 parts=list(m)
 for start,end in zip([0]+breaks,breaks+[len(parts)]):
  r=OxmlElement('w:r');r.append(OxmlElement('w:br'));m.addprevious(r)
  eq=OxmlElement('m:oMath')
  for node in parts[start:end]:eq.append(copy.deepcopy(node))
  m.addprevious(eq)
 m.getparent().remove(m)
for node in d._element.iter(qn('m:t')):
 if node.text=='\u200b':node.text='\u2009'
d.inline_shapes[13].width=Mm(114)
d.inline_shapes[13].height=Mm(197.4)
for para in d.paragraphs:
 if para._p.xpath('.//w:drawing'):
  para.paragraph_format.keep_with_next=True
  para.alignment=Align.CENTER

# Retain a line for every row of each aligned equation in Word and LibreOffice.
for pp in d.paragraphs:
 para=pp._p
 matrix=para.find('.//'+qn('m:m'))
 if matrix is None or pp.text.strip() or len(para.findall('.//'+qn('m:oMath')))!=1:continue
 for row in matrix.findall(qn('m:mr')):
  q=d.add_paragraph()
  q.alignment=Align.CENTER;q.paragraph_format.space_after=Pt(2)
  eq=OxmlElement('m:oMath')
  for cell in row.findall(qn('m:e')):
   for node in list(cell):
    if node.tag!=qn('m:ePr'):eq.append(copy.deepcopy(node))
  q._p.append(eq);para.addprevious(q._p)
 para.getparent().remove(para)
anchor=d.paragraphs[0]._p
for page in front.split('@@'):
 for p in frommd(page).paragraphs:
  q=d.add_paragraph()
  for el in p._p:
   if el.tag!=qn('w:pPr'):q._p.append(copy.deepcopy(el))
  title=p.style.name.startswith('Heading')
  for run in q.runs:
   run.font.name='Calibri' if title else 'Cambria'
   run.font.size=Pt((17 if p.style.name=='Heading 1' else 12) if title else 10.5)
   if title:run.font.bold=True;run.font.color.rgb=RGBColor(15,65,101)
  pf=q.paragraph_format;pf.space_after=Pt(6);pf.space_before=Pt(2);pf.line_spacing=1.05
  anchor.addprevious(q._p)
 anchor.addprevious(d.add_page_break()._p)
assert len(d.tables)==23 and len(d.inline_shapes)==14
d.core_properties.title='Parity-resolved nuclear mass filters | Private technical report, 20 December 2026'
d.save(stem.with_suffix('.docx'))
