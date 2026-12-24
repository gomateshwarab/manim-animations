-- Film: III.20 Central Angle Is Twice the Inscribed Angle.mp4   (scene III20 in III20.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: The side condition keeps the angle at the centre below two right angles, as Euclid's figure does. System E has no greater angles.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_20 (B : BookI) : ∀ (e a b c : Point) (BC : Line) (α : Circle),
  e.isCentre α ∧ a.onCircle α ∧ chord b c BC α ∧ a.sameSide e BC →
  ∠ b:e:c = ∠ b:a:c + ∠ b:a:c := by
  rintro e a b c BC α ⟨he, ha, h, hs⟩
  exact central_same B he h ha hs

end Elements.Book3
