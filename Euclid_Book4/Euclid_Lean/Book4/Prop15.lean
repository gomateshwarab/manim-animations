-- Film: IV.15 Inscribe a Regular Hexagon in a Circle.mp4   (scene IV15Hexagon in IV15.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.5, I.13, I.15, I.32, III.1, III.26, III.27, III.29
-- Plan, following the film's steps:
--   Second circle from the end of a diameter; equal-sided triangles (I.5, I.32), straight line
--   (I.13), opposite angles (I.15), arcs and chords (III.26, III.29). The last clause is the
--   corollary: side = radius.
import SystemE
import Book4.Defs

namespace Elements.Book4
open Elements.Book3

theorem proposition_15 : ∀ (o : Point) (α : Circle), o.isCentre α →
  ∃ v : Fin 6 → Point, isRegular 6 v ∧ (∀ i, (v i).onCircle α) ∧
    |((v 0)─(v 1))| = |(o─(v 0))| :=
by
  sorry

end Elements.Book4
