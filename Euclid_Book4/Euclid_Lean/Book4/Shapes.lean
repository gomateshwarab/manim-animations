-- Steps shared by IV.6 to IV.16: the angle of an equal-sided triangle, figures round a circle, circles in figures, and the
-- centre of a regular pentagon.
import SystemE
import Book3.Prop25
import Book4.Polygon
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

/-- I.1, with I.32: three equal angles that make two right angles. -/
theorem third (B : BookI) : ∃ u q r : Point, ¬ Col q u r ∧ ∠ u:q:r + ∠ u:q:r + ∠ u:q:r = ∟ + ∟ := by
  obtain ⟨a, _⟩ := arbitrary_point
  obtain ⟨b, ab⟩ := distinct_points a
  obtain ⟨α, h1, h2⟩ := circle_from_points a b ab
  obtain ⟨β, k1, k2⟩ := circle_from_points b a ab.symm
  obtain ⟨c, c1, c2⟩ := intersection_circles α β
    (intersection_circle_circle_2 b a α β h2 (center_inside_circle a α h1) (center_inside_circle b β k1) k2)
  have e1 := rad h1 c1 h2
  have e2 := rad k1 c2 k2
  have p := dpos ab
  have a1 := dc a b
  have ca : a ≠ c := (on_ne_in c1 (center_inside_circle a α h1)).symm
  have n : ¬ Col a b c := by
    rcases ang_cases B ab ca with ⟨n, _⟩ | ⟨_, _, q | q⟩ | ⟨_, _, q⟩
    · exact n
    · linarith
    · linarith
    · linarith
  have i1 := iso B e1.symm ab (ne23 n)
  have i2 := iso B (e := b) (a := a) (b := c) (by linarith) ab.symm ca
  have s := angsum B n
  exact ⟨b, a, c, n, by linarith [ac (ne13 n).symm ab.symm, ac (ne13 n) (ne23 n)]⟩

/-- The perpendicular from the centre halves a chord and the angle over it (III.3, I.8). -/
theorem half_foot (B : BookI) {o a b : Point} {L : Line} {β : Circle} (ho : o.isCentre β) (h : chord a b L β)
    (lt : ∠ a:o:b < ∟ + ∟) :
    ∃ (g : Point) (G : Line), o.onLine G ∧ Perp L G g ∧ o ≠ g ∧ a ≠ g ∧ a.onLine L ∧ ∠ a:o:g + ∠ a:o:g = ∠ a:o:b := by
  have oL := centre_off ho h lt
  obtain ⟨⟨aL, bL, ab⟩, ha, hb⟩ := h
  have hin := center_inside_circle o β ho
  obtain ⟨g, hg, gm⟩ := B.i10 a b L ⟨aL, bL, ab⟩
  have gL := between_same_line_in a g b L ⟨hg, aL, bL⟩
  have og : o ≠ g := fun e => oL (e ▸ gL)
  have ag := (between_symm a g b hg).2.1
  have ao := on_ne_in ha hin
  have bo := on_ne_in hb hin
  have r := mid_right B hg gm (rad ho ha hb) og
  obtain ⟨G, oG, gG⟩ := line_from_points o g og
  have e := sss B (a := o) (b := a) (c := g) (a' := o) (b' := b) (c' := g) ao.symm og (rad ho ha hb) rfl
    (by linarith [dc b g])
  have sp := ang_split hg (fun j => not_col aL bL ab oL j.rot : ¬ Col o a b)
  exact ⟨g, G, oG, perp_mk B gL gG aL oG ag og r, og, ag, aL, by linarith [ac og.symm bo]⟩

/-- A regular figure whose sides touch a given circle: the corners lie on a larger circle, found from a tangent and half
    the angle at the centre. -/
theorem ngon_about (B : BookI) {o u q r : Point} {α : Circle} {n : Nat} [NeZero n] (hn : 3 ≤ n) (ho : o.isCentre α)
    (nc : ¬ Col q u r) (hT : T (∠ u:q:r) n = ∟ + ∟ + (∟ + ∟))
    (hs : ∀ i : Fin n, (i + 1).val = if i.val + 1 = n then 0 else i.val + 1) :
    ∃ v : Fin n → Point, isRegular n v ∧ (∀ i, ∠ (v i):(v (i + 1)):(v (i + 1 + 1)) + ∠ u:q:r = ∟ + ∟) ∧
      ∀ (i : Fin n) (L : Line), distinctPointsOnLine (v i) (v (i + 1)) L → touches L α := by
  have p1 := ang_lt nc
  have p0 := ang_pos nc
  have hin := center_inside_circle o α ho
  -- half of the angle
  obtain ⟨w, wr, won, wC, _⟩ := ngon B hn ho nc hT hs
  obtain ⟨W, w1, w2⟩ := line_from_points _ _ (wr.1 0)
  obtain ⟨g, _, _, _, og, wg, _, hg⟩ := half_foot B ho ⟨⟨w1, w2, wr.1 0⟩, won _, won _⟩ (by rw [wC 0]; exact p1)
  rw [wC 0] at hg
  have wo := on_ne_in (won 0) hin
  have nh := ncol_of_ang B wo.symm og (by linarith) (by linarith)
  -- a tangent, and the line at that angle from the centre
  obtain ⟨t, ht⟩ := exists_point_on_circle α
  have ot := (on_ne_in ht hin).symm
  obtain ⟨M, oM, tM⟩ := line_from_points o t ot
  obtain ⟨L, hL⟩ := perp_exists B tM
  obtain ⟨s, st, sL⟩ := exists_distincts_points_on_line L t
  have sM := hL.off B sL st.symm
  obtain ⟨x, xs, xe⟩ := copy_angle B oM tM ot nh sM
  have xo : x ≠ o := fun e => same_side_not_on_line x s M xs (e ▸ oM)
  obtain ⟨X, oX, xX⟩ := line_from_points o x xo.symm
  obtain ⟨m, mL, mX, ms⟩ := lines_intersect s t o x L M X
    ⟨sL, hL.2.1, tM, oM, oX, xX, ot.symm, same_side_symm x s M xs,
      by linarith [hL.symm.2.2 s o sL oM st.symm ot, ac ot.symm xo]⟩
  have mM := same_side_not_on_line m s M ms
  have mo : m ≠ o := fun e => mM (e ▸ oM)
  have mt : m ≠ t := fun e => mM (e ▸ tM)
  have me := ang_ray (c := t) ⟨X, oX, mX, xX⟩ mo xo (fun k => pasch_3 m o x M ⟨k, oM⟩
    (same_side_trans s m x M ⟨same_side_symm m s M ms, same_side_symm x s M xs⟩)) ot.symm
  have mr := hL.symm.2.2 m o mL oM mt ot
  have nm := right_not_col B mt.symm ot.symm mr
  -- the figure in the larger circle
  obtain ⟨β, hβ, mβ⟩ := circle_from_points o m mo.symm
  obtain ⟨v, vr, von, vC, vX⟩ := ngon B hn hβ nc hT hs
  refine ⟨v, vr, vX, fun i K hK => ?_⟩
  obtain ⟨f, G, oG, P, of, vf, vK, hf⟩ := half_foot B hβ ⟨hK, von _, von _⟩ (by rw [vC i]; exact p1)
  rw [vC i] at hf
  have vo := on_ne_in (von i) (center_inside_circle o β hβ)
  have vR := P.2.2 (v i) o vK oG vf of
  have nv := right_not_col B vf.symm of.symm vR
  -- the two right triangles agree (I.26), so the side is as far from the centre as the tangent
  obtain ⟨A1, A2, A3, t1⟩ := tri (fun k => nv k.rot.rot : ¬ Col (v i) o f)
  obtain ⟨B1, B2, B3, t2⟩ := tri (fun k => nm k.rot.rot : ¬ Col m o t)
  have e := (B.i26 (v i) o f m o t A1 A2 A3 B1 B2 B3 ⟨t1, t2, by linarith, by linarith [ac of vf, ac ot mt],
    Or.inr (by linarith [rad hβ (von i) mβ, dc (v i) o, dc m o])⟩).2.1
  have fα := point_on_circle_if o t f α ⟨ho, ht, e⟩
  exact ⟨f, perp_touches B ho fα oG P⟩

/-- A circle about the centre of `β` that touches one chord of `β` touches every equal chord (III.14, III.16). -/
theorem touch_equal (B : BookI) {e a b : Point} {L : Line} {β : Circle} (he : e.isCentre β) (h : chord a b L β)
    (eL : ¬ e.onLine L) :
    ∃ γ : Circle, ∀ (c d : Point) (M : Line), chord c d M β → |(c─d)| = |(a─b)| → touches M γ := by
  obtain ⟨g, hg, gm, gs⟩ := midchord B he h
  have gL := between_same_line_in a g b L ⟨hg, h.1.1, h.1.2.1⟩
  have eg : e ≠ g := fun k => eL (k ▸ gL)
  obtain ⟨γ, hγ, gγ⟩ := circle_from_points e g eg
  refine ⟨γ, fun c d M k cd => ?_⟩
  obtain ⟨f, hf, fm, fs⟩ := midchord B he k
  have fM := between_same_line_in c f d M ⟨hf, k.1.1, k.1.2.1⟩
  have s1 := gs a h.1.1
  have s2 := fs c k.1.1
  have q : |(f─c)| = |(g─a)| := by
    linarith [between_if a g b hg, between_if c f d hf, dc f c, dc g a]
  rw [q, rad he k.2.1 h.2.1] at s2
  have ef : |(e─f)| = |(e─g)| := sq_inj (d0 _ _) (d0 _ _) (by linarith)
  have ne : e ≠ f := by
    rintro rfl
    linarith [dpos eg, dself e]
  obtain ⟨G, eG, fG⟩ := line_from_points e f ne
  have cf := (between_symm c f d hf).2.1
  have P := perp_mk B fM fG k.1.1 eG cf ne (mid_right B hf fm (rad he k.2.1 k.2.2) ne)
  exact ⟨f, perp_touches B hγ (point_on_circle_if e g f γ ⟨hγ, gγ, ef⟩) eG P⟩

/-- A right angle at a point of the circle stands on a diameter (III.31). -/
theorem right_diameter (B : BookI) {e a b c : Point} {L : Line} {α : Circle} (he : e.isCentre α) (h : chord a c L α)
    (hb : b.onCircle α) (bL : ¬ b.onLine L) (r : ∠ a:b:c = ∟) : e.onLine L ∧ between a e c := by
  have : e.onLine L := by
    rcases inscribed B he h hb bL with ⟨_, _, k⟩ | ⟨k, _⟩ | ⟨_, _, k⟩
    · linarith
    · exact k
    · linarith
  exact ⟨this, circle_line_intersections e a c L α
    ⟨this, h.1.1, h.1.2.1, center_inside_circle e α he, h.2.1, h.2.2, h.1.2.2⟩⟩

/-- The centre of a square: the middle of a diagonal. -/
theorem square_centre (B : BookI) {a b c d : Point} (h : isSquare a b c d) :
    ∃ (e : Point) (α : Circle), e.isCentre α ∧ a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧ d.onCircle α ∧
      ∀ L : Line, a.onLine L → b.onLine L → ¬ e.onLine L := by
  obtain ⟨ab, s1, s2, s3, _, r1, _, r2⟩ := h
  have p := dpos ab
  have ne : ∀ x y : Point, 0 < |(x─y)| → x ≠ y := by
    intro x y h e
    rw [e, dself y] at h
    exact lt_irrefl _ h
  have bc := ne b c (by linarith)
  have cd := ne c d (by linarith)
  have da := ne d a (by linarith)
  have n1 := right_not_col B ab.symm bc r1
  have n2 := right_not_col B cd.symm da r2
  have acn : a ≠ c := ne23 n1
  obtain ⟨AC, a1, c1⟩ := line_from_points a c acn
  have bL : ¬ b.onLine AC := fun k => n1 ⟨AC, k, a1, c1⟩
  have dL : ¬ d.onLine AC := fun k => n2 ⟨AC, k, c1, a1⟩
  obtain ⟨X, Y, Z, t⟩ := tri (fun k => n1 k.swap : ¬ Col a b c)
  obtain ⟨X', Y', Z', t'⟩ := tri (fun k => n2 k.rot : ¬ Col a d c)
  obtain ⟨e, α, he, ha, hb, hc⟩ := proposition_25 B a b c X Y Z t
  obtain ⟨f, β, hf, ka, kd, kc⟩ := proposition_25 B a d c X' Y' Z' t'
  have m1 := right_diameter B he ⟨⟨a1, c1, acn⟩, ha, hc⟩ hb bL r1
  have m2 := right_diameter B hf ⟨⟨a1, c1, acn⟩, ka, kc⟩ kd dL (by rw [ac da.symm cd]; exact r2)
  have ef := midpoint_unique a c e f AC a1 c1 m1.2 m2.2 (by linarith [rad he ha hc, dc a e])
    (by linarith [rad hf ka kc, dc a f])
  subst ef
  refine ⟨e, α, he, ha, hb, hc, point_on_circle_if e a d α ⟨he, ha, rad hf kd ka⟩, fun L aL bL' eL => ?_⟩
  have ae := (between_symm a e c m1.2).2.1
  have := two_points_determine_line a e L AC ⟨⟨aL, eL, ae⟩, a1, m1.1⟩
  exact bL (this ▸ bL')

/-- Going round a regular figure: a point equally far from three corners in a row is as far from the next (I.4). It is
    not on the side between the middle two. -/
theorem next_corner (B : BookI) {e p q r s : Point} {N : Line} (qN : q.onLine N) (rN : r.onLine N) (qr : q ≠ r)
    (hs : p.sameSide s N) (h1 : |(p─q)| = |(q─r)|) (h2 : |(q─r)| = |(r─s)|) (hX : ∠ p:q:r = ∠ q:r:s)
    (e1 : |(e─p)| = |(e─q)|) (e2 : |(e─q)| = |(e─r)|) : |(e─s)| = |(e─r)| ∧ ¬ e.onLine N := by
  have pN := same_side_not_on_line p s N hs
  have sN := same_side_not_on_line s p N (same_side_symm p s N hs)
  have pq : p ≠ q := fun k => pN (k ▸ qN)
  have pr : p ≠ r := fun k => pN (k ▸ rN)
  have rs : r ≠ s := fun k => sN (k ▸ rN)
  have eq : e ≠ q := by
    rintro rfl
    linarith [dself e, dpos pq.symm]
  have er : e ≠ r := by
    rintro rfl
    linarith [dself e, dpos eq]
  have x0 := ang_pos (fun j => not_col qN rN qr pN j.swap.rot : ¬ Col q p r)
  have x1 := ang_lt (fun j => not_col qN rN qr pN j.swap.rot : ¬ Col q p r)
  have b1 := sss B (a := q) (b := e) (c := p) (a' := q) (b' := e) (c' := r) eq.symm pq.symm rfl
    (by linarith [dc q p]) (by linarith)
  have b2 := iso B e2 eq qr
  have c1 := ac eq pq
  have c2 := ac eq qr.symm
  have c3 := ac pq qr.symm
  have c4 := ac er qr
  have eN : ¬ e.onLine N := by
    intro k
    rcases on_angle B qN rN k qr.symm eq pq with ⟨u, w⟩ | ⟨u, w⟩ <;> linarith
  have sm := angsum B (fun j => not_col qN rN qr eN j.rot : ¬ Col e q r)
  have t0 := ang_pos (fun j => not_col qN rN qr eN j.rot : ¬ Col e q r)
  have t1 := ac qr er
  have t2 := ac er.symm eq.symm
  have ps : e.sameSide p N := by
    by_contra k
    rcases opp_angle B qN rN qr ⟨eN, pN, k⟩ with u | u <;> linarith [ang0 e q r, ang2 r e q, ac er.symm eq.symm]
  have hh : ∠ p:q:r = ∠ e:q:r + ∠ e:q:r := by
    rcases ang_tri qN rN qr ps with u | u | u
    · linarith [u.1, u.2]
    · linarith
    · linarith
  have p0 : 0 < ∠ e:q:r := by linarith
  have w : ∠ e:r:s = ∠ e:r:q := by
    have es := same_side_trans p e s N ⟨same_side_symm e p N ps, hs⟩
    rcases ang_tri rN qN qr.symm es with u | u | u
    · linarith [u.1]
    · linarith [ang0 e r s]
    · linarith
  have := sas B (a := r) (b := e) (c := s) (a' := r) (b' := e) (c' := q) er.symm rs rfl (by linarith [dc r q]) w
  exact ⟨by linarith, eN⟩

/-- The centre of a regular pentagon. -/
theorem pentagon_centre (B : BookI) {v : Fin 5 → Point} (h : isRegular 5 v) :
    ∃ (e : Point) (α : Circle), e.isCentre α ∧ (∀ i, (v i).onCircle α) ∧
      ∀ L : Line, (v 0).onLine L → (v 1).onLine L → ¬ e.onLine L := by
  obtain ⟨h1, h2, h3, h4⟩ := h
  have n01 : v 0 ≠ v 1 := h1 0
  have n12 : v 1 ≠ v 2 := h1 1
  have n23 : v 2 ≠ v 3 := h1 2
  obtain ⟨L0, a0, a1⟩ := line_from_points _ _ n01
  obtain ⟨L1, b1, b2⟩ := line_from_points _ _ n12
  obtain ⟨L2, c2, c3⟩ := line_from_points _ _ n23
  have side1 : (v 0).sameSide (v 3) L1 := h4 1 0 3 L1 ⟨b1, b2, n12⟩ (by decide) (by decide) (by decide) (by decide)
  have side2 : (v 1).sameSide (v 4) L2 := h4 2 1 4 L2 ⟨c2, c3, n23⟩ (by decide) (by decide) (by decide) (by decide)
  have side0 : (v 4).sameSide (v 2) L0 := h4 0 4 2 L0 ⟨a0, a1, n01⟩ (by decide) (by decide) (by decide) (by decide)
  have d01 : |((v 0)─(v 1))| = |((v 1)─(v 2))| := h2 0 1
  have d12 : |((v 1)─(v 2))| = |((v 2)─(v 3))| := h2 1 2
  have d23 : |((v 2)─(v 3))| = |((v 3)─(v 4))| := h2 2 3
  have d40 : |((v 4)─(v 0))| = |((v 0)─(v 1))| := h2 4 0
  have x1 : ∠ (v 0):(v 1):(v 2) = ∠ (v 1):(v 2):(v 3) := h3 0 1
  have x2 : ∠ (v 1):(v 2):(v 3) = ∠ (v 2):(v 3):(v 4) := h3 1 2
  have x4 : ∠ (v 4):(v 0):(v 1) = ∠ (v 0):(v 1):(v 2) := h3 4 0
  have off := same_side_not_on_line _ _ L1 side1
  obtain ⟨X, Y, Z, t⟩ := tri (fun k => not_col b1 b2 n12 off k.rot : ¬ Col (v 0) (v 1) (v 2))
  obtain ⟨e, α, he, k0, k1, k2⟩ := proposition_25 B _ _ _ X Y Z t
  have r3 := next_corner B b1 b2 n12 side1 d01 d12 x1 (rad he k0 k1) (rad he k1 k2)
  have k3 := point_on_circle_if e _ _ α ⟨he, k2, r3.1⟩
  have r4 := next_corner B c2 c3 n23 side2 d12 d23 x2 (rad he k1 k2) (rad he k2 k3)
  have k4 := point_on_circle_if e _ _ α ⟨he, k3, r4.1⟩
  have r0 := next_corner B a0 a1 n01 side0 d40 d01 x4 (rad he k4 k0) (rad he k0 k1)
  refine ⟨e, α, he, ?_, fun L l0 l1 k => r0.2 (two_points_determine_line _ _ L L0 ⟨⟨l0, l1, n01⟩, a0, a1⟩ ▸ k)⟩
  intro i
  have : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 ∨ i = 4 := by revert i; decide
  rcases this with rfl | rfl | rfl | rfl | rfl
  · exact k0
  · exact k1
  · exact k2
  · exact k3
  · exact k4

end Elements.Book4
