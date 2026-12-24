-- Film: III.23 Similar Segments on One Chord Coincide.mp4   (scene III23 in III23.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Note: Two similar segments are given by the equal angles they hold (III. Def. 11).
-- Book I results the proof will need (a separate Lean project, so not imported): I.16
import SystemE
import Book3.PropDefs

namespace Elements.Book3

theorem proposition_23 : ∀ (a b c d : Point) (AB : Line) (α β : Circle),
  chord a b AB α ∧ chord a b AB β ∧ c.onCircle α ∧ d.onCircle β ∧ c.sameSide d AB ∧
  ∠ a:c:b = ∠ a:d:b →
  α = β :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- A line through a cuts both arcs, at c and d.
  -- Similar segments give equal angles; I.16 makes them unequal.
  sorry

end Elements.Book3
