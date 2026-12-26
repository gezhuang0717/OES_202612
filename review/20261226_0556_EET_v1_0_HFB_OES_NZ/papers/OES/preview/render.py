"""Generate manuscript review copies from the committed TeX and the exact source changes.
Read-only for the given project directory. No network, TeX invocation or scientific recomputation.
python render.py /path/to/OES_202612
"""
from pathlib import Path
import ast,collections,hashlib,json,re,shutil,subprocess,sys,tempfile
base=Path(__file__).resolve().parent
repo=Path(sys.argv[1]).resolve()
rev=Path('Revision 2026-12-22')
recipe=json.loads((base/'changes.json').read_text(encoding='utf-8'))
assert len(recipe)==44
# The separate source validator checks all 12 Git object IDs and reversibility.
subprocess.run([sys.executable,str(base.parent/'test_sources.py'),str(repo)],check=True)
with tempfile.TemporaryDirectory() as td:
    dest=Path(td)/rev/'text'
    dest.mkdir(parents=True)
    for source in sorted({r['source'] for r in recipe}):
        f=repo/rev/'text'/source
        before=f.read_text(encoding='utf-8')
        for r in recipe:
            if source==r['source']:
                assert before.count(r['old'])==1,(source,r['old'])
                before=before.replace(r['old'],r['new'])
        (dest/source).write_text(before,encoding='utf-8')
    # Reversing the proposed patch on all recipe-generated source files must restore each original.
    subprocess.run(['git','apply','--reverse',str(base.parent/'OES_sources.patch')],cwd=td,check=True)
    for f in dest.iterdir():assert f.read_bytes()==(repo/rev/'text'/f.name).read_bytes(),f.name
print("44 substitutions reproduced the complete 12-file patch.")
def blob(data):
    return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
def numbers(x):
    # Same numeric-token criterion as the project's code/13 check tables and captions.py.
    x=re.sub(r'(?m)(?<!\\)%.*$','',x)
    i,j=x.index('\\begin{thebibliography}'),x.index('\\end{thebibliography}')
    x=re.sub(r'\\(?:cite|ref|label|includegraphics|href|url)\*?(?:\[[^\]]*\])?\{[^}]*\}','',x[:i]+x[j:])
    return collections.Counter(re.findall(r'\d[\d.]*\s*\\pm\s*\d[\d.]*|(?<![\w.{])\d+\.\d+',x))
def matches(pattern,x):return re.findall(pattern,x)
out={}
for L,sha in [('EN','2d4d328776d1fc2e7c23620e1792f7f023c78621'),('ZH','ed81fef746a42771e0d9cf5a49c3e2df1f5ee89d')]:
    raw=(repo/rev/f'manuscript/{L}/OES_{L}.tex').read_bytes()
    assert blob(raw)==sha,L
    t=original=raw.decode('utf-8')
    changes=[(r['old'],r['new']) for r in recipe if r['lang']==L]
    assert len(changes)==22
    # Identical sentence in abstract and conclusion appears twice. All other source spans occur once.
    for (a,b),count in collections.Counter(changes).items():
        assert t.count(a)==count,(a,count)
        t=t.replace(a,b)
    for a,b in changes:
        assert b in t,b
    labels=matches(r'\\label\{([^}]+)\}',t)
    refs=matches(r'\\(?:eq)?ref\{([^}]+)\}',t)
    assert len(labels)==len(set(labels)) and set(refs)<=set(labels)
    assert t.count('\\ref{fig:S33}')==original.count('\\ref{fig:S33}')+1
    assert t.count('\\ref{fig:S34}')==original.count('\\ref{fig:S34}')+1
    for pattern in [r'\\label\{([^}]+)\}',r'\\(?:cite|bibitem)\{([^}]+)\}',r'\\includegraphics[^\n]*?\{([^}]+)\}',r'\\(?:begin|end)\{[^}]+\}',r'\\begin\{(?:tabular|align|equation)\*?\}.*?\\end\{(?:tabular|align|equation)\*?\}']:
        assert re.findall(pattern,t,re.S)==re.findall(pattern,original,re.S),pattern
    assert numbers(t)+collections.Counter({'0.1':1})==numbers(original),(numbers(t)-numbers(original),numbers(original)-numbers(t))
    assert t.count('{')-t.count('}')==original.count('{')-original.count('}')
    assert (t.count('$')-original.count('$'))%2==0
    assert 'would be enough to choose' not in t and '即足以区分' not in t
    if L=='ZH':
        added=sorted(set(re.findall('[一-鿿]',t))-set(re.findall('[一-鿿]',original)))
        print('Additional Chinese characters over the original manuscript:', ''.join(added) or 'none')
    print(L,'22 replacements,',len(labels),'unique labels,',len(refs),'references,',t.count('\\includegraphics'),'graphics. Source identity, labels, environments, equations, tables, graphics, numeric tokens verified.')
    out[L]=t
a,b=numbers(out['EN']),numbers(out['ZH'])
assert a==b,((a-b),(b-a))
print(sum(a.values()),'decimal/uncertainty tokens in each language, equal as multisets.')
for L,t in out.items():
    f=base/f'OES_{L}_proposed.tex'
    f.write_text(t,encoding='utf-8')
    print(f.name,hashlib.sha256(f.read_bytes()).hexdigest())
