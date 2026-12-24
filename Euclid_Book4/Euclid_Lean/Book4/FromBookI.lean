-- Status: compiled with Lean 4.19.0 on 2026-12-25 (GitHub Actions, workflow euclid-lean.yml, run 51647164606)
--
-- The Book I results that Book IV uses besides those in `Book3/FromBookI.lean`. Each statement is copied word for word
-- from the Book I project's theorem (Euclid_Book1/Euclid_Lean, LeanEuclid, MIT licence) as a `Prop`. A Book IV theorem
-- that needs one takes it as a named hypothesis. Nothing is assumed as an axiom here.
import SystemE

namespace Elements.Book4

/-- `proposition_3` in `Book/Prop03.lean`. -/
def I3 : Prop := ∀ (a b c₀ c₁ : Point) (AB C : Line),
  distinctPointsOnLine a b AB ∧ distinctPointsOnLine c₀ c₁ C ∧ |(a─b)| > |(c₀─c₁)| →
  ∃ e : Point, between a e b ∧ |(a─e)| = |(c₀─c₁)|

/-- `proposition_9'` in `Book/Prop09.lean`. -/
def I9 : Prop := ∀ (a b c : Point) (AB AC : Line),
  formRectilinearAngle b a c AB AC ∧ AB ≠ AC →
  ∃ f : Point, (f.sameSide c AB) ∧ (f.sameSide b AC) ∧ (∠ b:a:f = ∠ c:a:f)

end Elements.Book4
