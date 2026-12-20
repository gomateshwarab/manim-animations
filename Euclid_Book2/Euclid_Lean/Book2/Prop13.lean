-- Film: II.13 Acute Triangle Deficit.mp4   (scene Prop13AcuteDeficit in II13.py)
-- Proof: written for this series, System E (LeanEuclid's SystemE library, Lean 4.19.0)
-- Status: compiled with Lean 4.19.0 on 2026-12-20 (GitHub Actions, workflow euclid-lean.yml, run 50643158536)
--
-- Book II in System E's length form. Euclid's "rectangle contained by x and y" is |x| * |y|
-- (SystemE's axiom rectangle_area gives a right-angled parallelogram's area as the product of its sides).
-- I.47 is not in this Lake project (Book I lives in Euclid_Book1/Euclid_Lean), so each right triangle
-- the proof uses enters as a named hypothesis h47..., stating Pythagoras for that triangle. Lengths
-- along a line come from between_if. The linear_combination coefficients were found and checked
-- with sympy (remainder 0). The theorem proves the statement, not the construction; the film shows it.
import SystemE
import Mathlib.Tactic.LinearCombination

-- Triangle ABC with the acute angle at B; AD perpendicular to BC.
-- proposition_13: D falls within BC (Joyce's case). proposition_13': D falls on BC produced beyond C
-- (Byrne's second figure). h47left is I.47 in the right triangle ADB, h47right in ADC.

namespace Elements.Book2

theorem proposition_13 : ∀ (a b c d : Point),
  between b d c ∧
  |(a─b)| * |(a─b)| = |(b─d)| * |(b─d)| + |(d─a)| * |(d─a)| ∧
  |(a─c)| * |(a─c)| = |(d─a)| * |(d─a)| + |(d─c)| * |(d─c)| →
  |(a─c)| * |(a─c)| + 2 * (|(b─c)| * |(b─d)|) = |(b─c)| * |(b─c)| + |(a─b)| * |(a─b)| := by
  intro a b c d ⟨hbdc, h47left, h47right⟩
  have h1 := between_if b d c hbdc
  linear_combination (|(b─c)| - |(b─d)| + |(d─c)|) * h1 - h47left + h47right

theorem proposition_13' : ∀ (a b c d : Point),
  between b c d ∧
  |(a─b)| * |(a─b)| = |(b─d)| * |(b─d)| + |(d─a)| * |(d─a)| ∧
  |(a─c)| * |(a─c)| = |(d─a)| * |(d─a)| + |(c─d)| * |(c─d)| →
  |(a─c)| * |(a─c)| + 2 * (|(b─c)| * |(b─d)|) = |(b─c)| * |(b─c)| + |(a─b)| * |(a─b)| := by
  intro a b c d ⟨hbcd, h47left, h47right⟩
  have h1 := between_if b c d hbcd
  linear_combination (-|(b─c)| + |(b─d)| + |(c─d)|) * h1 - h47left + h47right

end Elements.Book2
