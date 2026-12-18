"""Locate every rendered plate by pixel correlation with its standalone vector PDF."""
from pathlib import Path
import fitz,re,sys
import numpy as np
from scipy.signal import fftconvolve
from scipy.ndimage import gaussian_filter
from PIL import Image,ImageOps,ImageDraw
root=Path(sys.argv[1] if len(sys.argv)>1 else 'ZH')
doc=fitz.open(root/'OES_ZH.pdf')
names=re.findall(r'\\includegraphics\[.*?\]\{(.*?)\}',(root/'OES_ZH.tex').read_text())
assert len(names)==14
sheet=Image.new('RGB',(1080,5*290),'white')
def pixels(page,scale):
 p=page.get_pixmap(matrix=fitz.Matrix(scale,scale),colorspace=fitz.csGRAY)
 return gaussian_filter(1.-np.frombuffer(p.samples,np.uint8).reshape(p.height,p.width)/255.,1.4)
idx=0
for page in doc:
 for ref,name,parent,box in page.get_xobjects():
  if parent:continue
  block=page.read_contents().split(('/'+name+' Do').encode())[0]
  scales=re.findall(rb'q ([-.0-9]+) 0 0 [0-9.]+ [-0-9.]+ [-0-9.]+ cm',block)
  scale=float(scales[-2])
  fig=fitz.open(root/'figures'/(names[idx]+'.pdf'))
  q=pixels(fig[0],scale*1.6);a=pixels(page,1.6)
  h,w=q.shape
  corr=fftconvolve(a,q[::-1,::-1],mode='valid')
  y,x=np.unravel_index(corr.argmax(),corr.shape)
  score=np.corrcoef(q.ravel(),a[y:y+h,x:x+w].ravel())[0,1]
  print(idx+1,names[idx],page.number+1,x,y,w,h,round(score,4),flush=True)
  assert min(x,y,a.shape[1]-x-w,a.shape[0]-y-h)>10 and score>.93
  p=page.get_pixmap(matrix=fitz.Matrix(1.6,1.6))
  img=Image.frombytes('RGB',(p.width,p.height),p.samples).crop((x,y,x+w,y+h))
  img.thumbnail((350,260));xx=360*(idx%3);yy=290*(idx//3)
  sheet.paste(img,(xx+(360-img.width)//2,yy+22));ImageDraw.Draw(sheet).text((xx+15,yy+4),str(idx+1)+'   '+names[idx],fill='black')
  idx+=1
assert idx==14
sheet.save('plates_ZH.jpg',quality=95)
