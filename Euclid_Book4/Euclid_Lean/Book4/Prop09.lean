-- Film: IV.9 Circumscribe a Circle About a Square.mp4   (scene IV9CircleAboutSquare in IV9.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 24 Dec 2026 (GitHub Actions, workflow euclid-lean.yml, run 51655439785)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `Book3/FromBookI.lean`.
-- Note: The film halves the corners (I.8, I.6). Here the right angles at two opposite corners stand on the diagonal as
-- Note:       diameter (III.31), so its middle is the centre.
import SystemE
import Book4.Shapes
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem proposition_9 (B : BookI) : ∀ a b c d : Point, isSquare a b c d →
    ∃ α : Circle, a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧ d.onCircle α := by
  intro a b c d h
  obtain ⟨_, α, _, ha, hb, hc, hd, _⟩ := square_centre B h
  exact ⟨α, ha, hb, hc, hd⟩

end Elements.Book4
