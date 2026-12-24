-- Film: III.7 Longest and Shortest Lines from Inside Points.mp4   (scene III7 in III7.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: The hypothesis on the angles at the centre is the reading of "nearer" that Joyce's guide discusses.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_7 (B : BookI) : ∀ (e f a d b c : Point) (AD : Line) (α : Circle),
  e.isCentre α ∧ f.insideCircle α ∧ f ≠ e ∧
  chord a d AD α ∧ between a e f ∧ between a f d ∧
  b.onCircle α ∧ c.onCircle α ∧ ¬(b.onLine AD) ∧ ¬(c.onLine AD) ∧ (∠ b:e:f > ∠ c:e:f) →
  |(f─a)| > |(f─b)| ∧ |(f─b)| > |(f─c)| ∧ |(f─c)| > |(f─d)| := by
  rintro e f a d b c AD α ⟨he, hf, hfe, hch, haef, hafd, hb, hc, hbn, hcn, hang⟩
  have fL := between_same_line_in a f d AD ⟨hafd, hch.1.1, hch.1.2.1⟩
  have eL := between_same_line_in a e f AD ⟨haef, hch.1.1, fL⟩
  have hin := center_inside_circle e α he
  have s1 := between_if a e f haef
  have s2 := between_if a f d hafd
  have s3 := between_if a e d (circle_line_intersections e a d AD α
    ⟨eL, hch.1.1, hch.1.2.1, hin, hch.2.1, hch.2.2, hch.1.2.2⟩)
  have r1 := rad he hch.2.1 hb
  have r2 := rad he hch.2.1 hc
  have r3 := rad he hch.2.1 hch.2.2
  have eb := (on_ne_in hb hin).symm
  have ec := (on_ne_in hc hin).symm
  refine ⟨?_, ?_, ?_⟩
  · -- greatest: fe and eb together exceed fb (I.20)
    have := tri_lt B (not_col fL eL hfe hbn)
    linarith [dc a f, dc a e, dc e f]
  · -- nearer is greater: the greater angle at the centre (I.24)
    have := hinge B eb hfe.symm (r1.symm.trans r2) rfl hang
    linarith [dc b f, dc c f]
  · -- least: ef and fc together exceed ec (I.20)
    have := tri_lt B (not_col eL fL hfe.symm hcn)
    linarith [dc a e]

/-- III.7, last part: from `f` exactly one other line to the circle equals `fb`, and it falls on the other side of
    the diameter. -/
theorem proposition_7_equal (B : BookI) : ∀ (e f b : Point) (AD : Line) (α : Circle),
  e.isCentre α ∧ f.insideCircle α ∧ f ≠ e ∧ e.onLine AD ∧ f.onLine AD ∧ b.onCircle α ∧ ¬(b.onLine AD) →
  ∃ g : Point, g.onCircle α ∧ g.opposingSides b AD ∧ |(f─g)| = |(f─b)| ∧
    ∀ x : Point, x.onCircle α ∧ |(f─x)| = |(f─b)| → x = b ∨ x = g := by
  rintro e f b AD α ⟨he, _, hfe, eL, fL, hb, hn⟩
  exact mirror B he eL fL hfe.symm hb hn

end Elements.Book3
