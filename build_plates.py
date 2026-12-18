from PIL import Image,ImageDraw
from pathlib import Path
import re
for l in ['EN','ZH']:
 p=Path('Literature')/l
 names=re.findall(r'\\includegraphics\[.*?\]\{(.*?)\}',(p/f'OES_{l}.tex').read_text())
 assert len(names)==14
 plate=Image.new('RGB',(2080,7*680),'white')
 d=ImageDraw.Draw(plate)
 for i,n in enumerate(names):
  im=Image.open(p/'figures'/(n+'.png')).convert('RGB')
  im.thumbnail((980,592))
  x,y=i%2*1040,i//2*680
  d.text((x+44,y+18),f'{l}   /   {i+1:02}',fill='#273e56',font_size=25)
  d.line((x+44,y+53,x+990,y+53),fill='#c3ced7',width=2)
  plate.paste(im,(x+(1040-im.width)//2,y+67+(592-im.height)//2))
 plate.save(f'Literature/plates_{l}.jpg',quality=92)
