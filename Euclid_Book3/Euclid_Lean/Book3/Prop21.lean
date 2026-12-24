-- Film: III.21 Angles in the Same Segment Are Equal.mp4   (scene III21 in III21.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED
import SystemE
import Book3.PropDefs
import Book3.Prop20

namespace Elements.Book3

theorem proposition_21 : ∀ (a e b d : Point) (BD : Line) (α : Circle),
  chord b d BD α ∧ a.onCircle α ∧ e.onCircle α ∧ a.sameSide e BD →
  ∠ b:a:d = ∠ b:e:d :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Segment greater than a semicircle: both are halves of the angle at the centre (III.20).
  -- Otherwise split each angle by a diameter, as Byrne does, and add.
  sorry

end Elements.Book3
