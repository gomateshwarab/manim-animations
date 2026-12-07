# Manim animations

Two short math films made with [Manim Community Edition](https://www.manim.community/).

| Folder | Film | What it shows |
| --- | --- | --- |
| `circle_area/` | Area of a Circle | A disk's rings unwrap into a triangle with base 2πr and height r, so A = ½ · 2πr · r = πr². Written from scratch. |
| `the_third_side/` | The Third Side | The diagonal of a 3 × 4 × 6 box: floor diagonal √25 = 5, then L = √61 ≈ 7.81. From `examples/sol/the_third_side.py` in [HarleyCoops/Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) (MIT; see `the_third_side/LICENSE-Math-To-Manim`), with the font changed from Segoe UI to Inter. |

Each folder holds the scene source, an MP4 and a GIF.

## Render

Neither scene needs LaTeX.

```bash
pip install manim
cd circle_area && manim -qh circle_area_unwrapped.py CircleAreaUnwrapped
cd ../the_third_side && manim -qh the_third_side.py TheThirdSide
```
