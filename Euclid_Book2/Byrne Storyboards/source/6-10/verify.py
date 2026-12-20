"""Symbolic + numeric checks for Book II, Props 6-10 storyboards."""
import sympy as sp
from fractions import Fraction as Fr

ok = []
def claim(name, cond):
    ok.append((name, bool(cond)))
    if not cond:
        print("FAIL:", name)

a, x, y, z, b, d = sp.symbols("a x y z b d", positive=True)

# ---------- II.6 : AB = 2a bisected at C, produced BD = d.  AD*DB + CB^2 = CD^2
AD, DB, CB, CD, AC = 2*a + d, d, a, a + d, a
claim("II.6 identity", sp.expand(AD*DB + CB**2 - CD**2) == 0)
# Byrne pieces: square on CD = red (CB^2) + 2 yellow (CB*BD) + blue (BD^2); black = AC*BD
claim("II.6 pieces fill square on CD", sp.expand(CB**2 + 2*CB*DB + DB**2 - CD**2) == 0)
claim("II.6 column = AD*DB", sp.expand(DB**2 + CB*DB + AC*DB - AD*DB) == 0)
claim("II.6 gnomon = column", sp.expand((2*CB*DB + DB**2) - (DB**2 + CB*DB + AC*DB)) == 0)
# numbers a=2,d=1
n = {a: 2, d: 1}
v = lambda e: e.subs(n)
claim("II.6 small: 5*1+4 = 9", v(AD*DB) == 5 and v(CB**2) == 4 and v(CD**2) == 9)
claim("II.6 WT1 copy II.5: 5+9=14 vs 4", v(AD*DB + CD**2) == 14 and v(CB**2) == 4)
claim("II.6 WT2 AB*BD + CB^2 = 8 vs 9", v(2*a*d + CB**2) == 8)
claim("II.6 WT3 AC^2+BD^2 = 5 vs 9", v(AC**2 + DB**2) == 5)
for dd in [Fr(1, 2), 1, 2, 3]:
    claim(f"II.6 moving d={dd}", (4 + dd)*dd + 4 == (2 + dd)**2)

# ---------- II.7 : AB = AC + CB, AC = y, CB = z.  AB^2 + CB^2 = 2 AB*CB + AC^2
AB = y + z
claim("II.7 identity", sp.expand(AB**2 + z**2 - 2*AB*z - y**2) == 0)
claim("II.7 AF+CE = gnomon + CF", sp.expand(2*AB*z - ((AB**2 - y**2) + z**2)) == 0)
n = {y: 3, z: 2}; v = lambda e: e.subs(n)
claim("II.7 small 25+4 = 20+9 = 29", v(AB**2 + z**2) == 29 and v(2*AB*z + y**2) == 29)
claim("II.7 pieces 9,4,6,6 make 25", 9 + 4 + 6 + 6 == 25)
claim("II.7 WT1 AC^2+2CB^2 = 17", v(y**2 + 2*z**2) == 17)
claim("II.7 WT2 2*AB*AC + CB^2 = 34", v(2*AB*y + z**2) == 34)
claim("II.7 WT3 AF+CE = 20 vs gnomon 16", v(2*AB*z) == 20 and v(AB**2 - y**2) == 16)
for c in [1, 2, 3, 4]:
    claim(f"II.7 moving CB={c}", 25 + c*c == 2*5*c + (5 - c)**2)

# ---------- II.8 : AB = x cut at C, CB = z, AC = x - z, BD = CB.  AD^2 = 4 AB*BC + AC^2
claim("II.8 identity", sp.expand((x + z)**2 - 4*x*z - (x - z)**2) == 0)
claim("II.8 Byrne via II.4", sp.expand((x + z)**2 - (z**2 + x**2 + 2*x*z)) == 0)
claim("II.8 Byrne via II.7", sp.expand(z**2 + x**2 - (2*x*z + (x - z)**2)) == 0)
n = {x: 5, z: 2}; v = lambda e: e.subs(n)
claim("II.8 small 49 = 40 + 9", v((x + z)**2) == 49 and v(4*x*z) == 40 and v((x - z)**2) == 9)
# Euclid's 8 pieces on grid widths [3,2,2]
W = [3, 2, 2]
cells = {(i, j): W[i]*W[j] for i in range(3) for j in range(3)}
g = [cells[k] for k in cells if k != (0, 0)]
claim("II.8 gnomon 8 pieces: 4x6 + 4x4 = 40", sorted(g) == [4]*4 + [6]*4 and sum(g) == 40)
claim("II.8 pairs make four 5x2 rectangles", 6 + 4 == 5*2)
claim("II.8 WT1 4*AB*BC only = 40 vs 49", v(4*x*z) == 40)
claim("II.8 WT2 with CB^2: 44", v(4*x*z + z**2) == 44)
claim("II.8 WT3 eight pieces of 6: 57", 8*6 + 9 == 57)
for c in [1, 2, 3, 4]:
    claim(f"II.8 moving CB={c}", (5 + c)**2 == 4*5*c + (5 - c)**2)

# ---------- II.9 : AC = CB = y, CD = z, AD = y+z, DB = y-z.  AD^2+DB^2 = 2(AC^2+CD^2)
claim("II.9 identity", sp.expand((y + z)**2 + (y - z)**2 - 2*(y**2 + z**2)) == 0)
P = sp.Point
A, C, D, B, E = P(0, 0), P(4, 0), P(5, 0), P(8, 0), P(4, 4)
F = sp.Line(E, B).intersection(sp.Line(D, P(5, 1)))[0]
G = P(4, F.y)
d2 = lambda p, q: (p.x - q.x)**2 + (p.y - q.y)**2
claim("II.9 F=(5,3), G=(4,3)", F == P(5, 3) and G == P(4, 3))
claim("II.9 EG = GF = CD = 1", d2(E, G) == 1 and d2(G, F) == 1 and d2(C, D) == 1)
claim("II.9 DF = DB = 3", d2(D, F) == 9 and d2(D, B) == 9)
claim("II.9 angle AEB right", (A - E).dot(B - E) == 0)
claim("II.9 AE^2 = 32 = 2 AC^2", d2(A, E) == 32)
claim("II.9 EF^2 = 2 = 2 CD^2", d2(E, F) == 2)
claim("II.9 AF^2 = 34 both ways", d2(A, F) == 34 == d2(A, D) + d2(D, F) == d2(A, E) + d2(E, F))
claim("II.9 small 25 + 9 = 2(16+1)", 25 + 9 == 2*(16 + 1))
claim("II.9 WT1 no doubling 17", 16 + 1 == 17)
claim("II.9 WT2 2*AC^2 = 32", 2*16 == 32)
E3 = P(4, 3)
F3 = sp.Line(E3, B).intersection(sp.Line(D, P(5, 1)))[0]
claim("II.9 WT3 E at height 3 not right", (A - E3).dot(B - E3) == -7)
claim("II.9 WT3 AE^2+EF^2 = 26.5625 vs AF^2 = 30.0625",
      d2(A, E3) + d2(E3, F3) == sp.Rational(425, 16) and d2(A, F3) == sp.Rational(481, 16))
for dd in [0, 1, 2, 3]:
    claim(f"II.9 moving CD={dd}", (4 + dd)**2 + (4 - dd)**2 == 2*(16 + dd*dd))

# ---------- II.10 : AC = CB = y, BD = z, AD = 2y+z, CD = y+z. AD^2+BD^2 = 2(AC^2+CD^2)
claim("II.10 identity", sp.expand((2*y + z)**2 + z**2 - 2*(y**2 + (y + z)**2)) == 0)
A, C, B, D, E = P(0, 0), P(2, 0), P(4, 0), P(5, 0), P(2, 2)
Fp = P(5, 2)
Gp = sp.Line(E, B).intersection(sp.Line(Fp, D))[0]
claim("II.10 G=(5,-1)", Gp == P(5, -1))
claim("II.10 DG = BD = 1", d2(D, Gp) == 1 == d2(B, D))
claim("II.10 EF = FG = CD = 3", d2(E, Fp) == 9 == d2(Fp, Gp) == d2(C, D))
claim("II.10 angle AEB right", (A - E).dot(B - E) == 0)
claim("II.10 AE^2 = 8, EG^2 = 18", d2(A, E) == 8 and d2(E, Gp) == 18)
claim("II.10 AG^2 = 26 both ways", d2(A, Gp) == 26 == d2(A, D) + d2(D, Gp) == d2(A, E) + d2(E, Gp))
claim("II.10 small 25+1 = 2(4+9)", 25 + 1 == 2*(4 + 9))
claim("II.10 WT1 no doubling 13", 4 + 9 == 13)
claim("II.10 WT2 drop BD^2: 25 vs 26", 25 != 26)
# WT3: FD extended upward and EB extended past E never meet above AD
claim("II.10 WT3 lines meet only below AD", Gp.y < 0)
for dd in [Fr(1, 2), 1, 2, 3]:
    claim(f"II.10 moving BD={dd}", (4 + dd)**2 + dd*dd == 2*(4 + (2 + dd)**2))

bad = [k for k, s in ok if not s]
print(f"{len(ok) - len(bad)}/{len(ok)} checks pass")
assert not bad
