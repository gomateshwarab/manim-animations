"""Exact checks for the Book V opening storyboard (4 definitions, 3 axioms). Every number on a card comes from N."""
import sympy as sp
from sympy import Rational as R, sqrt
checks = []
def ok(name, cond):
    checks.append((name, bool(cond))); assert cond, name
def measures(a, b): return (sp.nsimplify(b) / a).is_integer is True       # a laid end to end fills b exactly
def passes(a, b):                                                         # fewest copies of a that exceed b
    n = int(sp.floor(sp.nsimplify(b) / a)) + 1
    ok(f"{n} x {a} > {b}", n*a > b); ok(f"{n-1} x {a} <= {b}", (n-1)*a <= b); return n
N = {}
# Defs 1-2: red 2, blue 6
ok("D1 2 measures 6", measures(2, 6)); ok("D1 less", 2 < 6); ok("D1 3 x 2 = 6", 3*2 == 6)
for n in (2, 3, 4): ok(f"D2 {n} x 2 measured by 2", measures(2, n*2))
ok("D1 other kinds: 30 measures 90", measures(30, 90)); ok("D1 other kinds: square 1 measures rectangle 3", measures(1, 3))
# WT1: red 4, blue 6
ok("WT1 4 < 6", 4 < 6); ok("WT1 4 does not measure 6", not measures(4, 6)); ok("WT1 one copy short by 2", 6 - 4 == 2)
ok("WT1 two copies over by 2", 2*4 - 6 == 2); ok("WT1 4 is two thirds of 6", R(4, 6) == R(2, 3))
# Def 3 / WT2: line 3, square of side 2
ok("WT2 square area", 2*2 == 4)
for n in range(1, 5): ok(f"WT2 {n} copies of a line of length 3 have area 0", n*3*0 == 0)
# Def 4: red 2, blue 7
N['d4'] = passes(2, 7); ok("D4 = 4", N['d4'] == 4); ok("D4 2 does not measure 7", not measures(2, 7))
# side 2 and diagonal 2 sqrt 2
dg = 2*sqrt(2); ok("diag is by I.47", dg**2 == 2**2 + 2**2)
ok("side never measures the diagonal", not (dg/2).is_rational); ok("2 sides pass the diagonal", passes(2, dg) == 2)
N['diag'] = float(dg)
# moving check: red shrinks, blue 7
N['mv'] = [(a, passes(a, 7)) for a in (R(2), R(1), R(1, 2), R(1, 4), R(1, 10))]
ok("moving check copies", [n for _, n in N['mv']] == [4, 8, 15, 29, 71])
# Ax I
for n in (2, 3, 4): ok(f"AxI {n}A = {n}B, A = B = 2", n*2 == n*2)
for n in (2, 3, 4): ok(f"AxI A/{n} = B/{n}, A = B = 6", n*R(6, n) == 6)
N['sub'] = [R(6, n) for n in (2, 3, 4)]; ok("AxI parts 3, 2, 3/2", N['sub'] == [3, 2, R(3, 2)])
# Ax II: A 3, B 2
for n in (1, 2, 3, 4): ok(f"AxII {n}x3 > {n}x2, gap {n}", n*3 - n*2 == n)
# WT3
ok("WT3 2A = 6 < 8 = 4B", 2*3 == 6 and 4*2 == 8 and 6 < 8); ok("WT3 same multiples 2A > 2B", 6 > 4)
# Ax III, forwards, and the reason: if A <= B then mA <= mB
ok("AxIII 9 > 6 and 3 > 2", 9 > 6 and 3 > 2)
a, b, m = sp.symbols('a b m', positive=True)
ok("AxIII general: mA - mB = m(A - B)", sp.simplify(m*a - m*b - m*(a-b)) == 0)
if __name__ == "__main__": print(f"{sum(g for _, g in checks)}/{len(checks)} checks pass"); print(N)
