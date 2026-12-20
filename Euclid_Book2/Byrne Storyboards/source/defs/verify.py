"""Exact checks for the Book II Definitions storyboard. Every number on a card comes from N."""
import sympy as sp
from sympy import sqrt, Rational as R

checks = []
def ok(name, a, b):
    good = sp.simplify(sp.nsimplify(a) - sp.nsimplify(b)) == 0
    checks.append((name, bool(good))); assert good, (name, a, b)

def area(pts):                       # shoelace, exact
    n = len(pts)
    return abs(sum(pts[i][0]*pts[(i+1)%n][1] - pts[(i+1)%n][0]*pts[i][1] for i in range(n))) / 2
def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])

N = {}
# ---------------- Def. 1: rectangle, black 3 (base), red 2 (left side)
REC = [(0,0),(3,0),(3,2),(0,2)]
ok("D1 black.red = 6", area(REC), 6)
ok("D1 right angle at corner", (REC[1][0]-REC[0][0])*(REC[3][0]-REC[0][0]) + (REC[1][1]-REC[0][1])*(REC[3][1]-REC[0][1]), 0)
# wrong turn 1: same sides, red leaned to 60 deg
LEAN = [(0,0),(3,0),(4,sqrt(3)),(1,sqrt(3))]
ok("WT1 red still 2", (LEAN[3][0]**2 + LEAN[3][1]**2), 4)
ok("WT1 area 3*sqrt3", area(LEAN), 3*sqrt(3))
assert area(LEAN) != 6
# square case
SQ = [(0,0),(3,0),(3,3),(0,3)]
ok("D1 square 3.3 = 9", area(SQ), 9)
N['d1'] = dict(rect=6, lean=float(3*sqrt(3)), sq=9)

# ---------------- Def. 2: parallelogram base 5, height 5, lean 3/10 per unit height
s = R(3,10)
def pt(u, v): return (u + s*v, v)    # u along base, v up
W = [pt(0,0), pt(5,0), pt(5,5), pt(0,5)]
ok("D2 whole = 25", area(W), 25)
diag = (W[0], W[2])
def pieces(a, b):                    # cut base at a, height at b
    return dict(bl=[pt(0,0),pt(a,0),pt(a,b),pt(0,b)], br=[pt(a,0),pt(5,0),pt(5,b),pt(a,b)],
                tl=[pt(0,b),pt(a,b),pt(a,5),pt(0,5)], tr=[pt(a,b),pt(5,b),pt(5,5),pt(a,5)])
P3 = pieces(3, 3)
ok("D2 point on diagonal", cross(diag[0], diag[1], pt(3,3)), 0)
A = {k: area(v) for k, v in P3.items()}
ok("D2 blue 9", A['bl'], 9); ok("D2 red 4", A['tr'], 4)
ok("D2 complements equal (I.43)", A['tl'], A['br']); ok("D2 complement 6", A['br'], 6)
ok("D2 pieces fill whole", sum(A.values()), 25)
# blue and red are about the diagonal: their own diagonals lie on it
ok("D2 blue about diagonal", cross(diag[0], diag[1], P3['bl'][2]), 0)
ok("D2 red about diagonal", cross(diag[0], diag[1], P3['tr'][2]), 0)
ok("D2 blue gnomon 21 = 25 - 4", A['bl'] + A['tl'] + A['br'], 25 - A['tr'])
ok("D2 red gnomon 16 = 25 - 9", A['tr'] + A['tl'] + A['br'], 25 - A['bl'])
N['d2'] = {k: int(v) for k, v in A.items()}
# moving check: point slides along the diagonal, k = 1..4
mv = []
for k in range(1, 5):
    Pk = pieces(k, k); a = {q: area(v) for q, v in Pk.items()}
    ok(f"MV k={k} complements equal", a['tl'], a['br'])
    ok(f"MV k={k} blue gnomon", a['bl'] + a['tl'] + a['br'], 25 - a['tr'])
    mv.append((k, int(a['bl']), int(a['tr']), int(a['tl']), int(a['br']), int(25 - a['tr'])))
N['mv'] = mv
# wrong turn 2: point off the diagonal (base cut 3, height cut 2)
Q = pieces(3, 2); B_ = {k: area(v) for k, v in Q.items()}
assert cross(diag[0], diag[1], pt(3,2)) != 0
assert cross(diag[0], diag[1], Q['bl'][2]) != 0 and cross(diag[0], diag[1], Q['tr'][0]) != 0
ok("WT2 top-left 9", B_['tl'], 9); ok("WT2 bottom-right 4", B_['br'], 4)
ok("WT2 corners 6 and 6", B_['bl'] + B_['tr'], 12)
N['wt2'] = {k: int(v) for k, v in B_.items()}
# wrong turn 3: blue + red + one yellow
ok("WT3 three pieces = 19", A['bl'] + A['tr'] + A['tl'], 19)
N['wt3'] = 19
N['geom'] = dict(W=[(float(x), float(y)) for x, y in W],
                 P3={k: [(float(x), float(y)) for x, y in v] for k, v in P3.items()},
                 Q={k: [(float(x), float(y)) for x, y in v] for k, v in Q.items()},
                 LEAN=[(float(x), float(y)) for x, y in LEAN])

if __name__ == "__main__":
    print(f"{sum(g for _, g in checks)}/{len(checks)} checks pass"); print(N['mv'], N['wt2'])
