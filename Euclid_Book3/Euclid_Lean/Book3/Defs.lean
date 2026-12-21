-- Film: III.0a The 12 Definitions.mp4   (scene III0TheTwelveDefinitions in III0_definitions.py)
-- Proof: written for this series, System E (LeanEuclid's SystemE library, Lean 4.19.0)
-- Status: NOT YET COMPILED (this sandbox cannot reach the Mathlib cache; the euclid-lean.yml workflow builds it)
--
-- Book III's twelve definitions in System E. Joyce has eleven; Def. 12 (concentric circles) is Byrne's.
-- System E has no arcs, segments of circles or sectors as objects, so Defs. 6, 7, 9 and 10 are kept to
-- what System E can say (points on a circle, angles at a point) and the film's numbers.
--
-- What is proved from System E's own axioms:
--   Def. 1   a diameter is twice the radius (between_if, point_on_circle_onlyif), so equal diameters
--            give equal radii.
--   Def. 2   a line that touches a circle has no point inside it (intersection_circle_line_2):
--            the lesson of the film's first wrong turn.
--   Def. 3   circles that touch have no point of one inside the other in the crossing pattern of
--            intersection_circle_circle_2.
--   Def. 12  concentric circles through equally distant points are the same circle (equal_circles).
-- The remaining theorems check the film's small numbers (chords, angles, sector) by arithmetic.
-- In System E, `L.intersectsCircle α` means the line CUTS the circle; Euclid's "touch" is its negation
-- together with a common point. The film's moving check (angles in one segment are equal) is III.21,
-- not part of this file.
import SystemE
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Elements.Book3

/-! ## Def. 1: equal circles -/

/-- A diameter: `a` and `b` on the circle, with the centre `c` between them. -/
def isDiameter (a b c : Point) (α : Circle) : Prop :=
  c.isCentre α ∧ a.onCircle α ∧ b.onCircle α ∧ between a c b

/-- A diameter is twice the radius. -/
theorem diameter_twice_radius (a b c : Point) (α : Circle) (h : isDiameter a b c α) :
    |(a─b)| = 2 * |(c─a)| :=
by
  obtain ⟨hc, ha, hb, hbt⟩ := h
  have h1 := between_if a c b hbt                          -- ac + cb = ab
  have h2 := point_on_circle_onlyif c a b α ⟨hc, ha, hb⟩   -- cb = ca
  have h3 := segment_symmetric a c                         -- ac = ca
  linarith

/-- Def. III.1: circles with equal diameters have equal radii (Joyce: "or whose radii are equal"). -/
theorem definition_1 (a b c a' b' c' : Point) (α β : Circle)
    (hα : isDiameter a b c α) (hβ : isDiameter a' b' c' β) (h : |(a─b)| = |(a'─b')|) :
    |(c─a)| = |(c'─a')| :=
by
  have := diameter_twice_radius a b c α hα
  have := diameter_twice_radius a' b' c' β hβ
  linarith

/-! ## Def. 2: a line touching a circle -/

/-- Def. III.2: the line meets the circle and, produced, does not cut it. -/
def touchesCircle (L : Line) (α : Circle) : Prop :=
  (∃ p : Point, p.onLine L ∧ p.onCircle α) ∧ ¬ L.intersectsCircle α

/-- A touching line has no point inside the circle (the film's tilted line has: it cuts). -/
theorem definition_2 (L : Line) (α : Circle) (h : touchesCircle L α) :
    ∀ a : Point, a.onLine L → ¬ a.insideCircle α :=
by
  intro a hon hin
  exact h.2 (intersection_circle_line_2 a α L ⟨hin, hon⟩)

/-! ## Def. 3: circles touching one another -/

/-- Def. III.3: the circles meet but do not cut one another. -/
def touchCircles (α β : Circle) : Prop :=
  (∃ p : Point, p.onCircle α ∧ p.onCircle β) ∧ ¬ α.intersectsCircle β

/-- Touching circles never cross: no point on one lies inside the other while a point inside the
    first lies on the second. -/
theorem definition_3 (α β : Circle) (h : touchCircles α β) :
    ¬ ∃ a b : Point, a.onCircle α ∧ b.insideCircle α ∧ a.insideCircle β ∧ b.onCircle β :=
by
  rintro ⟨a, b, h1, h2, h3, h4⟩
  exact h.2 (intersection_circle_circle_2 a b α β h1 h2 h3 h4)

/-! ## Defs. 4-5: distance of a line from the centre -/

/-- `f` is the foot of the perpendicular from the centre `c` to the line `L` (at a point `a` of `L`). -/
def perpFoot (c f a : Point) (L : Line) : Prop :=
  f.onLine L ∧ a.onLine L ∧ f ≠ a ∧ ¬ c.onLine L ∧ (∠ c:f:a = ∟)

/-- Def. III.4: lines equally distant from the centre: the perpendiculars from it are equal. -/
def equallyDistant (c f a g b : Point) (L M : Line) : Prop :=
  perpFoot c f a L ∧ perpFoot c g b M ∧ |(c─f)| = |(c─g)|

/-- Def. III.5: `M` is farther from the centre than `L`: the greater perpendicular falls on `M`. -/
def fartherFrom (c f a g b : Point) (L M : Line) : Prop :=
  perpFoot c f a L ∧ perpFoot c g b M ∧ |(c─f)| < |(c─g)|

/-- The film's chords in a circle of radius 5 (I.47 in numbers): half-chord² + distance² = radius².
    Distance 3 gives chords 8 and 8; distance 4 gives chord 6, the farther and shorter one. -/
theorem definitions_4_5_film :
    (8 / 2 : ℝ) ^ 2 + 3 ^ 2 = 5 ^ 2 ∧ (6 / 2 : ℝ) ^ 2 + 4 ^ 2 = 5 ^ 2 ∧ (3 : ℝ) < 4 ∧ (6 : ℝ) < 8 :=
by
  norm_num

/-- Wrong turn 2: the slanted line from the centre to (2, -3) is longer than the perpendicular 3. -/
theorem definition_4_slant : (3 : ℝ) ^ 2 < 2 ^ 2 + 3 ^ 2 :=
by
  norm_num

/-! ## Defs. 6-9 and 11: segments and the angles in them -/

/-- Def. III.8: the angle in a segment with base `ab`: `p` on the circle, joined to both ends. -/
def angleInSegment (p a b : Point) (α : Circle) : Prop :=
  p.onCircle α ∧ a.onCircle α ∧ b.onCircle α ∧ p ≠ a ∧ p ≠ b ∧ a ≠ b

/-- Def. III.11: similar segments contain equal angles. -/
def similarSegments (p a b : Point) (α : Circle) (q d e : Point) (β : Circle) : Prop :=
  angleInSegment p a b α ∧ angleInSegment q d e β ∧ (∠ a:p:b = ∠ d:q:e)

/-- Similarity of segments is symmetric. -/
theorem definition_11_symm (p a b : Point) (α : Circle) (q d e : Point) (β : Circle)
    (h : similarSegments p a b α q d e β) : similarSegments q d e β p a b α :=
  ⟨h.2.1, h.1, h.2.2.symm⟩

/-- The film's angles, as cosines from the drawn points. Base (-4, 3)-(4, 3) in a circle of radius 5:
    the angle in the segment at (0, -5) has cosine 48/80 = 3/5 (53.13°); the angle at the centre has
    cosine -7/25 = 2·(3/5)² - 1, so it is twice the first (III.20, 106.26°). In the circle of radius 4
    with base 8 (a diameter) the angle at (0, -4) has cosine 0 (90°): equal bases, unequal angles. -/
theorem definitions_8_9_11_film :
    ((-4) * 4 + 8 * 8 : ℝ) / 80 = 3 / 5 ∧
    ((-4) * 4 + 3 * 3 : ℝ) / 25 = 2 * (3 / 5) ^ 2 - 1 ∧
    ((-4) * 4 + 4 * 4 : ℝ) = 0 ∧
    ((-2) * 2 + 4 * 4 : ℝ) / 20 = 3 / 5 :=
by
  norm_num

/-- The film's moving check at its five stops: every angle on the lower arc has cosine 3/5.
    For p on the circle x² + y² = 25, (a - p)·(b - p) / (|a - p| |b - p|) at a = (-4, 3), b = (4, 3). -/
theorem definition_8_moving :
    ((-4 + 5) * (4 + 5) + 3 * 3 : ℝ) = 18 ∧                      -- p = (-5, 0): 18 / (√10 · √90) = 18/30
    ((-4 + 3) * (4 + 3) + 7 * 7 : ℝ) = 42 ∧                       -- p = (-3, -4): 42 / (√50 · √98) = 42/70
    ((-4) * 4 + 8 * 8 : ℝ) = 48 ∧                                 -- p = (0, -5): 48 / 80
    ((18 : ℝ) / 30 = 3 / 5) ∧ ((42 : ℝ) / 70 = 3 / 5) ∧ ((48 : ℝ) / 80 = 3 / 5) :=
by
  norm_num

/-! ## Def. 10: the sector -/

/-- The film's sector: radii square to each other cut off a quarter of the circle. -/
theorem definition_10_film : (90 : ℝ) / 360 = 1 / 4 :=
by
  norm_num

/-! ## Def. 12 (Byrne): concentric circles -/

/-- Def. III.12: circles with the same centre. -/
def concentric (α β : Circle) : Prop :=
  ∃ c : Point, c.isCentre α ∧ c.isCentre β

theorem definition_12_symm (α β : Circle) (h : concentric α β) : concentric β α :=
by
  obtain ⟨c, h1, h2⟩ := h
  exact ⟨c, h2, h1⟩

/-- Concentric circles through points equally far from the centre are one circle: Byrne's rings are
    different circles because their radii differ. -/
theorem definition_12 (α β : Circle) (c b d : Point) (hα : c.isCentre α) (hβ : c.isCentre β)
    (hb : b.onCircle α) (hd : d.onCircle β) (h : |(c─b)| = |(c─d)|) : α = β :=
  equal_circles c b d α β ⟨hα, hβ, hb, hd, h⟩

end Elements.Book3
