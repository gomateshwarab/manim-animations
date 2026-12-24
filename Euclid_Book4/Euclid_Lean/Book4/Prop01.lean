-- Film: IV.1 Fit a Given Line in a Circle.mp4   (scene IV1FitLine in IV1.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-25 (GitHub Actions, workflow euclid-lean.yml, run 51647164606)
-- Note: I.3 (Book I, a separate Lean project) enters as the named hypothesis `hI3`; see `FromBookI.lean`.
-- Note: That the two circles meet, which Euclid does not prove, is proved here.
import SystemE
import Book3.Circles
import Book4.FromBookI
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem proposition_1 (hI3 : I3) : ∀ (a b o d e : Point) (α : Circle),
  o.isCentre α ∧ a.onCircle α ∧ b.onCircle α ∧ between a o b ∧ d ≠ e ∧ |(d─e)| ≤ |(a─b)| →
  ∃ c c' : Point, c.onCircle α ∧ c'.onCircle α ∧ |(c─c')| = |(d─e)| := by
  rintro a b o d e α ⟨_, ha, hb, hab, de, le⟩
  by_cases eq : |(d─e)| = |(a─b)|
  · exact ⟨a, b, ha, hb, eq.symm⟩
  have lt : |(d─e)| < |(a─b)| := lt_of_le_of_ne le eq
  have ab := (between_symm a o b hab).2.2.1
  obtain ⟨AB, a1, b1⟩ := line_from_points a b ab
  obtain ⟨DE, d1, e1⟩ := line_from_points d e de
  -- cut off a part equal to the given line
  obtain ⟨f, hf, fe⟩ := hI3 a b d e AB DE ⟨⟨a1, b1, ab⟩, ⟨d1, e1, de⟩, lt⟩
  have af := (between_symm a f b hf).2.1
  -- the second circle, about `a`, leaves the first one: it has `a` inside and `b` outside
  obtain ⟨β, hβ, fβ⟩ := circle_from_points a f af
  have hcut := intersection_circle_circle_1 a b α β
    ⟨ha, on_not_out hb, center_inside_circle a β hβ, gt_out hβ fβ (by linarith)⟩
  obtain ⟨c, c1, c2⟩ := intersection_circles α β hcut
  exact ⟨a, c, ha, c1, by linarith [rad hβ c2 fβ]⟩

end Elements.Book4
