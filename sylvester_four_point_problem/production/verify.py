"""Checks every on-screen claim of "Sylvester's Four-Point Problem".

Run from the film folder:  python production/verify.py
Exact claims are checked with sympy. Monte Carlo claims pass when the estimate
is within 5 standard errors of the exact value (fixed seeds, 2,000,000 samples).
Exits with status 1 if any check fails, so CI can use it.
"""
import sys
import numpy as np
import sympy as sp
from scipy import integrate

N = 2_000_000
results = []


def chk(step, ok, note=""):
    results.append((step, bool(ok), note))
    print(f"{step:5} {'PASS' if ok else 'FAIL'}  {note}")


def mc(step, samples, exact, note):
    """Monte Carlo check: mean within 5 standard errors of the exact value."""
    m = float(np.mean(samples))
    se = float(np.std(samples)) / np.sqrt(len(samples))
    chk(step, abs(m - exact) <= 5 * se + 1e-12, f"{note}: MC {m:.5f} vs exact {exact:.5f} (5 se = {5*se:.5f})")


pi = sp.pi
r, t, h, c, a, b = sp.symbols("r theta h c a b", positive=True)


# ---------- geometry helpers ----------
def disc(rng, n, wrong=False):
    rr = rng.random(n) if wrong else np.sqrt(rng.random(n))
    ang = rng.random(n) * 2 * np.pi
    return np.stack([rr * np.cos(ang), rr * np.sin(ang)])


def cr(p, q, s):
    return (q[0] - p[0]) * (s[1] - p[1]) - (q[1] - p[1]) * (s[0] - p[0])


def inside(s, p, q, u):
    d1, d2, d3 = cr(p, q, s), cr(q, u, s), cr(u, p, s)
    return ((d1 > 0) & (d2 > 0) & (d3 > 0)) | ((d1 < 0) & (d2 < 0) & (d3 < 0))


def not_convex(P, Q, R, S):
    return inside(S, P, Q, R) | inside(P, Q, R, S) | inside(Q, R, S, P) | inside(R, S, P, Q)


# ---------- Solution 1 (Kane), exact ----------
Er2 = sp.integrate(2 * r**2, (r, 0, 1))
Er3 = sp.integrate(2 * r**3, (r, 0, 1))
EOPQ = sp.Rational(1, 2) * Er2**2 * sp.integrate(sp.sin(t), (t, 0, pi)) / pi
chk("K5", sp.simplify(EOPQ - 4 / (9 * pi)) == 0, f"E[OPQ] = {EOPQ}")
Esum = 3 * EOPQ
chk("K6", sp.simplify(Esum - 4 / (3 * pi)) == 0, f"E[sum] = {Esum}")
EpOPR = sp.Rational(1, 2) * Er2**2 * sp.integrate(2 * t / pi**2 * sp.sin(t), (t, 0, pi))
chk("K8", sp.simplify(EpOPR - 4 / (9 * pi)) == 0, f"E'[OPR] = {EpOPR}")
EpChi = sp.Rational(1, 2) * Er3**2 * sp.integrate(2 * t / pi**2 * sp.sin(t) ** 2 / t, (t, 0, pi))
chk("K9", sp.simplify(EpChi - 1 / (8 * pi)) == 0, f"E'(chi[OPR]) = {EpChi}")
corr = 2 * EpOPR - sp.Rational(2, 3) * EpChi
chk("K10", sp.simplify(corr - sp.Rational(29, 36) / pi) == 0, f"correction = {corr}")
EPQR = sp.simplify(Esum - sp.Rational(3, 4) * corr)
chk("K11", sp.simplify(EPQR - sp.Rational(35, 48) / pi) == 0, f"E[PQR] = {EPQR}")
P = sp.simplify(1 - 4 * EPQR / pi)
chk("K12", sp.simplify(P - (1 - sp.Rational(35, 12) / pi**2)) == 0, f"P(convex) = {P} = {float(P):.5f}")

# ---------- Monte Carlo of the main claims ----------
rng = np.random.default_rng(1)
Pp, Qp, Rp, Sp = (disc(rng, N) for _ in range(4))
mc("MC1", ~not_convex(Pp, Qp, Rp, Sp), float(P), "P(convex)")
mc("MC2", np.abs(cr(Pp, Qp, Rp)) / 2, float(EPQR), "E[PQR]")
U = [np.stack([np.cos(np.arctan2(p[1], p[0])), np.sin(np.arctan2(p[1], p[0]))]) for p in (Pp, Qp, Rp)]
mc("MC3", inside(np.zeros_like(Pp), *U), 0.25, "P(O inside P'Q'R') (2D Putnam 1992 A6)")

# semicircle case, conditioned directly
rng = np.random.default_rng(2)
u, v = rng.random(N), rng.random(N)
flip = u + v > 1
u[flip], v[flip] = 1 - u[flip], 1 - v[flip]
t1, t2 = u * np.pi, v * np.pi
rr = np.sqrt(rng.random((3, N)))
P2 = np.stack([rr[0], 0 * rr[0]])
Q2 = np.stack([rr[1] * np.cos(t1), rr[1] * np.sin(t1)])
R2 = np.stack([rr[2] * np.cos(t1 + t2), rr[2] * np.sin(t1 + t2)])
O2 = np.zeros_like(P2)
A_ = lambda x, y, z: np.abs(cr(x, y, z)) / 2
mc("MC4", A_(O2, P2, Q2) + A_(O2, Q2, R2) + A_(O2, R2, P2) - A_(P2, Q2, R2), float(corr), "E'(sum - [PQR])")

# ---------- Wrong turns (values shown as wrong) ----------
rng = np.random.default_rng(5)
W = [disc(rng, N, wrong=True) for _ in range(4)]
pw = float(np.mean(~not_convex(*W)))
chk("W1", abs(pw - 0.631) < 0.002, f"uniform-r sampler gives P(convex) = {pw:.4f} (film: about 0.631)")
rng = np.random.default_rng(6)
X, Y, Z = (disc(rng, N) for _ in range(3))
mc("W4", cr(X, Y, Z) / 2, 0.0, "E[signed area] = 0")
mc("W3a", np.linalg.norm(X - Y, axis=0), 128 / (45 * np.pi), "mean distance 128/(45 pi)")
s = 128 / (45 * np.pi)
pe = 1 - 4 * (np.sqrt(3) / 4 * s**2) / np.pi
chk("W3b", abs(pe - 0.548) < 0.0005, f"average-triangle estimate = {pe:.4f} (film: about 0.548)")

# ---------- Solution 2 (Savitt) ----------
f = sp.Rational(16, 3) / pi * (1 - h**2) ** sp.Rational(3, 2)
chk("S19a", sp.simplify(sp.integrate(f, (h, 0, 1)) - 1) == 0, "chord density integrates to 1")
fd = sp.integrate(2 * (1 + r**2 - 2 * h**2) / sp.sqrt(r**2 - h**2) * 2 * r, (r, h, 1)) / pi
chk("S19b", sp.simplify(fd - f) == 0, "corrected derivation gives f(h) = 16/(3 pi)(1-h^2)^(3/2)")
tt = sp.symbols("tt", positive=True)
Acap = 2 * sp.integrate(sp.sqrt(1 - tt**2), (tt, h, 1))
chk("S20", sp.simplify(Acap - (pi / 2 - sp.asin(h) - h * sp.sqrt(1 - h**2))) == 0, "cap area A(h)")
Ah = lambda x: np.arccos(x) - x * np.sqrt(1 - x * x)
fn = lambda x: 16 / (3 * np.pi) * (1 - x * x) ** 1.5
K = integrate.quad(lambda x: 2 / np.pi * Ah(x) * (np.pi - Ah(x)) * fn(x), 0, 1, epsabs=1e-13)[0]
Kx = (35 + 24 * np.pi**2) / (72 * np.pi)
chk("S21", abs(K - Kx) < 1e-9, f"B + 2A = {K:.10f} vs (35+24pi^2)/(72pi) = {Kx:.10f}")
Asol = sp.simplify((3 * ((35 + 24 * pi**2) / (72 * pi)) - pi) / 2)
chk("S22", sp.simplify(Asol - sp.Rational(35, 48) / pi) == 0, f"A from 4A+3B=pi and B+2A=K: {Asol}")

# ---------- Solution 3 (Elkies) ----------
chk("E23", sp.integrate(6 * c**5, (c, 0, 1)) == 1 and sp.integrate(6 * c**7, (c, 0, 1)) == sp.Rational(3, 4), "density 6c^5; E[c^2] = 3/4")
inner = sp.integrate(sp.sin(a) ** 3 * sp.sin(b) ** 3 * sp.sin(a - b), (b, 0, a))
I2 = 2 * sp.integrate(sp.expand(sp.simplify(inner)), (a, 0, pi))
chk("E24a", sp.simplify(I2 - 35 * pi / 128) == 0, f"double integral = {sp.simplify(I2)} (Lean input trig_elkies)")
Ecal = sp.simplify(sp.Rational(32, 9) / pi**2 * I2)
chk("E24b", sp.simplify(Ecal - sp.Rational(35, 36) / pi) == 0, f"boundary constant = {Ecal}")
chk("E25", sp.simplify(sp.Rational(3, 4) * Ecal - sp.Rational(35, 48) / pi) == 0, "E[c^2] * constant = 35/(48 pi)")
rng = np.random.default_rng(9)
Aa, Bb = disc(rng, N), disc(rng, N)
mc("E24c", np.abs((Aa[0] - 1) * Bb[1] - (Bb[0] - 1) * Aa[1]) / 2, float(Ecal), "mean area with one vertex at (1,0)")

# ---------- Lean inputs (named integrals in sylvester_four_point_problem.lean) ----------
chk("L1", sp.integrate(sp.sin(t), (t, 0, pi)) == 2, "trig_sin = 2")
chk("L2", sp.simplify(sp.integrate(t * sp.sin(t), (t, 0, pi)) - pi) == 0, "trig_tsin = pi")
chk("L3", sp.simplify(sp.integrate(sp.sin(t) ** 2, (t, 0, pi)) - pi / 2) == 0, "trig_sin2 = pi/2")
chk("L4", sp.simplify(sp.integrate((1 - h**2) ** sp.Rational(3, 2), (h, 0, 1)) - 3 * pi / 16) == 0, "trig_cap = 3 pi/16")

failed = [s for s, ok, _ in results if not ok]
print(f"\n{len(results) - len(failed)}/{len(results)} pass" + (f"; FAILED: {failed}" if failed else ""))
sys.exit(1 if failed else 0)
