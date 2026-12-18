"""Run python verify.py [empty_destination] beside the ten archives."""
import hashlib,sys,csv,zipfile
from pathlib import Path
src=Path(__file__).resolve().parent
dst=Path(sys.argv[1]) if len(sys.argv)>1 else None
if dst and dst.exists() and any(dst.iterdir()):raise SystemExit('Choose an empty directory')
def check(v,p):
 if not v:raise ValueError(p)
for line in (src/'SHA256SUMS').read_text().splitlines():
 s,p=line.split('  ');check(hashlib.sha256((src/p).read_bytes()).hexdigest()==s,p)
rows=list(csv.DictReader((src/'files.csv').open()))
seen=set()
for name in sorted(set(r['package'] for r in rows)):
 with zipfile.ZipFile(src/name) as z:
  wanted={r['path']:r for r in rows if r['package']==name}
  check(z.testzip()==None and len(z.namelist())==1+len(wanted),name)
  for p,r in wanted.items():
   check(p not in seen and not Path(p).is_absolute() and '..' not in Path(p).parts,p)
   b=z.read(p);check(len(b)==int(r['bytes']) and hashlib.sha256(b).hexdigest()==r['sha256'],p)
   if dst:
    f=dst/p;f.parent.mkdir(parents=True,exist_ok=True);f.write_bytes(b)
   seen.add(p)
  print(name,len(wanted),'OK')
check(len(seen)==len(rows),'count')
print(len(rows),'files verified')
