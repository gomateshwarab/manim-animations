-- Film: III.8 Longest and Shortest Lines from Outside Points.mp4   (scene III8 in III8.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Note: The order is stated by the angle at the centre, which covers the far side (e, f) and the near side (k, l) alike.
-- Book I results the proof will need (a separate Lean project, so not imported): I.4, I.20, I.21, I.23, I.24
import SystemE
import Book3.PropDefs

namespace Elements.Book3

theorem proposition_8 : ∀ (m d a g e f k l : Point) (AD : Line) (α : Circle),
  m.isCentre α ∧ d.outsideCircle α ∧ chord a g AD α ∧ d.onLine AD ∧ between a m g ∧ between m g d ∧
  e.onCircle α ∧ f.onCircle α ∧ k.onCircle α ∧ l.onCircle α ∧ ¬(e.onLine AD) ∧ ¬(f.onLine AD) ∧ ¬(k.onLine AD) ∧ ¬(l.onLine AD) ∧
  (∠ e:m:d > ∠ f:m:d) ∧ (∠ l:m:d > ∠ k:m:d) →
  |(d─a)| > |(d─e)| ∧ |(d─e)| > |(d─f)| ∧ |(d─g)| < |(d─k)| ∧ |(d─k)| < |(d─l)| :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Far side: I.20, then I.24, as in III.7.
  -- Near side: I.20, then I.21 on the nested triangles.
  sorry

end Elements.Book3
