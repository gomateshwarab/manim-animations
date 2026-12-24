-- Film: IV.3 Circumscribe a Similar Triangle About a Circle.mp4   (scene IV3CircumscribeTriangle in IV3.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-25 (GitHub Actions, workflow euclid-lean.yml, run 51647164606)
-- Note: the Book I results used are named hypotheses: `B : BookI` (`Book3/FromBookI.lean`) and `hI9 : I9` (`FromBookI.lean`).
-- Note: The film copies the outside angles at the centre. Here each is halved first, and the second tangent is the
-- Note:       reflection of the first in the line to the corner. The figure is the same.
-- Note: The same-side clauses say that the circle is inside the triangle, which Euclid takes from the picture.
import SystemE
import Book3.Circles
import Book4.Defs
import Book4.Lemmas
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem proposition_3 (B : BookI) (hI9 : I9) : ∀ (d e f o : Point) (DE EF FD : Line) (α : Circle),
  formTriangle d e f DE EF FD ∧ o.isCentre α →
  ∃ (l m n : Point) (LM MN NL : Line), formTriangle l m n LM MN NL ∧
    touches LM α ∧ touches MN α ∧ touches NL α ∧
    o.sameSide l MN ∧ o.sameSide m NL ∧ o.sameSide n LM ∧
    ∠ m:l:n = ∠ e:d:f ∧ ∠ l:m:n = ∠ d:e:f ∧ ∠ l:n:m = ∠ d:f:e := by
  rintro d e f o DE EF FD α ⟨T, ho⟩
  have nd := tri_ncol T
  have sd := angsum B nd
  have pd := ang_pos nd
  have hin := center_inside_circle o α ho
  -- the base touches at any point `b`
  obtain ⟨b, hb⟩ := exists_point_on_circle α
  have ob := (on_ne_in hb hin).symm
  obtain ⟨M, oM, bM⟩ := line_from_points o b ob
  obtain ⟨L, hL⟩ := perp_exists B bM
  have h := perp_touches B ho hb oM hL.symm
  have oL := hL.symm.off B oM ob
  obtain ⟨s, hs, sL⟩ := exists_distincts_points_on_line L b
  obtain ⟨t, tL, hst⟩ := extend_point L s b ⟨sL, h.1, hs.symm⟩
  have tb := (between_symm t b s (between_symm s b t hst).1).2.1
  -- a corner on each side of it
  obtain ⟨m, a, LM, mL, ms, ta, mA, as', ea⟩ := corner B hI9 (p := d) (q := e) (r := f) ho h sL hs.symm
    (fun k => nd k.swap) oM bM
  obtain ⟨n, c, NL, nL, ns, tc, nC, cs, ec⟩ := corner B hI9 (p := d) (q := f) (r := e) ho h tL tb
    (fun k => nd k.rot) oM bM
  have mM := same_side_not_on_line m s M ms
  have nM := same_side_not_on_line n t M ns
  have mb : m ≠ b := fun k => mM (k ▸ bM)
  have nb : n ≠ b := fun k => nM (k ▸ bM)
  have far : ¬ m.sameSide n M := fun k => pasch_3 s b t M ⟨hst, bM⟩
    (same_side_trans n s t M ⟨same_side_symm s n M (same_side_trans m s n M ⟨ms, k⟩), ns⟩)
  have mn : m ≠ n := fun k => far (k ▸ same_side_rfl m M mM)
  have mid := pasch_4 m b n M L ⟨fun k => oL (k ▸ oM), bM, h.1, ⟨mL, nL, mn⟩, mb, nb, far⟩
  have mid' := (between_symm m b n mid).1
  have aL := same_side_not_on_line a o L as'
  have cL := same_side_not_on_line c o L cs
  have am : a ≠ m := fun k => aL (k ▸ mL)
  have cn : c ≠ n := fun k => cL (k ▸ nL)
  have r1 := ang_ray (c := a) ⟨L, mL, h.1, nL⟩ mb.symm mn.symm (between_symm m b n mid).2.2.2 am
  have r2 := ang_ray (c := c) ⟨L, nL, h.1, mL⟩ nb.symm mn (between_symm n b m mid').2.2.2 cn
  have c1 := ac am mb.symm
  have c2 := ac cn nb.symm
  have c3 := ac am mn.symm
  have c4 := ac cn mn
  have c5 := ac (ne13 nd) (ne23 nd)
  have c6 := ac (ne12 nd).symm (ne13 nd).symm
  have ac' := same_side_trans o a c L ⟨same_side_symm a o L as', same_side_symm c o L cs⟩
  -- the two other sides meet (Post. 5)
  obtain ⟨l, l1, l2, ls⟩ := lines_intersect a m n c LM L NL
    ⟨ta.1, mA, mL, nL, nC, tc.1, mn, ac', by linarith⟩
  have lL := same_side_not_on_line l a L ls
  have lm : l ≠ m := fun k => lL (k ▸ mL)
  have ln : l ≠ n := fun k => lL (k ▸ nL)
  have q1 := ang_ray (c := n) ⟨LM, mA, l1, ta.1⟩ lm am (fun k => pasch_3 l m a L ⟨k, mL⟩ ls) mn.symm
  have q2 := ang_ray (c := m) ⟨NL, nC, l2, tc.1⟩ ln cn (fun k => pasch_3 l n c L ⟨k, nL⟩
    (same_side_trans a l c L ⟨same_side_symm l a L ls, ac'⟩)) mn
  have sl := angsum B (fun k => not_col mL nL mn lL k.rot : ¬ Col l m n)
  have d2 := ac ln.symm lm.symm
  have d3 := ac mn ln
  -- the circle is inside
  have inside : ∀ (g x : Point) (N : Line), touchesAt N α g → g.sameSide o L → x.onLine N → ∀ y : Point,
      between x b y → o.sameSide y N := by
    intro g x N tg gs xN y hy
    have gb : b ≠ g := fun k => same_side_not_on_line g o L gs (k ▸ h.1)
    have bN : ¬ b.onLine N := fun k => (tg.2.2 b ⟨k, gb⟩).2 hb
    have oN : ¬ o.onLine N := fun k => (tg.2.2 o ⟨k, (on_ne_in tg.2.1 hin).symm⟩).1 hin
    exact same_side_trans b o y N ⟨touches_side tg (on_not_out hb) hin bN oN, pasch_2 x b y N ⟨hy, xN, bN⟩⟩
  refine ⟨l, m, n, LM, L, NL, ⟨⟨l1, mA, lm⟩, mL, nL, nC, l2, fun k => lL (k ▸ l1), fun k => lL (k ▸ l2),
      fun k => lL (two_points_determine_line m n LM L ⟨⟨mA, k ▸ nC, mn⟩, mL, nL⟩ ▸ l1)⟩,
    ⟨a, ta⟩, ⟨b, h⟩, ⟨c, tc⟩, same_side_trans a o l L ⟨as', same_side_symm l a L ls⟩,
    inside c n NL tc cs nC m mid', inside a m LM ta as' mA n mid, ?_, ?_, ?_⟩ <;> linarith

end Elements.Book4
