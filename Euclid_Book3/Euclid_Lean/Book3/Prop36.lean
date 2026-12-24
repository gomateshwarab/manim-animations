-- Film: III.36 Tangent Squared Equals Secant Times External Part.mp4   (scene III36 in III36.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Book I results the proof will need (a separate Lean project, so not imported): I.47
import SystemE
import Book3.PropDefs
import Book3.Prop03
import Book3.Prop18

namespace Elements.Book3

theorem proposition_36 : ∀ (a b c d : Point) (DA DB : Line) (α : Circle),
  d.outsideCircle α ∧ chord c a DA α ∧ between d c a ∧ d.onLine DB ∧ touchesAt DB α b →
  |(a─d)| * |(d─c)| = |(d─b)| * |(d─b)| :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- The angle at b is right (III.18), so I.47 gives the square on the tangent.
  -- II.6 on the halved chord, and equal radii.
  sorry

end Elements.Book3
