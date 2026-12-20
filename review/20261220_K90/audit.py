"""From review/20261220_K90 run python audit.py on the original e5b58e2 files."""
from pathlib import Path
import numpy as np, pandas as pd, fitz, hashlib, zipfile
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, Normalize
from mpl_toolkits.mplot3d import proj3d
import sys
P=Path(__file__).resolve().parent
R=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P.parents[1]
A=R/'OES3D/N90'
D=pd.read_csv(A/'K.csv').sort_values(['Z','N']).reset_index(drop=True)
G=pd.read_csv(A/'gaps.csv').set_index(['Z','N'])
C={(p.Z,p.N1,p.N2):p.cov_keV2 for p in pd.read_csv(A/'Cov/blocks.csv').itertuples()}
M={}
for s in (R/'LD2026/input/mass_1.mas26').read_bytes().splitlines()[36:]:
 if not s.strip() or b'#' in s[28:54]:continue
 M[int(s[9:14]),int(s[4:9])]=[float(s[28:42]),float(s[42:54])]
w=np.array([-.5,.5,1,-1,-.5,.5])
def covariance(z,ns,weights):
 try: V=np.array([[C[z,min(i,j),max(i,j)] for i in ns] for j in ns])
 except KeyError:return np.nan
 assert np.linalg.eigvalsh(V).min()>-1e-8
 return np.sqrt(weights@V@weights)
valid={(z,n) for z in range(54,67) for n in range(86,97) if all((z,i) in M for i in range(n-3,n+3))}
assert len(valid)==len(D)==130 and valid==set(zip(D.Z,D.N))
def close(a,b,t=1e-6):np.testing.assert_allclose(a,b,rtol=0,atol=t,equal_nan=True)
records=[]
for z,n in sorted(valid):
 ns=range(n-3,n+3)
 m,s=np.array([M[z,i] for i in ns]).T
 # Separate neutron rest-mass terms cancel from each gap.
 S=m[:-2]-m[2:]
 prev,now=S[:2]-S[2:]
 k=(now-prev)/2
 u=np.linalg.norm(w*s)
 f=covariance(z,ns,w)
 r=G.loc[z,n]
 close([prev,now,k,u],[r.gap_Nminus1_keV,r.gap_N_keV,r.K_keV,r.sigma_K_diag_keV])
 records.append([z,n,n+.5,n-1,n,n-.5,n-3,n+2,prev,now,k,w@m,u,f])
T=pd.DataFrame(records,columns='Z N x gap_from gap_to midpoint mass_first mass_last previous_keV current_keV K_keV kernel_keV diagonal_keV full_keV'.split())
close(T[['x','K_keV','kernel_keV','diagonal_keV','full_keV']],D[['x','measured','measured','diag','full']])
assert T.full_keV.count()==44
T.to_csv(P/'centres.csv',index=False,float_format='%.9f')
print('max |K-computed vs table| keV',abs(T.K_keV-D.measured).max(),'max |kernel-gap|',abs(T.K_keV-T.kernel_keV).max())
print('extrema',T.K_keV.min(),T.K_keV.max(),'max diagonal deviation',abs(T.diagonal_keV-D.diag).max(),'max full deviation',abs(T.full_keV-D.full).max())
B=pd.read_csv(A/'Cov/chains.csv').set_index('Z')
for z in range(54,67):
 ns=range(86,93,2)
 m,s=np.array([M[z,i] for i in ns]).T
 v=np.array([-1,3,-3,1])
 close([v@m,np.linalg.norm(v*s),covariance(z,ns,v)],B.loc[z,['value_keV','diag_keV','full_keV']].to_numpy(float))
 close(v@m,2*D[(D.Z==z)&D.N.isin([89,90])].measured.sum())
print('13 even-gap differences reproduced, complete covariance',B.full_keV.count())
cmap=LinearSegmentedColormap.from_list('K',['#123b78','#1976b5','#70b8db','#f6f7f5','#f8b37c','#de552e','#981937'])
norm=Normalize(-520,520)
def rgb(k):return cmap(norm(k))[:3]
def audit(path):
 doc=fitz.open(path)
 p=doc[0];ds=p.get_drawings()
 # Decode original vector objects independently of plotting-data order.
 cells=[i for i in ds if abs(i['rect'].width-29.135)<.001 and abs(i['rect'].height-19.076)<.001]
 assert len(cells)==143
 got=set()
 for i in cells:
  a=i['rect'];x=86+((a.x0+a.x1)/2-415.584)/(320.4864/11)
  z=53.5+(275.8536-(a.y0+a.y1)/2)/(247.9896/13)
  key=round(z),int(x)
  close([z,x],[key[0],key[1]+.5],1e-5)
  assert key not in got
  got.add(key)
  if key in valid:close(i['fill'],rgb(G.loc[key].K_keV))
  else:assert i['fill'] is None
 for x0,y0,h in [(532.1245,27.864,247.9896),(175.83185,341.334,85.914),(534.50708,341.334,85.914)]:
  assert any(abs(i['rect'].x0-x0)<.001 and abs(i['rect'].y0-y0)<.001 and abs(i['rect'].height-h)<.001 and i['rect'].width==0 and i['dashes']!='[] 0' for i in ds)
 dots=[i for i in ds if abs(i['rect'].width-5.568)<.001 and i['rect'].y0>340]
 assert len(dots)==20
 for row in D[D.Z.isin([56,62])].itertuples():
  x0=60.6528 if row.Z==56 else 419.328
  x=x0+(row.x-86)*316.7424/11
  y=384.291-row.measured*85.914/700
  g,=[i for i in dots if abs(i['rect'].x0+2.784-x)<.001]
  close(g['fill'],rgb(row.measured))
  close((g['rect'].y0+g['rect'].y1)/2,y,.001)
  bar,=[i['rect'] for i in ds if abs(i['rect'].x0-x)<.001 and i['rect'].width==0 and i['rect'].y0>340 and i['rect'].y1<427]
  close([bar.y0,bar.y1],[y-row.diag*85.914/700,y+row.diag*85.914/700],.001)
 # Match all projected end faces, including those obscured by foreground bars.
 fig=plt.figure(figsize=(10.4,6.45),dpi=72)
 ax=fig.add_axes([-.03,.366,.54,.608],projection='3d')
 ax.set_proj_type('ortho');ax.view_init(27,-60);ax.set_box_aspect((1.12,1,1.12),zoom=1.02)
 ax.set(xlim=(86,97),ylim=(53.5,66.5),zlim=(-560,560))
 fig.canvas.draw()
 faces=[i for i in ds if i['width']==.25 and abs(i['rect'].width-15.6444)<.001]
 assert len(faces)==260
 for t in D.itertuples():
  for height in (0,t.measured):
   X,Y,_=proj3d.proj_transform(t.x,t.Z,height,ax.get_proj())
   u,v=ax.transData.transform([X,Y])
   j,=[k for k,i in enumerate(faces) if abs((i['rect'].x0+i['rect'].x1)/2-u)<.001 and abs((i['rect'].y0+i['rect'].y1)/2-(464.4-v))<.001]
   close(faces.pop(j)['fill'],rgb(t.measured))
 plt.close(fig)
 print(path.name,hashlib.sha256(path.read_bytes()).hexdigest(),'PASS 260 end faces, 130 fills, 13 missing, 20 markers and uncertainties, 3 guides')
if __name__=='__main__':
 for l in ['EN','ZH']:
  pdf=R/f'Literature/{l}/figures/K90.pdf'
  audit(pdf)
  with zipfile.ZipFile(R/f'downloads/submission/OES_{l}_submission.zip') as ar:
   assert ar.read('figures/K90.pdf')==pdf.read_bytes()
   src=ar.read(f'OES_{l}.tex').decode()
   assert (r'from $N$ to $N+1$' if l=='EN' else r'从 $N$ 到 $N+1$') in src.split(r'\includegraphics[width=.95\textwidth]{K90}')[1].split(r'\label{fig:K90}')[0]
   print(l,'caption FAIL in baseline ZIP, see proposed correction')
