from sympy import *
I4=eye(4); one=ones(4,1)
Q2=I4-Rational(1,2)*one*one.T
res=[]
def chk(step,ok,note=""): res.append((step,bool(ok),note)); print(f"{step:4} {'PASS' if ok else 'FAIL'}  {note}")
# Q2 explicit (2.5)
chk("S1", Q2==Rational(1,2)*Matrix(4,4,lambda i,j:1 if i==j else -1), "Q2 = I - 1/2 11^T matches explicit matrix (2.5)")
# Base configuration of Fig 3: outer r=1 @0 (b=-1), b=2 @ +-1/2, b=3 @ 2i/3
circ=[(-1,0+0*I),(2,Rational(1,2)),(2,-Rational(1,2)),(3,2*I/3)]
# tangency check: |zi-zj| = |ri +- rj|
def tang(a,b):
    (b1,z1),(b2,z2)=a,b; r1,r2=1/S(b1),1/S(b2); d=Abs(z1-z2)
    return simplify(d-Abs(r1+r2))==0
chk("S2", all(tang(circ[i],circ[j]) for i in range(4) for j in range(i+1,4)), "(-1,2,2,3) circles are mutually tangent (signed radii)")
b=Matrix([c[0] for c in circ]); c=Matrix([c[0]*c[1] for c in circ])
chk("S3", (b.T*Q2*b)[0]==0, f"Descartes (1.1): sum b^2={sum(x**2 for x in b)}, (sum b)^2/2={sum(b)**2/2}")
chk("S4", simplify(expand((c.T*Q2*c)[0]))==0, "Complex Descartes (2.2) for these centres")
# (2.3)
chk("S5", simplify(sum(b[i]*c[i] for i in range(4)) - Rational(1,2)*sum(b)*sum(c))==0, "relation (2.3)")
# w-shift derivation: (2.2) with z->z+w gives (1.1),(2.3)
w=symbols('w'); cw=Matrix([circ[i][0]*(circ[i][1]+w) for i in range(4)])
chk("S6", simplify(expand((cw.T*Q2*cw)[0]))==0, "(2.2) still holds after translating all centres by w")
M=Matrix([[bb, bb*re(z), bb*im(z)] for bb,z in circ])
chk("S7", simplify(M.T*Q2*M)==diag(0,2,2), "Extended Descartes (2.9): M^T Q2 M = diag(0,2,2)")
# Reflection (2.1),(2.4): replace circle 4 (b=3) and circle 1 (b=-1)
def reflect(cfg,k):
    others=[cfg[i] for i in range(4) if i!=k]
    nb=2*sum(o[0] for o in others)-cfg[k][0]
    nbz=2*sum(o[0]*o[1] for o in others)-cfg[k][0]*cfg[k][1]
    new=list(cfg); new[k]=(nb,simplify(nbz/nb)); return new
c2=reflect(circ,3); c3=reflect(circ,0)
chk("S8", c2[3]==(3,-2*I/3), f"(2.1)/(2.4): replacing b=3 gives {c2[3]}")
chk("S9", c3[0][0]==15 and all(tang(c3[0],c3[j]) for j in range(1,4)), f"replacing b=-1 gives b=15 at z={c3[0][1]}, tangent to the other three")
# Augmented coordinates (3.8): bbar = b|x|^2 - 1/b
def wrow(bb,z): return [bb*Abs(z)**2-1/S(bb), bb, bb*re(z), bb*im(z)]
W=Matrix([wrow(*cc) for cc in circ]); W=W.applyfunc(simplify)
print("W =",W.tolist())
chk("S10", simplify(W.T*Q2*W)==Matrix([[0,-4,0,0],[-4,0,0,0],[0,0,2,0],[0,0,0,2]]), "Augmented theorem (3.11)")
P=Matrix([[0,1,0,0],[1,0,0,0],[0,0,1,0],[0,0,0,1]])
# inversion (3.10): W' (inverted config) = W P since P^2=I
Wp=W*P; chk("S11", simplify(Wp.T*Q2*Wp)==Matrix([[0,-4,0,0],[-4,0,0,0],[0,0,2,0],[0,0,0,2]]), "(3.10) inverted configuration W P also satisfies (3.11)")
G=Matrix([[1,1,0,0],[-1,1,0,0],[0,0,1,0],[0,0,0,1]])
Wplus=W*G.inv(); J=diag(-1,1,1,1)
chk("S12", simplify(Wplus.T*Q2*Wplus)==diag(-2,2,2,2), "Spherical generalized Descartes (4.5) via W=W+ G (5.1)")
chk("S13", simplify(G.T*diag(-2,2,2,2)*G)==Matrix([[0,-4,0,0],[-4,0,0,0],[0,0,2,0],[0,0,0,2]]), "G^T diag(-2,2,..)G = (3.11) matrix (proof in sec 5)")
chk("S14", simplify(Wplus*J*Wplus.T)==2*I4-one*one.T, "(4.9) W+ J W+^T = 2I - 11^T (diag 1, off-diag -1: Lemma 4.3)")
chk("S15", simplify(2*I4-one*one.T - 2*Q2.inv())==zeros(4), "2I-11^T = 2 Q2^{-1}")
cot=Wplus[:,0]; chk("S16", list(cot)==[0,1,1,2], f"spherical cot(alpha) column = {list(cot)} (paper: (0,1,1,2))")
s=symbols('s'); 
# spherical Soddy-Gossett (4.3) n=2
chk("S17", sum(x**2 for x in cot)==Rational(1,2)*sum(cot)**2-2, "spherical Soddy-Gossett (4.3)")
Wminus=Wplus*P
chk("S18", simplify(Wminus.T*Q2*Wminus)==diag(2,-2,2,2), "Hyperbolic generalized Descartes (6.7) via (6.8)")
coth=Wminus[:,0]; chk("S19", list(coth)==[-1,1,1,1], f"hyperbolic coth column = {list(coth)} (paper: (-1,1,1,1))")
chk("S20", sum(x**2 for x in coth)==Rational(1,2)*sum(coth)**2+2, "hyperbolic Soddy-Gossett (6.5)")
G2=Matrix([[-1,1,0,0],[1,1,0,0],[0,0,1,0],[0,0,0,1]])
chk("S21", simplify(Wminus*G2-W)==zeros(4), "(7.1) W = W- [[-1,1],[1,1]]")
# Loxodromic sequences
def seq(x0,n=10):
    x=list(x0)
    while len(x)<n: x.append(2*x[-1]+2*x[-2]+2*x[-3]-x[-4])
    return x
E,Sq,H=seq([-1,2,2,3]),seq([0,1,1,2]),seq([-1,1,1,1])
print("E",E,"\nS",Sq,"\nH",H)
chk("S22", E[:6]==[-1,2,2,3,15,38] and Sq[:6]==[0,1,1,2,8,21] and H[:6]==[-1,1,1,1,7,17], "recurrence reproduces paper's E,S,H openings")
chk("S23", all(Sq[i]+H[i]==E[i] for i in range(10)), "S + H = E")
# Lemma 4.4 generic numeric check
import random
A=diag(-1,1,1,1); Wr=Matrix(4,4,lambda i,j:Rational(random.randint(-9,9),random.randint(1,5)))+5*I4
B=Wr*A*Wr.T; chk("S24", simplify(Wr.T*B.inv()*Wr-A.inv())==zeros(4), "Lemma 4.4 (random W)")
# 3D Soddy-Gossett example: 4 unit spheres tetrahedron + inner sphere
from sympy import sqrt as sq
b5=[1,1,1,1]; x=symbols('x'); sols=solve(Eq(sum(t**2 for t in b5)+x**2, Rational(1,3)*(sum(b5)+x)**2),x)
chk("S25", any(simplify(s0-(2+sqrt(6)))==0 for s0 in sols), f"Soddy-Gossett n=3 for four unit spheres: inner bend = {sols}")
print(sum(r[1] for r in res),"/",len(res),"pass")
# Added for Act 6: per-circle spherical/hyperbolic values incl. the bend-15 circle
def bbar(bb,z): return simplify(bb*Abs(z)**2-1/S(bb))
allc=circ+[(15,4*I/15)]
cots=[simplify((bb+bbar(bb,z))/2) for bb,z in allc]; coths=[simplify((bb-bbar(bb,z))/2) for bb,z in allc]
chk("S26", cots==[0,1,1,2,8], f"cot = (b+b̄)/2 from (5.1): {cots}")
chk("S27", coths==[-1,1,1,1,7], f"coth = (b-b̄)/2 from (7.1): {coths}")

# CI: exit non-zero if any check failed
import sys
_failed = [r[0] for r in res if not r[1]]
print(f"{len(res) - len(_failed)}/{len(res)} pass" + (f"; FAILED: {_failed}" if _failed else ""))
sys.exit(1 if _failed else 0)
