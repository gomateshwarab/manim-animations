-- Film: III.12 External Contact Lies on the Centre Line.mp4   (scene III12 in III12.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

/-- If no point of `β` is inside `α`, a common point lies on the line of centres. -/
theorem contact_outside (B : BookI) {a f g : Point} {FG : Line} {α β : Circle} (hf : f.isCentre α) (hg : g.isCentre β)
    (hfg : distinctPointsOnLine f g FG) (ha : a.onCircle α) (hb : a.onCircle β)
    (h : ∀ q : Point, q.onCircle β → ¬ q.insideCircle α) : a.onLine FG := by
  by_contra n
  have gin := center_inside_circle g β hg
  by_cases h1 : f.onCircle β
  · exact h f h1 (center_inside_circle f α hf)
  by_cases h2 : f.insideCircle β
  · obtain ⟨q, q1, _, q3⟩ := intersection_circle_line_extending_points β FG f g ⟨h2, hfg⟩
    have s := between_if q f g q3
    have k := le_of_not_in hf ha (h q q1)
    have t := tri_lt B (not_col hfg.2.1 hfg.1 hfg.2.2.symm n)       -- I.20
    linarith [rad hg hb q1, dc q g, dc g f, dc q f]
  · obtain ⟨q, q1, _, q3⟩ := intersection_circle_line_between_points β FG g f ⟨gin, hfg.2.1, ⟨h2, h1⟩, hfg.1⟩
    have s := between_if g q f q3
    have k := le_of_not_in hf ha (h q q1)
    have t := tri_lt B (fun c => not_col hfg.2.1 hfg.1 hfg.2.2.symm n c.rot.rot.swap : ¬ Col g a f)   -- I.20
    linarith [rad hg hb q1, dc q f, dc a f]

theorem proposition_12 (B : BookI) : ∀ (a f g : Point) (FG : Line) (α β : Circle),
  touchesOutside β α a ∧ f.isCentre α ∧ g.isCentre β ∧ distinctPointsOnLine f g FG →
  a.onLine FG := by
  rintro a f g FG α β ⟨⟨ha, hb, h⟩, hf, hg, hfg⟩
  refine contact_outside B hf hg hfg ha hb (fun q hq => ?_)
  by_cases e : q = a
  · exact fun k => inside_not_on_circle q α k (e ▸ ha)
  · exact (h q ⟨hq, e⟩).1

end Elements.Book3
