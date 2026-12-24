"""Measure every error bar in the drawn figures (scripts 2, 3 and 7) and compare it with the mass table.
Checks: both halves have the same length; the bar lies inside the frame; value and length equal the saved data, which script 12 recalculates from the raw masses.
Only bootstrap intervals (Fig. S15) may be asymmetric. Output: ../results/error bars.txt        Run: python "15 check error bars.py" """
import runpy,sys
from pathlib import Path
import numpy as np,pandas as pd
from matplotlib.container import ErrorbarContainer
H=Path(__file__).resolve().parent;B=H.parent;sys.path.insert(0,str(H));out=[];bad=0
def saved(n):
    if n=='K90' or n[1:].isdigit():
        for d in ('data for published cases','data for 3D figures'):
            p=B/d/f'{n}.csv'
            if p.exists():
                q=pd.read_csv(p)
                if 'value_keV' in q:return q[['value_keV','sigma_diag_keV']].to_numpy(float)
                s=(q.AME2026_keV-q.plotted_keV);return np.vstack([q[['plotted_keV','sigma_diag_keV']],np.c_[q.AME2020_keV-s,q.sigma2020_diag_keV]]).astype(float)
def check(fig,n):
    global bad
    if n.endswith('ZH') or 'parentheses' in n:return
    T=saved(n);k=asym=cut=miss=0
    for ax in fig.axes:
        lo,hi=sorted(ax.get_ylim())
        for c in ax.containers:
            if not isinstance(c,ErrorbarContainer) or c[0] is None:continue
            x,y=(np.asarray(q,float) for q in c[0].get_data())
            for s in (np.asarray(s) for l in c[2] for s in l.get_segments()):
                if len(s)!=2 or not np.isfinite(s).all():continue
                k+=1;i=np.nanargmin(np.where(np.isfinite(y),abs(x-s[0,0]),np.nan));a,b=y[i]-s[0,1],s[1,1]-y[i]
                asym+=abs(a-b)>1e-6*max(1,abs(a));cut+=s[0,1]<lo or s[1,1]>hi
                if T is not None:f=1e3 if 'MeV' in ax.get_ylabel() else 1;miss+=not (np.nanmin(abs(T[:,0]-f*y[i])+abs(T[:,1]-f*(a+b)/2))<2e-3)
    ok=(asym==0 or n=='S15') and cut==0 and miss==0;bad+=not ok
    out.append(f"{n:20s} {k:4d} error bars, {asym} asymmetric{' (bootstrap intervals)' if n=='S15' and asym else ''}, {cut} cut by the frame, {miss} different from the data{'' if ok else '   PROBLEM'}")
for f in ('7 plot published cases.py','3 plot figures 6 8 and S15.py'):runpy.run_path(str(H/f))['main'](check=check)
P=runpy.run_path(str(H/'2 plot 3D examples.py'))
for n,c in P['CASES'].items():P['draw'](n,c,check)
# figures drawn by the original programs: the saved bars (script 9) against the saved points
for n in ('figC_chains','endpoint','figJ7_recent','figG6_odd_proton'):
    q=pd.read_csv(B/'data for main figures'/f'{n}.csv',encoding='utf-8-sig');e=q[q.kind=='error bar'].dropna(subset=['x_end','y_end']);p=q[q.kind=='line'];e=e[(e.x-e.x_end).abs()<1e-9];m=0
    for r in e.itertuples():
        w=p[(p.panel==r.panel)&((p.x-r.x).abs()<1e-6)];m+=not ((w.y-(r.y+r.y_end)/2).abs()<=1e-6*max(1,abs(r.y))).any()
    bad+=m>0;out.append(f"{n:20s} {len(e):4d} error bars, {m} not centered on a point{'   PROBLEM' if m else ''}")
out.append(f'figures with a problem: {bad}');(B/'results/error bars.txt').write_text('\n'.join(out)+'\n',encoding='utf8');print('\n'.join(out))
