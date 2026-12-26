"""Independent scalar cross-checks for the open author choices. Standard library only."""
import math
from fractions import Fraction as F
def dv(m,z,n):
    return (m(z,n-2)+m(z-2,n)-m(z,n)-m(z-2,n-2))/4
def W(m,z):
    return dv(m,z,z)-(dv(m,z-2,z)+dv(m,z,z+2))/2
def diagonal(m,z,n):
    return m(z+2,n+2)+m(z-2,n-2)-2*m(z,n)
def gn(m,z,n):
    return m(z,n+2)+m(z,n-2)-2*m(z,n)
def gp(m,z,n):
    return m(z+2,n)+m(z-2,n)-2*m(z,n)
def ladder(z,n):
    T=F(abs(n-z),2)
    return 76*T*(T+1)/(n+z)
for k in range(3):
    for i in range(k+1):
        assert W(lambda z,n:F(z**i*n**(k-i)),40)==0
m=lambda z,n:F(z*z*n)
assert W(m,40)==-2
for i in range(5):
    for j in range(5):
        fn=lambda z,n:F(z**i*n**j)
        assert diagonal(fn,40,44)==gn(fn,40,44)+gp(fn,40,44)-4*(dv(fn,40,44)+dv(fn,42,46))
cusp=lambda z,n:F(47*abs(n-z),n+z)
for z in [28,40,48,50]:
    A=2*z
    assert diagonal(cusp,z,z)==0
    assert gn(cusp,z,z)==F(94,A+2)+F(94,A-2)
    print(f'A={A}  exact even-even two-neutron cusp {float(gn(cusp,z,z)):.6f} MeV, local 4W {188/A:.6f} MeV, diagonal 0')
print('W filter on Z^2 N = -2. Mixed-term gap identity checked on 25 monomials.')
print(f'Ladder at A=80, x=1 and kappa=76 MeV. Full stencil {float(W(ladder,40)):.6f} MeV, leading approximation {38/80:.6f} MeV.')
print(f'Pb central value divided by quoted uncertainty {4.52/.83:.3f}. This is a scale ratio for one chain, not a population test.')
for k,g,u0 in [('206Pt',46,31.7),('78Zr',375.5,3.3)]:
    u=math.hypot(u0,100)
    print(f'{k}  nearest spacing {g} keV, 2u={2*u:.2f} keV, pass={g>2*u}')
print('Five-value bias, normal limits in keV',[-68.94302196484196+i*1.96*181.46200381071355 for i in [-1,1]])
print('Training RMS from rounded residual standard error, keV',87.4*math.sqrt(16/21))
