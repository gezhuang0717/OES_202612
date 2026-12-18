import fitz
from PIL import Image,ImageDraw
for l in ['EN','ZH']:
 doc=fitz.open(l+'/OES_'+l+'.pdf')
 out=Image.new('RGB',(960,220*((len(doc)+5)//6)),'#999999')
 for i,p in enumerate(doc):
  a=p.get_pixmap(matrix=fitz.Matrix(.25,.25))
  out.paste(Image.frombytes('RGB',(a.width,a.height),a.samples),(160*(i%6),220*(i//6)))
 out.save('/tmp/'+l+'.png')
