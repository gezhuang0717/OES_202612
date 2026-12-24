"""Calculate one mass filter for one nucleus and show every step.
Use:  python "11 calculate one filter.py" FILTER Z N          for example   K 50 82     CD 51 83     Vpn 82 126
      python "11 calculate one filter.py" FILTER Z N1 N2      a whole chain, one line per N
      python "11 calculate one filter.py" list                names of all filters
K and Abar belong to N+1/2, T to the closure N, G to N0. For S1 and S2 the neutron mass is added.
All energies in keV. Uncertainty: one standard deviation, independent masses. # marks an extrapolated (not measured) input."""
import runpy,sys
from pathlib import Path
b=runpy.run_path(str(Path(__file__).resolve().parent/'10 build book.py'),run_name='library');F,M,MOD,value,EL=b['F'],b['M'],b['MOD'],b['value'],b['EL'];M20=b['P']['M20']
a=sys.argv[1:]
if len(a)<3 or a[0] not in F:print(__doc__);print('Filters:',', '.join(F));sys.exit()
f,Z=a[0],int(a[1]);N=[int(x) for x in a[2:4]];c=b['NEUT']*(1 if f=='S1' else 2 if f=='S2' else 0)
def one(n,t):
    try:v,u,ok=value(f,Z,n,t);return v+c,u,ok
    except KeyError:return None
if len(N)==1:
    n=N[0];s=0;w=F[f](1-2*(n%2),1-2*(Z%2));print(f'{f}  Z={Z} ({EL[Z]})  N={n}\n{"nuclide":>9}{"Z":>5}{"N":>5}{"weight":>8}{"mass excess":>15}{"uncert.":>10}{"product":>15}')
    for (dz,dn),x in sorted(w.items()):
        if (Z+dz,n+dn) not in M:sys.exit(f'No AME2026 mass for Z={Z+dz}, N={n+dn}')
        m=M[Z+dz,n+dn];print(f'{str(Z+dz+n+dn)+EL[Z+dz]:>9}{Z+dz:5}{n+dn:5}{str(x):>8}{m[0]:15.3f}{m[1]:10.3f}{float(x)*m[0]:15.3f}{" #" if m[2] else ""}')
    if c:print(f'{"neutron":>9}{c:52.3f}')
print(f'{"N":>4}{"AME2026":>12}{"uncert.":>9}{"AME2020":>12}{"uncert.":>9}'+''.join(f'{k:>12}' for k in MOD))
for n in range(N[0],N[-1]+1):
    r=[one(n,M),one(n,M20)];g=lambda x:f'{x[0]:11.1f}{" " if x[2] else "#"}{x[1]:9.1f}' if x else f'{"-":>12}{"-":>9}'
    print(f'{n:4}'+g(r[0])+g(r[1])+''.join(f'{x[0]:12.1f}' if (x:=one(n,MOD[k])) else f'{"-":>12}' for k in MOD))
