-- Film: III.24 Similar Segments on Equal Chords Are Equal.mp4   (scene III24 in III24.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Note: Equality of the segments is stated as equality of their circles' radii on equal chords, since System E has no areas for segments.
import SystemE
import Book3.PropDefs
import Book3.Prop10
import Book3.Prop23

namespace Elements.Book3

theorem proposition_24 : ∀ (a b e c d f g h : Point) (AB CD : Line) (α β : Circle),
  chord a b AB α ∧ chord c d CD β ∧ e.onCircle α ∧ f.onCircle β ∧ ¬(e.onLine AB) ∧ ¬(f.onLine CD) ∧
  ∠ a:e:b = ∠ c:f:d ∧ |(a─b)| = |(c─d)| ∧ g.isCentre α ∧ h.isCentre β →
  |(g─a)| = |(h─c)| :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Lay one line on the other; the segments then stand on one line and one side.
  -- By III.23 they coincide.
  sorry

end Elements.Book3
