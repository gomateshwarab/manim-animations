-- Film: III.23 Similar Segments on One Chord Coincide.mp4   (scene III23 in III23.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: Two similar segments are given by the equal angles they hold (III. Def. 11).
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_23 (B : BookI) : ∀ (a b c d : Point) (AB : Line) (α β : Circle),
  hasCentre α ∧ hasCentre β ∧ chord a b AB α ∧ chord a b AB β ∧ c.onCircle α ∧ d.onCircle β ∧ c.sameSide d AB ∧
  ∠ a:c:b = ∠ a:d:b →
  α = β := by
  rintro a b c d AB α β ⟨⟨o, ho⟩, ⟨o', ho'⟩, h, h', hc, hd, hs, e⟩
  have hs' := same_side_symm c d AB hs
  have cn := same_side_not_on_line c d AB hs
  have dn := same_side_not_on_line d c AB hs'
  have r := radius_eq B ho ho' h h' hc hd cn dn e rfl
  have r1 := rad ho h.2.1 h.2.2
  have r2 := rad ho' h'.2.1 h'.2.2
  -- it is enough that the centres are one point
  have fin : o = o' → α = β := by
    rintro rfl
    exact equal_circles o a a α β ⟨ho, ho', h.2.1, h'.2.1, rfl⟩
  have side : o.sameSide o' AB → α = β := fun s =>
    fin (uniq_side B h.1.1 h.1.2.1 h.1.2.2 s (by linarith [dc o a, dc o' a]) (by linarith [dc o b, dc o' b]))
  rcases inscribed B ho h hc cn with ⟨s, p, q⟩ | ⟨s, p⟩ | ⟨s, p, q⟩ <;>
  rcases inscribed B ho' h' hd dn with ⟨s', p', q'⟩ | ⟨s', p'⟩ | ⟨s', p', q'⟩
  · exact side (same_side_trans c o o' AB ⟨s, same_side_trans d c o' AB ⟨hs', s'⟩⟩)
  · linarith
  · linarith
  · linarith
  · have k := circle_line_intersections o a b AB α ⟨s, h.1.1, h.1.2.1, center_inside_circle o α ho, h.2.1, h.2.2, h.1.2.2⟩
    have k' := circle_line_intersections o' a b AB β
      ⟨s', h.1.1, h.1.2.1, center_inside_circle o' β ho', h'.2.1, h'.2.2, h.1.2.2⟩
    exact fin (midpoint_unique a b o o' AB h.1.1 h.1.2.1 k k' (by linarith [dc o a]) (by linarith [dc o' a]))
  · linarith
  · linarith
  · linarith
  · rcases same_side_pigeon_hole o o' c AB ⟨s.2.1, s'.2.1, cn⟩ with k | k | k
    · exact side k
    · exact absurd (same_side_symm o c AB k) s.2.2
    · exact absurd (same_side_trans c d o' AB ⟨hs, same_side_symm o' c AB k⟩) s'.2.2

end Elements.Book3
