-- Film: II.11 Golden Cut of a Line.mp4   (scene Prop11GoldenCut in II11.py)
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

-- AB is the given line; ABDC the square on it (|ac| = |ab|, right angle at a); E bisects AC;
-- CA is produced to F with EF = EB; AH = AF is cut off on AB (the square on AF). Then AB·HB = AH².
-- h47 is I.47 in the right triangle BAE.

namespace Elements.Book2

theorem proposition_11 : ∀ (a b c e f h : Point),
  between a e c ∧ |(a─e)| = |(e─c)| ∧ |(a─c)| = |(a─b)| ∧
  between f a e ∧ |(f─e)| = |(e─b)| ∧ |(a─h)| = |(f─a)| ∧ between a h b ∧
  |(e─b)| * |(e─b)| = |(a─b)| * |(a─b)| + |(a─e)| * |(a─e)| →
  |(a─b)| * |(h─b)| = |(a─h)| * |(a─h)| := by
  intro a b c e f h ⟨haec, hbis, hsq, hfae, hswing, hcut, hahb, h47⟩
  have h1 := between_if a e c haec
  have h4 := between_if f a e hfae
  have h7 := between_if a h b hahb
  linear_combination (-|(a─e)|/2 + |(e─b)|/2 + |(f─a)|/2) * h1 + (-|(a─e)|/2 + |(e─b)|/2 + |(f─a)|/2) * hbis + (-|(a─e)|/2 + |(e─b)|/2 + |(f─a)|/2) * hsq + (-|(a─b)|/2 - |(e─b)| - |(f─a)|) * h4 + (-|(a─b)|/2 - |(e─b)| - |(f─a)|) * hswing + (-|(a─b)| - |(a─h)| - |(f─a)|) * hcut + (|(a─b)|) * h7 + (-1) * h47

end Elements.Book2
