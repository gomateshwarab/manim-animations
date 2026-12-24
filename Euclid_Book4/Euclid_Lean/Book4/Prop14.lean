-- Film: IV.14 Circumscribe a Circle About a Regular Pentagon.mp4   (scene IV14CircleAboutPentagon in IV14.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.4, I.6, I.9, IV.13
-- Plan, following the film's steps:
--   Bisect two corners (I.9), equal lines (I.6), then as in IV.13 (I.4).
import SystemE
import Book4.Defs

namespace Elements.Book4
open Elements.Book3

theorem proposition_14 : ∀ v : Fin 5 → Point, isRegular 5 v → ∃ α : Circle, ∀ i, (v i).onCircle α :=
by
  sorry

end Elements.Book4
