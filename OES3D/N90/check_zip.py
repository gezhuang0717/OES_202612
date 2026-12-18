from pathlib import Path
import tempfile,zipfile,subprocess
for l in ['EN','ZH']:
 z=zipfile.ZipFile(f'../downloads/OES_bib_{l}.zip')
 expected=21 if l=='ZH' else 16
 assert len(z.namelist())==expected and all(z.read(x)==Path(x).read_bytes() for x in z.namelist())
 with tempfile.TemporaryDirectory() as d:
  z.extractall(d);p=Path(d)/l;f=f'OES_{l}'
  (p/(f+'.pdf')).unlink()
  subprocess.run(['tectonic',f+'.tex'],cwd=p,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
  def txt(x):return subprocess.check_output(['pdftotext',x,'-'],stderr=-3)
  assert txt(p/(f+'.pdf'))==txt(Path(l)/(f+'.pdf'))
  assert b'lab/#nuclear-3d-studio' in subprocess.check_output(['pdfinfo','-url',p/(f+'.pdf')],stderr=-3)
  print(l,expected,'files, clean rebuild text matches and JYU studio link present',flush=True)
