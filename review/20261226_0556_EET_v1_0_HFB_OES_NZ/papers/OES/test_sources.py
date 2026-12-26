"""Read-only test of OES_sources.patch against a pinned OES_202612 checkout or extracted text files.
Use python test_sources.py /path/to/OES_202612 . Does not edit the checkout.
"""
import ast, difflib, hashlib, shutil, subprocess, sys
from pathlib import Path
from tempfile import TemporaryDirectory
root=Path(sys.argv[1]).resolve()
part=Path("Revision 2026-12-22/text")
patch=Path(__file__).with_name("OES_sources.patch").resolve()
expected={
'abstract_EN.tex':'9399e26147c1165a4e143155232940b62cbda03e',
'abstract_ZH.tex':'fc95eeb0ba754a4177934248d3cd8c2f797801d4',
'cases_EN.tex':'b33f558cada7d1b031b0c144faf93795ea43ce5e',
'cases_ZH.tex':'f9feafc5b369f2f503e66f106055eb8de01ddd23',
'closures_EN.tex':'bf11524416f9549ea394190089a268097d0f11b4',
'closures_ZH.tex':'1c8c9876a3ec47f2823f89f510777e078991201f',
'parity1_EN.tex':'a8033bfc4a61540a5648c997dbcbd964a43a26d5',
'parity1_ZH.tex':'c2db03b31afe9a15e072f527591bd608170e12d4',
'parity2_EN.tex':'adf4c62df760922eac62d808c1f677d4726b9695',
'parity2_ZH.tex':'de812dc022bad4bf42788da27825822ed1790c76',
'edits.py':'e32e85bd4874ba3b263048eca5e7860c09fbb19c',
'physics.py':'12abec1f8650b1731b2d3e5894228d1baf68ed11'
}
def blob(f):
    b=f.read_bytes()
    return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
with TemporaryDirectory() as d:
    basedir=Path(d)/part
    basedir.mkdir(parents=True)
    for name,h in expected.items():
        assert blob(root/part/name)==h, 'Unexpected source '+name
        shutil.copyfile(root/part/name,basedir/name)
    def apply(*args):
        subprocess.run(['git','apply',*args,str(patch)],cwd=d,check=True)
    apply('--check')
    apply()
    for name,h in expected.items():
        f=basedir/name;v=f.read_text(encoding="utf-8")
        assert blob(f)!=h
        if name.endswith('.py'):ast.parse(v)
        if name.endswith('.tex'):
            assert v.count('$')%2==0 and v.count('{')==v.count('}'),name
        for claim in ['excludes independent fluctuations of the odd-neutron energy','排除了奇中子能量的相互独立涨落','would be enough to choose','即足以区分','Independent fluctuations are excluded.']:
            assert claim not in v
    for anchor in ['fig:S33','fig:S34']:
        assert (basedir/'physics.py').read_text(encoding='utf-8').count('ref{'+anchor+'}')>=2
    apply('--reverse','--check')
    apply('--reverse')
    for name,h in expected.items():
        assert blob(basedir/name)==h
    print('12 file blobs matched. Forward and reverse application, Python parsing, TeX delimiter and wording checks passed.')
