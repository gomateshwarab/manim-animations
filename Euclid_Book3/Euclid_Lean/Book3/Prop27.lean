-- Film: III.27 Equal Arcs Subtend Equal Angles.mp4   (scene III27 in III27.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: Arcs are measured here by the angle at the centre and the chord beneath them.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_27 (B : BookI) : ∀ (g h a b c d e f : Point) (BC EF : Line) (α β : Circle),
  equalCircles g h α β ∧ chord b c BC α ∧ chord e f EF β ∧ a.onCircle α ∧ d.onCircle β ∧
  a.sameSide g BC ∧ d.sameSide h EF ∧ ∠ b:g:c = ∠ e:h:f →
  ∠ b:a:c = ∠ e:d:f := by
  rintro g h a b c d e f BC EF α β ⟨⟨hg, hh, _⟩, h1, h2, ha, hd, s1, s2, e1⟩
  have k1 := central_same B hg h1 ha s1                             -- III.20
  have k2 := central_same B hh h2 hd s2
  linarith

end Elements.Book3
