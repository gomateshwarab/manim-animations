-- Film: III.18 Tangent Is Perpendicular to the Radius.mp4   (scene III18 in III18.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Book I results the proof will need (a separate Lean project, so not imported): I.12, I.17, I.19
import SystemE
import Book3.PropDefs

namespace Elements.Book3

theorem proposition_18 : ∀ (f c d : Point) (DE : Line) (α : Circle),
  f.isCentre α ∧ touchesAt DE α c ∧ distinctPointsOnLine c d DE →
  ∠ f:c:d = ∟ :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Suppose fg is the perpendicular, with g not c.
  -- The angle at c is acute, so |(f─c)| > |(f─g)|, yet g is outside the circle.
  sorry

end Elements.Book3
