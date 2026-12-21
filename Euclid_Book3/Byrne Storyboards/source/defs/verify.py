"""Exact checks for the Book III Definitions storyboard. Every number on a card comes from N."""
import sympy as sp
from sympy import sqrt, Rational as R, acos, pi, deg

checks = []
def ok(name, a, b):
    good = sp.simplify(sp.nsimplify(a) - sp.nsimplify(b)) == 0
    checks.append((name, bool(good))); assert good, (name, a, b)

def d2(p, q): return (p[0]-q[0])**2 + (p[1]-q[1])**2
def on_circle(p, c, r): return d2(p, c) - r**2
def dot(u, v): return u[0]*v[0] + u[1]*v[1]
def vec(p, q): return (q[0]-p[0], q[1]-p[1])
def cosang(v, a, b):                  # cosine of angle at v in triangle a v b
    u, w = vec(v, a), vec(v, b)
    return sp.simplify(dot(u, w) / sqrt(dot(u, u)*dot(w, w)))
def degf(c): return float(deg(acos(c)))
def line_dist(c, p, q):               # distance from c to line pq
    (x1, y1), (x2, y2) = p, q
    return sp.Abs((x2-x1)*(y1-c[1]) - (x1-c[0])*(y2-y1)) / sqrt(d2(p, q))

N = {}
O = (0, 0)
# ---------------- Def. 1: equal circles, diameters 4 and 4
ok("D1 equal diameters, equal radii: 4/2 = 2", R(4, 2), 2)
N['d1'] = dict(diam=4, r=2)

# ---------------- Def. 2: circle r 2, line y = -2 touches at T
T = (0, -2)
ok("D2 T on circle", on_circle(T, O, 2), 0)
ok("D2 tangent distance = radius", line_dist(O, (-3, -2), (3, -2)), 2)
# wrong turn 1: line through T with slope 1/2 meets the circle again at S
m = R(1, 2); S = (4*m/(1+m**2), -2 + m*4*m/(1+m**2))
ok("WT1 S = (8/5, -6/5)", S[0] - R(8, 5) + (S[1] + R(6, 5)), 0)
ok("WT1 S on circle", on_circle(S, O, 2), 0)
dt = line_dist(O, T, S)
ok("WT1 distance 4/sqrt5", dt, 4/sqrt(5)); assert dt < 2
N['d2'] = dict(S=(float(S[0]), float(S[1])), dist=float(dt))

# ---------------- Def. 3: yellow r 3 at O; red r 3/2 inside; blue r 1 outside
CR, CB = (0, R(3, 2)), (R(-12, 5), R(-16, 5))
ok("D3 red touches inside: OC = 3 - 3/2", sqrt(d2(O, CR)), 3 - R(3, 2))
ok("D3 blue touches outside: OC = 3 + 1", sqrt(d2(O, CB)), 3 + 1)
TP = (R(-9, 5), R(-12, 5))
ok("D3 touch point on yellow", on_circle(TP, O, 3), 0); ok("D3 touch point on blue", on_circle(TP, CB, 1), 0)
N['d3'] = dict(CR=(0, 1.5), CB=(-2.4, -3.2), TP=(-1.8, -2.4))

# ---------------- Defs. 4-5: circle r 5, chords at distance 3, 3 and 4
A1, B1 = (-4, -3), (4, -3)                              # chord 1, foot (0,-3)
A2, B2 = (0, 5), (R(-24, 5), R(-7, 5))                  # chord 2, foot (-12/5, 9/5)
A3, B3 = (R(7, 5), R(24, 5)), (5, 0)                    # chord 3, foot (16/5, 12/5)
for nm, p in [("A1", A1), ("B1", B1), ("A2", A2), ("B2", B2), ("A3", A3), ("B3", B3)]:
    ok(f"D4 {nm} on circle", on_circle(p, O, 5), 0)
ok("D4 chord 1 at distance 3", line_dist(O, A1, B1), 3)
ok("D4 chord 2 at distance 3", line_dist(O, A2, B2), 3)
ok("D4 chords equal 8 = 8", sqrt(d2(A1, B1)), sqrt(d2(A2, B2)))
ok("D4 chord 8", sqrt(d2(A1, B1)), 8)
F2 = (R(-12, 5), R(9, 5)); F3 = (R(16, 5), R(12, 5))
ok("D4 foot 2 on chord 2 and perpendicular", dot(vec(O, F2), vec(A2, B2)), 0)
ok("D5 chord 3 at distance 4", line_dist(O, A3, B3), 4)
ok("D5 foot 3 perpendicular", dot(vec(O, F3), vec(A3, B3)), 0)
ok("D5 chord 3 = 6", sqrt(d2(A3, B3)), 6)
# wrong turn 2: slanted line from O to (2,-3) on chord 1
P2 = (2, -3)
ok("WT2 slanted = sqrt13", sqrt(d2(O, P2)), sqrt(13)); assert sqrt(13) > 3
N['d4'] = dict(slant=float(sqrt(13)))

# ---------------- Defs. 6-9: circle r 5, base chord y = 3 from (-4,3) to (4,3)
E1, E2 = (-4, 3), (4, 3)
ok("D6 base 8", sqrt(d2(E1, E2)), 8)
ok("D6 red (minor) height 2", 5 - 3, 2); ok("D6 blue (major) height 8", 5 + 3, 8)
# Def. 8: angle in the (lower, major) segment, cos = 3/5
stops = [(-5, 0), (-3, -4), (0, -5), (3, -4), (5, 0)]
for p in stops:
    ok(f"D8 {p} on circle", on_circle(p, O, 5), 0)
    ok(f"MV angle at {p} has cos 3/5", cosang(p, E1, E2), R(3, 5))
ins = degf(R(3, 5))
# Def. 9: the arc it stands on, seen from the centre
cc = cosang(O, E1, E2)
ok("D9 central cos = -7/25", cc, R(-7, 25))
ok("D9 central = 2 x inscribed (III.20)", sp.cos(2*acos(R(3, 5))), cc)
N['seg'] = dict(ins=ins, cen=degf(R(-7, 25)), stops=stops)

# ---------------- Def. 10: sector 90 deg of circle r 2
ok("D10 quarter of the circle", R(90, 360), R(1, 4))

# ---------------- Def. 11: similar segments; wrong turn 3
G1, G2, Pq = (-2, R(3, 2)), (2, R(3, 2)), (0, R(-5, 2))       # circle r 5/2
for p in (G1, G2, Pq): ok(f"D11 {p} on small circle", on_circle(p, O, R(5, 2)), 0)
ok("D11 equal angles: cos 3/5 in both", cosang(Pq, G1, G2), R(3, 5))
H1, H2, Ph = (-4, 0), (4, 0), (0, -4)                          # circle r 4, base 8 = diameter
for p in (H1, H2, Ph): ok(f"WT3 {p} on r4 circle", on_circle(p, O, 4), 0)
ok("WT3 equal bases 8 = 8", sqrt(d2(H1, H2)), sqrt(d2(E1, E2)))
ok("WT3 angle in semicircle 90", cosang(Ph, H1, H2), 0)
N['wt3'] = dict(a=ins, b=90.0)


if __name__ == "__main__":
    print(f"{sum(g for _, g in checks)}/{len(checks)} checks pass")
    print(N)
