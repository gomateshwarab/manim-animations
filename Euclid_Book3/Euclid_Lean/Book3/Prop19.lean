-- Film: III.19 Perpendicular to Tangent Passes Through the Centre.mp4   (scene III19 in III19.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
import SystemE
import Book3.PropDefs
import Book3.Prop18

namespace Elements.Book3

theorem proposition_19 : ∀ (f a c d : Point) (DE CA : Line) (α : Circle),
  f.isCentre α ∧ touchesAt DE α c ∧ distinctPointsOnLine c d DE ∧
  distinctPointsOnLine c a CA ∧ ∠ a:c:d = ∟ →
  f.onLine CA :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Suppose the centre f is off CA. By III.18 the angle f, c, d is right.
  -- Then a part would equal the whole angle a, c, d.
  sorry

end Elements.Book3
