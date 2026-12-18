"""Reproduce the two-axis check and propagate the same input errors on both axes."""
from pathlib import Path
import sys, csv, io, zipfile
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parent/'analysis'))
from oes import filters as f, data
t=data.read_any('analysis/data/ame2026/mass_1.mas26')
raw=zipfile.ZipFile('OES3D/N90/Cov/covariance.zip').read('covariance.mas26')
i,j,v=np.loadtxt(io.BytesIO(raw),skiprows=5).T
ids,ix=np.unique(i,return_inverse=True)
jx=np.searchsorted(ids,j)
assert np.all(ids[jx]==j)
C=np.full((len(ids),len(ids)),np.nan)
C[ix,jx]=C[jx,ix]=v*.00093149410242**2
loc={k:t for t,k in enumerate(ids)}
def uc(w):
 idx=[loc.get(10000*(z+n)+10*z) for z,n in w]
 if None in idx:return ''
 b=C[np.ix_(idx,idx)]
 assert np.linalg.eigvalsh(b).min()>-1e-8
 a=np.array(list(w.values()))
 return np.sqrt(a@b@a)
rows=[]
for z,n in sorted(t):
 k,l=[f.k_CD(z,n,i) for i in 'np']
 b,c=[f.evaluate(t,z,n,i) for i in (k,l)]
 if not (b and c):continue
 s=(-1)**(z+n)
 assert k=={p:s*a for p,a in l.items()} and len(k)==9
 assert b[1]>0 and np.isclose(b[1],c[1])
 w={(z+i,n+j):a for (i,j),a in k.items()}
 rows.append([z,n,int(b[2]),b[0],c[0],s,b[1],uc(w),abs(b[0]-s*c[0])])
with open('Literature/evidence/contrast.csv','w') as fp:
 out=csv.writer(fp);out.writerow('Z N all_nonextrapolated Cn_keV Cp_keV sign u_diag_keV u_cov_keV abs_roundoff_keV'.split());out.writerows(rows)
print('complete grids, nonextrapolated, covariance available, max absolute roundoff (keV)',len(rows),sum(r[2] for r in rows),sum(r[7]!='' for r in rows),max(r[-1] for r in rows))
assert len(rows)==3131 and sum(r[2] for r in rows)==2015 and max(r[-1] for r in rows)<1e-9
for z in [40,42,44]:
 k={(0,-2):1,(0,0):-2,(0,2):1}
 print('Z, N=59, gap (keV), diagonal u, nonextrapolated, covariance u (blank if incomplete)',z,f.evaluate(t,z,59,k),uc({(z,59+j):v for (_,j),v in k.items()}))
for n in range(56,64):print('Zr N, increment (keV), diagonal u, nonextrapolated',n,f.evaluate(t,40,n,f.k_Roes(40,n,'n')))
# Chain observables and shared-mass uncertainties of the stated averages.
from collections import defaultdict
def kernel(z,n,key):
 if key=='gap':k={(0,-2):1,(0,0):-2,(0,2):1}
 else:k=f.FILTERS[key](z,n,'n')
 return {(z+i,n+j):a for (i,j),a in k.items()}
def stats(w):
 if not all(i in t and not t[i].extrapolated for i in w):return None
 return sum(t[i].me*a for i,a in w.items()),sum((t[i].sigma*a)**2 for i,a in w.items())**.5,uc(w)
def avg(z,lo,hi,key,ref=None):
 w=defaultdict(float)
 for n in range(lo,hi+1):
  for iz,s in [(z,1)]+([(ref,-1)] if ref else []):
   for i,x in kernel(iz,n,key).items():w[i]+=s*x/(hi+1-lo)
 return stats({i:x for i,x in w.items() if abs(x)>1e-12})
with open('Literature/evidence/chains_u.csv','w') as fp:
 out=csv.writer(fp);out.writerow('Z N_low N_high filter reference_Z value_keV u_diag_keV u_cov_keV'.split())
 for z in [20,22,24,28,29,30,40,42,44,50,51,52,62,64,66,82,83,84]:
  for n in sorted(j for i,j in t if i==z):
   for key in ['gap','D3','Roes','R']:
    a=stats(kernel(z,n,key))
    if a:out.writerow([z,n,n,key,'',*a])
 for z,lo,hi,k,ref in [(28,32,44,'D3',29),(30,32,44,'D3',29)]+[(z,l,h,'Roes',None) for z in [82,83,84] for l,h in [(114,122),(129,132)]]:
  a=avg(z,lo,hi,k,ref);print(z,lo,a)
  if a:out.writerow([z,lo,hi,k,ref,*a])
