-- Film: III.35 Intersecting Chords Have Equal Rectangles.mp4   (scene III35 in III35.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Note: Rectangles are stated as products of lengths. II.5 is then algebra.
-- Book I results the proof will need (a separate Lean project, so not imported): I.47
import SystemE
import Book3.PropDefs
import Book3.Prop03

namespace Elements.Book3

theorem proposition_35 : ∀ (a b c d e : Point) (AC BD : Line) (α : Circle),
  chord a c AC α ∧ chord b d BD α ∧ AC ≠ BD ∧ between a e c ∧ between b e d →
  |(a─e)| * |(e─c)| = |(d─e)| * |(e─b)| :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Halve each chord by a perpendicular from the centre (III.3).
  -- II.5, then I.47 twice; both rectangles equal the radius squared less |(f─e)| squared.
  sorry

end Elements.Book3
