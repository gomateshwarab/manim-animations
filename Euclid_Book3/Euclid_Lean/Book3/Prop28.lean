-- Film: III.28 Equal Chords Cut Off Equal Arcs.mp4   (scene III28 in III28.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: Arcs are measured here by the angle at the centre and the chord beneath them.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_28 (B : BookI) : ∀ (k l a b d e : Point) (AB DE : Line) (α β : Circle),
  equalCircles k l α β ∧ chord a b AB α ∧ chord d e DE β ∧ |(a─b)| = |(d─e)| →
  ∠ a:k:b = ∠ d:l:e := by
  rintro k l a b d e AB DE α β ⟨⟨hk, hl, hr⟩, h1, h2, e1⟩
  have hin := center_inside_circle k α hk
  exact sss B (on_ne_in h1.2.1 hin).symm (on_ne_in h1.2.2 hin).symm (hr a d ⟨h1.2.1, h2.2.1⟩)
    (hr b e ⟨h1.2.2, h2.2.2⟩) e1                                     -- I.8

end Elements.Book3
