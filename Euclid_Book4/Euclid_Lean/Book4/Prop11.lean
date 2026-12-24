-- Film: IV.11 Inscribe a Regular Pentagon in a Circle.mp4   (scene IV11InscribePentagon in IV11.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.9, III.26, III.27, III.29, IV.2, IV.10
-- Plan, following the film's steps:
--   Triangle of IV.10 inscribed (IV.2), base angles bisected (I.9), arcs (III.26), chords
--   (III.29), angles (III.27).
import SystemE
import Book4.Defs

namespace Elements.Book4
open Elements.Book3

theorem proposition_11 : ∀ α : Circle, ∃ v : Fin 5 → Point, isRegular 5 v ∧ ∀ i, (v i).onCircle α :=
by
  sorry

end Elements.Book4
