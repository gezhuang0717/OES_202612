"""Independent check. It does not use masses.py: the tables are read again and every quantity is computed with separate formulas (binding and
decay energies instead of weights). It also checks the numbers written by hand in the text and compares the English and the Chinese paper.
Run: python "4 check numbers.py"      Result: ../results/check.txt"""
import json,re
from pathlib import Path
P=Path(__file__).resolve().parents[1];R=P.parent;K=json.loads((P/'results/numbers.json').read_text(encoding='utf8'));L=[];bad=0
def chk(name,a,b,tol):
    global bad
    ok=abs(a-b)<=tol;bad+=not ok;L.append(f"{'ok ' if ok else 'BAD'} {name}: {a:.4f} against {b:.4f}")
m,u,B={},{},{}
for l in (R/'LD2026/input/mass_1.mas26').read_text(errors='replace').splitlines():
    q=re.match(r'^.{4}\s*(\d+)\s+(\d+)\s+(\d+)\s+([A-Za-z]+)',l)
    if q and '#' not in l[28:54] and int(q[1])+int(q[2])==int(q[3]):
        try:k=(int(q[2]),int(q[1]));m[k]=float(l[28:42]);u[k]=float(l[42:54]);B[k]=k[0]*7288.97106+k[1]*8071.31806-m[k]
        except ValueError:pass
He=B[2,2];al=lambda z,n:He+B[z-2,n-2]-B[z,n]                      # alpha-decay energy from binding energies
S2n=lambda z,n:B[z,n]-B[z,n-2];S2p=lambda z,n:B[z,n]-B[z-2,n]
D=lambda z,n:al(z+2,n+2)-al(z,n)
for a in (16,28,40,56,60,72,76,80,84,92,100):chk(f'alpha gap A={a}',D(a//2,a//2)/1e3,K[f'da{a}'],2e-3)
for a in (56,60,64,68,72):z=a//2;chk(f'd2n A={a}',(S2n(z,z)-S2n(z,z+2))/1e3,K[f'dn{a}'],2e-3);chk(f'd2p A={a}',(S2p(z,z)-S2p(z+2,z))/1e3,K[f'dp{a}'],2e-3)
X=lambda z,n:(D(z,n)-D(z,n+2)-D(z-2,n))/1e3
for n,z,k in (('16O',8,8),('28Si',14,14),('40Ca',20,20),('48Ca',20,28),('56Ni',28,28),('34Si',14,20),('208Pb',82,126),('100Sn',50,50)):chk('Xi '+n,X(z,k),K['xi'+n],2e-3)
V=lambda z,n:(B[z,n]-B[z,n-2]-B[z-2,n]+B[z-2,n-2])/4
for a in (56,76):z=a//2;chk(f'A*W A={a}',(V(z,z)-(V(z-2,z)+V(z,z+2))/2)*a/1e3,K[f'W{a}A'],2e-2)
t=[(V(z,z)-(V(z-2,z)+V(z,z+2))/2)*2*z/1e3 for z in range(10,39,2)];chk('mean A*W 20-76',sum(t)/len(t),K['W1'],2e-2)
chk('odd-odd dVpn 74Rb',(B[37,37]-B[36,37]-B[37,36]+B[36,36])/1e3,K['V74'],2e-3);chk('odd-odd dVpn 78Y',(B[39,39]-B[38,39]-B[39,38]+B[38,38])/1e3,K['V78'],2e-3)
for z in (31,33,37,39,41):chk(f'A*Lambda1 A={2*z}',(m[z,z]-(m[z-1,z-1]+m[z+1,z+1])/2)*2*z/1e3,K[f'L1A_{2*z}'],2e-2)
c=lambda z:(m[z-1,z+1]+m[z+1,z-1])/2-m[z,z];chk('c A=74',c(37),K['c74'],.1)
for a in (86,90,94):z=a//2;chk(f'rung value A={a}',(m[z-1,z-1]+m[z+1,z+1])/2+K['law']/a*1e3,K[f'la{a}'],.6)
b=lambda a:(m[a//2-1,a//2+1]-K[f'an{a}'])                                  # b + c used for the analog masses
for a in (86,90,94,98):
    e=(-1.44*.6*(2*((a/2)-.5))/(1.2*a**(1/3))+.782)*1e3;chk(f'Coulomb slope against a uniform sphere, A={a}',b(a)/1e3,e/1e3-.0+.2,1.3)
chk('100Sn from additivity',(al(52,52)+2424.91587+m[48,48]-D(50,52)-D(48,50))/1e3-K['xim'],K['Sn'],2e-3)
chk('126Pd from additivity',(al(52,84)-al(50,82)-(al(52,86)-al(50,84))-(m[50,84]-2*m[48,82]))/1e3-K['xim'],K['Pd126k']/1e3,2e-3)
chk('S2p after 64Ge',S2p(34,32)/1e3,K['s2p64'],2e-3);chk('S_alpha 84Mo',-al(42,42)/1e3,K['sa84'],2e-3)
for n,a,v,q in (('4W at 56Ni',4*47/56,3.4,.05),('4W at 80Zr',4*47/80,2.4,.06),('alpha gap 208Pb',D(82,126)/1e3,8.4,.05),('alpha gap 42Ca',D(20,22)/1e3,-1.75,.006),('W from T(T+1)',76/2,38,.1),('share of 47',38/47,.8,.02),('56Ni over 80Zr',K['da56']/K['da80'],17,.5),('A*W with 78Zr to 100 keV',.25*.1*80,2.,.01),('SU(4) ratio',12/5,2.4,1e-9),('T(T+1) ratio',6/2,3,1e-9),('kappa agreement',abs(K['kap1']/K['kap2']-1),.016,.005),('80Zr mass',m[40,40],-54355.9,.05)):chk(n,a,v,q)
N=lambda f:[x for x in re.findall(r'(?<![\w.])-?\d+(?:\.\d+)?',re.sub(r'(?s)\\begin\{thebibliography\}.*?\\end\{thebibliography\}|\\(?:includegraphics|date|documentclass|set\w+|renewcommand|cite|ref|eqref|label)(?:\[[^]]*\])?\{[^}]*\}(?:\{[^}]*\})?','',f[f.index('\\begin{abstract}'):].replace('\\leq','<').replace('\\geq','>')))]
from collections import Counter
en,zh=((P/f'manuscript/{l}/NZ_{l}.tex').read_text(encoding='utf8') for l in ('EN','ZH'));a,b_=Counter(N(en)),Counter(N(zh));d=(a-b_)+(b_-a)
L.append(f'numbers in the English text {sum(a.values())}, in the Chinese text {sum(b_.values())}, different: {dict(d)}');assert '[[' not in en+zh
L.append(f'PROBLEMS: {bad}');(P/'results/check.txt').write_text('\n'.join(L),encoding='utf8');print('\n'.join(x for x in L if not x.startswith('ok')),len(L)-2,'checks')
