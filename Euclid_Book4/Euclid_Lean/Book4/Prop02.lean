-- Film: IV.2 Inscribe a Similar Triangle in a Circle.mp4   (scene IV2InscribeTriangle in IV2.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-25 (GitHub Actions, workflow euclid-lean.yml, run 51647164606)
-- Note: the Book I results used are named hypotheses: `B : BookI` (`Book3/FromBookI.lean`).
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
import SystemE
import Book3.Prop32
import Book4.Lemmas
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem proposition_2 (B : BookI) : ∀ (d e f : Point) (DE EF FD : Line) (α : Circle),
  hasCentre α ∧ formTriangle d e f DE EF FD →
  ∃ (a b c : Point) (AB BC CA : Line), formTriangle a b c AB BC CA ∧
    a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧
    ∠ b:a:c = ∠ e:d:f ∧ ∠ a:b:c = ∠ d:e:f ∧ ∠ a:c:b = ∠ d:f:e := by
  rintro d e f DE EF FD α ⟨⟨o, ho⟩, T⟩
  have n := tri_ncol T
  have sd := angsum B n
  have pd := ang_pos n
  have hin := center_inside_circle o α ho
  -- a tangent at any point `a`
  obtain ⟨a, ha⟩ := exists_point_on_circle α
  have oa := (on_ne_in ha hin).symm
  obtain ⟨M, m1, m2⟩ := line_from_points o a oa
  obtain ⟨L, hL⟩ := perp_exists B m2
  have h := perp_touches B ho ha m1 hL.symm
  obtain ⟨s, hs, sL⟩ := exists_distincts_points_on_line L a
  obtain ⟨t, tL, hst⟩ := extend_point L s a ⟨sL, h.1, hs.symm⟩
  have ta := (between_symm t a s (between_symm s a t hst).1).2.1
  -- the angles at `e` and `f`, copied on its two sides
  obtain ⟨c, hc, cs, ce⟩ := chord_angle B (p := d) (q := e) (r := f) ho h tL ta (fun k => n k.swap)
  obtain ⟨b, hb, bs, be⟩ := chord_angle B (p := d) (q := f) (r := e) ho h sL hs.symm (fun k => n k.rot)
  have bc := same_side_trans o b c L ⟨same_side_symm b o L bs, same_side_symm c o L cs⟩
  have ca : c ≠ a := fun k => same_side_not_on_line c o L cs (k ▸ h.1)
  have ba : b ≠ a := fun k => same_side_not_on_line b o L bs (k ▸ h.1)
  have l1 := ang_lin B hst ba
  have l2 := ang_lin B hst ca
  have c1 := ac (ne23 n) (ne13 n)
  have c2 := ac ca ta
  have c3 := ac ba hs.symm
  have c4 := ac (ne23 n).symm (ne12 n)
  obtain ⟨AC, x1, x2⟩ := line_from_points a c ca.symm
  obtain ⟨AB, y1, y2⟩ := line_from_points a b ba.symm
  have o1 := opp_of_lt h.1 tL ta.symm (same_side_symm b c L bc) x1 x2 (by linarith [ac (ne12 n).symm (ne13 n).symm])
  have o2 := opp_of_lt h.1 sL hs bc y1 y2 (by linarith [ac (ne12 n).symm (ne13 n).symm])
  -- the angles in the alternate segments (III.32)
  have e1 := tangent_alternate B ho h tL ta ⟨⟨x1, x2, ca.symm⟩, ha, hc⟩ hb o1
  have e2 := tangent_alternate B ho h sL hs.symm ⟨⟨y1, y2, ba.symm⟩, ha, hb⟩ hc o2
  have m : ¬ Col a b c := fun k => not_col x1 x2 ca.symm o1.1 k.rot.rot.swap
  have sa := angsum B m
  obtain ⟨X, Y, Z, T'⟩ := tri m
  exact ⟨a, b, c, X, Y, Z, T', ha, hb, hc,
    by linarith [ac (ne12 n).symm (ne13 n).symm, ac ba ca, ac (ne23 m) (ne13 m)], by linarith, by linarith⟩

end Elements.Book4
