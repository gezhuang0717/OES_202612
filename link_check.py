from pathlib import Path
import fitz,re
url='https://users.jyu.fi/~zgexy/CoN_PT/'
for lang in ['EN','ZH']:
 p=Path(f'Literature/{lang}/OES_{lang}')
 doc=fitz.open(p.with_suffix('.pdf'))
 last=doc[-1]
 assert '[100]' in last.get_text()
 assert any(i.get('uri')==url for i in last.get_links())
 if lang=='EN':assert 'Jyväskylä' in last.get_text().split('[100]')[-1]
 s=p.with_suffix('.tex').read_text()
 assert 'fig:K90' not in s.split(r'\section*{')[-1]
 print(lang,'Ref. [100]',url,'verified, page',len(doc))
