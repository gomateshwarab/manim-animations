-- Film: IV.12 Circumscribe a Regular Pentagon About a Circle.mp4   (scene IV12CircumscribePentagon in IV12.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.8, I.26, I.47, III.1, III.17, III.18, III.27, IV.11
-- Plan, following the film's steps:
--   Tangents at the corners of the inscribed pentagon (IV.11, III.17); then III.18, I.47, I.8,
--   III.27, I.26.
import SystemE
import Book4.Defs

namespace Elements.Book4
open Elements.Book3

theorem proposition_12 : ∀ α : Circle, ∃ v : Fin 5 → Point, isRegular 5 v ∧
  ∀ (i : Fin 5) (L : Line), distinctPointsOnLine (v i) (v (i + 1)) L → touches L α :=
by
  sorry

end Elements.Book4
