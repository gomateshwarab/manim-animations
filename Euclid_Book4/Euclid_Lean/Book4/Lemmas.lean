-- Status: compiled with Lean 4.19.0 on 2026-12-25 (GitHub Actions, workflow euclid-lean.yml, run 51647164606)
--
-- Shared steps for IV.1 to IV.5, proved from System E, Book III's lemmas and the Book I results in `FromBookI.lean`.
import SystemE
import Book3.Circles
import Book4.FromBookI
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem tri_ncol {a b c : Point} {AB BC CA : Line} (h : formTriangle a b c AB BC CA) : ¬ Col a b c := by
  obtain ⟨⟨a1, b1, ab⟩, b2, c2, c3, a3, n1, n2, n3⟩ := h
  refine not_col a1 b1 ab (fun k => ?_)
  by_cases bc : b = c
  · exact n3 (two_points_determine_line a b CA AB ⟨⟨a3, bc ▸ c3, ab⟩, a1, b1⟩)
  · exact n1 (two_points_determine_line b c AB BC ⟨⟨b1, k, bc⟩, b2, c2⟩)

/-- Two points on one ray from a point `v` of `N` lie on one side of `N`. -/
theorem ray_side {v p q : Point} {M N : Line} (hv : v.onLine N) (hv' : v.onLine M) (hp : p.onLine M) (hq : q.onLine M)
    (pN : ¬ p.onLine N) (qv : q ≠ v) (h : ¬ between p v q) : p.sameSide q N := by
  by_contra k
  have pv : p ≠ v := fun e => pN (e ▸ hv)
  have pq : p ≠ q := fun e => k (e ▸ same_side_rfl p N pN)
  exact h (pasch_4 p v q N M ⟨fun e => pN (e ▸ hp), hv, hv', ⟨hp, hq, pq⟩, pv, qv, k⟩)

/-- I.23, for a proper angle: the copy lies on the chosen side of the line. -/
theorem copy_angle (B : BookI) {a b p q r x : Point} {L : Line} (ha : a.onLine L) (hb : b.onLine L) (ab : a ≠ b)
    (n : ¬ Col q p r) (hx : ¬ x.onLine L) : ∃ f : Point, f.sameSide x L ∧ ∠ f:a:b = ∠ p:q:r := by
  obtain ⟨X, x1, x2⟩ := line_from_points q p (ne12 n)
  obtain ⟨Y, y1, y2⟩ := line_from_points q r (ne13 n)
  obtain ⟨f, fa, fs, fe⟩ := B.i23 a b q p r x L X Y
    ⟨⟨ha, hb, ab⟩, ⟨⟨x2, x1, (ne12 n).symm⟩, ⟨y1, y2, ne13 n⟩⟩, hx⟩
  have pos := ang_pos n
  have lt := ang_lt n
  rcases fs with k | k
  · exfalso
    by_cases b' : between f a b
    · linarith [flat_angle_onlyif f a b b']
    · linarith [degenerated_angle_if a f b L ⟨fa.symm, ab, ha, k, hb, b'⟩]
  · exact ⟨f, k, fe⟩

/-- I.9, with the whole angle as twice its half. -/
theorem bisect (hI9 : I9) {a b c : Point} {X Y : Line} (a1 : a.onLine X) (b1 : b.onLine X) (ab : a ≠ b)
    (a2 : a.onLine Y) (c2 : c.onLine Y) (ac' : a ≠ c) (XY : X ≠ Y) :
    ∃ f : Point, f.sameSide c X ∧ f.sameSide b Y ∧ ∠ b:a:c = ∠ b:a:f + ∠ b:a:f ∧ ∠ c:a:f = ∠ b:a:f := by
  obtain ⟨f, f1, f2, fe⟩ := hI9 a b c X Y ⟨⟨⟨b1, a1, ab.symm⟩, ⟨a2, c2, ac'⟩⟩, XY⟩
  have fX := same_side_not_on_line f c X f1
  have fY := same_side_not_on_line f b Y f2
  have fa : f ≠ a := fun e => fX (e ▸ a1)
  have s := sum_angles_onlyif a b c f X Y
    ⟨a1, a2, b1, c2, ab, ac', fX, fY, XY, same_side_symm f b Y f2, same_side_symm f c X f1⟩
  exact ⟨f, f1, f2, by linarith [ac fa ac'.symm], fe.symm⟩

/-- From the point of contact `a` a chord can be drawn at any given angle with the tangent (I.23). -/
theorem chord_angle (B : BookI) {o a t p q r : Point} {L : Line} {α : Circle} (ho : o.isCentre α)
    (h : touchesAt L α a) (ht : t.onLine L) (hta : t ≠ a) (n : ¬ Col q p r) :
    ∃ c : Point, c.onCircle α ∧ c.sameSide o L ∧ ∠ c:a:t = ∠ p:q:r := by
  have hin := center_inside_circle o α ho
  have oa := (on_ne_in h.2.1 hin).symm
  have oL : ¬ o.onLine L := fun k => (h.2.2 o ⟨k, oa⟩).1 hin
  obtain ⟨f, fs, fe⟩ := copy_angle B h.1 ht hta.symm n oL
  have fL := same_side_not_on_line f o L fs
  have fa : f ≠ a := fun e => fL (e ▸ h.1)
  obtain ⟨K, k1, k2⟩ := line_from_points a f fa.symm
  obtain ⟨M, m1, m2⟩ := line_from_points o a oa
  have cut := other_cuts B ho h.2.1 m1 (touches_perp B ho h m1 m2) k1 (fun e => fL (e ▸ k2))
  obtain ⟨u, v, hu, uK, hv, vK, uv⟩ := intersections_circle_line α K cut
  obtain ⟨c, hc, cK, ca⟩ : ∃ c : Point, c.onCircle α ∧ c.onLine K ∧ c ≠ a := by
    by_cases e : u = a
    · exact ⟨v, hv, vK, fun k => uv (e.trans k.symm)⟩
    · exact ⟨u, hu, uK, e⟩
  have cL : ¬ c.onLine L := fun k => (h.2.2 c ⟨k, ca⟩).2 hc
  have cs := touches_side h (on_not_out hc) hin cL oL
  have nb : ¬ between c a f := fun b => pasch_3 c a f L ⟨b, h.1⟩
    (same_side_trans o c f L ⟨same_side_symm c o L cs, same_side_symm f o L fs⟩)
  exact ⟨c, hc, cs, (ang_ray (c := t) ⟨K, k1, cK, k2⟩ ca fa nb hta).trans fe⟩

/-- Of two rays `ap`, `aq` on one side of `L`, the one with the larger angle from `t` lies beyond the other. -/
theorem opp_of_lt {a t p q : Point} {L M : Line} (ha : a.onLine L) (ht : t.onLine L) (hat : a ≠ t)
    (hs : p.sameSide q L) (m1 : a.onLine M) (m2 : p.onLine M) (h : ∠ t:a:p < ∠ t:a:q) : q.opposingSides t M := by
  have pL := same_side_not_on_line p q L hs
  have qL := same_side_not_on_line q p L (same_side_symm p q L hs)
  have pa : p ≠ a := fun e => pL (e ▸ ha)
  have qa : q ≠ a := fun e => qL (e ▸ ha)
  have tM : ¬ t.onLine M := fun k => pL (two_points_determine_line a t M L ⟨⟨m1, k, hat⟩, ha, ht⟩ ▸ m2)
  have qM : ¬ q.onLine M := by
    intro k
    have := ang_ray (c := t) ⟨M, m1, m2, k⟩ pa qa (fun b => pasch_3 p a q L ⟨b, ha⟩ hs) hat.symm
    linarith [ac pa hat.symm, ac qa hat.symm]
  refine ⟨qM, tM, fun k => ?_⟩
  have := ang_in ha ht hat hs m1 m2 (same_side_symm q t M k)
  linarith [ang0 q a p]

/-- A corner of the figure round the circle. `L` touches at `b`; on the side `t` there is a point `m` of `L` from
    which a second tangent, touching at `g`, makes the given angle with `L`. The outside angle is halved (I.9) and
    copied at the centre (I.23); the second tangent is the reflection of `L` in the line `om`. -/
theorem corner (B : BookI) (hI9 : I9) {o b t p q r : Point} {L M : Line} {α : Circle} (ho : o.isCentre α)
    (h : touchesAt L α b) (ht : t.onLine L) (htb : t ≠ b) (n : ¬ Col q p r) (oM : o.onLine M) (bM : b.onLine M) :
    ∃ (m g : Point) (T : Line), m.onLine L ∧ m.sameSide t M ∧ touchesAt T α g ∧ m.onLine T ∧ g.sameSide o L ∧
      ∠ g:m:b = ∠ p:q:r := by
  have hin := center_inside_circle o α ho
  have ob := (on_ne_in h.2.1 hin).symm
  have P := touches_perp B ho h oM bM
  have tM := P.symm.off B ht htb
  have oL := P.off B oM ob
  -- half of the outside angle
  obtain ⟨QR, q1, r1⟩ := line_from_points q r (ne13 n)
  obtain ⟨s, s1, hs⟩ := extend_point QR r q ⟨r1, q1, (ne13 n).symm⟩
  obtain ⟨QP, q2, p2⟩ := line_from_points q p (ne12 n)
  have sq := (between_symm s q r (between_symm r q s hs).1).2.1
  have ne : QP ≠ QR := fun e => n ⟨QR, q1, e ▸ p2, r1⟩
  obtain ⟨w, w1, _, we, _⟩ := bisect hI9 q2 p2 (ne12 n) q1 s1 sq.symm ne
  have l := ang_lin B hs (ne12 n).symm
  have c1 := ac (ne13 n).symm (ne12 n).symm
  have c2 := ac sq (ne12 n).symm
  have pos := ang_pos n
  have lt := ang_lt n
  have nw : ¬ Col q p w := not_col q2 p2 (ne12 n) (same_side_not_on_line w s QP w1)
  -- the line `om`
  obtain ⟨x, xs, xe⟩ := copy_angle B oM bM ob nw tM
  have xM := same_side_not_on_line x t M xs
  have xo : x ≠ o := fun e => xM (e ▸ oM)
  obtain ⟨X, oX, xX⟩ := line_from_points o x xo.symm
  have r0 := P.2.2 t o ht oM htb ob
  have c3 := ac ob.symm xo
  obtain ⟨m, mL, mX, ms⟩ := lines_intersect t b o x L M X
    ⟨ht, h.1, bM, oM, oX, xX, ob.symm, same_side_symm x t M xs, by linarith⟩
  have mM := same_side_not_on_line m t M ms
  have mb : m ≠ b := fun e => mM (e ▸ bM)
  have mo : m ≠ o := fun e => mM (e ▸ oM)
  have mx : ¬ between m o x := fun k => pasch_3 m o x M ⟨k, oM⟩
    (same_side_trans t m x M ⟨same_side_symm m t M ms, same_side_symm x t M xs⟩)
  have a1 := ang_ray (c := b) ⟨X, oX, mX, xX⟩ mo xo mx ob.symm
  have a2 := P.2.2 m o mL oM mb ob
  have a3 := angsum B (right_not_col B mb.symm ob.symm a2)
  have c4 := ac mb ob
  have bX : ¬ b.onLine X := fun k => mM (two_points_determine_line o b X M ⟨⟨oX, k, ob⟩, oM, bM⟩ ▸ mX)
  -- the second tangent
  obtain ⟨g, hg, gs, ge, _⟩ := mirror B ho oX mX mo.symm h.2.1 bX
  have gb : g ≠ b := fun e => gs.2.2 (e ▸ same_side_rfl g X gs.1)
  have go := on_ne_in hg hin
  have gm : g ≠ m := fun e => gs.1 (e ▸ mX)
  have rr := rad ho hg h.2.1
  have e1 := sss B (a := g) (b := m) (c := o) (a' := b) (b' := m) (c' := o) gm go
    (by linarith [dc g m, dc b m]) (by linarith [dc g o, dc b o]) rfl
  have e2 := sss B (a := m) (b := g) (c := o) (a' := m) (b' := b) (c' := o) gm.symm mo ge rfl
    (by linarith [dc g o, dc b o])
  obtain ⟨T, mT, gT⟩ := line_from_points m g gm.symm
  obtain ⟨G, oG, gG⟩ := line_from_points o g go.symm
  have touch := perp_touches B ho hg oG (perp_mk B gT gG mT oG gm.symm go.symm (by linarith))
  have gL : ¬ g.onLine L := fun k => (h.2.2 g ⟨k, gb⟩).2 hg
  -- `om` runs inside the angle `gmb`
  obtain ⟨Z, gZ, bZ⟩ := line_from_points g b gb
  obtain ⟨k, kX, kZ⟩ := intersection_lines X Z (intersection_lines_opposing g b X Z ⟨gs, gZ, bZ⟩)
  have hk := pasch_4 g k b X Z ⟨fun e => bX (e ▸ bZ), kX, kZ, ⟨gZ, bZ, gb⟩, fun e => gs.1 (e ▸ kX),
    fun e => bX (e ▸ kX), gs.2.2⟩
  have kin := circle_points_between g b k α ⟨on_not_out hg, on_not_out h.2.1, hk⟩
  have mout := h.2.2 m ⟨mL, mb⟩
  have km : k ≠ m := fun e => mout.1 (e ▸ kin)
  have nb : ¬ between k m o := fun j => mout.1 (circle_points_between k o m α ⟨in_not_out kin, in_not_out hin, j⟩)
  have sp := ang_split hk (fun j => not_col mL h.1 mb gL j.rot.rot.swap : ¬ Col m g b)
  have y1 := ang_ray (c := g) ⟨X, mX, kX, oX⟩ km mo.symm nb gm
  have y2 := ang_ray (c := b) ⟨X, mX, kX, oX⟩ km mo.symm nb mb.symm
  refine ⟨m, g, T, mL, ms, touch, mT, touches_side h (on_not_out hg) hin gL oL, ?_⟩
  linarith [ac km gm, ac mo.symm gm, ac mb.symm mo.symm]

/-- The perpendicular from `o` falls on the ray `bp` when the angle `obp` is acute. -/
theorem foot_ray (B : BookI) {o b p h : Point} {L H : Line} (bL : b.onLine L) (pL : p.onLine L) (pb : p ≠ b)
    (oL : ¬ o.onLine L) (oH : o.onLine H) (P : Perp L H h) (lt : ∠ o:b:p < ∟) : h ≠ b ∧ ∠ o:b:h = ∠ o:b:p := by
  have ob : o ≠ b := fun e => oL (e ▸ bL)
  have oh : o ≠ h := fun e => oL (e ▸ P.1)
  have c1 := ac ob pb
  have hb : h ≠ b := by
    rintro rfl
    linarith [P.2.2 p o pL oH pb ob]
  refine ⟨hb, ?_⟩
  by_cases k : between h b p
  · exfalso
    have l := ang_lin B k ob
    have s := angsum B (fun j => not_col bL P.1 hb.symm oL j.rot : ¬ Col o b h)
    linarith [P.2.2 b o bL oH hb.symm oh, ac ob hb, ang0 h o b, ac hb.symm oh]
  · linarith [ang_ray (c := o) ⟨L, bL, P.1, pL⟩ hb pb k ob, ac ob hb]

/-- A point on the bisector of an angle is equally far from its sides (I.26). -/
theorem equal_feet (B : BookI) {o b p q h k : Point} {L M H K : Line} (bL : b.onLine L) (pL : p.onLine L) (pb : p ≠ b)
    (bM : b.onLine M) (qM : q.onLine M) (qb : q ≠ b) (oL : ¬ o.onLine L) (oM : ¬ o.onLine M)
    (oH : o.onLine H) (P : Perp L H h) (oK : o.onLine K) (Q : Perp M K k)
    (e : ∠ o:b:p = ∠ o:b:q) (lt : ∠ o:b:p < ∟) : |(o─h)| = |(o─k)| := by
  have r1 := foot_ray B bL pL pb oL oH P lt
  have r2 := foot_ray B bM qM qb oM oK Q (by linarith)
  have oh : o ≠ h := fun j => oL (j ▸ P.1)
  have ok : o ≠ k := fun j => oM (j ▸ Q.1)
  obtain ⟨X, Y, Z, t⟩ := tri (fun j => not_col bL P.1 r1.1.symm oL j.rot : ¬ Col o b h)
  obtain ⟨X', Y', Z', t'⟩ := tri (fun j => not_col bM Q.1 r2.1.symm oM j.rot : ¬ Col o b k)
  have a1 := P.2.2 b o bL oH r1.1.symm oh
  have a2 := Q.2.2 b o bM oK r2.1.symm ok
  exact (B.i26 o b h o b k X Y Z X' Y' Z' ⟨t, t', by linarith, by linarith, Or.inr rfl⟩).2.2.1

end Elements.Book4
