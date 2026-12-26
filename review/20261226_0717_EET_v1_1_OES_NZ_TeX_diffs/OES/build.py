"""Reproduce the three illustrated OES redlines in a separate 'rebuilt' directory."""
from pathlib import Path
import csv, re, hashlib, subprocess, sys, tempfile, shutil, zipfile

D=Path(__file__).parent.resolve()
B=D/'rebuilt'

def unpack(root):
    with zipfile.ZipFile(D/'figure_sources.zip') as archive:
        for r in csv.DictReader(open(D/'figures.csv',encoding='utf-8')):
            assert r['edition'] in ('EN','ZH') and Path(r['name']).name==r['name']
            parent=root/r['edition']/'figures'
            parent.mkdir(exist_ok=True,parents=True)
            data=archive.read(r['blob']+'.pdf')
            assert hashlib.sha256(data).hexdigest()==r['SHA256']
            assert hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()==r['blob']
            (parent/r['name']).write_bytes(data)
        for lang in ('EN','ZH'):
            assert len(list((root/lang/'figures').glob('*.pdf')))==48

def raw_diff(root,lang):
    name=f'OES_preedit_{lang}.tex'
    old=f'OES_before_{lang}.tex'
    new=f'OES_{lang}_proposed.tex'
    proc=subprocess.run(['latexdiff','--encoding=utf8','--type=CFONT','--graphics-markup=none',
                         '--math-markup=whole',old,new],cwd=root/'input',capture_output=True,check=True)
    (root/name).write_bytes(proc.stdout)
    (B/f'latexdiff_{lang}.log').write_bytes(proc.stderr)
    def clean(t):
        return re.sub(r'\s','',t.decode('utf8').split(r'\begin{document}')[-1])
    for flag,src in (('--accept',new),('--decline',old)):
        revised=subprocess.run(['latexrevise',flag,name],cwd=root,capture_output=True,check=True)
        assert clean(revised.stdout)==clean((root/'input'/src).read_bytes()),(name,flag)
        print(name,flag,'matches normalized document body')
    return name

def build():
    B.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as working:
        root=Path(working)
        unpack(root)
        shutil.copytree(D/'input',root/'input')
        if (D/'ulem.sty').exists():
            shutil.copyfile(D/'ulem.sty',root/'ulem.sty')
        subprocess.run([sys.executable,str(D/'arxiv.py')],cwd=root,check=True)
        names=['OES_arxiv_EN.tex',raw_diff(root,'EN'),raw_diff(root,'ZH')]
        for name in names:
            subprocess.run([sys.executable,str(D/'render.py'),name],cwd=root,check=True)
            lang=Path(name).stem[-2:]
            p=root/lang/name
            b=B/lang
            b.mkdir(exist_ok=True)
            log=p.with_suffix('.log').read_text(errors='replace')
            assert not any(w in log for w in ('Missing character:', 'undefined','multiply defined','Warning: Float too large','Rerun to get cross-references right','Overfull'))
            fls=p.with_suffix('.fls').read_text(errors='replace')
            assert all('figures/'+q.name in fls for q in (p.parent/'figures').glob('*.pdf'))
            for suffix in ('.tex','.log','.pdf'):
                shutil.copyfile(p.with_suffix(suffix),b/p.with_suffix(suffix).name)
            print(name,'matches supplied redline source',p.read_bytes()==(D/lang/name).read_bytes())

if __name__=='__main__':
    if sys.argv[1:]==['--figures']:
        unpack(D)
    else:
        build()
