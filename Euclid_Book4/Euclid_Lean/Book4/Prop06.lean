-- Film: IV.6 Inscribe a Square in a Circle.mp4   (scene IV6InscribeSquare in IV6.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 24 Dec 2026 (GitHub Actions, workflow euclid-lean.yml, run 51655439785)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `Book3/FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
-- Note: The film draws two diameters at right angles and joins the ends. Here the four ends are the points at 0, 1, 2 and 3
-- Note:       right angles round the circle (`Polygon.lean`).
import SystemE
import Book4.Polygon
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

/-- An equilateral and equiangular figure of four sides with right angles is a square. -/
theorem square_of_regular {v : Fin 4 → Point} (h : isRegular 4 v)
    (r : ∀ i, ∠ (v i):(v (i + 1)):(v (i + 1 + 1)) = ∟) : isSquare (v 0) (v 1) (v 2) (v 3) :=
  ⟨h.1 0, h.2.1 0 1, h.2.1 1 2, h.2.1 2 3, r 3, r 0, r 1, r 2⟩

/-- A right angle, and four of them. -/
theorem right_four (B : BookI) : ∃ u q r : Point, ¬ Col q u r ∧ ∠ u:q:r = ∟ ∧
    T (∠ u:q:r) 4 = ∟ + ∟ + (∟ + ∟) := by
  obtain ⟨a, _⟩ := arbitrary_point
  obtain ⟨b, ab⟩ := distinct_points a
  obtain ⟨L, aL, bL⟩ := line_from_points a b ab
  obtain ⟨f, hf, e⟩ := B.i11 a b L ⟨aL, bL, ab⟩
  exact ⟨f, a, b, right_not_col B (fun k => hf (k ▸ aL)) ab e, e, by simp only [T]; linarith⟩

theorem proposition_6 (B : BookI) : ∀ α : Circle, hasCentre α → ∃ a b c d : Point,
    a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧ d.onCircle α ∧ isSquare a b c d := by
  rintro α ⟨o, ho⟩
  obtain ⟨u, q, r, n, e, h4⟩ := right_four B
  obtain ⟨v, vr, on, _, vX⟩ := ngon B (n := 4) (by decide) ho n h4 (by decide)
  exact ⟨v 0, v 1, v 2, v 3, on _, on _, on _, on _, square_of_regular vr (fun i => by linarith [vX i])⟩

end Elements.Book4
