/-
  Sylvester's Four-Point Problem — Lean 4 companion to the film
  `sylvester_four_point_problem.py` and the paper
  `paper/Sylvesters-Four-Point-Problem.pdf`.

  Sources: K. Kedlaya and L. Ng, *Solutions to the 67th William Lowell Putnam
  Mathematical Competition* (2006), Problem A6, solutions by Daniel Kane and
  David Savitt; S. T. Sharpe, M.A. thesis (University of Georgia, 2007),
  §1.1.3 (solution by Noam Elkies); 3Blue1Brown, *The hardest problem on the
  hardest test* (2017), for Putnam 1992 A6.

  Core Lean 4 only (no Mathlib). Lean ≥ 4.22 is assumed for `grind`.

  What is checked here
  --------------------
  * Every rational number that the film and the paper put on screen. A value
    such as 35/(48π) is stored as its coefficient 35/48 of 1/π. Exact
    fractions use a small `Frac` type and are closed by `decide`.
  * The polynomial integrals ∫₀¹ c·xⁿ dx = c/(n+1) that the solutions use
    (radius densities 2r, 2r², 2r³, 6c⁵, 6c⁷), computed by a function, not
    typed in by hand.
  * General identities over `Int` coordinates, closed by `grind`: the signed
    area changes sign when two vertices swap (wrong turn 4); the split of
    [PQR] about any point O (Kane); the centroid fact used in Kane's
    correction.
  * Savitt's two linear steps (C = A, then A = 35/(48π)), done in the plane
    of pairs (coefficient of 1/π, coefficient of π).
  * Putnam 1992 A6 by counting: of the 2² (2D) and 2³ (3D) equally likely
    choices of ends, exactly one puts every point opposite the last one.

  What is NOT proved here
  -----------------------
  Core Lean has no real numbers, integrals of sin, or probability. Five
  integrals of trigonometric or root functions are taken as inputs (named `trig_*`, with their
  values in comments). Each one is a standard calculus fact, checked
  symbolically with SymPy in `production/verify.py`. The probabilistic
  modelling (the uniform densities and the independence of the variables)
  is stated in comments, not formalised.

  Status: compiles with Lean 4.22.0 (root `lean-toolchain`), no errors and
  no `sorry`; rechecked by the repository's `verify` workflow on every change.
-/

namespace Sylvester

/-! ## 0. Exact fractions -/

/-- A fraction `num / den`. `den` must be positive. -/
structure Frac where
  num : Int
  den : Nat
  deriving Repr

namespace Frac
def add (a b : Frac) : Frac := ⟨a.num * b.den + b.num * a.den, a.den * b.den⟩
def sub (a b : Frac) : Frac := ⟨a.num * b.den - b.num * a.den, a.den * b.den⟩
def mul (a b : Frac) : Frac := ⟨a.num * b.num, a.den * b.den⟩
/-- Equality of values (cross-multiplication). -/
def same (a b : Frac) : Bool := a.num * (b.den : Int) == b.num * (a.den : Int)
end Frac

open Frac

/-- Shorthand: `q n d` is n/d. -/
def q (n : Int) (d : Nat) : Frac := ⟨n, d⟩

/-- ∫₀¹ c·xⁿ dx = c/(n+1). -/
def intMono (c : Frac) (n : Nat) : Frac := ⟨c.num, c.den * (n + 1)⟩

/-! ## 1. The reduction: P(convex) = 1 − (4/π)·E[PQR]

  The quadrilateral is not convex exactly when one point lies inside the
  triangle of the other three. The four cases do not overlap, so
  P(convex) = 1 − 4·P(S ∈ △PQR), and P(S ∈ △PQR) = E[PQR]/π.
  With E[PQR] = (35/48)/π, the coefficient of 1/π² is 4 · 35/48 = 35/12. -/

theorem reduction_coefficient : same (mul (q 4 1) (q 35 48)) (q 35 12) = true := by decide

/-! ## 2. Geometry identities (any integer coordinates) -/

structure Pt where
  x : Int
  y : Int

/-- Twice the signed area of the triangle ABC (the shoelace determinant). -/
def cross (A B C : Pt) : Int :=
  (B.x - A.x) * (C.y - A.y) - (B.y - A.y) * (C.x - A.x)

/-- Wrong turn 4: swapping two vertices flips the sign of the signed area.
    So, by symmetry, the signed area of a random triangle averages to 0,
    and dropping the absolute value gives the false answer P(convex) = 1. -/
theorem cross_swap (P Q R : Pt) : cross Q P R = - cross P Q R := by
  unfold cross; grind

/-- Kane's split: [PQR] = [OPQ] + [OQR] + [ORP] as signed areas, for every O.
    The ± signs in the film are the signs of these three terms. -/
theorem split_about (O P Q R : Pt) :
    cross P Q R = cross O P Q + cross O Q R + cross O R P := by
  unfold cross; grind

/-- Centroid fact, scaled by 3 to stay integral. Put G = (X+Y+Z)/3, and
    multiply every coordinate by 3 (areas scale by 9). Then
    9·[G X Y] = 3·[X Y Z], that is [G X Y] = ⅓[X Y Z].
    Since the expected value of [T X Y] for uniform T in △XYZ is [G X Y],
    the expected value of [OPQ] + [OQR] in Kane's correction is ⅔[OPR]. -/
theorem centroid_third (X Y Z : Pt) :
    cross ⟨X.x + Y.x + Z.x, X.y + Y.y + Z.y⟩ ⟨3 * X.x, 3 * X.y⟩ ⟨3 * Y.x, 3 * Y.y⟩
      = 3 * cross X Y Z := by
  unfold cross; grind

/-! ## 3. Inputs: five integrals (not proved in core Lean)

  Each value is stored by its coefficient of π:
  * `trig_sin`     ∫₀^π sin θ dθ         = 2        (stored as the value 2)
  * `trig_tsin`    ∫₀^π θ sin θ dθ       = π
  * `trig_sin2`    ∫₀^π sin² θ dθ        = π/2
  * `trig_elkies`  ∫₀^π∫₀^π sin³θ sin³θ′ |sin(θ−θ′)| dθ dθ′ = 35π/128
  * `trig_cap`     ∫₀¹ (1−h²)^{3/2} dh   = 3π/16
  All five are checked symbolically in `production/verify.py`. -/

def trig_sin    : Frac := q 2 1      -- the value itself
def trig_tsin   : Frac := q 1 1      -- times π
def trig_sin2   : Frac := q 1 2      -- times π
def trig_elkies : Frac := q 35 128   -- times π
def trig_cap    : Frac := q 3 16     -- times π

/-! ## 4. Solution 1 (Daniel Kane)

  Radii have density 2r on [0,1]; the angle POQ is uniform on [0,π]; they
  are independent. On the semicircle event, θ = θ₁ + θ₂ has density 2θ/π². -/

/-- ∫₀¹ 2r·r dr = 2/3 (mean radius). -/
def meanR : Frac := intMono (q 2 1) 2
theorem meanR_val : same meanR (q 2 3) = true := by decide

/-- ∫₀¹ 2r·r² dr = 1/2 (mean squared radius). -/
def meanR2 : Frac := intMono (q 2 1) 3
theorem meanR2_val : same meanR2 (q 1 2) = true := by decide

/-- Step 6: E[OPQ] = ½·(2/3)²·(1/π)·2 = 4/(9π). Coefficient of 1/π: -/
def eOPQ : Frac := mul (mul (q 1 2) (mul meanR meanR)) trig_sin
theorem eOPQ_val : same eOPQ (q 4 9) = true := by decide

/-- Step 7: three equal terms, E[Σ] = 4/(3π). -/
def eSigma : Frac := mul (q 3 1) eOPQ
theorem eSigma_val : same eSigma (q 4 3) = true := by decide

/-- Step 10: E′[OPR] = ½·(2/3)²·(2/π²)·π = 4/(9π). -/
def ePrimeOPR : Frac := mul (mul (q 1 2) (mul meanR meanR)) (mul (q 2 1) trig_tsin)
theorem ePrimeOPR_val : same ePrimeOPR (q 4 9) = true := by decide

/-- Step 11: E′(χ[OPR]) = ½·(1/2)²·(2/π²)·(π/2) = 1/(8π). -/
def ePrimeChi : Frac := mul (mul (q 1 2) (mul meanR2 meanR2)) (mul (q 2 1) trig_sin2)
theorem ePrimeChi_val : same ePrimeChi (q 1 8) = true := by decide

/-- Step 14: the correction 2·E′[OPR] − ⅔·E′(χ[OPR]) = 8/(9π) − 1/(12π) = 29/(36π). -/
def correction : Frac := sub (mul (q 2 1) ePrimeOPR) (mul (q 2 3) ePrimeChi)
theorem correction_val : same correction (q 29 36) = true := by decide

/-- Steps 15–17: P(P′,Q′,R′ on one semicircle) = 3 · (½·½) = 3/4. -/
def pSemi : Frac := mul (q 3 1) (mul (q 1 2) (q 1 2))
theorem pSemi_val : same pSemi (q 3 4) = true := by decide

/-- The link to 1992 A6: the complement is 1/4. -/
theorem centre_in_triangle : same (sub (q 1 1) pSemi) (q 1 4) = true := by decide

/-- Step 18: E[PQR] = 4/(3π) − ¾ · 29/(36π) = 35/(48π). -/
def kane : Frac := sub eSigma (mul pSemi correction)
theorem kane_val : same kane (q 35 48) = true := by decide

/-! ## 5. Solution 2 (David Savitt)

  Areas: a (triangle), b₁..b₃ (touch a side), c₁..c₃ (at a vertex);
  A = E(a), B = E(b₁), C = E(c₁). The film's two linear steps follow. -/

/-- Comparing 4A/π with (A + 3C)/π: 4A = A + 3C forces C = A.
    (Shown over `Int` as a template; the step is the same over ℝ.) -/
theorem savitt_C_eq_A (A C : Int) (h : 4 * A = A + 3 * C) : C = A := by omega

/-- The chord density 16/(3π)·(1−h²)^{3/2} integrates to 1. -/
theorem chord_density_total : same (mul (q 16 3) trig_cap) (q 1 1) = true := by decide

/-- Numbers of the form u/π + v·π, stored as the pair (u, v). -/
structure PiPair where
  u : Frac   -- coefficient of 1/π
  v : Frac   -- coefficient of π

def PiPair.sub (a b : PiPair) : PiPair := ⟨Frac.sub a.u b.u, Frac.sub a.v b.v⟩
def PiPair.smul (k : Frac) (a : PiPair) : PiPair := ⟨mul k a.u, mul k a.v⟩

/-- B + 2A = (35 + 24π²)/(72π) = (35/72)/π + (1/3)·π. -/
def K : PiPair := ⟨q 35 72, q 1 3⟩
def piItself : PiPair := ⟨q 0 1, q 1 1⟩

/-- From 4A + 3B = π and B + 2A = K: A = (3K − π)/2. -/
def savittA : PiPair := PiPair.smul (q 1 2) (PiPair.sub (PiPair.smul (q 3 1) K) piItself)

/-- A = 35/(48π), with no π-term left: the same value as Kane's. -/
theorem savitt_val :
    same savittA.u (q 35 48) = true ∧ same savittA.v (q 0 1) = true := by decide

/-- The linear solve itself, as a template over `Int`:
    4A + 3B = π and B + 2A = K give 2A = 3K − π. -/
theorem savitt_solve (A B K piV : Int) (h₁ : 4 * A + 3 * B = piV) (h₂ : B + 2 * A = K) :
    2 * A = 3 * K - piV := by omega

/-! ## 6. Solution 3 (Noam Elkies, via Sharpe 2007 §1.1.3)

  c = distance from O to the farthest of P, Q, R. P(c ≤ r) = (r²)³ = r⁶, so
  c has density 6c⁵. Given c, E([PQR] | c) = c²·ℰ, where ℰ is the mean area
  with one vertex on the unit circle. -/

/-- The density 6c⁵ integrates to 1. -/
theorem elkies_density_total : same (intMono (q 6 1) 5) (q 1 1) = true := by decide

/-- E[c²] = ∫₀¹ 6c⁵·c² dc = 6/8 = 3/4. -/
def meanC2 : Frac := intMono (q 6 1) 7
theorem meanC2_val : same meanC2 (q 3 4) = true := by decide

/-- Polar coordinates at the boundary point: ∫₀^{2 sin θ} ρ² dρ = (8/3) sin³θ,
    so ℰ = (1/π²)·½·(8/3)²·∬ … = (32/(9π²))·∬ …  The constant 32/9: -/
def elkiesConst : Frac := mul (q 1 2) (mul (q 8 3) (q 8 3))
theorem elkiesConst_val : same elkiesConst (q 32 9) = true := by decide

/-- ℰ = (32/9)·(35/128)·(π/π²) = 35/(36π). -/
def elkiesE : Frac := mul elkiesConst trig_elkies
theorem elkiesE_val : same elkiesE (q 35 36) = true := by decide

/-- E[PQR] = E[c²]·ℰ = ¾ · 35/(36π) = 35/(48π). -/
theorem elkies_val : same (mul meanC2 elkiesE) (q 35 48) = true := by decide

/-- All three solutions agree. -/
theorem three_roads :
    same kane (q 35 48) = true ∧ same savittA.u (q 35 48) = true ∧
      same (mul meanC2 elkiesE) (q 35 48) = true := by decide

/-! ## 7. Putnam 1992 A6 by counting

  Choose random diameters (2D) or lines through the centre (3D) first, then
  the last point. Each earlier point is one of the two ends of its line, with
  equal chances, independently. The centre is inside exactly when every
  earlier point is at the end opposite the last point. `true` marks that end. -/

/-- All lists of `n` end choices. -/
def allChoices : Nat → List (List Bool)
  | 0 => [[]]
  | n + 1 => (allChoices n).flatMap (fun l => [false :: l, true :: l])

def good (l : List Bool) : Bool := l.all (fun b => b)

/-- 2D (three points on a circle): 4 equally likely choices, 1 good, so 1/4.
    This is the 1/4 in Kane's step 17. -/
theorem putnam1992_2d :
    (allChoices 2).length = 4 ∧ ((allChoices 2).filter good).length = 1 := by decide

/-- 3D (four points on a sphere): 8 equally likely choices, 1 good, so 1/8. -/
theorem putnam1992_3d :
    (allChoices 3).length = 8 ∧ ((allChoices 3).filter good).length = 1 := by decide

/-! ## 8. Floating-point values shown on screen (evaluation, not proof) -/

def piF : Float := 3.141592653589793

#eval 1 - 35 / (12 * piF * piF)          -- P(convex) ≈ 0.7045
#eval 35 / (48 * piF)                     -- E[PQR] ≈ 0.2321
#eval 128 / (45 * piF)                    -- mean distance ≈ 0.9054 (wrong turn 3)
#eval 1 - 4 / piF * (Float.sqrt 3 / 4 * (128 / (45 * piF)) * (128 / (45 * piF)))  -- ≈ 0.548 (wrong turn 3)

end Sylvester
