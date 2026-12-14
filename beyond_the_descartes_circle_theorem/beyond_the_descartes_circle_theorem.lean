/-
  Beyond the Descartes Circle Theorem — Lean 4 companion to the film
  `beyond_the_descartes_circle_theorem.py`.

  Source: J. C. Lagarias, C. L. Mallows, A. R. Wilks,
  "Beyond the Descartes Circle Theorem", arXiv:math/0101066v1 (2001).

  Core Lean 4 only (no Mathlib). Everything is over `Int`; equations with ½
  are multiplied by 2 so that they stay integral. Concrete facts are closed
  by `decide`; the one general identity uses `grind` (Lean ≥ 4.22).

  What is checked: every number the film puts on screen for its running
  example, the circles (-1, 2, 2, 3) of the paper's Figure 3, plus the general
  fact behind the Apollonian packing: the swap b ↦ 2(b₁+b₂+b₃) − b keeps the
  Descartes relation. The paper's general theorems (and their converses) are
  stated in comments and attributed, not proved here.
-/

namespace BeyondDescartes

/-! ## 1. Descartes' theorem (1.1), doubled: 2·Σ bⱼ² − (Σ bⱼ)² = 0 -/

/-- Twice the Descartes form: `2 * Σ b² - (Σ b)²`. Zero exactly when (1.1) holds. -/
def descForm (b₁ b₂ b₃ b₄ : Int) : Int :=
  2 * (b₁*b₁ + b₂*b₂ + b₃*b₃ + b₄*b₄) - (b₁ + b₂ + b₃ + b₄) * (b₁ + b₂ + b₃ + b₄)

/-- Film, act 2: (-1)² + 2² + 2² + 3² = 18 = ½(−1 + 2 + 2 + 3)². -/
theorem sum_squares_example : (-1)*(-1) + 2*2 + 2*2 + 3*3 = (18 : Int) := by decide
theorem half_square_example : (-1 + 2 + 2 + 3) * (-1 + 2 + 2 + 3) = (2 * 18 : Int) := by decide
theorem descartes_example : descForm (-1) 2 2 3 = 0 := by decide

/-- Film, act 1: the other three Figure 1 configurations (a line has bend 0). -/
theorem descartes_fig1 :
    descForm 2 2 3 15 = 0 ∧ descForm 0 1 1 4 = 0 ∧ descForm 0 0 1 1 = 0 := by decide

/-! ## 2. The swap (2.1) keeps the relation — the engine of the packing -/

/-- General identity: replacing b₄ by its partner 2(b₁+b₂+b₃) − b₄ leaves the
    Descartes form unchanged, so a Descartes quadruple stays one. -/
theorem swap_preserves (b₁ b₂ b₃ b₄ : Int) :
    descForm b₁ b₂ b₃ (2 * (b₁ + b₂ + b₃) - b₄) = descForm b₁ b₂ b₃ b₄ := by
  unfold descForm
  grind

theorem swap_preserves_descartes (b₁ b₂ b₃ b₄ : Int) (h : descForm b₁ b₂ b₃ b₄ = 0) :
    descForm b₁ b₂ b₃ (2 * (b₁ + b₂ + b₃) - b₄) = 0 := by
  rw [swap_preserves]; exact h

/-- Film, act 3: −1 + 15 = 2(2 + 2 + 3). -/
theorem swap_example : (-1 : Int) + 15 = 2 * (2 + 2 + 3) := by decide

/-! ## 3. Gaussian integers and the complex Descartes theorem (2.2) -/

/-- a + b·i with integer parts. -/
structure GInt where
  re : Int
  im : Int
  deriving DecidableEq, Repr

namespace GInt
def add (z w : GInt) : GInt := ⟨z.re + w.re, z.im + w.im⟩
def sub (z w : GInt) : GInt := ⟨z.re - w.re, z.im - w.im⟩
def mul (z w : GInt) : GInt := ⟨z.re * w.re - z.im * w.im, z.re * w.im + z.im * w.re⟩
def smul (k : Int) (z : GInt) : GInt := ⟨k * z.re, k * z.im⟩
def normSq (z : GInt) : Int := z.re * z.re + z.im * z.im
end GInt

open GInt in
/-- Twice the complex Descartes form on the products wⱼ = bⱼ zⱼ. -/
def cDescForm (w₁ w₂ w₃ w₄ : GInt) : GInt :=
  let sq := add (add (mul w₁ w₁) (mul w₂ w₂)) (add (mul w₃ w₃) (mul w₄ w₄))
  let s  := add (add w₁ w₂) (add w₃ w₄)
  sub (smul 2 sq) (mul s s)

/-- The running example: bends and bend·centre (centres 0, ½, −½, ⅔i). -/
def bends : List Int := [-1, 2, 2, 3]
def bz₁ : GInt := ⟨0, 0⟩
def bz₂ : GInt := ⟨1, 0⟩
def bz₃ : GInt := ⟨-1, 0⟩
def bz₄ : GInt := ⟨0, 2⟩

/-- Film, act 4: 0 + 1 + 1 + (2i)² = −2 and ½(2i)² = −2. -/
theorem complex_sum_example :
    GInt.add (GInt.add (GInt.mul bz₁ bz₁) (GInt.mul bz₂ bz₂))
             (GInt.add (GInt.mul bz₃ bz₃) (GInt.mul bz₄ bz₄)) = ⟨-2, 0⟩ ∧
    GInt.mul bz₄ bz₄ = GInt.smul 2 ⟨-2, 0⟩ := by decide

theorem complex_descartes_example : cDescForm bz₁ bz₂ bz₃ bz₄ = ⟨0, 0⟩ := by decide

/-- Film, act 4: the linear rule (2.4) gives 15·z′ = 2(1 − 1 + 2i) − (−1)·0 = 4i,
    so the new centre is z′ = 4i/15. -/
def bzNew : GInt := GInt.sub (GInt.smul 2 (GInt.add bz₂ (GInt.add bz₃ bz₄))) bz₁
theorem new_centre_example : bzNew = ⟨0, 4⟩ := by decide

/-- The new circle (bend 15) also satisfies the complex relation with the
    three circles it touches. -/
theorem complex_descartes_new : cDescForm bzNew bz₂ bz₃ bz₄ = ⟨0, 0⟩ := by decide

/-- Exact tangency without fractions: for signed bends bᵢ, bⱼ and wᵢ = bᵢzᵢ,
    tangency means |bⱼwᵢ − bᵢwⱼ|² = (bᵢ + bⱼ)². -/
def tangent (bi bj : Int) (wi wj : GInt) : Bool :=
  GInt.normSq (GInt.sub (GInt.smul bj wi) (GInt.smul bi wj)) == (bi + bj) * (bi + bj)

theorem example_mutually_tangent :
    tangent (-1) 2 bz₁ bz₂ ∧ tangent (-1) 2 bz₁ bz₃ ∧ tangent (-1) 3 bz₁ bz₄ ∧
    tangent 2 2 bz₂ bz₃ ∧ tangent 2 3 bz₂ bz₄ ∧ tangent 2 3 bz₃ bz₄ := by decide

theorem bend15_tangent :
    tangent 15 2 bzNew bz₂ ∧ tangent 15 2 bzNew bz₃ ∧ tangent 15 3 bzNew bz₄ := by decide

/-! ## 4. Matrix forms (2.9) and (3.11), with 2Q₂ = 2I − 11ᵀ -/

abbrev Mat := List (List Int)

def dot (r c : List Int) : Int := (List.zipWith (· * ·) r c).foldl (· + ·) 0
def col (B : Mat) (j : Nat) : List Int := B.map (·.getD j 0)
def tr (B : Mat) : Mat := (List.range (B.headD []).length).map (col B)
def mmul (A B : Mat) : Mat := A.map fun r => (tr B).map fun c => dot r c

/-- 2Q₂: ones on the diagonal, −1 elsewhere. -/
def twoQ : Mat := [[1, -1, -1, -1], [-1, 1, -1, -1], [-1, -1, 1, -1], [-1, -1, -1, 1]]

/-- Rows (b, bx, by) for the example. -/
def M : Mat := [[-1, 0, 0], [2, 1, 0], [2, -1, 0], [3, 0, 2]]

/-- Film, act 5: Mᵀ Q₂ M = diag(0, 2, 2), doubled. -/
theorem extended_descartes_example :
    mmul (tr M) (mmul twoQ M) = [[0, 0, 0], [0, 4, 0], [0, 0, 4]] := by decide

/-- Augmented rows (b̄, b, bx, by), where b̄ = b|z|² − 1/b is the bend after
    inversion in the unit circle. -/
def W : Mat := [[1, -1, 0, 0], [0, 2, 1, 0], [0, 2, -1, 0], [1, 3, 0, 2]]

/-- Film, act 5: Wᵀ Q₂ W = [[0,−4,0,0],[−4,0,0,0],[0,0,2,0],[0,0,0,2]], doubled. -/
theorem augmented_descartes_example :
    mmul (tr W) (mmul twoQ W) =
      [[0, -8, 0, 0], [-8, 0, 0, 0], [0, 0, 4, 0], [0, 0, 0, 4]] := by decide

/-- Film, act 5: inversion swaps the first two columns; the b̄ column
    (1, 0, 0, 1) is a Descartes quadruple of bends (unit circle, two lines,
    and a unit circle). -/
theorem inversion_bends : col W 0 = [1, 0, 0, 1] ∧ descForm 1 0 0 1 = 0 := by decide

/-! ## 5. Spherical and hyperbolic versions (4.3), (6.5) -/

/-- cot α = (b + b̄)/2 and coth s = (b − b̄)/2, here as exact integers. -/
def cotVals : List Int := [0, 1, 1, 2, 8]
def cothVals : List Int := [-1, 1, 1, 1, 7]

theorem cot_coth_from_W :
    ([1, 0, 0, 1, 1].zip [-1, 2, 2, 3, 15]).map (fun p => p.1 + p.2) = cotVals.map (2 * ·) ∧
    ([1, 0, 0, 1, 1].zip [-1, 2, 2, 3, 15]).map (fun p => p.2 - p.1) = cothVals.map (2 * ·) := by
  decide

/-- Film, act 6: Σ cot² = ½(Σ cot)² − 2 and Σ coth² = ½(Σ coth)² + 2, doubled. -/
theorem spherical_example : descForm 0 1 1 2 = -4 := by decide
theorem hyperbolic_example : descForm (-1) 1 1 1 = 4 := by decide

/-! ## 6. The sequences E, S, H (§7) -/

/-- Four-term window, advanced by x₍ₙ₊₁₎ = 2xₙ + 2xₙ₋₁ + 2xₙ₋₂ − xₙ₋₃. -/
def step : Int × Int × Int × Int → Int × Int × Int × Int
  | (a, b, c, d) => (b, c, d, 2*d + 2*c + 2*b - a)

def window (x : Int × Int × Int × Int) : Nat → Int × Int × Int × Int
  | 0 => x
  | n + 1 => step (window x n)

def term (x : Int × Int × Int × Int) (n : Nat) : Int := (window x n).1

def E (n : Nat) : Int := term (-1, 2, 2, 3) n
def S (n : Nat) : Int := term (0, 1, 1, 2) n
def H (n : Nat) : Int := term (-1, 1, 1, 1) n

/-- Film, act 7: the opening terms shown on screen. -/
theorem E_terms : (List.range 8).map E = [-1, 2, 2, 3, 15, 38, 110, 323] := by decide
theorem S_terms : (List.range 8).map S = [0, 1, 1, 2, 8, 21, 61, 178] := by decide
theorem H_terms : (List.range 8).map H = [-1, 1, 1, 1, 7, 17, 49, 145] := by decide

/-- Film, act 7: S + H = E (checked for the first 30 terms). -/
theorem S_add_H : ∀ n, n < 30 → S n + H n = E n := by decide

/-- Every window of four consecutive E terms is a Descartes quadruple. -/
theorem E_windows_descartes :
    ∀ n, n < 30 → descForm (E n) (E (n+1)) (E (n+2)) (E (n+3)) = 0 := by decide

/-! ## 7. Soddy–Gossett (1.2), n = 3 — stated, not proved

    For n + 2 mutually tangent spheres in ℝⁿ: Σ bⱼ² = (1/n)(Σ bⱼ)².
    Four unit spheres (bends 1) and a fifth of bend b give 3(4 + b²) = (4 + b)²,
    i.e. b² − 4b − 2 = 0, so b = 2 ± √6. The film shows the inner root 2 + √6.
    The polynomial identity below is the integer part of that check. -/
theorem soddy_gossett_n3_poly (b : Int) :
    3 * (4 + b*b) - (4 + b) * (4 + b) = 2 * (b*b - 4*b - 2) := by
  grind

end BeyondDescartes
