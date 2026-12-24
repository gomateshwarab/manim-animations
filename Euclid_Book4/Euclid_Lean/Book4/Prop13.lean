-- Film: IV.13 Inscribe a Circle in a Regular Pentagon.mp4   (scene IV13CircleInPentagon in IV13.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: the statement is compiled with Lean 4.19.0 on 2026-12-25 (GitHub Actions, workflow euclid-lean.yml, run 51647164606); the proof is not written.
-- Uses: I.4, I.9, I.12, I.26, III.16
-- Plan, following the film's steps:
--   Bisect two corners (I.9), I.4 round the figure, perpendiculars (I.12, I.26), contact
--   (III.16).
import SystemE
import Book4.Defs

namespace Elements.Book4
open Elements.Book3

theorem proposition_13 : ∀ v : Fin 5 → Point, isRegular 5 v →
  ∃ α : Circle, ∀ (i : Fin 5) (L : Line), distinctPointsOnLine (v i) (v (i + 1)) L → touches L α :=
by
  sorry

end Elements.Book4
