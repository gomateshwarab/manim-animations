-- Film: IV.5 Circumscribe a Circle About a Triangle.mp4   (scene IV5Circumcircle in IV5.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.4, I.10, I.11
-- Plan, following the film's steps:
--   Halve two sides (I.10), perpendiculars (I.11), equal lines (I.4). Not proved by Euclid: the
--   two perpendiculars meet.
import SystemE
import Book4.Defs

namespace Elements.Book4

theorem proposition_5 : ∀ (a b c : Point) (AB BC CA : Line), formTriangle a b c AB BC CA →
  ∃ α : Circle, a.onCircle α ∧ b.onCircle α ∧ c.onCircle α :=
by
  sorry

end Elements.Book4
