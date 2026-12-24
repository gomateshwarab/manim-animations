-- Film: III.30 Bisecting a Given Arc.mp4   (scene III30 in III30.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: Arcs are measured here by the angle at the centre and the chord beneath them. The point x says which of the two arcs is meant.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_30 (B : BookI) : ∀ (a b x : Point) (AB : Line) (α : Circle),
  chord a b AB α ∧ x.onCircle α ∧ ¬(x.onLine AB) →
  ∃ d : Point, d.onCircle α ∧ d.sameSide x AB ∧ |(a─d)| = |(d─b)| := by
  rintro a b x AB α ⟨h, _, hxn⟩
  obtain ⟨p, q, hp, hq, s, ep, eq⟩ := both_sides B h
  rcases same_side_pigeon_hole p q x AB ⟨s.1, s.2.1, hxn⟩ with k | k | k
  · exact absurd k s.2.2
  · exact ⟨p, hp, k, ep⟩
  · exact ⟨q, hq, k, eq⟩

end Elements.Book3
