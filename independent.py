"""Non-certified quadrature of the full outgoing spectrum in (k,eta)."""
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from math import sqrt,pi,exp,cosh,sinh
def profile(x):
    return 2*(1-x*x)*exp(-x*x/2)/(sqrt(3)*pi**.25)
def hhat(k):
    return 2*k*k*exp(-k*k/2)/(sqrt(3)*pi**.25)
def g(k): return (k**4-4)*hhat(k)
for k in [-5,-2,-sqrt(2),0,.5,1,2.5]:
    h=2*quad(profile,0,np.inf,weight="cos",wvar=k,epsabs=1e-12)[0]/sqrt(2*pi)
    assert abs(h-hhat(k))<1e-12
def response(k):
    return 4*pi*g(k)**2/(k*sinh(np.arccosh(k*k/2)))
m=minimize_scalar(lambda k:-response(k),bounds=(sqrt(2)+1e-6,5),method="bounded",options={"xatol":1e-13})
assert abs(-m.fun-137.116351629906)<1e-9
print("independent envelope", -m.fun)

# Distribution dmu=dz/2 on [-1,1], hence F=1/sqrt(2 omega^3), guide energy 2.
def outgoing(n):
    L=sqrt(2)
    U=sqrt(2*cosh(2))
    nodes,w=roots_legendre(n)
    total=0.
    for z,c in zip(nodes,w):
        k=L+(U-L)*(1+z)/2
        d=np.arccosh(k*k/2)
        cutoff=2*cosh(d/2)*sinh(1-d/2)
        eta=cutoff*nodes
        om=np.sqrt(2+k*k+eta**2)
        # Solve the two-body momentum equations directly by boosting from rest.
        xi=(eta-om*np.sqrt((k*k-2)/(k*k+2)))/2
        xj=eta-xi
        u=np.sqrt(1+xi*xi)
        v=np.sqrt(1+xj*xj)
        assert np.max(abs(u+v-om))<1e-13
        J=xj/v-xi/u
        rh=2*sqrt(2*pi)*g(k)/np.sqrt((2*u**3)*(2*v**3))/J
        total+=c*cutoff*np.dot(w,rh*rh)
    return 2*total*(U-L)/2/4

values=[outgoing(n) for n in (48,96,192,384)]
print("outgoing ratio at 48, 96, 192, 384 nodes",values)
assert max(abs(v-29.206569) for v in values)<2e-6
