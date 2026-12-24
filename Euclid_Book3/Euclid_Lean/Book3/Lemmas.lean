-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346)
--
-- Two facts that Euclid reads off the figure and that System E does not list, proved here from its axioms:
-- a segment has only one midpoint, and only one perpendicular can be drawn to a line at a point.
import SystemE
import Mathlib.Tactic.Linarith

namespace Elements.Book3

/-- A segment has only one midpoint. -/
theorem midpoint_unique (c e f g : Point) (L : Line)
    (hc : c.onLine L) (he : e.onLine L)
    (hf : between c f e) (hg : between c g e)
    (hfm : |(c─f)| = |(f─e)|) (hgm : |(c─g)| = |(g─e)|) : f = g :=
by
  have hfL := between_same_line_in c f e L ⟨hf, hc, he⟩
  have hgL := between_same_line_in c g e L ⟨hg, hc, he⟩
  have sf := between_if c f e hf
  have sg := between_if c g e hg
  have hcf := (between_symm c f e hf).2.1
  have hcg := (between_symm c g e hg).2.1
  by_cases h : f = g
  · exact h
  · rcases between_points c f g L ⟨hcf, h, fun q => hcg q.symm, hc, hfL, hgL⟩ with h1 | h1 | h1
    · have := between_if c f g h1
      exact zero_segment_if f g (by linarith)
    · exact absurd (between_trans_out f c g e ⟨h1, hg⟩) (between_symm c f e hf).2.2.2
    · have := between_if c g f h1
      exact (zero_segment_if g f (by linarith)).symm

/-- One half of the next lemma: `p` and `q` on one side of `AB`, `q` on the same side of `M` as `x`. -/
theorem perpendicular_unique_aux (x d p q : Point) (AB M : Line)
    (hx : x.onLine AB) (hd : d.onLine AB) (hxd : d ≠ x)
    (hp : ¬ p.onLine AB) (hdM : d.onLine M) (hpM : p.onLine M)
    (hpr : ∠ x:d:p = ∟) (hqr : ∠ x:d:q = ∟)
    (hpq : p.sameSide q AB) (hxq : x.sameSide q M) : q.onLine M :=
by
  have hdp : d ≠ p := fun h => hp (h ▸ hd)
  have hqAB := same_side_not_on_line q p AB (same_side_symm p q AB hpq)
  have hqM := same_side_not_on_line q x M (same_side_symm x q M hxq)
  have hdq : d ≠ q := fun h => hqAB (h ▸ hd)
  have hne : AB ≠ M := fun h => hp (h ▸ hpM)
  have hs := sum_angles_onlyif d x p q AB M
    ⟨hd, hdM, hx, hpM, hxd, hdp, hqAB, hqM, hne, hxq, hpq⟩
  have hsy := angle_symm q d p ⟨fun h => hdq h.symm, hdp⟩
  exact (degenerated_angle_onlyif d p q M ⟨hdp, hdq, hdM, hpM, by linarith⟩).1

/-- Only one line can be drawn square to `AB` at `d`: if `p` and `q` both make right angles there, `q` lies
    on the line `M` through `d` and `p`. -/
theorem perpendicular_unique (x y d p q : Point) (AB M : Line)
    (hx : x.onLine AB) (hy : y.onLine AB) (hb : between x d y)
    (hp : ¬ p.onLine AB) (hq : ¬ q.onLine AB)
    (hdM : d.onLine M) (hpM : p.onLine M)
    (hpr : ∠ x:d:p = ∟) (hqr : ∠ x:d:q = ∟) : q.onLine M :=
by
  have hd := between_same_line_in x d y AB ⟨hb, hx, hy⟩
  have hxd := (between_symm x d y hb).2.1
  have hyd := (between_symm y d x (between_symm x d y hb).1).2.1
  have hdp : d ≠ p := fun h => hp (h ▸ hd)
  have hdq : d ≠ q := fun h => hq (h ▸ hd)
  have hxM : ¬ x.onLine M := fun h =>
    hp (two_points_determine_line x d AB M ⟨⟨hx, hd, hxd⟩, h, hdM⟩ ▸ hpM)
  have hyM : ¬ y.onLine M := fun h =>
    hp (two_points_determine_line y d AB M ⟨⟨hy, hd, hyd⟩, h, hdM⟩ ▸ hpM)
  -- the claim for any point of `M` on `q`'s side of `AB`
  have key : ∀ r : Point, ¬ r.onLine AB → r.onLine M → ∠ x:d:r = ∟ → r.sameSide q AB → q.onLine M := by
    intro r hr hrM hrr hrq
    by_cases hqM : q.onLine M
    · exact hqM
    · have hdr : d ≠ r := fun h => hr (h ▸ hd)
      rcases same_side_pigeon_hole x y q M ⟨hxM, hyM, hqM⟩ with h | h | h
      · exact absurd h (pasch_3 x d y M ⟨hb, hdM⟩)
      · exact perpendicular_unique_aux x d r q AB M hx hd (fun h => hxd h.symm) hr hdM hrM hrr hqr hrq h
      · have e1 := perpendicular_onlyif x y d r AB ⟨hx, hy, hb, hr, hrr⟩
        have e2 := perpendicular_onlyif x y d q AB ⟨hx, hy, hb, hq, hqr⟩
        have s1 := angle_symm r d y ⟨fun h => hdr h.symm, fun h => hyd h.symm⟩
        have s2 := angle_symm q d y ⟨fun h => hdq h.symm, fun h => hyd h.symm⟩
        exact perpendicular_unique_aux y d r q AB M hy hd (fun h => hyd h.symm) hr hdM hrM
          (by linarith) (by linarith) hrq h
  obtain ⟨r, hrM, hpdr⟩ := extend_point M p d ⟨hpM, hdM, fun h => hdp h.symm⟩
  have hdr : d ≠ r := (between_symm r d p (between_symm p d r hpdr).1).2.1.symm
  have hr : ¬ r.onLine AB := fun h =>
    hp (between_same_line_out r d p AB ⟨(between_symm p d r hpdr).1, h, hd⟩)
  rcases same_side_pigeon_hole p r q AB ⟨hp, hr, hq⟩ with h | h | h
  · exact absurd h (pasch_3 p d r AB ⟨hpdr, hd⟩)
  · exact key p hp hpM hpr h
  · have t1 := angle_symm x d p ⟨hxd, hdp⟩
    have t2 := perpendicular_onlyif p r d x M ⟨hpM, hrM, hpdr, hxM, by linarith⟩
    exact key r hr hrM (by linarith) h

end Elements.Book3
