-- Film: II.1 Rectangle Into Strips.mp4   (scene II1RectangleIntoStrips in byrne_book2.py)
-- Proof: written for this series, System E (LeanEuclid's SystemE library, Lean 4.19.0)
-- Status: compiled with Lean 4.19.0 on 2026-12-20 (GitHub Actions, workflow euclid-lean.yml)
--
-- Book II in System E's length form. Euclid's "rectangle contained by x and y" is |x| * |y|:
-- that is the content of SystemE's axiom rectangle_area (added by LeanEuclid for I.47), which
-- gives the area of a right-angled parallelogram as the product of its sides.
-- The proof uses only between_if (lengths add along a line) and ring arithmetic. It proves the
-- statement, not Euclid's dissection of the figure; the film shows the dissection.
import SystemE
import Mathlib.Tactic.Ring

namespace Elements.Book2

/-- II.1: the line a₀a₁ times bc, where bc is cut at d and e, equals
    a₀a₁ times bd, plus a₀a₁ times de, plus a₀a₁ times ec. -/
theorem proposition_1 : ∀ (a₀ a₁ b c d e : Point),
  between b d c ∧ between d e c →
  |(a₀─a₁)| * |(b─c)| = |(a₀─a₁)| * |(b─d)| + |(a₀─a₁)| * |(d─e)| + |(a₀─a₁)| * |(e─c)| :=
by
  intro a₀ a₁ b c d e ⟨hbdc, hdec⟩
  have h₁ := between_if b d c hbdc      -- |bd| + |dc| = |bc|
  have h₂ := between_if d e c hdec      -- |de| + |ec| = |dc|
  rw [← h₁, ← h₂]
  ring

end Elements.Book2
