-- Film: III.14 Equal Chords Are Equidistant from the Centre.mp4   (scene III14 in III14.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_14 (B : BookI) : ∀ (e a b c d f g : Point) (AB CD : Line) (α : Circle),
  e.isCentre α ∧ chord a b AB α ∧ chord c d CD α ∧
  between a f b ∧ between c g d ∧ ∠ e:f:a = ∟ ∧ ∠ e:g:c = ∟ →
  (|(a─b)| = |(c─d)| ↔ |(e─f)| = |(e─g)|) := by
  rintro e a b c d f g AB CD α ⟨he, h1, h2, hf, hg, r1, r2⟩
  obtain ⟨s1, p1⟩ := chord_sq B he h1 hf r1                        -- III.3 and I.47
  obtain ⟨s2, p2⟩ := chord_sq B he h2 hg r2
  have r := rad he h1.2.1 h2.2.1
  rw [r] at p1
  constructor
  · intro h
    have k : |(a─f)| = |(c─g)| := by linarith
    rw [k] at p1
    exact sq_inj (d0 _ _) (d0 _ _) (by linarith)
  · intro h
    rw [h] at p1
    have : |(a─f)| = |(c─g)| := sq_inj (d0 _ _) (d0 _ _) (by linarith)
    linarith

end Elements.Book3
