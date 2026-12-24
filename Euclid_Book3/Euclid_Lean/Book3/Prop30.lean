-- Film: III.30 Bisecting a Given Arc.mp4   (scene III30 in III30.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Note: Arcs are measured here by the angle at the centre and the chord beneath them. The point x says which of the two arcs is meant.
-- Book I results the proof will need (a separate Lean project, so not imported): I.4, I.10, I.11
import SystemE
import Book3.PropDefs
import Book3.Prop28

namespace Elements.Book3

theorem proposition_30 : ∀ (a b x : Point) (AB : Line) (α : Circle),
  chord a b AB α ∧ x.onCircle α ∧ ¬(x.onLine AB) →
  ∃ d : Point, d.onCircle α ∧ d.sameSide x AB ∧ |(a─d)| = |(d─b)| :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Halve AB at c, draw CD square to it, and use I.4.
  -- III.28 turns equal chords into equal arcs.
  sorry

end Elements.Book3
