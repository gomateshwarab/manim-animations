-- Film: III.8 Longest and Shortest Lines from Outside Points.mp4   (scene III8 in III8.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
-- Note: The order is stated by the angle at the centre, which covers the far side (e, f) and the near side (k, l) alike.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_8 (B : BookI) : ∀ (m d a g e f k l : Point) (AD : Line) (α : Circle),
  m.isCentre α ∧ d.outsideCircle α ∧ chord a g AD α ∧ d.onLine AD ∧ between a m g ∧ between m g d ∧
  e.onCircle α ∧ f.onCircle α ∧ k.onCircle α ∧ l.onCircle α ∧ ¬(e.onLine AD) ∧ ¬(f.onLine AD) ∧ ¬(k.onLine AD) ∧ ¬(l.onLine AD) ∧
  (∠ e:m:d > ∠ f:m:d) ∧ (∠ l:m:d > ∠ k:m:d) →
  |(d─a)| > |(d─e)| ∧ |(d─e)| > |(d─f)| ∧ |(d─g)| < |(d─k)| ∧ |(d─k)| < |(d─l)| := by
  rintro m d a g e f k l AD α ⟨hm, hd, hch, hdL, hamg, hmgd, he, hf, hk, hl, en, _, kn, _, h1, h2⟩
  have mL := between_same_line_in a m g AD ⟨hamg, hch.1.1, hch.1.2.1⟩
  have hin := center_inside_circle m α hm
  have md : m ≠ d := (between_symm m g d hmgd).2.2.1
  have s1 := between_if a m d (between_trans_out a m g d ⟨hamg, hmgd⟩)
  have s2 := between_if m g d hmgd
  have ra := rad hm hch.2.1 he
  have rg := rad hm hch.2.2 hk
  refine ⟨?_, ?_, ?_, ?_⟩
  · have := tri_lt B (not_col hdL mL md.symm en)                    -- I.20
    linarith [dc a d, dc a m, dc m d]
  · have := hinge B (on_ne_in he hin).symm md (rad hm he hf) rfl h1  -- I.24
    linarith [dc e d, dc f d]
  · have := tri_lt B (fun q => not_col mL hdL md kn q.rot.rot.swap : ¬ Col m k d)     -- I.20
    linarith [dc g d, dc k d]
  · have := hinge B (on_ne_in hl hin).symm md (rad hm hl hk) rfl h2  -- I.24
    linarith [dc l d, dc k d]

/-- III.8, last part: from `d` exactly one other line to the circle equals `db`, and it falls on the other side of
    the line through the centre. -/
theorem proposition_8_equal (B : BookI) : ∀ (m d b : Point) (AD : Line) (α : Circle),
  m.isCentre α ∧ d.outsideCircle α ∧ m.onLine AD ∧ d.onLine AD ∧ b.onCircle α ∧ ¬(b.onLine AD) →
  ∃ g : Point, g.onCircle α ∧ g.opposingSides b AD ∧ |(d─g)| = |(d─b)| ∧
    ∀ x : Point, x.onCircle α ∧ |(d─x)| = |(d─b)| → x = b ∨ x = g := by
  rintro m d b AD α ⟨hm, hd, mL, dL, hb, hn⟩
  exact mirror B hm mL dL (fun k => hd.1 (k ▸ center_inside_circle m α hm)) hb hn

end Elements.Book3
