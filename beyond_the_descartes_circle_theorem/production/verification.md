# Maths verification: Beyond the Descartes Circle Theorem (arXiv math/0101066v1)

Every equation planned for the screen, (27 checks, all PASS) checked mechanically against the paper with `verify.py` (sympy, exact arithmetic).
The worked example is the paper's own Figure 3 configuration: outer circle radius 1 at the origin (bend −1), two circles radius 1/2 at ±1/2 (bend 2), one circle radius 1/3 at 2i/3 (bend 3).

| Step | Equation / claim | Reference in paper | Method | Result |
|---|---|---|---|---|
| S1 | Q2 = I - 1/2 11^T matches explicit matrix (2.5) | eq (2.5), p.6 | sympy, exact rationals | PASS |
| S2 | (-1,2,2,3) circles are mutually tangent (signed radii) | Fig 3, p.4–5 (configuration (−1,2,2,3), outer circle centred at origin) | sympy, exact rationals | PASS |
| S3 | Descartes (1.1): sum b^2=18, (sum b)^2/2=18 | Thm 1.1, eq (1.1), p.1 | sympy, exact rationals | PASS |
| S4 | Complex Descartes (2.2) for these centres | Thm 2.1, eq (2.2), p.4 | sympy, exact rationals | PASS |
| S5 | relation (2.3) | eq (2.3), p.4 | sympy, exact rationals | PASS |
| S6 | (2.2) still holds after translating all centres by w | p.4, 'replacing z_j by z_j+w' | sympy, exact rationals | PASS |
| S7 | Extended Descartes (2.9): M^T Q2 M = diag(0,2,2) | Thm 2.2, eq (2.9), p.6 | sympy, exact rationals | PASS |
| S8 | (2.1)/(2.4): replacing b=3 gives (3, -2*I/3) | eqs (2.1), (2.4), p.3, p.6 | sympy, exact rationals | PASS |
| S9 | replacing b=-1 gives b=15 at z=4*I/15, tangent to the other three | eq (2.1), Fig 3 label 15 | sympy, exact rationals | PASS |
| S10 | Augmented theorem (3.11) | Thm 3.3, eq (3.11), p.9 | sympy, exact rationals | PASS |
| S11 | (3.10) inverted configuration W P also satisfies (3.11) | eq (3.10), p.9 | sympy, exact rationals | PASS |
| S12 | Spherical generalized Descartes (4.5) via W=W+ G (5.1) | Thm 4.2 eq (4.5) + eq (5.1), p.11, p.15 | sympy, exact rationals | PASS |
| S13 | G^T diag(-2,2,..)G = (3.11) matrix (proof in sec 5) | Proof of Thm 3.3, p.15 | sympy, exact rationals | PASS |
| S14 | (4.9) W+ J W+^T = 2I - 11^T (diag 1, off-diag -1: Lemma 4.3) | eq (4.9), Lemma 4.3, p.12–13 | sympy, exact rationals | PASS |
| S15 | 2I-11^T = 2 Q2^{-1} | eq (4.9), p.13 | sympy, exact rationals | PASS |
| S16 | spherical cot(alpha) column = [0, 1, 1, 2] (paper: (0,1,1,2)) | §7 p.19, Fig 6 | sympy, exact rationals | PASS |
| S17 | spherical Soddy-Gossett (4.3) | Thm 4.1 eq (4.3), p.11 | sympy, exact rationals | PASS |
| S18 | Hyperbolic generalized Descartes (6.7) via (6.8) | Thm 6.2 eq (6.7), (6.8), p.18 | sympy, exact rationals | PASS |
| S19 | hyperbolic coth column = [-1, 1, 1, 1] (paper: (-1,1,1,1)) | §7 p.22, Fig 5 | sympy, exact rationals | PASS |
| S20 | hyperbolic Soddy-Gossett (6.5) | Thm 6.1 eq (6.5), p.17 | sympy, exact rationals | PASS |
| S21 | (7.1) W = W- [[-1,1],[1,1]] | eq (7.1), p.19 | sympy, exact rationals | PASS |
| S22 | recurrence reproduces paper's E,S,H openings | §7 p.19 sequences E, S, H | sympy, exact rationals | PASS |
| S23 | S + H = E | §7 p.19 'S + H = E' | sympy, exact rationals | PASS |
| S24 | Lemma 4.4 (random W) | Lemma 4.4, p.12 | sympy, exact rationals | PASS |
| S25 | Soddy-Gossett n=3 for four unit spheres: inner bend = [2 - sqrt(6), 2 + sqrt(6)] | Thm 1.2 eq (1.2) n=3, p.3 | sympy, exact rationals | PASS |
| S26 | cot = (b+b̄)/2 from (5.1): [0, 1, 1, 2, 8] | eqs (5.1), (7.1); §7 values | sympy, exact rationals | PASS |
| S27 | coth = (b-b̄)/2 from (7.1): [-1, 1, 1, 1, 7] | eqs (5.1), (7.1); §7 values | sympy, exact rationals | PASS |

Augmented matrix for the example (rows = (b̄, b, bx, by)): [[1,−1,0,0],[0,2,1,0],[0,2,−1,0],[1,3,0,2]].
Sequences from the recurrence x_{n+1} = 2x_n + 2x_{n−1} + 2x_{n−2} − x_{n−3}:
E = −1, 2, 2, 3, 15, 38, 110, 323 · S = 0, 1, 1, 2, 8, 21, 61, 178 · H = −1, 1, 1, 1, 7, 17, 49, 145.

## Apparent typos in the paper (not shown on screen unless you decide)
1. p.13: cap plane written Σ_{j=1}^n p_j y_j = cos α; consistency with (4.2) and x_j = p_j/(p_0 + cos α) needs the sum from j = 0.
2. p.17: Δ = 1 − Σ u_j² — the inverse map only works with Δ = 1 − Σ y_j².
3. p.11 and p.18: centre written (y_0, …, y_{n+1}) / (u_0, …, u_{n+1}); the vectors have n+1 entries, ending at index n.
