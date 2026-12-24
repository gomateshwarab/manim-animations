-- Film: III.28 Equal Chords Cut Off Equal Arcs.mp4   (scene III28 in III28.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Note: Arcs are measured here by the angle at the centre and the chord beneath them.
-- Book I results the proof will need (a separate Lean project, so not imported): I.8
import SystemE
import Book3.PropDefs
import Book3.Prop26

namespace Elements.Book3

theorem proposition_28 : ∀ (k l a b d e : Point) (AB DE : Line) (α β : Circle),
  equalCircles k l α β ∧ chord a b AB α ∧ chord d e DE β ∧ |(a─b)| = |(d─e)| →
  ∠ a:k:b = ∠ d:l:e :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Join the centres. Three sides equal three sides, so the angles at the centres are equal (I.8).
  sorry

end Elements.Book3
