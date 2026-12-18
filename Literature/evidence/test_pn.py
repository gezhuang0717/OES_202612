"""Check responses to isolated mass-excess terms, in keV, with exact rational arithmetic."""
from fractions import Fraction as F
def filters(m,z,n):
    V=-F(1,4)*(m(z,n)-m(z,n-2)-m(z-2,n)+m(z-2,n-2))
    def D(i):return F((-1)**n,2)*(m(i,n-1)-2*m(i,n)+m(i,n+1))
    return V,D(z)-(D(z-1)+D(z+1))/2
ncase=0
for z in range(8,108):
 for n in range(8,168):
    for alpha,eps in [(7,0),(-7,0),(0,100),(-7,100)]:
        def mass(x,y):return alpha*x*y-eps*(x%2)*(y%2)
        assert filters(mass,z,n)==(-alpha,(-1)**z*eps)
        ncase+=1
print('PASS',ncase,'exact cases including both parities, positive and negative bilinear terms, and superposition')
