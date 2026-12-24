-- Film: III.16 Perpendicular at Diameter End Is a Tangent.mp4   (scene III16 in III16.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_16 (B : BookI) : ∀ (d a b e : Point) (AB AE : Line) (α : Circle),
  d.isCentre α ∧ chord a b AB α ∧ d.onLine AB ∧ distinctPointsOnLine a e AE ∧ ∠ d:a:e = ∟ →
  touchesAt AE α a ∧
  ∀ M : Line, a.onLine M ∧ M ≠ AE → M.intersectsCircle α := by
  rintro d a b e AB AE α ⟨hd, h, dL, ⟨a1, e1, ae⟩, hr⟩
  have da := (on_ne_in h.2.1 (center_inside_circle d α hd)).symm
  have P : Perp AE AB a := perp_mk B a1 h.1.1 e1 dL ae.symm da (by rw [ac ae.symm da]; exact hr)
  exact ⟨perp_touches B hd h.2.1 dL P, fun M hM => other_cuts B hd h.2.1 dL P hM.1 hM.2⟩

end Elements.Book3
