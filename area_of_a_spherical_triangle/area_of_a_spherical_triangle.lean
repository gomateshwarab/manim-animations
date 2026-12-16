/-
  Area of a spherical triangle — Lean 4 companion (core Lean 4, no Mathlib)

  STATUS: NOT YET COMPILED. The Lean toolchain could not be downloaded in the
  build environment (release.lean-lang.org was blocked by the network proxy).
  Every theorem's arithmetic is mirrored in production/verify.py with
  Python integers / fractions.Fraction, and all of those checks pass.

  What is proved here
    * the Venn-diagram numbers of Scene 4                         (decide)
    * inclusion–exclusion for three sets, written region by region (omega)
    * the algebra of Scene 8: from the inclusion–exclusion equation
      4P − T = 3·(2P) − 2S + T  it follows that  T = S − P,
      where P stands for πr² and S for r²(α+β+γ)                  (omega)

  What is NOT proved here (named inputs, each checked in production/verify.py)
    * area of a lune of angle θ is 2θr²         (sphere integral; sympy)
    * area of a hemisphere is 2πr²               (lune with θ = π; sympy)
    * areas obey inclusion–exclusion            (measure theory; cited)
    * |H_B ∩ H_C| = lune at A, |H_A ∩ H_B ∩ H_C| = T,
      |H_A ∪ H_B ∪ H_C| = 4πr² − T              (geometry; Monte Carlo, 4·10⁶ points)
    * the film's angles α = 86.93°, β = 75.36°, γ = 66.67°, T ≈ 0.8545 r²
                                                (numpy + independent solid-angle formula)
  The Scene 8 algebra is stated over Int: the step is linear, so the same
  argument holds over the reals (divide both sides by 2).
-/

namespace SphericalTriangle

/-! ## Scene 4: the numbers in the Venn diagram
Regions: X only 5, Y only 4, Z only 6, X∩Y only 2, Y∩Z only 3, Z∩X only 1, all three 2. -/

theorem card_X   : 5 + 2 + 1 + 2 = 10 := by decide
theorem card_Y   : 4 + 2 + 3 + 2 = 11 := by decide
theorem card_Z   : 6 + 3 + 1 + 2 = 12 := by decide
theorem card_XY  : 2 + 2 = 4 := by decide
theorem card_YZ  : 3 + 2 = 5 := by decide
theorem card_ZX  : 1 + 2 = 3 := by decide

theorem ie_numbers : (10 + 11 + 12 : Int) - 4 - 5 - 3 + 2 = 23 := by decide
theorem direct_count : 5 + 4 + 6 + 2 + 3 + 1 + 2 = 23 := by decide

/-! ## Scene 3: inclusion–exclusion, region by region
`a b c` are the parts in exactly one set, `ab bc ca` in exactly two, `abc` in all three.
The left side is the union; the right side is the formula on screen. -/

theorem ie_three (a b c ab bc ca abc : Int) :
    a + b + c + ab + bc + ca + abc
      = (a + ab + ca + abc) + (b + ab + bc + abc) + (c + bc + ca + abc)
        - (ab + abc) - (bc + abc) - (ca + abc) + abc := by
  omega

/-- Each piece is counted once in total: 1 = 1, 2 − 1 = 1, 3 − 3 + 1 = 1. -/
theorem net_once : (1 : Int) = 1 ∧ (2 : Int) - 1 = 1 ∧ (3 : Int) - 3 + 1 = 1 := by decide

/-! ## Scene 8: the algebra
P = πr² (so the sphere is 4P and a hemisphere 2P),
S = r²(α+β+γ) (so the three lunes add up to 2S). -/

theorem girard_algebra (P S T : Int)
    (h : 4 * P - T = 3 * (2 * P) - 2 * S + T) : T = S - P := by
  omega

/-- The intermediate line on screen: 2T = 2S − 2P. -/
theorem girard_step (P S T : Int)
    (h : 4 * P - T = 3 * (2 * P) - 2 * S + T) : 2 * T = 2 * S - 2 * P := by
  omega

/-! ## Scene 8b: "the most right triangle in the world"
Measure angles and areas in units of (π/2)·r². Each right angle is 1 unit,
π is 2 units, the whole sphere 4πr² is 8 units.
T = 1 + 1 + 1 − 2 = 1 unit, which is 1 of the 8 units of the sphere. -/

theorem octant_area : (1 + 1 + 1 : Int) - 2 = 1 := by decide
theorem octant_fraction : (1 : Nat) * 8 = 8 * 1 ∧ 4 * 2 = 8 := by decide

/-! ## Scene 11: a spherical polygon with n sides
Cut it from one corner into n − 2 triangles with angle sums s₁, …, s_{n−2}
(in units of r²). Their angle sums add up to α₁ + … + αₙ, and
Σ (s_k − P) = Σ s_k − (n − 2)·P, with P = π.
The list has length n − 2; the product `length * P` is non-linear, so this
uses `grind` (Lean ≥ 4.22). -/

theorem fan_sum (P : Int) : ∀ l : List Int,
    (l.map (fun s => s - P)).sum = l.sum - (l.length : Int) * P
  | [] => by simp
  | x :: xs => by
      have ih := fan_sum P xs
      simp [List.sum_cons] at *
      grind

end SphericalTriangle
