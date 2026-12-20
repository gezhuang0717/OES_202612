"""Counterfactual reading of the old caption. Compare only two available neighbours."""
from pathlib import Path
import pandas as pd
p=Path(__file__).resolve().parent
t=pd.read_csv(p/'centres.csv')
a=t[['Z','x','K_keV']].merge(t[['Z','x','K_keV']].assign(x=t.x-1),on=['Z','x'],suffixes=('_actual','_caption'),validate='1:1')
a['difference_keV']=a.K_keV_caption-a.K_keV_actual
a['opposite_sign']=a.K_keV_caption*a.K_keV_actual<0
assert len(a)==117 and a.opposite_sign.sum()==41
print(a.loc[a.difference_keV.abs().idxmax()])
a.to_csv(p/'shift_test.csv',index=False,float_format='%.6f')
