# Euclid_Lean

Lean 4 companion files for the Byrne-style Euclid films.

- `SystemE/`, `Book/` — from **LeanEuclid** (github.com/loganrjmurphy/LeanEuclid; Murphy, Yang et al., ICML 2024; MIT licence),
  System E (Avigad, Dean & Mumma 2009), Lean 4.19.0, Mathlib v4.19.0. Book I proofs unchanged.
- `UniGeo/Relations.lean` — from LeanEuclid; SystemE's SMT translator imports it.
- `Book2/` — Book II, written for this series on the same `SystemE` library. See `INDEX.csv`.

## Book II in System E

Euclid's "rectangle contained by x and y" is written |x| · |y|. This is what SystemE's axiom `rectangle_area`
says: the area of a right-angled parallelogram is the product of its sides. Each Book II theorem is stated in
this length form, and proved from `between_if` (lengths add along a line) and `ring`. That proves the
statement; it does not formalise Euclid's dissection of the figure, which the films show.

II.5 gives its configuration as `between a c d ∧ between c d b ∧ |ac| = |cb|` (C the midpoint, D between C and B).

## Build

    lake exe cache get
    lake build Book2
    lake build Book      # needs z3, cvc5 and smt-portfolio==1.0.0 for euclid_finish

Or open `compile_euclid.ipynb` in Colab. `.github/workflows/lean.yml` builds both on every push.
