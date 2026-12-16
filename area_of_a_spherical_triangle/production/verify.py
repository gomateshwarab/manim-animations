"""Gate 3 checks for "Area of a spherical triangle".

Run:  python production/verify.py
Every number and identity shown on screen is checked here.
"""
import numpy as np
import sympy as sp
from fractions import Fraction

ok = True


def check(name, cond):
    global ok
    print(f"[{'PASS' if cond else 'FAIL'}] {name}")
    ok &= bool(cond)


# ---------------------------------------------------------------------------
# Scene 3/4: inclusion-exclusion with counts (7 Venn regions)
# regions keyed by which sets contain them
regions = {"A": 5, "B": 4, "C": 6, "AB": 2, "BC": 3, "CA": 1, "ABC": 2}
size = lambda *s: sum(v for k, v in regions.items() if all(x in k for x in s))
nA, nB, nC = size("A"), size("B"), size("C")
nAB, nBC, nCA, nABC = size("A", "B"), size("B", "C"), size("C", "A"), size("A", "B", "C")
union_direct = sum(regions.values())
union_ie = nA + nB + nC - nAB - nBC - nCA + nABC
print(f"|A|={nA} |B|={nB} |C|={nC} |AB|={nAB} |BC|={nBC} |CA|={nCA} |ABC|={nABC}")
check("on-screen set sizes 10, 11, 12, 4, 5, 3, 2",
      (nA, nB, nC, nAB, nBC, nCA, nABC) == (10, 11, 12, 4, 5, 3, 2))
check("10+11+12-4-5-3+2 = 23 = direct count", union_ie == union_direct == 23)
# every region is counted exactly once (net) by the formula
for k in regions:
    m = len(k)
    net = m - sp.binomial(m, 2) + sp.binomial(m, 3)
    check(f"region {k}: counted {m} - C({m},2) + C({m},3) = 1", net == 1)

# ---------------------------------------------------------------------------
# Scene 5: lune area = 2 theta r^2 (direct integral) and the fraction argument
r, th, t, psi = sp.symbols("r theta t psi", positive=True)
lune = sp.integrate(sp.integrate(r**2 * sp.sin(t), (t, 0, sp.pi)), (psi, 0, th))
check("integral of lune = 2 theta r^2", sp.simplify(lune - 2 * th * r**2) == 0)
check("theta/(2pi) * 4 pi r^2 = 2 theta r^2",
      sp.simplify(th / (2 * sp.pi) * 4 * sp.pi * r**2 - 2 * th * r**2) == 0)
check("lune with theta = pi is a hemisphere 2 pi r^2",
      sp.simplify((2 * th * r**2).subs(th, sp.pi) - 2 * sp.pi * r**2) == 0)
check("lune with theta = 2 pi is the sphere 4 pi r^2",
      sp.simplify((2 * th * r**2).subs(th, 2 * sp.pi) - 4 * sp.pi * r**2) == 0)

# ---------------------------------------------------------------------------
# Scene 8: the algebra
T, a, b, g = sp.symbols("T alpha beta gamma", positive=True)
eq1 = sp.Eq(4 * sp.pi * r**2 - T,
            3 * (2 * sp.pi * r**2) - (2 * a * r**2 + 2 * b * r**2 + 2 * g * r**2) + T)
eq2 = sp.Eq(2 * T, 2 * r**2 * (a + b + g) - 2 * sp.pi * r**2)
sol = sp.solve(eq1, T)[0]
check("step 1 -> step 2 (same solution set)", sp.simplify(sp.solve(eq2, T)[0] - sol) == 0)
check("T = r^2 (alpha+beta+gamma-pi)", sp.simplify(sol - r**2 * (a + b + g - sp.pi)) == 0)


# ---------------------------------------------------------------------------
# The film's triangle (same corners as the earlier still), unit sphere
def point(lat, lon):
    lat, lon = np.radians(lat), np.radians(lon)
    return np.array([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)])


A, B, C = point(65, 20), point(5, -15), point(0, 65)


def tangent(P, Q):
    v = Q - (P @ Q) * P
    return v / np.linalg.norm(v)


ang = lambda P, Q, R: np.arccos(np.clip(tangent(P, Q) @ tangent(P, R), -1, 1))
al, be, ga = ang(A, B, C), ang(B, C, A), ang(C, A, B)
E = al + be + ga - np.pi
print(f"alpha={np.degrees(al):.2f}  beta={np.degrees(be):.2f}  gamma={np.degrees(ga):.2f}"
      f"  sum={np.degrees(al+be+ga):.2f}  E={E:.4f}")
check("on-screen angles 86.9, 75.4, 66.7; sum 229.0",
      [round(np.degrees(x), 1) for x in (al, be, ga)] == [86.9, 75.4, 66.7]
      and round(np.degrees(al + be + ga), 1) == 229.0)
# independent area formula (Van Oosterom-Strackee solid angle)
E2 = 2 * np.arctan2(abs(A @ np.cross(B, C)), 1 + A @ B + B @ C + C @ A)
check(f"Girard E = {E:.4f} equals solid-angle formula {E2:.4f}", abs(E - E2) < 1e-12)
check("on-screen area 0.854", round(E, 3) == 0.854 or f"{E:.3f}" == "0.854")

# hemispheres: H_A is the side of great circle BC that contains A, etc.
nA_ = np.cross(B, C); nA_ *= np.sign(nA_ @ A)
nB_ = np.cross(C, A); nB_ *= np.sign(nB_ @ B)
nC_ = np.cross(A, B); nC_ *= np.sign(nC_ @ C)

rng = np.random.default_rng(2026)
N = 4_000_000
X = rng.normal(size=(N, 3)); X /= np.linalg.norm(X, axis=1)[:, None]
hA, hB, hC = X @ nA_ > 0, X @ nB_ > 0, X @ nC_ > 0
S = 4 * np.pi
f = lambda m: m.mean() * S
tol = 0.01
check(f"|H_A| ~ 2pi  ({f(hA):.3f})", abs(f(hA) - 2 * np.pi) < tol)
check(f"|H_B and H_C| ~ lune 2 alpha ({f(hB & hC):.3f} vs {2*al:.3f})", abs(f(hB & hC) - 2 * al) < tol)
check(f"|H_C and H_A| ~ lune 2 beta ({f(hC & hA):.3f} vs {2*be:.3f})", abs(f(hC & hA) - 2 * be) < tol)
check(f"|H_A and H_B| ~ lune 2 gamma ({f(hA & hB):.3f} vs {2*ga:.3f})", abs(f(hA & hB) - 2 * ga) < tol)
check(f"|triple| ~ T ({f(hA & hB & hC):.4f} vs {E:.4f})", abs(f(hA & hB & hC) - E) < tol)
check(f"|union| ~ 4pi - T ({f(hA | hB | hC):.3f} vs {S - E:.3f})", abs(f(hA | hB | hC) - (S - E)) < tol)
notU = ~(hA | hB | hC)
check("complement of union is the antipodal triangle -T",
      np.array_equal(notU, (-X @ nA_ > 0) & (-X @ nB_ > 0) & (-X @ nC_ > 0)))

# Scene 9 Monte Carlo counter values (fixed seed, nested prefixes)
print("Monte Carlo counter (n, hits, estimate 4pi*hits/n):")
inside = hA & hB & hC
for n in (100, 1_000, 10_000, 100_000, 1_000_000):
    h = int(inside[:n].sum())
    print(f"  {n:>9}  {h:>7}  {S*h/n:.4f}")

# Lean mirror: exact rational arithmetic of the counts
check("Fraction mirror of 10+11+12-4-5-3+2", Fraction(10 + 11 + 12 - 4 - 5 - 3 + 2) == 23)

# ---------------------------------------------------------------------------
# Scene 8b: the octant triangle ("the most right triangle in the world")
P1, P2, P3 = np.eye(3)
oa, ob, og = ang(P1, P2, P3), ang(P2, P3, P1), ang(P3, P1, P2)
check("octant angles are all 90 degrees", np.allclose(np.degrees([oa, ob, og]), 90))
Eo = sp.Rational(3) * sp.pi / 2 - sp.pi
check("T = r^2 (3 pi/2 - pi) = pi r^2 / 2", sp.simplify(Eo - sp.pi / 2) == 0)
check("T / (4 pi r^2) = 1/8 = 0.125", sp.simplify(Eo / (4 * sp.pi)) == sp.Rational(1, 8))
oct_mc = ((X @ P1 > 0) & (X @ P2 > 0) & (X @ P3 > 0)).mean()
check(f"Monte Carlo octant fraction {oct_mc:.4f} ~ 0.125", abs(oct_mc - 0.125) < 0.001)
check("Fraction mirror: (3*(1/2) - 1)/4 = 1/8", (3 * Fraction(1, 2) - 1) / 4 == Fraction(1, 8))

# ---------------------------------------------------------------------------
# Scene 11: spherical polygon, Area = r^2 (sum alpha - (n-2) pi)
def solid(Pa, Pb, Pc):
    return 2 * np.arctan2(abs(Pa @ np.cross(Pb, Pc)), 1 + Pa @ Pb + Pb @ Pc + Pc @ Pa)

for n in (4, 5, 7):
    lons = np.sort(rng.uniform(0, 360, n))
    V = [point(40 + rng.uniform(-8, 8), lo) for lo in lons]     # convex polygon around the pole cap
    angs = [ang(V[i], V[(i + 1) % n], V[i - 1]) for i in range(n)]
    fan = sum(solid(V[0], V[k], V[k + 1]) for k in range(1, n - 1))
    poly = sum(angs) - (n - 2) * np.pi
    check(f"n={n}: fan of {n-2} triangles {fan:.6f} = sum(alpha)-(n-2)pi {poly:.6f}", abs(fan - poly) < 1e-9)
    check(f"n={n}: the '+(n-2)pi' form is wrong ({sum(angs)+(n-2)*np.pi:.3f} != {fan:.3f})",
          abs(sum(angs) + (n - 2) * np.pi - fan) > 1)
nn, k = sp.symbols("n k", integer=True, positive=True)
S_ = sp.Symbol("S")   # sum of all triangle angles = sum of alphas
check("sum_{k=1}^{n-2} (s_k - pi) = S - (n-2) pi",
      sp.simplify(S_ - sp.summation(sp.pi, (k, 1, nn - 2)) - (S_ - (nn - 2) * sp.pi)) == 0)
check("n = 3 gives Girard", sp.simplify((S_ - (nn - 2) * sp.pi).subs(nn, 3) - (S_ - sp.pi)) == 0)

print("\nALL PASS" if ok else "\nSOME CHECKS FAILED")
raise SystemExit(0 if ok else 1)
