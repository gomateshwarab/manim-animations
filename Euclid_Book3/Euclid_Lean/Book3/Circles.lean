-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
--
-- Circle facts for III.7 to III.37: radii, tangents, halved chords, and the angle at the centre against the angle at
-- the circumference in every position (the content of III.20 and III.31).
import SystemE
import Book3.PropDefs
import Book3.Triangles
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Elements.Book3

theorem rad {e a b : Point} {α : Circle} (he : e.isCentre α) (ha : a.onCircle α) (hb : b.onCircle α) :
    |(e─a)| = |(e─b)| := point_on_circle_onlyif e b a α ⟨he, hb, ha⟩

theorem in_lt {e a b : Point} {α : Circle} (he : e.isCentre α) (ha : a.onCircle α) (hb : b.insideCircle α) :
    |(e─b)| < |(e─a)| := point_in_circle_onlyif e a b α ⟨he, ha, hb⟩

theorem out_gt {e a b : Point} {α : Circle} (he : e.isCentre α) (ha : a.onCircle α) (hb : b.outsideCircle α) :
    |(e─a)| < |(e─b)| := by
  rcases lt_trichotomy (|(e─a)|) (|(e─b)|) with h | h | h
  · exact h
  · exact absurd (point_on_circle_if e a b α ⟨he, ha, h.symm⟩) hb.2
  · exact absurd (point_in_circle_if e a b α ⟨he, ha, h⟩) hb.1

theorem gt_out {e a b : Point} {α : Circle} (he : e.isCentre α) (ha : a.onCircle α) (h : |(e─a)| < |(e─b)|) :
    b.outsideCircle α :=
  ⟨fun k => by linarith [in_lt he ha k], fun k => by linarith [rad he ha k]⟩

theorem le_of_not_in {e a b : Point} {α : Circle} (he : e.isCentre α) (ha : a.onCircle α) (h : ¬ b.insideCircle α) :
    |(e─a)| ≤ |(e─b)| := by
  by_contra k
  push_neg at k
  exact h (point_in_circle_if e a b α ⟨he, ha, k⟩)

theorem le_of_not_out {e a b : Point} {α : Circle} (he : e.isCentre α) (ha : a.onCircle α) (h : ¬ b.outsideCircle α) :
    |(e─b)| ≤ |(e─a)| := by
  by_contra k
  push_neg at k
  exact h (gt_out he ha k)

theorem on_not_out {a : Point} {α : Circle} (h : a.onCircle α) : ¬ a.outsideCircle α := fun k => k.2 h
theorem in_not_out {a : Point} {α : Circle} (h : a.insideCircle α) : ¬ a.outsideCircle α := fun k => k.1 h

theorem on_ne_in {a b : Point} {α : Circle} (ha : a.onCircle α) (hb : b.insideCircle α) : a ≠ b :=
  fun e => inside_not_on_circle b α hb (e ▸ ha)

/-- The other end of the diameter from `a`. -/
theorem antipode {e a : Point} {α : Circle} {L : Line} (he : e.isCentre α) (ha : a.onCircle α) (heL : e.onLine L)
    (haL : a.onLine L) : ∃ d : Point, d.onCircle α ∧ d.onLine L ∧ between a e d := by
  have hin := center_inside_circle e α he
  obtain ⟨d, h1, h2, h3⟩ := intersection_circle_line_extending_points α L e a ⟨hin, heL, haL, (on_ne_in ha hin).symm⟩
  exact ⟨d, h1, h2, (between_symm d e a h3).1⟩

/-! ## Tangents -/

/-- III.16, first part, for any point of the circle. -/
theorem perp_touches (B : BookI) {e b : Point} {L M : Line} {α : Circle} (he : e.isCentre α) (hb : b.onCircle α)
    (heM : e.onLine M) (h : Perp L M b) : touchesAt L α b := by
  refine ⟨h.1, hb, fun q hq => gt_out he hb ?_⟩
  have heb : e ≠ b := (on_ne_in hb (center_inside_circle e α he)).symm
  have p := pyth B hq.2.symm heb.symm (h.2.2 q e hq.1 heM hq.2 heb)
  have := mul_pos (dpos hq.2.symm) (dpos hq.2.symm)
  apply sq_lt (d0 e q)
  rw [dc e b, dc e q]; linarith

/-- III.18, for the lines. -/
theorem touches_perp (B : BookI) {e b : Point} {L M : Line} {α : Circle} (he : e.isCentre α) (h : touchesAt L α b)
    (heM : e.onLine M) (hbM : b.onLine M) : Perp L M b := by
  have hin := center_inside_circle e α he
  have heb : e ≠ b := (on_ne_in h.2.1 hin).symm
  have heL : ¬ e.onLine L := fun k => (h.2.2 e ⟨k, heb⟩).1 hin
  obtain ⟨f, N, n1, hef, n2⟩ := foot B heL
  by_cases hfb : f = b
  · subst hfb
    have : N = M := two_points_determine_line e f N M ⟨⟨n1, n2.2.1, heb⟩, heM, hbM⟩
    exact this ▸ n2
  · exfalso
    have k1 := out_gt he h.2.1 (h.2.2 f ⟨n2.1, hfb⟩)
    have p := pyth B hfb hef.symm (n2.2.2 b e h.1 n1 (fun k => hfb k.symm) hef)
    have k2 := mul_pos (dpos hfb) (dpos hfb)
    have k3 : |(e─f)| < |(e─b)| := sq_lt (d0 e b) (by rw [dc e f, dc e b]; linarith)
    linarith

/-- III.16, second part: any other line through the point cuts the circle. -/
theorem other_cuts (B : BookI) {e b : Point} {L M K : Line} {α : Circle} (he : e.isCentre α) (hb : b.onCircle α)
    (heK : e.onLine K) (h : Perp L K b) (hbM : b.onLine M) (hne : M ≠ L) : M.intersectsCircle α := by
  have hin := center_inside_circle e α he
  have heb : e ≠ b := (on_ne_in hb hin).symm
  by_cases k : e.onLine M
  · exact intersection_circle_line_2 e α M ⟨hin, k⟩
  · obtain ⟨f, N, n1, hef, n2⟩ := foot B k
    by_cases hfb : f = b
    · subst hfb
      have : N = K := two_points_determine_line e f N K ⟨⟨n1, n2.2.1, heb⟩, heK, h.2.1⟩
      subst this
      exact absurd (perp_unique B n2.symm h.symm) hne
    · have p := pyth B hfb hef.symm (n2.2.2 b e hbM n1 (fun k => hfb k.symm) hef)
      have k2 := mul_pos (dpos hfb) (dpos hfb)
      have k3 : |(e─f)| < |(e─b)| := sq_lt (d0 e b) (by rw [dc e f, dc e b]; linarith)
      exact intersection_circle_line_2 f α M ⟨point_in_circle_if e b f α ⟨he, hb, k3⟩, n2.1⟩

/-- The circle lies on one side of a touching line. -/
theorem touches_side {p q b : Point} {L : Line} {α : Circle} (h : touchesAt L α b) (hp : ¬ p.outsideCircle α)
    (hq : q.insideCircle α) (hpL : ¬ p.onLine L) (hqL : ¬ q.onLine L) : p.sameSide q L := by
  by_contra k
  have hpq : p ≠ q := fun e => k (e ▸ same_side_rfl p L hpL)
  obtain ⟨M, m1, m2⟩ := line_from_points p q hpq
  obtain ⟨x, x1, x2⟩ := intersection_lines L M (intersection_lines_opposing p q L M ⟨⟨hpL, hqL, k⟩, m1, m2⟩)
  have hb := pasch_4 p x q L M ⟨fun e => hpL (e ▸ m1), x1, x2, ⟨m1, m2, hpq⟩, fun e => hpL (e ▸ x1),
    fun e => hqL (e ▸ x1), k⟩
  have hx := circle_points_between p q x α ⟨hp, in_not_out hq, hb⟩
  by_cases e : x = b
  · exact inside_not_on_circle x α hx (e ▸ h.2.1)
  · exact (h.2.2 x ⟨x1, e⟩).1 hx

/-! ## Chords -/

/-- The midpoint of a chord, with I.47 for the centre and any other point of the chord's line. -/
theorem midchord (B : BookI) {o a c : Point} {L : Line} {α : Circle} (ho : o.isCentre α) (h : chord a c L α) :
    ∃ m : Point, between a m c ∧ |(a─m)| = |(m─c)| ∧
      ∀ x : Point, x.onLine L → |(o─x)| * |(o─x)| = |(o─m)| * |(o─m)| + |(m─x)| * |(m─x)| := by
  obtain ⟨⟨haL, hcL, hac⟩, ha, hc⟩ := h
  obtain ⟨m, hm, hmm⟩ := B.i10 a c L ⟨haL, hcL, hac⟩
  have hmL := between_same_line_in a m c L ⟨hm, haL, hcL⟩
  refine ⟨m, hm, hmm, fun x hx => ?_⟩
  by_cases hom : o = m
  · subst hom; rw [dself o]; ring
  by_cases hxm : x = m
  · subst hxm; rw [dself x]; ring
  have r := mid_right B hm hmm (rad ho ha hc) hom
  have r' := right_move B hmL haL hx (between_symm a m c hm).2.1 hxm hom r
  have := pyth B (fun e => hxm e.symm) (fun e => hom e.symm) r'
  rw [dc o x, dc o m]; linarith

/-- The perpendicular from the centre halves a chord (III.3), with I.47. -/
theorem chord_sq (B : BookI) {e a b f : Point} {L : Line} {α : Circle} (he : e.isCentre α) (h : chord a b L α)
    (hf : between a f b) (hr : ∠ e:f:a = ∟) :
    |(a─b)| = |(a─f)| + |(a─f)| ∧ |(e─a)| * |(e─a)| = |(a─f)| * |(a─f)| + |(e─f)| * |(e─f)| := by
  obtain ⟨⟨haL, hbL, hab⟩, ha, hb⟩ := h
  have hfL := between_same_line_in a f b L ⟨hf, haL, hbL⟩
  have haf := (between_symm a f b hf).2.1
  have hbf := (between_symm b f a (between_symm a f b hf).1).2.1
  have s := between_if a f b hf
  have r0 := rad he ha hb
  by_cases hef : e = f
  · subst hef
    refine ⟨by linarith [dc a e], ?_⟩
    rw [dself e, dc a e]; ring
  have r : ∠ a:f:e = ∟ := by rw [ac haf hef]; exact hr
  have r' := right_move B hfL haL hbL haf hbf hef r
  have p1 := pyth B haf.symm (fun k => hef k.symm) r
  have p2 := pyth B hbf.symm (fun k => hef k.symm) r'
  have q : |(f─a)| = |(f─b)| := by
    apply sq_inj (d0 _ _) (d0 _ _)
    have : |(a─e)| = |(b─e)| := by linarith [dc a e, dc b e]
    rw [this] at p1; linarith
  refine ⟨by linarith [dc a f], ?_⟩
  rw [dc e a, dc a f, dc e f]; exact p1

/-- A point `x` between the ends of a chord: the rectangle of the parts is the radius squared less `|ox|` squared. -/
theorem power_in (B : BookI) {o a c x : Point} {L : Line} {α : Circle} (ho : o.isCentre α) (h : chord a c L α)
    (hx : between a x c) : |(a─x)| * |(x─c)| = |(o─a)| * |(o─a)| - |(o─x)| * |(o─x)| := by
  obtain ⟨m, hm, hmm, hp⟩ := midchord B ho h
  have hxL := between_same_line_in a x c L ⟨hx, h.1.1, h.1.2.1⟩
  have hmL := between_same_line_in a m c L ⟨hm, h.1.1, h.1.2.1⟩
  have p1 := hp a h.1.1
  have p2 := hp x hxL
  have s1 := between_if a x c hx
  have s2 := between_if a m c hm
  have sm := dc m a
  have hax := (between_symm a x c hx).2.1
  have ham := (between_symm a m c hm).2.1
  by_cases hxm : x = m
  · subst hxm
    have e1 : |(x─c)| = |(a─x)| := hmm.symm
    rw [p1, p2, e1, sm, dself x]; ring
  rcases between_points a x m L ⟨hax, hxm, ham.symm, h.1.1, hxL, hmL⟩ with k | k | k
  · have s := between_if a x m k
    have e1 : |(a─x)| = |(a─m)| - |(m─x)| := by linarith [dc x m]
    have e2 : |(x─c)| = |(a─m)| + |(m─x)| := by linarith [dc x m]
    rw [p1, p2, e1, e2, sm]; ring
  · exact absurd (between_trans_out x a m c ⟨k, hm⟩) (between_symm a x c hx).2.2.2
  · have s := between_if a m x k
    have e1 : |(a─x)| = |(a─m)| + |(m─x)| := by linarith
    have e2 : |(x─c)| = |(a─m)| - |(m─x)| := by linarith
    rw [p1, p2, e1, e2, sm]; ring

/-- The same for a point `d` on the chord produced. -/
theorem power_out (B : BookI) {o a c d : Point} {L : Line} {α : Circle} (ho : o.isCentre α) (h : chord c a L α)
    (hd : between d c a) : |(a─d)| * |(d─c)| = |(o─d)| * |(o─d)| - |(o─a)| * |(o─a)| := by
  have h' : chord a c L α := ⟨⟨h.1.2.1, h.1.1, h.1.2.2.symm⟩, h.2.2, h.2.1⟩
  have hd' := (between_symm d c a hd).1
  obtain ⟨m, hm, hmm, hp⟩ := midchord B ho h'
  have hdL := between_same_line_out a c d L ⟨hd', h.1.2.1, h.1.1⟩
  have p1 := hp a h.1.2.1
  have p2 := hp d hdL
  have s1 := between_if a c d hd'
  have s2 := between_if a m c hm
  have s3 := between_if a m d (between_trans_in a c d m ⟨hd', hm⟩)
  have e1 : |(a─d)| = |(m─d)| + |(m─a)| := by linarith [dc a m]
  have e2 : |(d─c)| = |(m─d)| - |(m─a)| := by linarith [dc a m, dc c d]
  rw [p1, p2, e1, e2]; ring

/-- Points of the circle on both sides of a chord, each equally far from its ends. -/
theorem both_sides (B : BookI) {a b : Point} {L : Line} {α : Circle} (h : chord a b L α) :
    ∃ p q : Point, p.onCircle α ∧ q.onCircle α ∧ p.opposingSides q L ∧ |(a─p)| = |(p─b)| ∧ |(a─q)| = |(q─b)| := by
  obtain ⟨⟨haL, hbL, hab⟩, ha, hb⟩ := h
  obtain ⟨m, hm, hmm⟩ := B.i10 a b L ⟨haL, hbL, hab⟩
  have hmL := between_same_line_in a m b L ⟨hm, haL, hbL⟩
  have hin := circle_points_between a b m α ⟨on_not_out ha, on_not_out hb, hm⟩
  obtain ⟨M, hM⟩ := perp_exists B hmL
  obtain ⟨p, q, hp, hpM, hq, hqM, hpq⟩ := intersections_circle_line α M (intersection_circle_line_2 m α M ⟨hin, hM.2.1⟩)
  have hb' := circle_line_intersections m p q M α ⟨hM.2.1, hpM, hqM, hin, hp, hq, hpq⟩
  have am := (between_symm a m b hm).2.1
  have bm := (between_symm b m a (between_symm a m b hm).1).2.1
  have key : ∀ x : Point, x.onCircle α → x.onLine M → |(a─x)| = |(x─b)| := by
    intro x hx hxM
    have xm := on_ne_in hx hin
    have := sas B (a := m) (b := a) (c := x) (a' := m) (b' := b) (c' := x) am.symm xm.symm
      (by linarith [dc a m]) rfl (by rw [hM.2.2 a x haL hxM am xm, hM.2.2 b x hbL hxM bm xm])
    linarith [dc x b]
  exact ⟨p, q, hp, hq, ⟨hM.off B hpM (on_ne_in hp hin), hM.off B hqM (on_ne_in hq hin), pasch_3 p m q L ⟨hb', hmL⟩⟩,
    key p hp hpM, key q hq hqM⟩

/-- Every point of the perpendicular through the midpoint is equally far from the ends (I.4). -/
theorem bisector (B : BookI) {a b d o : Point} {L P : Line} (ha : a.onLine L) (hb : b.onLine L) (hd : between a d b)
    (hm : |(a─d)| = |(d─b)|) (hP : Perp L P d) (ho : o.onLine P) : |(o─a)| = |(o─b)| := by
  by_cases k : o = d
  · subst k; linarith [dc o a]
  have h1 := (between_symm a d b hd).2.1
  have h2 := (between_symm b d a (between_symm a d b hd).1).2.1
  have := sas B (a := d) (b := a) (c := o) (a' := d) (b' := b) (c' := o) h1.symm (fun e => k e.symm)
    (by linarith [dc a d]) rfl (by rw [hP.2.2 a o ha ho h1 k, hP.2.2 b o hb ho h2 k])
  linarith [dc a o, dc b o]

/-- The reflection of `b` in a line through the centre: the only other point of the circle as far as `b` from `f`. -/
theorem mirror (B : BookI) {e f b : Point} {L : Line} {α : Circle} (he : e.isCentre α) (eL : e.onLine L)
    (fL : f.onLine L) (hef : e ≠ f) (hb : b.onCircle α) (hn : ¬ b.onLine L) :
    ∃ g : Point, g.onCircle α ∧ g.opposingSides b L ∧ |(f─g)| = |(f─b)| ∧
      ∀ x : Point, x.onCircle α ∧ |(f─x)| = |(f─b)| → x = b ∨ x = g := by
  obtain ⟨h, M, bM, hbh, P⟩ := foot B hn
  have hin : h.insideCircle α := by
    by_cases k : h = e
    · exact k ▸ center_inside_circle e α he
    · have p := pyth B k hbh.symm (P.2.2 e b eL bM (fun q => k q.symm) hbh)
      have := mul_pos (dpos hbh.symm) (dpos hbh.symm)
      refine point_in_circle_if e b h α ⟨he, hb, sq_lt (d0 e b) ?_⟩
      rw [dc e h]; linarith
  obtain ⟨g, hg, gM, hb'⟩ := intersection_circle_line_extending_points α M h b ⟨hin, P.2.1, bM, hbh.symm⟩
  have gh := on_ne_in hg hin
  have eqh : |(g─h)| = |(h─b)| := by
    by_cases k : h = e
    · subst k; linarith [rad he hg hb, dc g h]
    · have p1 := pyth B k hbh.symm (P.2.2 e b eL bM (fun q => k q.symm) hbh)
      have p2 := pyth B k gh.symm (P.2.2 e g eL gM (fun q => k q.symm) gh)
      rw [rad he hb hg] at p1
      rw [dc g h]
      exact sq_inj (d0 _ _) (d0 _ _) (by linarith)
  have q := bisector B gM bM hb' eqh P.symm fL
  have hne : g ≠ b := (between_symm g h b hb').2.2.1
  refine ⟨g, hg, ⟨P.off B gM gh, hn, pasch_3 g h b L ⟨hb', P.1⟩⟩, q, fun x ⟨hx, hx'⟩ => ?_⟩
  by_contra k
  push_neg at k
  exact three_points B hef k.1 hne.symm k.2.symm (rad he hx hb) (rad he hb hg) hx' q.symm

/-! ## The angle at the centre and the angle at the circumference -/

/-- The angle at the centre against the angle at `a`, measured from the diameter `ad` (I.5 and I.32). -/
theorem half (B : BookI) {e a b d : Point} {α : Circle} (he : e.isCentre α) (ha : a.onCircle α) (hb : b.onCircle α)
    (hd : between a e d) (hn : ¬ Col a e b) :
    ∠ d:e:b = ∠ d:a:b + ∠ d:a:b ∧ ∠ a:e:b + (∠ d:a:b + ∠ d:a:b) = ∟ + ∟ := by
  have s := angsum B hn
  have i := iso B (rad he ha hb) (ne12 hn).symm (ne13 hn)
  have l := ang_lin B hd (ne23 hn).symm
  obtain ⟨L, l1, l2⟩ := line_from_points a e (ne12 hn)
  have dL := between_same_line_out a e d L ⟨hd, l1, l2⟩
  have r := ang_ray (v := a) (p := e) (q := d) (c := b) ⟨L, l1, l2, dL⟩ (ne12 hn).symm (between_symm a e d hd).2.2.1.symm
    (fun k => (between_symm a e d hd).2.2.2 k) (ne13 hn).symm
  have c2 := ac (ne13 hn).symm (ne12 hn).symm
  have c3 := ac (ne12 hn) (ne23 hn).symm
  have c4 := ac (ne12 hn).symm (ne13 hn).symm
  have c5 := ac (ne13 hn) (ne23 hn)
  constructor <;> linarith

/-- The diameter from `a` meets the chord `bc` at `k`: the three positions of `k` on it. -/
theorem crossed (B : BookI) {e a b c d k : Point} {N BC : Line} {α : Circle} (he : e.isCentre α) (hbc : chord b c BC α)
    (ha : a.onCircle α) (haBC : ¬ a.onLine BC) (haN : a.onLine N) (heN : e.onLine N) (hkN : k.onLine N)
    (hk : between b k c) (hd : d.onCircle α) (hdN : d.onLine N) (hade : between a e d) :
    (between a e k → ¬ e.onLine BC → ∠ b:e:c = ∠ b:a:c + ∠ b:a:c) ∧
    (k = e → ∠ b:a:c + ∠ b:a:c = ∟ + ∟) ∧
    (between a k e → ¬ e.onLine BC → ∠ b:e:c + (∠ b:a:c + ∠ b:a:c) = ∟ + ∟ + (∟ + ∟)) := by
  obtain ⟨⟨b1, c1, bc⟩, hb, hc⟩ := hbc
  have hkBC := between_same_line_in b k c BC ⟨hk, b1, c1⟩
  have hNB : N ≠ BC := fun h => haBC (h ▸ haN)
  have bk := (between_symm b k c hk).2.1
  have ck := (between_symm c k b (between_symm b k c hk).1).2.1
  have bN : ¬ b.onLine N := fun h => hNB (two_points_determine_line b k N BC ⟨⟨h, hkN, bk⟩, b1, hkBC⟩)
  have cN : ¬ c.onLine N := fun h => hNB (two_points_determine_line c k N BC ⟨⟨h, hkN, ck⟩, c1, hkBC⟩)
  have ae := (between_symm a e d hade).2.1
  have ad := (between_symm a e d hade).2.2.1
  have ed := (between_symm d e a (between_symm a e d hade).1).2.1
  have ak : a ≠ k := fun h => haBC (h ▸ hkBC)
  have ab : a ≠ b := fun h => haBC (h ▸ b1)
  have ac' : a ≠ c := fun h => haBC (h ▸ c1)
  have hkin := circle_points_between b c k α ⟨on_not_out hb, on_not_out hc, hk⟩
  have hB := half B he ha hb hade (not_col haN heN ae bN)
  have hC := half B he ha hc hade (not_col haN heN ae cN)
  have nk : ¬ between k a d := fun h =>
    inside_not_on_circle a α (circle_points_between k d a α ⟨in_not_out hkin, on_not_out hd, h⟩) ha
  have rb := ang_ray (v := a) (p := k) (q := d) (c := b) ⟨N, haN, hkN, hdN⟩ ak.symm ad.symm nk ab.symm
  have rc := ang_ray (v := a) (p := k) (q := d) (c := c) ⟨N, haN, hkN, hdN⟩ ak.symm ad.symm nk ac'.symm
  have sa := ang_split hk (fun q => not_col b1 c1 bc haBC q.rot : ¬ Col a b c)
  have x1 := ac ab.symm ak.symm
  have eb : e ≠ b := fun h => bN (h ▸ heN)
  have ec : e ≠ c := fun h => cN (h ▸ heN)
  refine ⟨fun h1 h2 => ?_, fun h1 => ?_, fun h1 h2 => ?_⟩
  · have ek : k ≠ e := fun h => h2 (h ▸ hkBC)
    have ne : ¬ between k e d := between_not_trans a e k d ⟨h1, hade⟩
    have qb := ang_ray (v := e) (p := k) (q := d) (c := b) ⟨N, heN, hkN, hdN⟩ ek ed ne eb.symm
    have qc := ang_ray (v := e) (p := k) (q := d) (c := c) ⟨N, heN, hkN, hdN⟩ ek ed ne ec.symm
    have se := ang_split hk (fun q => not_col b1 c1 bc h2 q.rot : ¬ Col e b c)
    have x2 := ac eb.symm ek
    linarith [hB.1, hC.1]
  · subst h1
    have l := ang_lin B hk ed
    have x2 := ac eb.symm ed
    have x3 := ac ec.symm ed
    linarith [hB.1, hC.1]
  · have ek : k ≠ e := fun h => h2 (h ▸ hkBC)
    have ne : ¬ between k e a := fun h => (between_symm e k a (between_symm a k e h1).1).2.2.2 h
    have qb := ang_ray (v := e) (p := k) (q := a) (c := b) ⟨N, heN, hkN, haN⟩ ek ae ne eb.symm
    have qc := ang_ray (v := e) (p := k) (q := a) (c := c) ⟨N, heN, hkN, haN⟩ ek ae ne ec.symm
    have se := ang_split hk (fun q => not_col b1 c1 bc h2 q.rot : ¬ Col e b c)
    have x2 := ac eb.symm ek
    linarith [hB.2, hC.2]

/-- III.20, with the angle at `a` and the centre on one side of the chord. -/
theorem central_same (B : BookI) {e a b c : Point} {BC : Line} {α : Circle} (he : e.isCentre α) (hbc : chord b c BC α)
    (ha : a.onCircle α) (hs : a.sameSide e BC) : ∠ b:e:c = ∠ b:a:c + ∠ b:a:c := by
  have haBC := same_side_not_on_line a e BC hs
  have heBC := same_side_not_on_line e a BC (same_side_symm a e BC hs)
  have hin := center_inside_circle e α he
  have ae := on_ne_in ha hin
  obtain ⟨N, n1, n2⟩ := line_from_points a e ae
  obtain ⟨d, hd, hdN, hade⟩ := antipode he ha n2 n1
  have ed := (between_symm d e a (between_symm a e d hade).1).2.1
  have ad := (between_symm a e d hade).2.2.1
  have hNB : N ≠ BC := fun h => haBC (h ▸ n1)
  have ab : a ≠ b := fun h => haBC (h ▸ hbc.1.1)
  have ac' : a ≠ c := fun h => haBC (h ▸ hbc.1.2.1)
  have eb : e ≠ b := fun h => heBC (h ▸ hbc.1.1)
  have ec : e ≠ c := fun h => heBC (h ▸ hbc.1.2.1)
  have bc := hbc.1.2.2
  -- a point of the circle on the diameter, other than a, is d
  have onN : ∀ x : Point, x.onCircle α → x.onLine N → x ≠ a → between a e x := fun x hx hxN hxa =>
    circle_line_intersections e a x N α ⟨n2, n1, hxN, hin, ha, hx, hxa.symm⟩
  by_cases bN : b.onLine N
  · have cN : ¬ c.onLine N := fun h => hNB (two_points_determine_line b c N BC ⟨⟨bN, h, bc⟩, hbc.1.1, hbc.1.2.1⟩)
    exact (half B he ha hbc.2.2 (onN b hbc.2.1 bN ab.symm) (not_col n1 n2 ae cN)).1
  by_cases cN : c.onLine N
  · have := (half B he ha hbc.2.1 (onN c hbc.2.2 cN ac'.symm) (not_col n1 n2 ae bN)).1
    linarith [Elements.Book3.ac eb.symm ec.symm, Elements.Book3.ac ab.symm ac'.symm]
  by_cases s : b.sameSide c N
  · have hB := (half B he ha hbc.2.1 hade (not_col n1 n2 ae bN)).1
    have hC := (half B he ha hbc.2.2 hade (not_col n1 n2 ae cN)).1
    have t1 := ang_tri n1 hdN ad s
    have t2 := ang_tri n2 hdN ed.symm s
    have z1 := ang0 b a c
    have z2 := ang0 b e c
    rcases t1 with t1 | t1 | t1 <;> rcases t2 with t2 | t2 | t2 <;> linarith
  · obtain ⟨k, k1, k2⟩ := intersection_lines N BC
      (intersection_lines_opposing b c N BC ⟨⟨bN, cN, s⟩, hbc.1.1, hbc.1.2.1⟩)
    have hk := pasch_4 b k c N BC ⟨hNB, k1, k2, hbc.1, fun h => bN (h ▸ k1), fun h => cN (h ▸ k1), s⟩
    have hkin := circle_points_between b c k α ⟨on_not_out hbc.2.1, on_not_out hbc.2.2, hk⟩
    have ke : e ≠ k := fun h => heBC (h ▸ k2)
    have ka : k ≠ a := fun h => haBC (h ▸ k2)
    have pos : between a e k := by
      rcases between_points a e k N ⟨ae, ke, ka, n1, n2, k1⟩ with h | h | h
      · exact h
      · exact absurd ha (inside_not_on_circle a α (circle_points_between e k a α ⟨in_not_out hin, in_not_out hkin, h⟩))
      · exact absurd hs (pasch_3 a k e BC ⟨h, k2⟩)
    exact (crossed B he hbc ha haBC n1 n2 k1 hk hd hdN hade).1 pos heBC

/-- III.31, first part: the angle in a semicircle. -/
theorem central_on (B : BookI) {e a b c : Point} {BC : Line} {α : Circle} (he : e.isCentre α) (hbc : chord b c BC α)
    (ha : a.onCircle α) (haBC : ¬ a.onLine BC) (h : e.onLine BC) : ∠ b:a:c = ∟ := by
  have hin := center_inside_circle e α he
  obtain ⟨N, n1, n2⟩ := line_from_points a e (on_ne_in ha hin)
  obtain ⟨d, hd, hdN, hade⟩ := antipode he ha n2 n1
  have hk := circle_line_intersections e b c BC α ⟨h, hbc.1.1, hbc.1.2.1, hin, hbc.2.1, hbc.2.2, hbc.1.2.2⟩
  linarith [(crossed B he hbc ha haBC n1 n2 n2 hk hd hdN hade).2.1 rfl]

/-- The angle at `a` and the centre on opposite sides of the chord. -/
theorem central_opp (B : BookI) {e a b c : Point} {BC : Line} {α : Circle} (he : e.isCentre α) (hbc : chord b c BC α)
    (ha : a.onCircle α) (hs : a.opposingSides e BC) : ∠ b:e:c + (∠ b:a:c + ∠ b:a:c) = ∟ + ∟ + (∟ + ∟) := by
  have hin := center_inside_circle e α he
  have ae := on_ne_in ha hin
  obtain ⟨N, n1, n2⟩ := line_from_points a e ae
  obtain ⟨d, hd, hdN, hade⟩ := antipode he ha n2 n1
  have hNB : BC ≠ N := fun h => hs.1 (h ▸ n1)
  obtain ⟨k, k1, k2⟩ := intersection_lines BC N (intersection_lines_opposing a e BC N ⟨hs, n1, n2⟩)
  have pos := pasch_4 a k e BC N ⟨hNB, k1, k2, ⟨n1, n2, ae⟩, fun h => hs.1 (h ▸ k1), fun h => hs.2.1 (h ▸ k1), hs.2.2⟩
  have hkin := circle_points_between a e k α ⟨on_not_out ha, in_not_out hin, pos⟩
  have hk := circle_line_intersections k b c BC α ⟨k1, hbc.1.1, hbc.1.2.1, hkin, hbc.2.1, hbc.2.2, hbc.1.2.2⟩
  exact (crossed B he hbc ha hs.1 n1 n2 k2 hk hd hdN hade).2.2 pos hs.2.1

/-- The three positions together. -/
theorem inscribed (B : BookI) {e a b c : Point} {BC : Line} {α : Circle} (he : e.isCentre α) (hbc : chord b c BC α)
    (ha : a.onCircle α) (haBC : ¬ a.onLine BC) :
    (a.sameSide e BC ∧ ∠ b:e:c = ∠ b:a:c + ∠ b:a:c ∧ ∠ b:a:c < ∟) ∨
    (e.onLine BC ∧ ∠ b:a:c = ∟) ∨
    (a.opposingSides e BC ∧ ∠ b:e:c + (∠ b:a:c + ∠ b:a:c) = ∟ + ∟ + (∟ + ∟) ∧ ∠ b:a:c > ∟) := by
  by_cases h : e.onLine BC
  · exact Or.inr (Or.inl ⟨h, central_on B he hbc ha haBC h⟩)
  have l := ang_lt (fun q => not_col hbc.1.1 hbc.1.2.1 hbc.1.2.2 h q.rot : ¬ Col e b c)
  by_cases s : a.sameSide e BC
  · have := central_same B he hbc ha s
    exact Or.inl ⟨s, this, by linarith⟩
  · have := central_opp B he hbc ha ⟨haBC, h, s⟩
    exact Or.inr (Or.inr ⟨⟨haBC, h, s⟩, this, by linarith⟩)

/-- Equal chords under equal angles belong to equal radii (I.26). -/
theorem radius_eq (B : BookI) {o a b c o' a' b' c' : Point} {L L' : Line} {α β : Circle} (ho : o.isCentre α)
    (ho' : o'.isCentre β) (h : chord a b L α) (h' : chord a' b' L' β) (hc : c.onCircle α) (hc' : c'.onCircle β)
    (n : ¬ c.onLine L) (n' : ¬ c'.onLine L') (e1 : ∠ a:c:b = ∠ a':c':b') (e2 : |(a─b)| = |(a'─b')|) :
    |(o─a)| = |(o'─a')| := by
  have fin : ¬ o.onLine L → ¬ o'.onLine L' → ∠ a:o:b = ∠ a':o':b' → |(o─a)| = |(o'─a')| := by
    intro m m' e
    have c1 : ¬ Col o a b := fun q => not_col h.1.1 h.1.2.1 h.1.2.2 m q.rot
    have c2 : ¬ Col o' a' b' := fun q => not_col h'.1.1 h'.1.2.1 h'.1.2.2 m' q.rot
    have i1 := iso B (rad ho h.2.1 h.2.2) (ne12 c1) h.1.2.2
    have i2 := iso B (rad ho' h'.2.1 h'.2.2) (ne12 c2) h'.1.2.2
    have s1 := angsum B c1
    have s2 := angsum B c2
    have k1 := ac (ne13 c1) (ne23 c1)
    have k2 := ac (ne13 c2) (ne23 c2)
    have k3 := ac (ne13 c1).symm (ne12 c1).symm
    have k4 := ac (ne13 c2).symm (ne12 c2).symm
    obtain ⟨X, Y, Z, t⟩ := tri c1
    obtain ⟨X', Y', Z', t'⟩ := tri c2
    exact (B.i26 o a b o' a' b' X Y Z X' Y' Z' ⟨t, t', by linarith, by linarith, Or.inl e2⟩).1
  rcases inscribed B ho h hc n with ⟨s, p, q⟩ | ⟨s, p⟩ | ⟨s, p, q⟩ <;>
  rcases inscribed B ho' h' hc' n' with ⟨s', p', q'⟩ | ⟨s', p'⟩ | ⟨s', p', q'⟩
  · exact fin (same_side_not_on_line o c L (same_side_symm c o L s))
      (same_side_not_on_line o' c' L' (same_side_symm c' o' L' s')) (by linarith)
  · linarith
  · linarith
  · linarith
  · have t := between_if a o b (circle_line_intersections o a b L α
      ⟨s, h.1.1, h.1.2.1, center_inside_circle o α ho, h.2.1, h.2.2, h.1.2.2⟩)
    have t' := between_if a' o' b' (circle_line_intersections o' a' b' L' β
      ⟨s', h'.1.1, h'.1.2.1, center_inside_circle o' β ho', h'.2.1, h'.2.2, h'.1.2.2⟩)
    linarith [rad ho h.2.1 h.2.2, rad ho' h'.2.1 h'.2.2, dc a o, dc a' o']
  · linarith
  · linarith
  · linarith
  · exact fin s.2.1 s'.2.1 (by linarith)

/-- The angle between a tangent and a chord, against half the angle at the centre (III.18, I.5, I.32). -/
theorem tangent_chord (B : BookI) {o b d f : Point} {EF BD : Line} {α : Circle} (ho : o.isCentre α)
    (h : touchesAt EF α b) (hf : f.onLine EF) (hfb : f ≠ b) (hbd : chord b d BD α) :
    (o.onLine BD ∧ ∠ d:b:f = ∟) ∨
    (o.opposingSides f BD ∧ ∠ b:o:d = ∠ d:b:f + ∠ d:b:f) ∨
    (o.sameSide f BD ∧ ∠ b:o:d + (∠ d:b:f + ∠ d:b:f) = ∟ + ∟ + (∟ + ∟)) := by
  obtain ⟨⟨b1, d1, bd⟩, hb, hd⟩ := hbd
  have hin := center_inside_circle o α ho
  have ob := (on_ne_in hb hin).symm
  obtain ⟨M, m1, m2⟩ := line_from_points o b ob
  have P := touches_perp B ho h m1 m2
  have r := P.2.2 f o hf m1 hfb ob
  have dEF : ¬ d.onLine EF := fun k => (h.2.2 d ⟨k, bd.symm⟩).2 hd
  have oEF := P.off B m1 ob
  have fBD : ¬ f.onLine BD := fun k => dEF (two_points_determine_line f b BD EF ⟨⟨k, b1, hfb⟩, hf, h.1⟩ ▸ d1)
  by_cases s : o.onLine BD
  · left
    refine ⟨s, ?_⟩
    have : BD = M := two_points_determine_line o b BD M ⟨⟨s, b1, ob⟩, m1, m2⟩
    have := P.2.2 f d hf (this ▸ d1) hfb bd.symm
    linarith [ac hfb bd.symm]
  right
  have hs := touches_side h (on_not_out hd) hin dEF oEF
  have n : ¬ Col o b d := fun q => not_col b1 d1 bd s q.rot
  have i := iso B (rad ho hb hd) ob bd
  have a := angsum B n
  have c1 := ac ob bd.symm
  have c2 := ac bd (ne13 n)
  have c3 := ac (ne13 n).symm ob.symm
  have c4 := ac hfb bd.symm
  by_cases k : o.sameSide f BD
  · right
    have := ang_in h.1 hf hfb.symm hs b1 d1 (same_side_symm o f BD k)
    exact ⟨k, by linarith⟩
  · left
    have := ang_out h.1 hf hfb.symm hs b1 d1 s (fun q => k (same_side_symm f o BD q))
    exact ⟨⟨s, fBD, k⟩, by linarith⟩

end Elements.Book3
