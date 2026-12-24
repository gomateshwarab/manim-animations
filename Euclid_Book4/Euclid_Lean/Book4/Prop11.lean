-- Film: IV.11 Inscribe a Regular Pentagon in a Circle.mp4   (scene IV11InscribePentagon in IV11.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 24 Dec 2026 (GitHub Actions, workflow euclid-lean.yml, run 51655439785)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `Book3/FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so `hasCentre` is a hypothesis (I. Def. 15).
-- Note: The film draws the triangle of IV.10 in the circle and halves its base angles. Here the base angle itself, a fifth
-- Note:       of four right angles, is set out five times round the centre.
import SystemE
import Book4.Prop10
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem proposition_11 (B : BookI) : ∀ α : Circle, hasCentre α →
    ∃ v : Fin 5 → Point, isRegular 5 v ∧ ∀ i, (v i).onCircle α := by
  rintro α ⟨o, ho⟩
  obtain ⟨u, q, r, n, h⟩ := fifth B
  obtain ⟨v, vr, on, _⟩ := ngon B (n := 5) (by decide) ho n h (by decide)
  exact ⟨v, vr, on⟩

end Elements.Book4
