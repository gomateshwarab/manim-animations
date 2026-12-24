-- Film: III.36 Tangent Squared Equals Secant Times External Part.mp4   (scene III36 in III36.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_36 (B : BookI) : ∀ (a b c d : Point) (DA DB : Line) (α : Circle),
  hasCentre α ∧ d.outsideCircle α ∧ chord c a DA α ∧ between d c a ∧ d.onLine DB ∧ touchesAt DB α b →
  |(a─d)| * |(d─c)| = |(d─b)| * |(d─b)| := by
  rintro a b c d DA DB α ⟨⟨o, ho⟩, hd, h, hb, dL, ht⟩
  have p := power_out B ho h hb
  have ob := (on_ne_in ht.2.1 (center_inside_circle o α ho)).symm
  have db : d ≠ b := fun k => hd.2 (k ▸ ht.2.1)
  obtain ⟨M, m1, m2⟩ := line_from_points o b ob
  have P := touches_perp B ho ht m1 m2                               -- III.18
  have q := pyth B ob.symm db.symm (P.symm.2.2 o d m1 dL ob db)     -- I.47
  rw [p, q, rad ho h.2.2 ht.2.1, dc o b, dc d b]; ring

end Elements.Book3
