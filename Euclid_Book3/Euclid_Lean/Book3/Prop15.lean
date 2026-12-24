-- Film: III.15 The Diameter Is the Longest Chord.mp4   (scene III15 in III15.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
-- Note: the Book I results used are one named hypothesis, `B : BookI`; see `FromBookI.lean`.
import SystemE
import Book3.Circles
import Mathlib.Tactic.Linarith

namespace Elements.Book3

theorem proposition_15 (B : BookI) : ∀ (e a d b c f g h k : Point) (AD BC FG : Line) (α : Circle),
  e.isCentre α ∧ chord a d AD α ∧ e.onLine AD ∧ chord b c BC α ∧ chord f g FG α ∧ ¬(e.onLine BC) ∧ ¬(e.onLine FG) ∧
  between b h c ∧ between f k g ∧ ∠ e:h:b = ∟ ∧ ∠ e:k:f = ∟ ∧ |(e─h)| < |(e─k)| →
  |(a─d)| > |(b─c)| ∧ |(b─c)| > |(f─g)| := by
  rintro e a d b c f g h k AD BC FG α ⟨he, h1, eL, h2, h3, n2, _, hh, hk, r1, r2, hlt⟩
  have hin := center_inside_circle e α he
  have s := between_if a e d (circle_line_intersections e a d AD α
    ⟨eL, h1.1.1, h1.1.2.1, hin, h1.2.1, h1.2.2, h1.1.2.2⟩)
  have ra := rad he h1.2.1 h1.2.2
  have rb := rad he h1.2.1 h2.2.1
  have rc := rad he h1.2.1 h2.2.2
  have rf := rad he h2.2.1 h3.2.1
  constructor
  · -- the diameter is two radii, which exceed the chord (I.20)
    have := tri_lt B (fun q => not_col h2.1.1 h2.1.2.1 h2.1.2.2 n2 q.rot.rot.swap : ¬ Col b e c)
    linarith [dc a e, dc b e]
  · -- I.47: the smaller distance leaves the greater half chord
    obtain ⟨s1, p1⟩ := chord_sq B he h2 hh r1
    obtain ⟨s2, p2⟩ := chord_sq B he h3 hk r2
    rw [rf] at p1
    have q : |(e─h)| * |(e─h)| < |(e─k)| * |(e─k)| := by nlinarith [d0 e h, d0 e k]
    have : |(f─k)| < |(b─h)| := sq_lt (d0 _ _) (by linarith)
    linarith

end Elements.Book3
