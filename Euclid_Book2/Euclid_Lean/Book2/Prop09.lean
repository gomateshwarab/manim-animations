-- Film: II.9 Unequal Parts Doubled.mp4   (scene Prop9UnequalPartsDoubled in II9.py)
-- Proof: written for this series, System E (LeanEuclid's SystemE library, Lean 4.19.0)
-- Status: compiled with Lean 4.19.0 on 2026-12-20 (GitHub Actions, workflow euclid-lean.yml, run 50619391784)
--
-- Book II in System E's length form. Euclid's "rectangle contained by x and y" is |x| * |y|:
-- that is the content of SystemE's axiom rectangle_area (added by LeanEuclid for I.47), which
-- gives the area of a right-angled parallelogram as the product of its sides.
-- The proof uses only between_if (lengths add along a line) and ring arithmetic. It proves the
-- statement, not Euclid's construction; the film shows the construction.
-- The linear_combination coefficients were checked with sympy (remainder 0).
import SystemE
import Mathlib.Tactic.LinearCombination

-- AB cut equally at C and unequally at D: AD² + DB² is double AC² + CD².

namespace Elements.Book2

theorem proposition_9 : ∀ (a b c d : Point),
  between a c b ∧ between a c d ∧ between c d b ∧ |(a─c)| = |(c─b)| →
  |(a─d)| * |(a─d)| + |(d─b)| * |(d─b)| = 2 * (|(a─c)| * |(a─c)| + |(c─d)| * |(c─d)|) := by
  intro a b c d ⟨hacb, hacd, hcdb, hhalf⟩
  have h1 := between_if a c d hacd
  have h2 := between_if c d b hcdb
  linear_combination (-|(a─c)| - |(a─d)| - |(c─d)|) * h1 + (2*|(a─c)| - |(c─b)| - |(c─d)| + |(d─b)|) * h2 + (-|(a─c)| + |(c─b)| - 2*|(d─b)|) * hhalf

end Elements.Book2
