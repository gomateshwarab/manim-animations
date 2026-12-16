# Verification table — Area of a spherical triangle

All checks live in `production/verify.py` (run: `python production/verify.py`; result: ALL PASS).

| # | Scene | On-screen LaTeX | Reference | Check method | Result |
|---|---|---|---|---|---|
| 1 | S3 | `\|X\cup Y\cup Z\| = \|X\|+\|Y\|+\|Z\| - \|X\cap Y\| - \|Y\cap Z\| - \|Z\cap X\| + \|X\cap Y\cap Z\|` | Wikipedia, *Inclusion–exclusion principle* | each of the 7 Venn pieces counted m − C(m,2) + C(m,3) = 1 times (sympy); Lean `ie_three` (omega) | PASS |
| 2 | S3 | `1 = 1`, `2-1 = 1`, `3-3+1 = 1` | same | Python; Lean `net_once` | PASS |
| 3 | S4 | `\|X\|=5+2+1+2=10`, `\|Y\|=11`, `\|Z\|=12`, `\|X\cap Y\|=4`, `\|Y\cap Z\|=5`, `\|Z\cap X\|=3`, `\|X\cap Y\cap Z\|=2` | own example | computed from the region table; Lean `card_*` (decide) | PASS |
| 4 | S4 | `10+11+12-4-5-3+2 = 23`, direct count `5+4+6+2+3+1+2 = 23` | own example | Python; Lean `ie_numbers`, `direct_count` | PASS |
| 5 | S5 | `\text{Area(lune)} = \frac{\theta}{2\pi}\cdot 4\pi r^2 = 2\theta r^2` | Polking, *Geometry of the Sphere 3* | sympy: ∫₀^θ∫₀^π r² sin t dt dψ = 2θr²; fraction form simplified | PASS |
| 6 | S5 | `\theta=2\pi \Rightarrow 4\pi r^2`; `\theta=\pi \Rightarrow 2\pi r^2` | same | sympy substitution | PASS |
| 7 | S6 | areas obey inclusion–exclusion | Wikipedia, *Inclusion–exclusion principle* (measure-theory form) | cited; applied numerically in row 9–11 | cited |
| 8 | S7 | `\|H_A\|=\|H_B\|=\|H_C\|=2\pi r^2` | follows from row 6 | Monte Carlo, 4·10⁶ uniform points: 6.284 vs 6.283 | PASS |
| 9 | S7 | `\|H_B\cap H_C\| = 2\alpha r^2`, `\|H_C\cap H_A\| = 2\beta r^2`, `\|H_A\cap H_B\| = 2\gamma r^2` | Polking 4 (lunes at the corners) | Monte Carlo: 3.032/3.034, 2.631/2.630, 2.327/2.327 | PASS |
| 10 | S7 | `\|H_A\cap H_B\cap H_C\| = T` | geometry | Monte Carlo 0.8550 vs 0.8545 | PASS |
| 11 | S7 | `\|H_A\cup H_B\cup H_C\| = 4\pi r^2 - T` | Polking 4 (antipodal triangle T′ has the same area) | complement of union equals −T exactly (boolean identity on all samples); 11.711 vs 11.712 | PASS |
| 12 | S8 | `4\pi r^2-T = 3\cdot 2\pi r^2 - (2\gamma r^2+2\alpha r^2+2\beta r^2) + T` | rows 1, 8–11 | substitution | PASS |
| 13 | S8 | `2T = 2r^2(\alpha+\beta+\gamma) - 2\pi r^2` | — | sympy: same solution as row 12; Lean `girard_step` | PASS |
| 14 | S8 | `T = r^2(\alpha+\beta+\gamma-\pi)` | Wikipedia, *Spherical trigonometry* (Girard's theorem); Polking 4 | sympy solve; Lean `girard_algebra` | PASS |
| 15 | S2, S8 | `\alpha=86.9^\circ`, `\beta=75.4^\circ`, `\gamma=66.7^\circ`, sum `228.96^\circ`, `T\approx 0.854\,r^2` | film's corners (65°N 20°E, 5°N 15°W, 0° 65°E) | numpy; area cross-checked with the solid-angle formula (Van Oosterom–Strackee): 0.8545 both | PASS |
| 16 | S9 | Monte Carlo table: 13 / 74 / 702 / 6875 / 67766 inside for n = 10², …, 10⁶ | — | same seed (2026) and stream in verify.py and the scene | PASS |

Notation: r is the radius; α, β, γ are the angles at A, B, C; H_A is the hemisphere bounded by great circle BC that contains A (likewise H_B, H_C); T is the triangle's area; T′ = A′B′C′ the antipodal triangle. Plane sets in S3–S6 are X, Y, Z so they are not confused with the corners.

Lean companion: `area_of_a_spherical_triangle.lean` — **not yet compiled** (toolchain download blocked); its arithmetic is mirrored in verify.py.
