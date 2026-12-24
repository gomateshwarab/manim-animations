-- Film: IV.16 Inscribe a Regular 15-gon in a Circle.mp4   (scene IV16FifteenGon in IV16.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 24 Dec 2026 (GitHub Actions, workflow euclid-lean.yml, run 51655439785)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `Book3/FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
-- Note: The film takes one side of the triangle and one of the pentagon from the same corner and halves the arc between the
-- Note:       other ends. Here two fifths less one third of the circle, which is one fifteenth, is set out fifteen times.
import SystemE
import Book4.Prop10
import Book4.Shapes
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

/-- A fifteenth of four right angles: two fifths less one third. -/
theorem fifteenth (B : BookI) {o : Point} {α : Circle} (ho : o.isCentre α) :
    ∃ x y : Point, ¬ Col o x y ∧ T (∠ x:o:y) 15 = ∟ + ∟ + (∟ + ∟) := by
  obtain ⟨u, q, r, n5, h5⟩ := fifth B
  obtain ⟨u', q', r', n3, h3⟩ := third B
  obtain ⟨a, p, N, F⟩ := frame_exists B ho
  have rp := right_pos
  simp only [T] at h5
  obtain ⟨x, hx, px⟩ := seq B F n5 2 (by simp only [T]; linarith)
  obtain ⟨y, hy, py⟩ := seq B F n3 2 (by simp only [T]; linarith)
  simp only [T] at px py
  have e : ∠ x:o:y = (∠ u:q:r + ∠ u:q:r) - (∠ u':q':r' + ∠ u':q':r') := by
    rcases pos_dist B F hx hy px py with k | k | k | k
    · linarith
    · linarith [ang0 x o y]
    · linarith [ang2 x o y]
    · linarith [ang2 x o y]
  exact ⟨x, y, ncol_of_ang B (F.ne hx).symm (F.ne hy).symm (by linarith) (by linarith), by simp only [T]; linarith⟩

theorem proposition_16 (B : BookI) : ∀ α : Circle, hasCentre α →
    ∃ v : Fin 15 → Point, isRegular 15 v ∧ ∀ i, (v i).onCircle α := by
  rintro α ⟨o, ho⟩
  obtain ⟨x, y, n, h⟩ := fifteenth B ho
  obtain ⟨v, vr, on, _⟩ := ngon B (n := 15) (by decide) ho n h (by decide)
  exact ⟨v, vr, on⟩

end Elements.Book4
