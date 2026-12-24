-- Film: III.17 Drawing a Tangent from a Given Point.mp4   (scene III17 in III17.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_17 (B : BookI) : ∀ (a : Point) (α : Circle),
  hasCentre α ∧ ¬(a.insideCircle α) →
  ∃ (b : Point) (AB : Line), a.onLine AB ∧ touchesAt AB α b := by
  rintro a α ⟨⟨e, he⟩, ha⟩
  have hin := center_inside_circle e α he
  have ea : e ≠ a := fun k => ha (k ▸ hin)
  obtain ⟨EA, k1, k2⟩ := line_from_points e a ea
  by_cases hon : a.onCircle α
  · obtain ⟨L, hL⟩ := perp_exists B k2
    exact ⟨a, L, hL.2.1, perp_touches B he hon k1 hL.symm⟩
  obtain ⟨d, hd, dL, hb⟩ := intersection_circle_line_between_points α EA e a ⟨hin, k1, ⟨ha, hon⟩, k2⟩
  have ed := (between_symm e d a hb).2.1
  have da := (between_symm a d e (between_symm e d a hb).1).2.1.symm
  have lt := out_gt he hd ⟨ha, hon⟩
  -- the circle about e through a, and the perpendicular at d
  obtain ⟨β, b1, b2⟩ := circle_from_points e a ea
  have dβ := point_in_circle_if e a d β ⟨b1, b2, lt⟩
  obtain ⟨M, hM⟩ := perp_exists B dL
  obtain ⟨f, _, hf, fM, _⟩ := intersections_circle_line β M (intersection_circle_line_2 d β M ⟨dβ, hM.2.1⟩)
  have fd := on_ne_in hf dβ
  have rf := rad b1 hf b2
  have fo : f.outsideCircle α := gt_out he hd (by linarith)
  have ef : e ≠ f := (on_ne_in hf (center_inside_circle e β b1)).symm
  obtain ⟨EF, m1, m2⟩ := line_from_points e f ef
  obtain ⟨b, hbα, bL, hbf⟩ := intersection_circle_line_between_points α EF e f ⟨hin, m1, fo, m2⟩
  have eb := (between_symm e b f hbf).2.1
  -- triangles edf and eba agree (I.4)
  have a1 := ang_ray (v := e) (p := d) (q := a) (c := f) ⟨EA, k1, dL, k2⟩ ed.symm ea.symm (between_symm e d a hb).2.2.2 ef.symm
  have a2 := ang_ray (v := e) (p := b) (q := f) (c := a) ⟨EF, m1, bL, m2⟩ eb.symm ef.symm (between_symm e b f hbf).2.2.2 ea.symm
  have r := rad he hd hbα
  have e1 := sas B ed ef r rf (by rw [a1, a2]; exact ac ea.symm ef.symm)
  have e2 := sss B (a := d) (b := e) (c := f) (a' := b) (b' := e) (c' := a) ed.symm fd.symm
    (by linarith [dc e d, dc e b]) e1 rf
  have ba : b ≠ a := fun k => hon (k ▸ hbα)
  have hr : ∠ a:b:e = ∟ := by
    rw [ac ba.symm eb, ← e2]; exact hM.2.2 e f k1 fM ed fd
  obtain ⟨AB, n1, n2⟩ := line_from_points a b ba.symm
  exact ⟨b, AB, n1, perp_touches B he hbα m1 (perp_mk B n2 bL n1 m1 ba.symm eb hr)⟩

end Elements.Book3
