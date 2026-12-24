-- Film: III.26 Equal Angles Stand on Equal Arcs.mp4   (scene III26 in III26.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Note: Arcs are measured here by the angle at the centre and the chord beneath them.
-- Book I results the proof will need (a separate Lean project, so not imported): I.4
import SystemE
import Book3.PropDefs
import Book3.Prop20
import Book3.Prop24

namespace Elements.Book3

theorem proposition_26 : ∀ (g h a b c d e f : Point) (BC EF : Line) (α β : Circle),
  equalCircles g h α β ∧ chord b c BC α ∧ chord e f EF β ∧ a.onCircle α ∧ d.onCircle β ∧
  a.sameSide g BC ∧ d.sameSide h EF ∧ ∠ b:a:c = ∠ e:d:f →
  ∠ b:g:c = ∠ e:h:f ∧ |(b─c)| = |(e─f)| :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- I.4 gives equal chords; III.20 gives equal angles at the circumference.
  -- III.24 makes the segments equal; take them from equal circles.
  sorry

end Elements.Book3
