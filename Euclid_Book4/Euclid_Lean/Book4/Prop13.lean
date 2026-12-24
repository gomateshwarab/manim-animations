-- Film: IV.13 Inscribe a Circle in a Regular Pentagon.mp4   (scene IV13CircleInPentagon in IV13.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.4, I.9, I.12, I.26, III.16
-- Plan, following the film's steps:
--   Bisect two corners (I.9), I.4 round the figure, perpendiculars (I.12, I.26), contact
--   (III.16).
import SystemE
import Book4.Defs

namespace Elements.Book4
open Elements.Book3

theorem proposition_13 : ∀ v : Fin 5 → Point, isRegular 5 v →
  ∃ α : Circle, ∀ (i : Fin 5) (L : Line), distinctPointsOnLine (v i) (v (i + 1)) L → touches L α :=
by
  sorry

end Elements.Book4
