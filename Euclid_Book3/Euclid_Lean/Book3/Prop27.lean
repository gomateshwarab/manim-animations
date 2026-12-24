-- Film: III.27 Equal Arcs Subtend Equal Angles.mp4   (scene III27 in III27.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Note: Arcs are measured here by the angle at the centre and the chord beneath them.
-- Book I results the proof will need (a separate Lean project, so not imported): I.23
import SystemE
import Book3.PropDefs
import Book3.Prop20
import Book3.Prop26

namespace Elements.Book3

theorem proposition_27 : ∀ (g h a b c d e f : Point) (BC EF : Line) (α β : Circle),
  equalCircles g h α β ∧ chord b c BC α ∧ chord e f EF β ∧ a.onCircle α ∧ d.onCircle β ∧
  a.sameSide g BC ∧ d.sameSide h EF ∧ ∠ b:g:c = ∠ e:h:f →
  ∠ b:a:c = ∠ e:d:f :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- If the angles at the centres differed, I.23 would cut off a part equal to the whole arc (III.26).
  -- Halve them by III.20 for the angles at the circumference.
  sorry

end Elements.Book3
