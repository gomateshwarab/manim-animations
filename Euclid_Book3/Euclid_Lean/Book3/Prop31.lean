-- Film: III.31 Angle in a Semicircle Is Right.mp4   (scene III31 in III31.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Book I results the proof will need (a separate Lean project, so not imported): I.5, I.17, I.32
import SystemE
import Book3.PropDefs
import Book3.Prop22

namespace Elements.Book3

theorem proposition_31 : ∀ (e a b c : Point) (BC : Line) (α : Circle),
  e.isCentre α ∧ chord b c BC α ∧ a.onCircle α ∧ ¬(a.onLine BC) →
  (e.onLine BC → ∠ b:a:c = ∟) ∧
  (a.sameSide e BC → ∠ b:a:c < ∟) ∧
  (a.opposingSides e BC → ∠ b:a:c > ∟) :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Join the centre: I.5 twice, then I.32.
  -- Greater segment: a part of a right angle. Lesser segment: III.22.
  sorry

end Elements.Book3
