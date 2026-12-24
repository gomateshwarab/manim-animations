-- Film: III.21 Angles in the Same Segment Are Equal.mp4   (scene III21 in III21.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_21 (B : BookI) : ∀ (a e b d : Point) (BD : Line) (α : Circle),
  hasCentre α ∧ chord b d BD α ∧ a.onCircle α ∧ e.onCircle α ∧ a.sameSide e BD →
  ∠ b:a:d = ∠ b:e:d := by
  rintro a e b d BD α ⟨⟨o, ho⟩, h, ha, he, hs⟩
  have hs' := same_side_symm a e BD hs
  -- each angle is half the angle at the centre, or right, or the supplement of a half
  rcases inscribed B ho h ha (same_side_not_on_line a e BD hs) with ⟨s, p, q⟩ | ⟨s, p⟩ | ⟨s, p, q⟩ <;>
  rcases inscribed B ho h he (same_side_not_on_line e a BD hs') with ⟨s', p', q'⟩ | ⟨s', p'⟩ | ⟨s', p', q'⟩
  · linarith
  · exact absurd s' (same_side_not_on_line o a BD (same_side_symm a o BD s))
  · exact absurd (same_side_trans a e o BD ⟨hs, s⟩) s'.2.2
  · exact absurd s (same_side_not_on_line o e BD (same_side_symm e o BD s'))
  · linarith
  · exact absurd s s'.2.1
  · exact absurd (same_side_trans e a o BD ⟨hs', s'⟩) s.2.2
  · exact absurd s' s.2.1
  · linarith

end Elements.Book3
