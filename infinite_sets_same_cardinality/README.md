# Infinite Sets Can Have the Same Cardinality

A 3-minute Manim explainer. It matches the numbers between 0 and 1 with the numbers greater than 1, one for one, using x ↦ 1/x, and so shows that the two sets have the same cardinality. Along the way it pairs ℕ with {1, 1/2, 1/3, …}.

![Preview](infinite-sets-same-cardinality.gif)

| | |
|---|---|
| Film | `infinite-sets-same-cardinality.mp4`: 1920×1080, 60 fps, 2:58, no audio |
| Engine | Manim Community v0.22.1 |
| Based on | Alon Amit's Quora answer to *"How does the set of all real numbers have the same cardinality as the set of all real numbers between 0 and 1?"* |

## The argument

1. **Blue numbers** satisfy 0 < x < 1. **Orange numbers** satisfy x > 1. The orange part looks far bigger.
2. Match each blue x with the orange 1/x: 1/2 ↦ 2, 1/17 ↦ 17, 4/5 ↦ 5/4, 1/π ↦ π.
3. The same idea on the natural numbers: f(n) = 1/n is a bijection from ℕ onto Y = {1, 1/2, 1/3, …}. Y is not all of (0, 1), though: 0.3 and 1/√2 are missing.
4. Four checks show 1/x is a perfect matching:
   - it sends blue to orange;
   - every blue number has a match;
   - every orange y is hit, by 1/y;
   - no two blue numbers share a match.
5. Near 0 the matching looks dense and near infinity it looks sparse, but no number is missed. For example, 1729.641 ↦ 0.000578154…
6. Therefore |(0,1)| = |(1,∞)|. A different function, built from arctan, pairs (0,1) with all of ℝ.

## Scenes

| # | Class | Starts | Length |
|---|---|---|---|
| 1 | `S1_Question` | 0:00 | 8.8 s |
| 2 | `S2_BlueOrange` | 0:08 | 16.7 s |
| 3 | `S3_Matching` | 0:25 | 22.5 s |
| 4 | `S4_FlippedNaturals` | 0:48 | 24.0 s |
| 5 | `S5_SetBijection` | 1:12 | 31.9 s |
| 6 | `S6_Checks` | 1:43 | 24.0 s |
| 7 | `S7_DenseSparse` | 2:07 | 26.5 s |
| 8 | `S8_Conclusion` | 2:34 | 18.3 s |
| 9 | `S9_Credits` | 2:52 | 5.0 s |

`infinite-sets-same-cardinality-contact-sheet.png` shows the last frame of each scene before it fades out.

## Requirements

- Python 3.10+ and `pip install manim sympy`
- A LaTeX distribution with `amsmath`, `standalone` and `preview`, plus `dvisvgm`. On Debian or Ubuntu: `apt install texlive-latex-extra dvisvgm`.
- ffmpeg
- The **Inter** font (for example `apt install fonts-inter`)

## Render

```bash
python production/verify.py            # every line should print True
production/render_all.sh h             # all nine scenes at 1080p60, joined into one MP4 (use l for a 480p preview)
```

Or render a single scene: `manim -qh infinite_sets_same_cardinality.py S3_Matching`.

Stills for review: `STILL=1 manim -s -qm infinite_sets_same_cardinality.py S3_Matching` saves a scene's last frame without the fade-out. Add `STILL_MID=1` to stop `S5_SetBijection` at |X| = |Y|.

If you render scenes in parallel, finish one render first so the LaTeX cache exists. Two renders compiling the same formula at once can collide.

## Customising

- **On-screen maths:** every formula is in the `TEX` dictionary at the top of the source. Rerun `production/verify.py` and update `production/verification.md` after changing any of them.
- **Pacing:** `KEY_HOLD = 2` is the pause, in seconds, after each key equation (26 holds in all). Set it to 0 for a 2:06 cut.
- **Colours:** set `BLUE_N`, `ORANGE_N`, `PINK` and `GREY` at the top of the source.

## Files

| File | Purpose |
|---|---|
| `infinite-sets-same-cardinality.mp4` | The film |
| `infinite-sets-same-cardinality.gif` | 14 s of highlights at 2× speed: the 1/x arcs, the ℕ → Y arrows, the dense/sparse sweep |
| `infinite-sets-same-cardinality-contact-sheet.png` | One frame per scene, taken from the final film |
| `infinite-sets-same-cardinality-approved-stills.png` | The stills approved before the full render |
| `infinite_sets_same_cardinality.py` | Manim source (9 scenes) |
| `prompt.txt` | The brief that reproduces this film |
| `paper/Infinite-Sets-Same-Cardinality.pdf` | 3-page companion paper, rewritten from Alon Amit's answer with new figures; adds the n ↦ 1/n bijection and tan(π(x − ½)) from (0, 1) onto ℝ |
| `paper/build_paper.py` | Checks every number in the paper with sympy, draws the figures (`paper/figures/`) and builds the PDF |
| `paper.json` | The source answer: author, question, where it was seen, which parts were available, and how each figure was used |
| `infinite-sets-same-cardinality-production-request.md` | Brief, decisions, spec and scene plan |
| `production/production.json` | Toolchain, gate results, decisions, scene timings, palette, file hashes |
| `production/verify.py` | sympy and numeric checks of every on-screen step |
| `production/verification.md` | Table of each step: LaTeX, reference, check, result |
| `production/sources.md` | Sources used, all of them opened during production |
| `production/render_all.sh` | Renders and joins all nine scenes |

## Credits

Maths and the blue/orange idea come from an answer by **Alon Amit** on Quora. The hand-drawn figures in that answer were redrawn as Manim vectors for this film. Scenes 4 and 5 (the ℕ → {1/n} bijection) were added at the requester's direction.
