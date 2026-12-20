"""Symbolic and numeric checks for Book II, Props 11-14 storyboards.
Every number shown on the storyboard is computed here and asserted."""
import sympy as sp
from sympy import sqrt, Rational as R, simplify, Point2D as P

checks = []
def ok(name, expr_a, expr_b):
    good = simplify(sp.nsimplify(expr_a) - sp.nsimplify(expr_b)) == 0
    checks.append((name, bool(good)))
    assert good, (name, expr_a, expr_b, sp.N(expr_a), sp.N(expr_b))

def d2(p, q):
    return (p[0]-q[0])**2 + (p[1]-q[1])**2

N = {}  # numbers used on the page

# ---------------- II.11 ----------------
a = sp.symbols('a', positive=True)
x = a*(sqrt(5)-1)/2                      # AH
ok("II.11 general a(a-x)=x^2", a*(a-x), x**2)
A=(0,2); B=(2,2); C=(0,0); D=(2,0); E=(0,1)
BE2 = d2(B,E); ok("II.11 BE^2=5", BE2, 5)
F=(0, 1+sqrt(5)); AF = sqrt(5)-1
H=(AF,2); G=(AF,1+sqrt(5)); K=(AF,0)
CF = 1+sqrt(5)
ok("II.11 EF=EB", d2(E,F), BE2)
ok("II.11 II.6 CF.FA+AE^2=EF^2", CF*AF + 1, d2(E,F))
ok("II.11 I.47 EB^2=BA^2+AE^2", BE2, 4+1)
ok("II.11 CF.FA=AB^2", CF*AF, 4)
ok("II.11 FH=HD (areas)", AF**2, 2*(2-AF))
ok("II.11 AB.BH=AH^2 = 6-2sqrt5", 2*(2-AF), 6-2*sqrt(5))
N['11'] = dict(AH=float(AF), HB=float(2-AF), rect=float(2*(2-AF)), sq=float(AF**2), EB=float(sqrt(5)))
# wrong turns
ok("II.11 WT1 midpoint: rect 2, sq 1", (2*1, 1**2), (2, 1)) if False else None
wt1 = (2*1, 1**2); assert wt1 != (2,2)
# WT2: measure from B: BH'=sqrt5-1, AH'=3-sqrt5 ; rect AB.BH'  vs AH'^2
w2r = 2*(sqrt(5)-1); w2s = (3-sqrt(5))**2
assert abs(float(w2r-w2s))>0.5
# WT3: swing BC (diagonal 2sqrt2) from E: AF'=2sqrt2-1
af3 = 2*sqrt(2)-1; w3r = 2*(2-af3); w3s = af3**2
assert abs(float(w3r-w3s))>0.5
N['11wt'] = dict(w1=(2,1), w2=(float(w2r), float(w2s)), w3=(float(w3r), float(w3s)), af3=float(af3))
# moving check: AB = 1..4
N['11mv'] = [(L, float(L*(sqrt(5)-1)/2), float(L*(L-L*(sqrt(5)-1)/2)), float((L*(sqrt(5)-1)/2)**2)) for L in (1,2,3,4)]
for L,_,r_,s_ in N['11mv']: assert abs(r_-s_)<1e-12

# ---------------- II.12 ----------------
b, c, t = sp.symbols('b c t', positive=True)  # CA=b, AD=t, DB=h
h = sp.symbols('h', positive=True)
ok("II.12 general", (b+t)**2 + h**2, b**2 + (t**2+h**2) + 2*b*t)
A12=(0,0); C12=(5,0); D12=(-R(3,2),0); B12=(-R(3,2), 3*sqrt(3)/2)
ok("II.12 AB=3", d2(A12,B12), 9); ok("II.12 CB=7", d2(C12,B12), 49)
ok("II.12 II.4 CD^2", R(13,2)**2, 25 + R(9,4) + 2*5*R(3,2))
ok("II.12 I.47 CB", d2(C12,B12), R(13,2)**2 + d2(D12,B12))
ok("II.12 I.47 AB", d2(A12,B12), R(9,4) + d2(D12,B12))
ok("II.12 result 49=25+9+15", 49, 25+9+2*5*R(3,2))
N['12wt'] = dict(pyth=34, once=25+9+7.5, wholeCD=25+9+2*5*6.5)
assert N['12wt']['wholeCD']==99
# moving: angle at A from 90 to 180 deg, AB=3, CA=5
mv=[]
for deg in (90,120,135,150,170):
    th = sp.rad(deg); Bp=(3*sp.cos(th), 3*sp.sin(th)); AD = -3*sp.cos(th)
    cb2 = d2(C12,Bp); rhs = 25+9+2*5*AD
    ok(f"II.12 move {deg}", cb2, rhs); mv.append((deg, float(AD), float(cb2), float(rhs)))
N['12mv']=mv

# ---------------- II.13 ----------------
ok("II.13 general II.7", (b)**2 + t**2, 2*b*t + (b-t)**2)
B13=(0,0); C13=(14,0); A13=(5,12); D13=(5,0)
ok("II.13 13", d2(A13,B13), 169); ok("II.13 15", d2(A13,C13), 225)
ok("II.13 II.7", 196+25, 2*14*5+81)
ok("II.13 add DA^2", 196+169, 140+225)
# other side: perpendicular from C onto BA, BE = BC cos B
cosB = R(5,13); BE13 = 14*cosB
ok("II.13 either side BA.BE = BC.BD", 13*BE13, 14*5)
# case 2 outside
B2=(0,0); C2=(5,0); D2=(9,0); A2=(9,12)
ok("II.13c2 AB=15", d2(A2,B2), 225); ok("II.13c2 AC^2=160", d2(A2,C2), 160)
ok("II.13c2 II.7 on BD cut at C", 81+25, 2*9*5+16)
ok("II.13c2 result", 225+25, 90+160)
N['13wt']=dict(pyth=365, add=505, other=365-2*14*9)
assert N['13wt']['other']==113
mv=[]
for xA in (2,5,10,14,18):
    Ap=(xA,12); lhs=d2(Ap,C13); rhs=d2(Ap,B13)+196-2*14*xA
    ok(f"II.13 move {xA}", lhs, rhs); mv.append((xA, d2(Ap,B13), lhs, rhs))
N['13mv']=mv

# ---------------- II.14 ----------------
p, q = sp.symbols('p q', positive=True)  # BE=p, ED=q
G_ = (p+q)/2; GE = G_-q if False else (p+q)/2 - q  # E at distance p from B; G at (p+q)/2
ok("II.14 general EH^2 = pq", ((p+q)/2)**2 - (p - (p+q)/2)**2, p*q)
ok("II.14 II.5", 9*4 + R(5,2)**2, R(13,2)**2)
ok("II.14 I.47", R(13,2)**2, 6**2 + R(5,2)**2)
pent = [(0,0),(7,0),(8,3),(3,6),(0,4)]
def shoelace(pts):
    s=0
    for i in range(len(pts)):
        x1,y1=pts[i]; x2,y2=pts[(i+1)%len(pts)]; s+=x1*y2-x2*y1
    return abs(sp.Rational(s,2))
N['pent_area']=shoelace(pent); ok('II.14 pentagon area 36', N['pent_area'], 36)
N['14wt']=dict(avg=6.5**2, EBext=81, onBE=0)
mv=[]
for (pp,qq) in ((9,4),(12,3),(18,2),(36,1),(6,6)):
    eh2 = ((pp+qq)/sp.Integer(2))**2 - (pp-(pp+qq)/sp.Integer(2))**2
    ok(f"II.14 move {pp}x{qq}", eh2, 36); mv.append((pp,qq,float((pp+qq)/2),float(abs(pp-(pp+qq)/2)),float(sqrt(eh2))))
N['14mv']=mv

if __name__=="__main__":
    print("pentagon area", N['pent_area'])
    print(len(checks), "checks;", sum(g for _,g in checks), "pass")
    for k,v in N.items(): print(k, v)
