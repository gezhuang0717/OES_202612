"""Cross-check outlined plates using Poppler as the original reference and MuPDF as the second viewer."""
import subprocess as sp,fitz,numpy as np
from pathlib import Path
from PIL import Image
from io import BytesIO
from scipy.ndimage import gaussian_filter
for f in sorted(Path('ZH/figures').glob('*.pdf')):
 src=Path('ZH/source_pdf')/f.name
 if not src.exists():src=f
 def pop(path):return np.array(Image.open(BytesIO(sp.check_output(['pdftoppm','-singlefile','-r','144','-png',path],stderr=-3))).convert('RGB')).astype(float)
 a=pop(src);b=pop(f)
 doc=fitz.open(f);p=doc[0].get_pixmap(matrix=fitz.Matrix(2,2))
 c=np.frombuffer(p.samples,np.uint8).reshape(p.height,p.width,3).astype(float)
 h,w=[min(x) for x in zip(a.shape,b.shape,c.shape)][:2]
 A,B,C=[gaussian_filter(q[:h,:w],(1.35,1.35,0)).ravel() for q in (a,b,c)]
 print(f.name,*np.corrcoef([A,B,C])[[0,0,1],[1,2,2]],flush=True)
 assert not sp.run(['pdffonts',f],capture_output=True).stderr
