-- Film: II.6 Bisected and Extended.mp4   (scene Prop6BisectedExtended in II6.py)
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

-- AB bisected at C and produced to D: rectangle AD by DB plus the square on CB equals the square on CD.

namespace Elements.Book2

theorem proposition_6 : ∀ (a b c d : Point),
  between a c b ∧ between a b d ∧ between c b d ∧ |(a─c)| = |(c─b)| →
  |(a─d)| * |(b─d)| + |(c─b)| * |(c─b)| = |(c─d)| * |(c─d)| := by
  intro a b c d ⟨hacb, habd, hcbd, hhalf⟩
  have h1 := between_if a c b hacb
  have h2 := between_if a b d habd
  have h3 := between_if c b d hcbd
  linear_combination (-|(b─d)|) * h1 + (-|(b─d)|) * h2 + (|(b─d)| + |(c─b)| + |(c─d)|) * h3 + (|(b─d)|) * hhalf

end Elements.Book2
