-- Film: III.31 Angle in a Semicircle Is Right.mp4   (scene III31 in III31.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_31 (B : BookI) : ∀ (e a b c : Point) (BC : Line) (α : Circle),
  e.isCentre α ∧ chord b c BC α ∧ a.onCircle α ∧ ¬(a.onLine BC) →
  (e.onLine BC → ∠ b:a:c = ∟) ∧
  (a.sameSide e BC → ∠ b:a:c < ∟) ∧
  (a.opposingSides e BC → ∠ b:a:c > ∟) := by
  rintro e a b c BC α ⟨he, h, ha, hn⟩
  refine ⟨central_on B he h ha hn, fun s => ?_, fun s => ?_⟩ <;>
  rcases inscribed B he h ha hn with ⟨s', _, q⟩ | ⟨s', _⟩ | ⟨s', _, q⟩
  · exact q
  · exact absurd s' (same_side_not_on_line e a BC (same_side_symm a e BC s))
  · exact absurd s s'.2.2
  · exact absurd s' s.2.2
  · exact absurd s' s.2.1
  · exact q

end Elements.Book3
