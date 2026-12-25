# Euclid's Elements, Book VI, Definitions

Films in Oliver Byrne's colours (1080p, 60 fps), built on `Oliver_Byrne_theme.py`.

| Film | Scene |
|---|---|
| VI.0a The 4 Definitions.mp4 | `VI0TheFourDefinitions` (`VI0_definitions.py`) |

The film (43 frames, 5:10) follows the Book III film `III.0a The 12 Definitions`: title, hook, an act bar
(Similar · Reciprocal · Mean ratio · Altitude), Byrne's wording on screen, three wrong turns, a moving check, a
small-number panel, a recap, and a "Definitions I–IV" end card (no Q.E.D., as in the earlier definitions films).
Every step holds 5 s.

The wrong turns take three or four frames (the idea, the test, why it fails): equal angles alone make figures similar;
reciprocal means the same order twice; the slanting side is the altitude. In the moving check, a cut slides along a line
of 10, and the two ratios of Def. 3 agree at one place only.

Byrne's page prints two red parallelograms beside Def. 2, but the large one is an exact doubling of the small one, so
the film uses them for Def. 1. The figures for Defs 2 and 3 are the film's own. A few of Byrne's shapes are slightly
adjusted to give whole-number lengths. "Or the base produced" (Def. 4) is in Byrne, not in Joyce.

`verify_VI0.py` holds the 82 exact number checks (sympy) that the scene reads; `recheck_VI0.py` tries the wrong turns on
random figures. `book6_common.py` is a copy of `Euclid_Book5/book5_common.py` with the scene class renamed `BookVIScene`.
Libre Caslon Text was not installed when the film was rendered; the theme used TeX Gyre Pagella.

Render: `manim -qh VI0_definitions.py VI0TheFourDefinitions -o "VI.0a The 4 Definitions"`.
Caption check: `python caption_check.py VI0_definitions.py VI0TheFourDefinitions`.

- `Byrne Storyboards/`: the storyboard the film was built from, with its source.
- `Euclid_Lean/`: the Lean 4 companion file, `Book6/Defs.lean`.
