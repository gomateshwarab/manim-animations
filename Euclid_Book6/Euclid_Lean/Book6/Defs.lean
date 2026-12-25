-- Film: VI.0a The 4 Definitions.mp4   (scene VI0TheFourDefinitions in VI0_definitions.py)
-- Proof: written for this series, plain Lean 4 (no Mathlib, no System E)
-- Status: compiled with Lean 4.19.0 on 2026-12-25, nothing left unproved
--
-- Byrne's four definitions of Book VI. System E has no ratios, so this file works with whole-number
-- lengths and with figures whose corners have whole-number coordinates, as in the film.
--
-- What is proved:
--   Def. 1  similarity goes both ways, and a figure enlarged any whole number of times is similar to itself.
--   Def. 2  reciprocal sides mean equal rectangles, and the other way round; and sides that are both
--           proportional and reciprocal must be equal (the film's second wrong turn, for all whole lengths).
--   Def. 3  no line of whole length has a whole-number cut in extreme and mean ratio.
--   Def. 4  the altitude is shorter than any other line from the vertex to the base or the base produced.
--   All the film's figures and its three wrong turns.
-- Not covered: the exact cut of Def. 3 is irrational, so it is only shown to lie between 6.180 and 6.181;
-- that there is just one such cut is checked with sympy (verify_VI0.py), not here.

namespace Elements.Book6

/-- `a : b = c : d`, for positive lengths, by cross-multiplying. -/
def SameRatio (a b c d : Nat) : Prop := a * d = b * c

instance (a b c d : Nat) : Decidable (SameRatio a b c d) := inferInstanceAs (Decidable (_ = _))

/-! ## Definition 1: similar figures -/

structure Pt where
  x : Int
  y : Int
deriving DecidableEq

def dot (v a b : Pt) : Int := (a.x - v.x) * (b.x - v.x) + (a.y - v.y) * (b.y - v.y)
def cross (v a b : Pt) : Int := (a.x - v.x) * (b.y - v.y) - (a.y - v.y) * (b.x - v.x)
/-- Square on the line from `p` to `q`. -/
def sq (p q : Pt) : Int := dot p q q

/-- The angle `a v b` equals the angle `a' v' b'` (same cosine to sine), both turned the same way round. -/
def SameAngle (v a b v' a' b' : Pt) : Prop :=
  dot v a b * cross v' a' b' = cross v a b * dot v' a' b' ∧
  0 < dot v a b * dot v' a' b' + cross v a b * cross v' a' b'

/-- The sides about `v` are in the ratio of the sides about `v'` (compared by their squares). -/
def SidesProportional (v a b v' a' b' : Pt) : Prop := sq v a * sq v' b' = sq v b * sq v' a'

instance (v a b v' a' b' : Pt) : Decidable (SameAngle v a b v' a' b') := inferInstanceAs (Decidable (_ ∧ _))
instance (v a b v' a' b' : Pt) : Decidable (SidesProportional v a b v' a' b') := inferInstanceAs (Decidable (_ = _))

/-- A figure of `n` corners; corner `i` has neighbours `i + 1` and `i - 1`. -/
abbrev Figure (n : Nat) := Fin n → Pt

def EqualAngles {n : Nat} [NeZero n] (A B : Figure n) : Prop :=
  ∀ i, SameAngle (A i) (A (i + 1)) (A (i - 1)) (B i) (B (i + 1)) (B (i - 1))
def ProportionalSides {n : Nat} [NeZero n] (A B : Figure n) : Prop :=
  ∀ i, SidesProportional (A i) (A (i + 1)) (A (i - 1)) (B i) (B (i + 1)) (B (i - 1))

instance {n : Nat} [NeZero n] (A B : Figure n) : Decidable (EqualAngles A B) := inferInstanceAs (Decidable (∀ _, _))
instance {n : Nat} [NeZero n] (A B : Figure n) : Decidable (ProportionalSides A B) := inferInstanceAs (Decidable (∀ _, _))

/-- Def. 1: both tests, at every corner. -/
def Similar {n : Nat} [NeZero n] (A B : Figure n) : Prop := EqualAngles A B ∧ ProportionalSides A B

instance {n : Nat} [NeZero n] (A B : Figure n) : Decidable (Similar A B) := inferInstanceAs (Decidable (_ ∧ _))

theorem similar_symm {n : Nat} [NeZero n] {A B : Figure n} (h : Similar A B) : Similar B A := by
  refine ⟨fun i => ?_, fun i => ?_⟩
  · obtain ⟨h1, h2⟩ := h.1 i
    refine ⟨?_, ?_⟩
    · rw [Int.mul_comm, ← h1, Int.mul_comm]
    · rw [Int.mul_comm (dot (B i) _ _), Int.mul_comm (cross (B i) _ _)]; exact h2
  · have h1 := h.2 i
    show _ * _ = _ * _
    have h1 : sq (A i) (A (i + 1)) * sq (B i) (B (i - 1)) = sq (A i) (A (i - 1)) * sq (B i) (B (i + 1)) := h1
    rw [Int.mul_comm, ← h1, Int.mul_comm]

/-- Every corner moved `k` times as far from the origin. -/
def scale (k : Int) {n : Nat} (A : Figure n) : Figure n := fun i => ⟨k * (A i).x, k * (A i).y⟩

theorem mul4 (k a b : Int) : k * a * (k * b) = k * k * (a * b) := by ac_rfl

theorem dot_scale (k : Int) (v a b : Pt) :
    dot ⟨k * v.x, k * v.y⟩ ⟨k * a.x, k * a.y⟩ ⟨k * b.x, k * b.y⟩ = k * k * dot v a b := by
  simp only [dot, ← Int.mul_sub, mul4, ← Int.mul_add]

theorem cross_scale (k : Int) (v a b : Pt) :
    cross ⟨k * v.x, k * v.y⟩ ⟨k * a.x, k * a.y⟩ ⟨k * b.x, k * b.y⟩ = k * k * cross v a b := by
  simp only [cross, ← Int.mul_sub, mul4]

/-- A real corner: its two sides do not lie along one line. -/
def Corner (v a b : Pt) : Prop := cross v a b ≠ 0

/-- Def. 1 for every enlargement: a figure and the same figure `k` times as large are similar. -/
theorem scale_similar {n : Nat} [NeZero n] (A : Figure n) (k : Int) (hk : 0 < k)
    (hA : ∀ i, Corner (A i) (A (i + 1)) (A (i - 1))) : Similar A (scale k A) := by
  have kk : 0 < k * k := Int.mul_pos hk hk
  refine ⟨fun i => ⟨?_, ?_⟩, fun i => ?_⟩
  · simp only [scale, dot_scale, cross_scale]; ac_rfl
  · simp only [scale, dot_scale, cross_scale]
    generalize hd : dot (A i) (A (i + 1)) (A (i - 1)) = d
    have hc : cross (A i) (A (i + 1)) (A (i - 1)) ≠ 0 := hA i
    generalize cross (A i) (A (i + 1)) (A (i - 1)) = c at hc
    have e : d * (k * k * d) + c * (k * k * c) = k * k * (d * d + c * c) := by
      rw [Int.mul_add]; congr 1 <;> ac_rfl
    rw [e]
    have hdd : 0 ≤ d * d := by
      rcases Int.le_total 0 d with h | h
      · exact Int.mul_nonneg h h
      · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
    have hcc : 0 < c * c := by
      rcases Int.lt_or_gt_of_ne hc with h | h
      · exact Int.mul_pos_of_neg_of_neg h h
      · exact Int.mul_pos h h
    exact Int.mul_pos kk (by omega)
  · show _ * _ = _ * _
    simp only [scale, sq, dot_scale]; ac_rfl

def triangle : Figure 3 := fun i => match i with
  | 0 => ⟨0, 0⟩
  | 1 => ⟨6, 0⟩
  | 2 => ⟨3, 4⟩
def parallelogram : Figure 4 := fun i => match i with
  | 0 => ⟨0, 0⟩
  | 1 => ⟨4, 0⟩
  | 2 => ⟨7, 4⟩
  | 3 => ⟨3, 4⟩
def square4 : Figure 4 := fun i => match i with
  | 0 => ⟨0, 0⟩
  | 1 => ⟨4, 0⟩
  | 2 => ⟨4, 4⟩
  | 3 => ⟨0, 4⟩
def rectangle84 : Figure 4 := fun i => match i with
  | 0 => ⟨0, 0⟩
  | 1 => ⟨8, 0⟩
  | 2 => ⟨8, 4⟩
  | 3 => ⟨0, 4⟩
def square5 : Figure 4 := fun i => match i with
  | 0 => ⟨0, 0⟩
  | 1 => ⟨5, 0⟩
  | 2 => ⟨5, 5⟩
  | 3 => ⟨0, 5⟩
def rhombus : Figure 4 := fun i => match i with
  | 0 => ⟨0, 0⟩
  | 1 => ⟨5, 0⟩
  | 2 => ⟨8, 4⟩
  | 3 => ⟨3, 4⟩

/-- Byrne's blue triangles and red parallelograms: each pair is similar. -/
theorem film_similar : Similar triangle (scale 2 triangle) ∧ Similar parallelogram (scale 2 parallelogram) := by decide

/-- Wrong turn 1: equal angles are not enough (square and long rectangle)... -/
theorem film_wrong_turn_1 : EqualAngles square4 rectangle84 ∧ ¬ Similar square4 rectangle84 := by decide
/-- ...and neither are proportional sides (square and rhombus). -/
theorem film_wrong_turn_1' : ProportionalSides square5 rhombus ∧ ¬ Similar square5 rhombus := by decide

/-! ## Definition 2: reciprocal sides -/

/-- Def. 2: sides `a, b` of one figure, `c, d` of another: `a` is to `c` as `d` is to `b`. -/
def Reciprocal (a b c d : Nat) : Prop := SameRatio a c d b

instance (a b c d : Nat) : Decidable (Reciprocal a b c d) := inferInstanceAs (Decidable (SameRatio _ _ _ _))

/-- For rectangles this is VI.14: reciprocal sides exactly when the areas are equal. -/
theorem reciprocal_iff_equal_rectangles (a b c d : Nat) : Reciprocal a b c d ↔ a * b = c * d := Iff.rfl

/-- Wrong turn 2, for all lengths: sides both proportional and reciprocal must be equal. -/
theorem proportional_and_reciprocal (a b c d : Nat) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d)
    (hp : SameRatio a c b d) (hr : Reciprocal a b c d) : a = c ∧ b = d := by
  have hp : a * d = c * b := hp
  have hr : a * b = c * d := hr
  have key : ∀ x y p q : Nat, 0 < p → 0 < q → x < y → x * p = y * q → x * q = y * p → False := by
    intro x y p q p0 q0 hxy h1 h2
    have a1 : x * p < y * p := Nat.mul_lt_mul_of_pos_right hxy p0
    have a2 : x * q < y * q := Nat.mul_lt_mul_of_pos_right hxy q0
    omega
  have e : a = c := by
    rcases Nat.lt_trichotomy a c with h | h | h
    · exact (key a c b d hb hd h hr hp).elim
    · exact h
    · exact (key c a b d hb hd h hp.symm hr.symm).elim
  subst e
  exact ⟨rfl, Nat.eq_of_mul_eq_mul_left ha hr⟩

/-- 6 by 2 and 4 by 3 are reciprocal; 6 by 2 and 3 by 1 are proportional but not reciprocal; beside 3 stands 4. -/
theorem film_reciprocal : Reciprocal 6 2 4 3 ∧ (SameRatio 6 3 2 1 ∧ ¬ Reciprocal 6 2 3 1) ∧ Reciprocal 6 2 3 4 := by decide

/-! ## Definition 3: extreme and mean ratio -/

/-- Def. 3: the whole `g + l` is to the greater part `g` as `g` is to the less part `l`. -/
def MeanCut (g l : Nat) : Prop := SameRatio (g + l) g g l

/-- As in II.11: the square on the greater part equals the rectangle on the whole and the less. -/
theorem meanCut_iff_II_11 (g l : Nat) : MeanCut g l ↔ g * g = (g + l) * l := eq_comm

/-- No line of whole length is cut in extreme and mean ratio at a whole number. If one were, taking the less
    part from the greater would give a smaller line cut the same way, and so on without end. -/
theorem no_whole_cut : ∀ l g : Nat, 0 < l → ¬ MeanCut g l := by
  intro l
  induction l using Nat.strongRecOn with
  | ind l ih =>
    intro g hl h
    have h : (g + l) * l = g * g := h
    have hlg : l < g := by
      rcases Nat.lt_or_ge l g with h1 | h1
      · exact h1
      · have a1 : g * g ≤ l * l := Nat.mul_le_mul h1 h1
        have a2 : (g + l) * l = g * l + l * l := Nat.add_mul _ _ _
        have a3 : g * g ≤ g * l := Nat.mul_le_mul_left g h1
        have a4 := Nat.mul_pos hl hl
        omega
    obtain ⟨m, rfl⟩ : ∃ m, g = l + m := ⟨g - l, by omega⟩
    have hm : 0 < m := by omega
    simp only [Nat.add_mul, Nat.mul_add] at h
    rw [Nat.mul_comm m l] at h
    have hnew : MeanCut l m := by
      show (l + m) * m = l * l
      rw [Nat.add_mul]; omega
    have hml : m < l := by
      rcases Nat.lt_or_ge m l with h1 | h1
      · exact h1
      · have a1 : l * l ≤ l * m := Nat.mul_le_mul_left l h1
        have a2 := Nat.mul_pos hm hm
        omega
    exact ih m hml l hm hnew

/-- The film's stops on a line of 10 (in thousandths): before the cut the first ratio is the greater, after it the
    less; the cut lies between 6.180 and 6.181. -/
theorem film_moving_check :
    5000 * 5000 < 10000 * 5000 ∧ 5500 * 5500 < 10000 * 4500 ∧ 6000 * 6000 < 10000 * 4000 ∧
    6180 * 6180 < 10000 * 3820 ∧ 10000 * 3819 < 6181 * 6181 ∧ 10000 * 3000 < 7000 * 7000 := by decide

/-! ## Definition 4: altitude -/

/-- Def. 4: `f` is the foot of the altitude from `v`: on the line `ab` (the base, or the base produced),
    with `v f` perpendicular to it. -/
def IsFoot (v a b f : Pt) : Prop :=
  a ≠ b ∧ cross a b f = 0 ∧ (b.x - a.x) * (v.x - f.x) + (b.y - a.y) * (v.y - f.y) = 0

instance (v a b f : Pt) : Decidable (IsFoot v a b f) := inferInstanceAs (Decidable (_ ∧ _))

/-- With the base along the page, no line from the vertex to it is shorter than the altitude, and only the altitude
    is as short. -/
theorem altitude_shortest (vx h p : Int) :
    sq ⟨vx, h⟩ ⟨vx, 0⟩ ≤ sq ⟨vx, h⟩ ⟨p, 0⟩ ∧ (sq ⟨vx, h⟩ ⟨p, 0⟩ = sq ⟨vx, h⟩ ⟨vx, 0⟩ → p = vx) := by
  simp only [sq, dot, Int.sub_self, Int.mul_zero, Int.zero_add]
  have pos : p - vx ≠ 0 → 0 < (p - vx) * (p - vx) := by
    intro hn
    rcases Int.lt_or_gt_of_ne hn with h | h
    · exact Int.mul_pos_of_neg_of_neg h h
    · exact Int.mul_pos h h
  by_cases e : p - vx = 0
  · rw [e]; exact ⟨by simp, fun _ => by omega⟩
  · have := pos e; exact ⟨by omega, fun h => by omega⟩

/-- Byrne's blue parallelogram (both upper corners) and black triangle: the feet fall on the base produced,
    beyond its end, and each altitude is 12. -/
theorem film_base_produced :
    IsFoot ⟨9, 12⟩ ⟨0, 0⟩ ⟨5, 0⟩ ⟨9, 0⟩ ∧ IsFoot ⟨14, 12⟩ ⟨0, 0⟩ ⟨5, 0⟩ ⟨14, 0⟩ ∧ IsFoot ⟨12, 12⟩ ⟨0, 0⟩ ⟨7, 0⟩ ⟨12, 0⟩ ∧
    sq ⟨9, 12⟩ ⟨9, 0⟩ = 12 * 12 ∧ sq ⟨14, 12⟩ ⟨14, 0⟩ = 12 * 12 ∧ sq ⟨12, 12⟩ ⟨12, 0⟩ = 12 * 12 := by decide

/-- Yellow triangle and red five-sided figure, drawn twice as large to keep whole numbers: feet within the base,
    altitude 24 = 2 × 12. -/
theorem film_foot_on_base :
    IsFoot ⟨15, 24⟩ ⟨0, 0⟩ ⟨30, 0⟩ ⟨15, 0⟩ ∧ IsFoot ⟨15, 24⟩ ⟨10, 0⟩ ⟨20, 0⟩ ⟨15, 0⟩ ∧ sq ⟨15, 24⟩ ⟨15, 0⟩ = 24 * 24 := by decide

/-- Wrong turn 3: the slanting side is 13, not 12, and is not perpendicular to the base. -/
theorem film_wrong_turn_3 : sq ⟨12, 12⟩ ⟨7, 0⟩ = 13 * 13 ∧ ¬ IsFoot ⟨12, 12⟩ ⟨0, 0⟩ ⟨7, 0⟩ ⟨7, 0⟩ := by decide

/-- Another base, another altitude: the 5, 5, 6 triangle drawn 25 times as large. On base 6 the altitude is 4,
    on base 5 it is 4.8 = 120 / 25, and 6 × 4 = 5 × 4.8. -/
theorem film_two_bases :
    IsFoot ⟨75, 100⟩ ⟨0, 0⟩ ⟨150, 0⟩ ⟨75, 0⟩ ∧ sq ⟨75, 100⟩ ⟨75, 0⟩ = 100 * 100 ∧
    IsFoot ⟨150, 0⟩ ⟨0, 0⟩ ⟨75, 100⟩ ⟨54, 72⟩ ∧ sq ⟨150, 0⟩ ⟨54, 72⟩ = 120 * 120 ∧ 150 * 100 = 125 * 120 := by decide

/-- VI.1 in numbers: with one altitude `h`, the doubled triangles `b * h` and `c * h` are as their bases. -/
theorem as_their_bases (b c h : Nat) : SameRatio (b * h) (c * h) b c := by
  show b * h * c = c * h * b
  ac_rfl

theorem film_VI_1 : SameRatio 90 42 15 7 ∧ 2 * 90 = 15 * 12 ∧ 2 * 42 = 7 * 12 := by decide

end Elements.Book6
