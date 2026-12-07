# Manim animations

Four short math films made with [Manim Community Edition](https://www.manim.community/).

| Folder | Film | What it shows |
| --- | --- | --- |
| `circle_area/` | Area of a Circle | A disk's rings unwrap into a triangle with base 2πr and height r, so A = ½ · 2πr · r = πr². Written from scratch. |
| `the_third_side/` | The Third Side | The diagonal of a 3 × 4 × 6 box: floor diagonal √25 = 5, then L = √61 ≈ 7.81. From `examples/sol/the_third_side.py` in [HarleyCoops/Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) (MIT; see `the_third_side/LICENSE-Math-To-Manim`), with the font changed from Segoe UI to Inter. |
| `holonomy/` | Holonomy | An arrow carried around one octant of a sphere, never turned, comes home turned by 90° = ∬ K dA = π/2 (Gauss–Bonnet); on flat paper it comes home unchanged. Written from scratch in the style of The Third Side, after the Holonomy showcase in Math-To-Manim. |
| `influence_sensitivity_tradeoff/` | Influence-Sensitivity Tradeoff | Sensitivity and total influence on the Boolean cube, then a polynomial-graph DNF and two-gadget construction with Inf ≥ c·Q² and s ≤ Q³, giving the exponent 2/3 (vs. ≈ 0.6115, O'Donnell–Servedio 2007). Scene source supplied as is and rendered unchanged. |

Each folder holds the scene source, an MP4, a GIF and a description of the video.

## Render

Only `influence_sensitivity_tradeoff.py` needs LaTeX (it uses `MathTex`); the others do not.

```bash
pip install manim
cd circle_area && manim -qh circle_area_unwrapped.py CircleAreaUnwrapped
cd ../the_third_side && manim -qh the_third_side.py TheThirdSide
cd ../holonomy && manim -qh --fps 60 holonomy.py Holonomy
cd ../influence_sensitivity_tradeoff && manim -qh influence_sensitivity_tradeoff.py InfluenceSensitivityTradeoff
```
