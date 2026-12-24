-- Film: IV.10 Isosceles Triangle Base Angles Twice the Apex.mp4   (scene IV10GoldenTriangle in IV10.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 24 Dec 2026 (GitHub Actions, workflow euclid-lean.yml, run 51655439785)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `Book3/FromBookI.lean`.
-- Note: The steps are Euclid's and the film's. II.11 is proved here as a construction (`golden_cut`), because Book II is a
-- Note:       separate Lean project.
import SystemE
import Book3.Prop25
import Book3.Prop32
import Book3.Prop37
import Book4.Polygon
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

/-- II.11: `ab` is cut at `c` so that the whole times the smaller part equals the square on the larger. -/
theorem golden_cut (B : BookI) {a b : Point} (ab : a ≠ b) :
    ∃ c : Point, between a c b ∧ |(a─b)| * |(b─c)| = |(a─c)| * |(a─c)| := by
  obtain ⟨L, aL, bL⟩ := line_from_points a b ab
  obtain ⟨m, hm, mm⟩ := B.i10 a b L ⟨aL, bL, ab⟩
  have am := (between_symm a m b hm).2.1
  have sm := between_if a m b hm
  -- half of `ab`, set at right angles to it at `a`
  obtain ⟨f, fL, fr⟩ := B.i11 a b L ⟨aL, bL, ab⟩
  have fa : a ≠ f := fun k => fL (k ▸ aL)
  obtain ⟨γ, hγ, mγ⟩ := circle_from_points a m am
  obtain ⟨e, F, aF, fF, eF, eγ, nb⟩ := to_circle hγ fa
  have ea := on_ne_in eγ (center_inside_circle a γ hγ)
  have er : ∠ b:a:e = ∟ := by
    linarith [ang_ray (c := b) ⟨F, aF, fF, eF⟩ fa.symm ea nb ab.symm, ac ea ab.symm]
  have e1 := rad hγ eγ mγ
  have p := pyth B ab ea.symm er
  have be : e ≠ b := by
    rintro rfl
    exact right_not_col B ab ab er ⟨L, aL, bL, bL⟩
  -- the circle about `e` through `b`, beyond `a`
  obtain ⟨δ, hδ, bδ⟩ := circle_from_points e b be
  obtain ⟨y, G, eG, aG, yG, yδ, nb'⟩ := to_circle hδ ea
  have e2 := rad hδ yδ bδ
  have L0 := dpos ab
  have M0 := dpos am
  have lt : |(e─a)| < |(e─b)| := by
    apply sq_lt (d0 _ _)
    rw [dc e a, dc e b, p]
    linarith [mul_pos L0 L0]
  have ye := on_ne_in yδ (center_inside_circle e δ hδ)
  have ya : a ≠ y := by
    rintro rfl
    linarith
  have hy : between e a y := by
    rcases between_points e a y G ⟨ea, ya, ye, eG, aG, yG⟩ with k | k | k
    · exact k
    · exact absurd k nb'
    · linarith [between_if e y a k, d0 y a]
  have e3 := between_if e a y hy
  -- `ac` equal to the part beyond `a`
  obtain ⟨ε, hε, yε⟩ := circle_from_points a y ya
  obtain ⟨c, H, aH, bH, cH, cε, nb''⟩ := to_circle hε ab
  have ca := on_ne_in cε (center_inside_circle a ε hε)
  have e4 := rad hε cε yε
  have c0 := dpos ca.symm
  have hM : |(a─b)| = |(a─m)| + |(a─m)| := by linarith
  have key : |(a─b)| * |(a─c)| + |(a─c)| * |(a─c)| = |(a─b)| * |(a─b)| := by
    have q1 : |(b─e)| = |(a─m)| + |(a─c)| := by linarith [dc e b, dc e a]
    have q2 : |(a─e)| = |(a─m)| := e1
    rw [q1, q2] at p
    linear_combination p + |(a─c)| * hM
  have cl : |(a─c)| < |(a─b)| := by
    by_contra k
    push_neg at k
    nlinarith [mul_le_mul_of_nonneg_left k L0.le, mul_pos c0 c0]
  have cb : c ≠ b := by
    rintro rfl
    linarith
  have hc : between a c b := by
    rcases between_points a c b H ⟨ca.symm, cb, ab.symm, aH, cH, bH⟩ with k | k | k
    · exact k
    · exact absurd (between_symm c a b k).1 nb''
    · linarith [between_if a b c k, d0 b c]
  refine ⟨c, hc, ?_⟩
  have q3 : |(b─c)| = |(a─b)| - |(a─c)| := by linarith [between_if a c b hc, dc c b]
  rw [q3]
  linear_combination -key

/-- The larger part has the same length from whichever end the cut is made. -/
theorem golden_unique {l x y : ℝ} (hl : 0 < l) (hx : 0 ≤ x) (hy : 0 ≤ y) (h : l * (l - x) = x * x)
    (k : l * (l - y) = y * y) : x = y := by
  rcases lt_trichotomy x y with u | u | u
  · exfalso
    nlinarith [mul_pos (sub_pos.2 u) (by linarith : 0 < x + y + l)]
  · exact u
  · exfalso
    nlinarith [mul_pos (sub_pos.2 u) (by linarith : 0 < x + y + l)]

theorem proposition_10 (B : BookI) :
    ∃ (a b d : Point) (AB BD DA : Line), formTriangle a b d AB BD DA ∧ |(a─b)| = |(a─d)| ∧
    ∠ a:b:d = ∠ b:a:d + ∠ b:a:d ∧ ∠ a:d:b = ∠ b:a:d + ∠ b:a:d := by
  obtain ⟨a, _⟩ := arbitrary_point
  obtain ⟨b, ab⟩ := distinct_points a
  obtain ⟨c, hc, cut⟩ := golden_cut B ab
  obtain ⟨c', hc', cut'⟩ := golden_cut B ab.symm
  obtain ⟨L, aL, bL⟩ := line_from_points a b ab
  have cL := between_same_line_in a c b L ⟨hc, aL, bL⟩
  have hcb := (between_symm a c b hc).1
  have ca := (between_symm a c b hc).2.1
  have bc := (between_symm b c a hcb).2.1
  have bc' := (between_symm b c' a hc').2.1
  have sc := between_if a c b hc
  have sc' := between_if b c' a hc'
  have p0 := dpos ab
  have p1 := dpos ca
  have p2 := dpos bc
  have p3 := dpos bc'
  have xy : |(a─c)| = |(b─c')| := by
    apply golden_unique p0 (d0 _ _) (d0 _ _)
    · rw [← cut]
      congr 1
      linarith [dc b c]
    · rw [← cut', dc b a]
      congr 1
      linarith [dc b a, dc c' a]
  -- the circle about `a` through `b`, and in it `bd` equal to `ac` (IV.1)
  obtain ⟨α, hα, bα⟩ := circle_from_points a b ab
  obtain ⟨γ, hγ, cγ⟩ := circle_from_points b c' bc'
  have cin := point_in_circle_if a b c' α ⟨hα, bα, by linarith [dc b a, dc c' a]⟩
  obtain ⟨d, dα, dγ⟩ := intersection_circles α γ
    (intersection_circle_circle_2 b c' α γ bα cin (center_inside_circle b γ hγ) cγ)
  have e1 := rad hα bα dα
  have e2 := rad hγ dγ cγ
  have ad := (on_ne_in dα (center_inside_circle a α hα)).symm
  have n : ¬ Col a b d := by
    rcases ang_cases B ab ad with ⟨n, _⟩ | ⟨_, _, q | q⟩ | ⟨_, _, q⟩
    · exact n
    · linarith
    · linarith
    · linarith [dc b c]
  have bd := ne23 n
  have dL : ¬ d.onLine L := fun k => n ⟨L, aL, bL, k⟩
  have cd : c ≠ d := fun k => dL (k ▸ cL)
  -- the circle through `a`, `c`, `d` (IV.5), touched by `bd` (III.37)
  obtain ⟨X, Y, Z, t⟩ := tri (not_col aL cL ca dL)
  obtain ⟨o, β, ho, aβ, cβ, dβ⟩ := proposition_25 B a c d X Y Z t
  obtain ⟨M, bM, dM⟩ := line_from_points b d bd
  have bo : b.outsideCircle β := by
    constructor
    · intro k
      exact on_ne_in cβ (circle_points_between a b c β ⟨fun j => j.2 aβ, fun j => j.1 k, hc⟩) rfl
    · intro k
      exact on_ne_in cβ (circle_points_between a b c β ⟨fun j => j.2 aβ, fun j => j.2 k, hc⟩) rfl
  have touch := proposition_37 B a d c b L M β ⟨⟨o, ho⟩, bo, ⟨⟨cL, aL, ca.symm⟩, cβ, aβ⟩, hcb, ⟨bM, dM, bd⟩, dβ,
    by rw [e2, ← xy]; exact cut⟩
  -- the angle in the alternate segment (III.32)
  obtain ⟨N, dN, cN⟩ := line_from_points d c cd.symm
  have aN : ¬ a.onLine N := fun k =>
    dL (two_points_determine_line a c N L ⟨⟨k, cN, ca⟩, aL, cL⟩ ▸ dN)
  have bN : ¬ b.onLine N := fun k =>
    dL (two_points_determine_line b c N L ⟨⟨k, cN, bc⟩, bL, cL⟩ ▸ dN)
  have alt := tangent_alternate B ho touch bM bd ⟨⟨dN, cN, cd.symm⟩, dβ, cβ⟩ aβ
    ⟨aN, bN, pasch_3 a c b N ⟨hc, cN⟩⟩
  -- the angles
  have r1 := ang_ray (c := d) ⟨L, aL, cL, bL⟩ ca.symm ab.symm (between_symm a c b hc).2.2.2 ad.symm
  have r2 := ang_ray (c := d) ⟨L, bL, cL, aL⟩ bc.symm ab (between_symm b c a hcb).2.2.2 bd.symm
  have sp := ang_split hc (fun k => n k.rot : ¬ Col d a b)
  have i1 := iso B e1 ab bd
  have s1 := angsum B n
  have nc : ¬ Col c b d := not_col cL bL bc.symm dL
  have s2 := angsum B nc
  have q1 := ac ad.symm ab.symm
  have q3 := ac bd cd
  have q4 := ac bc.symm bd.symm
  have q5 := ac ad.symm ca.symm
  have q7 := ac ad bd
  have dcb : |(d─c)| = |(d─b)| :=
    iso_conv B (fun k => nc k.rot : ¬ Col d c b) (by linarith)
  have i2 := iso B (e := c) (a := a) (b := d) (by linarith [dc c a, dc d c, dc d b]) ca.symm ad
  have q9 := ac ad cd
  obtain ⟨X', Y', Z', t'⟩ := tri n
  exact ⟨a, b, d, X', Y', Z', t', e1, by linarith, by linarith⟩

/-- The base angle of IV.10 is a fifth of four right angles. -/
theorem fifth (B : BookI) : ∃ u q r : Point, ¬ Col q u r ∧ T (∠ u:q:r) 5 = ∟ + ∟ + (∟ + ∟) := by
  obtain ⟨a, b, d, X, Y, Z, t, _, h1, h2⟩ := proposition_10 B
  have n := tri_ncol t
  have s := angsum B n
  have q1 := ac (ne13 n).symm (ne12 n).symm
  have q2 := ac (ne23 n) (ne13 n)
  exact ⟨a, b, d, fun k => n k.swap, by simp only [T]; linarith⟩

end Elements.Book4
