# Gate 3 — Maths verification table (Putnam 2006 A6)

Reference: uploaded PDF (Kedlaya & Ng, *Solutions to the 67th Putnam*), A6 "First solution (by Daniel Kane)", pp. 3–4.
Disc radius 1, area π. Checks: `verify.py` (sympy exact + 2,000,000-sample Monte Carlo), `verify2.py` (Monte Carlo of the semicircle case).

| # | On-screen LaTeX | Reference | Check method | Result |
|---|---|---|---|---|
| 1 | `P(\text{convex}) = 1 - 4\,P(S \in \triangle PQR)` | PDF p.3, ¶2 | Logic (4 exclusive cases) + MC: P(convex)=0.70405 vs 0.70448 | ✅ |
| 2 | `P(S\in\triangle PQR)=\dfrac{\mathbb{E}[PQR]}{\pi}` | PDF p.3, ¶2 | Definition (S uniform, area π) | ✅ |
| 3 | `[PQR] = \pm[OPQ] \pm [OQR] \pm [ORP]` | PDF p.3, ¶3 | Sign case analysis; MC of step 9 | ✅ |
| 4 | `[OPQ]=\tfrac12 r_1 r_2\sin\theta` | PDF p.3 | Standard formula | ✅ |
| 5 | `\mathbb{E}[OPQ]=\tfrac12\left(\int_0^1 2r^2\,dr\right)^2\cdot\tfrac1\pi\int_0^\pi\sin\theta\,d\theta=\tfrac{4}{9\pi}` | PDF p.3 | sympy exact | ✅ 4/(9π) |
| 6 | `\mathbb{E}[OPQ+OQR+ORP]=\tfrac{4}{3\pi}` | PDF p.3 | sympy exact | ✅ |
| 7 | `P(P',Q',R' \text{ on a semicircle}) = \tfrac34` | PDF p.3–4 | MC: centre in P'Q'R' = 0.2506 ≈ 1/4 | ✅ |
| 8 | `\mathbb{E}'[OPR]=\tfrac12\left(\tfrac23\right)^2\int_0^\pi\tfrac{2\theta}{\pi^2}\sin\theta\,d\theta=\tfrac{4}{9\pi}` | PDF p.3 | sympy exact | ✅ |
| 9 | `\mathbb{E}'(\chi[OPR])=\mathbb{E}'\!\left(\tfrac{2[OPR]^2}{\theta}\right)=\tfrac{1}{8\pi}` | PDF p.3 | sympy exact | ✅ |
| 10 | `\mathbb{E}'(\Sigma-[PQR])=2\,\mathbb{E}'[OPR]-\tfrac23\,\mathbb{E}'(\chi[OPR])=\tfrac{29}{36\pi}` | PDF p.3 | sympy exact; MC 0.25665 vs 0.25642 | ✅ |
| 11 | `\mathbb{E}[PQR]=\tfrac{4}{3\pi}-\tfrac34\cdot\tfrac{29}{36\pi}=\tfrac{35}{48\pi}` | PDF p.4 | sympy exact; MC 0.23226 vs 0.23210 | ✅ |
| 12 | `P(\text{convex}) = 1-\tfrac{4}{\pi}\cdot\tfrac{35}{48\pi}=1-\tfrac{35}{12\pi^2}\approx 0.7045` | PDF p.4 | sympy exact; MC 0.70405 | ✅ |

Notation used in every scene: P, Q, R, S points; O centre; P′, Q′, R′ projections onto the circle; [XYZ] area; 𝔼′ expectation on the semicircle case (in order P′, Q′, R′); χ = 1 if Q inside △OPR; Σ = [OPQ]+[OQR]+[ORP].

Note: the PDF says "distribution of θ = θ₁+θ₂ is 2θ/π²", and that is used as is. No errors were found in the reference.

## Wrong-turns scene (S2b), checked by `verify3.py` (2,000,000-sample Monte Carlo)

| # | On-screen claim | Check | Result |
|---|---|---|---|
| 13 | Sampling with r ~ Uniform[0,1] gives P(convex) ≈ 0.631 | MC with the wrong sampler: 0.6313 | ✅ (shown as the wrong value) |
| 14 | Four points on a circle are always convex | Geometric fact: no point on a circle lies inside a triangle of other points on it | ✅ |
| 15 | `\mathbb{E}\,|PQ| = 128/(45\pi) \approx 0.905` | MC 0.90544 vs 0.90541 | ✅ |
| 16 | `\tfrac{\sqrt3}{4}(0.905)^2 \approx 0.355 \Rightarrow P \approx 0.548` | Arithmetic: 0.3550 → 0.5480 | ✅ (shown as the wrong value) |
| 17 | 𝔼[signed area] = 0; true 𝔼[PQR] ≈ 0.232 | MC −0.00009 and 0.23217 | ✅ |

## Solutions 2 and 3, checked by `verify4.py`

| # | On-screen claim | Reference | Check | Result |
|---|---|---|---|---|
| 18 | A + 3B + 3C = π; C = A; 4A + 3B = π | PDF p.4 (Savitt) | Logic; final A agrees numerically | ✅ |
| 19 | f(h) = 16/(3π)(1−h²)^{3/2} | PDF p.4 | Integrates to 1 (sympy); 10-bin MC histogram agrees to about 0.005 | ✅ |
| 20 | A(h) = π/2 − arcsin h − h√(1−h²) | PDF p.4 | Standard circular-segment area | ✅ |
| 21 | B + 2A = (2/π)∫A(h)(π−A(h))f(h)dh = (35+24π²)/(72π) | PDF p.4 | Quadrature 1.2019315 = exact; MC 1.2014 | ✅ |
| 22 | A = 35/(48π) from the two equations | PDF p.4 | Arithmetic: 0.2321010 | ✅ |
| 23 | P(c ≤ r) = r⁶ ⇒ density 6c⁵; E([PQR] given c) = c²·ℰ | Sharpe thesis §1.1.3 (Elkies) | Logic plus scaling | ✅ |
| 24 | ℰ = 32/(9π²)∬ sin³θ sin³θ′ abs(sin(θ−θ′)) = 35/(36π) | Sharpe §1.1.3 | sympy exact; MC 0.30939 vs 0.30947 | ✅ |
| 25 | ∫6c⁵·c²·ℰ dc = ¾·35/(36π) = 35/(48π) | Sharpe §1.1.3 | sympy exact | ✅ |

Notes on the PDF: in this text extraction, Savitt's intermediate steps read "dθ = dh/(r²−h²)" and "½(L₁²L₂²)dθ". These look like lost √ and + signs. The film shows only the resulting f(h), which I checked independently, so neither intermediate step appears on screen.
