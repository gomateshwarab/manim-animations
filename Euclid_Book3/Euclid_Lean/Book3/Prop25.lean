-- Film: III.25 Completing a Circle from Its Segment.mp4   (scene III25 in III25.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: The given segment enters through three of its points.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_25 (B : BookI) : ∀ (a b c : Point) (AB BC CA : Line),
  formTriangle a b c AB BC CA →
  ∃ (e : Point) (α : Circle), e.isCentre α ∧ a.onCircle α ∧ b.onCircle α ∧ c.onCircle α := by
  rintro a b c AB BC CA ⟨⟨a1, b1, ab⟩, b2, c2, c3, a3, n1, n2, n3⟩
  have bc : b ≠ c := by
    rintro rfl
    exact n3 (two_points_determine_line a b CA AB ⟨⟨a3, c3, ab⟩, a1, b1⟩)
  -- halve two sides at right angles
  obtain ⟨d, hd, dm⟩ := B.i10 a b AB ⟨a1, b1, ab⟩
  obtain ⟨f, hf, fm⟩ := B.i10 b c BC ⟨b2, c2, bc⟩
  obtain ⟨P, hP⟩ := perp_exists B (between_same_line_in a d b AB ⟨hd, a1, b1⟩)
  obtain ⟨Q, hQ⟩ := perp_exists B (between_same_line_in b f c BC ⟨hf, b2, c2⟩)
  -- the two perpendiculars meet
  have meet : ∃ o : Point, o.onLine P ∧ o.onLine Q := by
    by_contra no
    have dQ : ¬ d.onLine Q := fun k => no ⟨d, hP.2.1, k⟩
    have hPQ : ¬ P.intersectsLine Q := fun k => no (intersection_lines P Q k)
    have hQP : ¬ Q.intersectsLine P := fun k => hPQ (intersection_symm Q P k)
    have hQA : Q.intersectsLine AB := by
      by_contra k
      have := parallel_line_unique d Q AB P ⟨dQ, hP.1, hP.2.1, k, hQP⟩
      exact hP.off B (this ▸ b1) (between_symm b d a (between_symm a d b hd).1).2.1 b1
    obtain ⟨k, k1, k2⟩ := intersection_lines Q AB hQA
    have kP : ¬ k.onLine P := fun h => no ⟨k, h, k1⟩
    have kd : k ≠ d := fun h => kP (h ▸ hP.2.1)
    obtain ⟨R, hR⟩ := perp_exists B k2
    have hPR : ¬ P.intersectsLine R := by
      intro h
      obtain ⟨x, x1, x2⟩ := intersection_lines P R h
      exact perp_no_meet B hP hR kd.symm x1 x2
    have hRQ : R = Q := parallel_line_unique k P R Q ⟨kP, hR.2.1, k1, hPR, hPQ⟩
    subst hRQ
    by_cases hkf : k = f
    · subst hkf
      exact n1 (perp_unique B hR.symm hQ.symm)
    · exact perp_no_meet B hR.symm hQ.symm hkf b1 b2
  obtain ⟨o, o1, o2⟩ := meet
  have r1 := bisector B a1 b1 hd dm hP o1
  have r2 := bisector B b2 c2 hf fm hQ o2
  have oa : o ≠ a := fun k => hP.symm.off B a1 (between_symm a d b hd).2.1 (k ▸ o1)
  obtain ⟨α, h1, h2⟩ := circle_from_points o a oa
  exact ⟨o, α, h1, h2, point_on_circle_if o a b α ⟨h1, h2, r1.symm⟩, point_on_circle_if o a c α ⟨h1, h2, by linarith⟩⟩

end Elements.Book3
