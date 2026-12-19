"""Run after review.py from Literature/evidence/full_text. Requires openpyxl."""
import csv,collections,re
from pathlib import Path
import sys
sys.path=[p for p in sys.path if Path(p).resolve()!=Path.cwd()]
from openpyxl import Workbook,load_workbook
from openpyxl.styles import Font,PatternFill,Alignment
from openpyxl.utils import get_column_letter
d=Path('../work/Literature/evidence') if Path('../work').exists() else Path('..')
def read(p):return list(csv.DictReader(open(p,encoding='utf-8-sig')))
src=read(d/'sources.csv')
review=read('source_review.csv')
uses=read('citation_review.csv')
counts=collections.Counter(r['ref'] for r in uses)
extra={13:'https://research.chalmers.se/en/publication/553515',84:'https://doi.org/10.1007/978-3-642-61852-9'}
data={n:'https://github.com/IAEA-NDS/RIPL-4/blob/9fab0be/masses/mass-'+k+'.dat' for n,k in [(62,'ws4'),(63,'hfb27'),(64,'frdm12')]}
links=[];table=['|Ref.|Publication or resource|Links|Uses|Source review|','|---:|---|---|---:|---|']
def url(u):return u.replace('(','%28').replace(')','%29').replace(' ','%20')
for n,(s,r) in enumerate(zip(src,review,strict=True),1):
 assert s['key']==r['key'] and int(s['number'])==n and int(s['uses'])==counts[str(n)]
 u=s['primary_url']
 urls=list(dict.fromkeys(x.strip() for x in [u,s['secondary_url'],r['url'],extra.get(n,''),data.get(n,'')] if x.strip()))
 assert all(x.startswith('https://') and ' ' not in x for x in urls),urls
 a=dict(ref=n,key=s['key'],title=s['title'],uses=s['uses'],status=r['status'],primary_url=u,secondary_url=s['secondary_url'],review_url=r['url'],additional_url=extra.get(n,''),table_url=data.get(n,''),scope=r['checked_scope'] or 'Original passage required')
 links.append(a)
 md=' · '.join('['+('DOI' if 'doi.org/' in x else 'Data' if x in data.values() else 'PDF' if '.pdf' in x.lower() or '/pdf/' in x else 'Source' if x==u else 'Record '+str(i))+']('+url(x)+')' for i,x in enumerate(urls,1))
 table.append('|{}|{}|{}|{}|{}|'.format(n,s['title'].replace('|','&#124;'),md,s['uses'],r['status']))
assert len(links)==100 and len(uses)==317
openrefs=[str(a['ref']) for a in links if a['status']=='unresolved']
audit=[]
def spans(l):
 t=(d.parent/l/('OES_'+l+'.tex')).read_text()
 for m in re.finditer(r'\\cite\{([^}]+)\}',t):
  before=' '.join(t[:m.start()].split()[-90:])
  before=re.split(r'(?<=[。！？])|(?<=[.?!]) (?=[A-Z])',before)[-1]
  for k in m[1].split(','):yield k.strip(),before[-420:]+m[0]
for c,(k,en),(j,zh) in zip(uses,spans('EN'),spans('ZH'),strict=True):
 assert k==j==c['key']
 n=int(c['ref']);l=int(c['EN_line']);s=links[n-1]
 decision='Sentence review pending'
 proof=c['checked_scope']
 if str(n) in openrefs:decision='Original passage required'
 if n in (8,9,10,22,24,25,26,88,90,96,97,98) or (n,l) in [(17,39),(17,70),(17,1225),(41,112)]:
  decision='Specific source evidence checked'
 if n==41 and l==112:proof='Page 1, near-stability average. 12/sqrt(144) = 1 MeV.'
 if n==19 and l==1040:decision='Six evaluated spin/parity entries checked'
 if n in (30,91,92) and l in (1217,1232):decision='Input rows checked in numbers.csv'
 if n in (99,100):decision='Web resource'
 if n in data:proof+=' Data file matched at IAEA-NDS/RIPL-4 commit 9fab0be. This check covers the mass table only.'
 if n==13:proof='Institutional abstract only. Original methods and results pending.'
 if n==84:proof='Contents identify Sec. 6.3.4 on blocking. The required text was unavailable.'
 if n in (14,15,16,17,18,19,86) and decision=='Sentence review pending':
  decision='Evaluation identified, derived result separate'
  if l==374:
   decision='AME2026 row counts checked'
   proof='3723 rows after the 36-line header, 2687 without an extrapolation marker in the mass-excess fields. This is a data-file count.'
  if (n,l) in [(18,70),(18,1225)]:
   decision='Evaluation provenance checked'
   proof='AME2026 Part II pp. 467–468 lists 2026Er.A and 2026Fe.C. The private correspondence was unavailable.'
  if l==397:decision='Covariance scope requires passage review'
 if n in (62,64,65):
  decision='Model identified, derived result separate' if l==77 else 'Input file checked, derived result separate'
  if n==65:proof+=' Local 2025-BSkG4.txt SHA-256 matches the data manifest (nucleardatapy 1.0.2). No independent upstream file comparison.'
 if n in (4,6,11,12,23,27,28,29,30,32,33,34,36,37,38,39,40,42,43,44,45,46,51,53,54,55,56,57,61,66,67,68,69,70,71,72,73,74,75,76,77,78,79,80,81,82,85,87,89,93,95) and decision=='Sentence review pending':
  decision='Related passage only, exact wording pending'
 if (n,l) in [(6,43),(11,35),(23,43),(29,45),(34,55),(36,61),(40,61),(43,64),(45,63),(46,64),(57,71),(81,81),(89,715)] or n in (67,68,72,73,74,75,76):
  decision='Specific source evidence checked'
 if (n,l)==(36,61):proof='Conclusion identifies the five-point difference as the preferred robust empirical definition in that analysis.'
 if (n,l)==(40,61):proof='Abstract gives [B(N)+B(N-2)-2B(N-1)]/2 at fixed Z, centered at N-1.'
 if (n,l)==(34,55):proof='Abstract explicitly associates the lawrencium mass measurements with the deformed N=152 gap.'
 if (n,l)==(45,63):proof='Abstract reports reproduction of the experimental trend in the Sn-132 region.'
 if (n,l)==(46,64):proof='Abstract reports weaker neutron pairing than predicted in the studied region.'
 if n==37 and l in (173,435,629):
  decision='Specific source evidence checked'
  proof='Eq. (5) gives one quarter of (1+parity) times the spacing, hence half the spacing at even N in that approximation.'
 audit.append(dict(id=c['id'],ref=n,key=k,EN_line=l,ZH_line=c['ZH_line'],review=decision,role=c['role'],evidence_scope=proof.strip(),primary_url=s['primary_url'],review_url=c['url'],table_url=data.get(n,''),candidate_pages=c['candidate_pages'],EN_excerpt=en,ZH_excerpt=zh))
wb=Workbook();wb.remove(wb.active)
for title,rows in [('reference_links',links),('claim_audit',audit)]:
 with open(title+'.csv','w',encoding='utf-8-sig',newline='') as f:w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
 ws=wb.create_sheet(title);ws.append(list(rows[0]))
 for r in rows:ws.append(list(r.values()))
 ws.freeze_panes='C2';ws.auto_filter.ref=ws.dimensions
 for cell in ws[1]:
  ws.column_dimensions[cell.column_letter].width=60 if cell.value in ('title','scope','evidence_scope','EN_excerpt','ZH_excerpt') else 14 if cell.value in ('ref','id','uses','EN_line','ZH_line') else 32
  cell.font=Font(color='FFFFFF',bold=True);cell.fill=PatternFill('solid',fgColor='183D60')
 for row in list(ws.rows)[1:]:
  ws.row_dimensions[row[0].row].height=110
  for c in row:
   if str(c.value).startswith('https://'):c.hyperlink=c.value;c.style='Hyperlink'
   c.alignment=Alignment(wrap_text=True,vertical='top')
wb.save('references.xlsx')
for ws in load_workbook('references.xlsx'):
 assert all(c.hyperlink.target==c.value for row in ws for c in row if str(c.value).startswith('https://'))
totals=collections.Counter(x['review'] for x in audit)
print(totals)
md="""# Reference links and citation checks | 参考文献与引文核查

[100 sources](reference_links.csv) · [317 citation uses](claim_audit.csv) · [Excel with hyperlinks](references.xlsx) · [Bilingual context](citation_review.csv) · [Source checks](source_review.csv)

Each citation key in a grouped citation counts once. The register pairs the English and Chinese occurrences. A paper may support only part of a sentence. Excerpts are location aids. Review status applies only to the stated evidence. Candidate pages are keyword matches in the available version. Author manuscripts and preprints may differ from the journal version.

The source register groups 20 initial passage checks, 59 contextual checks and two web resources. The occurrence register adds more specific checks where available. Ref. 1 was partially accessible. The original passages remain unresolved for 19 sources covering 51 occurrences. These references are """+', '.join(openrefs)+""". The link index includes records and abstracts where full texts were unavailable.

中英文稿共 100 项来源，317 处引文按引用键逐项对应。19 项来源涉及 51 处引文，尚未取得所需原文。检索页码仅用于定位。原始数据核对与论文论断核查分别记录。

## Evidence by occurrence

"""+'\n'.join('- '+k+' — '+str(v) for k,v in totals.items())+"""

[Figure 10](numbers.csv) includes 18 mass excesses and standard uncertainties matched to GSI Supplementary Table 3, JYFLTRAP Table I and TITAN Table I. [Numerical anchors](anchors.txt) include AME2026 revision counts and evaluator codes. The private correspondence itself was unavailable.

The HFB-27 input table matches the IAEA repository. The original HFB-27 paper remains open for review. The WS4, HFB-27 and FRDM(2012) Git blob identifiers are respectively `5968a64b0b7f858ac254c792e3e540d1556b6d05`, `8051750c62c3bee4f06007f162d9f8f6375a4489` and `368e2eef06110fe57a61f36ace2b0dc6145e09a8`. Model scores and intervals are calculations of this study.

Run `python index.py` in Literature/evidence/full_text with openpyxl to regenerate the links and audit from the saved CSVs and TeX. Repeating the original text searches requires legally obtained numbered text extractions for review.py and numbers.py. Full papers are excluded.

## All 100 references

"""+'\n'.join(table)+'\n'
Path('README.md').write_text(md)
