-- Film: IV.6 Inscribe a Square in a Circle.mp4   (scene IV6InscribeSquare in IV6.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: the statement is compiled with Lean 4.19.0 on 2026-12-25 (GitHub Actions, workflow euclid-lean.yml, run 51647164606); the proof is not written.
-- Uses: I.4, I.11, III.1, III.31
-- Plan, following the film's steps:
--   Two diameters at right angles (III.1, I.11); equal sides (I.4); angles in semicircles
--   (III.31).
import SystemE
import Book4.Defs

namespace Elements.Book4
open Elements.Book3

theorem proposition_6 : ∀ α : Circle, ∃ a b c d : Point,
  a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧ d.onCircle α ∧ isSquare a b c d :=
by
  sorry

end Elements.Book4
