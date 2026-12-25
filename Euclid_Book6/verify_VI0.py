"""Exact checks for the Book VI Definitions storyboard. Every number on a card comes from N."""
import sympy as sp
from sympy import sqrt, Rational as R, acos, deg

checks = []
def ok(name, a, b):
    good = sp.simplify(sp.nsimplify(a) - sp.nsimplify(b)) == 0
    checks.append((name, bool(good))); assert good, (name, a, b)
def yes(name, c):
    checks.append((name, bool(c))); assert c, name
def L(p, q): return sqrt(sum((sp.sympify(a) - b)**2 for a, b in zip(p, q)))
def cosat(v, a, b):
    u, w = [a[i]-v[i] for i in (0, 1)], [b[i]-v[i] for i in (0, 1)]
    return sp.simplify(R(u[0]*w[0]+u[1]*w[1]) / (L(v, a)*L(v, b)))
def degf(c): return float(deg(acos(c)))
def area(P):
    return sp.Abs(sum(P[i][0]*P[(i+1) % len(P)][1] - P[(i+1) % len(P)][0]*P[i][1] for i in range(len(P))))/2
def angs(P): return [cosat(P[i], P[i-1], P[(i+1) % len(P)]) for i in range(len(P))]
def sides(P): return [L(P[i], P[(i+1) % len(P)]) for i in range(len(P))]
N = {}

# ---- Def. 1: Byrne's two pairs, each scaled 2 : 1
TRI = [(0, 0), (6, 0), (3, 4)]; TRI2 = [(2*x, 2*y) for x, y in TRI]
PAR = [(0, 0), (4, 0), (7, 4), (3, 4)]; PAR2 = [(2*x, 2*y) for x, y in PAR]
for nm, P, Q, S in (("triangle", TRI, TRI2, (6, 5, 5)), ("parallelogram", PAR, PAR2, (4, 5, 4, 5))):
    for i, (a, b) in enumerate(zip(angs(P), angs(Q))): ok(f"D1 {nm} angle {i} equal", a, b)
    for i, (a, b, s) in enumerate(zip(sides(P), sides(Q), S)):
        ok(f"D1 {nm} side {i}", a, s); ok(f"D1 {nm} side {i} doubled", b, 2*s)
N['base'], N['apex'] = degf(angs(TRI)[0]), degf(angs(TRI)[2])
N['pa'], N['pb'] = degf(angs(PAR)[0]), degf(angs(PAR)[1])
ok("D1 cos base angle 3/5", angs(TRI)[0], R(3, 5)); ok("D1 5:6 = 10:12", R(5, 6), R(10, 12)); ok("D1 4:5 = 8:10", R(4, 5), R(8, 10))
yes("D1 triangle angles sum 180", abs(2*N['base'] + N['apex'] - 180) < 1e-9)

# ---- wrong turn 1: equal angles only; then proportional sides only
SQ, RC = [(0, 0), (4, 0), (4, 4), (0, 4)], [(0, 0), (8, 0), (8, 4), (0, 4)]
for i, c in enumerate(angs(SQ) + angs(RC)): ok(f"W1 right angle {i}", c, 0)
yes("W1 4:4 is not 8:4", R(4, 4) != R(8, 4))
SQ5, RH = [(0, 0), (5, 0), (5, 5), (0, 5)], [(0, 0), (5, 0), (8, 4), (3, 4)]
for i, s in enumerate(sides(SQ5) + sides(RH)): ok(f"W1 side 5 no. {i}", s, 5)
ok("W1 rhombus angle cos 3/5", angs(RH)[0], R(3, 5)); N['rh'] = degf(angs(RH)[0])

# ---- Def. 2: 6 by 2 and 4 by 3
ok("D2 6:4 = 3:2", R(6, 4), R(3, 2)); ok("D2 areas equal", 6*2, 4*3)
ok("D2 other pairing 6:3 = 4:2", R(6, 3), R(4, 2))
# ---- wrong turn 2: 6 by 2 and 3 by 1 (same order both times)
ok("W2 6:3 = 2:1, proportional", R(6, 3), R(2, 1)); yes("W2 6:3 is not 1:2", R(6, 3) != R(1, 2))
yes("W2 other pairing 6:1 is not 3:2", R(6, 1) != R(3, 2))
ok("W2 the side that works is 4", 2*R(6, 3), 4); yes("W2 areas 12 and 3", 6*2 != 3*1)

# ---- Def. 3: a line of 10
g = 5*(sqrt(5)-1); l = 10 - g
ok("D3 10:g = g:l", 10/g, g/l); ok("D3 l = 15 - 5 sqrt5", l, 15 - 5*sqrt(5))
ok("D3 square on greater = rectangle", g**2, 10*l); ok("D3 VI.30/II.11 golden ratio", 10/g, (1+sqrt(5))/2)
yes("D3 greater > less", g > l); yes("D3 the cut is irrational", g.is_rational is False)
N['g'], N['l'], N['phi'], N['g2'] = float(g), float(l), float(10/g), float(sp.expand(g**2))
x = sp.symbols('x', positive=True)
yes("D3 the cut is unique on 0..10", [s for s in sp.solve(x**2 - 10*(10-x), x) if s < 10] == [sp.expand(g)] or len(sp.solve(x**2 - 10*(10-x), x)) == 1)
stops = [5, R(11, 2), 6, g, 7]
N['stops'] = [(float(s), float(10/s), float(s/(10-s))) for s in stops]
yes("D3 ratios agree only at the fourth stop", [bool(sp.simplify(10/s - s/(10-s)) == 0) for s in stops] == [0, 0, 0, 1, 0])
yes("D3 before the cut first ratio is larger, after it smaller", 10/R(6) > R(6)/4 and R(10, 7) < R(7, 3))

# ---- Def. 4: Byrne's four figures, all 12 high
YT = [(0, 0), (15, 0), (R(15, 2), 12)]
BP = [(0, 0), (5, 0), (14, 12), (9, 12)]
KT = [(0, 0), (7, 0), (12, 12)]
RP = [(5, 0), (10, 0), (15, 6), (R(15, 2), 12), (0, 6)]
for nm, P in (("yellow", YT), ("blue", BP), ("black", KT), ("red", RP)): ok(f"D4 {nm} is 12 high", max(p[1] for p in P), 12)
yes("D4 yellow foot on the base", 0 < YT[2][0] < 15); yes("D4 red foot on the base", 5 < RP[3][0] < 10)
yes("D4 blue feet at 9 and 14, both past 5", 9 > 5 and 14 > 5); ok("D4 blue slant side 15", L(BP[0], BP[3]), 15)
yes("D4 blue is a parallelogram", BP[2][0]-BP[1][0] == BP[3][0]-BP[0][0])
ok("D4 black foot 5 past the base", KT[2][0] - KT[1][0], 5)
# ---- wrong turn 3
ok("W3 side 13", L(KT[1], KT[2]), 13); ok("W3 cos angle with base produced = 5/13", cosat((7, 0), (12, 12), (20, 0)), R(5, 13))
N['slant'] = degf(R(5, 13)); ok("W3 area 42 = half of 7 x 12", area(KT), R(7*12, 2)); yes("W3 7 x 13 / 2 = 45.5 is not 42", R(7*13, 2) != area(KT))
# ---- another side as base; triangles of one height
ok("D4 5,5,6: base 6 altitude 4", 2*area(TRI)/6, 4); ok("D4 5,5,6: base 5 altitude 4.8", 2*area(TRI)/5, R(24, 5)); ok("6 x 4 = 5 x 4.8", 6*4, 5*R(24, 5))
F = (R(54, 25), R(72, 25))      # foot of the perpendicular from (6,0) to the side (0,0)-(3,4)
ok("D4 foot lies on the side", F[0]*4 - F[1]*3, 0); ok("D4 foot square", (F[0]-6)*3 + F[1]*4, 0); ok("D4 length 4.8", L(F, (6, 0)), R(24, 5))
N['F'] = tuple(map(float, F))
ok("VI.1 yellow area 90", area(YT), 90); ok("VI.1 90:42 = 15:7", area(YT)/area(KT), R(15, 7))
if __name__ == "__main__": print(len(checks), "checks pass"); print(N)
