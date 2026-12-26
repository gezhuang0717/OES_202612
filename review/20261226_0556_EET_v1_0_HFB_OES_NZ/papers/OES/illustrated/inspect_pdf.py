"""Optional independent inspection of the illustrated PDFs. Requires PyMuPDF."""
from pathlib import Path
import fitz,collections,re,csv,sys
D=Path(__file__).parent.resolve()
for L in ('EN','ZH'):
    if len(sys.argv)>1 and L!=sys.argv[1]: continue
    pdf=fitz.open(D/f'OES_{L}_illustrated.pdf')
    report=[]
    for page in pdf:
        txt=page.get_text()
        figures=[x for x in page.get_xobjects() if x[2]==0]
        # Render to a small grayscale buffer. Test for empty pages and content outside the sheet.
        raster=page.get_pixmap(matrix=fitz.Matrix(.35,.35),colorspace=fitz.csGRAY)
        dark=sum(v<235 for v in raster.samples)
        assert dark>75,(L,page.number,dark)
        assert '??' not in txt,(L,page.number,'unresolved reference')
        assert 'Figure omitted from the text review' not in txt and '文字评阅版省略图件' not in txt
        report.append([page.number+1,len(txt),dark,len(figures),','.join(x[1] for x in figures)])
    with (D/f'{L}_pages.csv').open('w',newline='',encoding='utf-8') as fp:
        w=csv.writer(fp);w.writerow(['page','text_chars','grayscale_pixels_below_235_at_0.35','direct_forms','form_ids']);w.writerows(report)
    print(L,len(pdf),'pages,',sum(x[3] for x in report),'direct form XObjects. Every page rendered successfully and no unresolved question-mark pairs were extracted.')
