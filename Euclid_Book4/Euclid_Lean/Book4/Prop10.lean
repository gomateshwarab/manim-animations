-- Film: IV.10 Isosceles Triangle Base Angles Twice the Apex.mp4   (scene IV10GoldenTriangle in IV10.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.5, I.6, I.32, II.11, III.32, III.37, IV.1, IV.5
-- Plan, following the film's steps:
--   Cut a line (II.11), fit in the base (IV.1), circle about the left triangle (IV.5), tangent
--   (III.37), alternate segment (III.32), then I.32, I.5, I.6.
import SystemE
import Book4.Defs

namespace Elements.Book4
open Elements.Book3

theorem proposition_10 : ∃ (a b d : Point) (AB BD DA : Line), formTriangle a b d AB BD DA ∧ |(a─b)| = |(a─d)| ∧
  ∠ a:b:d = ∠ b:a:d + ∠ b:a:d ∧ ∠ a:d:b = ∠ b:a:d + ∠ b:a:d :=
by
  sorry

end Elements.Book4
