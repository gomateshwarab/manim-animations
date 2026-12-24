-- Film: IV.4 Inscribe a Circle in a Triangle.mp4   (scene IV4Incircle in IV4.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED against SystemE and Mathlib (the Mathlib cache download is blocked in the workspace).
--         The statement type-checks in Lean 4.19.0 against stand-in definitions (CheckStatements.lean).
-- Uses: I.9, I.12, I.26, III.16
-- Plan, following the film's steps:
--   Bisect two angles (I.9); perpendiculars (I.12); equal by I.26; contact by III.16. Not proved
--   by Euclid: the two bisectors meet.
import SystemE
import Book4.Defs

namespace Elements.Book4

theorem proposition_4 : ∀ (a b c : Point) (AB BC CA : Line), formTriangle a b c AB BC CA →
  ∃ (o : Point) (α : Circle), o.isCentre α ∧ touches AB α ∧ touches BC α ∧ touches CA α ∧
    o.sameSide a BC ∧ o.sameSide b CA ∧ o.sameSide c AB :=
by
  sorry

end Elements.Book4
