-- Film: IV.7 Circumscribe a Square About a Circle.mp4   (scene IV7CircumscribeSquare in IV7.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 24 Dec 2026 (GitHub Actions, workflow euclid-lean.yml, run 51655439785)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `Book3/FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
-- Note: The film draws tangents at the ends of two diameters. Here the corners are found first, on a larger circle, and
-- Note:       each side is shown to touch (`ngon_about` in `Shapes.lean`).
import SystemE
import Book4.Prop06
import Book4.Shapes
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem proposition_7 (B : BookI) : ∀ α : Circle, hasCentre α →
    ∃ (a b c d : Point) (AB BC CD DA : Line), isSquare a b c d ∧
    distinctPointsOnLine a b AB ∧ distinctPointsOnLine b c BC ∧ distinctPointsOnLine c d CD ∧
    distinctPointsOnLine d a DA ∧ touches AB α ∧ touches BC α ∧ touches CD α ∧ touches DA α := by
  rintro α ⟨o, ho⟩
  obtain ⟨u, q, r, n, e, h4⟩ := right_four B
  obtain ⟨v, vr, vX, vt⟩ := ngon_about B (n := 4) (by decide) ho n h4 (by decide)
  have n0 : v 0 ≠ v 1 := vr.1 0
  have n1 : v 1 ≠ v 2 := vr.1 1
  have n2 : v 2 ≠ v 3 := vr.1 2
  have n3 : v 3 ≠ v 0 := vr.1 3
  obtain ⟨AB, a1, a2⟩ := line_from_points _ _ n0
  obtain ⟨BC, b1, b2⟩ := line_from_points _ _ n1
  obtain ⟨CD, c1, c2⟩ := line_from_points _ _ n2
  obtain ⟨DA, d1, d2⟩ := line_from_points _ _ n3
  exact ⟨v 0, v 1, v 2, v 3, AB, BC, CD, DA, square_of_regular vr (fun i => by linarith [vX i]),
    ⟨a1, a2, n0⟩, ⟨b1, b2, n1⟩, ⟨c1, c2, n2⟩, ⟨d1, d2, n3⟩,
    vt 0 AB ⟨a1, a2, n0⟩, vt 1 BC ⟨b1, b2, n1⟩, vt 2 CD ⟨c1, c2, n2⟩, vt 3 DA ⟨d1, d2, n3⟩⟩

end Elements.Book4
