"""Reproduce the 15 rms errors and 15 standard errors of Table XXIII."""
import re,os,tempfile,shutil,subprocess,sys
from pathlib import Path
import pandas as pd
root=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory() as td:
 p=Path(td)/'UQ'
 for f in ('UQ/data/filters.csv','UQ/data/predictions.csv','LD2026/results/benchmark.csv'):
  target=Path(td)/f;target.parent.mkdir(exist_ok=True,parents=True);shutil.copyfile(root/f,target)
 subprocess.run([sys.executable,str(root/'UQ/paired.py')],cwd=p,check=True,stdout=subprocess.DEVNULL)
 d=pd.read_csv(p/'data/history.csv')
 pd.testing.assert_frame_equal(d,pd.read_csv(root/'UQ/data/history.csv'))
 for lang in ['EN','ZH']:
  s=(root/f'Literature/{lang}/OES_{lang}.tex').read_text()
  assert 'D_3' not in s and r'3.178\pm0.162' in s and r'2.446\pm0.125' in s
  rows=s.split(r'\label{histuq}')[1].split(r'\end{tabular}')[0].splitlines()[1:6]
  for i,line in enumerate(rows):
   a,b=[d[d.source==key].iloc[i] for key in ('AM20','AM26')]
   assert b.n_odd==1185
   expected=[f'{r.rms_MeV:.2f}\\pm{r.rms_MeV_SE:.2f}' for r in (a,b)]+[f'{b.odd_D3_keV:.1f}\\pm{b.odd_D3_keV_SE:.1f}']
   if i==4:expected[1]=f'{b.rms_MeV:.3f}\\pm{b.rms_MeV_SE:.3f}'
   assert [v.strip().strip('$') for v in line.rstrip('\\').split('&')[-3:]]==expected,(line,expected)
  print(lang,'Table XXIII: 15 rms errors, 15 bootstrap SEs and odd-N sample verified')
