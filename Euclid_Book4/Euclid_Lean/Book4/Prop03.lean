-- Film: IV.3 Circumscribe a Similar Triangle About a Circle.mp4   (scene IV3CircumscribeTriangle in IV3.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.13, I.23, I.32, III.17, III.18
-- Plan, following the film's steps:
--   Copy the outside angles at the centre (I.23), tangents (III.17), right angles (III.18),
--   four-sided figure (I.32), straight line (I.13). The same-side clauses say the circle is
--   inside, which Euclid takes from the picture.
import SystemE
import Book4.Defs

namespace Elements.Book4

theorem proposition_3 : ∀ (d e f o : Point) (DE EF FD : Line) (α : Circle), formTriangle d e f DE EF FD ∧ o.isCentre α →
  ∃ (l m n : Point) (LM MN NL : Line), formTriangle l m n LM MN NL ∧
    touches LM α ∧ touches MN α ∧ touches NL α ∧
    o.sameSide l MN ∧ o.sameSide m NL ∧ o.sameSide n LM ∧
    ∠ m:l:n = ∠ e:d:f ∧ ∠ l:m:n = ∠ d:e:f ∧ ∠ l:n:m = ∠ d:f:e :=
by
  sorry

end Elements.Book4
