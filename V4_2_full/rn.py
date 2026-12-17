from legends import key as draw_key
from pathlib import Path
import numpy as np,pandas as pd,matplotlib.pyplot as plt
root=Path(__file__).parent
m={}
for l in (root/'data/mass_1.mas26').read_text(encoding='latin1').splitlines()[36:]:
 if '#' in l[28:54]:continue
 n,z=int(l[4:9]),int(l[9:14]);m[z,n]=(float(l[28:42]),float(l[42:54]))
rows=[]
for z,n in sorted(m):
 if z<8 or not all((z,n+j) in m for j in range(-3,2)):continue
 v,e=np.array([m[z,n+j] for j in range(-3,2)]).T
 s=v[:3]-v[2:]+2*m[0,1][0];d=np.diff(v,2)*(-1)**n/2
 r=s[1]-(s[0]+s[2])/2;w=np.array([-.5,1,0,-1,.5])
 assert abs(r-w@v)<1e-7 and abs((-1)**n*r-d[2]+d[0])<1e-7
 rows.append([z,n,*s,d[0],d[2],r,(-1)**n*r,np.linalg.norm(w*e)])
t=pd.DataFrame(rows,columns='Z N Sminus S2n Splus Dold D3 R Roes diag'.split());t.to_csv(root/'data/rn_complete_keV.csv',index=False)
print(len(t));print(t.query('Z==50 and 80<=N<=88 or Z==40 and 58<=N<=62 or Z==82 and 125<=N<=130').round(2).to_string(index=False))
four={(z,n) for z,n in m if z>=8 and all((z,n+j) in m for j in [-3,-2,0,1])}
print('four masses',len(four))
blue='#125c86';red='#b54319';dark='#233548'
for lang in ['EN','ZH']:
 zh=lang=='ZH'
 plt.rcParams.update({'font.family':'Noto Sans CJK JP' if zh else 'DejaVu Sans','font.size':8.6,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.7,'pdf.fonttype':3 if zh else 42,'axes.labelcolor':dark,'text.color':dark})
 def save(name):
  draw_key(f,name,zh,blue,red)
  for ext in ['png','pdf']:f.savefig(root/lang/'figures'/(name+'.'+ext),dpi=320,bbox_inches='tight',pad_inches=.05)
  plt.close(f)
 def style(a):
  a.grid(axis='y',color='#e0e6ea',linewidth=.55);a.set_axisbelow(True)
  if a.get_ylim()[0]<0:a.axhline(0,color='#87929a',lw=.65)
 f,ax=plt.subplots(2,2,figsize=(7.1,4.2),layout='constrained')
 for j,(z,n,name) in enumerate([(50,83,'Sn'),(40,59,'Zr')]):
  h=t.query('Z==@z').set_index('N');x=np.arange(n-1,n+2);a=ax[0,j];b=ax[1,j]
  a.plot(x,h.loc[x,'S2n']/1000,'o-',color=blue);a.plot(x[::2],h.loc[x[::2],'S2n']/1000,'--',color=dark)
  v=h.loc[n];a.plot([n,n],[v.S2n/1000,(v.S2n-v.R)/1000],color=red,lw=2.5);a.scatter(n,(v.S2n-v.R)/1000,facecolor='white',edgecolor=red,zorder=4)
  a.set_xticks(x);a.set_title('('+('a' if j==0 else 'b')+')  '+name+'     '+r'$R_n=$'+f'{v.R:+.1f} keV',loc='left',size=9)
  a.set_ylabel(r'$S_{2n}$ (MeV)')
  b.plot([n-2,n],[v.Dold,v.D3],'s-',color=red);b.set_xticks([n-2,n]);b.set_xlabel('中子数 $N$' if zh else 'Neutron number $N$');b.set_ylabel(r'$\Delta_n^{(3)}$ (keV)');b.set_ylim(0,1420)
  b.set_title('('+('c' if j==0 else 'd')+')  '+name+'     '+r'$R_n^{\mathrm{OES}}=$'+f'{v.Roes:+.1f} keV',loc='left',size=9)
  for k,y in [(n-2,v.Dold),(n,v.D3)]:b.annotate(f'{y:.1f}',(k,y),xytext=(7 if k<n else -7,6),ha='left' if k<n else 'right',textcoords='offset points')
  style(a);style(b)
 save('rn_geometry')
 f,ax=plt.subplots(3,3,figsize=(7.15,5.25),sharex='col',sharey='row',layout='constrained')
 for j,(z,c,name) in enumerate([(50,82,'Sn'),(82,126,'Pb'),(40,60,'Zr')]):
  h=t[(t.Z==z)&(abs(t.N-c)<=5)]
  for i,key in enumerate(['D3','R','Roes']):
   a=ax[i,j];a.axvline(c,color='#98a5ad',ls=':',lw=1)
   for p,col,mk in [(0,blue,'o'),(1,red,'s')]:
    u=h[h.N%2==p];a.errorbar(u.N,u[key]/1000,yerr=None if i==0 else u.diag/1000,fmt=mk+('-' if p==0 else '--'),ms=3.7,lw=1.1,color=col,capsize=2)
   if not j:a.set_ylabel([r'$\Delta_n^{(3)}$',r'$R_n$',r'$R_n^{\mathrm{OES}}$'][i]+' (MeV)')
   if i==0:a.set_title('('+chr(97+j)+')  '+name+'   $Z='+str(z)+'$',loc='left',size=9.5)
   if i==2:a.set_xlabel('中子数 $N$' if zh else 'Neutron number $N$')
   a.set_xticks(np.arange(c-4,c+5,2));style(a)
 save('rn_chains')
 f,ax=plt.subplots(2,3,figsize=(7.15,3.8),sharex=True,sharey='row',layout='constrained')
 x=np.arange(-11,12);n=x[3:-1]
 for j,(slope,kink) in enumerate([(0,0),(60,0),(0,1000)]):
  mass=10*x*x-(1000+slope*x)*(1+(-1.)**x)/2+kink*np.maximum(x,0)
  d=np.diff(mass,2)*(-1.)**x[1:-1]/2;r=(d[2:]-d[:-2])*(-1.)**n
  if j<2:assert np.allclose(r*(-1.)**n,2*slope)
  for i,y in enumerate([r,r*(-1.)**n]):
   a=ax[i,j];a.plot(n,y,('o-' if i==0 else 's-'),color=[blue,red][i],ms=3,lw=1);a.set_ylim(-600,600);style(a);a.set_xticks([-8,-4,0,4,8])
   if not j:a.set_ylabel([r'$R_n$',r'$R_n^{\mathrm{OES}}$'][i]+' (keV)')
   if i:a.set_xlabel(r'$N-N_0$')
   else:a.set_title('('+chr(97+j)+')  '+(['恒定交错','线性变化','斜率突变'] if zh else ['Constant gap','Linear gap','Slope break'])[j],loc='left',size=9)
 save('rn_controls')
for z,c in [(50,82),(82,126)]:
 # D3(c+2)-D3(c-2) uses c-3,c-2,c-1,c+1,c+2,c+3
 w=np.array([-.5,1,-.5,.5,-1,.5])
 v,e=np.array([m[z,c+j] for j in [-3,-2,-1,1,2,3]]).T
 assert abs(w@v-t[(t.Z==z)&t.N.isin([c,c+2])].Roes.sum())<1e-7
 print(z,w@v,np.linalg.norm(w*e),abs(w)@e)
