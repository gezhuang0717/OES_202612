"""Common look of the paper's figures: open frame, outward ticks, bold panel letters, one colour per element, filter or model.
It changes only the appearance. The plotted values come from the original scripts and are not touched.

Use inside a script:         from restyle import restyle;  restyle(fig, 'figF6_pn')
Use around an old script:    python restyle.py SCRIPT.py arguments...
   every figure that the script saves is restyled just before it is written, and its plotted values go to
   $FIGURE_DATA/<name>.csv when that variable names a folder.
To change a colour edit COLOR below: figure name -> {old colour: new colour}. Model colours are the same in all figures
(WS4 blue, HFB-27 vermilion, FRDM-2012 green, BSkG4 pink) and are therefore not in the table."""
import csv,os,re,runpy,sys
from pathlib import Path
import matplotlib as mpl
if __name__=='__main__':mpl.use('Agg')
from matplotlib.colors import to_hex,to_rgba,LinearSegmentedColormap
from matplotlib.collections import Collection,PathCollection,LineCollection
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.text import Text
INK='#142e43';PLUM,ORANGE,ROSE,TEAL,GOLD,VIOLET='#2c1258','#f58b3a','#d13b55','#1f8f83','#c9a800','#7b2382'
DIV=LinearSegmentedColormap.from_list('div',['#123b78','#1976b5','#70b8db','#f6f7f5','#f8b37c','#de552e','#981937'])
B,G,O,V,P,S='#0072b2','#009e73','#e69f00','#d55e00','#cc79a7','#56b4e9'      # colours of the older scripts
COLOR={'fig1_kernels':({B:TEAL,O:ROSE,G:ORANGE,P:VIOLET},None),      # filters: R_n teal, K rose, mean increment orange
 'figB_comparison':({B:ROSE,O:TEAL,G:ORANGE,V:PLUM},(0,1)),           # the same filters; panel (c) shows models and is kept
 'figC_chains':({B:PLUM,O:ORANGE,G:TEAL},None),
 'figF6_pn':({B:PLUM,O:ORANGE},None),
 'endpoint':({'#165b85':PLUM,'#b74420':ORANGE,'#704999':ROSE,'#15755a':TEAL},None),
 'LD_cov':({'#135b84':PLUM,'#ba491a':ORANGE},None),
 'figI6_screen':({S:'#fbc27a'},(0,1)),
 'figJ7_recent':({V:VIOLET,B:ROSE,G:TEAL},(0,))}
MAPS={'fig2_maps_neutron'}                                              # these keep the upper axis with the magic numbers
def recolor(a,M):
    f=lambda c:M.get(to_hex(c),None) if c is not None and not isinstance(c,str) or (isinstance(c,str) and c not in('none','auto','None')) else None
    if isinstance(a,Line2D):
        for g,s in ((a.get_color,a.set_color),(a.get_markerfacecolor,a.set_markerfacecolor),(a.get_markeredgecolor,a.set_markeredgecolor)):
            c=f(g())
            if c:s(c)
    elif isinstance(a,Collection):
        for g,s in ((a.get_facecolor,a.set_facecolor),(a.get_edgecolor,a.set_edgecolor)):
            q=g()
            if len(q) and any(to_hex(x) in M for x in q):s([to_rgba(M.get(to_hex(x),x),x[3]) for x in q])
    elif isinstance(a,Patch):
        for g,s in ((a.get_facecolor,a.set_facecolor),(a.get_edgecolor,a.set_edgecolor)):
            x=g()
            if to_hex(x) in M:s(to_rgba(M[to_hex(x)],x[3]))
    elif isinstance(a,Text):
        c=f(a.get_color())
        if c:a.set_color(c)
def restyle(fig,name):
    if getattr(fig,'_restyled',False):return
    fig._restyled=True;name=re.sub(r'_(EN|ZH)$','',name);M,which=COLOR.get(name,({},None))
    for k,ax in enumerate(fig.axes):
        if M and (which is None or k in which):
            for a in ax.findobj():recolor(a,M)
        if name in MAPS:
            for q in (*ax.collections,*ax.images):
                if q.get_array() is not None and q.get_cmap()(0.)!=q.get_cmap()(1.):q.set_cmap(DIV)
            continue
        ax.spines[['top','right']].set_visible(False);ax.tick_params(which='both',direction='out',top=False,right=False)
        for s in ax.spines.values():s.set_edgecolor(INK)
        ax.tick_params(which='both',color=INK,labelcolor=None if False else ax.xaxis.label.get_color())
    if M and which is None:
        for q in fig.legends:
            for a in q.findobj():recolor(a,M)
    for t in fig.findobj(Text):                                        # "(a) title" -> bold a, then the title
        s=t.get_text();m=re.match(r'^\(([a-i])\)\s*(.*)$',s,re.S)
        if m:t.set_text(r'$\mathbf{'+m[1]+'}$'+('   '+m[2] if m[2] else ''))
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
            for i,a in enumerate(ax.lines):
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
        restyle(self,n);return save(self,path,*a,**k)
    Figure.savefig=patched;sys.argv=[os.path.abspath(sys.argv[1]),*sys.argv[2:]];sys.path.insert(0,str(Path(sys.argv[0]).resolve().parent));runpy.run_path(sys.argv[0],run_name='__main__')
