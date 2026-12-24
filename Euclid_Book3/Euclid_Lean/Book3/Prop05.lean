-- Film: III.5 Two intersecting Circles will Have Separate Centres.mp4   (scene in III5.py)
-- Proof: written for this series, System E. No unfinished steps, nothing assumed from Book I.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346)
import SystemE

namespace Elements.Book3

/-- III.5: two different circles that cut one another do not have the same centre. -/
theorem proposition_5 : ∀ (α β : Circle),
  α.intersectsCircle β ∧ α ≠ β → ¬ ∃ e : Point, e.isCentre α ∧ e.isCentre β :=
by
  rintro α β ⟨hcut, hne⟩ ⟨e, h1, h2⟩
  obtain ⟨c, hcα, hcβ⟩ := intersection_circles α β hcut
  -- ec is a radius of both circles, so they are one circle (I. Def. 15)
  exact hne (equal_circles e c c α β ⟨h1, h2, hcα, hcβ, rfl⟩)

end Elements.Book3
