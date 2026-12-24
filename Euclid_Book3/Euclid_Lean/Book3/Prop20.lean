-- Film: III.20 Central Angle Is Twice the Inscribed Angle.mp4   (scene III20 in III20.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Note: The side condition keeps the angle at the centre below two right angles, as Euclid's figure does. System E has no greater angles.
-- Book I results the proof will need (a separate Lean project, so not imported): I.5, I.32
import SystemE
import Book3.PropDefs

namespace Elements.Book3

theorem proposition_20 : ∀ (e a b c : Point) (BC : Line) (α : Circle),
  e.isCentre α ∧ a.onCircle α ∧ chord b c BC α ∧ a.sameSide e BC →
  ∠ b:e:c = ∠ b:a:c + ∠ b:a:c :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Join a to the centre and produce it.
  -- I.5 and I.32 on each side; add, or take away when the centre is outside the angle.
  sorry

end Elements.Book3
