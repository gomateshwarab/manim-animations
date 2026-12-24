-- Film: IV.13 Inscribe a Circle in a Regular Pentagon.mp4   (scene IV13CircleInPentagon in IV13.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 24 Dec 2026 (GitHub Actions, workflow euclid-lean.yml, run 51655439785)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `Book3/FromBookI.lean`.
-- Note: The centre comes from IV.14, and the sides are equally far from it because they are equal chords (III.14). The film
-- Note:       goes the other way: it halves two angles and drops perpendiculars.
import SystemE
import Book4.Shapes
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem proposition_13 (B : BookI) : ∀ v : Fin 5 → Point, isRegular 5 v →
    ∃ α : Circle, ∀ (i : Fin 5) (L : Line), distinctPointsOnLine (v i) (v (i + 1)) L → touches L α := by
  intro v h
  obtain ⟨e, β, he, on, off⟩ := pentagon_centre B h
  have n0 : v 0 ≠ v 1 := h.1 0
  obtain ⟨L, l0, l1⟩ := line_from_points _ _ n0
  obtain ⟨γ, t⟩ := touch_equal B he ⟨⟨l0, l1, n0⟩, on 0, on 1⟩ (off L l0 l1)
  exact ⟨γ, fun i M hM => t _ _ M ⟨hM, on _, on _⟩ (h.2.1 i 0)⟩

end Elements.Book4
