from pathlib import Path
import fitz,numpy as np
mass=Path('mass_1.mas26')
if not mass.exists():mass=Path('../LD2026/input/mass_1.mas26')
m={(int(r[9:14]),int(r[4:9])):float(r[28:42]) for r in mass.read_bytes().splitlines()[36:] if r.strip() and b'#' not in r[28:54]}
def D(z,n):return (-1)**n*(m[z,n-1]-2*m[z,n]+m[z,n+1])/2
def contrast(z,n):return D(z,n)-(D(z-1,n)+D(z+1,n))/2
for lang,x,y,h in [('EN',255.706,296.857,.87655),('ZH',254.55,299.53,.8966)]:
 doc=fitz.open(lang+'/figures/fig2_maps_neutron.pdf')
 p=doc[0];pix=p.get_pixmap(matrix=fitz.Matrix(6,6))
 res=[]
 for z,n in m:
  try:
   c=contrast(z,n);a=c-contrast(z,n-2)
  except KeyError:continue
  if z<8 or n in (8,20,28,50,82,126) or z in (8,20,28,50,82):continue
  red,g,blue=pix.pixel(int((x+n*h)*6),int((y-z*h)*6))
  res.append([red-blue,np.clip(a,-400,400),np.clip(c,-400,400)])
 print(lang,len(res),np.corrcoef(np.array(res).T)[0])
