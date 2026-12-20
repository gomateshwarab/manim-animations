-- Film: II.2 Square Into Two Rectangles.mp4   (scene II2SquareIntoTwoRectangles in byrne_book2.py)
-- Proof: written for this series, System E (LeanEuclid's SystemE library, Lean 4.19.0)
-- Status: compiled with Lean 4.19.0 on 2026-12-20 (GitHub Actions, workflow euclid-lean.yml)
--
-- Book II in System E's length form. Euclid's "rectangle contained by x and y" is |x| * |y|:
-- that is the content of SystemE's axiom rectangle_area (added by LeanEuclid for I.47), which
-- gives the area of a right-angled parallelogram as the product of its sides.
-- The proof uses only between_if (lengths add along a line) and ring arithmetic. It proves the
-- statement, not Euclid's dissection of the figure; the film shows the dissection.
import SystemE

namespace Elements.Book2

/-- II.2: if ab is cut at c, the square on ab equals ab by ac plus ab by cb. -/
theorem proposition_2 : ∀ (a b c : Point),
  between a c b →
  |(a─b)| * |(a─b)| = |(a─b)| * |(a─c)| + |(a─b)| * |(c─b)| :=
by
  intro a b c hacb
  have h := between_if a c b hacb      -- |ac| + |cb| = |ab|
  rw [← mul_add, h]

end Elements.Book2
