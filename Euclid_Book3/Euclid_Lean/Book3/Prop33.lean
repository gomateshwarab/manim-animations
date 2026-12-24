-- Film: III.33 Building a Segment Containing a Given Angle.mp4   (scene III33 in III33.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Book I results the proof will need (a separate Lean project, so not imported): I.6, I.11, I.23
import SystemE
import Book3.PropDefs
import Book3.Prop16
import Book3.Prop32

namespace Elements.Book3

theorem proposition_33 : ∀ (a b c d e : Point) (AB CD CE : Line),
  distinctPointsOnLine a b AB ∧ formRectilinearAngle d c e CD CE ∧ ∠ d:c:e > 0 ∧ ∠ d:c:e < ∟ + ∟ →
  ∃ (g : Point) (α : Circle), chord a b AB α ∧ g.onCircle α ∧ ¬(g.onLine AB) ∧
    ∀ p : Point, p.onCircle α ∧ p.sameSide g AB → ∠ a:p:b = ∠ d:c:e :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Copy the angle at a, draw the perpendicular to AD, and copy the base angle at b.
  -- I.6 gives equal radii; III.16 the tangent; III.32 the angle.
  sorry

end Elements.Book3
