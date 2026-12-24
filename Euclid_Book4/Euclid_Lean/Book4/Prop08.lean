-- Film: IV.8 Inscribe a Circle in a Square.mp4   (scene IV8CircleInSquare in IV8.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.10, I.31, I.34, III.16
-- Plan, following the film's steps:
--   Halve two sides (I.10), parallels (I.31), parallelograms (I.34), contact (III.16).
import SystemE
import Book4.Defs

namespace Elements.Book4
open Elements.Book3

theorem proposition_8 : ∀ (a b c d : Point) (AB BC CD DA : Line), isSquare a b c d ∧
  distinctPointsOnLine a b AB ∧ distinctPointsOnLine b c BC ∧ distinctPointsOnLine c d CD ∧
  distinctPointsOnLine d a DA →
  ∃ α : Circle, touches AB α ∧ touches BC α ∧ touches CD α ∧ touches DA α :=
by
  sorry

end Elements.Book4
