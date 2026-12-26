"""Inspect all three delivered redlines. Requires PyMuPDF."""
from pathlib import Path
import fitz
for p in sorted(Path(__file__).parent.resolve().glob('??/OES_*.pdf')):
    d=fitz.open(p)
    title=d[0].get_text().replace(' ','').replace('\n','')
    title_ok=('Reviewof26December2026' in title or '2026年12月26日审阅稿' in title)
    print(p.name,len(d),'pages. Dated review legend correct',title_ok)
    assert title_ok,title[:260]
    forms=0
    for page in d:
        forms+=sum(o[2]==0 for o in page.get_xobjects())
        text=page.get_text()
        assert '??' not in text and 'Figure omitted' not in text and '文字评阅版省略图件' not in text
        px=page.get_pixmap(matrix=fitz.Matrix(.35,.35),colorspace=fitz.csGRAY)
        assert sum(v<235 for v in px.samples)>75
    print(forms,'direct forms. No empty pages, unresolved reference markers or omitted-figure placeholders.')
    assert forms==48
