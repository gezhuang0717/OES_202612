"""Usage: python compare.py PATH_TO_PREVIOUS_ROOT. Both roots contain Literature."""
import sys
from pathlib import Path
import fitz,numpy as np,csv,re
from PIL import Image,ImageChops
with open('logs/figure_comparison.csv','w') as f:
 w=csv.writer(f);w.writerow(['edition','figure','file','old_size_pt','new_size_pt','mean_absolute_RGB_change_144dpi','changed_pixel_fraction','PNG_identical_pixels'])
 for l in ['EN','ZH']:
  names=re.findall(r'\\includegraphics\[.*?\]\{(.*?)\}',Path('Literature/'+l+'/OES_'+l+'.tex').read_text())
  for i,n in enumerate(names,1):
   fs=[Path(r+'/Literature/'+l+'/figures/'+n) for r in [sys.argv[1],'.']]
   def get(p):
    doc=fitz.open(p.with_suffix('.pdf'));pix=doc[0].get_pixmap(matrix=fitz.Matrix(2,2))
    return Image.frombytes('RGB',(pix.width,pix.height),pix.samples),str(tuple(round(v,2) for v in doc[0].rect[2:]))
   (a,x),(b,y)=map(get,fs)
   d=np.asarray(ImageChops.difference(a,b.resize(a.size)))
   p,q=[Image.open(z.with_suffix('.png')).convert('RGB') for z in fs]
   same=p.size==q.size and not ImageChops.difference(p,q).getbbox()
   w.writerow([l,i,n,x,y,d.mean(),np.mean(d.max(2)>0),same])
   print(l,i,round(d.mean(),3),same,'' if x==y else (x,y))
