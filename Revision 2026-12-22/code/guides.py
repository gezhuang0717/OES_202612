"""Vertical guide lines of all figures: closed shells, gaps of limited range, onset of deformation. Used by scripts 2, 3, 4, 7, 10 and restyle.py.
Each entry holds only for the elements (or isotones) named, so a line appears only where the physics applies.
  C dashed             closed shell, all chains
  G dash-dotted        gap seen only in some elements, spherical (32, 34, 40, 56) or deformed (98, 104, 108, 152)
  D dotted             onset of deformation (minimum of the two-neutron shell gap just below)
  P dash-dot-dot       proposed gap that the masses do not support, printed with a question mark
  M widely dotted      middle of the shell 82-126
To add, move or remove a line, edit N or Z and redraw."""
import numpy as np
from matplotlib.collections import PathCollection
from matplotlib.patheffects import withStroke
from matplotlib.transforms import Bbox
#   number: list of (kind, first, last proton number)
N={8:[('C',0,120)],20:[('C',0,120)],28:[('C',0,120)],32:[('G',19,22)],34:[('G',20,20)],40:[('G',28,28)],50:[('C',0,120)],56:[('G',37,41)],60:[('D',36,42)],
   82:[('C',0,120)],90:[('D',56,66)],98:[('G',64,68)],100:[('P',60,64)],104:[('G',70,72),('M',77,82)],108:[('G',72,76)],126:[('C',0,120)],152:[('G',96,102)]}
#   number: list of (kind, first, last neutron number)
Z={20:[('C',0,200)],28:[('C',0,200)],40:[('G',50,50)],50:[('C',0,200)],64:[('G',82,82)],82:[('C',0,200)],100:[('G',152,152)]}
STYLE={'C':(0,(4,2.2)),'G':(0,(5,1.6,1,1.6)),'D':(0,(1,1.3)),'P':(0,(4,1.4,1,1.4,1,1.4)),'M':(0,(1,3))}
WIDTH={'C':.8,'G':.8,'D':1.1,'P':.7,'M':1.0}
def marks(axis,lo,hi,other):
    """Guides on an axis 'N' or 'Z' between lo and hi for the range `other` of the other number: [(number, kind, first, last)]."""
    a,b=(other,other) if np.isscalar(other) else other;o=[]
    for n,l in (N if axis=='N' else Z).items():
        for k,p,q in l:
            if lo<=n<=hi and p<=b and q>=a:o.append((n,k,max(p,a),min(q,b)));break
    return o
def text(n,k):return f'{n}?' if k=='P' else str(n)
def line(ax,x,kind,label=None,color='#4d545a',y=None,halo=False,zorder=.5):
    kw=dict(ls=STYLE[kind],lw=WIDTH[kind],color=color,zorder=zorder)
    l=ax.axvline(x,**kw) if y is None else ax.plot([x,x],y,scalex=False,scaley=False,**kw)[0]
    if halo:l.set_path_effects([withStroke(linewidth=WIDTH[kind]+1.1,foreground='white')])
    l.is_guide=True
    if label:ax.guide_labels=getattr(ax,'guide_labels',[])+[(x,label)]
    return l
def draw(ax,axis,lo,hi,other,label=True,chart=False,between=False):
    """chart: a map of cells. The lines enclose the column of the number and cover no cell. between: cells lie at N+1/2, one line separates them."""
    m=marks(axis,lo,hi,other)
    for n,k,p,q in m:
        if chart:
            for i,x in enumerate((n,) if between else (n-.5,n+.5)):line(ax,x,k,None,'black',(p-.5,q+.5),True,4)
            if label:ax.guide_labels=getattr(ax,'guide_labels',[])+[(n,text(n,k))];ax.is_chart=True
        else:line(ax,n,k,text(n,k) if label else None)
    return m
def labels(fig,size=6.4):
    """Write each number next to its line, at the first place where it covers no point, curve, legend or text."""
    A=[a for a in fig.axes if getattr(a,'guide_labels',None)];size=getattr(fig,'guide_size',size)
    if not A:return
    fig.canvas.draw();r=fig.canvas.get_renderer();import matplotlib.text as mt
    px=fig.dpi/72;W=[t.get_window_extent(r) for t in fig.findobj(mt.Text) if t.get_visible() and t.get_text().strip()]
    W+=[l.get_window_extent(r) for l in [*fig.legends,*[a.get_legend() for a in fig.axes if a.get_legend()]]]
    B=[(a,a.get_window_extent(r)) for a in fig.axes if a.name!='3d']
    for a in A:
        P=[]
        for l in a.lines:
            if getattr(l,'is_guide',False):continue
            if l.get_transform()!=a.transData:
                if len(l.get_ydata())==2 and l.get_ydata()[0]==l.get_ydata()[1]:y=a.transData.transform((0,l.get_ydata()[0]))[1];P.append(np.column_stack([np.linspace(*a.get_window_extent(r).intervalx,200),np.full(200,y)]))
                continue
            q=a.transData.transform(np.column_stack([np.asarray(l.get_xdata(),float),np.asarray(l.get_ydata(),float)]))
            for u,v in zip(q[:-1],q[1:]):
                if np.isfinite([*u,*v]).all():P.append(u+(v-u)*np.linspace(0,1,40)[:,None])
            P.append(q[np.isfinite(q).all(1)])
        for c in a.collections:
            if isinstance(c,PathCollection):P.append(a.transData.transform(np.ma.filled(c.get_offsets().astype(float),np.nan)))
        P=np.concatenate(P) if P else np.zeros((0,2));bb=a.get_window_extent(r)
        chart=getattr(a,'is_chart',False);sep=[]
        for x,s in sorted(a.guide_labels):X=a.transData.transform((x,0))[0];sep.append((X,X,s))
        L=[]                                          # numbers of neighboring lines that would collide may be written together
        for X,_,s in sep:
            if L and X-L[-1][1]<(len(s)+len(L[-1][2].split(', ')[-1]))*.33*size*px+3*px:L[-1]=(L[-1][0],X,L[-1][2]+', '+s)
            else:L.append((X,X,s))
        def place(X0,X1,s,W):
            X=(X0+X1)/2;best=None;hw=(len(s)*.33*size+.4)*px;h=size*.80*px
            C=[(X,bb.y1+2.2*px+h/2,'c')]+([(X+d*px,bb.y1+2.2*px+h/2,'c') for d in (3,-3,6,-6,10,-10,14,-14)] if chart else [])
            for row in range(0 if chart else 3):
                for yy in (bb.y1-(4.8+row*(size+1.2))*px-h/2,bb.y0+(4.8+row*(size+1.2))*px+h/2):
                    for sd in (1,-1):C.append(((X1 if sd>0 else X0)+sd*(hw+1.8*px),yy,'i'))
            if not chart:C+=[((X1 if sd>0 else X0)+sd*(hw+1.8*px),bb.y0+f*bb.height,'i') for f in (.75,.25,.6,.4) for sd in (1,-1)]
            for k,(cx,cy,w) in enumerate(C):
                x0,x1,y0,y1=cx-hw-.8*px,cx+hw+.8*px,cy-h/2-.8*px,cy+h/2+.8*px
                g=3*px if w=='c' and not chart else 0;n=sum(t.x0-g<x1 and t.x1+g>x0 and t.y0<y1 and t.y1>y0 for t in W)*50
                n+=sum(b is not a and e.x0<x1 and e.x1>x0 and e.y0<y1 and e.y1>y0 for b,e in B)*50
                n+=int(((P[:,0]>x0)&(P[:,0]<x1)&(P[:,1]>y0)&(P[:,1]<y1)).sum())
                if w=='i':n+=50*(x0<bb.x0 or x1>bb.x1)+20*sum(x0<a.transData.transform((g,0))[0]<x1 for g,_ in a.guide_labels)
                if best is None or n<best[0]:best=(n,cx,cy,x0,x1,y0,y1)
                if n==0:break
            return best
        def run(L):
            w=list(W);o=[]
            for q in L:b=place(*q,w);o.append((q[2],*b));w.append(Bbox([[b[3],b[5]],[b[4],b[6]]]))
            return sum(q[1] for q in o),o
        one=run(L);two=run(sep) if len(sep)>len(L) and not chart and one[0] else None
        for s,n,cx,cy,x0,x1,y0,y1 in (two if two and two[0]<one[0] else one)[1]:
            if n:print('guide label on data:',a.get_title('right') or a.get_title('left') or a.get_title(),s,n)
            u,v=fig.transFigure.inverted().transform((cx,cy));fig.text(u,v,s,fontsize=size,ha='center',va='center_baseline',color='black');W.append(Bbox([[x0,y0],[x1,y1]]))
_E={'C':('dashed, closed shell','dashed, closed shells'),'G':('dash-dotted, gap seen only in some elements','dash-dotted, gaps seen only in some elements'),'D':('dotted, onset of deformation',)*2,'P':('dash-double-dotted, proposed gap not supported by the masses',)*2,'M':('widely dotted, middle of the shell 82--126',)*2}
_C={'C':'虚线为闭壳','G':'点划线为仅见于部分元素的壳隙','D':'点线为形变开始处','P':'双点划线为已提出但未获质量支持的壳隙','M':'疏点线为 82--126 壳层中点'}
def describe(m,axis='N',zh=False,tail=''):
    """Caption sentence for a list of guides, for example 'Numbered vertical lines: dashed, closed shell ($N=82$). '"""
    g={}
    for n,k,*_ in m:g.setdefault(k,set()).add(n)
    if not g:return ''
    f=lambda s:f'${axis}={sorted(s)[0]}$'+''.join((' and ' if not zh and i==len(s)-2 else '、' if zh else ', ')+str(n) for i,n in enumerate(sorted(s)[1:]))
    p=[(_C[k] if zh else _E[k][len(g[k])>1])+('（' if zh else ' (')+f(g[k])+('）' if zh else ')') for k in 'CGDPM' if k in g]
    return ('带数字的竖线：'+'，'.join(p)+tail+'。') if zh else 'Numbered vertical lines: '+'; '.join(p)+tail+'. '
def columns(ax,x,y,v,color,width=.8):
    """3D columns drawn one by one from the back to the front, so that no edge of a far column crosses a near one.
    Call it after view_init. x, y: centers of the columns, v: heights (negative values hang below zero), color: one color per column."""
    import numpy as np
    ax.computed_zorder=False;a=np.radians(ax.azim);x,y,v=(np.asarray(q,float) for q in (x,y,v));near=x*np.cos(a)+y*np.sin(a)
    for k,i in enumerate(np.argsort(near,kind='stable')):ax.bar3d(x[i]-width/2,y[i]-width/2,min(v[i],0),width,width,abs(v[i]),color=color[i],edgecolor='#4a4a4a',linewidth=.12,shade=False,zorder=10+k)
