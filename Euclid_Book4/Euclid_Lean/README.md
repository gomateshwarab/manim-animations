# Euclid_Lean (Book IV)

Lean 4 companion files for the Byrne-style Euclid films of Book IV.

**Status: IV.1 to IV.5 are proved, with no `sorry`. IV.6 to IV.16 are statements only.** Everything compiles against the
real `SystemE` library and Mathlib in GitHub Actions. `INDEX.csv` lists the files.

- `Book4/Prop01.lean` to `Prop16.lean`: one file for each proposition.
- `Book4/Lemmas.lean`: shared steps for IV.1 to IV.5. `Book4/Defs.lean`: definitions (`touches`, `isSquare`, `isRegular`).
- `Book4/FromBookI.lean`: I.3 and I.9, copied word for word from the Book I project as statements.
- `Book4/AxiomCheck.lean`: prints the axioms behind each finished proof. `sorryAx` there would mean an unfinished step.
- `Book3/`: unchanged copies of the seven Book III files used here (III.25, III.32 and the shared lemmas).
- `SystemE/`, `UniGeo/`: from **LeanEuclid** (github.com/loganrjmurphy/LeanEuclid; Murphy, Yang et al., ICML 2024;
  MIT licence), Lean 4.19.0, Mathlib v4.19.0. Same copy as `Euclid_Book3/Euclid_Lean`.

## What the proofs rest on

- **System E's axioms**, and Lean's own.
- **Book I results as hypotheses.** Book I is a separate Lean project. IV.1 takes I.3. IV.2 to IV.5 take `B : BookI`
  (Book III's list), and IV.3 and IV.4 also take I.9.
- **A centre.** System E has no axiom that every circle has a centre, so IV.2 takes `hasCentre`, and IV.1 and IV.3 are
  given a centre.

Euclid leaves these unproved, and here they are proved: the two circles of IV.1 meet; the bisectors of IV.4 meet;
the perpendiculars of IV.5 meet (in III.25).

Where the Lean differs from the film:

- IV.3: the film copies the outside angles at the centre. The Lean halves them first, and gets the second tangent as the
  reflection of the first. The figure is the same.
- IV.5 uses III.25, which has the same construction.

A clean build checks the theorem, not the film's steps.

## Still to do

IV.6, IV.7, IV.11, IV.12 and IV.16 start from a circle without naming its centre, so they will probably need `hasCentre`.

## CI

`euclid-lean.yml` builds Book IV with Books I to III. For Book IV it looks for `sorry` only in the finished files
(the `proved` list in the workflow); add each new file to that list when its proof is done.

## Build

```
lake exe cache get
lake build Book4
```

or run `compile_euclid.ipynb` in Colab. Expect a `sorry` warning for each of IV.6 to IV.16.
