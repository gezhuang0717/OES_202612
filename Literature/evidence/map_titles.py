"""Reproduce Fig. 3 vector headings from the parent revision, Python 3.12 with PyMuPDF and numpy.
Save the two previous figure PDFs as EN.base.pdf and ZH.base.pdf in the supplied directory."""
import sys,fitz,numpy as np
from pathlib import Path
for l in ['EN','ZH']:
    Path(sys.argv[1]+'/CJK.ttf').write_bytes(fitz.Font('china-s').buffer)
    src=Path(sys.argv[1])/(l+'.base.pdf')
    dest=Path(l)/'figures/fig2_maps_neutron.pdf'
    doc=fitz.open(src)
    p=doc[0]
    en=l=='EN'
    titles=['Shell-gap half-difference','Change in OES contrast'] if en else ['双中子壳隙半差','奇偶交错对比量的变化']
    def raster(pg):
        pix=pg.get_pixmap(matrix=fitz.Matrix(4,4))
        return np.frombuffer(pix.samples,dtype=np.uint8).reshape((pix.height,pix.width,3)).copy()
    old=raster(p)
    pos=[(267.7,10.6),(268,187.0)] if en else [(266.5,11.4),(266.5,187.5)]
    for x,y in pos:
        p.add_redact_annot(fitz.Rect(x,y-8,380,y+2.7),fill=(1,1,1),cross_out=False)
    p.apply_redactions(images=0,graphics=1)
    for (x,y),title in zip(pos,titles):
        p.insert_text((x+.7,y),title,fontsize=7.8,fontname='Heading',fontfile='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf' if en else sys.argv[1]+'/CJK.ttf')
    doc.subset_fonts()
    doc.save(dest,garbage=4,deflate=True)
    test=fitz.open(dest)
    new=raster(test[0])
    diff=np.any(old!=new,axis=2)
    for x,y in pos:diff[int((y-9)*4):int((y+3.5)*4),int((x-1)*4):381*4]=False
    print(l,'changed pixels outside headings',diff.sum())
    assert not diff.any()
