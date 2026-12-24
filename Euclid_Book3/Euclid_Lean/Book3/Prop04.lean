-- Film: III.4 Two Intersecting Chords do not Bisect.mp4   (scene in III4.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346)
-- Note: uses III.3, so I.5, I.8 and I.26 (Book I, a separate Lean project) are named hypotheses; see `FromBookI.lean`.
-- Note: the chords do not both pass through the centre. One of them may, which is the case Byrne adds.
import SystemE
import Book3.FromBookI
import Book3.Lemmas
import Book3.Prop03
import Mathlib.Tactic.Linarith

namespace Elements.Book3

/-- III.4: two chords `ac` and `bd` that cross at `e`, and do not both pass through the centre `f`, do not
    halve each other. -/
theorem proposition_4 (hI5 : I5) (hI8 : I8) (hI26 : I26) : ∀ (f a b c d e : Point) (AC BD : Line) (α : Circle),
  f.isCentre α ∧ distinctPointsOnLine a c AC ∧ distinctPointsOnLine b d BD ∧ AC ≠ BD ∧
  a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧ d.onCircle α ∧ between a e c ∧ between b e d ∧
  ¬(f.onLine AC ∧ f.onLine BD) →
  ¬(|(a─e)| = |(e─c)| ∧ |(b─e)| = |(e─d)|) :=
by
  rintro f a b c d e AC BD α
    ⟨hf, ⟨ha, hc, hac⟩, ⟨hb, hd, hbd⟩, hne, haα, hbα, hcα, hdα, haec, hbed, hnot⟩ ⟨hm1, hm2⟩
  have heA := between_same_line_in a e c AC ⟨haec, ha, hc⟩
  have heB := between_same_line_in b e d BD ⟨hbed, hb, hd⟩
  have hin := center_inside_circle f α hf
  -- a halved chord through the centre is halved at the centre, so then both chords would pass through it
  have hfA : ¬ f.onLine AC := by
    intro h
    have hafc := circle_line_intersections f a c AC α ⟨h, ha, hc, hin, haα, hcα, hac⟩
    have r := point_on_circle_onlyif f a c α ⟨hf, haα, hcα⟩
    have s := segment_symmetric f a
    have := midpoint_unique a c e f AC ha hc haec hafc hm1 (by linarith)
    exact hnot ⟨h, this ▸ heB⟩
  have hfB : ¬ f.onLine BD := by
    intro h
    have hbfd := circle_line_intersections f b d BD α ⟨h, hb, hd, hin, hbα, hdα, hbd⟩
    have r := point_on_circle_onlyif f b d α ⟨hf, hbα, hdα⟩
    have s := segment_symmetric f b
    have := midpoint_unique b d e f BD hb hd hbed hbfd hm2 (by linarith)
    exact hnot ⟨this ▸ heA, h⟩
  -- fe is square to both chords (III.3)
  have p1 := (proposition_3 hI5 hI8 hI26 f a c e AC α ⟨hf, ⟨ha, hc, hac⟩, haα, hcα, hfA, haec⟩).1 hm1
  have p2 := (proposition_3 hI5 hI8 hI26 f b d e BD α ⟨hf, ⟨hb, hd, hbd⟩, hbα, hdα, hfB, hbed⟩).1 hm2
  have hfe : f ≠ e := fun h => hfA (h ▸ heA)
  have hae := (between_symm a e c haec).2.1
  have hbe := (between_symm b e d hbed).2.1
  obtain ⟨FE, hfF, heF⟩ := line_from_points f e hfe
  have haF : ¬ a.onLine FE := fun h =>
    hfA (two_points_determine_line a e FE AC ⟨⟨h, heF, hae⟩, ha, heA⟩ ▸ hfF)
  have hbF : ¬ b.onLine FE := fun h =>
    hfB (two_points_determine_line b e FE BD ⟨⟨h, heF, hbe⟩, hb, heB⟩ ▸ hfF)
  obtain ⟨k, hkF, hfek⟩ := extend_point FE f e ⟨hfF, heF, hfe⟩
  have t1 := angle_symm a e f ⟨hae, hfe.symm⟩
  have t2 := angle_symm b e f ⟨hbe, hfe.symm⟩
  -- but only one line is square to fe at e, so the chords would be one line
  have hbA := perpendicular_unique f k e a b FE AC hfF hkF hfek haF hbF heA ha (by linarith) (by linarith)
  exact hne (two_points_determine_line b e BD AC ⟨⟨hb, heB, hbe⟩, hbA, heA⟩).symm

end Elements.Book3
