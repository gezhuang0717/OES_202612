"""Three independent consistency checks. Run under Literature with the matching ZIPs in ../downloads."""
import csv,re,zipfile,subprocess,io,unicodedata
from pathlib import Path
import fitz
from PIL import Image,ImageOps
from xml.etree import ElementTree as ET
def keys(s,what):return re.findall(what,s,re.S)
captions=[]
for l in ['EN','ZH']:
 p=Path(l)/('OES_'+l)
 s=p.with_suffix('.tex').read_text()
 pdf=fitz.open(p.with_suffix('.pdf'))
 full=unicodedata.normalize('NFKC',' '.join(' '.join(x.get_text().split()) for x in pdf))
 if l=='EN':
  assert not re.search(r'\b(we|our|ours|us)\b|away from closures',s,re.I)
  assert 'This evolution is quantified' in full and 'Away from shell closures' in full
 else: assert '我们' not in s
 assert not re.findall(r'\?\?|\ufffd',full)
 print(l,'1. Complete text scanned for unresolved placeholders and first-person wording')
 floats=keys(s,r'\\begin\{(?:figure|table)\*?\}(.*?)\\end\{(?:figure|table)\*?\}')
 assert len(floats)==37
 caps=[]
 for body in floats:
  assert body.count(r'\caption{')==1
  cap=body.split(r'\caption{')[1].split(r'\label{')[0]
  caps.append((re.findall(r'\\label\{([^}]+)\}',body)[0],re.findall(r'\d+(?:\.\d+)?',cap)))
 captions.append(caps)
 names=keys(s,r'\\includegraphics\[.*?\]\{([^}]+)\}')
 assert len(names)==len(set(names))==14
 for name in names:
  f=fitz.open(Path(l)/'figures'/(name+'.pdf'))
  assert len(f)==1
  pix=f[0].get_pixmap(matrix=fitz.Matrix(.65,.65))
  assert len(set(pix.samples))>30
 print(l,'2. 37 captions linked, 14 distinct single-page graphics rendered')
 with zipfile.ZipFile(p.with_suffix('.docx')) as z:
  a=z.read('word/document.xml').decode()
  assert a.count('<w:tbl>')==23 and len([n for n in z.namelist() if n.startswith('word/media/')])==14
  assert z.testzip() is None
  text=''.join(ET.fromstring(a).itertext())
  assert '??' not in text
 for ext in ['.md','.html']:
  doc=p.with_suffix(ext).read_text()
  assert '??' not in doc and 'GeAg2024' not in doc
  assert (doc.count('figures/') if ext=='.md' else doc.count('<img'))==14
 print(l,'3. Word, HTML, and Markdown checks passed')
assert [x[0] for x in captions[0]]==[x[0] for x in captions[1]]
for (a,x),(b,y) in zip(*captions):
 if a=='tab:filters':y=['4']+y # Chinese spells out four-point
 assert sorted(x)==sorted(y),(a,x,b,y)
print('37 caption numeral sets agree, including Chinese four-point wording.')
