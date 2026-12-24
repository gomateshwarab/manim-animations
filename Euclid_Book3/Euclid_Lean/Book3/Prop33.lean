-- Film: III.33 Building a Segment Containing a Given Angle.mp4   (scene III33 in III33.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
import SystemE
import Book3.Circles
import Book3.Prop21
import Book3.Prop25
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_33 (B : BookI) : ∀ (a b c d e : Point) (AB CD CE : Line),
  distinctPointsOnLine a b AB ∧ formRectilinearAngle d c e CD CE ∧ ∠ d:c:e > 0 ∧ ∠ d:c:e < ∟ + ∟ →
  ∃ (g : Point) (α : Circle), chord a b AB α ∧ g.onCircle α ∧ ¬(g.onLine AB) ∧
    ∀ p : Point, p.onCircle α ∧ p.sameSide g AB → ∠ a:p:b = ∠ d:c:e := by
  rintro a b c d e AB CD CE ⟨hab, ⟨⟨d1, c1, dc'⟩, ⟨c2, e2, ce⟩⟩, h0, h2⟩
  -- an isosceles triangle c, d, e' with the given angle at c; its base angles are equal
  obtain ⟨x, xL, hx⟩ := extend_point CE e c ⟨e2, c2, ce.symm⟩
  obtain ⟨γ, g1, g2⟩ := circle_from_points c d dc'.symm
  have cin := center_inside_circle c γ g1
  have hx' := (between_symm e c x hx).1
  have cx : c ≠ x := (between_symm x c e hx').2.1.symm
  obtain ⟨e', k1, k2, k3⟩ := intersection_circle_line_extending_points γ CE c x ⟨cin, c2, xL, cx⟩
  have ne' : ¬ between e' c e := between_not_trans x c e' e ⟨(between_symm e' c x k3).1, hx'⟩
  have e'c := on_ne_in k1 cin
  have q1 := ang_ray (v := c) (p := e') (q := e) (c := d) ⟨CE, c2, k2, e2⟩ e'c ce.symm ne' dc'
  have q2 : ∠ d:c:e' = ∠ d:c:e := by rw [ac dc' e'c, q1]; exact ac ce.symm dc'
  have nc : ¬ Col c d e' := by
    rcases ang_cases B dc'.symm e'c.symm with ⟨n, _⟩ | ⟨_, p, _⟩ | ⟨_, p, _⟩
    · exact n
    · linarith
    · linarith
  have i := iso B (rad g1 g2 k1) dc'.symm (ne23 nc)
  have s := angsum B nc
  have w1 := ac e'c dc'
  have w2 := ac (ne23 nc) e'c.symm
  have p1 := ang_pos (fun q => nc q.swap : ¬ Col d c e')
  -- copy the base angle at a and at b, on one side of ab (I.23)
  obtain ⟨U, u1, u2⟩ := line_from_points d e' (ne23 nc)
  obtain ⟨V, hV⟩ := perp_exists B hab.1
  obtain ⟨y, hy, yV⟩ := exists_distincts_points_on_line V a
  have yn := hV.off B yV hy.symm
  obtain ⟨f, fa, hf, ef⟩ := B.i23 a b d c e' y AB CD U ⟨hab, ⟨⟨c1, d1, dc'.symm⟩, ⟨u1, u2, ne23 nc⟩⟩, yn⟩
  obtain ⟨h, hb, hh, eh⟩ := B.i23 b a d c e' y AB CD U
    ⟨⟨hab.2.1, hab.1, hab.2.2.symm⟩, ⟨⟨c1, d1, dc'.symm⟩, ⟨u1, u2, ne23 nc⟩⟩, yn⟩
  have prop : ∀ u v w : Point, u.onLine AB → v.onLine AB → u ≠ v → w ≠ u → ∠ w:u:v = ∠ c:d:e' → ¬ w.onLine AB := by
    intro u v w hu hv huv hwu e1 hw
    rcases ang_cases B hwu.symm huv with ⟨n, _⟩ | ⟨_, p, _⟩ | ⟨_, p, _⟩
    · exact n ⟨AB, hu, hw, hv⟩
    · linarith
    · linarith
  have sf : f.sameSide y AB := hf.resolve_left (prop a b f hab.1 hab.2.1 hab.2.2 fa ef)
  have sh : h.sameSide y AB := hh.resolve_left (prop b a h hab.2.1 hab.1 hab.2.2.symm hb eh)
  have sfh := same_side_trans y f h AB ⟨same_side_symm f y AB sf, same_side_symm h y AB sh⟩
  obtain ⟨AF, v1, v2⟩ := line_from_points a f fa.symm
  obtain ⟨BH, v3, v4⟩ := line_from_points b h hb.symm
  have w3 := ac hab.2.2 hb
  obtain ⟨g, gF, gH, sg⟩ := lines_intersect f a b h AF AB BH
    ⟨v2, v1, hab.1, hab.2.1, v3, v4, hab.2.2, sfh, by linarith⟩
  have gn := same_side_not_on_line g f AB sg
  have ga : g ≠ a := fun k => gn (k ▸ hab.1)
  have gb : g ≠ b := fun k => gn (k ▸ hab.2.1)
  have sgh := same_side_trans f g h AB ⟨same_side_symm g f AB sg, sfh⟩
  have r1 := ang_ray (v := a) (p := f) (q := g) (c := b) ⟨AF, v1, v2, gF⟩ fa ga
    (fun k => pasch_3 f a g AB ⟨k, hab.1⟩ (same_side_symm g f AB sg)) hab.2.2.symm
  have r2 := ang_ray (v := b) (p := h) (q := g) (c := a) ⟨BH, v3, v4, gH⟩ hb gb
    (fun k => pasch_3 h b g AB ⟨k, hab.2.1⟩ (same_side_symm g h AB sgh)) hab.2.2
  have ng : ¬ Col a b g := not_col hab.1 hab.2.1 hab.2.2 gn
  have sg' := angsum B ng
  have w4 := ac hab.2.2 gb
  have w5 := ac gb.symm ga.symm
  -- the circle about the triangle (III.25); the angle is the same all along the arc (III.21)
  obtain ⟨X, Y, Z, t⟩ := tri ng
  obtain ⟨o, α, ho, ha, hb', hg⟩ := proposition_25 B a b g X Y Z
    ⟨t.1, t.2.1, t.2.2.1, t.2.2.2.1, t.2.2.2.2.1, t.2.2.2.2.2⟩
  refine ⟨g, α, ⟨hab, ha, hb'⟩, hg, gn, fun p ⟨hp, sp⟩ => ?_⟩
  have := proposition_21 B g p a b AB α ⟨⟨o, ho⟩, ⟨hab, ha, hb'⟩, hg, hp, same_side_symm p g AB sp⟩
  linarith

end Elements.Book3
