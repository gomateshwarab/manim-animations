# Every Orbit Is a Great Circle

A planet's position traces an ellipse, but its velocity traces a circle.
Lift those velocity circles onto a sphere and every orbit of one energy
becomes a great circle. An orbit's eccentricity is then the sine of that
circle's tilt, and changing an orbit's shape without changing its energy is
a rotation of the sphere.

[Full movie](every-orbit-great-circle.mp4) ·
[Preview GIF](every-orbit-great-circle.gif) ·
[Contact sheet](every-orbit-great-circle-contact-sheet.png) ·
[Manim source](every_orbit_great_circle.py) ·
[Production request](every-orbit-great-circle-production-request.md) ·
[Poster](every-orbit-great-circle-poster.png)

**166.4 s, rendered at 1920 × 1080, 60 fps.** The committed MP4 is
re-encoded at 30 fps (10.6 MB); the 60 fps master is
[every-orbit-great-circle-1080p60.mp4](every-orbit-great-circle-1080p60.mp4) (23.6 MB).

## The argument, act by act

| Act | What the viewer sees | The claim |
|---|---|---|
| 1 | Twelve velocity arrows stamped around an e = 0.6 orbit slide tail to tail; their tips land on a circle. | Hamilton (1846): the velocity always runs around a circle, $\vec v=\frac{GM}{h}(-\sin\theta,\;e+\cos\theta)$. |
| 2 | Five orbits with e = 0, 0.3, 0.55, 0.75, 0.9 and equal long axes; the planets leave perihelion together and return together. | $E=-\frac{GM}{2a}$ and $T=2\pi\sqrt{a^3/GM}$ depend on $a$ alone. |
| 3 | The five velocity circles, all through the same two gold points, and the right triangle formed by the origin, a circle's center and a hinge point. | $R^2=d^2+p_0^2$ with $p_0=\sqrt{-2E}$: Pythagoras. |
| 4 | The plane tilts, a glass sphere of radius $p_0$ rises, rays from the north pole carry each circle onto the sphere. | Stereographic projection turns each circle into a great circle hinged on the two points. |
| 5 | Seen down the hinge, every ring is a line; the camera dives 3× into α; the ring stands up through the pole. | $e=\sin\alpha$; the head-on collision orbit is the ring through the north pole (Moser, 1970). |
| 6 | One ring rotates while an inset redraws its orbit; runners circle the rings under the title. | Earth, e = 0.0167, tilts 0.96°; Halley's comet, e = 0.967, tilts 75.3°. Fock (1935): the four-dimensional version explains hydrogen's $n^2$ degeneracy. |

Every number and identity above is checked in
[`tests/test_every_orbit_great_circle.py`](https://github.com/HarleyCoops/Math-To-Manim/blob/main/tests/test_every_orbit_great_circle.py):
Kepler's equation, the synchronized return after $2\pi$, the hodograph
circle, equal energy $E=-\tfrac12$ across the family, the hinge points, the
lift to unit-sphere great circles with tilt $\arcsin e$, and the quoted
angles (9 passed).

## How it was made

This film is a run of the **Mythos six-agent chain** (`src/mythos/harness.py`)
with a Claude session as the model backend. For each stage the operator
received the exact prompt the harness builds (the stage charter, the
previous artifact, the JSON contract, and the Cinematic Charter as system
text; each saved as `NN_*.prompt.txt` in the run directory) and wrote the
reply. The harness's own checks judged the replies:
`validate_stage_artifact` for each stage, the versioned manifest schema and
the static scene checks (AST, LaTeX fragments, charter lint).
[`scripts/operate_mythos_chain.py`](https://github.com/HarleyCoops/Math-To-Manim/blob/main/scripts/operate_mythos_chain.py)
runs the chain the same way for any operator. Previews and the final film
were rendered by calling Manim directly: the harness renderer's 600-second
CPU limit is too short for a 1080p film.

| Stage | Artifact |
|---|---|
| 1 Intent | [01_intent.json](01_intent.json) |
| 2 Cartographer | [02_knowledge_map.json](02_knowledge_map.json) |
| 3 Curriculum | [03_curriculum.json](03_curriculum.json) |
| 4 Math director | [04_math_dossier.json](04_math_dossier.json) |
| 5 Cinematographer | [05_shot_list.json](05_shot_list.json) |
| 6 Scene composer | [06_scene_spec.json](06_scene_spec.json) |
| Codegen | [the scene](every_orbit_great_circle.py) |
| Render review | [08_review.json](08_review.json) |

The stage artifacts are kept exactly as the chain produced them. Four review
passes over rendered frames changed the scene code afterwards; each change
and the frame evidence behind it is in `08_review.json`. The run manifest is
[manifest.json](manifest.json).

## Rendering technique

The film uses Manim's Cairo `ThreeDScene` with its built-in shading turned
off. All lighting is computed in the scene, per frame, from the true camera
position:

- **Glass sphere.** 2,592 faces carry Lambert key light, a faint sky
  reflection on upward faces, a broad specular sheen and a weak Fresnel term.
  The sharp highlight is a camera-facing billboard at the half-vector point,
  and the rim glow is drawn at the sphere's exact perspective silhouette.
- **Rings on the glass.** Each great circle is split every frame into runs
  facing toward and away from the camera. Front runs draw on top; back runs
  are depth-sorted at the sphere's center, so the near half of the glass
  veils them.
- **Astrolabe plate.** The velocity plane stays as a plate of fine rings and
  ticks, built from depth-sorted segments so the sphere occludes it
  correctly.
- **Stars and planets.** Glows are nested camera-facing disks whose combined
  opacity follows a smooth falloff. Each planet's highlight is offset toward
  the star. Comet trails fade along their own chord.
- **Honest motion.** Planets move by Kepler's equation (Newton's method on
  $M=E-e\sin E$), so they whip around perihelion and linger at aphelion.
  The runners on the rings move at the rate the same equation gives.
- **Sky.** A procedural background pixel array: a faint central lift,
  vignette and about 800 stars. No image files are read.

## Render and verification

This render ran on 2026-12-08 with Manim Community v0.20.1 (Cairo) on a
2-core Linux container. It ran as three animation ranges:
`manim -qh -n 0,79` and `-n 80,99` in parallel (18.2 minutes), then
`-n 100,999` for the last animations (6.9 minutes). The ranges were
joined with FFmpeg's concat demuxer without re-encoding. FFprobe reports
166.4 s (9984 frames) at 1920 × 1080 and 60 fps, and FFmpeg decoded
the joined file with 0 errors. The contact sheet samples the actual movie.

The preview GIF joins six moments of the film (2.0–4.6 s, 22.0–26.4 s,
98.6–103.4 s, 124.4–129.0 s, 141.0–145.2 s and 160.6–163.6 s) at 600 px and
10 fps. The poster is the frame at 157.8 s.

The original run is `20260925-161931-every-orbit-is-a-great-circle`
(2026-09-25, Manim CE 0.20.1). This recreation used the same scene source
(SHA-256 `f1da1535081adc84…`, identical to the source hash in
[validation.json](validation.json)) and the same six stage artifacts, which
`operate_mythos_chain.py` accepted again without changes.

No Jev or Astra review was run on this film; it is a Mythos-chain film
reviewed by the operator from rendered frames.

## Files in this folder

| File | What it is |
|---|---|
| `every_orbit_great_circle.py` | The Manim scene (class `HiddenSphereJourney`) |
| `every-orbit-great-circle.mp4` | The full movie, 1080p, 30 fps |
| `every-orbit-great-circle-1080p60.mp4` | The 60 fps master: the three render ranges joined without re-encoding |
| `every-orbit-great-circle.gif` | Preview GIF: six moments, 600 px, 10 fps |
| `every-orbit-great-circle-contact-sheet.png` | Twelve frames of the movie in a 4 × 3 grid |
| `every-orbit-great-circle-poster.png` | The frame at 157.8 s |
| `every-orbit-great-circle-production-request.md` | The production request (the chain's prompt) |
| `prompt.txt`, `01_*.json` … `06_*.json` | The prompt and the six stage artifacts of the Mythos chain |
| `08_review.json` | The four render-review passes of the original run |
| `validation.json`, `manifest.json` | The static check and the record of this recreation |
| `recreation_tools/` | The scripts used to render, join and build every asset, and `results.json` |
| `Every-Orbit-Recreation-Procedure-ASD-STE100.pdf` | Step-by-step recreation procedure in ASD-STE100 |

## Source and license

The scene, the prompt and the stage artifacts come from
`docs/showcase/every-orbit-great-circle/`, `examples/mythos/` and `docs/prompts/` in
[HarleyCoops/Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim)
(MIT; see `LICENSE-Math-To-Manim`). The scene renders unchanged. Links in this
README were changed to point at the files in this folder.

To render it: `manim -qh every_orbit_great_circle.py HiddenSphereJourney`. It needs
LaTeX with `dvisvgm`, and the Poppins and Lora fonts.
