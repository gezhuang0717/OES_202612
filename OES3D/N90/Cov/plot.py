"""Generate the uncertainty comparison from chains.csv."""
from pathlib import Path
import csv
import numpy as np
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
a=list(csv.DictReader((p/'chains.csv').open()))
def col(k): return np.array([float(r[k] or 'nan') for r in a])
z=col('Z')
d=col('diag_keV')
c=col('full_keV')
missing=np.isnan(c)
plt.rcParams.update({'font.size':10,'pdf.fonttype':42,'axes.spines.right':False,'axes.spines.top':False})
fig,ax=plt.subplots(figsize=(8,4.35))
fig.subplots_adjust(left=.1,bottom=.2,right=.98,top=.76)
fig.text(.1,.92,'Uncertainty in the change of the two-neutron gap from N = 88 to 90',weight='bold',size=13)
ax.grid(axis='y',color='#e4e9ec',lw=.7)
ax.set_axisbelow(True)
ax.scatter(z-.12,d,facecolor='white',s=37,edgecolor='#284865',lw=1.5,label='Diagonal estimate',zorder=4)
ax.scatter(z+.12,c,color='#00766c',s=38,label='Full AMDC covariance',zorder=4)
x=z[missing]+.12
lo=col('lower_keV')[missing];hi=col('upper_keV')[missing]
ax.errorbar(x,(lo+hi)/2,yerr=(hi-lo)/2,fmt='none',color='#bd571c',lw=1.7,capsize=4,label='Bounds with missing covariance')
ax.set_xticks(z,[f'{e}\n{int(i)}' for e,i in zip('Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy'.split(),z)])
ax.set_xlabel('Proton number Z')
ax.set_ylabel('Standard uncertainty (keV)')
ax.set_ylim(-.9,54);ax.set_xlim(53.45,66.55)
ax.legend(frameon=False,ncol=3,loc='lower center',bbox_to_anchor=(.5,1.005),fontsize=9.5)
for ext in ['png','pdf']: fig.savefig(p/('comparison.'+ext),dpi=250)
