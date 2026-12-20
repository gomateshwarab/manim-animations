-- Film: II.3 Whole Times a Part.mp4   (scene II3WholeTimesAPart in byrne_book2.py)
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

/-- II.3: if ab is cut at c, ab by cb equals ac by cb plus the square on cb. -/
theorem proposition_3 : ∀ (a b c : Point),
  between a c b →
  |(a─b)| * |(c─b)| = |(a─c)| * |(c─b)| + |(c─b)| * |(c─b)| :=
by
  intro a b c hacb
  have h := between_if a c b hacb      -- |ac| + |cb| = |ab|
  rw [← h]
  ring

/-- II.3, the other part (Byrne's "in a similar manner"): ab by ac = the square on ac plus ac by cb. -/
theorem proposition_3' : ∀ (a b c : Point),
  between a c b →
  |(a─b)| * |(a─c)| = |(a─c)| * |(a─c)| + |(a─c)| * |(c─b)| :=
by
  intro a b c hacb
  have h := between_if a c b hacb
  rw [← h]
  ring

end Elements.Book2
