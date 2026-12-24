-- Film: III.35 Intersecting Chords Have Equal Rectangles.mp4   (scene III35 in III35.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: Rectangles are stated as products of lengths. II.5 is then algebra.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_35 (B : BookI) : ∀ (a b c d e : Point) (AC BD : Line) (α : Circle),
  hasCentre α ∧ chord a c AC α ∧ chord b d BD α ∧ AC ≠ BD ∧ between a e c ∧ between b e d →
  |(a─e)| * |(e─c)| = |(d─e)| * |(e─b)| := by
  rintro a b c d e AC BD α ⟨⟨o, ho⟩, h1, h2, _, k1, k2⟩
  have p1 := power_in B ho h1 k1
  have p2 := power_in B ho h2 k2
  rw [rad ho h1.2.1 h2.2.1] at p1
  rw [p1, ← p2, dc b e, dc e d]; ring

end Elements.Book3
