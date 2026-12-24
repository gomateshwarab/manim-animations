-- Film: III.6 Touching Circles Have Different Centres.mp4   (scene III6 in III6.py)
-- Proof: written for this series, System E. No unfinished steps, nothing assumed from Book I.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346)
import SystemE
import Book3.PropDefs

namespace Elements.Book3

/-- III.6: two different circles that touch do not have the same centre. -/
theorem proposition_6 : ∀ (c : Point) (α β : Circle),
  touchesInside β α c ∧ α ≠ β →
  ¬ ∃ e : Point, e.isCentre α ∧ e.isCentre β :=
by
  rintro c α β ⟨⟨hcα, hcβ, _⟩, hne⟩ ⟨e, h1, h2⟩
  -- ec is a radius of both circles, so they are one circle (I. Def. 15)
  exact hne (equal_circles e c c α β ⟨h1, h2, hcα, hcβ, rfl⟩)

end Elements.Book3
