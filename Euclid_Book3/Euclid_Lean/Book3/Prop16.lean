-- Film: III.16 Perpendicular at Diameter End Is a Tangent.mp4   (scene III16 in III16.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Book I results the proof will need (a separate Lean project, so not imported): I.5, I.12, I.17, I.19
import SystemE
import Book3.PropDefs

namespace Elements.Book3

theorem proposition_16 : ∀ (d a b e : Point) (AB AE : Line) (α : Circle),
  d.isCentre α ∧ chord a b AB α ∧ d.onLine AB ∧ distinctPointsOnLine a e AE ∧ ∠ d:a:e = ∟ →
  touchesAt AE α a ∧
  ∀ M : Line, a.onLine M ∧ M ≠ AE → M.intersectsCircle α :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- If AE met the circle again, the triangle would have two right angles (I.5, I.17).
  -- If another line did not cut, the perpendicular from d to it would contradict I.19.
  sorry

end Elements.Book3
