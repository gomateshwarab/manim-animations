"""Checks every on-screen step of the film. Run: python production/verify.py"""

# ===== verify.py =====
def run_verify():
    import sympy as sp, numpy as np
    r,t=sp.symbols('r theta',positive=True)
    pi=sp.pi
    Er2=sp.integrate(2*r**2,(r,0,1)); Er3=sp.integrate(2*r**3,(r,0,1))
    EOPQ=sp.Rational(1,2)*Er2**2*sp.integrate(sp.sin(t),(t,0,pi))/pi
    Esum=3*EOPQ
    EpOPR=sp.Rational(1,2)*Er2**2*sp.integrate(2*t/pi**2*sp.sin(t),(t,0,pi))
    EpChi=sp.Rational(1,2)*Er3**2*sp.integrate(2*t/pi**2*sp.sin(t)**2/t,(t,0,pi))
    corr=2*EpOPR-sp.Rational(2,3)*EpChi
    EPQR=sp.simplify(Esum-sp.Rational(3,4)*corr)
    P=sp.simplify(1-4*EPQR/pi)
    rows=[("E[OPQ]",EOPQ,4/(9*pi)),("E[sum]",Esum,4/(3*pi)),("E'[OPR]",EpOPR,4/(9*pi)),
    ("E'[chi OPR]",EpChi,1/(8*pi)),("correction",corr,sp.Rational(29,36)/pi),("E[PQR]",EPQR,sp.Rational(35,48)/pi),
    ("P(convex)",P,1-sp.Rational(35,12)/pi**2)]
    for n,a,b in rows: print(n,sp.simplify(a),"| matches PDF:",sp.simplify(a-b)==0)
    print("P numeric",float(P))
    # Monte Carlo
    rng=np.random.default_rng(1); N=2_000_000
    def disc(n):
        rr=np.sqrt(rng.random(n)); a=rng.random(n)*2*np.pi; return rr*np.cos(a),rr*np.sin(a)
    pts=[disc(N) for _ in range(4)]
    def cr(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def inside(s,a,b,c):
        d1,d2,d3=cr(a,b,s),cr(b,c,s),cr(c,a,s); return ((d1>0)&(d2>0)&(d3>0))|((d1<0)&(d2<0)&(d3<0))
    P_,Q_,R_,S_=pts
    nc=inside(S_,P_,Q_,R_)|inside(P_,Q_,R_,S_)|inside(Q_,R_,S_,P_)|inside(R_,S_,P_,Q_)
    print("MC P(convex)",1-nc.mean())
    print("MC E[PQR]",np.abs(cr(P_,Q_,R_)).mean()/2, float(35/(48*np.pi)))
    ang=[np.arctan2(p[1],p[0]) for p in (P_,Q_,R_)]
    O=(np.zeros(N),np.zeros(N)); U=[(np.cos(a),np.sin(a)) for a in ang]
    print("MC P(centre in P'Q'R')",inside(O,*U).mean())

# ===== verify2.py =====
def run_verify2():
    import numpy as np
    rng=np.random.default_rng(2); N=2_000_000
    # uniform on triangle t1,t2>=0, t1+t2<=pi
    a,b=rng.random(N),rng.random(N); m=a+b>1; a[m],b[m]=1-a[m],1-b[m]
    t1,t2=a*np.pi,b*np.pi
    r=np.sqrt(rng.random((3,N)))
    P=np.stack([r[0],0*r[0]]);Q=np.stack([r[1]*np.cos(t1),r[1]*np.sin(t1)]);R=np.stack([r[2]*np.cos(t1+t2),r[2]*np.sin(t1+t2)])
    O=np.zeros_like(P)
    def A(x,y,z): return np.abs((y[0]-x[0])*(z[1]-x[1])-(y[1]-x[1])*(z[0]-x[0]))/2
    s=A(O,P,Q)+A(O,Q,R)+A(O,R,P)-A(P,Q,R)
    print("E'(sum-PQR) MC",s.mean()," exact 29/(36pi)=",29/(36*np.pi))

# ===== verify3.py =====
def run_verify3():
    import numpy as np
    rng=np.random.default_rng(5); N=2_000_000
    def pts(n, wrong=False):
        r=rng.random(n) if wrong else np.sqrt(rng.random(n)); a=rng.random(n)*2*np.pi
        return np.stack([r*np.cos(a),r*np.sin(a)])
    def cr(a,b,c): return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    def inside(s,a,b,c):
        d1,d2,d3=cr(a,b,s),cr(b,c,s),cr(c,a,s); return ((d1>0)&(d2>0)&(d3>0))|((d1<0)&(d2<0)&(d3<0))
    def pconv(wrong):
        P,Q,R,S=[pts(N,wrong) for _ in range(4)]
        nc=inside(S,P,Q,R)|inside(P,Q,R,S)|inside(Q,R,S,P)|inside(R,S,P,Q); return 1-nc.mean()
    print("wrong sampling (r uniform) P(convex) MC:",pconv(True))
    P,Q,R=[pts(N) for _ in range(3)]
    print("E[signed area] MC:",(cr(P,Q,R)/2).mean())
    print("E[|area|] MC:",np.abs(cr(P,Q,R)/2).mean(), 35/(48*np.pi))
    d=np.linalg.norm(P-Q,axis=0).mean(); print("mean distance MC:",d," 128/(45pi)=",128/(45*np.pi))
    s=128/(45*np.pi); A=np.sqrt(3)/4*s**2; print("equilateral area",A," => P=",1-4*A/np.pi)

# ===== verify4.py =====
def run_verify4():
    import sympy as sp, numpy as np
    from scipy import integrate
    pi=np.pi
    # Elkies: E = 32/(9 pi^2) ∫∫ sin^3 a sin^3 b |sin(a-b)|, [0,pi]^2
    a,b=sp.symbols('a b')
    inner=sp.integrate(sp.sin(a)**3*sp.sin(b)**3*sp.sin(a-b),(b,0,a))   # b<a region, sin(a-b)>=0
    I=2*sp.integrate(sp.expand(sp.simplify(inner)),(a,0,sp.pi))
    E=sp.simplify(sp.Rational(32,9)/sp.pi**2*I); print("Elkies E =",E, "target 35/(36pi):",sp.simplify(E-sp.Rational(35,36)/sp.pi)==0)
    c=sp.symbols('c'); print("E[c^2] =",sp.integrate(6*c**7,(c,0,1)), " E[PQR]=",sp.simplify(sp.integrate(6*c**7,(c,0,1))*E))
    # MC: one point on unit circle
    rng=np.random.default_rng(9);N=2_000_000
    def pts(n): r=np.sqrt(rng.random(n));t=rng.random(n)*2*pi;return r*np.cos(t),r*np.sin(t)
    A=pts(N);B=pts(N)
    print("MC E with C=(1,0):",np.abs((A[0]-1)*B[1]-(B[0]-1)*A[1]).mean()/2, float(35/(36*pi)))
    # Savitt
    h=sp.symbols('h',positive=True)
    f=sp.Rational(16,3)/sp.pi*(1-h**2)**sp.Rational(3,2)
    print("density integrates to",sp.simplify(sp.integrate(f,(h,0,1))))
    Ah=lambda x: np.arccos(x)-x*np.sqrt(1-x*x)
    fn=lambda x:16/(3*pi)*(1-x*x)**1.5
    K=integrate.quad(lambda x:2/pi*Ah(x)*(pi-Ah(x))*fn(x),0,1)[0]
    print("B+2A numeric",K," (35+24pi^2)/(72pi)=",(35+24*pi**2)/(72*pi))
    print("A from 4A+3B=pi:",(3*K-pi)/2, 35/(48*pi))
    # MC distance of line through two random points to O
    D=pts(N);E2=pts(N)
    dx,dy=E2[0]-D[0],E2[1]-D[1]; hh=np.abs(D[0]*dy-D[1]*dx)/np.hypot(dx,dy)
    hist,edges=np.histogram(hh,bins=10,range=(0,1),density=True); mids=(edges[:-1]+edges[1:])/2
    print("h density MC vs formula:",np.round(hist,3),np.round(fn(mids),3))
    # Savitt: expected area on side of DE not containing F = B+2C ; C=A check MC
    F=pts(N)
    def side(px,py): return np.sign(dx*(py-D[1])-dy*(px-D[0]))
    sF=side(*F); 
    Ahh=Ah(hh)  # smaller segment area
    # which side has O? smaller segment is opposite O. F in smaller segment iff side(F)!=side(O)
    sO=side(np.zeros(N),np.zeros(N)); inSmall=sF!=sO
    area=np.where(inSmall,pi-Ahh,Ahh); print("MC B+2A:",area.mean(), K)

if __name__ == "__main__":
    print('--- verify ---'); run_verify()
    print('--- verify2 ---'); run_verify2()
    print('--- verify3 ---'); run_verify3()
    print('--- verify4 ---'); run_verify4()
