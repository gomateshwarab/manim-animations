-- Film: III.10 Two Circles Cross at Most Twice.mp4   (scene III10 in III10.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_10 (B : BookI) : ∀ (a b c : Point) (α β : Circle),
  hasCentre α ∧ hasCentre β ∧ a ≠ b ∧ b ≠ c ∧ c ≠ a ∧
  a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧ a.onCircle β ∧ b.onCircle β ∧ c.onCircle β →
  α = β := by
  rintro a b c α β ⟨⟨e, he⟩, ⟨f, hf⟩, hab, hbc, hca, a1, b1, c1, a2, b2, c2⟩
  by_cases h : e = f
  · subst h
    exact equal_circles e a a α β ⟨he, hf, a1, a2, rfl⟩
  · exact (three_points B h hab hbc hca (rad he a1 b1) (rad he b1 c1) (rad hf a2 b2) (rad hf b2 c2)).elim

end Elements.Book3
