-- Film: III.7 Longest and Shortest Lines from Inside Points.mp4   (scene III7 in III7.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Note: The hypothesis on the angles at the centre is the reading of "nearer" that Joyce's guide discusses.
-- Book I results the proof will need (a separate Lean project, so not imported): I.4, I.20, I.23, I.24
import SystemE
import Book3.PropDefs

namespace Elements.Book3

theorem proposition_7 : ∀ (e f a d b c : Point) (AD : Line) (α : Circle),
  e.isCentre α ∧ f.insideCircle α ∧ f ≠ e ∧
  chord a d AD α ∧ between a e f ∧ between a f d ∧
  b.onCircle α ∧ c.onCircle α ∧ ¬(b.onLine AD) ∧ ¬(c.onLine AD) ∧ (∠ b:e:f > ∠ c:e:f) →
  |(f─a)| > |(f─b)| ∧ |(f─b)| > |(f─c)| ∧ |(f─c)| > |(f─d)| :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Greatest and least by I.20 on the triangle through the centre.
  -- Nearer is greater by I.24 on the angles at the centre.
  -- Equal angles give equal lines (I.23, I.4); a third would be nearer or more remote.
  sorry

end Elements.Book3
