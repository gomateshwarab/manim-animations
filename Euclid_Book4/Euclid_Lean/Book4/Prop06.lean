-- Film: IV.6 Inscribe a Square in a Circle.mp4   (scene IV6InscribeSquare in IV6.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.4, I.11, III.1, III.31
-- Plan, following the film's steps:
--   Two diameters at right angles (III.1, I.11); equal sides (I.4); angles in semicircles
--   (III.31).
import SystemE
import Book4.Defs

namespace Elements.Book4
open Elements.Book3

theorem proposition_6 : ∀ α : Circle, ∃ a b c d : Point,
  a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧ d.onCircle α ∧ isSquare a b c d :=
by
  sorry

end Elements.Book4
