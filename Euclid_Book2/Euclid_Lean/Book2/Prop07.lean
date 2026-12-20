-- Film: II.7 Whole and One Part.mp4   (scene Prop7WholeAndOnePart in II7.py)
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

-- AB cut at C: the squares on AB and BC equal twice AB by BC plus the square on CA.

namespace Elements.Book2

theorem proposition_7 : ∀ (a b c : Point),
  between a c b →
  |(a─b)| * |(a─b)| + |(c─b)| * |(c─b)| = 2 * (|(a─b)| * |(c─b)|) + |(a─c)| * |(a─c)| := by
  intro a b c hacb
  have h1 := between_if a c b hacb
  linear_combination (-|(a─b)| - |(a─c)| + |(c─b)|) * h1

end Elements.Book2
