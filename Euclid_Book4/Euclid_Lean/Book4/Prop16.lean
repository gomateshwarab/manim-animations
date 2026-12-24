-- Film: IV.16 Inscribe a Regular 15-gon in a Circle.mp4   (scene IV16FifteenGon in IV16.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: III.27, III.28, III.29, III.30, IV.1, IV.2, IV.11
-- Plan, following the film's steps:
--   Triangle (IV.2) and pentagon (IV.11) from one corner; difference of arcs (1/15, or half of
--   2/15 by III.30); fit in (IV.1).
import SystemE
import Book4.Defs

namespace Elements.Book4
open Elements.Book3

theorem proposition_16 : ∀ α : Circle, ∃ v : Fin 15 → Point, isRegular 15 v ∧ ∀ i, (v i).onCircle α :=
by
  sorry

end Elements.Book4
