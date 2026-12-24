-- Film: III.9 Three Equal Lines Locate the Centre.mp4   (scene III9 in III9.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
import SystemE
import Book3.PropDefs
import Book3.Prop07

namespace Elements.Book3

theorem proposition_9 : ∀ (d a b c : Point) (α : Circle),
  d.insideCircle α ∧ a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧ a ≠ b ∧ b ≠ c ∧ c ≠ a ∧
  |(d─a)| = |(d─b)| ∧ |(d─b)| = |(d─c)| →
  d.isCentre α :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Suppose the centre is another point; join it to d and produce both ways.
  -- Two of the three points lie on one side of that diameter.
  -- By III.7 their lines from d are unequal, against the hypothesis.
  sorry

end Elements.Book3
