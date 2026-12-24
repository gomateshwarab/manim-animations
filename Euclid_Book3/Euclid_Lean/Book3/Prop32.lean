-- Film: III.32 Tangent-Chord Angle Equals Alternate Segment Angle.mp4   (scene III32 in III32.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Book I results the proof will need (a separate Lean project, so not imported): I.32
import SystemE
import Book3.PropDefs
import Book3.Prop19
import Book3.Prop22
import Book3.Prop31

namespace Elements.Book3

theorem proposition_32 : ∀ (b d f a c : Point) (EF BD : Line) (α : Circle),
  touchesAt EF α b ∧ distinctPointsOnLine b f EF ∧ chord b d BD α ∧ a.onCircle α ∧ c.onCircle α ∧
  a.opposingSides f BD ∧ c.sameSide f BD →
  ∠ d:b:f = ∠ b:a:d ∧ ∠ d:b:f + ∠ d:c:b = ∟ + ∟ :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Draw the diameter from b; the angle at d is right (III.31).
  -- Take the common angle away. The other side follows by III.22.
  sorry

end Elements.Book3
