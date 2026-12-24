-- Film: III.34 Cutting a Segment Containing a Given Angle.mp4   (scene III34 in III34.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
import SystemE
import Book3.Circles
import Book3.Prop32
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_34 (B : BookI) : ∀ (c d e : Point) (CD CE : Line) (α : Circle),
  hasCentre α ∧ formRectilinearAngle d c e CD CE ∧ ∠ d:c:e > 0 ∧ ∠ d:c:e < ∟ + ∟ →
  ∃ (a b g : Point) (AB : Line), chord a b AB α ∧ g.onCircle α ∧ ¬(g.onLine AB) ∧
    ∀ p : Point, p.onCircle α ∧ p.sameSide g AB → ∠ a:p:b = ∠ d:c:e := by
  rintro c d e CD CE α ⟨⟨o, ho⟩, hrect, h0, h2⟩
  -- a tangent at a point b of the circle
  obtain ⟨b, hb⟩ := exists_point_on_circle α
  have ob := (on_ne_in hb (center_inside_circle o α ho)).symm
  obtain ⟨M, m1, m2⟩ := line_from_points o b ob
  obtain ⟨L, hL⟩ := perp_exists B m2
  have ht := perp_touches B ho hb m1 hL.symm
  have on' := hL.symm.off B m1 ob
  obtain ⟨f, hf, fL⟩ := exists_distincts_points_on_line L b
  -- the given angle copied at b (I.23)
  obtain ⟨x, xb, hx, ex⟩ := B.i23 b f c d e o L CD CE ⟨⟨ht.1, fL, hf⟩, hrect, on'⟩
  have xn : ¬ x.onLine L := by
    intro k
    rcases ang_cases B xb.symm hf with ⟨n, _⟩ | ⟨_, p, _⟩ | ⟨_, p, _⟩
    · exact n ⟨L, ht.1, k, fL⟩
    · linarith
    · linarith
  have sx := hx.resolve_left xn
  obtain ⟨X, x1, x2⟩ := line_from_points b x xb.symm
  have XL : X ≠ L := fun k => xn (k ▸ x2)
  -- its side cuts the circle again (III.16)
  obtain ⟨p, q, hp, pX, hq, qX, pq⟩ := intersections_circle_line α X (other_cuts B ho hb m1 hL.symm x1 XL)
  obtain ⟨g, hg, gX, gb⟩ : ∃ g : Point, g.onCircle α ∧ g.onLine X ∧ g ≠ b := by
    by_cases k : p = b
    · exact ⟨q, hq, qX, fun h => pq (k.trans h.symm)⟩
    · exact ⟨p, hp, pX, k⟩
  have gn : ¬ g.onLine L := fun k => (ht.2.2 g ⟨k, gb⟩).2 hg
  have sg := touches_side ht (on_not_out hg) (center_inside_circle o α ho) gn on'
  have sxg := same_side_trans o x g L ⟨same_side_symm x o L sx, same_side_symm g o L sg⟩
  have r := ang_ray (v := b) (p := x) (q := g) (c := f) ⟨X, x1, x2, gX⟩ xb gb
    (fun k => pasch_3 x b g L ⟨k, ht.1⟩ sxg) hf.symm
  have fX : ¬ f.onLine X := fun k => XL (two_points_determine_line b f X L ⟨⟨x1, k, hf⟩, ht.1, fL⟩)
  have hch : chord b g X α := ⟨⟨x1, gX, gb.symm⟩, hb, hg⟩
  -- the arc on the other side of the chord from f
  obtain ⟨u, v, hu, hv, suv, _, _⟩ := both_sides B hch
  obtain ⟨w, hw, sw⟩ : ∃ w : Point, w.onCircle α ∧ w.opposingSides f X := by
    by_cases k : u.sameSide f X
    · refine ⟨v, hv, suv.2.1, fX, fun k' => suv.2.2 ?_⟩
      exact same_side_trans f u v X ⟨same_side_symm u f X k, same_side_symm v f X k'⟩
    · exact ⟨u, hu, suv.1, fX, k⟩
  refine ⟨b, g, w, X, hch, hw, sw.1, fun p ⟨hp, sp⟩ => ?_⟩
  have := tangent_alternate B ho ht fL hf.symm hch hp
    ⟨same_side_not_on_line p w X sp, fX, fun k => sw.2.2 (same_side_trans p w f X ⟨sp, k⟩)⟩
  linarith

end Elements.Book3
