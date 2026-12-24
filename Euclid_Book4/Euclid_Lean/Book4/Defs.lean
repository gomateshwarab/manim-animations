import SystemE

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
