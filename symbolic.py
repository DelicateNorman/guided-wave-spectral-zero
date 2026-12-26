"""Exact checks on moments, harmonics, sign branches and the envelope."""
import sympy as S
k,x,z,v,K,T,L,c,d=S.symbols('k x z v K T L c d',real=True)
D=lambda f:-S.diff(f,x,2)
h=2*(1-x*x)*S.exp(-x*x/2)/(S.sqrt(3)*S.pi**S.Rational(1,4))
g=D(D(h))-4*h
f0=D(h)-2*h
f2=D(h)+2*h
def integrate(f):
    return S.simplify(S.integrate(S.expand(f),(x,-S.oo,S.oo)))
c0=integrate(g*f0)
c2=integrate(g*f2)
assert integrate(h*h)==1 and (c0,c2)==(S.Rational(159,8),S.Rational(311,8))
assert S.simplify(g-D(f0)-2*f0)==0
assert S.simplify(g-D(f2)+2*f2)==0
# T=cos(theta). Resolve the two harmonic coefficients as a polynomial.
r=-2*c*T-8*d*(4*T**3-3*T)-T*(c0+c2*(2*T*T-1))+L*T**3
ans=S.solve(S.Poly(r,T).all_coeffs(),[c,d])
critical=S.solve(ans[c],L)[0]
assert critical==S.Rational(629,12)
assert S.simplify(ans[c]-3*(L-critical)/8)==0
assert S.simplify(ans[d]-(L/4-c2/2)/8)==0
print("direct x-space c0,c2 and critical lambda",c0,c2,critical)
for sign in [-1,1]:
    tau=S.cosh(z)+sign*S.cosh(v)
    eta=S.sinh(z)+S.sinh(v)
    J=S.Matrix([tau,eta]).jacobian([z,v]).det()
    assert S.trigsimp(J-S.sinh(z-sign*v))==0
    assert S.trigsimp(tau**2-eta**2-(2+2*sign*S.cosh(z-sign*v)))==0
u=S.symbols('u',positive=True)
r=(S.Rational(3,2)/u+3*u/(u**2-4)-1)
assert S.cancel(-2*u*(u**2-4)*r)==2*u**3-9*u**2-8*u+12
print("harmonics, invariant masses, signed Jacobians and envelope derivative passed")
