-- Film: III.25 Completing a Circle from Its Segment.mp4   (scene III25 in III25.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: NOT YET COMPILED
-- Note: The given segment enters through three of its points.
import SystemE
import Book3.PropDefs
import Book3.Prop01
import Book3.Prop09

namespace Elements.Book3

theorem proposition_25 : ∀ (a b c : Point) (AB BC CA : Line),
  formTriangle a b c AB BC CA →
  ∃ (e : Point) (α : Circle), e.isCentre α ∧ a.onCircle α ∧ b.onCircle α ∧ c.onCircle α :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Halve two chords at right angles; each bisector holds the centre (III.1).
  -- Their meeting point is the centre.
  sorry

end Elements.Book3
