-- Film: IV.8 Inscribe a Circle in a Square.mp4   (scene IV8CircleInSquare in IV8.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 24 Dec 2026 (GitHub Actions, workflow euclid-lean.yml, run 51655439785)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `Book3/FromBookI.lean`.
-- Note: The film finds the centre from parallels through the middles of two sides. Here it is the middle of a diagonal,
-- Note:       and the sides are equally far from it because they are equal chords (III.14).
import SystemE
import Book4.Shapes
import Mathlib.Tactic.Linarith

namespace Elements.Book4
open Elements.Book3

theorem proposition_8 (B : BookI) : ∀ (a b c d : Point) (AB BC CD DA : Line), isSquare a b c d ∧
    distinctPointsOnLine a b AB ∧ distinctPointsOnLine b c BC ∧ distinctPointsOnLine c d CD ∧
    distinctPointsOnLine d a DA →
    ∃ α : Circle, touches AB α ∧ touches BC α ∧ touches CD α ∧ touches DA α := by
  rintro a b c d AB BC CD DA ⟨h, hab, hbc, hcd, hda⟩
  obtain ⟨e, β, he, ha, hb, hc, hd, off⟩ := square_centre B h
  obtain ⟨γ, t⟩ := touch_equal B he ⟨hab, ha, hb⟩ (off AB hab.1 hab.2.1)
  obtain ⟨_, s1, s2, s3, _⟩ := h
  exact ⟨γ, t a b AB ⟨hab, ha, hb⟩ rfl, t b c BC ⟨hbc, hb, hc⟩ (by linarith), t c d CD ⟨hcd, hc, hd⟩ (by linarith),
    t d a DA ⟨hda, hd, ha⟩ (by linarith)⟩

end Elements.Book4
