-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
--
-- Triangle facts for III.7 to III.37, proved from System E and the Book I results in `FromBookI.lean`.
-- Euclid's I.4, I.8, I.20, I.24 are stated for proper triangles. Here they are extended to the flat cases (three points
-- on a line), so that a proposition does not have to treat those cases one by one.
import SystemE
import Book3.FromBookI
import Book3.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

namespace Elements.Book3

/-- Three points on one line. -/
def Col (a b c : Point) : Prop := ∃ L : Line, a.onLine L ∧ b.onLine L ∧ c.onLine L

theorem Col.swap {a b c : Point} (h : Col a b c) : Col b a c :=
  let ⟨L, h1, h2, h3⟩ := h; ⟨L, h2, h1, h3⟩

theorem Col.rot {a b c : Point} (h : Col a b c) : Col b c a :=
  let ⟨L, h1, h2, h3⟩ := h; ⟨L, h2, h3, h1⟩

/-- A line through two points, even if they are the same point. -/
theorem line_thru (a b : Point) : ∃ L : Line, a.onLine L ∧ b.onLine L := by
  by_cases h : a = b
  · obtain ⟨c, hc⟩ := distinct_points a
    obtain ⟨L, h1, _⟩ := line_from_points a c hc
    exact ⟨L, h1, h ▸ h1⟩
  · exact line_from_points a b h

theorem not_col {a b c : Point} {L : Line} (ha : a.onLine L) (hb : b.onLine L) (hab : a ≠ b)
    (hc : ¬ c.onLine L) : ¬ Col a b c := by
  rintro ⟨M, h1, h2, h3⟩
  exact hc (two_points_determine_line a b L M ⟨⟨ha, hb, hab⟩, h1, h2⟩ ▸ h3)

theorem ne12 {a b c : Point} (h : ¬ Col a b c) : a ≠ b := by
  rintro rfl
  obtain ⟨L, h1, h2⟩ := line_thru a c
  exact h ⟨L, h1, h1, h2⟩

theorem ne13 {a b c : Point} (h : ¬ Col a b c) : a ≠ c := by
  rintro rfl
  obtain ⟨L, h1, h2⟩ := line_thru a b
  exact h ⟨L, h1, h2, h1⟩

theorem ne23 {a b c : Point} (h : ¬ Col a b c) : b ≠ c := by
  rintro rfl
  obtain ⟨L, h1, h2⟩ := line_thru a b
  exact h ⟨L, h1, h2, h2⟩

theorem tri {a b c : Point} (h : ¬ Col a b c) : ∃ AB BC AC : Line, formTriangle a b c AB BC AC := by
  obtain ⟨AB, a1, b1⟩ := line_thru a b
  obtain ⟨BC, b2, c2⟩ := line_thru b c
  obtain ⟨AC, a3, c3⟩ := line_thru a c
  exact ⟨AB, BC, AC, ⟨a1, b1, ne12 h⟩, b2, c2, c3, a3, fun k => h ⟨AB, a1, b1, k ▸ c2⟩,
    fun k => h ⟨BC, k ▸ a3, b2, c2⟩, fun k => h ⟨AC, a3, k ▸ b1, c3⟩⟩

/-! ## Lengths -/

theorem d0 (a b : Point) : 0 ≤ |(a─b)| := segment_gte_zero (a─b)

theorem dpos {a b : Point} (h : a ≠ b) : 0 < |(a─b)| :=
  lt_of_le_of_ne (d0 a b) (fun k => h (zero_segment_if a b k.symm))

theorem dc (a b : Point) : |(a─b)| = |(b─a)| := segment_symmetric a b

theorem dself (a : Point) : |(a─a)| = 0 := zero_segment_onlyif a a rfl

/-- Strict triangle inequality (I.20). -/
theorem tri_lt (B : BookI) {a b c : Point} (h : ¬ Col a b c) : |(a─c)| < |(a─b)| + |(b─c)| := by
  obtain ⟨X, Y, Z, t⟩ := tri (fun k => h k.swap : ¬ Col b a c)
  have := B.i20 b a c X Y Z t
  linarith

/-! ## Angles -/

theorem right_pos : (0 : ℝ) < ∟ := by
  obtain ⟨a, _⟩ := arbitrary_point
  obtain ⟨b, hab⟩ := distinct_points a
  obtain ⟨L, ha, hb⟩ := line_from_points a b hab
  obtain ⟨c, hc, h⟩ := extend_point L a b ⟨ha, hb, hab⟩
  have hbc := (between_symm c b a (between_symm a b c h).1).2.1
  have h1 := flat_angle_onlyif a b c h
  have h2 := angle_range (Angle.ofPoints a b c)
  by_contra k
  have h0 : ∠ a:b:c = 0 := by linarith [h2.1]
  exact (degenerated_angle_onlyif b a c L ⟨hab.symm, hbc.symm, hb, ha, h0⟩).2 h

theorem ang0 (a b c : Point) : 0 ≤ ∠ a:b:c := (angle_range (Angle.ofPoints a b c)).1

theorem ang2 (a b c : Point) : ∠ a:b:c ≤ ∟ + ∟ := (angle_range (Angle.ofPoints a b c)).2

theorem ac {a b c : Point} (h1 : a ≠ b) (h2 : c ≠ b) : ∠ a:b:c = ∠ c:b:a := angle_symm a b c ⟨h1, h2.symm⟩

theorem ang_pos {a b c : Point} (h : ¬ Col a b c) : 0 < ∠ b:a:c := by
  refine lt_of_le_of_ne (ang0 b a c) (fun k => h ?_)
  obtain ⟨L, h1, h2⟩ := line_from_points a b (ne12 h)
  exact ⟨L, h1, h2, (degenerated_angle_onlyif a b c L ⟨ne12 h, ne13 h, h1, h2, k.symm⟩).1⟩

theorem ang_lt {a b c : Point} (h : ¬ Col a b c) : ∠ b:a:c < ∟ + ∟ := by
  refine lt_of_le_of_ne (ang2 b a c) (fun k => h ?_)
  have hb := flat_angle_if b a c ⟨(ne12 h).symm, ne13 h, k⟩
  obtain ⟨L, h1, h2⟩ := line_from_points a b (ne12 h)
  exact ⟨L, h1, h2, between_same_line_out b a c L ⟨hb, h2, h1⟩⟩

/-- An angle is proper, or zero, or two right angles, and the third side goes with it. -/
theorem ang_cases (B : BookI) {a b c : Point} (hb : a ≠ b) (hc : a ≠ c) :
    (¬ Col a b c ∧ 0 < ∠ b:a:c ∧ ∠ b:a:c < ∟ + ∟ ∧ |(b─c)| < |(a─b)| + |(a─c)| ∧
      |(a─b)| < |(a─c)| + |(b─c)| ∧ |(a─c)| < |(a─b)| + |(b─c)|) ∨
    (Col a b c ∧ ∠ b:a:c = 0 ∧ (|(a─b)| + |(b─c)| = |(a─c)| ∨ |(a─c)| + |(b─c)| = |(a─b)|)) ∨
    (Col a b c ∧ ∠ b:a:c = ∟ + ∟ ∧ |(b─c)| = |(a─b)| + |(a─c)|) := by
  by_cases h : Col a b c
  · right
    have h' := h
    obtain ⟨L, h1, h2, h3⟩ := h
    by_cases hbc : b = c
    · subst hbc
      left
      refine ⟨h', degenerated_angle_if a b b L ⟨hb, hb, h1, h2, h2, fun k => (between_symm _ _ _ k).2.2.1 rfl⟩, ?_⟩
      left; linarith [dself b]
    · rcases between_points a b c L ⟨hb, hbc, hc.symm, h1, h2, h3⟩ with k | k | k
      · left
        refine ⟨h', degenerated_angle_if a b c L ⟨hb, hc, h1, h2, h3, (between_symm a b c k).2.2.2⟩, ?_⟩
        left; exact between_if a b c k
      · right
        refine ⟨h', flat_angle_onlyif b a c k, ?_⟩
        linarith [between_if b a c k, dc b a]
      · left
        have k' := between_symm a c b k
        refine ⟨h', degenerated_angle_if a b c L ⟨hb, hc, h1, h2, h3, ?_⟩, ?_⟩
        · intro q
          exact k'.2.2.2 (between_symm b a c q).1
        · right; linarith [between_if a c b k, dc c b]
  · left
    refine ⟨h, ang_pos h, ang_lt h, ?_, ?_, ?_⟩
    · linarith [tri_lt B (fun k => h k.swap : ¬ Col b a c), dc a b]
    · linarith [tri_lt B (fun k => h k.rot.rot.swap : ¬ Col a c b), dc b c]
    · exact tri_lt B h

/-- I.4 for any two pairs of sides. -/
theorem sas (B : BookI) {a b c a' b' c' : Point} (hb : a ≠ b) (hc : a ≠ c)
    (e1 : |(a─b)| = |(a'─b')|) (e2 : |(a─c)| = |(a'─c')|) (e3 : ∠ b:a:c = ∠ b':a':c') :
    |(b─c)| = |(b'─c')| := by
  have hb' : a' ≠ b' := by rintro rfl; linarith [dpos hb, dself a']
  have hc' : a' ≠ c' := by rintro rfl; linarith [dpos hc, dself a']
  have r := right_pos
  rcases ang_cases B hb hc with ⟨n, p1, p2, _⟩ | ⟨_, p, q⟩ | ⟨_, p, q⟩ <;>
  rcases ang_cases B hb' hc' with ⟨n', p1', p2', _⟩ | ⟨_, p', q'⟩ | ⟨_, p', q'⟩
  · obtain ⟨X, Y, Z, t⟩ := tri n
    obtain ⟨X', Y', Z', t'⟩ := tri n'
    exact (B.i4 a b c a' b' c' X Y Z X' Y' Z' ⟨t, t', e1, e2, e3⟩).1
  all_goals first
    | (exfalso; linarith)
    | linarith
    | (rcases q with q | q <;> rcases q' with q' | q' <;> linarith [d0 b c, d0 b' c'])

/-- I.24 for any two pairs of sides. -/
theorem hinge (B : BookI) {a b c a' b' c' : Point} (hb : a ≠ b) (hc : a ≠ c)
    (e1 : |(a─b)| = |(a'─b')|) (e2 : |(a─c)| = |(a'─c')|) (e3 : ∠ b:a:c > ∠ b':a':c') :
    |(b─c)| > |(b'─c')| := by
  have hb' : a' ≠ b' := by rintro rfl; linarith [dpos hb, dself a']
  have hc' : a' ≠ c' := by rintro rfl; linarith [dpos hc, dself a']
  have r := right_pos
  have p1 := dpos hb
  have p2 := dpos hc
  rcases ang_cases B hb hc with ⟨n, _, _, s1, s2, s3⟩ | ⟨_, p, q⟩ | ⟨_, p, q⟩ <;>
  rcases ang_cases B hb' hc' with ⟨n', _, _, s1', s2', s3'⟩ | ⟨_, p', q'⟩ | ⟨_, p', q'⟩
  · obtain ⟨X, Y, Z, t⟩ := tri n
    obtain ⟨X', Y', Z', t'⟩ := tri n'
    exact B.i24 a b c a' b' c' X Y Z X' Y' Z' ⟨t, t', e1, e2, e3⟩
  all_goals first
    | (exfalso; linarith)
    | linarith
    | (rcases q' with q' | q' <;> linarith)

/-- I.8 for any three sides. -/
theorem sss (B : BookI) {a b c a' b' c' : Point} (hb : a ≠ b) (hc : a ≠ c)
    (e1 : |(a─b)| = |(a'─b')|) (e2 : |(a─c)| = |(a'─c')|) (e3 : |(b─c)| = |(b'─c')|) :
    ∠ b:a:c = ∠ b':a':c' := by
  have hb' : a' ≠ b' := by rintro rfl; linarith [dpos hb, dself a']
  have hc' : a' ≠ c' := by rintro rfl; linarith [dpos hc, dself a']
  rcases lt_trichotomy (∠ b:a:c) (∠ b':a':c') with h | h | h
  · linarith [hinge B hb' hc' e1.symm e2.symm h]
  · exact h
  · linarith [hinge B hb hc e1 e2 h]

/-- I.5: the angles at the base of an isosceles triangle. -/
theorem iso (B : BookI) {e a b : Point} (h : |(e─a)| = |(e─b)|) (ha : e ≠ a) (hab : a ≠ b) :
    ∠ e:a:b = ∠ e:b:a :=
  sss B ha.symm hab (by linarith [dc e a, dc e b]) (dc a b) (by linarith)

/-- I.32: the three angles of a triangle. -/
theorem angsum (B : BookI) {a b c : Point} (h : ¬ Col a b c) :
    ∠ a:b:c + ∠ b:c:a + ∠ c:a:b = ∟ + ∟ := by
  obtain ⟨X, Y, Z, t⟩ := tri h
  obtain ⟨d, _, hd⟩ := extend_point Y b c ⟨t.2.1, t.2.2.1, ne23 h⟩
  exact (B.i32 a b c d X Y Z ⟨t, hd⟩).2

/-- Points `p` and `q` in the same direction from `v` make the same angle with any third point. -/
theorem ang_ray {v p q c : Point} (h : Col v p q) (hp : p ≠ v) (hq : q ≠ v) (hn : ¬ between p v q) (hc : c ≠ v) :
    ∠ p:v:c = ∠ q:v:c := by
  obtain ⟨L, h1, h2, h3⟩ := h
  obtain ⟨M, m1, m2⟩ := line_from_points v c hc.symm
  exact equal_angles v p q c c L M ⟨h1, h2, h3, m1, m2, m2, hp, hq, hc, hc, hn,
    fun k => (between_symm c v c k).2.2.1 rfl⟩

/-- I.13: angles on a straight line. -/
theorem ang_lin (B : BookI) {p v q c : Point} (h : between p v q) (hc : c ≠ v) :
    ∠ p:v:c + ∠ q:v:c = ∟ + ∟ := by
  have hpv := (between_symm p v q h).2.1
  have hqv := (between_symm q v p (between_symm p v q h).1).2.1
  obtain ⟨L, h1, h2⟩ := line_from_points p v hpv
  have h3 := between_same_line_out p v q L ⟨h, h1, h2⟩
  by_cases k : c.onLine L
  · by_cases s : between p v c
    · have e1 := flat_angle_onlyif p v c s
      have e2 := degenerated_angle_if v q c L ⟨hqv.symm, hc.symm, h2, h3, k,
        between_not_trans p v q c ⟨h, s⟩⟩
      linarith
    · have e1 := degenerated_angle_if v p c L ⟨hpv.symm, hc.symm, h2, h1, k, s⟩
      have e2 := ang_ray (c := q) ⟨L, h2, h1, k⟩ hpv hc s hqv
      have e3 := flat_angle_onlyif p v q h
      have e4 := ac hc hqv
      linarith
  · obtain ⟨M, m1, m2⟩ := line_from_points c v hc
    have := B.i13 c v q p M L ⟨fun e => k (e ▸ m1), ⟨m1, m2, hc⟩, ⟨h3, h1, fun e => (between_symm p v q h).2.2.1 e.symm⟩, h⟩
    have e4 := ac hc hpv
    linarith

/-- The angle over a segment is the sum of the angles over its two parts. -/
theorem ang_split {v b k c : Point} (h : between b k c) (hv : ¬ Col v b c) :
    ∠ b:v:c = ∠ b:v:k + ∠ k:v:c := by
  obtain ⟨X, Y, Z, ⟨v1, b1, vb⟩, b2, c2, c3, v3, n1, n2, n3⟩ := tri hv
  have hk := between_same_line_in b k c Y ⟨h, b2, c2⟩
  have hbk := (between_symm b k c h).2.1
  have hck := (between_symm c k b (between_symm b k c h).1).2.1
  have kX : ¬ k.onLine X := fun q => n1 (two_points_determine_line b k X Y ⟨⟨b1, q, hbk⟩, b2, hk⟩)
  have kZ : ¬ k.onLine Z := fun q => n2 (two_points_determine_line c k Y Z ⟨⟨c2, hk, hck⟩, c3, q⟩)
  exact sum_angles_onlyif v b c k X Z ⟨v1, v3, b1, c3, vb, ne13 hv, kX, kZ, fun q => n3 q.symm,
    same_side_symm k b Z (pasch_2 c k b Z ⟨(between_symm b k c h).1, c3, kZ⟩),
    same_side_symm k c X (pasch_2 b k c X ⟨h, b1, kX⟩)⟩

/-- Angles from one ray `vc`, on one side of it: `q` lies inside the angle `cvp`. -/
theorem ang_in {v c p q : Point} {N M : Line} (hv : v.onLine N) (hc : c.onLine N) (hvc : v ≠ c)
    (hs : p.sameSide q N) (hvM : v.onLine M) (hpM : p.onLine M) (h : c.sameSide q M) :
    ∠ c:v:p = ∠ c:v:q + ∠ q:v:p := by
  have hp := same_side_not_on_line p q N hs
  have hq := same_side_not_on_line q p N (same_side_symm p q N hs)
  have hqM := same_side_not_on_line q c M (same_side_symm c q M h)
  exact sum_angles_onlyif v c p q N M ⟨hv, hvM, hc, hpM, hvc, fun e => hp (e ▸ hv), hq, hqM,
    fun e => hp (e ▸ hpM), h, hs⟩

/-- The other case: `p` lies inside the angle `cvq`. -/
theorem ang_out {v c p q : Point} {N M : Line} (hv : v.onLine N) (hc : c.onLine N) (hvc : v ≠ c)
    (hs : p.sameSide q N) (hvM : v.onLine M) (hpM : p.onLine M) (hqM : ¬ q.onLine M) (h : ¬ c.sameSide q M) :
    ∠ c:v:q = ∠ c:v:p + ∠ p:v:q := by
  obtain ⟨K, k1, k2⟩ := line_thru v q
  have := triple_incidence_2 N M K v c p q ⟨hv, hvM, k1, hc, hpM, k2, hs, h, hqM, hvc.symm⟩
  exact ang_in hv hc hvc (same_side_symm p q N hs) k1 k2 this

theorem ang_tri {v c p q : Point} {N : Line} (hv : v.onLine N) (hc : c.onLine N) (hvc : v ≠ c)
    (hs : p.sameSide q N) :
    (∠ c:v:p = ∠ c:v:q ∧ ∠ p:v:q = 0) ∨ (∠ c:v:p = ∠ c:v:q + ∠ p:v:q) ∨ (∠ c:v:q = ∠ c:v:p + ∠ p:v:q) := by
  have hp : p ≠ v := fun e => same_side_not_on_line p q N hs (e ▸ hv)
  have hq : q ≠ v := fun e => same_side_not_on_line q p N (same_side_symm p q N hs) (e ▸ hv)
  obtain ⟨M, m1, m2⟩ := line_thru v p
  by_cases k : q.onLine M
  · left
    have nb : ¬ between p v q := fun b => pasch_3 p v q N ⟨b, hv⟩ hs
    have := ang_ray (c := c) ⟨M, m1, m2, k⟩ hp hq nb hvc.symm
    exact ⟨by linarith [ac hp hvc.symm, ac hq hvc.symm],
      degenerated_angle_if v p q M ⟨hp.symm, hq.symm, m1, m2, k, nb⟩⟩
  · right
    by_cases s : c.sameSide q M
    · left; linarith [ang_in hv hc hvc hs m1 m2 s, ac hp hq]
    · right; exact ang_out hv hc hvc hs m1 m2 k s

/-! ## Right angles -/

theorem right_not_col (B : BookI) {a b c : Point} (hb : a ≠ b) (hc : a ≠ c) (h : ∠ b:a:c = ∟) : ¬ Col a b c := by
  have r := right_pos
  rcases ang_cases B hb hc with ⟨n, _⟩ | ⟨_, p, _⟩ | ⟨_, p, _⟩
  · exact n
  · linarith
  · linarith

/-- I.47. -/
theorem pyth (B : BookI) {a b c : Point} (hb : a ≠ b) (hc : a ≠ c) (h : ∠ b:a:c = ∟) :
    |(b─c)| * |(b─c)| = |(a─b)| * |(a─b)| + |(a─c)| * |(a─c)| := by
  obtain ⟨X, Y, Z, t⟩ := tri (right_not_col B hb hc h)
  have := B.i47 a b c X Y Z ⟨t, h⟩
  rw [dc a b]; exact this

/-- I.48. -/
theorem pyth_conv (B : BookI) {a b c : Point} (hb : a ≠ b) (hc : a ≠ c)
    (h : |(b─c)| * |(b─c)| = |(a─b)| * |(a─b)| + |(a─c)| * |(a─c)|) : ∠ b:a:c = ∟ := by
  have p := mul_pos (dpos hb) (dpos hc)
  rcases ang_cases B hb hc with ⟨n, _⟩ | ⟨_, _, q | q⟩ | ⟨_, _, q⟩
  · obtain ⟨X, Y, Z, t⟩ := tri n
    exact B.i48 a b c X Y Z ⟨t, by rw [dc b a]; exact h⟩
  · exfalso
    have : |(b─c)| = |(a─c)| - |(a─b)| := by linarith
    rw [this] at h; nlinarith
  · exfalso
    have : |(b─c)| = |(a─b)| - |(a─c)| := by linarith
    rw [this] at h; nlinarith
  · exfalso
    rw [q] at h; nlinarith

theorem sq_inj {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (h : x * x = y * y) : x = y := by
  rcases lt_trichotomy x y with k | k | k
  · nlinarith
  · exact k
  · nlinarith

theorem sq_lt {x y : ℝ} (hy : 0 ≤ y) (h : x * x < y * y) : x < y := by
  by_contra k
  push_neg at k
  nlinarith

/-- A right angle stays right when one of its points moves along its line. -/
theorem right_move (B : BookI) {p x x' y : Point} {L : Line} (hp : p.onLine L) (hx : x.onLine L) (hx' : x'.onLine L)
    (h1 : x ≠ p) (h2 : x' ≠ p) (h3 : y ≠ p) (h : ∠ x:p:y = ∟) : ∠ x':p:y = ∟ := by
  by_cases k : between x p x'
  · linarith [ang_lin B k h3]
  · linarith [ang_ray (c := y) ⟨L, hp, hx, hx'⟩ h1 h2 k h3]

/-- The lines `L` and `M` are square to each other at `p`. -/
def Perp (L M : Line) (p : Point) : Prop :=
  p.onLine L ∧ p.onLine M ∧ ∀ x y : Point, x.onLine L → y.onLine M → x ≠ p → y ≠ p → ∠ x:p:y = ∟

theorem Perp.symm {L M : Line} {p : Point} (h : Perp L M p) : Perp M L p :=
  ⟨h.2.1, h.1, fun x y hx hy h1 h2 => by rw [ac h1 h2]; exact h.2.2 y x hy hx h2 h1⟩

theorem perp_mk (B : BookI) {L M : Line} {p x y : Point} (hp : p.onLine L) (hp' : p.onLine M) (hx : x.onLine L)
    (hy : y.onLine M) (h1 : x ≠ p) (h2 : y ≠ p) (h : ∠ x:p:y = ∟) : Perp L M p := by
  refine ⟨hp, hp', fun x' y' hx' hy' k1 k2 => ?_⟩
  have e := right_move B hp hx hx' h1 k1 h2 h
  rw [ac k1 h2] at e
  have e2 := right_move B hp' hy hy' h2 k2 k1 e
  rw [ac k1 k2]; exact e2

theorem Perp.off (B : BookI) {L M : Line} {p y : Point} (h : Perp L M p) (hy : y.onLine M) (h1 : y ≠ p) :
    ¬ y.onLine L := by
  intro k
  exact right_not_col B h1.symm h1.symm (h.2.2 y y k hy h1 h1) ⟨L, h.1, k, k⟩

theorem perp_exists (B : BookI) {L : Line} {p : Point} (hp : p.onLine L) : ∃ M : Line, Perp L M p := by
  obtain ⟨q, hq, hqL⟩ := exists_distincts_points_on_line L p
  obtain ⟨f, hf, hr⟩ := B.i11 p q L ⟨hp, hqL, hq⟩
  have hfp : f ≠ p := fun e => hf (e ▸ hp)
  obtain ⟨M, m1, m2⟩ := line_from_points p f hfp.symm
  exact ⟨M, perp_mk B hp m1 hqL m2 hq.symm hfp (by rw [ac hq.symm hfp]; exact hr)⟩

theorem perp_unique (B : BookI) {L M N : Line} {p : Point} (h1 : Perp L M p) (h2 : Perp L N p) : M = N := by
  obtain ⟨x, hx, hxL⟩ := exists_distincts_points_on_line L p
  obtain ⟨y, hyL, hb⟩ := extend_point L x p ⟨hxL, h1.1, hx.symm⟩
  obtain ⟨m, hm, hmM⟩ := exists_distincts_points_on_line M p
  obtain ⟨n, hn, hnN⟩ := exists_distincts_points_on_line N p
  have := perpendicular_unique x y p m n L M hxL hyL hb (h1.off B hmM hm.symm) (h2.off B hnN hn.symm) h1.2.1 hmM
    (h1.2.2 x m hxL hmM hx.symm hm.symm) (h2.2.2 x n hxL hnN hx.symm hn.symm)
  exact two_points_determine_line p n M N ⟨⟨h1.2.1, this, hn⟩, h2.2.1, hnN⟩

/-- Two points equally far from `c` and `m`, halfway between them: `cm` is square to their line. -/
theorem mid_right (B : BookI) {c a b m : Point} (h : between a m b) (hm : |(a─m)| = |(m─b)|)
    (hc : |(c─a)| = |(c─b)|) (hcm : c ≠ m) : ∠ a:m:c = ∟ := by
  have h1 := (between_symm a m b h).2.1
  have h2 := (between_symm b m a (between_symm a m b h).1).2.1
  have := sss B (a := m) (b := a) (c := c) (a' := m) (b' := b) (c' := c) h1.symm hcm.symm
    (by linarith [dc m a]) rfl (by linarith [dc a c, dc b c])
  linarith [ang_lin B h hcm]

/-- I.12: the perpendicular from a point to a line. -/
theorem foot (B : BookI) {L : Line} {c : Point} (hc : ¬ c.onLine L) :
    ∃ (h : Point) (M : Line), c.onLine M ∧ c ≠ h ∧ Perp L M h := by
  obtain ⟨d, h1, h2, h3⟩ := exists_point_opposite L c hc
  have hcd : c ≠ d := fun e => h3 (e ▸ same_side_rfl c L hc)
  obtain ⟨γ, g1, g2⟩ := circle_from_points c d hcd
  have hin := center_inside_circle c γ g1
  have hcut := intersection_circle_line_1 d c γ L ⟨fun o => o.2 g2, fun o => o.1 hin, h1, h2, h3⟩
  obtain ⟨e, g, he, heL, hg, hgL, heg⟩ := intersections_circle_line γ L hcut
  obtain ⟨m, hm, hmm⟩ := B.i10 e g L ⟨heL, hgL, heg⟩
  have hmL := between_same_line_in e m g L ⟨hm, heL, hgL⟩
  have hcm : c ≠ m := fun e => hc (e ▸ hmL)
  obtain ⟨M, m1, m2⟩ := line_from_points c m hcm
  have r := mid_right B hm hmm (point_on_circle_onlyif c g e γ ⟨g1, hg, he⟩) hcm
  exact ⟨m, M, m1, hcm, perp_mk B hmL m2 heL m1 (between_symm e m g hm).2.1 hcm r⟩

/-- Two lines square to `L` at different points do not meet (I.27, I.28). -/
theorem perp_no_meet (B : BookI) {L M N : Line} {p q x : Point} (h1 : Perp L M p) (h2 : Perp L N q) (hpq : p ≠ q)
    (hx : x.onLine M) (hx' : x.onLine N) : False := by
  have hxp : x ≠ p := by
    rintro rfl
    exact h2.off B hx' hpq h1.1
  have hxq : x ≠ q := by
    rintro rfl
    exact h1.off B hx hpq.symm h2.1
  have a1 := h1.2.2 q x h2.1 hx hpq.symm hxp
  have a2 := h2.2.2 p x h1.1 hx' hpq hxq
  have n := right_not_col B hpq hxp.symm a1
  have s := angsum B n
  have := ang_pos (fun k => n k.rot.swap : ¬ Col x q p)
  linarith [ac hpq.symm hxp]

/-! ## Points fixed by two distances -/

/-- I.7. -/
theorem uniq_side (B : BookI) {e d p q : Point} {L : Line} (he : e.onLine L) (hd : d.onLine L) (hed : e ≠ d)
    (hs : p.sameSide q L) (h1 : |(e─p)| = |(e─q)|) (h2 : |(d─p)| = |(d─q)|) : p = q := by
  by_contra hne
  have hp := same_side_not_on_line p q L hs
  have hq := same_side_not_on_line q p L (same_side_symm p q L hs)
  have ep : e ≠ p := fun k => hp (k ▸ he)
  have dp : p ≠ d := fun k => hp (k ▸ hd)
  have eq : e ≠ q := fun k => hq (k ▸ he)
  have dq : q ≠ d := fun k => hq (k ▸ hd)
  obtain ⟨A, a1, a2⟩ := line_from_points e p ep
  obtain ⟨C, c1, c2⟩ := line_from_points p d dp
  obtain ⟨D, d1, d2⟩ := line_from_points e q eq
  obtain ⟨F, f1, f2⟩ := line_from_points q d dq
  exact B.i7 e d p q L A C D F ⟨⟨he, hd, hed⟩, ⟨a1, a2, ep⟩, ⟨c1, c2, dp⟩, ⟨d1, d2, eq⟩, ⟨f1, f2, dq⟩, hs, hne, h1,
    by linarith [dc p d, dc q d]⟩

theorem uniq_line (B : BookI) {e d p q : Point} (hed : e ≠ d) (hc : Col e d p)
    (h1 : |(e─p)| = |(e─q)|) (h2 : |(d─p)| = |(d─q)|) : p = q := by
  by_cases hp : e = p
  · subst hp
    exact zero_segment_if e q (by linarith [dself e])
  have hp : e ≠ p := hp
  have hq : e ≠ q := by rintro rfl; linarith [dpos hp, dself e]
  have r := right_pos
  have s := sss B hed hp rfl h1 h2
  have a1 : ∠ d:e:p ≠ ∟ := fun k => right_not_col B hed hp k hc
  have hc' : Col e d q := by
    by_contra n
    have b1 := ang_pos n
    have b2 := ang_lt n
    rcases ang_cases B hed hp with ⟨n', _⟩ | ⟨_, p', _⟩ | ⟨_, p', _⟩
    · exact n' hc
    · linarith
    · linarith
  obtain ⟨L, l1, l2, l3⟩ := hc
  obtain ⟨M, m1, m2, m3⟩ := hc'
  have hL : q.onLine L := two_points_determine_line e d L M ⟨⟨l1, l2, hed⟩, m1, m2⟩ ▸ m3
  by_contra hne
  rcases between_points e p q L ⟨hp, hne, hq.symm, l1, l3, hL⟩ with k | k | k
  · linarith [between_if e p q k, dpos hne]
  · have t := ang_lin B k hed.symm
    have t1 := ac hp.symm hed.symm
    have t2 := ac hq.symm hed.symm
    exact a1 (by linarith)
  · linarith [between_if e q p k, dpos hne, dc p q]

/-- Two different points cannot both be equally far from the same three points (III.9, III.10). -/
theorem three_points (B : BookI) {e d a b c : Point} (hed : e ≠ d) (hab : a ≠ b) (hbc : b ≠ c) (hca : c ≠ a)
    (e1 : |(e─a)| = |(e─b)|) (e2 : |(e─b)| = |(e─c)|) (d1 : |(d─a)| = |(d─b)|) (d2 : |(d─b)| = |(d─c)|) : False := by
  obtain ⟨L, l1, l2⟩ := line_from_points e d hed
  have ha : ¬ a.onLine L := fun k => hab (uniq_line B hed ⟨L, l1, l2, k⟩ e1 d1)
  have hb : ¬ b.onLine L := fun k => hbc (uniq_line B hed ⟨L, l1, l2, k⟩ e2 d2)
  have hc : ¬ c.onLine L := fun k => hca (uniq_line B hed ⟨L, l1, l2, k⟩ (by linarith) (by linarith))
  rcases same_side_pigeon_hole a b c L ⟨ha, hb, hc⟩ with k | k | k
  · exact hab (uniq_side B l1 l2 hed k e1 d1)
  · exact hca (uniq_side B l1 l2 hed k (by linarith) (by linarith)).symm
  · exact hbc (uniq_side B l1 l2 hed k e2 d2)

end Elements.Book3
