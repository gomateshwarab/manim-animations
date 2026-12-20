# Byrne storyboards — Book II, Definitions and Propositions 1–14

`Euclid Book II 1-5 Byrne storyboards.html` is the frame-by-frame storyboard the five Book II films were built from:
each frame's figure in Byrne's colours, what is drawn, the caption, Byrne's coloured equation, and a note
comparing the step with Joyce's edition. It ends with the small-number checks for all five propositions.
Open it in a browser.

`source/` regenerates the page: `cd source && python3 build.py`. `props.py` builds every figure from
coordinates and checks each area, length and wrong-turn value (43 checks) before writing the page.

Where the films differ from the storyboard: wrong-turn crosses sit beside the value in the right column
(not on the figure), shapes are highlighted in their own colours, construction lines stay above highlighted
pieces, and the II.1 figure is drawn larger.

## Propositions 6–10

`Euclid Book II 6-10 Byrne storyboards.html` is the storyboard for II.6–II.10 (99 frames), with the same
parts, plus a Byrne-versus-Joyce citation table for each proposition. `source/6-10/` regenerates it:
`cd "source/6-10" && python3 build.py`. `verify.py` checks every identity and number with sympy (68 checks),
and the build checks each figure and caption (126 checks) before writing the page.

Where Byrne and Joyce differ: Byrne proves II.8 with II.4 and II.7, while Joyce's text uses an eight-piece
gnomon (shown as an extra frame); Joyce's II.10 needs Postulate 5 for the meeting point G, which Byrne skips.

Where the films differ from this storyboard: captions name lines by colour (letters stay off), wrong-turn
crosses sit beside the value in the right column, a few construction lines in II.9 and II.10 are black so
that one colour always means one length, and II.10's title card is scaled to fit its long enunciation.

## Propositions 11–14

`Euclid Book II 11-14 Byrne storyboards.html` is the storyboard for II.11–II.14 (75 frames), with a Byrne-versus-Joyce
citation table for each proposition. `source/11-14/` regenerates it: `cd "source/11-14" && python3 build.py`
(needs sympy). `verify.py` checks every identity and every number on the page (44 checks) before it is written.

Where Byrne and Joyce differ: Joyce cites I.47 in II.11 and I.12 for the perpendiculars in II.12 and II.13, which
Byrne leaves out; Joyce's II.13 covers only the perpendicular falling inside, while Byrne adds the outside case;
Byrne cites Post. 3 for the semicircle in II.14, and Joyce cites I.3 for EF = ED.

Where the films differ from this storyboard: captions name lines by colour (letters stay off); II.11's third wrong
turn shows only the cut, so the swung point stays clear of the badge; lines sit above the coloured pieces in II.11;
II.14's figure sits under the rectangle, and the closing square is drawn beside the rectangle.

## The 2 Definitions

`Euclid Book II Definitions Byrne storyboard.html` is the storyboard for Book II's two definitions (31 frames), laid out
on the lines of the Book I film `I.0a The 35 Definitions`, with a Byrne-versus-Joyce table. `source/defs/` regenerates it:
`cd "source/defs" && python3 build.py` (needs sympy). `verify.py` checks every number on the page (28 checks).

Byrne's wording is on screen, as in the Book I definitions film. Where Byrne and Joyce differ: Byrne's Def. I names the
rectangle by any two adjacent sides and adds the square (black · black = black²); Joyce speaks of the two lines containing
the right angle. In Def. II Byrne says "diagonal" where Joyce says "diameter". Neither cites I.31 or I.43; the film tags them.

Where the film differs from this storyboard: the parallelogram is cut by the theme's recorded I.31 construction and every
number is computed from it; the moving-check table fills one row per stop.
