# Euclid_Lean (Book V)

`Book5/Defs.lean` is the companion file of `V.0a The 4 Definitions and 3 Axioms.mp4`. Everything in it is proved, and it
was compiled with Lean 4.19.0. `INDEX.csv` lists the theorems.

Unlike Books I to IV it does not use System E, which speaks of points, lines and circles. Book V speaks of magnitudes of
any kind, so the file starts from a short list of their properties (the class `Magnitude`: they add, they compare, adding
makes them greater). It needs neither Mathlib nor the SMT solvers. Build it with `lake build`.

- Defs I–II are shown to be one fact read from its two ends; Def. IV goes both ways.
- Axioms I–III are proved from the list, Axiom III from Axioms I and II.
- The film's main numbers and wrong turns 1 and 3 are checked. Wrong turn 2 (a line against an area) cannot be stated,
  since the two are different types.

A proof here covers the statements, not the film's captions or figures.
GitHub Actions builds it on every push that changes its Lean files (`.github/workflows/euclid-lean.yml`, job `Build Book5`).
