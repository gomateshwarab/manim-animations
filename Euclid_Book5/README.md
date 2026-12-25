# Euclid's Elements, Book V, Definitions and Axioms

Films in Oliver Byrne's colours (1080p, 60 fps), built on `Oliver_Byrne_theme.py`.

| Film | Scene |
|---|---|
| V.0a The 4 Definitions and 3 Axioms.mp4 | `V0DefinitionsAndAxioms` (`V0_definitions_axioms.py`) |

The film (42 frames, 4:57) follows the Book III film `III.0a The 12 Definitions`: title, hook, an act bar
(Parts · Ratio · Axioms), Byrne's wording on screen, three wrong turns, a moving check, a small-number panel, a recap,
and a "Definitions I–IV, Axioms I–III" end card (no Q.E.D., as in the earlier definitions films). Every idea is shown
one way: copies of a bar laid end to end. Red is A, blue is B, yellow is the gap between them. Every step holds 5 s.

Each wrong turn takes three frames (the idea, the test, why it fails): anything smaller is a part; a line of 3 and a
square of area 4 are in the ratio 3 to 4; any multiple of the greater is greater. In the moving check, red shrinks from
2 to 1/10 and enough copies of it always pass blue.

Byrne opens Book V with 4 definitions and 3 axioms and gives the other definitions where they are first needed. Joyce
lists 18 definitions and no axioms for Book V; the film says that the axioms are Byrne's. Added by the film, in neither
edition: the side and diagonal of a square (Def. IV), the growing lead (Axiom II), and Axiom III from Axioms I and II.

`book5_common.py` is a copy of `Euclid_Book3/book3_common.py` with the scene class renamed `BookVScene`.
Libre Caslon Text was not installed when the film was rendered; the theme used TeX Gyre Pagella.

Render: `manim -qh V0_definitions_axioms.py V0DefinitionsAndAxioms -o "V.0a The 4 Definitions and 3 Axioms"`.
Caption check: `python caption_check.py V0_definitions_axioms.py V0DefinitionsAndAxioms`.

- `Byrne Storyboards/`: the storyboard the film was built from, with its source.
- `Euclid_Lean/`: the Lean 4 companion file, `Book5/Defs.lean`.
