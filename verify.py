"""Enclose the guide benchmark and a universal ceiling by real balls."""
from flint import arb as R,ctx
ctx.prec=144

def need(p):
    if not p: raise ValueError("invalid or inconclusive certificate")

def stationary():
    def p(x): return 2*x**3-9*x**2-8*x+12
    l=R(2)
    r=R(6)
    for _ in range(108):
        c=(l+r)/2
        if p(c)<0: l=c
        elif p(c)>0: r=c
        else: break
    need(p(l)<0 and p(r)>0)
    u=l.union(r)
    v=u*(u*u-4)
    return u,32*R.pi().sqrt()/3*v*v.sqrt()*(-u).exp()

def uniform(n):
    # z uniform on [-1,1]. Integrate in the difference d in [0,2].
    def factors(i):
        d=2*R(i)/n
        u=2*d.cosh()
        v=u*(u*u-4)
        inc=v*v.sqrt()
        dec=((-u).exp()*(R(1).sinh().atan()+(1-d).sinh().atan()))
        return inc,dec
    lower=upper=R(0)
    a,b=factors(0)
    for i in range(1,n+1):
        c,d=factors(i)
        lower+=a*d
        upper+=c*b
        a,b=c,d
    return 32*R.pi().sqrt()/(3*n)*lower.union(upper)

def verify(record):
    need(type(record) is list and len(record)==4)
    need(all(type(e) is int for e in record))
    n,l,r,cap=record
    need(8<=n<=65536 and 0<l<r<cap<10**6)
    u,v=stationary()
    need(v<R(cap)/1000)
    q=uniform(n)
    need(q>R(l)/1000 and q<R(r)/1000)
    return u,v,q

if __name__=="__main__":
    import json,sys
    from pathlib import Path
    x=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else "bounds.json").read_text())
    u,v,q=verify(x)
    print("stationary k squared",u.str(20),"universal envelope",v.str(20))
    print("uniform benchmark","lower",q.lower().str(14),"upper",q.upper().str(14))
