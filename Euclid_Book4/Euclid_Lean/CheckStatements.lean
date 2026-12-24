/-! Stand-ins for the System E library, so that the Book IV statements can be type-checked without Mathlib.
This checks that every statement is well formed. It proves nothing. -/
abbrev ℝ := Int
axiom Point : Type
axiom Line : Type
axiom Circle : Type
axiom Point.onLine : Point → Line → Prop
abbrev distinctPointsOnLine : Point → Point → Line → Prop := fun P Q L => P.onLine L ∧ Q.onLine L ∧ P ≠ Q
axiom Point.sameSide : Point → Point → Line → Prop
axiom between : Point → Point → Point → Prop
axiom Point.onCircle : Point → Circle → Prop
axiom Point.isCentre : Point → Circle → Prop
abbrev formTriangle (a b c : Point) (AB BC CA : Line) : Prop :=
  distinctPointsOnLine a b AB ∧ b.onLine BC ∧ c.onLine BC ∧ c.onLine CA ∧ a.onLine CA ∧ AB ≠ BC ∧ BC ≠ CA ∧ CA ≠ AB
inductive Segment | endpoints (a b : Point)
axiom Segment.length : Segment → ℝ
syntax "(" term "─" term ")": term
macro_rules | `(($t:term ─ $s:term)) => `(Segment.endpoints $t $s)
macro:max (priority := high) atomic("|" noWs) a:term noWs "|"  : term => `(Segment.length $a)
inductive Angle | ofPoints (A B C : Point)
axiom Angle.Right : ℝ
axiom Angle.degree : Angle → ℝ
notation "∟" => Angle.Right
notation:71 "∠" a ":" b ":" c:72 => Angle.degree (Angle.ofPoints a b c)

/-! Definitions used by the Book IV statements (Euclid IV, Defs. 3 to 7), written in System E. -/

namespace Elements.Book4

/-- `L` touches `α` at `p`: they meet at `p` and at no other point (III, Def. 2). -/
def touchesAt (L : Line) (p : Point) (α : Circle) : Prop :=
  p.onLine L ∧ p.onCircle α ∧ ∀ q : Point, q.onLine L → q.onCircle α → q = p

/-- `L` touches `α` (IV, Defs. 4 and 5 ask this of every side). -/
def touches (L : Line) (α : Circle) : Prop := ∃ p : Point, touchesAt L p α

/-- Four equal sides and four right angles (I, Def. 22). -/
def isSquare (a b c d : Point) : Prop :=
  a ≠ b ∧ |(a─b)| = |(b─c)| ∧ |(b─c)| = |(c─d)| ∧ |(c─d)| = |(d─a)| ∧
  ∠ d:a:b = ∟ ∧ ∠ a:b:c = ∟ ∧ ∠ b:c:d = ∟ ∧ ∠ c:d:a = ∟

/-- The corners `v 0, v 1, ...` of an equilateral and equiangular figure of `n` sides. The last clause
(all other corners lie on one side of every side) rules out stars such as the pentagram, which Euclid
leaves to the picture. -/
def isRegular (n : Nat) [NeZero n] (v : Fin n → Point) : Prop :=
  (∀ i, v i ≠ v (i + 1)) ∧
  (∀ i j, |((v i)─(v (i + 1)))| = |((v j)─(v (j + 1)))|) ∧
  (∀ i j, ∠ (v i):(v (i + 1)):(v (i + 1 + 1)) = ∠ (v j):(v (j + 1)):(v (j + 1 + 1))) ∧
  (∀ (i j k : Fin n) (L : Line), distinctPointsOnLine (v i) (v (i + 1)) L →
    j ≠ i → j ≠ i + 1 → k ≠ i → k ≠ i + 1 → (v j).sameSide (v k) L)

end Elements.Book4

namespace Elements.Book4

theorem proposition_1 : ∀ (a b o d e : Point) (α : Circle),
  o.isCentre α ∧ a.onCircle α ∧ b.onCircle α ∧ between a o b ∧ d ≠ e ∧ |(d─e)| ≤ |(a─b)| →
  ∃ c c' : Point, c.onCircle α ∧ c'.onCircle α ∧ |(c─c')| = |(d─e)| :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_2 : ∀ (d e f : Point) (DE EF FD : Line) (α : Circle), formTriangle d e f DE EF FD →
  ∃ (a b c : Point) (AB BC CA : Line), formTriangle a b c AB BC CA ∧
    a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧
    ∠ b:a:c = ∠ e:d:f ∧ ∠ a:b:c = ∠ d:e:f ∧ ∠ a:c:b = ∠ d:f:e :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_3 : ∀ (d e f o : Point) (DE EF FD : Line) (α : Circle), formTriangle d e f DE EF FD ∧ o.isCentre α →
  ∃ (l m n : Point) (LM MN NL : Line), formTriangle l m n LM MN NL ∧
    touches LM α ∧ touches MN α ∧ touches NL α ∧
    o.sameSide l MN ∧ o.sameSide m NL ∧ o.sameSide n LM ∧
    ∠ m:l:n = ∠ e:d:f ∧ ∠ l:m:n = ∠ d:e:f ∧ ∠ l:n:m = ∠ d:f:e :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_4 : ∀ (a b c : Point) (AB BC CA : Line), formTriangle a b c AB BC CA →
  ∃ (o : Point) (α : Circle), o.isCentre α ∧ touches AB α ∧ touches BC α ∧ touches CA α ∧
    o.sameSide a BC ∧ o.sameSide b CA ∧ o.sameSide c AB :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_5 : ∀ (a b c : Point) (AB BC CA : Line), formTriangle a b c AB BC CA →
  ∃ α : Circle, a.onCircle α ∧ b.onCircle α ∧ c.onCircle α :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_6 : ∀ α : Circle, ∃ a b c d : Point,
  a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧ d.onCircle α ∧ isSquare a b c d :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_7 : ∀ α : Circle, ∃ (a b c d : Point) (AB BC CD DA : Line), isSquare a b c d ∧
  distinctPointsOnLine a b AB ∧ distinctPointsOnLine b c BC ∧ distinctPointsOnLine c d CD ∧
  distinctPointsOnLine d a DA ∧ touches AB α ∧ touches BC α ∧ touches CD α ∧ touches DA α :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_8 : ∀ (a b c d : Point) (AB BC CD DA : Line), isSquare a b c d ∧
  distinctPointsOnLine a b AB ∧ distinctPointsOnLine b c BC ∧ distinctPointsOnLine c d CD ∧
  distinctPointsOnLine d a DA →
  ∃ α : Circle, touches AB α ∧ touches BC α ∧ touches CD α ∧ touches DA α :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_9 : ∀ a b c d : Point, isSquare a b c d →
  ∃ α : Circle, a.onCircle α ∧ b.onCircle α ∧ c.onCircle α ∧ d.onCircle α :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_10 : ∃ (a b d : Point) (AB BD DA : Line), formTriangle a b d AB BD DA ∧ |(a─b)| = |(a─d)| ∧
  ∠ a:b:d = ∠ b:a:d + ∠ b:a:d ∧ ∠ a:d:b = ∠ b:a:d + ∠ b:a:d :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_11 : ∀ α : Circle, ∃ v : Fin 5 → Point, isRegular 5 v ∧ ∀ i, (v i).onCircle α :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_12 : ∀ α : Circle, ∃ v : Fin 5 → Point, isRegular 5 v ∧
  ∀ (i : Fin 5) (L : Line), distinctPointsOnLine (v i) (v (i + 1)) L → touches L α :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_13 : ∀ v : Fin 5 → Point, isRegular 5 v →
  ∃ α : Circle, ∀ (i : Fin 5) (L : Line), distinctPointsOnLine (v i) (v (i + 1)) L → touches L α :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_14 : ∀ v : Fin 5 → Point, isRegular 5 v → ∃ α : Circle, ∀ i, (v i).onCircle α :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_15 : ∀ (o : Point) (α : Circle), o.isCentre α →
  ∃ v : Fin 6 → Point, isRegular 6 v ∧ (∀ i, (v i).onCircle α) ∧
    |((v 0)─(v 1))| = |(o─(v 0))| :=
by
  sorry

end Elements.Book4

namespace Elements.Book4

theorem proposition_16 : ∀ α : Circle, ∃ v : Fin 15 → Point, isRegular 15 v ∧ ∀ i, (v i).onCircle α :=
by
  sorry

end Elements.Book4

