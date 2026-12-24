-- Film: III.15 The Diameter Is the Longest Chord.mp4   (scene III15 in III15.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Book I results the proof will need (a separate Lean project, so not imported): I.20, I.24
import SystemE
import Book3.PropDefs
import Book3.Prop14

namespace Elements.Book3

theorem proposition_15 : ∀ (e a d b c f g h k : Point) (AD BC FG : Line) (α : Circle),
  e.isCentre α ∧ chord a d AD α ∧ e.onLine AD ∧ chord b c BC α ∧ chord f g FG α ∧ ¬(e.onLine BC) ∧ ¬(e.onLine FG) ∧
  between b h c ∧ between f k g ∧ ∠ e:h:b = ∟ ∧ ∠ e:k:f = ∟ ∧ |(e─h)| < |(e─k)| →
  |(a─d)| > |(b─c)| ∧ |(b─c)| > |(f─g)| :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- The diameter equals two radii, and these exceed any other chord (I.20).
  -- The nearer chord stands under the greater angle at the centre (I.24).
  sorry

end Elements.Book3
