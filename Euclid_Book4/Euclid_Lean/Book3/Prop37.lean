-- Film: III.37 Equal Square and Rectangle Prove a Tangent.mp4   (scene III37 in III37.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_37 (B : BookI) : ∀ (a b c d : Point) (DA DB : Line) (α : Circle),
  hasCentre α ∧ d.outsideCircle α ∧ chord c a DA α ∧ between d c a ∧ distinctPointsOnLine d b DB ∧ b.onCircle α ∧
  |(a─d)| * |(d─c)| = |(d─b)| * |(d─b)| →
  touchesAt DB α b := by
  rintro a b c d DA DB α ⟨⟨o, ho⟩, hd, h, hb, ⟨d1, b1, db⟩, hbα, e⟩
  have p := power_out B ho h hb                                     -- as in III.36
  have ob := (on_ne_in hbα (center_inside_circle o α ho)).symm
  obtain ⟨M, m1, m2⟩ := line_from_points o b ob
  have q : ∠ o:b:d = ∟ := by
    apply pyth_conv B ob.symm db.symm                               -- I.48
    rw [p, rad ho h.2.2 hbα, dc d b, dc o b] at e
    linarith
  exact perp_touches B ho hbα m1 (perp_mk B b1 m2 d1 m1 db ob (by rw [ac db ob]; exact q))

end Elements.Book3
