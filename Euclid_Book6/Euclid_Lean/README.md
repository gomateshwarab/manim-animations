# Euclid_Lean (Book VI, Definitions)

`Book6/Defs.lean` is the companion file of `VI.0a The 4 Definitions.mp4`. Everything in it is proved, and it was compiled
with Lean 4.19.0. `INDEX.csv` lists the theorems. It is plain Lean: no Mathlib, no System E, no solvers. Build it with
`lake build`. If the Book VI propositions use a System E project, add `Book6/Defs.lean` to that one.

- Def. 1: similarity goes both ways; a figure enlarged any whole number of times is similar to itself.
- Def. 2: reciprocal sides mean equal rectangles; sides both proportional and reciprocal must be equal.
- Def. 3: no whole-number cut of a whole-number line is ever in extreme and mean ratio.
- Def. 4: the altitude is the shortest line from the vertex to the base or the base produced.
- The film's figures and its three wrong turns are checked in numbers.

Not covered: the exact (irrational) cut of Def. 3, which is only placed between 6.180 and 6.181.
A proof here covers the statements, not the film's captions or figures.
GitHub Actions builds it on every push that changes its Lean files (`.github/workflows/euclid-lean.yml`, job `Build Book6`).
