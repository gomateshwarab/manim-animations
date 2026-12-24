-- Film: III.17 Drawing a Tangent from a Given Point.mp4   (scene III17 in III17.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Book I results the proof will need (a separate Lean project, so not imported): I.4, I.11
import SystemE
import Book3.PropDefs
import Book3.Prop16

namespace Elements.Book3

theorem proposition_17 : ∀ (a : Point) (α : Circle),
  ¬(a.insideCircle α) →
  ∃ (b : Point) (AB : Line), a.onLine AB ∧ touchesAt AB α b :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Circle about e through a; perpendicular at d to EA meets it at f; EF cuts the given circle at b.
  -- Triangles e, d, f and e, b, a agree by I.4, so the angle at b is right; then III.16.
  sorry

end Elements.Book3
