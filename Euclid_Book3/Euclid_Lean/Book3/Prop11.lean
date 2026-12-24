-- Film: III.11 Internal Contact Lies on the Centre Line.mp4   (scene III11 in III11.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

/-- If no point of `β` is outside `α`, a common point lies on the line of centres. -/
theorem contact_inside (B : BookI) {a f g : Point} {FG : Line} {α β : Circle} (hf : f.isCentre α) (hg : g.isCentre β)
    (hfg : distinctPointsOnLine f g FG) (ha : a.onCircle α) (hb : a.onCircle β)
    (h : ∀ q : Point, q.onCircle β → ¬ q.outsideCircle α) : a.onLine FG := by
  by_contra n
  -- produce fg beyond g to meet β at q
  obtain ⟨q, q1, _, q3⟩ := intersection_circle_line_extending_points β FG g f
    ⟨center_inside_circle g β hg, hfg.2.1, hfg.1, hfg.2.2.symm⟩
  have s := between_if q g f q3
  have k := le_of_not_out hf ha (h q q1)
  have t := tri_lt B (not_col hfg.1 hfg.2.1 hfg.2.2 n)              -- I.20
  linarith [rad hg hb q1, dc q g, dc g f, dc q f]

theorem proposition_11 (B : BookI) : ∀ (a f g : Point) (FG : Line) (α β : Circle),
  touchesInside β α a ∧ f.isCentre α ∧ g.isCentre β ∧ distinctPointsOnLine f g FG →
  a.onLine FG := by
  rintro a f g FG α β ⟨⟨ha, hb, h⟩, hf, hg, hfg⟩
  refine contact_inside B hf hg hfg ha hb (fun q hq => ?_)
  by_cases e : q = a
  · exact on_not_out (e ▸ ha)
  · exact in_not_out (h q ⟨hq, e⟩)

end Elements.Book3
