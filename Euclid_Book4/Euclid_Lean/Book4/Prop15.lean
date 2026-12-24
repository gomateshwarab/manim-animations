-- Film: IV.15 Inscribe a Regular Hexagon in a Circle.mp4   (scene IV15Hexagon in IV15.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 24 Dec 2026 (GitHub Actions, workflow euclid-lean.yml, run 51655439785)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `Book3/FromBookI.lean`.
-- Note: The film draws a second circle with the same radius. Here the angle of an equal-sided triangle (I.1) is set out six
-- Note:       times round the centre, and the side is shown to equal the radius (I.32, I.6).
import SystemE
import Book4.Shapes
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem proposition_15 (B : BookI) : ∀ (o : Point) (α : Circle), o.isCentre α →
    ∃ v : Fin 6 → Point, isRegular 6 v ∧ (∀ i, (v i).onCircle α) ∧ |((v 0)─(v 1))| = |(o─(v 0))| := by
  intro o α ho
  obtain ⟨u, q, r, n, h⟩ := third B
  have p0 := ang_pos n
  have p1 := ang_lt n
  obtain ⟨v, vr, on, vC, _⟩ := ngon B (n := 6) (by decide) ho n (by simp only [T]; linarith) (by decide)
  refine ⟨v, vr, on, ?_⟩
  have n0 : v 0 ≠ v 1 := vr.1 0
  have c0 : ∠ (v 0):o:(v 1) = ∠ u:q:r := vC 0
  have hin := center_inside_circle o α ho
  have a0 := on_ne_in (on 0) hin
  have a1 := on_ne_in (on 1) hin
  have nt := ncol_of_ang B a0.symm a1.symm (by linarith) (by linarith)
  have s := angsum B nt
  have i := iso B (rad ho (on 0) (on 1)) a0.symm n0
  have k := iso_conv B (fun j => nt j.swap : ¬ Col (v 0) o (v 1))
    (by linarith [ac a0 a1, ac n0 a1.symm, ac a0.symm n0.symm])
  linarith [dc o (v 0)]

end Elements.Book4
