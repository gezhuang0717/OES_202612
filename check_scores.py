"""Recompute the min/max in Table III and all global and regional scores."""
from pathlib import Path
import pandas as pd
import re
M=pd.read_csv('analysis/results/ame2026/v5_skill_values.csv')
def scores(d):
 y=d.exp
 return [f'{1-((d[m]-y)**2).sum()/((y-y.mean())**2).sum():.2f}' for m in M.columns[-4:]]
def table(name,n):
 b=s.split('label{tab:'+name+'}')[1].split('end{tabular}')[0]
 return [[re.sub(r'\\textbf\{(.*?)\}',r'\1',t.strip()).replace('$-$','-') for t in a.split('&')] for a in b.splitlines() if a.count('&')==n and a.startswith('$') for a in [a.split(chr(92)*2)[0]] if not a.startswith('$F$')]
for l in ['EN','ZH']:
 s=Path(f'Literature/{l}/OES_{l}.tex').read_text()
 A=table('filters',9); B=table('skill',10); R=table('regional',6)
 assert (len(A),len(B),len(R))==(10,10,25),(len(A),len(B),len(R))
 for f,a,b in zip('D3 D4 D5 d2n dVpn Roes K Abar G CD'.split(),A,B):
  d=M[M.filt==f];u=scores(d)
  bounds=sorted(u,key=float)
  assert len(d)==int(b[1]) and b[3::2]==u,(f,b,u)
  assert a[-1]==bounds[0]+'--'+bounds[-1],(a[-1],bounds)
  print(l,f,a[-2],len(d),a[-1],*u)
 for j,row in enumerate(R):
  f=['D3','d2n','dVpn','Roes','CD'][j//5]
  lo,hi=[(0,60),(60,100),(100,150),(150,200),(200,400)][j%5]
  d=M[(M.filt==f)&(M.A>=lo)&(M.A<hi)]
  assert int(row[2])==len(d) and row[3:]==scores(d),(row,f,scores(d))
 print(l,'10 ranges, 40 global and 100 regional scores verified')
import sys
sys.path.insert(0,"Literature/axes")
from bootstrap_scores import scores as paired_scores
d=paired_scores()
pd.testing.assert_frame_equal(d,pd.read_csv('Literature/axes/fig2c.csv'))
print("Fig. 2(c): 80 scores and 80 paired chain-bootstrap intervals verified.")
