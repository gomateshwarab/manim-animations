-- Points at equal angles round a circle, for IV.6 to IV.16. Euclid reads from the figure that equal arcs taken `n` times
-- close up and that the figure is not a star. Here both are proved: each point of the circle gets a position, its angle
-- from a fixed radius measured one way round (0 up to four right angles), and angles at the centre are differences of
-- positions.
import SystemE
import Book4.Defs
import Book4.Lemmas
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

/-! ## Angles at one point -/

theorem ang_self {o x : Point} (h : x ≠ o) : ∠ x:o:x = 0 := by
  obtain ⟨L, h1, h2⟩ := line_from_points o x h.symm
  exact degenerated_angle_if o x x L ⟨h.symm, h.symm, h1, h2, h2, fun k => (between_symm x o x k).2.2.1 rfl⟩

theorem zero_ang (B : BookI) {o x y : Point} (hx : o ≠ x) (hy : o ≠ y) (h : ∠ x:o:y = 0) (e : |(o─x)| = |(o─y)|) :
    x = y := by
  have r := right_pos
  rcases ang_cases B hx hy with ⟨_, p, _⟩ | ⟨_, _, q | q⟩ | ⟨_, p, _⟩
  · linarith
  · exact zero_segment_if x y (by linarith)
  · exact zero_segment_if x y (by linarith)
  · linarith

theorem ncol_of_ang (B : BookI) {o x y : Point} (hx : o ≠ x) (hy : o ≠ y) (h : 0 < ∠ x:o:y) (h' : ∠ x:o:y < ∟ + ∟) :
    ¬ Col o x y := by
  rcases ang_cases B hx hy with ⟨n, _⟩ | ⟨_, p, _⟩ | ⟨_, p, _⟩
  · exact n
  · linarith
  · linarith

/-- I.6. -/
theorem iso_conv (B : BookI) {a b c : Point} (n : ¬ Col a b c) (h : ∠ a:b:c = ∠ a:c:b) : |(a─b)| = |(a─c)| := by
  obtain ⟨X, Y, Z, t⟩ := tri n
  obtain ⟨X', Y', Z', t'⟩ := tri (fun k => n k.rot.rot.swap.rot.rot.swap.rot.rot.swap : ¬ Col a c b)
  exact (B.i26 a b c a c b X Y Z X' Y' Z'
    ⟨t, t', h, by linarith [ac (ne23 n) (ne13 n), ac (ne12 n) (ne23 n).symm], Or.inl (dc b c)⟩).1

/-- Rays to the two sides of the line `vc`: the angle between them is the sum of their angles with `vc`, or that sum
    completes four right angles with it. -/
theorem opp_angle (B : BookI) {v c p q : Point} {N : Line} (hv : v.onLine N) (hc : c.onLine N) (vc : v ≠ c)
    (h : p.opposingSides q N) :
    ∠ p:v:q = ∠ c:v:p + ∠ c:v:q ∨ ∠ c:v:p + ∠ c:v:q + ∠ p:v:q = ∟ + ∟ + (∟ + ∟) := by
  have pq : p ≠ q := fun e => h.2.2 (e ▸ same_side_rfl p N h.1)
  have pv : p ≠ v := fun e => h.1 (e ▸ hv)
  have qv : q ≠ v := fun e => h.2.1 (e ▸ hv)
  obtain ⟨K, pK, qK⟩ := line_from_points p q pq
  obtain ⟨k, kN, kK⟩ := intersection_lines N K (intersection_lines_opposing p q N K ⟨h, pK, qK⟩)
  have hk := pasch_4 p k q N K ⟨fun e => h.1 (e ▸ pK), kN, kK, ⟨pK, qK, pq⟩, fun e => h.1 (e ▸ kN),
    fun e => h.2.1 (e ▸ kN), h.2.2⟩
  have c1 := ac pv vc.symm
  have c2 := ac qv vc.symm
  by_cases e : k = v
  · left
    rw [e] at hk
    linarith [flat_angle_onlyif p v q hk, ang_lin B hk vc.symm]
  have n : ¬ Col v p q := by
    rintro ⟨J, j1, j2, j3⟩
    have := two_points_determine_line p q J K ⟨⟨j2, j3, pq⟩, pK, qK⟩
    have := two_points_determine_line k v K N ⟨⟨kK, this ▸ j1, e⟩, kN, hv⟩
    exact h.1 (this ▸ pK)
  have sp := ang_split hk n
  have c3 := ac pv e
  by_cases b : between k v c
  · right
    linarith [ang_lin B b pv, ang_lin B b qv]
  · left
    linarith [ang_ray (c := p) ⟨N, hv, kN, hc⟩ e vc.symm b pv, ang_ray (c := q) ⟨N, hv, kN, hc⟩ e vc.symm b qv]

/-- A point `x` on the line `oa` itself. -/
theorem on_angle (B : BookI) {o a x y : Point} {N : Line} (ho : o.onLine N) (ha : a.onLine N) (hx : x.onLine N)
    (ao : a ≠ o) (xo : x ≠ o) (yo : y ≠ o) :
    (∠ a:o:x = 0 ∧ ∠ x:o:y = ∠ a:o:y) ∨ (∠ a:o:x = ∟ + ∟ ∧ ∠ a:o:y + ∠ x:o:y = ∟ + ∟) := by
  by_cases b : between a o x
  · exact Or.inr ⟨flat_angle_onlyif a o x b, ang_lin B b yo⟩
  · exact Or.inl ⟨degenerated_angle_if o a x N ⟨ao.symm, xo.symm, ho, ha, hx, b⟩,
      (ang_ray (c := y) ⟨N, ho, ha, hx⟩ ao xo b yo).symm⟩

/-- The point where the ray `of` meets a circle about `o`. -/
theorem to_circle {o f : Point} {α : Circle} (ho : o.isCentre α) (h : o ≠ f) :
    ∃ (y : Point) (F : Line), o.onLine F ∧ f.onLine F ∧ y.onLine F ∧ y.onCircle α ∧ ¬ between f o y := by
  have hin := center_inside_circle o α ho
  obtain ⟨F, oF, fF⟩ := line_from_points o f h
  obtain ⟨d, hd, dF, hb⟩ := intersection_circle_line_extending_points α F o f ⟨hin, oF, fF, h⟩
  obtain ⟨y, hy, yF, hb'⟩ := intersection_circle_line_extending_points α F o d ⟨hin, oF, dF, (on_ne_in hd hin).symm⟩
  exact ⟨y, F, oF, fF, yF, hy, between_not_trans d o f y ⟨hb, (between_symm y o d hb').1⟩⟩

/-! ## Positions on a circle -/

/-- A centre, a point `a` of the circle, the line `oa`, and a point `p` beside it that fixes the way round. -/
structure Frame (o a p : Point) (N : Line) (α : Circle) : Prop where
  ho : o.isCentre α
  ha : a.onCircle α
  oN : o.onLine N
  aN : a.onLine N
  pN : ¬ p.onLine N

theorem frame_exists (B : BookI) {o : Point} {α : Circle} (ho : o.isCentre α) : ∃ (a p : Point) (N : Line), Frame o a p N α := by
  obtain ⟨a, ha⟩ := exists_point_on_circle α
  have oa := (on_ne_in ha (center_inside_circle o α ho)).symm
  obtain ⟨N, n1, n2⟩ := line_from_points o a oa
  obtain ⟨p, hp, _⟩ := B.i11 o a N ⟨n1, n2, oa⟩
  exact ⟨a, p, N, ho, ha, n1, n2, hp⟩

/-- `t` is the position of `x`: its angle from `oa`, measured on past `oa` produced when `x` is on the far side. -/
def Pos (o a p : Point) (N : Line) (x : Point) (t : ℝ) : Prop :=
  (¬ x.opposingSides p N ∧ t = ∠ a:o:x) ∨ (x.opposingSides p N ∧ t = ∟ + ∟ + (∟ + ∟) - ∠ a:o:x)

theorem pos_exists (o a p : Point) (N : Line) (x : Point) : ∃ t, Pos o a p N x t := by
  by_cases h : x.opposingSides p N
  · exact ⟨_, Or.inr ⟨h, rfl⟩⟩
  · exact ⟨_, Or.inl ⟨h, rfl⟩⟩

theorem Frame.ne {o a p x : Point} {N : Line} {α : Circle} (F : Frame o a p N α) (hx : x.onCircle α) : x ≠ o :=
  on_ne_in hx (center_inside_circle o α F.ho)

theorem pos_range {o a p x : Point} {N : Line} {α : Circle} {t : ℝ} (F : Frame o a p N α)
    (h : Pos o a p N x t) : 0 ≤ t ∧ t < ∟ + ∟ + (∟ + ∟) := by
  have r := right_pos
  have a1 := ang0 a o x
  have a2 := ang2 a o x
  rcases h with ⟨_, h⟩ | ⟨k, h⟩
  · constructor <;> linarith
  · have := ang_pos (not_col F.oN F.aN (F.ne F.ha).symm k.1)
    constructor <;> linarith

/-- The angle at the centre between two points is the difference of their positions, taken the short way. -/
theorem pos_dist (B : BookI) {o a p x y : Point} {N : Line} {α : Circle} {s t : ℝ} (F : Frame o a p N α)
    (hx : x.onCircle α) (hy : y.onCircle α) (h : Pos o a p N x s) (k : Pos o a p N y t) :
    ∠ x:o:y = s - t ∨ ∠ x:o:y = t - s ∨ ∠ x:o:y = ∟ + ∟ + (∟ + ∟) - (s - t) ∨
      ∠ x:o:y = ∟ + ∟ + (∟ + ∟) - (t - s) := by
  have xo := F.ne hx
  have yo := F.ne hy
  have ao := F.ne F.ha
  have c := ac xo yo
  by_cases xN : x.onLine N
  · rcases h with ⟨_, h⟩ | ⟨j, _⟩
    · rcases on_angle B F.oN F.aN xN ao xo yo with ⟨u, w⟩ | ⟨u, w⟩ <;> rcases k with ⟨_, k⟩ | ⟨_, k⟩
      · exact Or.inr (Or.inl (by linarith))
      · exact Or.inr (Or.inr (Or.inr (by linarith)))
      · exact Or.inl (by linarith)
      · exact Or.inr (Or.inl (by linarith))
    · exact absurd xN j.1
  by_cases yN : y.onLine N
  · rcases k with ⟨_, k⟩ | ⟨j, _⟩
    · rcases on_angle B F.oN F.aN yN ao yo xo with ⟨u, w⟩ | ⟨u, w⟩ <;> rcases h with ⟨_, h⟩ | ⟨_, h⟩
      · exact Or.inl (by linarith)
      · exact Or.inr (Or.inr (Or.inl (by linarith)))
      · exact Or.inr (Or.inl (by linarith))
      · exact Or.inl (by linarith)
    · exact absurd yN j.1
  have side : ∀ z : Point, ¬ z.onLine N → ¬ z.opposingSides p N → z.sameSide p N := by
    intro z hz hn
    by_contra q
    exact hn ⟨hz, F.pN, q⟩
  rcases h with ⟨h1, h⟩ | ⟨h1, h⟩ <;> rcases k with ⟨k1, k⟩ | ⟨k1, k⟩
  · have := same_side_trans p x y N ⟨same_side_symm x p N (side x xN h1), same_side_symm y p N (side y yN k1)⟩
    rcases ang_tri F.oN F.aN ao.symm this with u | u | u
    · exact Or.inl (by linarith [u.1, u.2])
    · exact Or.inl (by linarith)
    · exact Or.inr (Or.inl (by linarith))
  · have no : ¬ x.sameSide y N := fun q =>
      k1.2.2 (same_side_trans x y p N ⟨q, side x xN h1⟩)
    rcases opp_angle B F.oN F.aN ao.symm ⟨xN, yN, no⟩ with u | u
    · exact Or.inr (Or.inr (Or.inr (by linarith)))
    · exact Or.inr (Or.inl (by linarith))
  · have no : ¬ x.sameSide y N := fun q =>
      h1.2.2 (same_side_trans y x p N ⟨same_side_symm x y N q, side y yN k1⟩)
    rcases opp_angle B F.oN F.aN ao.symm ⟨xN, yN, no⟩ with u | u
    · exact Or.inr (Or.inr (Or.inl (by linarith)))
    · exact Or.inl (by linarith)
  · have : x.sameSide y N := by
      rcases same_side_pigeon_hole x y p N ⟨xN, yN, F.pN⟩ with q | q | q
      · exact q
      · exact absurd q h1.2.2
      · exact absurd q k1.2.2
    rcases ang_tri F.oN F.aN ao.symm this with u | u | u
    · exact Or.inl (by linarith [u.1, u.2])
    · exact Or.inr (Or.inl (by linarith))
    · exact Or.inl (by linarith)

theorem pos_inj (B : BookI) {o a p x y : Point} {N : Line} {α : Circle} {t : ℝ} (F : Frame o a p N α)
    (hx : x.onCircle α) (hy : y.onCircle α) (h : Pos o a p N x t) (k : Pos o a p N y t) : x = y := by
  have r := right_pos
  have a2 := ang2 x o y
  refine zero_ang B (F.ne hx).symm (F.ne hy).symm ?_ (rad F.ho hx hy)
  rcases pos_dist B F hx hy h k with u | u | u | u <;> linarith

/-- One step of a given angle round the circle, in the chosen direction (I.23). -/
theorem step (B : BookI) {o a p x u q r : Point} {N : Line} {α : Circle} {s : ℝ} (F : Frame o a p N α)
    (hx : x.onCircle α) (h : Pos o a p N x s) (n : ¬ Col q u r) :
    ∃ (y : Point) (t : ℝ), y.onCircle α ∧ Pos o a p N y t ∧
      (t = s + ∠ u:q:r ∨ t = s + ∠ u:q:r - (∟ + ∟ + (∟ + ∟))) := by
  have xo := F.ne hx
  obtain ⟨K, oK, xK⟩ := line_from_points o x xo.symm
  have aux : ∀ z : Point, ¬ z.onLine K → ∃ y : Point, y.onCircle α ∧ y.sameSide z K ∧ ∠ x:o:y = ∠ u:q:r := by
    intro z hz
    obtain ⟨f, fs, fe⟩ := copy_angle B oK xK xo.symm n hz
    have fK := same_side_not_on_line f z K fs
    have fo : f ≠ o := fun e => fK (e ▸ oK)
    obtain ⟨y, L, oL, fL, yL, hy, nb⟩ := to_circle F.ho fo.symm
    have yo := F.ne hy
    have s1 := ray_side oK oL fL yL fK yo nb
    exact ⟨y, hy, same_side_trans f y z K ⟨s1, fs⟩,
      by linarith [ang_ray (c := x) ⟨L, oL, fL, yL⟩ fo yo nb xo, ac yo xo]⟩
  obtain ⟨z, hz, _⟩ := B.i11 o x K ⟨oK, xK, xo.symm⟩
  obtain ⟨w, hw⟩ := exists_point_opposite K z hz
  obtain ⟨y, hy, ys, ye⟩ := aux z hz
  obtain ⟨y', hy', ys', ye'⟩ := aux w hw.1
  have ne : y ≠ y' := fun e => hw.2.2 (same_side_trans y w z K ⟨e ▸ ys', ys⟩)
  obtain ⟨t, ht⟩ := pos_exists o a p N y
  obtain ⟨t', ht'⟩ := pos_exists o a p N y'
  have r1 := pos_range F ht
  have r2 := pos_range F ht'
  have r0 := pos_range F h
  have p1 := ang_pos n
  have good : (t = s + ∠ u:q:r ∨ t = s + ∠ u:q:r - (∟ + ∟ + (∟ + ∟))) ∨
      (t' = s + ∠ u:q:r ∨ t' = s + ∠ u:q:r - (∟ + ∟ + (∟ + ∟))) ∨ t = t' := by
    rcases pos_dist B F hx hy h ht with d | d | d | d <;> rcases pos_dist B F hx hy' h ht' with d' | d' | d' | d'
    all_goals first
      | exact Or.inl (Or.inl (by linarith))
      | exact Or.inl (Or.inr (by linarith))
      | exact Or.inr (Or.inl (Or.inl (by linarith)))
      | exact Or.inr (Or.inl (Or.inr (by linarith)))
      | exact Or.inr (Or.inr (by linarith))
      | (exfalso; linarith [r1.1, r1.2, r2.1, r2.2])
  rcases good with g | g | g
  · exact ⟨y, t, hy, ht, g⟩
  · exact ⟨y', t', hy', ht', g⟩
  · exact absurd (pos_inj B F hy hy' ht (g ▸ ht')) ne

/-- `k` steps of size `θ`. -/
def T (θ : ℝ) : Nat → ℝ
  | 0 => 0
  | k + 1 => T θ k + θ

theorem T_nonneg {θ : ℝ} (h : 0 < θ) : ∀ k, 0 ≤ T θ k
  | 0 => by simp only [T]; linarith
  | k + 1 => by have := T_nonneg h k; simp only [T]; linarith

theorem T_lt {θ : ℝ} (h : 0 < θ) (k : Nat) : ∀ m, k < m → T θ k + θ ≤ T θ m
  | 0, h' => absurd h' (Nat.not_lt_zero k)
  | m + 1, h' => by
    simp only [T]
    rcases Nat.lt_succ_iff_lt_or_eq.mp h' with e | e
    · have := T_lt h k m e; linarith
    · subst e; linarith

theorem seq (B : BookI) {o a p u q r : Point} {N : Line} {α : Circle} (F : Frame o a p N α) (n : ¬ Col q u r) :
    ∀ k, T (∠ u:q:r) k < ∟ + ∟ + (∟ + ∟) → ∃ x : Point, x.onCircle α ∧ Pos o a p N x (T (∠ u:q:r) k)
  | 0, _ => ⟨a, F.ha, Or.inl ⟨fun k => k.1 F.aN, by rw [ang_self (F.ne F.ha)]; rfl⟩⟩
  | k + 1, h => by
    have p1 := ang_pos n
    have e : T (∠ u:q:r) (k + 1) = T (∠ u:q:r) k + ∠ u:q:r := rfl
    obtain ⟨x, hx, px⟩ := seq B F n k (by linarith)
    obtain ⟨y, t, hy, py, g | g⟩ := step B F hx px n
    · exact ⟨y, hy, by rw [e, ← g]; exact py⟩
    · have := (pos_range F py).1
      exfalso; linarith

/-! ## Regular figures in a circle -/

/-- A line meets a circle in two points only. -/
theorem no_third {a b x : Point} {L : Line} {α : Circle} (ha : a.onCircle α) (hb : b.onCircle α) (hx : x.onCircle α)
    (aL : a.onLine L) (bL : b.onLine L) (ab : a ≠ b) (xa : x ≠ a) (xb : x ≠ b) : ¬ x.onLine L := by
  intro xL
  rcases between_points a b x L ⟨ab, xb.symm, xa, aL, bL, xL⟩ with k | k | k
  · exact inside_not_on_circle b α (circle_points_between a x b α ⟨on_not_out ha, on_not_out hx, k⟩) hb
  · exact inside_not_on_circle a α (circle_points_between b x a α ⟨on_not_out hb, on_not_out hx, k⟩) ha
  · exact inside_not_on_circle x α (circle_points_between a b x α ⟨on_not_out ha, on_not_out hb, k⟩) hx

theorem centre_off {o a b : Point} {L : Line} {α : Circle} (ho : o.isCentre α) (h : chord a b L α)
    (lt : ∠ a:o:b < ∟ + ∟) : ¬ o.onLine L := by
  intro k
  have := flat_angle_onlyif a o b (circle_line_intersections o a b L α
    ⟨k, h.1.1, h.1.2.1, center_inside_circle o α ho, h.2.1, h.2.2, h.1.2.2⟩)
  linarith

/-- A point of the circle at least as far round as `b` is on the centre's side of the chord `ab`. -/
theorem far_side {o a b x : Point} {L : Line} {α : Circle} (ho : o.isCentre α) (h : chord a b L α)
    (hx : x.onCircle α) (xa : x ≠ a) (xb : x ≠ b) (lt : ∠ a:o:b < ∟ + ∟) (le : ∠ a:o:b ≤ ∠ a:o:x) : x.sameSide o L := by
  have oL := centre_off ho h lt
  obtain ⟨⟨aL, bL, ab⟩, ha, hb⟩ := h
  have hin := center_inside_circle o α ho
  have xL := no_third ha hb hx aL bL ab xa xb
  have xo := on_ne_in hx hin
  have ao := on_ne_in ha hin
  by_contra no
  obtain ⟨X, xX, oX⟩ := line_from_points x o xo
  obtain ⟨k, kL, kX⟩ := intersection_lines L X (intersection_lines_opposing x o L X ⟨⟨xL, oL, no⟩, xX, oX⟩)
  have hk := pasch_4 x k o L X ⟨fun e => oL (e ▸ oX), kL, kX, ⟨xX, oX, xo⟩, fun e => xL (e ▸ kL), fun e => oL (e ▸ kL), no⟩
  have kin := circle_points_between x o k α ⟨on_not_out hx, in_not_out hin, hk⟩
  have hk' := circle_line_intersections k a b L α ⟨kL, aL, bL, kin, ha, hb, ab⟩
  have ko : k ≠ o := fun e => oL (e ▸ kL)
  have kb : k ≠ b := (on_ne_in hb kin).symm
  have sp := ang_split hk' (fun j => not_col aL bL ab oL j.rot : ¬ Col o a b)
  have ry := ang_ray (c := a) ⟨X, oX, kX, xX⟩ ko xo (between_symm o k x (between_symm x k o hk).1).2.2.2 ao
  have := ang_pos (fun j => not_col kL bL kb oL j.rot : ¬ Col o k b)
  linarith [ac ko ao, ac xo ao]

/-- The angle of the figure at `b`, between two equal chords: with the angle at the centre it makes two right angles. -/
theorem corner_ang (B : BookI) {o a b c : Point} {α : Circle} {θ : ℝ} (ho : o.isCentre α) (ha : a.onCircle α)
    (hb : b.onCircle α) (hc : c.onCircle α) (h1 : ∠ a:o:b = θ) (h2 : ∠ b:o:c = θ) (p : 0 < θ) (lt : θ < ∟ + ∟)
    (n : ¬ Col a b c) : ∠ a:b:c + θ = ∟ + ∟ := by
  have hin := center_inside_circle o α ho
  have ao := on_ne_in ha hin
  have bo := on_ne_in hb hin
  have co := on_ne_in hc hin
  have n1 := ncol_of_ang B ao.symm bo.symm (by linarith) (by linarith)
  have n2 := ncol_of_ang B bo.symm co.symm (by linarith) (by linarith)
  have i1 := iso B (rad ho ha hb) ao.symm (ne12 n)
  have i2 := iso B (rad ho hb hc) bo.symm (ne23 n)
  have s1 := angsum B n1
  have s2 := angsum B n2
  have c1 := ac (ne12 n) bo.symm
  have c2 := ac (ne23 n) co.symm
  have c3 := ac bo ao
  have c4 := ac co bo
  have q := ang_pos (fun k => n k.swap : ¬ Col b a c)
  have q2 := ang2 a b c
  obtain ⟨M, bM, oM⟩ := line_from_points b o bo
  have aM : ¬ a.onLine M := fun k => n1 ⟨M, oM, k, bM⟩
  have cM : ¬ c.onLine M := fun k => n2 ⟨M, oM, bM, k⟩
  by_cases s : a.sameSide c M
  · rcases ang_tri bM oM bo s with u | u | u
    · linarith [u.2]
    · linarith
    · linarith
  · rcases opp_angle B bM oM bo ⟨aM, cM, s⟩ with u | u <;> linarith

/-- Points of a circle at `0, θ, 2θ, ...`, where `n` steps make four right angles, are the corners of an equilateral and
    equiangular figure of `n` sides. -/
theorem ngon (B : BookI) {o u q r : Point} {α : Circle} {n : Nat} [NeZero n] (hn : 3 ≤ n) (ho : o.isCentre α)
    (nc : ¬ Col q u r) (hT : T (∠ u:q:r) n = ∟ + ∟ + (∟ + ∟))
    (hs : ∀ i : Fin n, (i + 1).val = if i.val + 1 = n then 0 else i.val + 1) :
    ∃ v : Fin n → Point, isRegular n v ∧ (∀ i, (v i).onCircle α) ∧ (∀ i, ∠ (v i):o:(v (i + 1)) = ∠ u:q:r) ∧
      ∀ i, ∠ (v i):(v (i + 1)):(v (i + 1 + 1)) + ∠ u:q:r = ∟ + ∟ := by
  obtain ⟨a, p, N, F⟩ := frame_exists B ho
  have hin := center_inside_circle o α ho
  have p0 := ang_pos nc
  have p1 := ang_lt nc
  have ex : ∀ i : Fin n, ∃ x : Point, x.onCircle α ∧ Pos o a p N x (T (∠ u:q:r) i.val) := fun i =>
    seq B F nc i.val (by linarith [T_lt p0 i.val n i.isLt])
  obtain ⟨v, hv⟩ := Classical.axiomOfChoice ex
  have on : ∀ i, (v i).onCircle α := fun i => (hv i).1
  have vo : ∀ i, v i ≠ o := fun i => F.ne (on i)
  have e1 : ∀ k, T (∠ u:q:r) (k + 1) = T (∠ u:q:r) k + ∠ u:q:r := fun _ => rfl
  have e0 : T (∠ u:q:r) 0 = 0 := rfl
  have t0 : ∀ i : Fin n, 0 ≤ T (∠ u:q:r) i.val := fun i => T_nonneg p0 _
  have t1 : ∀ i : Fin n, T (∠ u:q:r) i.val + ∠ u:q:r ≤ ∟ + ∟ + (∟ + ∟) := fun i => hT ▸ T_lt p0 i.val n i.isLt
  -- angles at the centre
  have d : ∀ i j : Fin n, i.val < j.val →
      (∠ (v i):o:(v j) = T (∠ u:q:r) j.val - T (∠ u:q:r) i.val ∨
        ∠ (v i):o:(v j) = ∟ + ∟ + (∟ + ∟) - (T (∠ u:q:r) j.val - T (∠ u:q:r) i.val)) := by
    intro i j h
    have l := T_lt p0 _ _ h
    have a0 := ang0 (v i) o (v j)
    have a2 := ang2 (v i) o (v j)
    have r := right_pos
    rcases pos_dist B F (on i) (on j) (hv i).2 (hv j).2 with k | k | k | k
    · exfalso; linarith
    · exact Or.inl k
    · exfalso; linarith
    · exact Or.inr k
  have C1 : ∀ i, ∠ (v i):o:(v (i + 1)) = ∠ u:q:r := by
    intro i
    have h := hs i
    have a2 := ang2 (v i) o (v (i + 1))
    have c := ac (vo i) (vo (i + 1))
    by_cases e : i.val + 1 = n
    · rw [if_pos e] at h
      have q1 : T (∠ u:q:r) i.val + ∠ u:q:r = ∟ + ∟ + (∟ + ∟) := by rw [← e1, e]; exact hT
      have q2 := d (i + 1) i (by omega)
      rw [h, e0] at q2
      rcases q2 with k | k <;> linarith
    · rw [if_neg e] at h
      have q2 := d i (i + 1) (by omega)
      rw [h, e1] at q2
      rcases q2 with k | k <;> linarith
  have C2 : ∀ i, ∠ (v i):o:(v (i + 1 + 1)) = ∠ u:q:r + ∠ u:q:r ∨
      ∠ (v i):o:(v (i + 1 + 1)) = ∟ + ∟ + (∟ + ∟) - (∠ u:q:r + ∠ u:q:r) := by
    intro i
    have h := hs i
    have h' := hs (i + 1)
    have c := ac (vo i) (vo (i + 1 + 1))
    by_cases e : i.val + 1 = n
    · rw [if_pos e] at h
      rw [h, if_neg (by omega)] at h'
      have q1 : T (∠ u:q:r) i.val + ∠ u:q:r = ∟ + ∟ + (∟ + ∟) := by rw [← e1, e]; exact hT
      have q2 := d (i + 1 + 1) i (by omega)
      rw [h', e1, e0] at q2
      rcases q2 with k | k
      · exact Or.inr (by linarith)
      · exact Or.inl (by linarith)
    · rw [if_neg e] at h
      by_cases e' : i.val + 1 + 1 = n
      · rw [h, if_pos e'] at h'
        have q1 : T (∠ u:q:r) i.val + ∠ u:q:r + ∠ u:q:r = ∟ + ∟ + (∟ + ∟) := by rw [← e1, ← e1, e']; exact hT
        have q2 := d (i + 1 + 1) i (by omega)
        rw [h', e0] at q2
        rcases q2 with k | k
        · exact Or.inr (by linarith)
        · exact Or.inl (by linarith)
      · rw [h, if_neg e'] at h'
        have q2 := d i (i + 1 + 1) (by omega)
        rw [h', e1, e1] at q2
        rcases q2 with k | k
        · exact Or.inl (by linarith)
        · exact Or.inr (by linarith)
  have C3 : ∀ i j : Fin n, i ≠ j → ∠ u:q:r ≤ ∠ (v i):o:(v j) := by
    have key : ∀ i j : Fin n, i.val < j.val → ∠ u:q:r ≤ ∠ (v i):o:(v j) := by
      intro i j h
      have l := T_lt p0 _ _ h
      have a := t0 i
      have b := t1 j
      rcases d i j h with k | k <;> linarith
    intro i j h
    rcases Nat.lt_or_gt_of_ne (fun e => h (Fin.ext e)) with k | k
    · exact key i j k
    · have := key j i k
      linarith [ac (vo i) (vo j)]
  have ne : ∀ i j : Fin n, i ≠ j → v i ≠ v j := by
    intro i j h e
    have := C3 i j h
    rw [e, ang_self (vo j)] at this
    linarith
  have s1 : ∀ i : Fin n, i ≠ i + 1 := by
    intro i e
    have h := hs i
    have := congrArg Fin.val e
    by_cases k : i.val + 1 = n
    · rw [if_pos k] at h; omega
    · rw [if_neg k] at h; omega
  have s2 : ∀ i : Fin n, i ≠ i + 1 + 1 := by
    intro i e
    have h := hs i
    have h' := hs (i + 1)
    have := congrArg Fin.val e
    by_cases k : i.val + 1 = n
    · rw [if_pos k] at h
      rw [h, if_neg (by omega)] at h'; omega
    · rw [if_neg k] at h
      by_cases k' : i.val + 1 + 1 = n
      · rw [h, if_pos k'] at h'; omega
      · rw [h, if_neg k'] at h'; omega
  -- sides, angles, and every corner on one side of every side
  have side : ∀ i j : Fin n, |((v i)─(v (i + 1)))| = |((v j)─(v (j + 1)))| := fun i j =>
    sas B (vo i).symm (vo (i + 1)).symm (rad ho (on _) (on _)) (rad ho (on _) (on _)) ((C1 i).trans (C1 j).symm)
  have skip : ∀ i j : Fin n, |((v i)─(v (i + 1 + 1)))| = |((v j)─(v (j + 1 + 1)))| := by
    intro i j
    refine sas B (vo i).symm (vo (i + 1 + 1)).symm (rad ho (on _) (on _)) (rad ho (on _) (on _)) ?_
    have a := ang2 (v i) o (v (i + 1 + 1))
    have b := ang2 (v j) o (v (j + 1 + 1))
    rcases C2 i with k | k <;> rcases C2 j with k' | k' <;> linarith
  have conv : ∀ (i j k : Fin n) (L : Line), distinctPointsOnLine (v i) (v (i + 1)) L →
      j ≠ i → j ≠ i + 1 → k ≠ i → k ≠ i + 1 → (v j).sameSide (v k) L := by
    intro i j k L h j1 j2 k1 k2
    have one : ∀ m : Fin n, m ≠ i → m ≠ i + 1 → (v m).sameSide o L := fun m m1 m2 =>
      far_side ho ⟨h, on _, on _⟩ (on m) (ne _ _ m1) (ne _ _ m2) (by rw [C1 i]; exact p1)
        (by rw [C1 i]; exact C3 i m m1.symm)
    exact same_side_trans o (v j) (v k) L ⟨same_side_symm _ _ L (one j j1 j2), same_side_symm _ _ L (one k k1 k2)⟩
  refine ⟨v, ⟨fun i => ne _ _ (s1 i), side, fun i j => ?_, conv⟩, on, C1, fun i => ?_⟩
  · exact sss B (ne _ _ (s1 i)).symm (ne _ _ (s1 (i + 1))) (by linarith [side i j, dc (v i) (v (i + 1)), dc (v j) (v (j + 1))])
      (side _ _) (skip i j)
  · obtain ⟨L, l1, l2⟩ := line_from_points _ _ (ne _ _ (s1 (i + 1)))
    have off := no_third (on _) (on _) (on i) l1 l2 (ne _ _ (s1 (i + 1))) (ne _ _ (s1 i)) (ne _ _ (s2 i))
    exact corner_ang B ho (on _) (on _) (on _) (C1 i) (C1 (i + 1)) p0 p1
      (fun k => not_col l1 l2 (ne _ _ (s1 (i + 1))) off k.rot)

end Elements.Book4
