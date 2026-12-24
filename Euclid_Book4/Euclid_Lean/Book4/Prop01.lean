-- Film: IV.1 Fit a Given Line in a Circle.mp4   (scene IV1FitLine in IV1.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.3, III.1
-- Plan, following the film's steps:
--   Diameter a b. If it equals d e, done. Otherwise cut off the length (I.3), draw the circle
--   about a, and take a crossing. Side condition System E asks for and Euclid does not prove: the
--   two circles meet.
import SystemE
import Book4.Defs

namespace Elements.Book4

theorem proposition_1 : ∀ (a b o d e : Point) (α : Circle),
  o.isCentre α ∧ a.onCircle α ∧ b.onCircle α ∧ between a o b ∧ d ≠ e ∧ |(d─e)| ≤ |(a─b)| →
  ∃ c c' : Point, c.onCircle α ∧ c'.onCircle α ∧ |(c─c')| = |(d─e)| :=
by
  sorry

end Elements.Book4
