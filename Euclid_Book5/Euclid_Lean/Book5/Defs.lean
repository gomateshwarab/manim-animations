-- Film: V.0a The 4 Definitions and 3 Axioms.mp4   (scene V0DefinitionsAndAxioms in V0_definitions_axioms.py)
-- Proof: written for this series, plain Lean 4 (no Mathlib, no System E)
-- Status: compiled with Lean 4.19.0 on 2026-12-25, nothing left unproved
--
-- Byrne's four opening definitions and three axioms of Book V.
-- System E speaks of points, lines and circles; Book V speaks of magnitudes of any kind. So this file
-- starts from a short list of what Euclid takes for granted about magnitudes of ONE kind (`Magnitude`):
-- they add, they compare, and adding makes them greater. No division and no real numbers are used.
--
-- What is proved from that list:
--   Defs I-II   blue is a multiple of red exactly when red is a part of blue.
--   Def. IV     having a ratio goes both ways.
--   Axioms I-III, for multiples (and the "equisubmultiples" half of Axiom I). Axiom III is proved
--               from Axioms I and II, as in the film's frame 36.
-- Def. III is a relation between magnitudes of the same kind: here, two terms of the same type. The film's
-- second wrong turn (a line against an area) cannot even be written down.
-- The film's small numbers and its three wrong turns are checked at the end.

namespace Elements.Book5

/-- Magnitudes of one kind: lines, or areas, or angles. -/
class Magnitude (M : Type) extends Add M, LT M where
  add_comm : ∀ a b : M, a + b = b + a
  add_assoc : ∀ a b c : M, a + b + c = a + (b + c)
  lt_irrefl : ∀ a : M, ¬ a < a
  lt_trans : ∀ a b c : M, a < b → b < c → a < c
  /-- One is less, equal or greater. -/
  lt_tri : ∀ a b : M, a < b ∨ a = b ∨ b < a
  add_lt_add_left : ∀ a b c : M, a < b → c + a < c + b
  /-- The whole is greater than the part (Common Notion 5). -/
  lt_add_right : ∀ a b : M, a < a + b

open Magnitude

variable {M : Type} [Magnitude M]

/-- `copies k a` is `k + 1` copies of `a` laid end to end, so `copies 0 a = a`, `copies 1 a = 2a`, ...
    Counting from `k + 1` keeps out "no copies at all". -/
def copies : Nat → M → M
  | 0, a => a
  | k + 1, a => copies k a + a

/-! ## Definitions I and II: part and multiple -/

/-- Def. I: the less is contained a certain number of times exactly in the greater. -/
def IsPart (a b : M) : Prop := a < b ∧ ∃ k, copies k a = b

/-- Def. II: the greater contains the less a certain number of times exactly. -/
def IsMultiple (b a : M) : Prop := a < b ∧ ∃ k, b = copies k a

/-- The two definitions are one fact read from its two ends. -/
theorem definition_1_iff_2 (a b : M) : IsPart a b ↔ IsMultiple b a :=
  ⟨fun ⟨h, k, e⟩ => ⟨h, k, e.symm⟩, fun ⟨h, k, e⟩ => ⟨h, k, e.symm⟩⟩

/-- Twice, three times, four times...: each is a multiple. -/
theorem definition_2_multiples (a : M) (k : Nat) : IsMultiple (copies (k + 1) a) a := by
  refine ⟨?_, k + 1, rfl⟩
  show a < copies k a + a
  rw [add_comm]; exact lt_add_right _ _

/-! ## Definitions III and IV: ratio -/

/-- Def. III: a ratio is between two magnitudes of the same kind (the same type `M`). -/
structure Ratio (M : Type) where
  antecedent : M
  consequent : M

/-- Def. IV: the one which is not the greater can be multiplied so as to exceed the other. -/
def HasRatio (a b : M) : Prop :=
  (¬ b < a → ∃ k, b < copies k a) ∧ (¬ a < b → ∃ k, a < copies k b)

theorem definition_4_symm (a b : M) (h : HasRatio a b) : HasRatio b a := ⟨h.2, h.1⟩

/-- A part always has a ratio to its whole. (The converse fails: 2 and 7 below.) -/
theorem part_has_ratio (a b : M) (h : IsPart a b) : HasRatio a b := by
  obtain ⟨hlt, k, e⟩ := h
  refine ⟨fun _ => ⟨k + 1, ?_⟩, fun hn => absurd hlt hn⟩
  show b < copies k a + a
  rw [e]; exact lt_add_right _ _

/-! ## Axioms I, II, III -/

theorem add_lt_add (a b c d : M) (h : a < b) (h' : c < d) : a + c < b + d := by
  have h1 : a + c < a + d := add_lt_add_left _ _ _ h'
  have h2 : a + d < b + d := by
    rw [add_comm a d, add_comm b d]; exact add_lt_add_left _ _ _ h
  exact lt_trans _ _ _ h1 h2

/-- Axiom I: equimultiples of equal magnitudes are equal. -/
theorem axiom_1 (a b : M) (k : Nat) (h : a = b) : copies k a = copies k b := by rw [h]

/-- Axiom II: a multiple of a greater magnitude is greater than the same multiple of a less. -/
theorem axiom_2 (a b : M) (k : Nat) (h : b < a) : copies k b < copies k a := by
  induction k with
  | zero => exact h
  | succ k ih => exact add_lt_add _ _ _ _ ih h

/-- Axiom III: if a multiple of `a` is greater than the same multiple of `b`, then `a` is greater than `b`.
    `a` cannot equal `b` (Axiom I) or be less (Axiom II). -/
theorem axiom_3 (a b : M) (k : Nat) (h : copies k b < copies k a) : b < a := by
  rcases lt_tri a b with hl | he | hg
  · exact absurd (lt_trans _ _ _ h (axiom_2 b a k hl)) (lt_irrefl _)
  · rw [axiom_1 a b k he] at h; exact absurd h (lt_irrefl _)
  · exact hg

/-- Axiom I, second half: equisubmultiples of equal magnitudes are equal. -/
theorem axiom_1_submultiples (a b : M) (k : Nat) (h : copies k a = copies k b) : a = b := by
  rcases lt_tri a b with hl | he | hg
  · have := axiom_2 b a k hl; rw [h] at this; exact absurd this (lt_irrefl _)
  · exact he
  · have := axiom_2 a b k hg; rw [h] at this; exact absurd this (lt_irrefl _)

/-! ## The film's bars: whole-number lengths are magnitudes -/

/-- A bar of positive whole length. -/
structure Bar where
  len : Nat
  pos : 0 < len

theorem Bar.ext {a b : Bar} (h : a.len = b.len) : a = b := by
  cases a; cases b; cases h; rfl

instance : Magnitude Bar where
  add a b := ⟨a.len + b.len, Nat.add_pos_left a.pos _⟩
  lt a b := a.len < b.len
  add_comm a b := Bar.ext (Nat.add_comm _ _)
  add_assoc a b c := Bar.ext (Nat.add_assoc _ _ _)
  lt_irrefl a := Nat.lt_irrefl _
  lt_trans _ _ _ h h' := Nat.lt_trans h h'
  lt_tri a b := by
    rcases Nat.lt_trichotomy a.len b.len with h | h | h
    · exact Or.inl h
    · exact Or.inr (Or.inl (Bar.ext h))
    · exact Or.inr (Or.inr h)
  add_lt_add_left _ _ c h := Nat.add_lt_add_left h c.len
  lt_add_right a b := Nat.lt_add_of_pos_right b.pos

theorem copies_len (k : Nat) (a : Bar) : (copies k a).len = (k + 1) * a.len := by
  induction k with
  | zero => simp [copies]
  | succ k ih =>
    show (copies k a).len + a.len = _
    rw [ih, Nat.add_mul (k + 1) 1, Nat.one_mul]

def bar (n : Nat) (h : 0 < n := by decide) : Bar := ⟨n, h⟩

/-- Def. I in the film: three copies of 2 fill 6. -/
theorem film_part : IsPart (bar 2) (bar 6) := ⟨by show 2 < 6; decide, 2, Bar.ext rfl⟩

/-- Wrong turn 1: 4 is less than 6, but no number of copies of 4 makes 6. -/
theorem film_wrong_turn_1 : bar 4 < bar 6 ∧ ¬ IsPart (bar 4) (bar 6) := by
  refine ⟨by show 4 < 6; decide, ?_⟩
  rintro ⟨_, k, e⟩
  have h := copies_len k (bar 4)
  rw [e] at h
  have h' : 6 = (k + 1) * 4 := h
  omega

/-- Def. IV in the film: four copies of 2 pass 7, three do not, and 2 is no part of 7. -/
theorem film_ratio : HasRatio (bar 2) (bar 7) ∧ ¬ (bar 7 < copies 2 (bar 2)) ∧ ¬ IsPart (bar 2) (bar 7) := by
  refine ⟨⟨fun _ => ⟨3, by show 7 < 8; decide⟩, fun h => absurd (show 2 < 7 by decide) h⟩, by show ¬ 7 < 6; decide, ?_⟩
  rintro ⟨_, k, e⟩
  have h := copies_len k (bar 2)
  rw [e] at h
  have h' : 7 = (k + 1) * 2 := h
  omega

/-- Whole-number bars always have a ratio: the film's moving check, for every length. -/
theorem bars_have_ratio (a b : Bar) : HasRatio a b := by
  have key : ∀ x y : Bar, ∃ k, y < copies k x := fun x y => ⟨y.len, by
    show y.len < (copies y.len x).len
    rw [copies_len]
    calc y.len < y.len + 1 := Nat.lt_succ_self _
      _ = (y.len + 1) * 1 := (Nat.mul_one _).symm
      _ ≤ (y.len + 1) * x.len := Nat.mul_le_mul_left _ x.pos⟩
  exact ⟨fun _ => key a b, fun _ => key b a⟩

/-- The five stops of the moving check. Red is 2, 1, 1/2, 1/4, 1/10 against blue 7; lengths are multiplied up
    to whole numbers (by 1, 1, 2, 4, 10), and n copies pass blue while n - 1 do not. -/
theorem film_moving_check :
    (3 * 2 ≤ 7 ∧ 7 < 4 * 2) ∧ (7 * 1 ≤ 7 ∧ 7 < 8 * 1) ∧ (14 * 1 ≤ 2 * 7 ∧ 2 * 7 < 15 * 1) ∧
    (28 * 1 ≤ 4 * 7 ∧ 4 * 7 < 29 * 1) ∧ (70 * 1 ≤ 10 * 7 ∧ 10 * 7 < 71 * 1) := by decide

/-- The side never measures the diagonal: no whole numbers have p² = 2q² (squares, by I.47). -/
theorem side_never_measures_diagonal : ∀ q p : Nat, 0 < q → p * p ≠ 2 * (q * q) := by
  intro q
  induction q using Nat.strongRecOn with
  | ind q ih =>
    intro p hq h
    have hp : p % 2 = 0 := by
      rcases Nat.mod_two_eq_zero_or_one p with h0 | h1
      · exact h0
      · have : (p * p) % 2 = 1 := by rw [Nat.mul_mod, h1]
        omega
    obtain ⟨r, rfl⟩ : ∃ r, p = 2 * r := ⟨p / 2, by omega⟩
    have e : 2 * r * (2 * r) = 4 * (r * r) := by
      rw [Nat.mul_mul_mul_comm]
    have hqr : q * q = 2 * (r * r) := by omega
    have hr : 0 < r := by
      rcases Nat.eq_zero_or_pos r with h0 | h0
      · subst h0; have := Nat.mul_pos hq hq; omega
      · exact h0
    have hrq : r < q := by
      rcases Nat.lt_or_ge r q with h1 | h1
      · exact h1
      · have := Nat.mul_le_mul h1 h1; have := Nat.mul_pos hr hr; omega
    exact ih r hrq q hr hqr

/-- Two sides pass the diagonal: (2·2)² = 16 > 8 = the square on the diagonal; one side does not. -/
theorem film_diagonal : 2 * 2 < 2 * (2 * 2) ∧ 2 * (2 * 2) < (2 * 2) * (2 * 2) := by decide

/-- Wrong turn 3: 3 is greater than 2, yet two copies of 3 are less than four copies of 2. -/
theorem film_wrong_turn_3 : bar 2 < bar 3 ∧ copies 1 (bar 3) < copies 3 (bar 2) :=
  ⟨by show 2 < 3; decide, by show 6 < 8; decide⟩

end Elements.Book5
