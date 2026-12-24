-- Film: III.9 Three Equal Lines Locate the Centre.mp4   (scene III9 in III9.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_9 (B : BookI) : ∀ (d a b c : Point) (α : Circle),
  hasCentre α ∧ d.insideCircle α ∧ a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧ a ≠ b ∧ b ≠ c ∧ c ≠ a ∧
  |(d─a)| = |(d─b)| ∧ |(d─b)| = |(d─c)| →
  d.isCentre α := by
  rintro d a b c α ⟨⟨e, he⟩, _, ha, hb, hc, hab, hbc, hca, d1, d2⟩
  by_cases h : e = d
  · exact h ▸ he
  · exact (three_points B h hab hbc hca (rad he ha hb) (rad he hb hc) d1 d2).elim

end Elements.Book3
