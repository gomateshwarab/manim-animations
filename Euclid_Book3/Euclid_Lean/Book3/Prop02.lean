-- Film: III.2 Line Joining Two Points on Circumference Lies Within the Circle.mp4   (scene in III2.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346)
-- Note: System E takes this fact as an axiom (`circle_points_between`), so `proposition_2` is one step.
--       `proposition_2_euclid` is Euclid's own argument, for a centre off the line, with I.5, I.16 and I.19
--       (Book I, a separate Lean project) as named hypotheses; see `FromBookI.lean`.
import SystemE
import Book3.FromBookI
import Mathlib.Tactic.Linarith

namespace Elements.Book3

/-- III.2: every point between two points of a circle is inside it. -/
theorem proposition_2 : ∀ (a b e : Point) (α : Circle),
  a.onCircle α ∧ b.onCircle α ∧ between a e b → e.insideCircle α :=
by
  rintro a b e α ⟨ha, hb, h⟩
  exact circle_points_between a b e α ⟨fun o => o.2 ha, fun o => o.2 hb, h⟩

/-- III.2 as Euclid proves it. -/
theorem proposition_2_euclid (hI5 : I5) (hI16 : I16) (hI19 : I19) :
  ∀ (d a b e : Point) (AB : Line) (α : Circle),
  d.isCentre α ∧ distinctPointsOnLine a b AB ∧ a.onCircle α ∧ b.onCircle α ∧ ¬(d.onLine AB) ∧
  between a e b → e.insideCircle α :=
by
  rintro d a b e AB α ⟨hd, ⟨ha, hb, hab⟩, haα, hbα, hdAB, haeb⟩
  have he := between_same_line_in a e b AB ⟨haeb, ha, hb⟩
  have hbea := (between_symm a e b haeb).1
  have hae := (between_symm a e b haeb).2.1
  have hbe := (between_symm b e a hbea).2.1
  have hda : d ≠ a := fun h => hdAB (h ▸ ha)
  have hdb : d ≠ b := fun h => hdAB (h ▸ hb)
  have hde : d ≠ e := fun h => hdAB (h ▸ he)
  obtain ⟨DA, hdDA, haDA⟩ := line_from_points d a hda
  obtain ⟨DB, hdDB, hbDB⟩ := line_from_points d b hdb
  obtain ⟨DE, hdDE, heDE⟩ := line_from_points d e hde
  have n1 : DA ≠ AB := fun h => hdAB (h ▸ hdDA)
  have n2 : DB ≠ AB := fun h => hdAB (h ▸ hdDB)
  have n3 : DE ≠ AB := fun h => hdAB (h ▸ hdDE)
  have n4 : DB ≠ DA := fun h =>
    n1 (two_points_determine_line a b DA AB ⟨⟨haDA, h ▸ hbDB, hab⟩, ha, hb⟩)
  have n5 : DE ≠ DA := fun h =>
    n1 (two_points_determine_line a e DA AB ⟨⟨haDA, h ▸ heDE, hae⟩, ha, he⟩)
  have n6 : DB ≠ DE := fun h =>
    n3 (two_points_determine_line e b DE AB ⟨⟨heDE, h ▸ hbDB, hbe.symm⟩, he, hb⟩)
  have hrad := point_on_circle_onlyif d a b α ⟨hd, haα, hbα⟩       -- db = da (I. Def. 15)
  -- the angles at a and b are equal (I.5)
  have h5 := hI5 d a b DA AB DB
    ⟨⟨⟨hdDA, haDA, hda⟩, ha, hb, hbDB, hdDB, n1, n2.symm, n4⟩, by linarith⟩
  -- the angle at e is greater than the angle at a (I.16)
  have h16 := (hI16 d a e b DA AB DE
    ⟨⟨⟨hdDA, haDA, hda⟩, ha, he, heDE, hdDE, n1, n3.symm, n5⟩, haeb⟩).1
  have hbea' := (between_symm a e b haeb).2.2.2
  have hnb : ¬ between e b a := (between_symm b e a hbea).2.2.2 |> fun h k => h k
  have ea := equal_angles a e b d d AB DA
    ⟨ha, he, hb, haDA, hdDA, hdDA, hae.symm, hab.symm, hda, hda, fun k => hbea' k,
     fun k => (between_symm d a d k).2.2.1 rfl⟩                    -- the angle at a, seen from e or from b
  have eb := equal_angles b e a d d AB DB
    ⟨hb, he, ha, hbDB, hdDB, hdDB, hbe.symm, hab, hdb, hdb, hnb,
     fun k => (between_symm d b d k).2.2.1 rfl⟩                    -- the same at b
  have s1 := angle_symm d a b ⟨hda, hab⟩
  have s2 := angle_symm d b a ⟨hdb, hab.symm⟩
  -- so in triangle deb the greater angle is at e, and db is greater than de (I.19)
  have h19 := hI19 d e b DE AB DB
    ⟨⟨⟨hdDE, heDE, hde⟩, he, hb, hbDB, hdDB, n3, n2.symm, n6⟩, by linarith⟩
  exact point_in_circle_if d b e α ⟨hd, hbα, h19⟩

end Elements.Book3
