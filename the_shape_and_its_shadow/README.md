# The Shape and Its Shadow

A three-minute 3D pilot explaining polarity, the cube's exact Mahler volume
product, reciprocal deformation and the manuscript's analytic proof route.
The original request is in [prompt.txt](prompt.txt). The film explains the manuscript
[*The symmetric Mahler conjecture and its equality cases*](paper/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026.pdf)
(OpenAI, September 22 2026, family 087). The pinned manuscript and
source distinctions are in [source-context.md](source-context.md). This is a recreation of the
showcase film from `papers/mahler/` in
[HarleyCoops/Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim)
(MIT; see [LICENSE-Math-To-Manim](LICENSE-Math-To-Manim)).

**The complete 179.8-second movie is rendered at 720p and 30 fps.**
This set of assets is a fresh re-render of the retained [Astra scene](the_shape_and_its_shadow.py)
(SHA-256 `8d5098fe…1285a`, byte-identical to the scene used by
[cloud run 37558520865](https://github.com/HarleyCoops/Math-To-Manim/actions/runs/37558520865)).
No model calls were made; the movie, preview GIF, contact sheet and stills were
all regenerated from that source.

[![The octahedron splits into exact tetrahedra, revealing the volume calculation](the-shape-and-its-shadow.gif)](the-shape-and-its-shadow.mp4)

[Read the original paper (PDF)](paper/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026.pdf) ·
[Watch the complete movie](the-shape-and-its-shadow.mp4) ·
[Preview GIF](the-shape-and-its-shadow.gif) ·
[Inspect 23 rendered frames](the-shape-and-its-shadow-contact-sheet.png) ·
[Manim source](the_shape_and_its_shadow.py) ·
[Production request](prompt.txt) ·
[Source context](source-context.md) ·
[Curation record](curation.md)

These pictures are frames extracted from the completed movie:

![The cube, its polar octahedron and their volume product](frames/mahler-cube.png)

![The tilted complex lens used in the manuscript's analytic input](frames/mahler-lens.png)

## The film in seven acts

| Time | Act | What happens |
| --- | --- | --- |
| 0–27 s | Title · 01 Constraint before name | A coral cube `[-1,1]^3`; supporting planes and the dot-product test `x·y ≤ 1` carve out the cyan polar octahedron `\|y1\|+\|y2\|+\|y3\| ≤ 1`. |
| 27–49 s | 02 · Eight exact pieces | The octahedron splits into eight tetrahedra of volume `1/3 · 1/2 · 1 = 1/6`; `\|K°\| = 4/3`, so `P(K) = 8 · 4/3 = 32/3 = 4^3/3!`. |
| 49–68 s | 03 · Reciprocal deformation | A diagonal stretch `T` and its inverse-transpose act on the pair; one volume grows by 3/2, the other shrinks by 2/3, and the product is unchanged. |
| 68–82 s | 04 · The round comparison | The self-polar unit ball: `P(B) = 16π²/9 ≈ 17.546 > 32/3 ≈ 10.667`. |
| 82–106 s | 05 · Manuscript claim and analytic lens | The all-dimensional inequality, stated only for origin-symmetric convex bodies, then a tilted complex lens labelled as a schematic of the analytic input. |
| 106–156 s | 06 · Feasibility to integrated volume | Feasible simplices `Σ_X ⊆ A°`, the cube's full eight-orthant tiling versus possible gaps in general, and `1 ≤ S = n!/4^n ∫_A \|Σ_X\| dX ≤ n!/4^n \|A\|\|A°\|`. |
| 156–180 s | 07 · Equality's recursive family | Hanner bodies built by products and convex hulls, the equality claim `K = TH`, and the source card. |

## Asset manifest

| Asset | Path | Details |
| --- | --- | --- |
| Full movie | `the-shape-and-its-shadow.mp4` | H.264, 1280×720, 30 fps, 5,393 frames, 179.766667 s, 5.9 MB. SHA-256 `74ddae14ecd776413318c2446c8cadccf7730099a2831b846fa4a717bedaefed` |
| Preview GIF | `the-shape-and-its-shadow.gif` | 960×540, 12 fps, 216 frames, looping. It shows the 18-second dissection excerpt from 31 s to 49 s. |
| Contact sheet | `the-shape-and-its-shadow-contact-sheet.png` | 1280×1224, a 4 × 6 grid of the 23 audited timestamps (8 s … 177 s) |
| Review frames | `frames/mahler-review-tNNN.png` | Full-resolution 1280×720 frames at those 23 timestamps |
| Stills | `frames/mahler-cube.png` (44.6 s), `mahler-lens.png` (95.0 s), `mahler-tetrahedron.png` (35.7 s) | Single frames from the movie |
| Manim source | `the_shape_and_its_shadow.py` | One self-contained `ThreeDScene`, class `AstraFilm` |
| Production request | `prompt.txt` | The original authoring brief |
| Original paper | [`paper/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026.pdf`](paper/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026.pdf) | The 26-page manuscript, from [HarleyCoops/math](https://github.com/HarleyCoops/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026) at revision `adc7f124`. SHA-256 `0560a02b890de6637a1e007f2d438e8dec93575b4e12a66a6313511348ddd6a6`, the same hash pinned in `production/production.json`. Apache-2.0; see [`paper/LICENSE-HarleyCoops-math`](paper/LICENSE-HarleyCoops-math). |
| Source context | [`source-context.md`](source-context.md) | The original request, the pinned manuscript (revision, PDF hash, pages) and what the film establishes versus what it attributes |
| Curation record | [`curation.md`](curation.md) | The geometry and timing repairs made between the first and final cloud renders. Its `scene.py` is `the_shape_and_its_shadow.py` here. |
| Astra artifact | `candidate.json`, `paper.json` | The renderable candidate and the paper record from Math-To-Manim |
| Production record | `production/*.json` | Brief, mathematics, execution probes, source and render audits, render verification and the production summary from the original Math-To-Manim run |
| Preview builder | `tools/build_previews.py` | Rebuilds the GIF, review frames and contact sheet from the MP4 |
| Font setting | `render-fonts.conf` | Pins caption text to Noto Serif, as in the original cloud render |

## Reproduce it

Requirements: Manim CE 0.19.0, a LaTeX install with `standalone`, `preview` and
`amsmath`, `dvisvgm`, FFmpeg, and Pango/Cairo. The scene needs no network,
assets, file IO or SciPy.

```bash
# Captions use Pango's default family. The manimcommunity/manim:v0.19.0 image
# resolves it to Noto Serif; render-fonts.conf pins that on other machines.
cd the_shape_and_its_shadow
FONTCONFIG_FILE=$PWD/render-fonts.conf \
  manim -qm --disable_caching the_shape_and_its_shadow.py AstraFilm

python tools/build_previews.py \
  media/videos/the_shape_and_its_shadow/720p30/AstraFilm.mp4 .
```

In Math-To-Manim, the **Render a paper film** GitHub workflow does the same in the
`manimcommunity/manim:v0.19.0` container. Run it with paper `mahler` and quality `m`.

## Verification of this re-render

- Every one of the 5,393 frames decoded without errors (`ffmpeg -f null`).
- The duration, resolution, frame rate and frame count match the published cloud render exactly.
- Downscaled frames sampled at 2 fps across the whole film differ from the
  published movie by 0.63/255 on average and at most 1.0/255. That is only
  encoder-level noise: no frame changed in layout, timing or content.
- The 23 regenerated review frames match the published ones to within
  1.8–3.3/255 mean absolute difference.
- The MP4 hash differs from the cloud render's (`1365012e…`) because the encoder
  build and host differ. The scene hash is identical.

## Attribution and limits

The theorem and reported Lean formalization are attributed to the manuscript
(OpenAI, [*The symmetric Mahler conjecture and its equality cases*](paper/The-symmetric-Mahler-conjecture-and-its-equality-cases-September-22-2026.pdf),
September 22 2026, family 087). The film does not independently validate the
all-dimensional proof, and stills and decoding checks do not certify every
transition or reading hold. The [curation record](curation.md) and the Astra
audits in [production/](production/) come from the original Math-To-Manim run
and apply to this source unchanged. No
new model audit was run for this re-render, and no Jev approval is claimed.
