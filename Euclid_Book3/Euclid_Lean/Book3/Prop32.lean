-- Film: III.32 Tangent-Chord Angle Equals Alternate Segment Angle.mp4   (scene III32 in III32.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

/-- The angle on the other side of the chord from `f`. -/
theorem tangent_alternate (B : BookI) {o b d f a : Point} {EF BD : Line} {α : Circle} (ho : o.isCentre α)
    (ht : touchesAt EF α b) (hf : f.onLine EF) (hfb : f ≠ b) (h : chord b d BD α) (ha : a.onCircle α)
    (hs : a.opposingSides f BD) : ∠ d:b:f = ∠ b:a:d := by
  rcases tangent_chord B ho ht hf hfb h with ⟨s, p⟩ | ⟨s, p⟩ | ⟨s, p⟩ <;>
  rcases inscribed B ho h ha hs.1 with ⟨s', p', q'⟩ | ⟨s', p'⟩ | ⟨s', p', q'⟩
  · exact absurd s (same_side_not_on_line o a BD (same_side_symm a o BD s'))
  · linarith
  · exact absurd s s'.2.1
  · linarith
  · exact absurd s' s.1
  · rcases same_side_pigeon_hole a f o BD ⟨hs.1, hs.2.1, s.1⟩ with k | k | k
    · exact absurd k hs.2.2
    · exact absurd k s'.2.2
    · exact absurd (same_side_symm f o BD k) s.2.2
  · exact absurd (same_side_trans o a f BD ⟨same_side_symm a o BD s', s⟩) hs.2.2
  · exact absurd s' (same_side_not_on_line o f BD s)
  · linarith

/-- The angle on the same side of the chord as `f`. -/
theorem tangent_adjacent (B : BookI) {o b d f c : Point} {EF BD : Line} {α : Circle} (ho : o.isCentre α)
    (ht : touchesAt EF α b) (hf : f.onLine EF) (hfb : f ≠ b) (h : chord b d BD α) (hc : c.onCircle α)
    (hs : c.sameSide f BD) : ∠ d:b:f + ∠ d:c:b = ∟ + ∟ := by
  have cn := same_side_not_on_line c f BD hs
  have e := ac (fun k => cn (k ▸ h.1.1) : b ≠ c) (fun k => cn (k ▸ h.1.2.1) : d ≠ c)
  rcases tangent_chord B ho ht hf hfb h with ⟨s, p⟩ | ⟨s, p⟩ | ⟨s, p⟩ <;>
  rcases inscribed B ho h hc cn with ⟨s', p', q'⟩ | ⟨s', p'⟩ | ⟨s', p', q'⟩
  · exact absurd s (same_side_not_on_line o c BD (same_side_symm c o BD s'))
  · linarith
  · exact absurd s s'.2.1
  · exact absurd (same_side_trans c o f BD ⟨s', hs⟩) s.2.2
  · exact absurd s' s.1
  · linarith
  · linarith
  · exact absurd s' (same_side_not_on_line o f BD s)
  · exact absurd (same_side_trans f c o BD ⟨same_side_symm c f BD hs, same_side_symm o f BD s⟩) s'.2.2

theorem proposition_32 (B : BookI) : ∀ (b d f a c : Point) (EF BD : Line) (α : Circle),
  hasCentre α ∧ touchesAt EF α b ∧ distinctPointsOnLine b f EF ∧ chord b d BD α ∧ a.onCircle α ∧ c.onCircle α ∧
  a.opposingSides f BD ∧ c.sameSide f BD →
  ∠ d:b:f = ∠ b:a:d ∧ ∠ d:b:f + ∠ d:c:b = ∟ + ∟ := by
  rintro b d f a c EF BD α ⟨⟨o, ho⟩, ht, ⟨_, f1, bf⟩, h, ha, hc, s1, s2⟩
  exact ⟨tangent_alternate B ho ht f1 bf.symm h ha s1, tangent_adjacent B ho ht f1 bf.symm h hc s2⟩

end Elements.Book3
