-- Film: III.19 Perpendicular to Tangent Passes Through the Centre.mp4   (scene III19 in III19.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_19 (B : BookI) : ∀ (f a c d : Point) (DE CA : Line) (α : Circle),
  f.isCentre α ∧ touchesAt DE α c ∧ distinctPointsOnLine c d DE ∧
  distinctPointsOnLine c a CA ∧ ∠ a:c:d = ∟ →
  f.onLine CA := by
  rintro f a c d DE CA α ⟨hf, ht, ⟨c1, d1, cd⟩, ⟨c2, a2, ca⟩, hr⟩
  obtain ⟨M, m1, m2⟩ := line_thru f c
  -- fc is square to DE (III.18), and so is ca: they are one line
  have P := touches_perp B hf ht m1 m2
  have Q : Perp DE CA c := perp_mk B c1 c2 d1 a2 cd.symm ca.symm (by rw [ac cd.symm ca.symm]; exact hr)
  exact perp_unique B P Q ▸ m1

end Elements.Book3
