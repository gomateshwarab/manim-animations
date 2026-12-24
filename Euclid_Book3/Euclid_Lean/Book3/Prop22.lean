-- Film: III.22 Opposite Angles of Cyclic Quadrilateral Are Supplementary.mp4   (scene III22 in III22.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Book I results the proof will need (a separate Lean project, so not imported): I.32
import SystemE
import Book3.PropDefs
import Book3.Prop21

namespace Elements.Book3

theorem proposition_22 : ∀ (a b c d : Point) (AC BD : Line) (α : Circle),
  a.onCircle α ∧ c.onCircle α ∧ chord a c AC α ∧ chord b d BD α ∧
  b.opposingSides d AC ∧ a.opposingSides c BD →
  ∠ d:a:b + ∠ b:c:d = ∟ + ∟ ∧ ∠ a:b:c + ∠ c:d:a = ∟ + ∟ :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Join the diagonals. Angles in the same segment are equal (III.21).
  -- Add the angle at c and use I.32 on one triangle.
  sorry

end Elements.Book3
