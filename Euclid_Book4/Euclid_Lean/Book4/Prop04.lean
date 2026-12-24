-- Film: IV.4 Inscribe a Circle in a Triangle.mp4   (scene IV4Incircle in IV4.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-25 (GitHub Actions, workflow euclid-lean.yml, run 51647164606)
-- Note: the Book I results used are named hypotheses: `B : BookI` (`Book3/FromBookI.lean`) and `hI9 : I9` (`FromBookI.lean`).
-- Note: That the two bisectors meet, which Euclid does not prove, is proved here from Post. 5 (`lines_intersect`).
import SystemE
import Book3.Circles
import Book4.Defs
import Book4.Lemmas
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem proposition_4 (B : BookI) (hI9 : I9) : ∀ (a b c : Point) (AB BC CA : Line),
  formTriangle a b c AB BC CA →
  ∃ (o : Point) (α : Circle), o.isCentre α ∧ touches AB α ∧ touches BC α ∧ touches CA α ∧
    o.sameSide a BC ∧ o.sameSide b CA ∧ o.sameSide c AB := by
  rintro a b c AB BC CA T
  have n := tri_ncol T
  have sd := angsum B n
  have pa := ang_pos n
  obtain ⟨⟨a1, b1, ab⟩, b2, c2, c3, a3, n1, n2, n3⟩ := T
  have ca := (ne13 n).symm
  have cb := (ne23 n).symm
  have k0 := ang_lt n
  -- bisect the angles at `b` and `c`
  obtain ⟨f, f1, f2, fe, fe'⟩ := bisect hI9 b2 c2 cb.symm b1 a1 ab.symm n1.symm
  obtain ⟨g, g1, g2, ge, ge'⟩ := bisect hI9 c2 b2 cb c3 a3 ca n2
  have fBC := same_side_not_on_line f a BC f1
  have gBC := same_side_not_on_line g a BC g1
  have fb : f ≠ b := fun e => fBC (e ▸ b2)
  have gc : g ≠ c := fun e => gBC (e ▸ c2)
  obtain ⟨F, bF, fF⟩ := line_from_points b f fb.symm
  obtain ⟨G, cG, gG⟩ := line_from_points c g gc.symm
  have c4 := ac cb ab
  have c5 := ac fb cb
  have c6 := ac ca ab.symm
  have p1 := ang_pos (fun k => n k.swap : ¬ Col b a c)
  have p2 := ang_pos (fun k => n k.rot : ¬ Col c a b)
  -- they meet
  obtain ⟨o, oF, oG, os⟩ := lines_intersect f b c g F BC G
    ⟨fF, bF, b2, c2, cG, gG, cb.symm, same_side_trans a f g BC ⟨same_side_symm f a BC f1, same_side_symm g a BC g1⟩,
     by linarith⟩
  have oBC := same_side_not_on_line o f BC os
  have ob : o ≠ b := fun e => oBC (e ▸ b2)
  have oc : o ≠ c := fun e => oBC (e ▸ c2)
  have og := same_side_trans f o g BC ⟨same_side_symm o f BC os,
    same_side_trans a f g BC ⟨same_side_symm f a BC f1, same_side_symm g a BC g1⟩⟩
  have r1 : ¬ between f b o := fun k => pasch_3 f b o BC ⟨k, b2⟩ (same_side_symm o f BC os)
  have r2 : ¬ between g c o := fun k => pasch_3 g c o BC ⟨k, c2⟩ (same_side_symm o g BC og)
  have sAB := same_side_trans f o c AB ⟨ray_side b1 bF fF oF (same_side_not_on_line f c AB f2) ob r1, f2⟩
  have sCA := same_side_trans g o b CA ⟨ray_side c3 cG gG oG (same_side_not_on_line g b CA g2) oc r2, g2⟩
  have sBC := same_side_trans f o a BC ⟨same_side_symm o f BC os, f1⟩
  have oAB := same_side_not_on_line o c AB sAB
  have oCA := same_side_not_on_line o b CA sCA
  have q1 := ang_ray (c := c) ⟨F, bF, fF, oF⟩ fb ob r1 cb
  have q2 := ang_ray (c := a) ⟨F, bF, fF, oF⟩ fb ob r1 ab
  have q3 := ang_ray (c := b) ⟨G, cG, gG, oG⟩ gc oc r2 cb.symm
  have q4 := ang_ray (c := a) ⟨G, cG, gG, oG⟩ gc oc r2 ca.symm
  have d1 := ac fb ab
  have d2 := ac gc cb.symm
  have d3 := ac gc ca.symm
  -- the three perpendiculars, and I.26
  obtain ⟨h, H, oH, oh, P⟩ := foot B oBC
  obtain ⟨i, I, oI, oi, Q⟩ := foot B oAB
  obtain ⟨j, J, oJ, oj, R⟩ := foot B oCA
  have lb := ang_lt (fun k => n k.swap : ¬ Col b a c)
  have lc := ang_lt (fun k => n k.rot : ¬ Col c a b)
  have e1 := equal_feet B b2 c2 cb b1 a1 ab oBC oAB oH P oI Q (by linarith) (by linarith)
  have e2 := equal_feet B c2 b2 cb.symm c3 a3 ca.symm oBC oCA oH P oJ R (by linarith) (by linarith)
  obtain ⟨α, ho, hh⟩ := circle_from_points o h oh
  have hi := point_on_circle_if o h i α ⟨ho, hh, e1.symm⟩
  have hj := point_on_circle_if o h j α ⟨ho, hh, e2.symm⟩
  exact ⟨o, α, ho, ⟨i, perp_touches B ho hi oI Q⟩, ⟨h, perp_touches B ho hh oH P⟩,
    ⟨j, perp_touches B ho hj oJ R⟩, sBC, sCA, sAB⟩

end Elements.Book4
