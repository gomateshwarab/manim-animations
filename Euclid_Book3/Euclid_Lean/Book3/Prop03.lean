-- Film: III.3 Straight Line Bisecting a Chord of a Circle is Perpendicular to it.mp4   (scene in III3.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346)
-- Note: I.5, I.8 and I.26 (Book I, a separate Lean project) are named hypotheses; see `FromBookI.lean`.
-- Note: as in Euclid, the line passes through the centre `e` and the chord does not.
import SystemE
import Book3.FromBookI
import Mathlib.Tactic.Linarith

namespace Elements.Book3

/-- III.3: a line from the centre `e` meets the chord `ab` at `f`. It halves the chord if and only if it is
    square to it. -/
theorem proposition_3 (hI5 : I5) (hI8 : I8) (hI26 : I26) : ∀ (e a b f : Point) (AB : Line) (α : Circle),
  e.isCentre α ∧ distinctPointsOnLine a b AB ∧ a.onCircle α ∧ b.onCircle α ∧ ¬(e.onLine AB) ∧ between a f b →
  (|(a─f)| = |(f─b)| ↔ ∠ a:f:e = ∟) :=
by
  rintro e a b f AB α ⟨he, ⟨ha, hb, hab⟩, haα, hbα, heAB, hafb⟩
  have hf := between_same_line_in a f b AB ⟨hafb, ha, hb⟩
  have hbfa := (between_symm a f b hafb).1
  have haf := (between_symm a f b hafb).2.1
  have hbf := (between_symm b f a hbfa).2.1
  have hea : e ≠ a := fun h => heAB (h ▸ ha)
  have heb : e ≠ b := fun h => heAB (h ▸ hb)
  have hef : e ≠ f := fun h => heAB (h ▸ hf)
  obtain ⟨EA, heEA, haEA⟩ := line_from_points e a hea
  obtain ⟨EB, heEB, hbEB⟩ := line_from_points e b heb
  obtain ⟨EF, heEF, hfEF⟩ := line_from_points e f hef
  have n1 : EA ≠ AB := fun h => heAB (h ▸ heEA)
  have n2 : EB ≠ AB := fun h => heAB (h ▸ heEB)
  have n3 : EF ≠ AB := fun h => heAB (h ▸ heEF)
  have n4 : EB ≠ EA := fun h =>
    n1 (two_points_determine_line a b EA AB ⟨⟨haEA, h ▸ hbEB, hab⟩, ha, hb⟩)
  have n5 : EF ≠ EA := fun h =>
    n1 (two_points_determine_line a f EA AB ⟨⟨haEA, h ▸ hfEF, haf⟩, ha, hf⟩)
  have n6 : EF ≠ EB := fun h =>
    n2 (two_points_determine_line b f EB AB ⟨⟨hbEB, h ▸ hfEF, hbf⟩, hb, hf⟩)
  have hrad := point_on_circle_onlyif e a b α ⟨he, haα, hbα⟩       -- eb = ea (I. Def. 15)
  have s1 := segment_symmetric a f
  have s2 := segment_symmetric b f
  have s3 := segment_symmetric e a
  have s4 := segment_symmetric e b
  have t1 := angle_symm b f e ⟨hbf, hef.symm⟩
  constructor
  · intro hm
    -- three sides equal three sides (I.8), so the two angles at f are equal and right
    have h8 := hI8 f a e f b e AB EA EF AB EB EF
      ⟨⟨⟨hf, ha, haf.symm⟩, haEA, heEA, heEF, hfEF, n1.symm, n5.symm, n3⟩,
       ⟨⟨hf, hb, hbf.symm⟩, hbEB, heEB, heEF, hfEF, n2.symm, n6.symm, n3⟩,
       by linarith, rfl, by linarith⟩
    exact perpendicular_if a b f e AB ⟨ha, hb, hafb, heAB, by linarith⟩
  · intro hr
    have hr2 := perpendicular_onlyif a b f e AB ⟨ha, hb, hafb, heAB, hr⟩
    -- the angles at a and b are equal (I.5)
    have h5 := hI5 e a b EA AB EB
      ⟨⟨⟨heEA, haEA, hea⟩, ha, hb, hbEB, heEB, n1, n2.symm, n4⟩, by linarith⟩
    have hnafb := (between_symm a f b hafb).2.2.2
    have hnbfa := (between_symm b f a hbfa).2.2.2
    have ea := equal_angles a f b e e AB EA
      ⟨ha, hf, hb, haEA, heEA, heEA, haf.symm, hab.symm, hea, hea, hnafb,
       fun k => (between_symm e a e k).2.2.1 rfl⟩
    have eb := equal_angles b f a e e AB EB
      ⟨hb, hf, ha, hbEB, heEB, heEB, hbf.symm, hab, heb, heb, hnbfa,
       fun k => (between_symm e b e k).2.2.1 rfl⟩
    have u1 := angle_symm e a b ⟨hea, hab⟩
    have u2 := angle_symm e b a ⟨heb, hab.symm⟩
    have u3 := angle_symm e a f ⟨hea, haf⟩
    have u4 := angle_symm e b f ⟨heb, hbf⟩
    -- two angles and a side equal (I.26), so af = bf
    have h26 := (hI26 e a f e b f EA AB EF EB AB EF
      ⟨⟨⟨heEA, haEA, hea⟩, ha, hf, hfEF, heEF, n1, n3.symm, n5⟩,
       ⟨⟨heEB, hbEB, heb⟩, hb, hf, hfEF, heEF, n2, n3.symm, n6⟩,
       by linarith, by linarith, Or.inr (by linarith)⟩).2.1
    linarith

end Elements.Book3
