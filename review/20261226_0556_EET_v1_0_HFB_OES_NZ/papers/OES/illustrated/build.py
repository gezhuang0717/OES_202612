"""Rebuild illustrated proposal from the bundled OES manuscript and original pinned figures.
Uses pdfLaTeX, XeLaTeX, REVTeX 4.2, xeCJK and Noto CJK SC.
Usage: python build.py [EN|ZH]
"""
from pathlib import Path
import os,csv,zipfile,re,hashlib,subprocess,tempfile,shutil,sys
D=Path(__file__).parent.resolve()
rows=list(csv.DictReader((D/'figures.csv').read_text(encoding='utf-8').splitlines()))
for lang,engine in [('EN','pdflatex'),('ZH','xelatex')]:
    if len(sys.argv)>1 and lang!=sys.argv[1]:continue
    with tempfile.TemporaryDirectory() as td:
        d=Path(td);fig=d/'figures';fig.mkdir()
        t=(D/f'OES_{lang}_proposed.tex').read_text(encoding='utf-8')
        # The installed REVTeX array patch is incompatible with modern array.sty.
        t=t.replace(r'\usepackage{array}',r'\usepackage{array}\makeatletter\let\switch@array\relax\makeatother')
        if lang=='EN':
            # Avoid the 0.75626 pt page overflow of the recent-mass comparison.
            # Only this one width changes in the temporary typesetting copy.
            target=r'\includegraphics[width=.88\textwidth]{figJ7_recent}'
            assert t.count(target)==1
            t=t.replace(target,target.replace('.88','.8785'))
        if lang=='ZH':
            t=re.sub(r'(?m)^\\setCJK(main|sans|mono)font.*$',lambda m:'\\setCJK'+m[1]+'font[ItalicFont=Noto '+('Serif' if m[1]=='main' else 'Sans')+' CJK SC]{Noto '+('Serif' if m[1]=='main' else 'Sans')+' CJK SC}',t)
        (d/'main.tex').write_text(t,encoding='utf-8')
        names=set(re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}',t))
        names={n if n.endswith('.pdf') else n+'.pdf' for n in names}
        assert len(names)==48
        with zipfile.ZipFile(D/'figure_sources.zip') as archive:
            for r in rows:
                if r['edition']!=lang:continue
                assert r['name'] in names and Path(r['name']).name==r['name']
                b=archive.read(r['blob']+'.pdf')
                assert hashlib.sha256(b).hexdigest()==r['SHA256']
                assert hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()==r['blob']
                (fig/r['name']).write_bytes(b);names.remove(r['name'])
        assert not names
        for turn in range(3):
            run=subprocess.run([engine,'-no-shell-escape','-halt-on-error','-interaction=nonstopmode','-recorder','main.tex'],cwd=td,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
            print(lang,'pass',turn+1,'status',run.returncode,flush=True)
            if run.returncode: print(run.stdout.decode('utf-8','replace')[-1800:]);raise SystemExit(run.returncode)
        log=(d/'main.log').read_text(encoding='utf-8',errors='replace')
        fls=(d/'main.fls').read_text(encoding='utf-8',errors='replace')
        files=[f.name for f in fig.glob('*.pdf')]
        assert all('figures/'+name in fls for name in files) and len(files)==48
        warnings=[l for l in log.splitlines() if any(q in l for q in ['Overfull','Missing character','undefined','Warning: Float too large','multiply defined','Rerun to get cross-references right'])]
        summary=[f'{lang}: 48/48 original PDF assets verified and opened. Three successful passes with {engine}.',f"Missing characters {log.count('Missing character:')}, undefined {log.count('undefined')}, overfull {log.count('Overfull')}, underfull {log.count('Underfull')}."]+warnings
        print('\n'.join(summary));(D/f'{lang}_build.log').write_text('\n'.join(summary)+'\n')
        if lang=='EN':
            if warnings:
                raise RuntimeError('See EN_build.log for typesetting problems. PDF left unchanged.')
            local_root=os.environ.get("TEXLOCAL")
            if local_root: log=log.replace(local_root,"<TEXLOCAL>")
            (D/"EN_typesetting.log").write_text(log,encoding="utf-8")
        shutil.copyfile(d/'main.pdf',D/f'OES_{lang}_illustrated.pdf')
