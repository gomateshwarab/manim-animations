-- Film: III.37 Equal Square and Rectangle Prove a Tangent.mp4   (scene III37 in III37.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Book I results the proof will need (a separate Lean project, so not imported): I.8
import SystemE
import Book3.PropDefs
import Book3.Prop16
import Book3.Prop17
import Book3.Prop18
import Book3.Prop36

namespace Elements.Book3

theorem proposition_37 : ∀ (a b c d : Point) (DA DB : Line) (α : Circle),
  d.outsideCircle α ∧ chord c a DA α ∧ between d c a ∧ distinctPointsOnLine d b DB ∧ b.onCircle α ∧
  |(a─d)| * |(d─c)| = |(d─b)| * |(d─b)| →
  touchesAt DB α b :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Draw a true tangent de (III.17). By III.36 and the hypothesis, |(d─e)| = |(d─b)|.
  -- I.8 makes the angle at b right; III.16 finishes.
  sorry

end Elements.Book3
