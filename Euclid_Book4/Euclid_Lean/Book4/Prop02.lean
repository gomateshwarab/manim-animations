-- Film: IV.2 Inscribe a Similar Triangle in a Circle.mp4   (scene IV2InscribeTriangle in IV2.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.23, I.32, III.17, III.32
-- Plan, following the film's steps:
--   Tangent at a (III.17); copy two angles, one on each side (I.23); alternate segments (III.32);
--   third angle (I.32).
import SystemE
import Book4.Defs

namespace Elements.Book4

theorem proposition_2 : ∀ (d e f : Point) (DE EF FD : Line) (α : Circle), formTriangle d e f DE EF FD →
  ∃ (a b c : Point) (AB BC CA : Line), formTriangle a b c AB BC CA ∧
    a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧
    ∠ b:a:c = ∠ e:d:f ∧ ∠ a:b:c = ∠ d:e:f ∧ ∠ a:c:b = ∠ d:f:e :=
by
  sorry

end Elements.Book4
