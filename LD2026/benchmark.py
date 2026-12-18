"""Run from LD2026 after fit.py. Reference sources are listed in comparison/Fit_EN.md."""
from basis import D,design,rms,save,front
import pandas as pd
import numpy as np
from scipy.linalg import lstsq
ref={'Roepke':(.5,[15.75,17.8,.711,23.7,11.18]),
     'Teixeira-Dias':(.75,[15.5,16.8,.72,23,34]),
     'Royer-Gautier_no_shell':(.5,[15.7827,17.9042,.72404,23.7193,11])}
c=pd.read_csv('results/coefficients.csv').set_index(['model','source'])
rows=[]
for src,d in D.items():
    for label in [*ref,'Fixed','Curvature']:
        model='Curvature' if label=='Curvature' else 'LD5'
        if label in ref:
            p,b=ref[label]
            X,names=design(d,model,p)
        else:
            r=c.loc[label,src]
            p=r.p
            X,names=design(d,model,p)
            # Pivoted QR checks the stored SVD solution at the published exponent.
            b,_,rank,_=lstsq(X,d.B.values,lapack_driver='gelsy')
            assert rank==len(names)
            np.testing.assert_allclose(b,r[names].values,rtol=1e-8)
        e=X@b-d.B.values
        res=pd.Series(e,index=d.index)
        # Odd-centred three-point filter of residuals at fixed Z.
        odd=[.5*(res[z,n-1]+res[z,n+1])-v for (z,n),v in res.items()
             if n%2 and (z,n-1) in res and (z,n+1) in res]
        rows.append(dict(source=src,model=label,p=p,n=len(d),rms_MeV=rms(e),
                    n_odd=len(odd),odd_D3_keV=1000*rms(np.array(odd)),
                    pairing_A100_MeV=b[4]*100**(-p),**dict(zip(names,b))))
save(rows,'benchmark')
for y in ['20','26']:
    a,b=D['AM'+y],D['NU'+y]
    assert set(a.index)==set(b.index)
    print(y,len(a),abs(a.ME_keV-b.ME_keV).max())
print(pd.DataFrame(rows).query("source=='AM26'").iloc[:,:8].to_string(index=False))
