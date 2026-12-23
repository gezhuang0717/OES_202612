"""Draw main-text Figs. 6 and 8 and supplemental Fig. S15.
Run "1 statistics.py" first, then:  python "3 plot figures 6 8 and S15.py"
Inputs: ../results/*.csv, ../results/numbers.json, ../inputs/model_window_means.csv, UQ/data/filters.csv
Output: ../figures/figD6_closures_EN.pdf, _ZH.pdf, figE6_parity_EN.pdf, _ZH.pdf, S15.pdf
Titles and labels: edit the dictionary ZH for Chinese and the T('...') strings for English."""
import json
from pathlib import Path
import numpy as np,pandas as pd,matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from scipy import stats
import sys
H=Path(__file__).resolve().parent;sys.path.insert(0,str(H))
from restyle import restyle,dump;import guides
R=H.parents[1];B=H.parent;FIG=B/'figures';RES=B/'results'
J=json.load(open(RES/'numbers.json'));MOD=['WS4','HFB-27','FRDM-2012','BSkG4']
COL={'AME2026':'black','WS4':'#0072B2','HFB-27':'#D55E00','FRDM-2012':'#009E73','BSkG4':'#CC79A7'}
MK={'AME2026':'o','WS4':'s','HFB-27':'^','FRDM-2012':'D','BSkG4':'v'}
CC={28:'#E69F00',50:'#0072B2',82:'#009E73',126:'#CC79A7'}
ZH={'Mean staggering, matched chains':'匹配链的平均奇偶交错','Change of the mean increment':'平均增量的变化','Window means':'窗口均值','Window below $Z=82$':'$Z=82$ 下方窗口','distance from closure':'距壳闭合的距离','below':'下方','above':'上方','95%':'95%','simultaneous':'联合','mean':'均值','single chain':'单条链',
 'Spread by parity':'按奇偶性的离散','Signed contrast':'带符号对比','Correlation two neutrons apart':'相隔两个中子的相关','Mass-uncertainty limit':'质量不确定度上限','even $N$':'偶 $N$','odd $N$':'奇 $N$','even $N$, $\\sigma_E$ (keV)':'偶 $N$，$\\sigma_E$ (keV)','odd $N$, $\\sigma_O$ (keV)':'奇 $N$，$\\sigma_O$ (keV)','correlation coefficient':'相关系数','largest input uncertainty (keV)':'输入质量的最大不确定度 (keV)','all':'全部','$N-Z\\geq4$':'$N-Z\\geq4$','all pairs':'全部对','independent, odd $N$':'独立涨落，奇 $N$'}
def style(zh):
    mpl.rcParams.update({'font.family':['Noto Sans CJK SC','DejaVu Sans'] if zh else 'DejaVu Sans','mathtext.fontset':'dejavusans','font.size':7.5,'axes.labelsize':8,'axes.titlesize':8,'axes.titlelocation':'left','legend.fontsize':7,'xtick.labelsize':7,'ytick.labelsize':7,'axes.linewidth':.8,'legend.frameon':False,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False,'xtick.major.width':.6,'ytick.major.width':.6,'axes.unicode_minus':False})
def bars(ax,x,m,ci,sim=None,c='black',**k):
    if sim is not None:ax.plot([x,x],sim,c='#8a97a1',lw=.8)
    ax.plot([x,x],ci,c=c,lw=1.7,solid_capstyle='butt');ax.plot(x,m,'o',mec=c,**{**dict(mfc=c,ms=4,mew=.9,zorder=5),**k})
def fig6(zh,check):
    T=lambda s:ZH[s] if zh else s
    F=pd.read_csv(R/'UQ/data/filters.csv');D=F[(F['filter']=='D3')&(F.axis=='n')].pivot(index='Z',columns='N',values='measured')
    mt=pd.read_csv(RES/'matched closures.csv');mt=mt[mt.window=='mirrored'];sw=pd.read_csv(RES/'single windows.csv');mw=pd.read_csv(B/'inputs/model_window_means.csv')
    f,ax=plt.subplots(2,2,figsize=(7.2,5.7),width_ratios=[1.12,1]);a=ax[0,0];out=[]
    for i,M in enumerate((28,50,82,126)):
        ch=[int(z) for z in mt[(mt.axis=='n')&(mt.M==M)].chains.iloc[0].split()];q=D.loc[ch,range(M-6,M+7)];x=np.arange(-6,7)+(i-1.5)*.1
        n=q.count();e=q.std(ddof=1)/n**.5;y=q.mean().where(n==len(ch))/1000;out+=[dict(M=M,distance=d,mean_keV=1000*v,se_keV=s,n=k) for d,v,s,k in zip(range(-6,7),y,e,n)]
        a.errorbar(x,y,yerr=e/1000,fmt='-'+'osD^'[i],c=CC[M],ms=3.2,lw=1,elinewidth=.7,label=f'$N={M}$')
    pd.DataFrame(out).to_csv(RES/'valley profile.csv',index=False,float_format='%.3f')
    for lo,hi in ((-6.45,-4.55),(-2.45,-.55),(.55,2.45),(4.55,6.45)):a.axvspan(lo,hi,color='#eef2f4',lw=0,zorder=0)
    guides.line(a,0,'C','$N=M$')
    a.set(ylabel=r'$\Delta^{(3)}_n$ (MeV)',ylim=(.2,None),xticks=range(-6,7,2));a.set_xlabel(T('distance from closure')+' $N-M$');a.legend(ncol=2,loc='upper right',handlelength=1.4,columnspacing=.9);a.set_title('(a) '+T('Mean staggering, matched chains'))
    b=ax[0,1];w=F[(F['filter']=='Roes')&(F.Z>=8)]
    for i,r in enumerate(mt[mt.axis=='n'].itertuples()):
        t=w[w.axis=='n'].pivot(index='Z',columns='N',values='measured').loc[[int(z) for z in r.chains.split()]]
        v=(t[range(r.M+3,r.M+7)].mean(axis=1)-t[range(r.M-4,r.M)].mean(axis=1)).values;b.plot(i+.22+.12*np.linspace(-1,1,len(v)),np.sort(v),'o',ms=2.6,mfc='white',mec=CC[r.M],mew=.8)
        bars(b,i-.12,r.mean,(r.t95_lo,r.t95_hi),(r.sim_lo,r.sim_hi),CC[r.M])
    b.axhline(0,c='black',lw=.6);b.set(xticks=range(4),xticklabels=[f'$N={M}$' for M in(28,50,82,126)],xlim=(-.5,3.6),ylabel=r'$\Delta\langle R^{\mathrm{OES}}_n\rangle$ (keV)');b.set_title('(b) '+T('Change of the mean increment'))
    b.legend(handles=[Line2D([],[],c='black',lw=1.7,marker='o',ms=4,label=T('mean')+', '+T('95%')),Line2D([],[],c='#8a97a1',lw=.8,label=T('simultaneous')),Line2D([],[],ls='',marker='o',mfc='white',mec='black',ms=2.8,label=T('single chain'))],loc='lower right',handlelength=1.2)
    c=ax[1,0];K=[('n',28),('n',50),('n',82),('n',126),('p',28),('p',50),('p',82)]
    for i,(x,M) in enumerate(K):
        for j,s in enumerate(('below','above')):
            r=sw[(sw.axis==x)&(sw.M==M)&(sw.side==s)].iloc[0];X=i+(j-.5)*.36;bars(c,X,r['mean'],(r.t95_lo,r.t95_hi),(r.sim_lo,r.sim_hi),mfc='white' if j==0 else 'black')
            q=mw[(mw.axis==x)&(mw.M==M)&(mw.side==s)].iloc[0]
            for k,m in enumerate(MOD):c.plot(X+(2*j-1)*(.09+.045*k),q[m],MK[m],c=COL[m],ms=2.3)
    c.axhline(0,c='black',lw=.6);c.axvline(3.5,c='black',lw=.6,ls='--');c.set(xticks=range(7),xticklabels=[('$N' if x=='n' else '$Z')+f'={M}$' for x,M in K],xlim=(-.55,6.55),ylabel=r'$\langle R^{\mathrm{OES}}\rangle$ (keV)');c.set_title('(c) '+T('Window means'))
    c.legend(handles=[Line2D([],[],ls='',marker='o',mfc='white',mec='black',ms=4,label=T('below')),Line2D([],[],ls='',marker='o',c='black',ms=4,label=T('above'))]+[Line2D([],[],ls='',marker=MK[m],c=COL[m],ms=3,label=m) for m in MOD],ncol=3,loc='upper center',bbox_to_anchor=(.5,-.11),handletextpad=.2,columnspacing=1)
    d=ax[1,1];t=F[(F['filter']=='Roes')&(F.axis=='p')].pivot(index='N',columns='Z',values='measured')[[77,78,79,80]].dropna()
    d.axvspan(101.5,114.5,color='#f8e6da',lw=0,zorder=0);guides.draw(d,'N',95,117,(77,80))
    for z,m,k,n in((77,'o','#E69F00','Ir'),(78,'s','#0072B2','Pt'),(79,'^','#009E73','Au'),(80,'D','#CC79A7','Hg')):d.plot(t.index,t[z],m,c=k,ms=2.8,label=f'{n} ($Z={z}$)')
    d.plot(t.index,t.mean(axis=1),c='black',lw=1.2,label=T('mean'));d.axhline(0,c='black',lw=.6);d.set(xlabel='$N$',ylabel=r'$R^{\mathrm{OES}}_p$ (keV)');d.set_title('(d) '+T('Window below $Z=82$'));d.legend(ncol=3,loc='upper center',bbox_to_anchor=(.5,-.19),handletextpad=.3,columnspacing=1)
    f.tight_layout(w_pad=1.6,h_pad=1.4);done(f,'figD6_closures_'+('ZH' if zh else 'EN'),check)
def fig7(zh,check):
    T=lambda s:ZH[s] if zh else s
    q=J['cut'];f,ax=plt.subplots(2,2,figsize=(7.2,5.3));a=ax[0,0];L=['AME2026']+MOD
    a.plot([60,215],[60,215],c='black',lw=.7);s=np.linspace(60,215,99)
    for Q in(50,100,150):a.plot(s,(s*s+1.5*Q*Q)**.5,c='#b9c4cb',lw=.7,ls='--');a.text(217,(215**2+1.5*Q*Q)**.5,f'$Q={Q}$',fontsize=7,va='center',color='#5b6b77')
    for m in L:
        t=q['tables'][m];a.plot(t['sE'],t['sO'],MK[m],c=COL[m],ms=6 if m=='AME2026' else 5,label=m)
        u=J['all']['tables'][m];a.plot(u['sE'],u['sO'],MK[m],mfc='none',mec=COL[m],ms=4,mew=.8);a.plot([t['sE'],u['sE']],[t['sO'],u['sO']],c=COL[m],lw=.5)
    a.set(xlabel=T('even $N$, $\\sigma_E$ (keV)'),ylabel=T('odd $N$, $\\sigma_O$ (keV)'),xlim=(60,245),ylim=(60,360));a.legend(loc='upper left',handletextpad=.3,ncol=3,columnspacing=.9);a.set_title('(a) '+T('Spread by parity'))
    b=ax[0,1]
    for i,m in enumerate(L):t=q['tables'][m];b.plot([i,i],t['Q_ci'],c=COL[m],lw=1.6);b.plot(i,t['Q'],MK[m],c=COL[m],ms=5)
    b.axhspan(*q['tables']['AME2026']['Q_ci'],color='#eef2f4',lw=0,zorder=0);b.axhline(0,c='black',lw=.6);b.set(xticks=range(5),xticklabels=L,ylabel=r'$Q_{\mathrm{OES}}$ (keV)',xlim=(-.5,4.5));b.set_title('(b) '+T('Signed contrast'))
    c=ax[1,0]
    for i,m in enumerate(L):
        for h,o in(('even',-.13),('odd',.13)):t=q['lag'][m][h];c.plot([i+o]*2,t['ci'],c=COL[m],lw=1.6);c.plot(i+o,t['r'],MK[m],mec=COL[m],mfc='white' if h=='even' else COL[m],ms=5)
    c.axhline(0,c='black',lw=.6);c.axhline(-.5,c='#a33216',lw=.9,ls='--');c.text(4.38,-.61,T('independent, odd $N$'),color='#a33216',fontsize=7,va='top',ha='right');c.set(xticks=range(5),xticklabels=L,ylabel=T('correlation coefficient'),xlim=(-.5,4.5),ylim=(-.72,.5));c.set_title('(c) '+T('Correlation two neutrons apart'))
    c.legend(handles=[Line2D([],[],ls='',marker='o',mfc='white',mec='black',ms=5,label=T('even $N$')),Line2D([],[],ls='',marker='o',c='black',ms=5,label=T('odd $N$'))],loc='upper left',ncol=2,handletextpad=.2)
    d=ax[1,1]
    for k,o,fc,l in(('cut',-.12,'black',T('$N-Z\\geq4$')),('all',.12,'white',T('all pairs'))):
        for i,t in enumerate(J[k]['cuts']):d.plot([i+o]*2,t['ci'],c='black' if k=='cut' else '#8a97a1',lw=1.5);d.plot(i+o,t['ratio'],'o',mfc=fc,mec='black' if k=='cut' else '#66747f',ms=4.5,label=l if i==0 else None)
    for i,t in enumerate(J['cut']['cuts']):d.text(i,2.01,t['n'],ha='center',fontsize=7,color='#5b6b77')
    d.axhline(1,c='black',lw=.6);d.set(xticks=range(6),xticklabels=[r'$\leq$'+str(t['cut']) if t['cut'] else T('all') for t in J['cut']['cuts']],xlabel=T('largest input uncertainty (keV)'),ylabel=r'$\sigma_O/\sigma_E$',ylim=(.7,2.15));d.legend(loc='lower right',handletextpad=.2);d.set_title('(d) '+T('Mass-uncertainty limit'))
    f.tight_layout(w_pad=1.6,h_pad=1.4);done(f,'figE6_parity_'+('ZH' if zh else 'EN'),check)
def s15(check):
    style(False);f,(a,b)=plt.subplots(1,2,figsize=(7.2,2.7));r=pd.DataFrame(J['ratio_vs_cut']);r=r[r.cut>=0]
    a.errorbar(r.cut,r.ratio,yerr=[r.ratio-[x[0] for x in r.ci],[x[1] for x in r.ci]-r.ratio],fmt='o-',c='black',ms=3.5,lw=.9,elinewidth=.9);a.axhline(1,c='black',lw=.6);a.axvline(4,c='#a33216',lw=.8,ls='--');a.set(xlabel=r'$(N-Z)_{\min}$',ylabel=r'$\sigma_O/\sigma_E$');a.set_title('(a)')
    x=np.linspace(-.45,.8,99)
    for m in('AME2026','HFB-27','BSkG4'):b.plot(x,(1.5*J['cut']['tables'][m]['D']/(1.5-2*x+.5*x*x))**.5,c=COL[m],ls={'AME2026':'-','HFB-27':'--','BSkG4':':'}[m],lw=1.2,label=m)
    b.set(xlabel=r'$\rho_1$',ylabel='$s_q$ (keV)',yscale='log',yticks=[50,100,200,400]);b.yaxis.set_major_formatter('{x:g}');b.yaxis.set_minor_formatter('');b.legend();b.set_title('(b)');f.tight_layout(w_pad=2);done(f,'S15',check)
def done(f,n,check):
    D=B/'data for main figures';D.mkdir(exist_ok=True)
    if not n.endswith('ZH'):dump(f,D/(n.replace('_EN','')+'.csv'))
    restyle(f,n);guides.labels(f)
    f.savefig(FIG/(n+'.pdf'))
    if check:check(f,n)
    plt.close(f)
def main(check=None):
    for zh in(False,True):style(zh);fig6(zh,check);fig7(zh,check)
    s15(check)
if __name__=='__main__':main()
