-- Film: II.0a The 2 Definitions.mp4   (scene II0TheTwoDefinitions in II0_definitions.py)
-- Proof: written for this series, System E (LeanEuclid's SystemE library, Lean 4.19.0)
-- Status: compiled with Lean 4.19.0 on 2026-12-20 (GitHub Actions, workflow euclid-lean.yml, run 50658106463)
--
-- Book II's two definitions in System E's length form.
-- Def. 1: the rectangle contained by two adjacent sides is |x| * |y|. That is SystemE's axiom
--   rectangle_area (added by LeanEuclid for I.47); definition_1 restates it in Euclid's words, and
--   definition_1_square gives Byrne's addition: with equal sides it is the square |x| * |x|.
-- Def. 2: a gnomon is the whole parallelogram less the corner piece it wraps around. definition_2 shows
--   that this equals the other piece about the diagonal plus the two complements; the last two
--   theorems are the film's small-number and moving checks (base 5, height 5, cut at k).
-- The equality of the complements is I.43, which is not in this project; the film shows it.
import SystemE
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Elements.Book2

/-- Def. II.1: a right-angled parallelogram is contained by the two sides at its right angle. -/
theorem definition_1 : ∀ (a b c d : Point) (AB CD AC BD : Line),
  formParallelogram a b c d AB CD AC BD ∧ (∠ a:c:d = ∟) →
  Triangle.area △ a:c:d + Triangle.area △ a:b:d = |(a─b)| * |(a─c)| :=
by
  intro a b c d AB CD AC BD h
  exact (rectangle_area a b c d AB CD AC BD h).1

/-- Byrne's note to Def. II.1: if the adjacent sides are equal, the rectangle is the square on one. -/
theorem definition_1_square : ∀ (a b c d : Point) (AB CD AC BD : Line),
  formParallelogram a b c d AB CD AC BD ∧ (∠ a:c:d = ∟) → |(a─b)| = |(a─c)| →
  Triangle.area △ a:c:d + Triangle.area △ a:b:d = |(a─b)| * |(a─b)| :=
by
  intro a b c d AB CD AC BD h hsq
  rw [(rectangle_area a b c d AB CD AC BD h).1, ← hsq]

/-- Def. II.2, as an area: the gnomon is the whole less the corner piece it wraps around. -/
noncomputable def gnomon (whole corner : ℝ) : ℝ := whole - corner

/-- If the whole is the two pieces about the diagonal plus the two complements, the gnomon around
    one piece is the other piece plus both complements. -/
theorem definition_2 (whole blue red y₁ y₂ : ℝ) (h : whole = blue + red + y₁ + y₂) :
    gnomon whole red = blue + y₁ + y₂ :=
by
  unfold gnomon
  rw [h]
  ring

/-- The film's small numbers: whole 25, blue 9, red 4, complements 6 and 6. -/
theorem definition_2_film : gnomon 25 4 = 9 + 6 + 6 ∧ gnomon 25 9 = 4 + 6 + 6 :=
by
  unfold gnomon
  norm_num

/-- The film's moving check: point at k on a diagonal of a base-5, height-5 parallelogram. -/
theorem definition_2_moving (k : ℝ) :
    gnomon (5 * 5) ((5 - k) * (5 - k)) = k * k + k * (5 - k) + (5 - k) * k :=
by
  unfold gnomon
  ring

end Elements.Book2
