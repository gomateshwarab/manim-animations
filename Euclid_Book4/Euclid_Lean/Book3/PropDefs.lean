import SystemE

/-!
Shared definitions for the statements of III.6 to III.37 (the twelve definitions themselves are in `Defs.lean`), on the System E library of LeanEuclid (MIT).
System E has no sort for arcs, so the arc propositions III.26 to III.30 are stated through the angles and chords
that measure the arcs; each file says how.
-/

namespace Elements.Book3

/-- The circle has a centre (I. Def. 15). System E has no axiom that says so. -/
def hasCentre (α : Circle) : Prop := ∃ o : Point, o.isCentre α

/-- III. Def. 1: circles with centres `a`, `b` are equal when their radii are equal. -/
abbrev equalCircles (a b : Point) (α β : Circle) : Prop :=
  a.isCentre α ∧ b.isCentre β ∧ ∀ p q : Point, p.onCircle α ∧ q.onCircle β → |(a─p)| = |(b─q)|

/-- III. Def. 2: the line `L` touches `α` at `p`: it meets it there and every other point of `L` is outside. -/
abbrev touchesAt (L : Line) (α : Circle) (p : Point) : Prop :=
  p.onLine L ∧ p.onCircle α ∧ ∀ q : Point, q.onLine L ∧ q ≠ p → q.outsideCircle α

/-- III. Def. 3, from inside: `β` meets `α` at `p` and is otherwise within it. -/
abbrev touchesInside (β α : Circle) (p : Point) : Prop :=
  p.onCircle α ∧ p.onCircle β ∧ ∀ q : Point, q.onCircle β ∧ q ≠ p → q.insideCircle α

/-- III. Def. 3, from outside: `β` meets `α` at `p` and is otherwise outside it. -/
abbrev touchesOutside (β α : Circle) (p : Point) : Prop :=
  p.onCircle α ∧ p.onCircle β ∧ ∀ q : Point, q.onCircle β ∧ q ≠ p → q.outsideCircle α

/-- A chord: two different points of `α` on the line `L`. -/
abbrev chord (a b : Point) (L : Line) (α : Circle) : Prop :=
  distinctPointsOnLine a b L ∧ a.onCircle α ∧ b.onCircle α

end Elements.Book3
