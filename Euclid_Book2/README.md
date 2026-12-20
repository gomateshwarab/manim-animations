# Euclid's Elements, Book II, Propositions 1–10

Films in Oliver Byrne's colours (1080p, 60 fps), built on `Oliver_Byrne_theme.py`.

| Film | Scene |
|---|---|
| II.1 Rectangle Into Strips.mp4 | `II1RectangleIntoStrips` |
| II.2 Square Into Two Rectangles.mp4 | `II2SquareIntoTwoRectangles` |
| II.3 Whole Times a Part.mp4 | `II3WholeTimesAPart` |
| II.4 Square of a Sum.mp4 | `II4SquareOfASum` |
| II.5 Equal and Unequal Cuts.mp4 | `II5EqualAndUnequalCuts` |
| II.6 Bisected and Extended.mp4 | `Prop6BisectedExtended` (`II6.py`) |
| II.7 Whole and One Part.mp4 | `Prop7WholeAndOnePart` (`II7.py`) |
| II.8 Four Rectangles and Square.mp4 | `Prop8FourRectangles` (`II8.py`) |
| II.9 Unequal Parts Doubled.mp4 | `Prop9UnequalPartsDoubled` (`II9.py`) |
| II.10 Extended Parts Doubled.mp4 | `Prop10ExtendedPartsDoubled` (`II10.py`) |

Each film: title, statement, three wrong turns and a scorecard, construction, proof rows, a moving check,
a small-number check, Q.E.D. Every step holds 5 s. Proof steps checked against D. E. Joyce's edition.

Render, e.g.: `manim -qh byrne_book2.py II1RectangleIntoStrips -o "II.1 Rectangle Into Strips"`
(needs Manim Community, LaTeX and dvisvgm). `caption_check.py` checks that no caption is shrunk.

II.6–II.10 are one file each (`II6.py` … `II10.py`) sharing `book2_common.py`, e.g.
`manim -qh II6.py Prop6BisectedExtended -o "II.6 Bisected and Extended"`. In the films, captions name lines
by colour, since letters stay off as in Byrne. II.8 follows Byrne's proof (II.4, then II.7) and also shows
Euclid's own eight-piece gnomon; II.10's third wrong turn is the Postulate 5 step that Byrne leaves out.

## Lean

`Euclid_Lean/` holds the Lean 4 project: `SystemE/` from LeanEuclid (MIT), and
`Book2/Prop01–10.lean`, written for this series in System E's length form ("rectangle contained by x, y" = |x|·|y|,
per SystemE's `rectangle_area`). No `sorry`. Compiled with Lean 4.19.0 by `.github/workflows/euclid-lean.yml`, which builds
it on every push that changes it. Book I's Lean files are in `Euclid_Book1/Euclid_Lean`. Build locally with `cd Euclid_Lean && lake exe cache get && lake build Book2`, or `compile_euclid.ipynb` in Colab.
