# Beyond the Descartes Circle Theorem

A 190-second captioned film explaining how Descartes' 1643 rule for four
kissing circles extends to their centres, to matrices, and to spherical and
hyperbolic geometry, following Lagarias, Mallows and Wilks,
*Beyond the Descartes Circle Theorem* (arXiv:math/0101066v1, 2001).
The original request is in [prompt.txt](prompt.txt) and
[the production request](beyond-the-descartes-circle-theorem-production-request.md).
The paper is in [paper/](paper/Lagarias-Mallows-Wilks-2001-Beyond-the-Descartes-Circle-Theorem.pdf),
and its pinned details are in [paper.json](paper.json).

**The complete 189.9-second movie is rendered at 1920×1080 and 30 fps.**

[![An integer Apollonian packing grows circle by circle, then lifts onto the sphere and hyperboloid](beyond-the-descartes-circle-theorem.gif)](beyond-the-descartes-circle-theorem.mp4)

[Watch the complete movie](beyond-the-descartes-circle-theorem.mp4) ·
[Inspect 24 frames from the final render](beyond-the-descartes-circle-theorem-contact-sheet.png) ·
[See the 20 approved key-frame stills](beyond-the-descartes-circle-theorem-approved-stills.png) ·
[Read the maths verification table](production/verification.md) ·
[Read the sources log](production/sources.md) ·
[Read the production record](production/production.json)

## What the film shows

One example runs through every act: the paper's own Figure 3 configuration,
with an outer unit circle (bend −1), two circles of radius ½ (bend 2) and one
of radius ⅓ (bend 3).

| Time | Act | Mathematics |
| --- | --- | --- |
| 0:00–0:20 | Four circles that kiss | Figure 1 arrangements rebuilt from exact coordinates; signed bend b = 1/r |
| 0:20–0:45 | Descartes' theorem | (1.1) checked on −1, 2, 2, 3: both sides are 18 |
| 0:45–1:15 | Apollonian packing | rule (2.1), −1 + 15 = 2(2+2+3); Figure 3 grown generation by generation |
| 1:15–1:45 | Complex Descartes | (2.2) on b·z = 0, 1, −1, 2i (both sides −2); new centre 4i/15 from (2.4) |
| 1:45–2:10 | Matrix form | Mᵀ Q₂ M = diag(0, 2, 2); augmented Wᵀ Q₂ W; inversion turns bends −1, 2, 2, 3 into 1, 0, 0, 1 |
| 2:10–2:45 | Three geometries (3D) | Figure 4: stereographic lift to the sphere and hyperboloid; cot α = 0, 1, 1, 2, 8 and coth s = −1, 1, 1, 1, 7 |
| 2:45–3:10 | Sequences and spheres | E, S, H with x₍ₙ₊₁₎ = 2xₙ + 2xₙ₋₁ + 2xₙ₋₂ − xₙ₋₃ and S + H = E; Soddy–Gossett inner sphere 2 + √6 |

## How it was produced

The film followed the gated `manim-film-skill` workflow:

1. **Environment.** Manim CE 0.22.1, TeX Live 2023, dvisvgm, FFmpeg 6.1.1
   and Fira Sans were checked first, with a test render of MathTex and Text.
2. **Source images.** The paper's six figures were treated as the complete set
   and redrawn from the mathematics. No image was copied from the PDF.
3. **Maths verification.** All 27 equations and values shown on screen are
   checked against the paper with exact sympy arithmetic in
   [production/verify.py](production/verify.py). All pass. The packing's bends
   below 60 match the labels in the paper's Figure 3.
4. **Stills before film.** Twenty key frames were rendered at 1080p,
   inspected, repaired (label overlaps, 3D framing, an equation covering a
   sphere) and approved before the full render. A 480p preview confirmed the
   act timings.
5. **Sources.** Only sources actually opened are cited; historical dates are
   given as the paper reports them.

The scene's structure follows Math-To-Manim paper-film conventions: timed beats
(`play_for` / `until`), fixed captions and headings, and an end source card.
The Astra/Codex authoring chain was **not** used. The scene was written by hand,
so no Astra or Jev review is claimed.

## Render it yourself

No network, model calls or external assets are needed.

```bash
pip install manim sympy            # needs LaTeX, dvisvgm, FFmpeg, Pango/Cairo headers, Fira Sans
python production/verify.py        # 27 exact checks
STILLS=1 manim -s -qh beyond_the_descartes_circle_theorem.py Act3Packing     # key-frame stills into stills/
manim -qh beyond_the_descartes_circle_theorem.py Act1Kissing Act2Descartes Act3Packing Act4Complex \
                   Act5Matrix Act6Geometries Act7Sequences
# concatenate media/videos/beyond_the_descartes_circle_theorem/1080p60/Act*.mp4
# in act order, then: -vf fps=30   (production/render_all.sh runs the renders two at a time)
```

`-qh` renders at 60 fps; the delivered film is re-timed to 30 fps during
concatenation.

## Lean 4 companion

[`beyond_the_descartes_circle_theorem.lean`](beyond_the_descartes_circle_theorem.lean)
restates the film's mathematics in core Lean 4, with no Mathlib needed. For the
running example (−1, 2, 2, 3) it covers the Descartes relation, the complex
version and the new centre 4i/15, exact tangency, both matrix identities, the
spherical and hyperbolic values, and the sequences E, S and H, using `decide`.
It also proves one general fact with `grind`: the swap
b ↦ 2(b₁+b₂+b₃) − b keeps the Descartes relation. The paper's general theorems
are attributed in comments, not proved.

The file **compiles with Lean 4.22.0** (the version pinned in the root
`lean-toolchain`) with no errors and no `sorry`. The repository's `verify`
workflow recompiles it on every change. To check it locally, run
`lean beyond_the_descartes_circle_theorem.lean` with Lean 4.22 or newer
(`grind` needs it).

## Scope and known limitations

- The theorems are attributed to the paper. The film checks every on-screen
  instance with exact arithmetic but does not re-prove the general results,
  including the converses.
- Three apparent typos in the paper are left off screen: the cap-plane sum
  index on p.13, Δ written with u instead of y on p.17, and the centre index
  n+1 on pp.11 and 18. They are recorded in
  [production/verification.md](production/verification.md).
- Hyperbolic images of circles tangent to the unit circle are horocycles that
  run to infinity; they are clipped where the drawn hyperboloid ends.
- At about 2:26, during the camera move onto the hyperboloid, one horocycle
  briefly crosses the act heading for under a second. This does not block delivery.
- Captions carry the explanation; there is no narration audio.

## Files

| Path | Contents |
| --- | --- |
| `beyond_the_descartes_circle_theorem.py` | Manim source: seven scene classes, one per act |
| `beyond-the-descartes-circle-theorem.mp4` | complete film, 1920×1080, 30 fps |
| `beyond-the-descartes-circle-theorem.gif` | 18-second preview |
| `beyond-the-descartes-circle-theorem-contact-sheet.png` | 24 frames from the final render |
| `beyond-the-descartes-circle-theorem-approved-stills.png` | the 20 approved key-frame stills |
| `prompt.txt`, `beyond-the-descartes-circle-theorem-production-request.md` | production request |
| `paper.json` | paper metadata, PDF hash, render settings |
| `paper/` | the original paper (arXiv:math/0101066v1) |
| `production/verify.py`, `production/verification.md` | exact maths checks and their table, with typo notes |
| `production/production.json` | gate results, render settings, frame count, file hashes |
| `production/sources.md` | sources opened during production |
| `production/render_all.sh` | renders the seven scenes, two at a time |
| `beyond_the_descartes_circle_theorem.lean` | Lean 4 companion (core Lean, no Mathlib): the film's on-screen numbers and the swap identity |

After the render, the scene file changed in one way: it creates the `stills/` folder only when `STILLS=1` is set. The rendered output is unchanged.
