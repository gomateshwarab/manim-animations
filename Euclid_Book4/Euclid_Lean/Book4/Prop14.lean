-- Film: IV.14 Circumscribe a Circle About a Regular Pentagon.mp4   (scene IV14CircleAboutPentagon in IV14.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: NOT YET COMPILED
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `Book3/FromBookI.lean`.
-- Note: The circle through three corners (IV.5) is shown to pass through the other two (`next_corner` in `Shapes.lean`).
import SystemE
import Book4.Shapes
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem proposition_14 (B : BookI) : ∀ v : Fin 5 → Point, isRegular 5 v →
    ∃ α : Circle, ∀ i, (v i).onCircle α := by
  intro v h
  obtain ⟨_, α, _, on, _⟩ := pentagon_centre B h
  exact ⟨α, on⟩

end Elements.Book4
