"""Read-only comparison. Run: python nz_match_hfb27.py OES_202612 gezhuang0717.github.io"""
import csv, json, statistics, hashlib, sys, math
from decimal import Decimal
from pathlib import Path
paper=Path(sys.argv[1])/'N equals Z paper/inputs/mass models.csv'
ulb=Path(sys.argv[2])/'tools/data/massmodels/hfb27.txt'
ripl=Path(sys.argv[2])/'static/data/ripl4-hfb27.json'
def read(p):
    data=p.read_bytes()
    print(p.name,hashlib.sha256(data).hexdigest())
    return data.decode('utf-8-sig')
def keyed(rows):
    m={}
    for z,n,v in rows:
        key=int(z),int(n)
        assert key not in m and Decimal(v)==int(Decimal(v))
        m[key]=int(Decimal(v))
    return m
mp=keyed((r["Z"],r["N"],r["HFB-27"]) for r in csv.DictReader(read(paper).splitlines()) if r['HFB-27'])
mu=keyed((z,int(a)-int(z),Decimal(v)*1000) for z,a,v,*_ in (l.split() for l in read(ulb).splitlines() if l.strip() and not l.startswith('#')))
mr=keyed((z,n,v) for z,n,v,*_ in json.loads(read(ripl))['rows'])
print("paper records",len(mp))
for k,ref in [('ULB',mu),('RIPL-4',mr)]:
    overlap=sorted(mp.keys()&ref.keys())
    diffs=[mp[i]-ref[i] for i in overlap]
    print(k,len(ref),'shared',len(diffs),'paper only',len(mp)-len(diffs),'external only',len(ref)-len(diffs),'exact',diffs.count(0),'max abs keV',max(map(abs,diffs)),'RMS keV',math.sqrt(statistics.mean(v*v for v in diffs)))
    print('example unequal rows (Z,N,paper,external) keV',[(z,n,mp[z,n],ref[z,n]) for z,n in overlap if mp[z,n]!=ref[z,n]][:4])
for k,ref in [('paper',mp),('ULB',mu),('RIPL-4',mr)]:
    v=lambda z,n:(ref[z,n-2]+ref[z-2,n]-ref[z,n]-ref[z-2,n-2])/4000
    aw=statistics.mean(2*z*(v(z,z)-(v(z-2,z)+v(z,z+2))/2) for z in range(30,50,2))
    h={t:statistics.mean((2*z+t)*v(z,z+t) for z in range(30,48,2)) for t in (0,2,4,6)}
    print(k,"AW, symmetrized excess, 100Sn mass excess in MeV",aw,h[0]+2*h[2]-1.5*(h[4]+h[6]),ref[50,50]/1000)
assert mp.items()<=mr.items() and len(mp)==5545
ws4=keyed((r["Z"],r["N"],r["WS4"]) for r in csv.DictReader(read(paper).splitlines()) if r['WS4'])
wr=keyed((z,n,v) for z,n,v,*_ in json.loads(read(Path(sys.argv[2])/'static/data/ripl4-ws4.json'))['rows'])
assert ws4.items()<=wr.items() and len(ws4)==5874
print("Paper WS4 vs RIPL-4",len(ws4),"exact")
wg={(z,n):v for z,n,v,*_ in json.loads(read(Path(sys.argv[2])/'static/data/massmodels/ws4.json'))['rows']}
wd=[abs(ws4[i]-wg[i]) for i in ws4.keys()&wg.keys()]
print("Generic WS4 overlap",len(wd),"exact (absolute tolerance 1e-7 keV)",sum(v<1e-7 for v in wd),"largest absolute delta in keV",max(wd))
