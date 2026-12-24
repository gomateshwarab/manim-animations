-- Film: III.13 Circles Touch at Only One Point.mp4   (scene III13 in III13.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: The first hypothesis says that the circles do not cut: β is nowhere outside α, or nowhere inside it.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
import SystemE
import Book3.Circles
import Book3.Prop11
import Book3.Prop12
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_13 (B : BookI) : ∀ (a b : Point) (α β : Circle),
  hasCentre α ∧ hasCentre β ∧ ((∀ q : Point, q.onCircle β → ¬ q.outsideCircle α) ∨ (∀ q : Point, q.onCircle β → ¬ q.insideCircle α)) ∧
  α ≠ β ∧ a.onCircle α ∧ a.onCircle β ∧ b.onCircle α ∧ b.onCircle β → a = b := by
  rintro a b α β ⟨⟨f, hf⟩, ⟨g, hg⟩, hcase, hne, a1, a2, b1, b2⟩
  have hfg : f ≠ g := by
    rintro rfl
    exact hne (equal_circles f a a α β ⟨hf, hg, a1, a2, rfl⟩)
  obtain ⟨L, l1, l2⟩ := line_from_points f g hfg
  -- the contact a lies on the line of centres (III.11, III.12)
  have haL : a.onLine L := by
    rcases hcase with h | h
    · exact contact_inside B hf hg ⟨l1, l2, hfg⟩ a1 a2 h
    · exact contact_outside B hf hg ⟨l1, l2, hfg⟩ a1 a2 h
  -- and b is as far as a from both centres
  exact uniq_line B hfg ⟨L, l1, l2, haL⟩ (rad hf a1 b1) (rad hg a2 b2)

end Elements.Book3
