-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51641446059)
--
-- The Book I results that Book III uses. Book I is a separate Lean project (Euclid_Book1/Euclid_Lean). Each statement
-- below is copied word for word from that project's theorem (LeanEuclid, MIT licence) as a `Prop`. A Book III theorem
-- that needs one takes it as a named hypothesis; III.7 to III.37 take them together, as one hypothesis `B : BookI`.
-- Nothing is assumed as an axiom here.
import SystemE

namespace Elements.Book3

/-- `proposition_4` in `Book/Prop04.lean`. -/
def I4 : Prop := ∀ (a b c d e f : Point) (AB BC AC DE EF DF : Line),
  formTriangle a b c AB BC AC ∧ formTriangle d e f DE EF DF ∧
  |(a─b)| = |(d─e)| ∧ |(a─c)| = |(d─f)| ∧ (∠ b:a:c = ∠ e:d:f) →
  |(b─c)| = |(e─f)| ∧ (∠ a:b:c = ∠ d:e:f) ∧ (∠ a:c:b = ∠ d:f:e)

/-- `proposition_5'` in `Book/Prop05.lean`. -/
def I5 : Prop := ∀ (a b c : Point) (AB BC AC : Line),
  formTriangle a b c AB BC AC ∧ (|(a─b)| = |(a─c)|) →
  (∠ a:b:c = ∠ a:c:b)

/-- `proposition_7` in `Book/Prop07.lean`. -/
def I7 : Prop := ∀ (a b c d : Point) (AB AC CB AD DB : Line),
  distinctPointsOnLine a b AB ∧ distinctPointsOnLine a c AC ∧ distinctPointsOnLine c b CB ∧
  distinctPointsOnLine a d AD ∧ distinctPointsOnLine d b DB ∧ (c.sameSide d AB) ∧ c ≠ d ∧
  (|(a─c)| = |(a─d)|) ∧ (|(c─b)| = |(d─b)|) → False

/-- `proposition_8` in `Book/Prop08.lean`. -/
def I8 : Prop := ∀ (a b c d e f : Point) (AB BC AC DE EF DF : Line),
  formTriangle a b c AB BC AC ∧ formTriangle d e f DE EF DF ∧
  |(a─b)| = |(d─e)| ∧ |(a─c)| = |(d─f)| ∧ |(b─c)| = |(e─f)| →
  ∠ b:a:c = ∠ e:d:f

/-- `proposition_10` in `Book/Prop10.lean`. -/
def I10 : Prop := ∀ (a b : Point) (AB : Line), distinctPointsOnLine a b AB →
  ∃ d : Point, (between a d b) ∧ (|(a─d)| = |(d─b)|)

/-- `proposition_11''` in `Book/Prop11.lean`. -/
def I11 : Prop := ∀ (a b : Point) (AB : Line),
  distinctPointsOnLine a b AB →
  exists (f : Point), ¬(f.onLine AB) ∧ (∠ f:a:b = ∟)

/-- `proposition_13` in `Book/Prop13.lean`. -/
def I13 : Prop := ∀ (a b c d : Point) (AB CD : Line),
  AB ≠ CD ∧ distinctPointsOnLine a b AB ∧ distinctPointsOnLine c d CD ∧ between d b c →
  ∠ c:b:a + ∠ a:b:d = ∟ + ∟

/-- `proposition_16` in `Book/Prop16.lean`. -/
def I16 : Prop := ∀ (a b c d : Point) (AB BC AC: Line),
  formTriangle a b c AB BC AC ∧ (between b c d) →
  (∠ a:c:d > ∠ c:b:a) ∧ (∠ a:c:d > ∠ b:a:c)

/-- `proposition_19` in `Book/Prop19.lean`. -/
def I19 : Prop := ∀ (a b c : Point) (AB BC AC : Line),
  formTriangle a b c AB BC AC ∧ (∠ a:b:c > ∠ b:c:a) →
  (|(a─c)| > |(a─b)|)

/-- `proposition_20` in `Book/Prop20.lean`. -/
def I20 : Prop := ∀ (a b c : Point) (AB BC AC : Line),
  formTriangle a b c AB BC AC → |(b─a)| + |(a─c)| > |(b─c)|

/-- `proposition_23'` in `Book/Prop23.lean`. -/
def I23 : Prop := ∀ (a b c d e x : Point) (AB CD CE : Line),
  distinctPointsOnLine a b AB ∧ formRectilinearAngle d c e CD CE ∧ ¬(x.onLine AB) →
  ∃ f : Point, f ≠ a ∧ (f.onLine AB ∨ f.sameSide x AB) ∧ (∠ f:a:b = ∠ d:c:e)

/-- `proposition_24` in `Book/Prop24.lean`. -/
def I24 : Prop := ∀ (a b c d e f : Point) (AB BC AC DE EF DF : Line),
  formTriangle a b c AB BC AC ∧ formTriangle d e f DE EF DF ∧
  (|(a─b)| = |(d─e)|) ∧ (|(a─c)| = |(d─f)|) ∧ (∠ b:a:c > ∠ e:d:f) →
  |(b─c)| > |(e─f)|

/-- `proposition_26` in `Book/Prop26.lean`. -/
def I26 : Prop := ∀ (a b c d e f : Point) (AB BC AC DE EF DF : Line),
  formTriangle a b c AB BC AC ∧ formTriangle d e f DE EF DF ∧
  (∠ a:b:c = ∠ d:e:f) ∧ (∠ b:c:a = ∠ e:f:d) ∧ (|(b─c)| = |(e─f)| ∨ |(a─b)| = |(d─e)|) →
  (|(a─b)| = |(d─e)|) ∧ (|(b─c)| = |(e─f)|) ∧ (|(a─c)| = |(d─f)|) ∧ (∠ b:a:c = ∠ e:d:f)

/-- `proposition_32` in `Book/Prop32.lean`. -/
def I32 : Prop := ∀ (a b c d : Point) (AB BC AC : Line),
  formTriangle a b c AB BC AC ∧ (between b c d) →
  ∠ a:c:d = ∠ c:a:b + ∠ a:b:c ∧
  ∠ a:b:c + ∠ b:c:a + ∠ c:a:b = ∟ + ∟

/-- `proposition_47` in `Book/Prop47.lean`. -/
def I47 : Prop := ∀ (a b c: Point) (AB BC AC : Line),
  formTriangle a b c AB BC AC ∧ (∠ b:a:c : ℝ) = ∟ →
  |(b─c)| * |(b─c)| = |(b─a)| * |(b─a)| + |(a─c)| * |(a─c)|

/-- `proposition_48` in `Book/Prop48.lean`. -/
def I48 : Prop := ∀ (a b c : Point) (AB BC AC : Line),
  formTriangle a b c AB BC AC ∧ |(b─c)| * |(b─c)| = |(b─a)| * |(b─a)| + |(a─c)| * |(a─c)| →
  ∠ b:a:c = ∟

/-- The Book I results used in III.7 to III.37, taken together. -/
structure BookI : Prop where
  i4 : I4
  i7 : I7
  i10 : I10
  i11 : I11
  i13 : I13
  i20 : I20
  i23 : I23
  i24 : I24
  i26 : I26
  i32 : I32
  i47 : I47
  i48 : I48

end Elements.Book3
