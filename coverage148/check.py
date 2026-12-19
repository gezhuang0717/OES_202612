"""Run in this directory with PyMuPDF and openpyxl. Supply original PDF files as 17.pdf,18.pdf,19.pdf in source/ or pass directory as first argument."""
import csv,sys,re,subprocess,hashlib
from pathlib import Path
import fitz
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill
src=Path(sys.argv[1] if len(sys.argv)>1 else 'source')
data=next(p/'LD2026/input' for p in [Path('../work'),Path('..'),Path('../restored'),Path('../../..')] if (p/'LD2026/input').exists())
doc=fitz.open(src/'17.pdf');p=doc[19];a=p.get_drawings()
vertical=sorted({round(x['rect'].x0,3) for x in a if x['rect'].height>220 and x['rect'].width<.01})
horizontal=sorted({round(x['rect'].y0,3) for x in a if 338<x['rect'].width<340 and x['rect'].height<.01},reverse=True)
print(vertical,horizontal)
red=[r['rect'] for r in a if r['color']==(1.,0.,0.) and r['type']=='s' and 2.1<r['rect'].width<2.3]
def read(y):
 return {(int(r[9:14]),int(r[4:9])):r for r in (data/f'mass_1.mas{y}').read_bytes().splitlines()[36:] if r.strip()}
old,new=read(20),read(26)
add={k for k,r in new.items() if b'#' not in r[28:54] and (k not in old or b'#' in old[k][28:54])}
grid={}
for r in red:
 n=((r.x0+r.x1)/2-124.076)/1.86325;z=(325.217-(r.y0+r.y1)/2)/1.86224
 assert abs(n-round(n))<.01 and abs(z-round(z))<.01
 grid[round(z),round(n)]=[round(n,5),round(z,5)]
assert len(red)==148 and set(grid)==add
nub={int(r[4:7]):{} for r in (data/'nubase_1.mas26').read_text().splitlines() if not r.startswith('#') and r.strip()}
for r in (data/'nubase_1.mas26').read_text().splitlines():
 if not r.startswith('#') and r.strip() and r[7]=='0':nub[int(r[4:7])][int(r[:3])]=r
def pages(n):
 s=subprocess.check_output(['pdftotext','-layout',src/f'{n}.pdf','-']).decode().replace('−','-')
 return [(i,x) for i,t in enumerate(s.split('\f'),1) for x in t.splitlines()]
P=pages(18);Q=pages(19)
rows=[]
for z,n in sorted(add):
 r=new[z,n];A=z+n;e=r[20:23].decode().strip();name=str(A)+e;b=nub[z][A];v=float(b[18:31]);u=float(b[31:42])
 m=[(i,x) for i,x in P if e in x and re.match(fr'^\s*{n}\s+{z}\s+(?:{A}\s+)?{e}\s+',x)]
 q=[(i,x) for j,(i,x) in enumerate(Q) if e in x and re.match(fr'^\s*(?:{A}\s*)?{e}\s+(?=-?[0-9])',x) and (Q[j-1][1].strip()==str(A) or x.strip().startswith(str(A)))]
 def values(t):
  if not t:return []
  x=re.split(fr'{e}\s+',t[0][1],maxsplit=1)[1]
  return re.findall(r'(?<!\S)-?\d+(?:\.\d+)?(?=\s|$)',x)[:2]
 if len(m)!=1 or len(q)!=1 or values(m)!=values(q) or list(map(float,values(m)))!=[v,u]:print(name,len(m),len(q),values(m),values(q),v,u)
 rows.append((name,z,n,m,q,v,u))
urls={17: 'https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120002.pdf', 18: 'https://amdc.impcas.ac.cn/masstables/Ame2026/Huang_2026_Chinese_Phys._C_50_120003.pdf', 19: 'https://amdc.impcas.ac.cn/masstables/Ame2026/Kondev_2026_Chinese_Phys._C_50_120001.pdf'}
def link(i,page):return urls[i]+f"#page={page}"
D=[]
for name,z,n,m,q,v,u in rows:
 e=new[z,n][20:23].decode().strip()
 assert len(m)==len(q)==1 and list(map(float,values(m)))==list(map(float,values(q)))==[v,u],name
 k=z,n;r=new[k];o=old.get(k);b=nub[z][z+n]
 def field(row,i,j):return float(row[i:j].replace(b'#',b'.')) if row else None
 x=field(r,28,42);dx=field(r,42,54)
 D.append(dict(Nuclide=name,Z=z,N=n,A=z+n,AME20='estimated' if o else 'absent',ME20_keV=field(o,28,42),u20_keV=field(o,42,54),ME26_keV=x,u26_keV=dx,Fig2_N=grid[k][0],Fig2_Z=grid[k][1],PartI='red circle',PartII_ME=v,PartII_u=u,NUBASE_ME=float(values(q)[0]),NUBASE_u=float(values(q)[1]),spin_parity=b[88:102].strip(),LD_fit=min(k)>=8,common_models=min(k)>=8 and k!=(8,20),PartI_link=link(17,20),PartII_link=link(18,m[0][0]),NUBASE_link=link(19,q[0][0]),status='matched'))
assert sum(r['LD_fit'] for r in D)==146 and sum(r['common_models'] for r in D)==145
with open('AME148.csv','w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=D[0]);w.writeheader();w.writerows(D)
wb=Workbook();ws=wb.active;ws.title='148 ground states';ws.append(list(D[0]))
for r in D:ws.append(list(r.values()))
ws.auto_filter.ref=ws.dimensions;ws.freeze_panes='E2'
for c in ws[1]:
 ws.column_dimensions[c.column_letter].width=19 if c.column>4 else 12
 c.fill=PatternFill('solid',fgColor='183D60');c.font=Font(color='FFFFFF',bold=True)
for row in list(ws.rows)[1:]:
 for c in row:
  if str(c.value).startswith('https:'):c.hyperlink=c.value;c.value='PDF p. '+c.value.split('=')[-1];c.style='Hyperlink'
  elif c.column==5 and c.value=='absent':c.fill=PatternFill('solid',fgColor='FFEABC')
ws=wb.create_sheet('Counts');ws.column_dimensions['A'].width=66;ws.column_dimensions['B'].width=16
for desc,num in [('Part I prose p. 21',142),('Part I Fig. 2 red markers, excluding legend',len(grid)),('AME2020 estimated',sum(x['AME20']=='estimated' for x in D)),('AME2020 absent',sum(x['AME20']=='absent' for x in D)),('Part II and NUBASE2026 agree at published precision',len(D)),('N,Z >= 8 (exclude 9N and 18Mg)',146),('Common coverage (also exclude 28O)',145),('Table additions missing from figure',len(add-set(grid))),('Figure markers missing from table additions',len(set(grid)-add))]:ws.append([desc,num])
wb.save('AME148.xlsx')
print('PASS',len(D),len(add-set(grid)),len(set(grid)-add))
from openpyxl import load_workbook
sheet=load_workbook('AME148.xlsx').worksheets[0]
assert sheet.max_row==149
for n,r in enumerate(D,2):
 for i,v in enumerate(r.values(),1):
  if str(v).startswith('https:'):assert sheet.cell(n,i).hyperlink.target==v
print('Verified all 444 workbook link targets against source page references')
