# Euclid_Lean (Book IV)

Lean 4 companion files for the Byrne-style Euclid films of Book IV.

**Status: IV.1 to IV.16 are proved, with no `sorry`.** Everything compiles against the real `SystemE` library and Mathlib
in GitHub Actions. `INDEX.csv` lists the files.

- `Book4/Prop01.lean` to `Prop16.lean`: one file for each proposition.
- `Book4/Defs.lean`: definitions (`touches`, `isSquare`, `isRegular`).
- `Book4/Lemmas.lean`: shared steps for IV.1 to IV.5.
- `Book4/Polygon.lean`: `ngon`, a regular figure of n sides from an angle that fills four right angles n times.
- `Book4/Shapes.lean`: regular figures about a circle, the centre of a square, the centre of a regular pentagon.
- `Book4/FromBookI.lean`: I.3 and I.9, copied word for word from the Book I project as statements.
- `Book4/AxiomCheck.lean`: prints the axioms behind each proof. `sorryAx` there would mean an unfinished step.
- `Book3/`: unchanged copies of the eight Book III files used here (III.25, III.32, III.37 and the shared lemmas).
- `SystemE/`, `UniGeo/`: from **LeanEuclid** (github.com/loganrjmurphy/LeanEuclid; Murphy, Yang et al., ICML 2024;
  MIT licence), Lean 4.19.0, Mathlib v4.19.0. Same copy as `Euclid_Book3/Euclid_Lean`.

## What the proofs rest on

- **System E's axioms**, and Lean's own.
- **Book I results as hypotheses.** Book I is a separate Lean project. IV.1 takes I.3. IV.2 to IV.16 take `B : BookI`
  (Book III's list), and IV.3 and IV.4 also take I.9.
- **A centre.** System E has no axiom that every circle has a centre, so IV.2, IV.6, IV.7, IV.11, IV.12
  and IV.16 take `hasCentre`, and IV.1, IV.3 and IV.15 are given a centre.

Euclid leaves these unproved, and here they are proved: the two circles of IV.1 meet; the bisectors of IV.4 meet;
the perpendiculars of IV.5 meet (in III.25); the two circles of IV.10 meet. `isRegular` also asks that the figure does not
cross itself, which Euclid does not mention, and that is proved for each figure.

Where the Lean differs from the film:

- IV.3: the film copies the outside angles at the centre. The Lean halves them first, and gets the second tangent as the
  reflection of the first. The figure is the same.
- IV.5 uses III.25, which has the same construction.
- IV.6, IV.11, IV.15 and IV.16 use one general theorem, `ngon`: the angle at the centre is set out n times. The angle is a
  right angle, the base angle of IV.10, the angle of an equal-sided triangle, and two fifths less one third of the circle.
  The film's own constructions (two diameters, the triangle of IV.10 in the circle, a second circle, a halved arc) are not
  followed step by step.
- IV.7 and IV.12: the film draws tangents at the corners of the inscribed figure. The Lean finds the corners first, on a
  larger circle, and shows that each side touches.
- IV.8 and IV.9 use the middle of a diagonal (III.31). IV.13 and IV.14 use the circle through three corners (IV.5). The
  films use parallels and halved angles.
- IV.10 follows Euclid. II.11 is proved again in the same file, because Book II is a separate Lean project.

A clean build checks the theorem, not the film's steps.

## CI

`euclid-lean.yml` builds Book IV with Books I to III and fails if `sorry` appears anywhere in `Book3/` or `Book4/`.

## Build

```
lake exe cache get
lake build Book4
```

or run `compile_euclid.ipynb` in Colab.
