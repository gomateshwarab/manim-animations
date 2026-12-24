-- Film: III.24 Similar Segments on Equal Chords Are Equal.mp4   (scene III24 in III24.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: Equality of the segments is stated as equality of their circles' radii on equal chords, since System E has no areas for segments.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_24 (B : BookI) : ∀ (a b e c d f g h : Point) (AB CD : Line) (α β : Circle),
  chord a b AB α ∧ chord c d CD β ∧ e.onCircle α ∧ f.onCircle β ∧ ¬(e.onLine AB) ∧ ¬(f.onLine CD) ∧
  ∠ a:e:b = ∠ c:f:d ∧ |(a─b)| = |(c─d)| ∧ g.isCentre α ∧ h.isCentre β →
  |(g─a)| = |(h─c)| := by
  rintro a b e c d f g h AB CD α β ⟨h1, h2, he, hf, n1, n2, e1, e2, hg, hh⟩
  exact radius_eq B hg hh h1 h2 he hf n1 n2 e1 e2

end Elements.Book3
