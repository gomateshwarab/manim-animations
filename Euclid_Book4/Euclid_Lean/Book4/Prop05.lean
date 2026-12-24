-- Film: IV.5 Circumscribe a Circle About a Triangle.mp4   (scene IV5Circumcircle in IV5.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-25 (GitHub Actions, workflow euclid-lean.yml, run 51647164606)
-- Note: the Book I results used are named hypotheses: `B : BookI` (`Book3/FromBookI.lean`).
-- Note: The construction and proof are those of III.25: two sides halved at right angles (I.10, I.11), equal lines (I.4).
-- Note: That the two perpendiculars meet, which Euclid does not prove, is proved there.
import SystemE
import Book3.Prop25
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem proposition_5 (B : BookI) : ∀ (a b c : Point) (AB BC CA : Line),
  formTriangle a b c AB BC CA →
  ∃ α : Circle, a.onCircle α ∧ b.onCircle α ∧ c.onCircle α := by
  rintro a b c AB BC CA T
  obtain ⟨_, α, _, h⟩ := Elements.Book3.proposition_25 B a b c AB BC CA T
  exact ⟨α, h⟩

end Elements.Book4
