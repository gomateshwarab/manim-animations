-- Film: III.26 Equal Angles Stand on Equal Arcs.mp4   (scene III26 in III26.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: Arcs are measured here by the angle at the centre and the chord beneath them.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_26 (B : BookI) : ∀ (g h a b c d e f : Point) (BC EF : Line) (α β : Circle),
  equalCircles g h α β ∧ chord b c BC α ∧ chord e f EF β ∧ a.onCircle α ∧ d.onCircle β ∧
  a.sameSide g BC ∧ d.sameSide h EF ∧ ∠ b:a:c = ∠ e:d:f →
  ∠ b:g:c = ∠ e:h:f ∧ |(b─c)| = |(e─f)| := by
  rintro g h a b c d e f BC EF α β ⟨⟨hg, hh, hr⟩, h1, h2, ha, hd, s1, s2, e1⟩
  have k1 := central_same B hg h1 ha s1                             -- III.20
  have k2 := central_same B hh h2 hd s2
  have k : ∠ b:g:c = ∠ e:h:f := by linarith
  have hin := center_inside_circle g α hg
  exact ⟨k, sas B (on_ne_in h1.2.1 hin).symm (on_ne_in h1.2.2 hin).symm (hr b e ⟨h1.2.1, h2.2.1⟩)
    (hr c f ⟨h1.2.2, h2.2.2⟩) k⟩                                     -- I.4

end Elements.Book3
