# Euclid's Elements, Book II, Definitions and Propositions 1–14

Films in Oliver Byrne's colours (1080p, 60 fps), built on `Oliver_Byrne_theme.py`.

| Film | Scene |
|---|---|
| II.0a The 2 Definitions.mp4 | `II0TheTwoDefinitions` (`II0_definitions.py`) |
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
| II.11 Golden Cut of a Line.mp4 | `Prop11GoldenCut` (`II11.py`) |
| II.12 Obtuse Triangle Excess.mp4 | `Prop12ObtuseExcess` (`II12.py`) |
| II.13 Acute Triangle Deficit.mp4 | `Prop13AcuteDeficit` (`II13.py`) |
| II.14 Squaring a Rectilinear Figure.mp4 | `Prop14SquaringFigure` (`II14.py`) |

Each film: title, statement, three wrong turns and a scorecard, construction, proof rows, a moving check,
a small-number check, Q.E.D. Every step holds 5 s. Proof steps checked against D. E. Joyce's edition.

The definitions film follows the Book I film `I.0a The 35 Definitions`: title, a one-rectangle hook, an act bar
(Rectangle · Gnomon), Byrne's wording on screen, three wrong turns spread through the film, a moving check, a
small-number panel, a recap, and a "Definitions I–II" end card (no Q.E.D., as in Book I's definitions film).
Render: `manim -qh II0_definitions.py II0TheTwoDefinitions -o "II.0a The 2 Definitions"`.

Render, e.g.: `manim -qh byrne_book2.py II1RectangleIntoStrips -o "II.1 Rectangle Into Strips"`
(needs Manim Community, LaTeX and dvisvgm). `caption_check.py` checks that no caption is shrunk.

II.6–II.14 are one file each (`II6.py` … `II14.py`) sharing `book2_common.py`, e.g.
`manim -qh II6.py Prop6BisectedExtended -o "II.6 Bisected and Extended"`. In the films, captions name lines
by colour, since letters stay off as in Byrne. II.8 follows Byrne's proof (II.4, then II.7) and also shows
Euclid's own eight-piece gnomon; II.10's third wrong turn is the Postulate 5 step that Byrne leaves out.
II.13 shows both of Byrne's cases (the perpendicular inside, as in Joyce, and outside); its moving check slides
the foot past the end of the base. Render, e.g. `manim -qh II13.py Prop13AcuteDeficit -o "II.13 Acute Triangle Deficit"`.

## Lean

`Euclid_Lean/` holds the Lean 4 project: `SystemE/` from LeanEuclid (MIT), and
`Book2/Defs.lean` and `Book2/Prop01–14.lean`, written for this series in System E's length form ("rectangle contained by x, y" = |x|·|y|,
per SystemE's `rectangle_area`). No `sorry`. II.11–II.14 need right angles: since Book I's I.47 is not in this project,
each right triangle they use enters as a named hypothesis (`h47…`) stating Pythagoras for it. Compiled with Lean 4.19.0 by `.github/workflows/euclid-lean.yml`, which builds
it on every push that changes it. Book I's Lean files are in `Euclid_Book1/Euclid_Lean`. Build locally with `cd Euclid_Lean && lake exe cache get && lake build Book2`, or `compile_euclid.ipynb` in Colab.
