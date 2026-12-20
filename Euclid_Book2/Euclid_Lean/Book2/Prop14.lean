-- Film: II.14 Squaring a Rectilinear Figure.mp4   (scene Prop14SquaringFigure in II14.py)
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

-- area is the given figure's area, made equal to the rectangle BE by ED (I.45, hypothesis harea).
-- BE is produced to F with EF = ED; G bisects BF (G between B and E: BE is the longer side);
-- H lies on the semicircle on BF (GH = GF), on ED produced. h47 is I.47 in the right triangle GEH.
-- The case BE = ED (the rectangle is already a square) needs no construction and is not stated.

namespace Elements.Book2

theorem proposition_14 : ∀ (area : ℝ) (b d e f g h : Point),
  area = |(b─e)| * |(e─d)| ∧ between b g e ∧ between g e f ∧ |(b─g)| = |(g─f)| ∧
  |(e─f)| = |(e─d)| ∧ |(g─h)| = |(g─f)| ∧
  |(g─h)| * |(g─h)| = |(e─h)| * |(e─h)| + |(g─e)| * |(g─e)| →
  area = |(e─h)| * |(e─h)| := by
  intro area b d e f g h ⟨harea, hbge, hgef, hbis, hext, hcirc, h47⟩
  have h2 := between_if b g e hbge
  have h3 := between_if g e f hgef
  linear_combination harea + (-|(b─g)|/2 - |(e─d)|/4 + |(e─f)|/4 + |(g─e)| - |(g─h)|/2) * h2 + (|(b─e)| - |(b─g)|/2 + |(e─d)|/4 - |(e─f)|/4 + |(g─h)|/2) * h3 + (-|(b─e)|/2 + |(b─g)|/2 + |(e─d)|/4 + |(e─f)|/4 + |(g─h)|/2) * hbis + (-3*|(b─e)|/4 + |(e─f)|/4 - |(g─h)|/2) * hext + (-|(b─e)|/2 - |(e─d)|/2 - |(g─h)|) * hcirc + h47

end Elements.Book2
