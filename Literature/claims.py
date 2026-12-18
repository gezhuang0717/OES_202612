"""Rebuild bilingual citation concordance from matching REVTeX source files."""
import re,csv
from pathlib import Path
src={r['key']:r for r in csv.DictReader(open('evidence/sources.csv'))}
def cited(lang):
 s=Path(lang+'/OES_'+lang+'.tex').read_text()
 for m in re.finditer(r'\\cite\{([^}]+)\}',s):
    start=s.rfind('\n\n',0,m.start())+2
    end=s.find('\n\n',m.end())
    for k in m[1].split(','):
        yield k,s.count('\n',0,m.start())+1,' '.join(s[max(start,m.start()-310):min(end,m.end()+100)].split())
with open('evidence/claims.csv','w') as f:
 w=csv.writer(f);w.writerow('number key evidence support_scope primary_url EN_line ZH_line EN_context ZH_context'.split())
 count=0; cited_keys=[]
 for (k,a,x),(j,b,y) in zip(cited('EN'),cited('ZH'),strict=True):
    assert k==j
    r=src[k];count+=1;cited_keys.append(k)
    w.writerow([r['number'],k,r['evidence'],r['scope'],r['primary_url'],a,b,x,y])
 assert count==sum(int(v['uses']) for v in src.values()) and len(src)==len(set(cited_keys))
 print(count,'aligned citation uses')
