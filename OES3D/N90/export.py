from pathlib import Path
import pandas as pd
P=Path(__file__).resolve().parent
for i,q in pd.read_csv(P.parent/'atlas/values.csv').groupby('example'):
 out=q[['Z','N','value']].copy()
 out['A']=out.Z+out.N
 out['sigma']=q.diag if i in (1,4,6) else ''
 out['unit']='%' if i==5 else 'keV'
 out['coordinate']=q.x
 out[['Z','N','A','value','sigma','unit','coordinate']].to_csv(P/f'example{i}.csv',index=False)
