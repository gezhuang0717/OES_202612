"""Offline byte checks, patch round trips and optional independent numerical rerun. Python 3.10+ and Git."""
from pathlib import Path
import tempfile,hashlib,subprocess,csv,json,shutil,sys,os
root=Path(__file__).resolve().parent
def sha(f):
 return hashlib.sha256(f.read_bytes()).hexdigest()
def inventory(d):
 return {p.relative_to(d).as_posix():sha(p) for p in d.rglob('*') if p.is_file() and not set(p.parts).intersection({'.pytest_cache','__pycache__','.git'})}
def verify():
 meta=root/'SHA256.csv'
 if meta.exists():
  with meta.open(encoding='utf-8') as f: rows=list(csv.DictReader(f))
  for r in rows:
   p=root/r['path']
   if not p.is_file() or p.stat().st_size!=int(r['bytes']) or sha(p)!=r['sha256']:raise ValueError(r['path'])
  print('Verified',len(rows),'manifest entries')
 else:raise FileNotFoundError(meta)
def gitpath(d,patch,*flags):
 subprocess.run(['git','apply','--whitespace=nowarn',*flags,str(root/patch)],check=True,cwd=d)
def patches():
 for folder,files in [('original',['corrections/website.patch']),('papers',['papers/OES/OES_sources.patch','papers/NZ/nz_source.patch'])]:
  with tempfile.TemporaryDirectory() as t:
   work=Path(t)/'check'
   shutil.copytree(root/'records'/folder,work)
   before=inventory(work)
   if folder=='papers':
    for name,value in json.loads((root/'records/paper_sources.json').read_text()).items():
     b=(work/name).read_bytes()
     assert hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()==value
   for patch in files:
    gitpath(work,patch,'--check')
    gitpath(work,patch)
   after=inventory(work)
   if folder=='original':
    with (root/'corrections/website_changes.csv').open() as f:
     for line in csv.DictReader(f):
      name=line['path']
      assert before.get(name,'')==line['before_sha256'] and after[name]==sha(root/'website'/name)==line['after_sha256'], name
   for patch in files[::-1]:
    gitpath(work,patch,'--reverse','--check')
    gitpath(work,patch,'--reverse')
   assert before==inventory(work)
   print(folder,'applied and reversed, byte exact,',len([k for k in after if before.get(k)!=after[k]]),'files')
def rerun():
 import restore_inputs as restore
 absent=sorted(f for f in restore.FILES if not (root/'source'/f).is_file())
 if absent:raise SystemExit("Run python restore_inputs.py first. See RESTORE_EN.md / RESTORE_ZH.md.")
 with tempfile.TemporaryDirectory() as t:
  work=Path(t)/'rerun'
  for d in ['analysis','records','source','website','papers/OES','papers/NZ']:
   shutil.copytree(root/d,work/d,ignore=shutil.ignore_patterns('*.log','*.pdf','*.png','__pycache__','.pytest_cache'))
  def run(d,*cmd):
   subprocess.run(cmd,cwd=work/d,check=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTEST_DISABLE_PLUGIN_AUTOLOAD':'1'})
  py=sys.executable
  run('source',py,'-m','unittest','-v','test_provenance')
  run('source',py,'check_tables.py','rerun')
  assert inventory(work/'source/rerun')==inventory(root/'source/controls')
  run('website',py,'tools/import_hfb17.py','../source/hfb17.o2','../source/hfb17.lme','--out','../restored')
  for p in (work/'restored').iterdir():assert sha(p)==sha(root/'website/tools/data/massmodels'/p.name)
  model_files=inventory(work/'website/static/data')
  run('website',py,'tools/make_mass_models.py')
  assert model_files==inventory(work/'website/static/data')
  run('website',py,'-m','pytest','-q','-p','no:cacheprovider','tests')
  run('website','node','--test','tests/hfb_identity.test.cjs')
  run('analysis',py,'impact.py')
  assert inventory(work/'results')==inventory(root/'results')
  run('analysis','node','compare_filters.cjs')
  run('papers/OES',py,'test_sources.py',str(work/'records/papers'))
  run('papers/OES',py,'review_checks.py')
  def csv_rows(p):
   with p.open(encoding='utf-8',newline='') as f:return list(csv.reader(f))
  a=csv_rows(work/'papers/OES/checks/S33.csv')
  b=csv_rows(work/'website/static/oes/paper/data/S33_precision.csv')
  assert len(a)==len(b)==912
  for i,j in zip(a,b):
   assert len(i)==len(j)
   for u,v in zip(i,j):
    if u!=v: assert abs(float(u)-float(v))<1e-7
  run('papers/NZ',py,'nz_recheck.py')
  run('papers/NZ',py,'number_inventory.py')
  print('Offline rerun completed. The browser, TeX and full manuscript builds are separate.')
if __name__=='__main__':
 if not __debug__:raise SystemExit('Run without -O')
 verify()
 patches()
 if '--rerun' in sys.argv:rerun()
