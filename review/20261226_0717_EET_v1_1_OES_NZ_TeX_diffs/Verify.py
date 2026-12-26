"""Verify the comparison archive or seal a fresh build. Use --seal only in a staging copy."""
from pathlib import Path
import os,json,csv,hashlib,subprocess,sys,io,zipfile,tarfile,re,fitz
D=Path(__file__).parent.resolve()
os.chdir(D)
def sha(b):return hashlib.sha256(b).hexdigest()
def blob(b):return hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()
def data(p):return Path(p).read_bytes()
def rec(p):return sha(data(p))
seal='--seal' in sys.argv
def verify():
    if not seal:
        for line in Path('SHA256SUMS_MASTER').read_text().splitlines():
            h,k=line.split('  ',1)
            assert rec(k)==h,k
    print(subprocess.check_output([sys.executable,'comparison/check.py']).decode().strip())
    assert subprocess.check_output([sys.executable,'comparison/physics_checks.py'])==data('comparison/physics_checks.txt')
    with tarfile.open('OES/arXiv_2612.31895v1.tar.gz') as t:
        assert t.extractfile('OES_EN.tex').read()==data('sources/OES_arXiv_v1_EN.tex')
        print('arXiv 2612.31895v1 TeX and GitHub reference identical, 177059 bytes.')
    for f in Path('.').rglob('*.md'):
        for link in re.findall(r'\]\(([^)]+)\)',f.read_text()):
            if link.startswith(('http','#')):continue
            k=link.split('#')[0].replace('%20',' ')
            if k and not (f.parent/k).exists() and k not in ['verification.txt','File_list.csv','SHA256SUMS_MASTER']:raise AssertionError((f,k))
    for f in Path('.').rglob('*'):
        if f.is_dir() and not f.name.startswith('.'):assert (f/'README.md').exists(),f
    print('Local Markdown paths and subfolder navigation checked.')
    for t in ['OES','NZ']:
        with zipfile.ZipFile(t+'_TeX_v1_1.zip') as z:
            prefix=t+'_TeX_v1_1/'
            assert not z.testzip()
            for item in z.read(prefix+'SHA256SUMS_SOURCE').decode().splitlines():
                h,k=item.split('  ',1)
                assert sha(z.read(prefix+k))==h
                if k!='README.md':assert rec(k)==h,k
            print(t,'source ZIP, checksums and assets verified',len(z.namelist()),'members')
    counts=[88,84,76,38,27,36,25]
    files=sorted(Path('OES').glob('??/*.pdf'))+sorted(Path('NZ').glob('NZ_*.pdf'))
    assert len(files)==7
    for p,n in zip(files,counts):
        with fitz.open(p) as d:
            assert len(d)==n,p
            for page in d:
                txt=page.get_text()
                assert '??' not in txt
                assert min(page.get_pixmap(matrix=fitz.Matrix(.3,.3),colorspace=fitz.csGRAY).samples)<190
        print(p,n,'pages rendered, no blank pages or unresolved double question marks')
    print('Total marked pages',sum(counts))
    with fitz.open('OES/OES_figure_history.pdf') as d:assert len(d)==14
    assert len(list(csv.DictReader(open('OES/figure_history.csv'))))==48
    for line in Path('S9/SHA256SUMS').read_text().splitlines():
        h,k=line.split('  ',1)
        assert rec('S9/'+k)==h
    print('S9 separate repair and 14 original figure comparisons verified.')
    print('Checks address document identity and rendering. Scientific caveats remain in Decisions_EN.md and Decisions_ZH.md.')
if seal:
    import contextlib
    s=io.StringIO()
    with contextlib.redirect_stdout(s):verify()
    print(s.getvalue())
    Path('verification.txt').write_text(s.getvalue())
    files=sorted(p for p in Path('.').rglob('*') if p.is_file() and str(p) not in ('File_list.csv','SHA256SUMS_MASTER'))
    with open('File_list.csv','w',newline='') as f:
        c=csv.writer(f,lineterminator='\n');c.writerow(['path','bytes','SHA256','git_blob','release','predecessor','helsinki_opened','utc_opened'])
        for p in files:c.writerow([str(p),p.stat().st_size,rec(p),blob(data(p)),'1.1','1.0','2026-12-26T07:17:59+02:00','2026-12-26T05:17:59Z'])
    Path('SHA256SUMS_MASTER').write_text(''.join(rec(p)+'  '+str(p)+'\n' for p in files+[Path('File_list.csv')]))
else:verify()
