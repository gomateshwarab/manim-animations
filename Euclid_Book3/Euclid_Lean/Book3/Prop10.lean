-- Film: III.10 Two Circles Cross at Most Twice.mp4   (scene III10 in III10.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
import SystemE
import Book3.PropDefs
import Book3.Prop05
import Book3.Prop09

namespace Elements.Book3

theorem proposition_10 : ∀ (a b c : Point) (α β : Circle),
  a ≠ b ∧ b ≠ c ∧ c ≠ a ∧
  a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧ a.onCircle β ∧ b.onCircle β ∧ c.onCircle β →
  α = β :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Take the centre of α. Its lines to the three points are equal.
  -- By III.9 it is the centre of β as well, so the circles coincide.
  sorry

end Elements.Book3
