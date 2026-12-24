"""First look at two further ideas that are NOT in the paper. Run: python "5 first look at further ideas.py"
A  Odd-A nuclei: the isospin ladder T = 1/2, 3/2, 5/2 as an independent test of T(T+1).
B  Remainder Xi (is a double closure the sum of its parts?) at every crossing of two shell closures with measured masses.
Tables: ../data/idea A odd-A isospin ladder.csv and ../data/idea B additivity of all crossings.csv"""
from masses import *
r=[]
for a in range(21,96,2):                                       # nuclei with T_z = T, Coulomb energy removed with b(A) and c(A)
    z=(a-1)//2;k=[(z-t,a-z+t) for t in (0,1,2)]                # T = 1/2, 3/2, 5/2; Z, N of the three isobars
    if any(i not in M26 for i in k):continue
    x,ux=b(a);y,uy=c(a);m=[M26[i] for i in k]
    e=[m[j][0]-m[0][0]-j*x-y*((j+.5)**2-.25) for j in (1,2)]   # M = a + b T_z + c T_z^2 for the analog states
    u=[math.hypot(j*ux,uy*((j+.5)**2-.25)) for j in (1,2)]
    R=e[1]/e[0];uR=R*abs(u[1]/e[1]-u[0]/e[0]);r.append((a,z,round(e[0],1),round(u[0],1),round(e[1],1),round(u[1],1),round(R,3),round(uR,3),round(e[0]*a/3e3,1)))
D=pd.DataFrame(r,columns=['A','Z of T=1/2','E(3/2)-E(1/2) (keV)','u1','E(5/2)-E(1/2) (keV)','u2','ratio','u_ratio','kappa from T=3/2 (MeV)']);D.to_csv(P/'data/idea A odd-A isospin ladder.csv',index=False,encoding='utf-8-sig')
for lo,hi in ((21,59),(61,95)):q=D[(D.A>=lo)&(D.A<=hi)];print(f'odd A {lo}-{hi}: n={len(q)}, ratio mean {q.ratio.mean():.2f} median {q.ratio.median():.2f} sd {q.ratio.std():.2f}; kappa {q.iloc[:,-1].mean():.0f} sd {q.iloc[:,-1].std():.0f} MeV')
print('expected ratio: T^2 3.00, T(T+1) 2.67, T(T+4) 2.33');print(D.to_string())
S=[]
for z in (8,14,20,28,40,50,82):
    for n in (8,14,20,28,32,34,40,50,56,82,126):
        v=value(xi(z,n))
        if v:g=value(da(z,n));S.append((f'{z+n}{EL[z] if z<len(EL) else "Pb"}',z,n,round(g[0]/1e3,2),round(v[0]/1e3,2),round(v[1]/1e3,2)))
S=pd.DataFrame(S,columns=['nucleus','Z','N','alpha gap (MeV)','Xi (MeV)','u']);S.to_csv(P/'data/idea B additivity of all crossings.csv',index=False,encoding='utf-8-sig');print(S.to_string())
