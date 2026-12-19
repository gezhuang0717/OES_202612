import re,zipfile,subprocess,unicodedata,csv
from pathlib import Path
texts=[];keys=[]
for lang in ['EN','ZH']:
 p=Path(lang)/('OES_'+lang)
 s=p.with_suffix('.tex').read_text();texts.append(s)
 bib=re.findall(r'\\bibitem\{(.*?)\}',s);keys.append(bib)
 refs=re.findall(r'\\(?:eqref|ref)\{(.*?)\}',s)
 labels=re.findall(r'\\label\{(.*?)\}',s)
 calls=[x.strip() for block in re.findall(r'\\cite\{([^}]+)\}',s) for x in block.split(',')]
 assert list(dict.fromkeys(calls))==bib
 assert not set(refs)-set(labels) and len(labels)==len(set(labels))
 doi=re.findall(r'doi.org/([^}]+)',s)
 assert len(doi)==len(set(x.lower() for x in doi))
 log=p.with_suffix('.log').read_text(errors='ignore')
 assert not re.search('Overfull|undefined references|multiply defined|Missing character|Citation .* undefined',log)
 pdf=subprocess.check_output(['pdftotext','-layout',p.with_suffix('.pdf'),'-'],stderr=-3).decode()
 urls=subprocess.check_output(['pdfinfo','-url',p.with_suffix('.pdf')],stderr=-3).decode()
 assert 'mailto:zhuang.z.ge@jyu.fi' in urls
 assert 'users.jyu.fi' in urls and 'github' not in urls.replace('https://github.com/IAEA-NDS/RIPL-4','').lower()
 doc=zipfile.ZipFile(p.with_suffix('.docx'))
 assert doc.testzip() is None
 for kind,v in [('TeX',s),('PDF',pdf),('Word',doc.read('word/document.xml').decode()+doc.read('docProps/core.xml').decode()),('HTML',re.sub(r'data:[^"]+','',p.with_suffix('.html').read_text())),('MD',p.with_suffix('.md').read_text())]:
    v=unicodedata.normalize('NFKC',v)
    assert 'github' not in v.replace('https://github.com/IAEA-NDS/RIPL-4','').lower(),(lang,kind)
    assert 'zhuang.z.ge@jyu.fi' in v and '40014' in v,(lang,kind)
    bad=re.findall(r'ChatGPT|OpenAI|Claude|Codex|GPT-[0-9]|AI.generated|draft version|V4\.[345]|placeholder|待补|人工智能|草稿',v,re.I)
    assert not bad,(lang,kind,bad[:2])
 assert '??' not in pdf and pdf.count('443.479')>=2
 print(lang,'references',len(bib),'citation keys used',len(calls),'unique DOI links',len(doi),'internal cross-references',len(refs),'figures',s.count('includegraphics'),'pages',pdf.count('\f'))
 print(lang,'contact, affiliation, typesetting and text checks passed')
assert keys[0]==keys[1]
for n,pat in [('equations',r'\\begin\{(?:align|equation|multline)\*?\}(.*?)\\end\{(?:align|equation|multline)\*?\}'),('tables',r'\\begin\{tabular\}(.*?)\\end\{tabular\}')]:
 x,y=[re.findall(pat,s,re.S)for s in texts]
 assert len(x)==len(y)
 for i,(l,r) in enumerate(zip(x,y)):
    if n=='equations' and 'delta_p,' in l: l=l.replace('delta_p,','delta_p')
    if n=='equations':assert re.sub(r'\s','',l).rstrip(',')==re.sub(r'\s','',r).rstrip(','),i
    else:
        def nums(s):return re.findall(r'(?:\$-\$|[+-])?\d+\.?\d*',s)
        assert nums(l)==nums(r),i
 print(len(x),n,'matched in English and Chinese')
with open('evidence/references.csv','w') as h:
 w=csv.writer(h);w.writerow(['number','key','citation_count','source_link'])
 for j,(k,entry) in enumerate(re.findall(r'\\bibitem\{(.*?)\}(.*)',texts[0]),1):
    w.writerow([j,k,calls.count(k),' '.join(re.findall(r'\\(?:href|url)\{([^}]+)\}',entry))])

