-- Film: III.29 Equal Arcs Have Equal Chords.mp4   (scene III29 in III29.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: Arcs are measured here by the angle at the centre and the chord beneath them.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_29 (B : BookI) : ∀ (k l b c e f : Point) (BC EF : Line) (α β : Circle),
  equalCircles k l α β ∧ chord b c BC α ∧ chord e f EF β ∧ ∠ b:k:c = ∠ e:l:f →
  |(b─c)| = |(e─f)| := by
  rintro k l b c e f BC EF α β ⟨⟨hk, hl, hr⟩, h1, h2, e1⟩
  have hin := center_inside_circle k α hk
  exact sas B (on_ne_in h1.2.1 hin).symm (on_ne_in h1.2.2 hin).symm (hr b e ⟨h1.2.1, h2.2.1⟩)
    (hr c f ⟨h1.2.2, h2.2.2⟩) e1                                     -- I.4

end Elements.Book3
