-- Status: compiled with Lean 4.19.0 on 2026-12-24 (GitHub Actions, workflow euclid-lean.yml, run 51634502346)
--
-- The Book I results that III.1 to III.5 use. Book I is a separate Lean project (Euclid_Book1/Euclid_Lean), so its
-- theorems can't be imported here. Each statement below is copied word for word from that project's theorem
-- (LeanEuclid, MIT licence) as a `Prop`. A Book III theorem that needs one takes it as a named hypothesis.
-- Nothing is assumed as an axiom here.
import SystemE

namespace Elements.Book3

/-- `proposition_5'` in `Book/Prop05.lean`. -/
def I5 : Prop := ∀ (a b c : Point) (AB BC AC : Line),
  formTriangle a b c AB BC AC ∧ (|(a─b)| = |(a─c)|) →
  (∠ a:b:c = ∠ a:c:b)

/-- `proposition_8` in `Book/Prop08.lean`. -/
def I8 : Prop := ∀ (a b c d e f : Point) (AB BC AC DE EF DF : Line),
  formTriangle a b c AB BC AC ∧ formTriangle d e f DE EF DF ∧
  |(a─b)| = |(d─e)| ∧ |(a─c)| = |(d─f)| ∧ |(b─c)| = |(e─f)| →
  ∠ b:a:c = ∠ e:d:f

/-- `proposition_16` in `Book/Prop16.lean`. -/
def I16 : Prop := ∀ (a b c d : Point) (AB BC AC: Line),
  formTriangle a b c AB BC AC ∧ (between b c d) →
  (∠ a:c:d > ∠ c:b:a) ∧ (∠ a:c:d > ∠ b:a:c)

/-- `proposition_19` in `Book/Prop19.lean`. -/
def I19 : Prop := ∀ (a b c : Point) (AB BC AC : Line),
  formTriangle a b c AB BC AC ∧ (∠ a:b:c > ∠ b:c:a) →
  (|(a─c)| > |(a─b)|)

/-- `proposition_26` in `Book/Prop26.lean`. -/
def I26 : Prop := ∀ (a b c d e f : Point) (AB BC AC DE EF DF : Line),
  formTriangle a b c AB BC AC ∧ formTriangle d e f DE EF DF ∧
  (∠ a:b:c = ∠ d:e:f) ∧ (∠ b:c:a = ∠ e:f:d) ∧ (|(b─c)| = |(e─f)| ∨ |(a─b)| = |(d─e)|) →
  (|(a─b)| = |(d─e)|) ∧ (|(b─c)| = |(e─f)|) ∧ (|(a─c)| = |(d─f)|) ∧ (∠ b:a:c = ∠ e:d:f)

end Elements.Book3
