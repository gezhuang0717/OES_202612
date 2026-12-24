"""Common look of the paper's figures, the look of the original figures: closed black frame, ticks inside on all four sides,
panel labels (a), (b), ... and the Okabe-Ito colours. Figures 1-5, 7, 9-11, 13 and S16 keep their original colours and labels.
Values are never touched.

Use inside a script:         from restyle import restyle;  restyle(fig)        closes every frame that is still open
                             from restyle import closed;   closed(ax)          one panel
Use around an old script:    python restyle.py SCRIPT.py arguments...
   the script runs unchanged, open frames are closed, and the plotted values go to
   $FIGURE_DATA/<name>.csv when that variable names a folder.
To change the frame edit closed(): linewidth, tick direction ('in' or 'out'), tick length."""
import csv,os,re,runpy,sys
from pathlib import Path
import matplotlib as mpl
if __name__=='__main__':mpl.use('Agg')
from matplotlib.collections import PathCollection,LineCollection
BLUE,GOLD,GREEN,RED,PINK,SKY='#0072B2','#E69F00','#009E73','#D55E00','#CC79A7','#56B4E9'      # Okabe-Ito, safe for colour-blind readers
import numpy as np
def closed(ax,lw=.8):
    ax.spines[:].set_visible(True);ax.spines[:].set_color('black');ax.spines[:].set_linewidth(lw)
    ax.tick_params(which='both',direction='in',top=True,right=True,color='black',width=.7*lw);ax.tick_params(which='major',length=3)
def restyle(fig,name=''):
    if name.startswith('figJ7_recent'):                 # Fig. 11(b): room for the legend, and the guide line ends above it
        a=fig.axes[1];a.set_ylim(-2050,1100);a.set_yticks([-1000,0,1000]);[l.set_ydata([.36,1]) for l in a.lines if list(l.get_xdata())==[126,126]]
    # guide lines of the figures drawn by the original programs: replaced by those of guides.py, with numbers
    import runpy as rp;H=str(Path(__file__).resolve().parent);G=sys.modules.get('guides')
    if G is None:sys.path.insert(0,H);import guides as G
    old=lambda ax:[l for l in ax.lines if len(l.get_xdata())==2 and l.get_xdata()[0]==l.get_xdata()[1] and l.get_ydata()[0]!=l.get_ydata()[1] and l.get_transform()!=ax.transData]
    if name.startswith(('figC_chains','figC_models')):
        fig.guide_size=5.6
        for i,ax in enumerate(fig.axes):
            z=((20,24),(28,30),(40,44),(50,52),(62,66),(82,84)) if 'chains' in name else (20,28,40,50,64,82)
            [l.remove() for l in old(ax)];G.draw(ax,'N',*ax.get_xlim(),z[i%6],label=i<6 if 'models' in name or i%6!=2 else i//6==1)
    if name.startswith('endpoint'):
        for ax,m in zip(fig.axes,(28,50,82,126)):G.draw(ax,'Z',*ax.get_xlim(),m)
    if name.startswith('figJ7_recent'):
        for ax in fig.axes:
            for l in old(ax):k='C' if l.get_xdata()[0]==126 else 'D';l.set(ls=G.STYLE[k],lw=G.WIDTH[k],color='#4d545a');l.is_guide=True;ax.guide_labels=[] if 'HFB' in ax.get_ylabel() else [(l.get_xdata()[0],str(int(l.get_xdata()[0])))]
    if name.startswith('fig2_maps'):                    # onset of deformation, written below the chart where no cell is covered
        for ax in [q for q in fig.axes if q.get_label()!='<colorbar>' and q.get_ylim()[1]>50 and q.get_xlim()[1]>100]:
            for n,z in ((60,30),(90,48)):ax.annotate(str(n),(n,z),(n,z-17),ha='center',va='center',fontsize=6.4,arrowprops=dict(arrowstyle='-|>',lw=.7,color='black',mutation_scale=6,shrinkA=1,shrinkB=0))
    if name.startswith('fig2_maps'):                    # Fig. 3: same limits, arsinh color scale, so that small values are not white
        import runpy as r;DIV=r.run_path(str(Path(__file__).resolve().parent/'colors.py'))['DIV']
        for ax in fig.axes:
            for m in [*ax.collections,*ax.images]:
                if getattr(m,'colorbar',None) is not None and m.norm.vmin==-m.norm.vmax:
                    v=m.norm.vmax;m.set_cmap(DIV);m.set_norm(mpl.colors.AsinhNorm(100,vmin=-v,vmax=v));t=[100,300,1000] if v>1000 else [100,int(v)];m.colorbar.set_ticks([-x for x in t[::-1]]+[0]+t);m.colorbar.ax.yaxis.set_major_formatter('{x:g}');m.colorbar.ax.minorticks_off()
    if name.startswith('fig2_maps'):                    # larger panels, less empty space between the rows, unit above each color bar
        fig.set_size_inches(fig.get_figwidth(),4.62);M=[q for q in fig.axes if q.get_label()!='<colorbar>'];C=[q for q in fig.axes if q.get_label()=='<colorbar>']
        for i,(q,c) in enumerate(zip(M,C)):
            x,y,w=.058+.495*(i%2),.575-.502*(i//2),.355;q.set_axes_locator(None);q.set_position([x,y,w,w*fig.get_figwidth()*np.ptp(q.get_ylim())/np.ptp(q.get_xlim())/4.62])
            b=q.get_position();c.set_axes_locator(None);c.set_aspect('auto');c.set_box_aspect(None);c.set_position([x+w+.028,b.y0,.012,b.height]);q.set_ylabel(q.get_ylabel() if i%2==0 else '');c.set_ylabel('');c.set_title('keV',fontsize=6.5,pad=9)
    for ax in fig.axes:
        if ax.name=='3d' or ax.get_label()=='<colorbar>' or not ax.axison:continue
        if not all(s.get_visible() for s in ax.spines.values()):closed(ax)
def ame(ax,x,new,old,line26=1.2,ms=2.8,ms20=4.6,zorder=3,old_line=None):
    """AME2026 (filled) and AME2020 (open) with error bars that stay readable.
    An AME2020 point stands `SHIFT` to the right where its or the AME2026 error bar is longer than the symbol, otherwise around the AME2026 point.
    Long AME2026 bars are drawn over the connecting line with a thin white edge, so that both halves are seen."""
    import numpy as np
    from matplotlib.patheffects import withStroke
    x=np.asarray(x,float);v,u=(np.asarray(q,float) for q in new);o,e=(np.asarray(q,float) for q in old)
    y=np.concatenate([v,o]);y=y[np.isfinite(y)];lim=.035*(np.ptp(y) if len(y)>1 else 1)
    long=(np.nan_to_num(u)>lim)|(np.nan_to_num(e)>lim);X=x+SHIFT*(long&np.isfinite(v)&np.isfinite(o))
    if old_line:ax.plot(x,o,color=OLD20,ls=old_line,lw=.9,zorder=zorder-1)
    ax.errorbar(X,o,e,color=OLD20,ls='',marker='s',mfc='white' if long.any() else 'none',ms=ms20,mew=.7,elinewidth=.8,capsize=1.6,capthick=.7,zorder=zorder-1,label='AME2020')
    ax.plot(x,v,color='black',lw=line26,zorder=zorder)
    c=ax.errorbar(x,v,u,color='black',ls='',marker='o',ms=ms,elinewidth=1,capsize=2,capthick=.9,zorder=zorder+1,label='AME2026')
    big=np.nan_to_num(u)>lim
    if big.any():ax.vlines(x[big],(v-u)[big],(v+u)[big],color='white',lw=2.6,zorder=zorder+.5)
    c.ame=True;return c
SHIFT,OLD20=.22,'#6f757a'
def paren(v,u):
    """1093.2 and 4.1 -> 1093.2(41); an uncertainty of 10 or more is given in integers, 3824(12). Strings in, string out."""
    from decimal import Decimal as D,ROUND_HALF_UP as H
    if D(u)>=10:return f"{D(v).quantize(D(1),H)}({D(u).quantize(D(1),H)})"
    return f"{v}({(u.split('.')[0]+u.split('.')[1]).lstrip('0') or '0'})" if '.' in u else f'{v}({u})'
def dump(fig,path):
    """Every plotted line, point, bar and error bar: panel number, kind, label, x, y."""
    with open(path,'w',newline='',encoding='utf-8-sig') as g:
        w=csv.writer(g);w.writerow(['panel','title','kind','series','label','x','y','x_end','y_end'])
        for k,ax in enumerate(fig.axes):
            t=ax.get_title('left') or ax.get_title() or ax.get_title('right');n=lambda a:'' if str(a.get_label()).startswith('_') else a.get_label()
            for i,a in enumerate(l for l in ax.lines if not getattr(l,'is_guide',False)):
                for x,y in a.get_xydata():w.writerow([k+1,t,'line',i,n(a),x,y])
            for i,a in enumerate(ax.collections):
                if isinstance(a,LineCollection):
                    for q in a.get_segments():
                        if len(q)==2:w.writerow([k+1,t,'error bar',i,n(a),*q[0],*q[1]])
                elif isinstance(a,PathCollection):
                    for x,y in a.get_offsets():w.writerow([k+1,t,'point',i,n(a),x,y])
            for i,a in enumerate(ax.patches):
                if hasattr(a,'get_width'):w.writerow([k+1,t,'bar',i,n(a),a.get_x(),a.get_y(),a.get_x()+a.get_width(),a.get_y()+a.get_height()])
if __name__=='__main__':
    from matplotlib.figure import Figure
    save=Figure.savefig
    def patched(self,path,*a,**k):
        n=Path(str(path)).stem
        if not getattr(self,'_restyled',False) and os.environ.get('FIGURE_DATA') and not str(n).endswith('ZH') and '/ZH/' not in str(path) and not str(path).startswith('ZH'):dump(self,Path(os.environ['FIGURE_DATA'])/f'{n}.csv')
        if not getattr(self,'_restyled',False):restyle(self,n);import guides;guides.labels(self);self._restyled=True
        return save(self,path,*a,**k)
    Figure.savefig=patched;sys.argv=[os.path.abspath(sys.argv[1]),*sys.argv[2:]];sys.path.insert(0,str(Path(sys.argv[0]).resolve().parent));runpy.run_path(sys.argv[0],run_name='__main__')
