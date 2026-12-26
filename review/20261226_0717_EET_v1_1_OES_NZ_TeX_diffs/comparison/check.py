"""Verify the frozen sources. Regenerate the bilingual line registers and reversible patches in memory.
Run python comparison/check.py to verify, or add --write to regenerate the derived records.
Requires Python 3.10+ and Git. No network access or changes to manuscript sources.
"""
import csv,difflib,hashlib,html,io,json,re,subprocess,sys,tempfile
from pathlib import Path
C=Path(__file__).resolve().parent
S=C.parent/'sources'
meta=json.loads((S/'metadata.json').read_text())
def emit(name,data):
    if isinstance(data,str): data=data.encode()
    if '--write' in sys.argv:(C/name).write_bytes(data)
    assert (C/name).read_bytes()==data,name
def csvbytes(rows):
    a=io.StringIO()
    csv.writer(a,lineterminator='\n').writerows(rows)
    return a.getvalue()
def fname(k):
    return {'O1':'OES_arXiv_v1','O1Z':'OES_companion_20Dec','N1':'NZ_draft1_24Dec','N1Z':'NZ_draft1_24Dec'}.get(k,{'O':'OES','N':'NZ'}[k[0]]+('_preedit_25Dec' if k[1]=='2' else '_review_26Dec'))+'_'+('ZH' if 'Z' in k else 'EN')+'.tex'
def blob(b):
    return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
repo='https://github.com/gezhuang0717/OES_202612/blob/'
a={}; info=[['key','file','bytes','SHA256','git_blob','figures','tables','references','unstarred_display_environments','source']]
for k,m in meta.items():
    raw=(S/fname(k)).read_bytes()
    assert blob(raw)==m['sha'],k
    a[k]=raw.decode()
    info.append([k,fname(k),len(raw),hashlib.sha256(raw).hexdigest(),m['sha'],a[k].count(r'\includegraphics'),a[k].count(r'\begin{table'),a[k].count(r'\bibitem'),len(re.findall(r'\\begin{(?:equation|align|gather)}',a[k])),repo+m['ref']+'/'+m['path'].replace(' ','%20')])
emit('sources.csv',csvbytes(info))
why=[line.split('|') for line in (C/'reasons.psv').read_text().splitlines()]
assert len(why)==42 and all(len(t)==6 for t in why)
def changed(A,B):
    A=A.splitlines();B=B.splitlines()
    for tag,i,j,u,v in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if tag=='equal':continue
        assert j-i==v-u or j==i
        for n in range(v-u):yield (i+n+1 if j>i else None,u+n+1,A[i+n] if j>i else '',B[u+n])
def word(a,b,z):
    def tok(s):return re.findall(r'\\[a-zA-Z]+|[a-zA-Z0-9]+|[\u3400-\u9fff]|\s+|.',s)
    x,y=tok(a),tok(b)
    def esc(s): return html.escape(''.join(s))
    old=[];new=[]
    for op,i,j,p,q in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes():
        old.append(esc(x[i:j]) if op=='equal' else '<del>'+esc(x[i:j])+'</del>')
        new.append(esc(y[p:q]) if op=='equal' else '<ins>'+esc(y[p:q])+'</ins>')
    return ''.join(old) if x else ('新增' if z else 'New entry'),''.join(new)
records=[['id','edition','section','line_before','line_review','summary','why','before_verbatim','review_verbatim']]
tests=[['source','target','deleted','added','checked_forward','checked_reverse','sha256_diff']]
for z in [0,1]:
    lang=['EN','ZH'][z]; suffix=['','Z'][z]
    for p,label in [('O','OES'),('N','NZ')]:
        x,y,h=[p+str(i)+suffix for i in [1,2,3]]
        for k,t in [(x,y),(y,h),(x,h)]:
            aa,bb=a[k].splitlines(True),a[t].splitlines(True)
            def loc(i,j):return str(i+1) if j==i+1 else str(i+(j!=i))+','+str(j-i)
            lines=['--- a/paper.tex\n','+++ b/paper.tex\n']
            for group in difflib.SequenceMatcher(None,aa,bb,autojunk=False).get_grouped_opcodes(n=3):
                lines.append('@@ -'+loc(group[0][1],group[-1][2])+' +'+loc(group[0][3],group[-1][4])+' @@\n')
                for op,i,j,u,v in group:
                    if op=='equal':lines.extend(' '+s for s in aa[i:j])
                    if op in ('delete','replace'):lines.extend('-'+s for s in aa[i:j])
                    if op in ('insert','replace'):lines.extend('+'+s for s in bb[u:v])
            patch=''.join(line if line.endswith('\n') else line+'\n\\ No newline at end of file\n' for line in lines).encode()
            name=fname(k)[:-7]+'_to_'+fname(t)[:-4]+'.diff'
            emit(name,patch)
            with tempfile.TemporaryDirectory() as tr:
                temp=Path(tr)/'paper.tex'
                temp.write_bytes(a[k].encode())
                for rev in [False,True]:
                    args=['git','apply','--whitespace=nowarn']+(['-R'] if rev else [])
                    subprocess.run(args,cwd=tr,input=patch,check=True)
                    assert temp.read_bytes()==a[k if rev else t].encode()
            tests.append([fname(k),fname(t),sum(line.startswith('-') for line in lines[2:]),sum(line.startswith('+') for line in lines[2:]),'PASS','PASS',hashlib.sha256(patch).hexdigest()])
        for pat in [r'\\begin{(equation\*?|align\*?|gather\*?)}.*?\\end{\1}',r'\\begin{(table\*?)}.*?\\end{\1}',r'\\includegraphics(?:\[.*?\])?{.*?}']:
            matches=lambda k:[m.group(0) for m in re.finditer(pat,a[k],re.S)]
            assert matches(y)==matches(h) and len(matches(y))>0,pat
        ch=list(changed(a[y],a[h]))
        reasons=[r for r in why if r[0][0]==p]
        assert len(ch)==len(reasons)
        title=label+(' · 12 月 25 日原稿与 26 日审阅建议稿' if z else ' · 25 December pre-edit text and 26 December review')
        pre='修改前' if z else 'Before'
        post='建议稿' if z else 'Proposed'
        desc='逐行列出全部改动。行号对应无标记的组装稿。完整保留所在行，未修改的上下文也一并显示。' if z else 'Every changed line in the clean assembled manuscripts. The full line is shown, including unchanged context. Line numbers refer to the unmarked sources.'
        root=f'{label}_changes_{lang}'
        md=[f'# {title}',desc,f'[{pre}](../sources/{fname(y)}) · [{post}](../sources/{fname(h)}) · [CSV](changes.csv) · [HTML]({root}.html)']
        body=[]
        for (i,j,o,n),(tag,sec,en,zh,why1,why2) in zip(ch,reasons):
            title1=[en,zh][z]; reason=[why1,why2][z]
            records.append([tag,lang,sec,i,j,title1,reason,o,n])
            id1=f'{tag} · {sec} · {title1}'
            old=f'{pre} L{i}' if i else ('新增' if z else 'New entry')
            new=f'{post} L{j}'
            md.extend(['## '+id1,reason,f'[{old}](../sources/{fname(y)}'+(f'#L{i}' if i else '')+f') → [{new}](../sources/{fname(h)}#L{j})','~~~diff\n'+('-'+o+'\n' if i else '')+'+'+n+'\n~~~'])
            left,right=word(o,n,z)
            body.append(f'<section id="{tag}"><h2>{html.escape(id1)}</h2><p>{html.escape(reason)}</p><div class="grid"><article><b>{old}</b><code>{left}</code></article><article><b>{new}</b><code>{right}</code></article></div></section>')
        emit(root+'.md','\n\n'.join(md)+'\n')
        style="""body{font:17px/1.53 Arial,sans-serif;max-width:1450px;margin:2.5% auto;padding:0 3%;color:#16334b;background:#f8fafc}h1{font-size:1.75rem}h2{font-size:1.18rem;line-height:1.3;padding-top:1.5rem;border-top:2px solid #428e9c}.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1em}article{padding:1em;background:white;border:1px solid #d5e0e8}code{display:block;white-space:pre-wrap;overflow-wrap:anywhere;line-height:1.65;margin-top:.7em;font-size:.95em;color:#233644}del{background:#ffded9;color:#821923}ins{background:#d6f5e8;color:#005747}a{color:#006b78}nav{display:flex;flex-wrap:wrap;gap:.7em}@media(max-width:850px){.grid{grid-template-columns:auto}body{font-size:15px}}@media print{body{font-size:11px}section{break-inside:avoid}nav{display:none}*{print-color-adjust:exact}}"""
        nav=' '.join('<a href="#'+r[0]+'">'+r[0]+'</a>' for r in reasons)
        emit(root+'.html',f'<!DOCTYPE html><html lang="{lang.lower()}"><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{title}</title><style>{style}</style><h1>{title}</h1><p>{desc}</p><nav>{nav}</nav>'+''.join(body)+'</html>\n')
emit('changes.csv',csvbytes(records));emit('patch_checks.csv',csvbytes(tests))
print(f'Verified {len(info)-1} pinned sources and {len(tests)-1} patch pairs in both directions. Matched {len(records)-1} bilingual entries. Pre-edit and review display equations, table environments and image calls identical.')
