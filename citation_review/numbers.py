"""Python standard library. Place numbered pdftotext -layout extractions beside this script."""
from pathlib import Path
import csv,re
def clean(s):return re.sub(r'\s+','',s).replace('−','-').replace('–','-')
def pages(n):return Path(f'{n}.txt').read_text().split('\f')
def find(n,q):
 a=[i for i,p in enumerate(pages(n),1) if clean(q).lower() in clean(p).lower()]
 assert a,(n,q)
 return a
with open('numbers.csv','w') as f:
 w=csv.writer(f);w.writerow(['ref','nuclide','ME_keV','u_keV','page','source_check'])
 for r in csv.DictReader(open('mass_sources.csv' if Path('mass_sources.csv').exists() else '../mass_sources.csv')):
  n={'GSI2026':30,'JYFL2026':91,'TITAN2026':92}[r['source']]
  val=float(r['original_ME_keV']);u=float(r['original_u_keV'])
  digits=2 if n==30 else int(n==91 and u!=16)
  page=int(r['PDF_page']);p=pages(n)[page-1]
  s=f'{val:.{digits}f}'
  if n==30: matches=[l for l in p.splitlines() if s in clean(l) and f'{u:.2f}' in clean(l)]
  else: matches=[l for l in p.splitlines() if s+'('+str(round(u*10**digits))+')' in clean(l)]
  if n==91:matches=[l for l in matches if "Ba" in l and "1.000" in l]
  assert len(matches)==1,(n,s,u,matches)
  line=matches[0];lines=p.splitlines();j=lines.index(line)
  assert r['nuclide'] in clean(line if n==92 else lines[j-1]+line)
  w.writerow([n,r['nuclide'],val,u,page,'nuclide, mass excess and uncertainty matched'])
for n,q in [(9,'364.73(19)'),(17,'1442'),(17,'142 nuclides'),(17,'26Er.A'),(18,'2026Er.A'),(17,'26Fe.C'),(18,'2026Fe.C'),(24,'peaks at 52Ca'),(62,'2353'),(90,'-60037(20)'),(90,'-54379(68)'),(98,'15.7827'),(98,'23.7193')]:
 print(n,q,find(n,q)[:3])
