-- Film: IV.9 Circumscribe a Circle About a Square.mp4   (scene IV9CircleAboutSquare in IV9.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: the statement is compiled with Lean 4.19.0 on 2026-12-25 (GitHub Actions, workflow euclid-lean.yml, run 51647164606); the proof is not written.
-- Uses: I.6, I.8
-- Plan, following the film's steps:
--   Diagonals; corners halved (I.8); equal lines (I.6).
import SystemE
import Book4.Defs

namespace Elements.Book4
open Elements.Book3

theorem proposition_9 : ∀ a b c d : Point, isSquare a b c d →
  ∃ α : Circle, a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧ d.onCircle α :=
by
  sorry

end Elements.Book4
