"""Read back the candidate's numeric labels and their centres, including the 13 blanks."""
import fitz, pandas as pd
from pathlib import Path
p=Path(__file__).resolve().parent
t=pd.read_csv(p/'centres.csv').set_index(['Z','N'])
d=fitz.open(p/'K90_centres.pdf')
w=d[0].get_text('words')
for n in range(86,97):
 x=835.2*(.484+.505*(n-85.5)/11)
 assert any(abs((a+c)/2-x)<.1 and s==str(n+.5) and 295<b<300 for a,b,c,e,s,*_ in w)
 for z in range(54,67):
  y=493.2*(1-.407-.529*(z-53.5)/13)
  labels=[s.replace('−','-') for a,b,c,e,s,*_ in w if abs((a+c)/2-x)<.1 and abs((b+e)/2-y)<1]
  assert labels==([format(t.loc[(z,n),'K_keV'],'.0f')] if (z,n) in t.index else []),(z,n,labels)
print('Verified all 11 ticks, 130 rounded labels at box centres and 13 blanks.')
