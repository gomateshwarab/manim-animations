# Sylvester's Four-Point Problem

A 6-minute Manim explainer of **Putnam 2006 A6**. Four random points in a disc form a convex quadrilateral with probability

$$P(\text{convex}) = 1-\frac{35}{12\pi^2} \approx 0.7045 .$$

The film first shows four tempting wrong turns. It then reaches the answer by three roads: Daniel Kane's split about the centre, David Savitt's seven regions, and Noam Elkies's farthest point. It names the link to **Putnam 1992 A6** (four points on a sphere, answer 1/8) at the step where Kane's solution uses its 2D form.

![Preview](sylvester-four-point-problem.gif)

| | |
|---|---|
| Film | `sylvester-four-point-problem.mp4`: 1920×1080, 60 fps, 5:49, no audio |
| Engine | Manim Community v0.22.1 (cairo) |
| Reference | K. Kedlaya and L. Ng, *Solutions to the 67th William Lowell Putnam Mathematical Competition* (2006) |
| Style reference | 3Blue1Brown, *The hardest problem on the hardest test* (Putnam 1992 A6) |
| Companion paper | [`paper/Sylvesters-Four-Point-Problem.pdf`](paper/Sylvesters-Four-Point-Problem.pdf), 8 pages, ASD-STE100 |

## The argument

1. **Reduce.** The quadrilateral fails to be convex only when one point lies inside the triangle of the other three. There are four exclusive cases, so P(convex) = 1 − (4/π)·E[PQR].
2. **Wrong turns.** Sampling r uniformly gives ≈ 0.631. Boundary intuition gives ≈ 1. An "average triangle" from the mean distance 128/(45π) gives ≈ 0.548. The signed area averages to 0, which gives 1. The real obstacle is the absolute value in the area.
3. **Kane.** Write [PQR] = ±[OPQ] ± [OQR] ± [ORP]. With all signs +, the mean is 3·4/(9π) = 4/(3π). The projections P′, Q′, R′ lie on one semicircle with probability 3/4; the complement, 1/4, is the 2D form of 1992 A6. On that event the correction is 29/(36π). So E[PQR] = 4/(3π) − ¾·29/(36π) = 35/(48π).
4. **Savitt.** The triangle's three lines cut the disc into regions a, b₁–b₃, c₁–c₃. Then A + 3B + 3C = π, and C = A, so 4A + 3B = π. One chord at distance h, with density 16/(3π)(1 − h²)^{3/2}, gives B + 2A = (35 + 24π²)/(72π). So A = 35/(48π).
5. **Elkies.** The farthest of the three points has distance c with density 6c⁵, and E([PQR] | c) = c²·ℰ. Polar coordinates about a boundary point give ℰ = 35/(36π). So E[PQR] = ¾·ℰ = 35/(48π).
6. **Answer.** 1 − (4/π)·35/(48π) = 1 − 35/(12π²) ≈ 0.7045, confirmed by a live 600-trial simulation.

## Scenes

| # | Class | Starts | Length |
|---|---|---|---|
| 1 | `S1_Problem` | 0:00 | 18.9 s |
| 2 | `S2_Reduce` | 0:18 | 22.0 s |
| 3 | `S2b_Pitfalls` | 0:40 | 67.6 s |
| 4 | `S3_Split` | 1:48 | 24.3 s |
| 5 | `S4_Semicircle` | 2:12 | 20.5 s |
| 6 | `S5_EOPQ` | 2:33 | 22.2 s |
| 7 | `S6_Correction` | 2:55 | 31.4 s |
| 8 | `S6b_KaneResult` | 3:26 | 12.4 s |
| 9 | `S9_Savitt` | 3:39 | 48.5 s |
| 10 | `S10_Elkies` | 4:27 | 45.8 s |
| 11 | `S7_Answer` | 5:13 | 26.5 s |
| 12 | `S8_Credits` | 5:40 | 8.5 s |

The class names keep their production numbers. The film order is the order in this table and in `production/render_all.sh`.

## Requirements

- Python 3.10+ and `pip install manim sympy numpy scipy`
- A LaTeX distribution with `amsmath`, `standalone` and `preview`, plus `dvisvgm`. On Debian or Ubuntu: `apt install texlive-latex-extra dvisvgm`.
- ffmpeg

## Render

```bash
python production/verify.py            # sympy and Monte Carlo checks of every on-screen step
production/render_all.sh h             # all twelve scenes at 1080p60, joined into one MP4 (l for a 480p preview)
```

Or render a single scene: `manim -qh sylvester_four_point_problem.py S9_Savitt`.

Companion paper: `cd paper && pdflatex sylvester.tex && pdflatex sylvester.tex`.

## Lean 4 companion

[`sylvester_four_point_problem.lean`](sylvester_four_point_problem.lean)
restates the film's mathematics in core Lean 4, with no Mathlib needed.

- **Exact numbers.** Every rational number on screen is checked with `decide`, using a small exact-fraction type. A value such as 35/(48π) is stored as its coefficient 35/48 of 1/π. This covers 4/(9π), 4/(3π), 1/(8π), 29/(36π), 3/4, 35/(48π) and 35/(12π²).
- **Polynomial integrals.** Values such as ∫₀¹ 2r² dr = 2/3 and ∫₀¹ 6c⁷ dc = 3/4 come from a function, not typed in by hand.
- **General identities** over integer coordinates, closed by `grind`:
  - swapping two vertices flips the signed area (wrong turn 4);
  - Kane's split [PQR] = [OPQ] + [OQR] + [ORP] about any point O;
  - the centroid fact behind the ⅔ in Kane's correction.
- **Savitt's linear steps.** C = A, then A = 35/(48π) with no π term left.
- **Putnam 1992 A6 by counting.** Of the 2² ends, 1 is good, giving 1/4. Of the 2³ ends, 1 is good, giving 1/8.
- **Floating-point evaluations** of 0.7045, 0.2321, 0.9054 and 0.548.

Core Lean has no real integrals. So five integrals (∫sin θ, ∫θ sin θ, ∫sin²θ, Elkies's double integral and ∫(1−h²)^{3/2}) are taken as named inputs and checked with SymPy in `production/verify.py`. The probability model is described in comments, not formalised.

The file **compiles with Lean 4.22.0** (the version pinned in the root `lean-toolchain`) with no errors and no `sorry`; its `#eval` lines print 0.704480, 0.232101, 0.905415 and 0.548034. The repository's `verify` workflow recompiles it on every change. To check it locally, run `lean sylvester_four_point_problem.lean` with Lean 4.22 or newer (`grind` needs it).

## Files

| File | Purpose |
|---|---|
| `sylvester-four-point-problem.mp4` | The film |
| `sylvester-four-point-problem.gif` | 12.5 s of highlights at 2× speed: the two point clouds, the semicircle, Savitt's seven regions, the simulation |
| `sylvester-four-point-problem-contact-sheet.png` | The last frame of each scene, taken from the 1080p renders |
| `sylvester-four-point-problem-approved-stills.png` | The stills approved before the full render (three per scene) |
| `sylvester_four_point_problem.py` | Manim source (12 scenes) |
| `sylvester_four_point_problem.lean` | Lean 4 companion (core Lean, no Mathlib; compiles with Lean 4.22.0): on-screen numbers, area identities, Savitt's solve, the 1992 count |
| `prompt.txt` | The brief that reproduces this film |
| `paper.json` | The reference solution set, the solutions used, the 1992 link, errata found in the source, and the companion paper |
| `paper/Sylvesters-Four-Point-Problem.pdf` | Companion paper in ASD-STE100: 2006 A6 with Kane's and Savitt's solutions stepwise, and 1992 A6 with its statement and solution |
| `paper/sylvester.tex` | LaTeX source of the paper (TikZ figures) |
| `sylvester-four-point-problem-production-request.md` | Brief, decisions, errata, spec and scene plan |
| `production/production.json` | Toolchain, gate results, decisions, scene timings, file hashes |
| `production/verify.py` | sympy and Monte Carlo checks of every on-screen step |
| `production/verification.md` | Table of each step: LaTeX, reference, check, result |
| `production/sources.md` | Sources used, all of them opened during production |
| `production/render_all.sh` | Renders and joins all twelve scenes |

The reference PDF from the requester is not included in this repository.

## Credits

Solution 1 is by **Daniel Kane** and Solution 2 by **David Savitt**, as written up by **Kiran Kedlaya and Lenny Ng** (2006). Solution 3 is by **Noam Elkies**, as presented in Sheree T. Sharpe's M.A. thesis (University of Georgia, 2007, §1.1.3). The Putnam 1992 A6 solution in the paper follows **3Blue1Brown**'s lesson *The hardest problem on the hardest test* (2017).
