-- Film: II.5 Equal and Unequal Cuts.mp4   (scene II5EqualAndUnequalCuts in byrne_book2.py)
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

-- Configuration: ab is cut equally at c (|ac| = |cb|) and unequally at d, with d between c and b.
-- It is given as  between a c d ∧ between c d b ∧ |ac| = |cb|  (these imply between a c b).

namespace Elements.Book2

/-- II.5: ad by db, plus the square on cd, equals the square on cb (half the line). -/
theorem proposition_5 : ∀ (a b c d : Point),
  between a c d ∧ between c d b ∧ |(a─c)| = |(c─b)| →
  |(a─d)| * |(d─b)| + |(c─d)| * |(c─d)| = |(c─b)| * |(c─b)| :=
by
  intro a b c d ⟨hacd, hcdb, hhalf⟩
  have h₁ := between_if a c d hacd     -- |ac| + |cd| = |ad|
  have h₂ := between_if c d b hcdb     -- |cd| + |db| = |cb|
  rw [← h₁, hhalf, ← h₂]
  ring

end Elements.Book2
