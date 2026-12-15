# Manim animations

[![verify](https://github.com/gomateshwarab/manim-animations/actions/workflows/verify.yml/badge.svg)](https://github.com/gomateshwarab/manim-animations/actions/workflows/verify.yml)

Ten math films made with [Manim Community Edition](https://www.manim.community/).

| Folder | Film | What it shows |
| --- | --- | --- |
| `circle_area/` | Area of a Circle | A disk's rings unwrap into a triangle with base 2πr and height r, so A = ½ · 2πr · r = πr². Written from scratch. |
| `the_third_side/` | The Third Side | The diagonal of a 3 × 4 × 6 box: floor diagonal √25 = 5, then L = √61 ≈ 7.81. From `examples/sol/the_third_side.py` in [HarleyCoops/Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) (MIT; see `the_third_side/LICENSE-Math-To-Manim`), with the font changed from Segoe UI to Inter. |
| `holonomy/` | Holonomy | An arrow carried around one octant of a sphere, never turned, comes home turned by 90° = ∬ K dA = π/2 (Gauss–Bonnet); on flat paper it comes home unchanged. Written from scratch in the style of The Third Side, after the Holonomy showcase in Math-To-Manim. |
| `influence_sensitivity_tradeoff/` | Influence-Sensitivity Tradeoff | Sensitivity and total influence on the Boolean cube, then a polynomial-graph DNF and two-gadget construction with Inf ≥ c·Q² and s ≤ Q³, giving the exponent 2/3 (vs. ≈ 0.6115, O'Donnell–Servedio 2007). Scene source supplied as is and rendered unchanged. |
| `every_orbit_great_circle/` | Every Orbit Is a Great Circle | A planet's velocity runs on a circle (Hamilton, 1846); lifted onto a sphere, every orbit of one energy is a great circle with e = sin α, and changing the orbit's shape at fixed energy is a rotation of the sphere (Moser, 1970). A recreation of the Math-To-Manim showcase film from `examples/mythos/every_orbit_great_circle.py` in [HarleyCoops/Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) (MIT; see `every_orbit_great_circle/LICENSE-Math-To-Manim`), rendered unchanged, with its prompt, stage artifacts, contact sheet and an ASD-STE100 recreation procedure. |
| `the_shape_and_its_shadow/` | The Shape and Its Shadow | A cube [-1,1]³ and its polar octahedron: eight tetrahedra of volume 1/6 give the volume product 32/3 = 4³/3!, which a stretch and its inverse transpose leave unchanged; the unit ball gives 16π²/9; then the manuscript's analytic-lens route to 1 ≤ S ≤ n!/4ⁿ·\|A\|\|A°\| and Hanner bodies. A recreation of the Math-To-Manim showcase film from `papers/mahler/scene.py` in [HarleyCoops/Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) (MIT; see `the_shape_and_its_shadow/LICENSE-Math-To-Manim`), rendered unchanged at 720p/30, with its prompt, Astra candidate and production JSON, contact sheet, 23 review frames and the original paper (`the_shape_and_its_shadow/paper/`). |
| `print_gallery/` | The Print Gallery | Escher's 1956 lithograph rebuilt as de Smit & Lenstra (2003) explain it: four Leiden studies, each 4× closer, stack into one picture with f(256z) = f(z); its logarithm is doubly periodic (periods log 256 and 2πi); rotating and scaling by α = (2πi + log 256)/2πi ≈ 1 − 0.8825i and exponentiating gives the Print Gallery, h(w) = w^α, with the centre filled in. It contains itself rotated 157.6256° and shrunk 22.5837×. Written from scratch in the Math-To-Manim showcase format, with its prompt, measurement JSON, contact sheet, the four studies and the original paper (`print_gallery/paper/`). |
| `beyond_the_descartes_circle_theorem/` | Beyond the Descartes Circle Theorem | Four kissing circles with bends −1, 2, 2, 3 satisfy Σb² = ½(Σb)² (both sides 18). Swapping a circle by b + b′ = 2(b₁+b₂+b₃) grows the integer Apollonian packing, the centres obey the same law (b·z gives new centre 4i/15), the matrix form Mᵀ Q₂ M = diag(0,2,2), then the sphere and hyperboloid versions (cot α = 0,1,1,2; coth s = −1,1,1,1), the sequences E = S + H, and the Soddy–Gossett sphere 2 + √6, after Lagarias, Mallows & Wilks (2001). Written from scratch in the Math-To-Manim paper-film format, with every on-screen equation checked by exact arithmetic, its prompt, paper and production JSON, contact sheet, approved stills and the original paper (`beyond_the_descartes_circle_theorem/paper/`). |
| `infinite_sets_same_cardinality/` | Infinite Sets Can Have the Same Cardinality | The numbers between 0 and 1 and the numbers greater than 1 are matched one for one by x ↦ 1/x (1/17 ↦ 17, 1729.641 ↦ 0.000578154…), so \|(0,1)\| = \|(1,∞)\|. Along the way f(n) = 1/n pairs ℕ with {1, 1/2, 1/3, …}, which misses numbers such as 0.3 and 1/√2. Based on an answer by Alon Amit on Quora, with its two hand-drawn figures redrawn as vectors. Written from scratch, with every on-screen step checked by sympy, its prompt, source and production JSON, contact sheet, approved stills and a rewritten 3-page companion paper (`infinite_sets_same_cardinality/paper/`). |
| `sylvester_four_point_problem/` | Sylvester's Four-Point Problem | Putnam 2006 A6: four random points in a disc form a convex quadrilateral with probability 1 − 35/(12π²) ≈ 0.7045. Four tempting wrong turns (uniform r ≈ 0.631, boundary intuition, an "average triangle" ≈ 0.548, signed area = 0), then three solutions to E[PQR] = 35/(48π): Kane's split about the centre, whose semicircle step (3/4) is the 2D form of Putnam 1992 A6, Savitt's seven regions, and Elkies's farthest point, ending on a live simulation. Written from scratch after Kedlaya & Ng's 2006 solutions in the style of 3Blue1Brown's *The hardest problem on the hardest test*, with every on-screen step checked by sympy or Monte Carlo, its prompt, paper and production JSON, contact sheet, approved stills an 8-page ASD-STE100 companion paper with the 1992 A6 statement and solution (`sylvester_four_point_problem/paper/`), and a Lean 4 companion (core Lean, not yet compiled). |

Each folder holds the scene source, an MP4, a GIF and a description of the video.

## Verification

The `verify` workflow (`.github/workflows/verify.yml`) runs on every push and pull request that changes a `.lean` file, a `verify.py`, `lean-toolchain` or the workflow. It compiles every Lean companion with the version pinned in `lean-toolchain` (it fails on errors and on `sorry`), and it runs every `production/verify.py`, each of which exits non-zero if a check fails.

`guides/Math-To-Manim-Build-Procedure-ASD-STE100.pdf` is a step-by-step procedure, in ASD-STE100, for building a repository like Math-To-Manim.

## Render

`influence_sensitivity_tradeoff.py`, `every_orbit_great_circle.py`, `the_shape_and_its_shadow.py`, `print_gallery.py`, `beyond_the_descartes_circle_theorem.py`, `infinite_sets_same_cardinality.py` and `sylvester_four_point_problem.py` need LaTeX (they use `MathTex`). `every_orbit_great_circle.py`, `the_shape_and_its_shadow.py`, `print_gallery.py`, `beyond_the_descartes_circle_theorem.py`, `infinite_sets_same_cardinality.py` and `sylvester_four_point_problem.py` also need `dvisvgm`. `every_orbit_great_circle.py` needs the Poppins and Lora fonts, `the_shape_and_its_shadow.py` renders its captions in Noto Serif through `render-fonts.conf`, `print_gallery.py` needs the DM Sans font and OpenCV (`pip install opencv-python`), `beyond_the_descartes_circle_theorem.py` needs the Fira Sans font, and `infinite_sets_same_cardinality.py` needs the Inter font. The others do not.

```bash
pip install manim
cd circle_area && manim -qh circle_area_unwrapped.py CircleAreaUnwrapped
cd ../the_third_side && manim -qh the_third_side.py TheThirdSide
cd ../holonomy && manim -qh --fps 60 holonomy.py Holonomy
cd ../influence_sensitivity_tradeoff && manim -qh influence_sensitivity_tradeoff.py InfluenceSensitivityTradeoff
cd ../every_orbit_great_circle && manim -qh every_orbit_great_circle.py HiddenSphereJourney
cd ../the_shape_and_its_shadow && FONTCONFIG_FILE=$PWD/render-fonts.conf manim -qm the_shape_and_its_shadow.py AstraFilm
cd ../print_gallery && manim -r 1920,1080 --fps 30 print_gallery.py PrintGallery
cd ../beyond_the_descartes_circle_theorem && manim -qh beyond_the_descartes_circle_theorem.py Act1Kissing Act2Descartes Act3Packing Act4Complex Act5Matrix Act6Geometries Act7Sequences
cd ../infinite_sets_same_cardinality && production/render_all.sh h
cd ../sylvester_four_point_problem && production/render_all.sh h
```
