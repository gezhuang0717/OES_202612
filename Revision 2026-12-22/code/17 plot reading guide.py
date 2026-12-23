"""Fig. S35, the picture behind the filters: measured chains beside simple level sketches. Shared by the English and Chinese paper.
(a) one-neutron separation energy in Sn, (b) three-point staggering in Sn for even and odd N, (c) sketch of pair scattering in mid-shell and next to a closure,
(d) two-neutron separation energy in Zr and Mo, (e) odd-N staggering in Sn, Sb and Te, (f) sketch of the attraction between an unpaired proton and neutron.
Run:  python "17 plot reading guide.py"
Input: LD2026/input/mass_1.mas26 (read by script 2). Output: ../figures/S35.pdf and ../data for published cases/S35.csv (every plotted value).
To show other chains change Z and the range of N in the calls of `chain`. The sketches are drawings without data."""
import runpy,sys
from pathlib import Path
import numpy as np,pandas as pd,matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
H=Path(__file__).resolve().parent;sys.path.insert(0,str(H))
from restyle import closed
P=runpy.run_path(str(H/'2 plot 3D examples.py'));M,value=P['M26'],P['value'];B=H.parent;MN=M[(0,1)][0]
BLUE,RED,GREEN,INK='#0072B2','#D55E00','#009E73','#30363b';ROWS=[]
def chain(panel,f,Z,a,b,step=1):
    """value and uncertainty of filter f along the chain Z, from N=a to b"""
    o=[]
    for N in range(a,b+1,step):
        if f=='D3':v,u=value(M,'D3',Z,N)[:2]
        else:
            k=1 if f=='S1' else 2;x,y=M[(Z,N-k)],M[(Z,N)]
            if x[2] or y[2]:continue
            v,u=x[0]-y[0]+k*MN,np.hypot(x[1],y[1])
        if v==v:o.append((N,v,u));ROWS.append((panel,f,Z,N,'AME2026',v,u))
    return np.array(o).T
def line(ax,d,scale=1,**k):
    ax.plot(d[0],d[1]/scale,**{'lw':1.1,**k});ax.errorbar(d[0],d[1]/scale,d[2]/scale,ls='',color=k.get('color'),elinewidth=.8,capsize=1.5)
def note(ax,s,xy,at,**k):ax.annotate(s,xy,at,fontsize=6.6,ha=k.pop('ha','center'),va=k.pop('va','center'),color=INK,arrowprops=dict(arrowstyle='-',lw=.6,color='#6b747b',shrinkA=1,shrinkB=3),**k)
fig,A=plt.subplots(2,3,figsize=(7.2,5.3));fig.subplots_adjust(left=.072,right=.988,bottom=.082,top=.94,wspace=.30,hspace=.40);(a,b,c),(d,e,f)=A
# (a) zigzag and drop
s=chain('a','S1',50,74,86);ev=s[0]%2==0;a.axvline(82,ls=(0,(4,2.2)),lw=.8,color='#4d545a',zorder=.5)
a.plot(s[0],s[1]/1e3,color='#8a949b',lw=.9);a.plot(s[0][ev],s[1][ev]/1e3,'o',color=BLUE,ms=4.4);a.plot(s[0][~ev],s[1][~ev]/1e3,'o',mfc='white',mec=RED,mew=1.2,ms=4.4)
a.set(xlabel='$N$',ylabel='$S_n$ (MeV)',xlim=(73.3,86.7),ylim=(1.2,11.2));a.set_title('Sn: removing one neutron',fontsize=7.6)
a.text(73.9,10.15,'even $N$: the last\nneutron has a partner',fontsize=6.6,color=BLUE,va='center');a.text(73.9,3.55,'odd $N$: the last\nneutron is alone',fontsize=6.6,color=RED,va='center');note(a,'shell gap',(82.5,5.0),(84.7,7.9))
# (b) staggering split by parity
s=chain('b','D3',50,74,87);ev=s[0]%2==0;b.axvline(82,ls=(0,(4,2.2)),lw=.8,color='#4d545a',zorder=.5)
b.plot(s[0][ev],s[1][ev]/1e3,'-o',color=BLUE,ms=4.2,lw=1);b.plot(s[0][~ev],s[1][~ev]/1e3,'-o',color=RED,mfc='white',mew=1.2,ms=4.2,lw=1);b.errorbar(s[0],s[1]/1e3,s[2]/1e3,ls='',color=INK,elinewidth=.8,capsize=1.5)
b.set(xlabel='$N$',ylabel=r'$\Delta^{(3)}_n$ (MeV)',xlim=(73.3,87.7),ylim=(0,3.05));b.set_title('Sn: size of the zigzag',fontsize=7.6);b.text(73.9,2.35,'even $N$: pairing\nplus half the\nlevel spacing',fontsize=6.6,color=BLUE,va='center');b.text(73.9,.42,'odd $N$: mostly pairing',fontsize=6.6,color=RED,va='center');note(b,'half of\nthe gap',(82,2.47),(85.3,2.35))
# (c) level sketches
def level(ax,x,y,n=0,w=.62,col=INK):
    ax.plot([x-w/2,x+w/2],[y,y],color=col,lw=1.3,solid_capstyle='round')
    for i in range(n):ax.plot(x+(-.11 if i==0 else .11),y+.012,'o',ms=4.6,color=BLUE,zorder=3)
for q in(c,f):q.set_xticks([]);q.set_yticks([]);q.set(xlim=(0,2),ylim=(0,1.12))
for y,n in((.20,2),(.30,2),(.40,2),(.51,0),(.62,0),(.73,0)):level(c,.5,y,n)
for y,n in((.20,2),(.30,2),(.40,2),(.81,0),(.91,0)):level(c,1.5,y,n)
for y in(.51,.62,.73):c.annotate('',(.5+.36,y),(.5+.36,.40),arrowprops=dict(arrowstyle='-|>',lw=.9,color=GREEN,connectionstyle='arc3,rad=.35',mutation_scale=7))
c.annotate('',(1.5,.795),(1.5,.43),arrowprops=dict(arrowstyle='<->',lw=.8,color=RED,mutation_scale=7));c.text(1.55,.61,'gap',fontsize=6.8,color=RED,va='center');c.axvline(1,color='#d5dadd',lw=.8)
c.text(.5,.99,'middle of a shell',ha='center',fontsize=7);c.text(1.5,.99,'next to a closure',ha='center',fontsize=7);c.text(.5,.025,'many open levels:\npairs scatter easily',ha='center',va='bottom',fontsize=6,color=GREEN);c.text(1.5,.025,'open levels far\naway: less scattering',ha='center',va='bottom',fontsize=5.8,color=RED);c.set_title('Sketch: levels near the last pair',fontsize=7.6)
# (d) deformation
z,m=chain('d','S2',40,54,64),chain('d','S2',42,54,64);d.axvline(60,ls=(0,(1,1.3)),lw=1.1,color='#4d545a',zorder=.5);line(d,m,1e3,color='#7a858c',marker='s',ms=3.4,mfc='white');line(d,z,1e3,color=BLUE,marker='o',ms=3.8)
d.set(xlabel='$N$',ylabel='$S_{2n}$ (MeV)',xlim=(53.3,64.7),ylim=(9.6,18.4));d.set_title('Zr, Mo: removing two neutrons',fontsize=7.6);d.text(56.6,15.75,'Mo',fontsize=7.4,color='#5d686f');d.text(54.6,13.75,'Zr',fontsize=7.4,color=BLUE);note(d,'rise: deformation\nadds binding',(60.6,11.55),(62.55,16.9))
# (e) odd proton
for Z,co,mk,l,yt in((52,GREEN,'^','Te',.88),(50,BLUE,'o','Sn',.51),(51,RED,'s','Sb',.36)):
    s=chain('e','D3',Z,75,87,2);line(e,s,1e3,color=co,marker=mk,ms=4,mfc='white' if Z==51 else co);e.text(86.2,yt,l,fontsize=7.6,color=co,ha='center')
e.axvline(82,ls=(0,(4,2.2)),lw=.8,color='#4d545a',zorder=.5);e.set(xlabel='$N$ (odd)',ylabel=r'$\Delta^{(3)}_n$ (MeV)',xlim=(74.3,87.7),ylim=(0,1.5));e.set_title('Odd $N$: Sb below Sn and Te',fontsize=7.6)
D={(r[2],r[3]):r[5]/1e3 for r in ROWS if r[0]=='e'};y=(D[50,83]+D[52,83])/2;e.annotate('',(83.55,D[51,83]),(83.55,y),arrowprops=dict(arrowstyle='-|>',lw=1.1,color=INK,mutation_scale=8));e.plot([82.6,84.0],[y,y],color=INK,lw=.9,ls=(0,(2,1.2)));e.plot([83.2,83.9],[D[51,83]]*2,color=INK,lw=.6);e.text(83.8,.47,r'$C_\Delta$',fontsize=7.6,ha='left',va='center')
# (f) unpaired proton and neutron
def well(ax,x,p,n):
    for k,(xx,q,co) in enumerate(((x-.24,p,'#7a4fa3'),(x+.24,n,BLUE))):
        for i,y in enumerate((.16,.30,.44)):
            ax.plot([xx-.17,xx+.17],[y,y],color=INK,lw=1.2);num=2 if i<2 else q
            for j in range(num):ax.plot(xx+(0 if num==1 else (-.075,.075)[j]),y+.012,'o',ms=4.6,color=co,zorder=3)
        ax.text(xx,.075,'p' if k==0 else 'n',ha='center',fontsize=6.8,color=co)
well(f,.5,2,1);well(f,1.5,1,1);f.axvline(1,color='#d5dadd',lw=.8);t=np.linspace(0,1,120);f.plot(1.5-.21+.42*t,.452+.10*np.sin(np.pi*t)+.018*np.sin(14*np.pi*t),color=RED,lw=1);
f.text(.5,.99,'even $Z$, odd $N$',ha='center',fontsize=7);f.text(1.5,.99,'odd $Z$, odd $N$',ha='center',fontsize=7);f.text(.5,.80,'the odd neutron\nis alone',ha='center',va='center',fontsize=6.4);f.text(1.5,.80,'attraction returns\npart of the energy',ha='center',va='center',fontsize=6.4);f.set_title('Sketch: the last p and n',fontsize=7.6)
for q,l in zip(A.flat,'abcdef'):closed(q);q.tick_params(labelsize=7);q.xaxis.label.set_size(7.6);q.yaxis.label.set_size(7.6);q.text(-.035,1.035,f'({l})',transform=q.transAxes,fontsize=8.4,ha='right')
for q in(a,b,d):q.xaxis.set_major_locator(mpl.ticker.MultipleLocator(2))
e.set_xticks(range(75,88,2))
fig.savefig(B/'figures/S35.pdf');pd.DataFrame(ROWS,columns=['panel','filter','Z','N','table','value_keV','sigma_diag_keV']).to_csv(B/'data for published cases/S35.csv',index=False,float_format='%.4f')
