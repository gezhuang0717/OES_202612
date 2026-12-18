"""Cross-check old values, derive secondary fit uncertainties, and audit the release."""
import numpy as np,pandas as pd
from pathlib import Path
from zipfile import ZipFile
from subprocess import check_output
D=Path('data')
p=pd.read_csv(D/'predictions.csv');c=pd.read_csv(D/'coefficients.csv')
rng=np.random.default_rng(20261222)
for i,r in c.iterrows():
    t=p[(p['sample']=='fit')&(p.source==r.source)&(p.model==r.model)]
    assert len(t)==r['count']
    assert np.allclose(t.Bfit-t.B,t.resid,atol=2e-7)
    a=t.assign(ab=t.resid.abs()).groupby('Z').agg(n=('N','size'),bias=('resid','sum'),mae=('ab','sum'))
    w=rng.multinomial(len(a),np.full(len(a),1/len(a)),size=1000)@a.values
    for j,k in enumerate(['bias','MAE'],1):
        assert np.isclose(a.values[:,j].sum()/len(t),r[k],atol=1e-8)
        c.loc[i,k+'_SE']=(w[:,j]/w[:,0]).std(ddof=1)
    for k in c.columns[8:17]:
        assert pd.isna(r[k])==pd.isna(r[k+'_SE'])
c.to_csv(D/'fit_metrics.csv',index=False)
f=pd.read_csv(D/'filters.csv')
assert len(f)==57662 and f.full.count()==10461
for tag in ['LD5','LD9']:
    assert f[tag+'_fit_SE'].count()==57059
    assert (f[tag+'_fit_SE'].dropna()>=0).all()
s=p[(p.Z==50)&(p.N==82)&(p.source=='AM26')&(p.model=='Curvature')].iloc[0]
assert abs(s.Bfit_SE_MeV-.59213658)<1e-6
print('Validated',len(c),'fits,',len(p),'predictions,',len(f),'filter rows')
for lang in ['EN','ZH']:
    for a in Path(lang).glob('*.tex'):
        old=(Path('../V45')/lang/a.name.replace('OES_UQ','OES_V45')).read_text()
        new=a.read_text()
        assert old.count('includegraphics')==new.count('includegraphics')
        assert new.count('begin{table')==old.count('begin{table')+1
        assert '34.7,24.4' in new
        assert ZipFile(a.with_suffix('.docx')).testzip() is None
        for ext in ['.md','.html']:assert 'Teixeira' in a.with_suffix(ext).read_text()
        text=check_output(['pdftotext','-layout',a.with_suffix('.pdf'),'-'],stderr=-3).decode()
        assert '0.592' in text and '24.4' in text and 'Teixeira' in text
        print(a,'figures',new.count('includegraphics'),'tables',new.count('begin{table'))
