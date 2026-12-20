-- Film: II.8 Four Rectangles and Square.mp4   (scene Prop8FourRectangles in II8.py)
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

-- AB cut at C and produced to D with BD = BC: four times AB by BC plus the square on AC equals the square on AD.

namespace Elements.Book2

theorem proposition_8 : ∀ (a b c d : Point),
  between a c b ∧ between a b d ∧ |(b─d)| = |(c─b)| →
  |(a─d)| * |(a─d)| = 4 * (|(a─b)| * |(c─b)|) + |(a─c)| * |(a─c)| := by
  intro a b c d ⟨hacb, habd, hbd⟩
  have h1 := between_if a c b hacb
  have h2 := between_if a b d habd
  linear_combination (-|(a─c)| - |(a─d)| - |(b─d)| + 3*|(c─b)|) * h1 + (-|(a─c)| - |(a─d)| - |(b─d)| - |(c─b)|) * h2 + (2*|(a─c)| + |(b─d)| + 3*|(c─b)|) * hbd

end Elements.Book2
