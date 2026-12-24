-- Film: III.18 Tangent Is Perpendicular to the Radius.mp4   (scene III18 in III18.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_18 (B : BookI) : ∀ (f c d : Point) (DE : Line) (α : Circle),
  f.isCentre α ∧ touchesAt DE α c ∧ distinctPointsOnLine c d DE →
  ∠ f:c:d = ∟ := by
  rintro f c d DE α ⟨hf, ht, ⟨_, dL, cd⟩⟩
  have fc := (on_ne_in ht.2.1 (center_inside_circle f α hf)).symm
  obtain ⟨M, m1, m2⟩ := line_from_points f c fc
  exact (touches_perp B hf ht m1 m2).symm.2.2 f d m1 dL fc cd.symm

end Elements.Book3
