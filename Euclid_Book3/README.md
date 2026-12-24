# Euclid's Elements, Book III, Definitions

Films in Oliver Byrne's colours (1080p, 60 fps), built on `Oliver_Byrne_theme.py`.

| Film | Scene |
|---|---|
| III.0a The 12 Definitions.mp4 | `III0TheTwelveDefinitions` (`III0_definitions.py`) |

The definitions film follows the Book II film `II.0a The 2 Definitions`: title, a one-circle hook, an act bar
(Circles · Distance · Segments · Sectors), Byrne's wording on screen, three wrong turns spread through the film
(a tilted line through the touching point, a slanted line used as distance, equal bases taken for similar segments),
a moving check (the angle in a segment stays 53.13° round the arc), a small-number panel, a recap, and a
"Definitions I–XII" end card (no Q.E.D., as in the Book I and Book II definitions films). Every step holds 5 s.

Byrne gives 12 definitions; Joyce gives 11. Def. 12 (concentric circles) is Byrne's only, and the film says so.
Later results shown on the cards are tagged as previews: III.14, III.15, III.20, III.21.

`book3_common.py` is a copy of `Euclid_Book2/book2_common.py` with the scene class renamed `BookIIIScene`.
Libre Caslon was not installed when the film was rendered; the theme used TeX Gyre Pagella.

Render: `manim -qh III0_definitions.py III0TheTwelveDefinitions -o "III.0a The 12 Definitions"`.
Caption check: `python caption_check.py III0_definitions.py III0TheTwelveDefinitions`.

- `Byrne Storyboards/`: the storyboard the film was built from, with its source.
- `Euclid_Lean/`: the Lean 4 companion files, `Book3/Defs.lean` and `Prop01.lean` to `Prop37.lean` (System E,
  LeanEuclid's library). III.1 to III.6 are proved; III.7 to III.37 are statements only so far.
