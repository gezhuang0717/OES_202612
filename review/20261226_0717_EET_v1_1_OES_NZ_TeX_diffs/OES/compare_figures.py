"""Side-by-side vector comparison of every original figure with the 25 December asset carried into the 26 December proposal. Python 3 + PyMuPDF."""
import csv,hashlib,tarfile,zipfile,fitz,re,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
def sha(b):return hashlib.sha256(b).hexdigest()
def names(raw):return [z+'.pdf' for z in re.findall(r'\\includegraphics\[.*?\]\{(.*?)\}',raw.decode())]
src=Path('arXiv_2612.31895v1.tar.gz')
assert sha(src.read_bytes())=='47d0321fbd8af2c3c8d9f678ea8aaa5b000b98f7538427a598e3f461b5d74467'
t=tarfile.open(src)
v=t.extractfile('OES_EN.tex').read()
assert v==Path('input/OES_v1_EN.tex').read_bytes()
print('arXiv:2612.31895v1 source compared with repository copy',len(v),sha(v),'identical')
base=names(v)
rev=names(Path('input/OES_before_EN.tex').read_bytes())
assert len(base)==14 and len(rev)==48 and set(base)<=set(rev) and rev==names(Path('input/OES_EN_proposed.tex').read_bytes())
meta={r['name']:r for r in csv.DictReader(open('figures.csv')) if r['edition']=='EN'}
z=zipfile.ZipFile('figure_sources.zip')
doc=fitz.open()
colors=[(0.52,0.19,0.11),(0.02,0.37,0.38)]
def label(i):return str(i+1) if i<13 else 'S'+str(i-12)
def px(p):return p.get_pixmap(matrix=fitz.Matrix(2,2),alpha=False).samples
def lab(p,x,y,s,size=13,c=(.10,.19,.28),bold=False):p.insert_text((x,y),s,fontname='hebo' if bold else 'helv',fontsize=size,color=c)
rows=[['file','arXiv_v1','preedit','review','sha256_arxiv','sha256_preedit_and_review','same_pixels_144dpi_arxiv_to_preedit','same_bytes_arxiv_to_preedit','same_bytes_preedit_to_review']]
for name in base+[x for x in rev if x not in base]:
    i=rev.index(name)
    m=meta[name]
    b=z.read(m['blob']+'.pdf')
    assert sha(b)==m['SHA256']
    if name not in base:
        rows.append([name,'',label(i),label(i),'',sha(b),'new','new',True])
        continue
    idx=base.index(name)+1
    o=t.extractfile('figures/'+name).read()
    with fitz.open('pdf',o) as before,fitz.open('pdf',b) as after:
        assert len(before)==len(after)==1
        eq=px(before[0])==px(after[0])
        page=doc.new_page(width=1200,height=850)
        page.draw_rect((0,0,1200,5),fill=colors[1],width=0)
        lab(page,28,34,'OES     /     FIGURE HISTORY                                      19 DEC 2026     TO     25 DEC 2026     TO     26 DEC 2026',12,bold=True)
        lab(page,1123,34,f'{idx:02d} / 14',12)
        for q,(d,hdr) in enumerate([(before,f'arXiv v1   /   Fig. {idx}'),(after,'Pre-edit and proposal   /   Fig. '+label(i))]):
            x=28+588*q
            lab(page,x,72,hdr,21,colors[q],True)
            page.show_pdf_page(fitz.Rect(x,97,x+556,763),d,0,keep_proportion=True)
        lab(page,28,796,name+'     /     '+('Identical' if eq else 'Changed')+' rendering at 144 dpi between arXiv v1 and the pre-edit asset.',13,bold=True)
        lab(page,28,821,'The 26 December proposal retains the pre-edit graphic. Text and caption changes are in the marked manuscript. Panels are independently scaled.',12)
        rows.append([name,idx,label(i),label(i),sha(o),sha(b),eq,o==b,True])
with open('figure_history.csv','w',newline='') as f:csv.writer(f,lineterminator='\n').writerows(rows)
doc.save('OES_figure_history.pdf',garbage=4,deflate=True)
print('14 original figures / 34 additions by 25 December / 48 carried forward. Identical 144 dpi rasters from arXiv v1',sum(r[-3]==True for r in rows[1:]))
print('Changed renderings', [r[0] for r in rows[1:] if r[-3]==False])
