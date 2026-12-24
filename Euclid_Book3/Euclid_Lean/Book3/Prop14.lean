-- Film: III.14 Equal Chords Are Equidistant from the Centre.mp4   (scene III14 in III14.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Book I results the proof will need (a separate Lean project, so not imported): I.47
import SystemE
import Book3.PropDefs
import Book3.Prop03

namespace Elements.Book3

theorem proposition_14 : ∀ (e a b c d f g : Point) (AB CD : Line) (α : Circle),
  e.isCentre α ∧ chord a b AB α ∧ chord c d CD α ∧
  between a f b ∧ between c g d ∧ ∠ e:f:a = ∟ ∧ ∠ e:g:c = ∟ →
  (|(a─b)| = |(c─d)| ↔ |(e─f)| = |(e─g)|) :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- The perpendiculars halve the chords (III.3).
  -- I.47 on the two right-angled triangles, then take equals from equals.
  sorry

end Elements.Book3
