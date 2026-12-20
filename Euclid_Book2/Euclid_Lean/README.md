# Euclid_Lean

Lean 4 companion files for the Byrne-style Euclid films.

- `SystemE/` — from **LeanEuclid** (github.com/loganrjmurphy/LeanEuclid; Murphy, Yang et al., ICML 2024; MIT licence),
  System E (Avigad, Dean & Mumma 2009), Lean 4.19.0, Mathlib v4.19.0.
  Book I's files are in `Euclid_Book1/Euclid_Lean`.
- `UniGeo/Relations.lean` — from LeanEuclid; SystemE's SMT translator imports it.
- `Book2/` — Book II, written for this series on the same `SystemE` library. See `INDEX.csv`.

## Book II in System E

Euclid's "rectangle contained by x and y" is written |x| · |y|. This is what SystemE's axiom `rectangle_area`
says: the area of a right-angled parallelogram is the product of its sides. Each Book II theorem is stated in
this length form, and proved from `between_if` (lengths add along a line) and `ring`. That proves the
statement; it does not formalise Euclid's dissection of the figure, which the films show.

II.11–II.14 use right triangles. Book I (with `proposition_47`) is a separate Lake project in `Euclid_Book1/Euclid_Lean`,
so each right triangle enters as a named hypothesis `h47…` stating I.47 for it, and the proofs use `linear_combination`.
II.13 has two theorems: `proposition_13` (perpendicular inside, Joyce's case) and `proposition_13'` (outside, Byrne's
second figure). II.14 takes the figure-to-rectangle step (I.45) as the hypothesis `area = |be| * |ed|`.

`Defs.lean` (Book II's definitions): `definition_1` restates `rectangle_area` in Euclid's words and `definition_1_square`
adds Byrne's square case; `definition_2` defines the gnomon as the whole less the corner piece it wraps and shows it is the
other piece plus both complements, with the film's numbers (`definition_2_film`, `definition_2_moving`). The complements'
equality is I.43, not in this project.

II.5 gives its configuration as `between a c d ∧ between c d b ∧ |ac| = |cb|` (C the midpoint, D between C and B).

## Build

    lake exe cache get
    lake build Book2

Or open `compile_euclid.ipynb` in Colab. The repo's `.github/workflows/euclid-lean.yml` builds it on every push.
