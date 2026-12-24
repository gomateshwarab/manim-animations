-- Film: IV.7 Circumscribe a Square About a Circle.mp4   (scene IV7CircumscribeSquare in IV7.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.11, I.28, I.30, I.34, III.1, III.17, III.18
-- Plan, following the film's steps:
--   Tangents at the ends of two diameters at right angles (III.17); right angles (III.18);
--   parallels (I.28); parallelograms (I.34).
import SystemE
import Book4.Defs

namespace Elements.Book4
open Elements.Book3

theorem proposition_7 : ∀ α : Circle, ∃ (a b c d : Point) (AB BC CD DA : Line), isSquare a b c d ∧
  distinctPointsOnLine a b AB ∧ distinctPointsOnLine b c BC ∧ distinctPointsOnLine c d CD ∧
  distinctPointsOnLine d a DA ∧ touches AB α ∧ touches BC α ∧ touches CD α ∧ touches DA α :=
by
  sorry

end Elements.Book4
