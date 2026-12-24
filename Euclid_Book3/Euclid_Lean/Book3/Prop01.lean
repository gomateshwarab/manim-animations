-- Film: III.1 Finding the Centre of a Circle.mp4   (scene in III1.py)
-- Proof: written for this series, System E. No unfinished steps.
-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346)
-- Note: I.8 (Book I, a separate Lean project) enters as the named hypothesis `hI8`; see `FromBookI.lean`.
-- Note: System E has no axiom that every circle has a centre, so a centre `g` is given, as Euclid does in I. Def. 15.
--       The theorem says that the constructed point is that centre.
import SystemE
import Book3.FromBookI
import Book3.Lemmas
import Mathlib.Tactic.Linarith

namespace Elements.Book3

/-- III.1, corollary: a line that halves a chord at right angles holds the centre. -/
theorem proposition_1_corollary (hI8 : I8) : ∀ (g a b d c : Point) (AB CE : Line) (α : Circle),
  g.isCentre α ∧ distinctPointsOnLine a b AB ∧ a.onCircle α ∧ b.onCircle α ∧
  between a d b ∧ |(a─d)| = |(d─b)| ∧
  d.onLine CE ∧ c.onLine CE ∧ ¬(c.onLine AB) ∧ ∠ a:d:c = ∟ →
  g.onLine CE :=
by
  rintro g a b d c AB CE α ⟨hg, ⟨ha, hb, hab⟩, haα, hbα, hadb, hm, hdC, hcC, hcAB, hr⟩
  have hd := between_same_line_in a d b AB ⟨hadb, ha, hb⟩
  have had := (between_symm a d b hadb).2.1
  have hbd := (between_symm b d a (between_symm a d b hadb).1).2.1
  have hrad := point_on_circle_onlyif g a b α ⟨hg, haα, hbα⟩       -- gb = ga (I. Def. 15)
  have s1 := segment_symmetric g a
  by_cases hgAB : g.onLine AB
  · -- the centre is on the chord, so it is the midpoint d
    have hin := center_inside_circle g α hg
    have hagb := circle_line_intersections g a b AB α ⟨hgAB, ha, hb, hin, haα, hbα, hab⟩
    have := midpoint_unique a b d g AB ha hb hadb hagb hm (by linarith)
    exact this ▸ hdC
  · have hgd : g ≠ d := fun h => hgAB (h ▸ hd)
    have hga : g ≠ a := fun h => hgAB (h ▸ ha)
    have hgb : g ≠ b := fun h => hgAB (h ▸ hb)
    obtain ⟨DG, hdDG, hgDG⟩ := line_from_points d g hgd.symm
    obtain ⟨GA, hgGA, haGA⟩ := line_from_points g a hga
    obtain ⟨GB, hgGB, hbGB⟩ := line_from_points g b hgb
    have n1 : DG ≠ AB := fun h => hgAB (h ▸ hgDG)
    have n2 : GA ≠ AB := fun h => hgAB (h ▸ hgGA)
    have n3 : GB ≠ AB := fun h => hgAB (h ▸ hgGB)
    have n4 : DG ≠ GA := fun h =>
      n1 (two_points_determine_line d a DG AB ⟨⟨hdDG, h ▸ haGA, had.symm⟩, hd, ha⟩)
    have n5 : DG ≠ GB := fun h =>
      n1 (two_points_determine_line d b DG AB ⟨⟨hdDG, h ▸ hbGB, hbd.symm⟩, hd, hb⟩)
    have s2 := segment_symmetric a d
    have s3 := segment_symmetric g a
    have s4 := segment_symmetric g b
    -- three sides equal three sides, so the angles at d are equal (I.8)
    have h8 := hI8 d a g d b g AB GA DG AB GB DG
      ⟨⟨⟨hd, ha, had.symm⟩, haGA, hgGA, hgDG, hdDG, n2.symm, n4.symm, n1⟩,
       ⟨⟨hd, hb, hbd.symm⟩, hbGB, hgGB, hgDG, hdDG, n3.symm, n5.symm, n1⟩,
       by linarith, rfl, by linarith⟩
    have a1 := angle_symm b d g ⟨hbd, hgd.symm⟩
    have hperp := perpendicular_if a b d g AB ⟨ha, hb, hadb, hgAB, by linarith⟩
    exact perpendicular_unique a b d c g AB CE ha hb hadb hcAB hgAB hdC hcC hr hperp

/-- III.1: halve a chord `ab` at `d`, draw the line square to it through `d` to meet the circle at `c` and `e`,
    and halve `ce` at `f`. Then `f` is the centre. -/
theorem proposition_1 (hI8 : I8) : ∀ (g a b d c e f : Point) (AB CE : Line) (α : Circle),
  g.isCentre α ∧ distinctPointsOnLine a b AB ∧ a.onCircle α ∧ b.onCircle α ∧
  between a d b ∧ |(a─d)| = |(d─b)| ∧
  distinctPointsOnLine c e CE ∧ c.onCircle α ∧ e.onCircle α ∧ d.onLine CE ∧ ¬(c.onLine AB) ∧ ∠ a:d:c = ∟ ∧
  between c f e ∧ |(c─f)| = |(f─e)| →
  f.isCentre α :=
by
  rintro g a b d c e f AB CE α
    ⟨hg, hab, haα, hbα, hadb, hm, ⟨hc, he, hce⟩, hcα, heα, hdC, hcAB, hr, hcfe, hfm⟩
  have hgC := proposition_1_corollary hI8 g a b d c AB CE α
    ⟨hg, hab, haα, hbα, hadb, hm, hdC, hc, hcAB, hr⟩
  have hin := center_inside_circle g α hg
  have hcge := circle_line_intersections g c e CE α ⟨hgC, hc, he, hin, hcα, heα, hce⟩
  have hrad := point_on_circle_onlyif g c e α ⟨hg, hcα, heα⟩       -- ge = gc (I. Def. 15)
  have s1 := segment_symmetric g c
  have := midpoint_unique c e f g CE hc he hcfe hcge hfm (by linarith)
  exact this ▸ hg

end Elements.Book3
