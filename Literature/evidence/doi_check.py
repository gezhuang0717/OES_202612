"""Cross-check DOI metadata against Crossref. Unavailable records stay flagged."""
import csv,concurrent.futures,urllib.request,json,re,difflib,html
from pathlib import Path
p=Path(__file__).parent
rows=list(csv.DictReader((p/'sources.csv').open()))
def check(r):
 url=r['primary_url']
 res=[r['number'],r['key'],url]
 if 'doi.org/' not in url:return res+['non-DOI','','']
 doi=url.split('doi.org/')[-1]
 try:
  with urllib.request.urlopen('https://api.crossref.org/works/'+doi,timeout=12) as f:m=json.load(f)['message']
  t=' '.join(re.sub('<[^>]*>','',html.unescape(m['title'][0])).split())
  norm=lambda x:re.sub('[^a-z0-9]','',x.lower())
  return res+['matched DOI' if m['DOI'].lower()==doi.lower() else 'check DOI',round(difflib.SequenceMatcher(None,norm(t),norm(r['title'])).ratio(),3),t]
 except Exception as e:return res+['unavailable','','']
with concurrent.futures.ThreadPoolExecutor(6) as pool:
 t=list(pool.map(check,rows))
with (p/'doi_check.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['number','key','url','status','title_similarity','registered_title']);w.writerows(t)
from collections import Counter
print(Counter(a[3] for a in t))
print([a[1:2]+a[4:] for a in t if a[4]!='' and a[4]<.89])
