-- Film: IV.12 Circumscribe a Regular Pentagon About a Circle.mp4   (scene IV12CircumscribePentagon in IV12.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 24 Dec 2026 (GitHub Actions, workflow euclid-lean.yml, run 51655439785)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `Book3/FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
-- Note: The film draws tangents at the corners of the pentagon of IV.11. Here the corners are found first, on a larger
-- Note:       circle, and each side is shown to touch (`ngon_about` in `Shapes.lean`).
import SystemE
import Book4.Prop10
import Book4.Shapes
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem proposition_12 (B : BookI) : ∀ α : Circle, hasCentre α → ∃ v : Fin 5 → Point, isRegular 5 v ∧
    ∀ (i : Fin 5) (L : Line), distinctPointsOnLine (v i) (v (i + 1)) L → touches L α := by
  rintro α ⟨o, ho⟩
  obtain ⟨u, q, r, n, h⟩ := fifth B
  obtain ⟨v, vr, _, vt⟩ := ngon_about B (n := 5) (by decide) ho n h (by decide)
  exact ⟨v, vr, vt⟩

end Elements.Book4
