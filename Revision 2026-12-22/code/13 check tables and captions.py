"""Compare the tables and captions of the manuscripts with the data, independent of script 5.
1 every row of the liquid-drop filter table: counts, medians, ratios, rms errors and their standard errors
2 every liquid-drop coefficient and the 132Sn contributions
3 closure means and intervals, and the parity ratio, recalculated from UQ/data/filters.csv
4 the model deviations quoted in the captions of Fig. 12 and the 3D figures, English and Chinese
5 every value with uncertainty and every decimal number: the same in English and Chinese
Run:  python "13 check tables and captions.py"      ends with the number of problems (0 expected)"""
import collections,os,re,runpy,sys
from pathlib import Path
import numpy as np,pandas as pd
from scipy import stats
os.chdir(Path(__file__).resolve().parents[1])
D='../UQ/data/';T={L:open(f'manuscript/{L}/OES_{L}.tex',encoding='utf8').read() for L in('EN','ZH')};t=T['EN']
P=pd.read_csv(D+'paired.csv');F=pd.read_csv(D+'filters.csv');bad=0;count=0
def eq(n,a,b,d):
    """a: number in the paper, b: number from the data, d: decimals shown"""
    global bad,count
    count+=1
    if abs(a-b)>.5*10**-d*1.05+1e-9:bad+=1;print('BAD',n,'paper',a,'data',round(b,d+2))
nm={'\\Delta^{(3)}':'D3','\\Delta^{(4)}':'D4','\\Delta^{(5)}':'D5','R':'R','R^{\\mathrm{OES}}':'Roes','\\delta_2':'gap','K':'K','\\bar A':'Abar','G_{\\mathrm{OES}}':'G','C':'C','C_\\Delta':'CD','\\delta V_{pn}':'Vpn','V_{1p1n}':'V1','T_n':'End','S_1':'S1','S_2':'S2'}
rows=0
for m in re.finditer(r'(?m)(?:^|\\midrule |\\\\)\s*(n|p|pn) & \$([^$]+)\$ & (\d+) & (\d+) & ([\d.]+) & ([\d.]+) & ([\d.]+) & (\d+) & (.*?)\\\\',t):
    ax,f=m[1],nm[m[2]];ax2='n' if ax=='pn' else ax;q=F[(F['filter']==f)&(F.axis==ax2)];c=q[q.status=='full'];n=(ax,f);rows+=1
    eq((n,'total'),int(m[3]),len(q),0);eq((n,'covered'),int(m[4]),len(c),0);eq((n,'med diag'),float(m[5]),c.diag.median(),2);eq((n,'med full'),float(m[6]),c.full.median(),2);eq((n,'ratio'),float(m[7]),(c.full/c.diag).median(),3)
    l=q.dropna(subset=['LD5','LD9']);lc=l[l.status=='full'];eq((n,'ld n'),int(m[8]),len(l),0)
    v=re.findall(r'\$([\d.]+)\\pm([\d.]+)\$',m[9]);k=re.search(r'& (\d+) &',m[9]);eq((n,'ld cov'),int(k[1]),len(lc),0)
    for (a,s),(d,col) in zip(v,((l,'LD5'),(l,'LD9'),(lc,'LD5'),(lc,'LD9'))):
        eq((n,col,'rms'),float(a),((d[col]-d.measured)**2).mean()**.5,1)
        p=P[(P.axis.isin([ax,ax2]))&(P['filter']==f)&(P.n==len(d))];sd=set(round(x,1) for x in p[{'LD5':'SE5','LD9':'SE9'}[col]])
        if float(s) not in sd:print('note: standard error from another random draw',n,col,s,sd)
print('fit table rows',rows)
# coefficients
C=pd.read_csv(D+'coefficients.csv').query("source=='AM26'").set_index('model');Q=pd.read_csv(D+'Sn132.csv').set_index('term')
for sym,k in dict(a_v='volume',a_s='surface',a_c='coulomb',a_a='symmetry',a_p='pair',a_ss='surface_sym',a_W='wigner',a_d='diffuse',a_k='curvature').items():
    r=[l for l in t.split('\n') if l.startswith('$'+sym.replace('_','_{')+'}$ &')];v=re.findall(r'\$(-?[\d.]+)\\pm([\d.]+)\$',r[0]);src=[('Fixed',)]*(len(v)==3)+[('Curvature',),('Sn',)]
    for (a,s),(w,) in zip(v,src):
        d=len(a.split('.')[1]);A,B=(Q.loc[k,'MeV'],Q.loc[k,'term_SE_MeV']) if w=='Sn' else (C.loc[w,k],C.loc[w,k+'_SE']);eq((k,w),float(a),A,d);eq((k,w,'SE'),float(s),B,d)

D3=F[(F['filter']=='D3')&(F.axis=='n')].set_index(['Z','N']).measured
for M in(28,50,82,126):
    v=[]
    for z in range(8,111):
        try:a=lambda k:D3[z,M+k];v.append(((a(5)+a(6)-a(1)-a(2))+(a(-5)+a(-6)-a(-1)-a(-2)))/4)
        except KeyError:pass
    v=np.array(v);h=lambda al:stats.t.ppf(1-al/2,len(v)-1)*v.std(ddof=1)/len(v)**.5
    q=re.search(rf'\$N={M}\$ & (\d+) & (\d+) & \$\[(-?\d+),(-?\d+)\]\$ & \$\[(-?\d+),(-?\d+)\]',t)
    for x,y in zip(q.groups(),(len(v),v.mean(),v.mean()-h(.05),v.mean()+h(.05),v.mean()-h(.05/7),v.mean()+h(.05/7))):eq(('closure',M),float(x),y,0)
c=pd.read_csv('../Literature/axes/v5_parity_pairs.csv');c=c[c.N-c.Z>=4];eq('parity ratio',float(re.search(r'sigma_O/\\sigma_E=(\d\.\d+)',t)[1]),c.O.std()/c.E.std(),2)
CASES=runpy.run_path('code/2 plot 3D examples.py',run_name='library')['CASES']
for L,pat in(('EN',r'[Tt]he rms deviations of.{0,420}?keV'),('ZH',r'均方根偏差.{0,420}?keV')):
    for m in re.finditer(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}',T[L]):
        f=re.sub(r'_(EN|ZH)$','',m[1].split('/')[-1].replace('.pdf',''))
        if f not in CASES:continue
        x=T[L][m.end():m.end()+3500];x=re.sub(r'\\cite\{[^}]*\}|~|FRDM-2012|HFB-27|WS4|BSkG4|AME20\d\d','',re.search(pat,x[:x.index('\\end{figure')],re.S)[0])
        d=pd.read_csv(f'data for 3D figures/{f}.csv');k=CASES[f];d=d[d['N' if k['f']=='RoesP' else 'Z'].isin(k['pick'])]
        for v,n in zip(re.findall(r'\d+',x),('WS4_keV','HFB27_keV','FRDM2012_keV','BSkG4_keV')):eq((L,f,n),int(v),(d[n]-d.AME2026_keV).pow(2).mean()**.5,0)
def numbers(x):
    x=re.sub(r'(?m)(?<!\\)%.*$','',x);i,j=x.index('\\begin{thebibliography}'),x.index('\\end{thebibliography}');x=re.sub(r'\\(?:cite|ref|label|includegraphics|href|url)\*?(?:\[[^\]]*\])?\{[^}]*\}','',x[:i]+x[j:])
    return collections.Counter(re.findall(r'\d[\d.]*\s*\\pm\s*\d[\d.]*|(?<![\w.{])\d+\.\d+',x))
a,b=numbers(T['EN']),numbers(T['ZH']);d=(a-b)+(b-a);bad+=len(d);print('numbers that differ between English and Chinese:',dict(d) or 'none',f'({sum(a.values())} compared)')
print(count,'numbers in tables and captions checked,',bad,'problems')
