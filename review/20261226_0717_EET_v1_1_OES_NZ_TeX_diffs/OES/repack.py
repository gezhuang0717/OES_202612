"""Lossless compression for the illustrated PDFs. Input and output directories must differ."""
from pathlib import Path
import fitz,hashlib,sys,zlib
for filename in sys.argv[1:]:
 p=Path(filename)
 lang=p.stem
 out=Path('out')/p
 out.parent.mkdir(parents=True,exist_ok=True)
 assert out.resolve()!=p.resolve()
 hashes={}
 with fitz.open(p) as d:
  for i in range(1,d.xref_length()):
   if not d.xref_is_stream(i) or d.xref_get_key(i,'Filter')[1]!='/FlateDecode' or d.xref_get_key(i,'DecodeParms')[1]!='null':continue
   raw=d.xref_stream_raw(i)
   if len(raw)<800000:continue
   comp=zlib.compress(raw,6)
   if len(comp)>len(raw)*.9:continue
   hashes[i]=hashlib.sha256(d.xref_stream(i)).digest()
   d.update_stream(i,comp,compress=False)
   d.xref_set_key(i,'Filter','[/FlateDecode /FlateDecode]')
  d.save(out,garbage=0)
 print(lang,'bytes',out.stat().st_size)
 with fitz.open(p) as a,fitz.open(out) as b:
  assert len(a)==len(b)
  for i,h in hashes.items():assert hashlib.sha256(b.xref_stream(i)).digest()==h
  for p1,p2 in zip(a,b):
   assert p1.get_text()==p2.get_text()
   assert len(p1.get_links())==len(p2.get_links())
   def pixels(px):return hashlib.sha256(px.get_pixmap(matrix=fitz.Matrix(.65,.65),colorspace=fitz.csGRAY).samples).hexdigest()
   assert pixels(p1)==pixels(p2)
  print(lang,len(hashes),'compressed streams identical after decoding,',len(a),'pages. All text, link counts and grayscale page rasters match.')
