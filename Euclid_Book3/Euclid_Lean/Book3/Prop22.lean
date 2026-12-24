-- Film: III.22 Opposite Angles of Cyclic Quadrilateral Are Supplementary.mp4   (scene III22 in III22.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

/-- Angles on opposite sides of a chord make two right angles. -/
theorem opposite_sum (B : BookI) {a b c d : Point} {BD : Line} {α : Circle} (hα : hasCentre α) (h : chord b d BD α)
    (ha : a.onCircle α) (hc : c.onCircle α) (hs : a.opposingSides c BD) : ∠ b:a:d + ∠ b:c:d = ∟ + ∟ := by
  obtain ⟨o, ho⟩ := hα
  rcases inscribed B ho h ha hs.1 with ⟨s, p, q⟩ | ⟨s, p⟩ | ⟨s, p, q⟩ <;>
  rcases inscribed B ho h hc hs.2.1 with ⟨s', p', q'⟩ | ⟨s', p'⟩ | ⟨s', p', q'⟩
  · exact absurd (same_side_trans o a c BD ⟨same_side_symm a o BD s, same_side_symm c o BD s'⟩) hs.2.2
  · exact absurd s' (same_side_not_on_line o a BD (same_side_symm a o BD s))
  · linarith
  · exact absurd s (same_side_not_on_line o c BD (same_side_symm c o BD s'))
  · linarith
  · exact absurd s s'.2.1
  · linarith
  · exact absurd s' s.2.1
  · rcases same_side_pigeon_hole a c o BD ⟨hs.1, hs.2.1, s.2.1⟩ with k | k | k
    · exact absurd k hs.2.2
    · exact absurd k s.2.2
    · exact absurd k s'.2.2

theorem proposition_22 (B : BookI) : ∀ (a b c d : Point) (AC BD : Line) (α : Circle),
  hasCentre α ∧ a.onCircle α ∧ c.onCircle α ∧ chord a c AC α ∧ chord b d BD α ∧
  b.opposingSides d AC ∧ a.opposingSides c BD →
  ∠ d:a:b + ∠ b:c:d = ∟ + ∟ ∧ ∠ a:b:c + ∠ c:d:a = ∟ + ∟ := by
  rintro a b c d AC BD α ⟨ho, ha, hc, h1, h2, s1, s2⟩
  have k1 := opposite_sum B ho h2 ha hc s2
  have k2 := opposite_sum B ho h1 h2.2.1 h2.2.2 s1
  have n1 : a ≠ b := fun e => s2.1 (e ▸ h2.1.1)
  have n2 : d ≠ a := fun e => s2.1 (e ▸ h2.1.2.1)
  have n3 : c ≠ d := fun e => s2.2.1 (e ▸ h2.1.2.1)
  exact ⟨by linarith [ac n2 n1.symm], by linarith [ac n3 n2.symm]⟩

end Elements.Book3
