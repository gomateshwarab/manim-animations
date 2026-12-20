-- Film: II.12 Obtuse Triangle Excess.mp4   (scene Prop12ObtuseExcess in II12.py)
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

-- Triangle ABC with the obtuse angle at A; BD perpendicular to CA produced, meeting it at D beyond A.
-- h47big is I.47 in the right triangle BDC, h47small in the right triangle BDA.

namespace Elements.Book2

theorem proposition_12 : ∀ (a b c d : Point),
  between c a d ∧
  |(c─b)| * |(c─b)| = |(c─d)| * |(c─d)| + |(d─b)| * |(d─b)| ∧
  |(a─b)| * |(a─b)| = |(a─d)| * |(a─d)| + |(d─b)| * |(d─b)| →
  |(c─b)| * |(c─b)| = |(c─a)| * |(c─a)| + |(a─b)| * |(a─b)| + 2 * (|(c─a)| * |(a─d)|) := by
  intro a b c d ⟨hcad, h47big, h47small⟩
  have h1 := between_if c a d hcad
  linear_combination (-|(a─d)| - |(c─a)| - |(c─d)|) * h1 + h47big - h47small

end Elements.Book2
