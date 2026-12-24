-- Film: III.13 Circles Touch at Only One Point.mp4   (scene III13 in III13.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Note: The first hypothesis says that the circles do not cut: β is nowhere outside α, or nowhere inside it.
-- Book I results the proof will need (a separate Lean project, so not imported): I.20
import SystemE
import Book3.PropDefs
import Book3.Prop11
import Book3.Prop12

namespace Elements.Book3

theorem proposition_13 : ∀ (a b : Point) (α β : Circle),
  ((∀ q : Point, q.onCircle β → ¬ q.outsideCircle α) ∨ (∀ q : Point, q.onCircle β → ¬ q.insideCircle α)) ∧
  α ≠ β ∧ a.onCircle α ∧ a.onCircle β ∧ b.onCircle α ∧ b.onCircle β → a = b :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Inside: both contacts lie on the line of centres (III.11); compare radii, I.20.
  -- Outside: as before with III.12.
  sorry

end Elements.Book3
