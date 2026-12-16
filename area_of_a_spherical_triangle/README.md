# Area of a spherical triangle

A 4½-minute Manim explainer of **Girard's theorem**. A triangle on a sphere of radius r, with angles α, β, γ, has the area

$$T = r^2(\alpha+\beta+\gamma-\pi).$$

The film proves this with the **inclusion–exclusion principle**. Each great circle of a side cuts the sphere into two halves. Keep the half that contains the triangle. Two halves overlap in a lune, and all three overlap exactly in the triangle. It then checks the result on a triangle with three right angles (1/8 of the sphere) and with random points, and ends with the formula for a polygon with n sides.

![Preview](area-of-a-spherical-triangle.gif)

| | |
|---|---|
| Film | `area-of-a-spherical-triangle.mp4`: 1920×1080, 60 fps, 4:37, no audio |
| Engine | Manim Community v0.22.1 (cairo) |
| Reference | G. Van Brummelen, *Heavenly Mathematics* (Princeton University Press, 2013), Ch. 7, pp. 110–113; J. C. Polking, *Geometry of the Sphere* 3–4 (Rice University, 1999) |
| Companion paper | [`paper/Area-of-a-Spherical-Triangle.pdf`](paper/Area-of-a-Spherical-Triangle.pdf), 7 pages, ASD-STE100 |

## The argument

1. **Great circles.** A great circle is the sphere cut by a plane through its centre. Three great circles cut out a spherical triangle ABC. In the film, α + β + γ = 229.0° > 180°.
2. **Inclusion–exclusion.** |X ∪ Y ∪ Z| = |X| + |Y| + |Z| − |X∩Y| − |Y∩Z| − |Z∩X| + |X∩Y∩Z|, because each piece is counted 1, 2 − 1 or 3 − 3 + 1 = 1 time. With numbers: 10 + 11 + 12 − 4 − 5 − 3 + 2 = 23, the same as a direct count.
3. **Lune.** A lune of angle θ is the fraction θ/2π of the sphere, so its area is θ/2π · 4πr² = 2θr². With θ = π it is a hemisphere.
4. **Areas obey inclusion–exclusion.** Area adds over pieces that do not overlap, and the boundary curves have zero area.
5. **Three sets.** H_A is the half of the sphere on A's side of great circle BC, and H_B, H_C are defined in the same way. Each has area 2πr². H_B ∩ H_C is the lune at A, with area 2αr², and the same holds at B and C. H_A ∩ H_B ∩ H_C = T. Only the opposite triangle T′ (area T) is in none of the three, so the union is 4πr² − T.
6. **Algebra.** 4πr² − T = 3·2πr² − 2r²(α+β+γ) + T, so T = r²(α + β + γ − π). For the film's triangle T ≈ 0.854 r².
7. **Checks.** A triangle with three right angles has T = r²(3π/2 − π) = πr²/2, which is 1/8 of the sphere. With 10⁶ random points the estimate is 0.8516; the exact value is 0.8545.
8. **Extension.** Cut a polygon with n sides into n − 2 triangles: Area = r²(α₁ + … + αₙ − (n − 2)π). With n = 3 this gives Girard's theorem.

## Scenes

| # | Class | Starts | Length |
|---|---|---|---|
| 1 | `S1GreatCircle` | 0:00 | 16.3 s |
| 2 | `S2Triangle` | 0:16 | 19.0 s |
| 3 | `S3InclusionExclusion` | 0:35 | 26.6 s |
| 4 | `S4Numbers` | 1:01 | 24.5 s |
| 5 | `S5Lune` | 1:26 | 27.5 s |
| 6 | `S6AreasObeyIE` | 1:53 | 16.9 s |
| 7 | `S7ThreeSets` | 2:10 | 59.9 s |
| 8 | `S8Algebra` | 3:10 | 29.0 s |
| 9 | `S8bRightTriangle` | 3:39 | 23.3 s |
| 10 | `S9Check` | 4:03 | 18.8 s |
| 11 | `S11Polygon` | 4:21 | 7.2 s |
| 12 | `S10Credits` | 4:29 | 8.0 s |

The class names keep their production numbers. The film order is the order in this table and in `production/render_all.sh`.

## Requirements

- Python 3.10+ and `pip install manim sympy numpy`
- A LaTeX distribution with `amsmath`, `standalone` and `preview`, plus `dvisvgm`. On Debian or Ubuntu: `apt install texlive-latex-extra dvisvgm`.
- ffmpeg

## Render

```bash
python production/verify.py            # sympy and Monte Carlo checks of every on-screen step
production/render_all.sh h             # all twelve scenes at 1080p60, joined into one MP4 (l for a 480p preview)
JOBS=2 production/render_all.sh h      # the same, two scenes at a time
```

Or render a single scene: `manim -qh area_of_a_spherical_triangle.py S7ThreeSets`.

Companion paper: `cd paper && pdflatex area_of_a_spherical_triangle.tex && pdflatex area_of_a_spherical_triangle.tex`.

## Lean 4 companion

[`area_of_a_spherical_triangle.lean`](area_of_a_spherical_triangle.lean) restates the film's arithmetic in core Lean 4, with no Mathlib needed.

- **Numbers in the Venn diagram:** set sizes 10, 11, 12, 4, 5, 3, 2 and the two counts of 23, by `decide`.
- **Inclusion–exclusion for three sets**, written region by region, by `omega`.
- **The algebra of Step 4:** from 4P − T = 3·(2P) − 2S + T it follows that 2T = 2S − 2P and T = S − P, where P = πr² and S = r²(α+β+γ), by `omega`.
- **The right-angled triangle:** 1 + 1 + 1 − 2 = 1 unit of πr²/2, out of 8 units for the sphere.
- **Polygons:** Σ(sₖ − π) = Σsₖ − (n − 2)π for a list of n − 2 triangles, by `grind` (Lean ≥ 4.22).

Core Lean has no real integrals or surface areas. The lune area, the hemisphere area, the measure form of inclusion–exclusion and the geometry of the three hemispheres are named inputs. Each is checked in `production/verify.py` (sympy, and 4·10⁶ random points).

The file has **not yet been compiled**, because the Lean toolchain host was blocked in the production session. Check it with `lean area_of_a_spherical_triangle.lean` using Lean 4.22 or newer. The same arithmetic is checked in Python with `fractions.Fraction`.

## Files

| File | Purpose |
|---|---|
| `area-of-a-spherical-triangle.mp4` | The film |
| `area-of-a-spherical-triangle.gif` | 14 s of highlights at 2× speed: the triangle, the lune sweep, the three lunes, the right-angled triangle |
| `area-of-a-spherical-triangle-contact-sheet.png` | The last frame of each scene, taken from the 1080p renders |
| `area-of-a-spherical-triangle-approved-stills.png` | The stills approved before the full render |
| `area_of_a_spherical_triangle.py` | Manim source (12 scenes) |
| `area_of_a_spherical_triangle.lean` | Lean 4 companion (core Lean, no Mathlib, not yet compiled) |
| `prompt.txt` | The brief that reproduces this film |
| `paper.json` | References, what each was used for, provenance, errata and the companion paper |
| `paper/Area-of-a-Spherical-Triangle.pdf` | Companion paper in ASD-STE100: a rewrite of Van Brummelen pp. 110–113 with both proofs, the checks and polygons |
| `paper/area_of_a_spherical_triangle.tex`, `paper/figures/` | LaTeX source of the paper and its figures (frames from the film) |
| `area-of-a-spherical-triangle-production-request.md` | Brief, decisions, errata, spec and scene plan |
| `production/production.json` | Toolchain, gate results, decisions, scene timings, palette, file hashes |
| `production/verify.py` | sympy and Monte Carlo checks of every on-screen step |
| `production/verification.md` | Table of each step: LaTeX, reference, check, result |
| `production/sources.md` | Sources used, all of them opened during production |
| `production/render_all.sh` | Renders and joins all twelve scenes |

The book excerpt supplied by the requester (`Girards_Theorem.pdf`) is not included in this repository.

## Credits

The theorem is by **Albert Girard** (*Invention nouvelle en l'algèbre*, 1629). A complete proof came later from **Bonaventura Cavalieri**. The three-lune proof follows **Glen Van Brummelen**, *Heavenly Mathematics* (2013), Ch. 7, and **John C. Polking**, *Geometry of the Sphere* (1999). The inclusion–exclusion arrangement with three hemispheres is the film's own, and it is checked numerically in `production/verify.py`.
