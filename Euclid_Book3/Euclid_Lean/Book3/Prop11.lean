-- Film: III.11 Internal Contact Lies on the Centre Line.mp4   (scene III11 in III11.py)
-- Proof: written for this series, System E. STATEMENT ONLY: the proof is still `sorry`.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346),
--         with a "declaration uses sorry" warning: Lean accepts the statement, the proof is not done.
-- Book I results the proof will need (a separate Lean project, so not imported): I.20
import SystemE
import Book3.PropDefs

namespace Elements.Book3

theorem proposition_11 : ∀ (a f g : Point) (FG : Line) (α β : Circle),
  touchesInside β α a ∧ f.isCentre α ∧ g.isCentre β ∧ distinctPointsOnLine f g FG →
  a.onLine FG :=
by
  -- What is missing: the whole proof. The film follows these steps.
  -- Suppose a is not on FG. Produce FG to meet both circles.
  -- I.20 on the triangle a, f, g; take away |(f─g)|; equal radii give a part greater than the whole.
  sorry

end Elements.Book3
