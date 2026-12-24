# Euclid_Lean (Book III)

Lean 4 companion files for the Byrne-style Euclid films of Book III.

- `SystemE/`: from **LeanEuclid** (github.com/loganrjmurphy/LeanEuclid; Murphy, Yang et al., ICML 2024; MIT licence),
  System E (Avigad, Dean & Mumma 2009), Lean 4.19.0, Mathlib v4.19.0. Same copy as `Euclid_Book2/Euclid_Lean`.
- `UniGeo/Relations.lean`: from LeanEuclid; SystemE's SMT translator imports it.
- `Book3/`: Book III, written for this series on the same `SystemE` library. See `INDEX.csv`.

## Book III's definitions in System E

`Defs.lean` covers all twelve of Byrne's definitions (Joyce has eleven; Def. 12, concentric circles, is Byrne's).
System E has points on and inside circles, centres, and lines or circles that *cut* (`intersectsCircle`), but no
arcs, segments of circles or sectors as objects. So:

- `definition_1`: a diameter is twice the radius, so equal diameters give equal radii (from `between_if`,
  `point_on_circle_onlyif`, `segment_symmetric`).
- `definition_2`: a touching line (meets the circle, does not cut it) has no point inside the circle
  (from `intersection_circle_line_2`). This is the film's first wrong turn.
- `definition_3`: touching circles have no crossing pair of points (from `intersection_circle_circle_2`).
- `definition_12`: concentric circles through equally distant points are one circle (from `equal_circles`).
- Defs. 4, 5, 8, 11 are given as definitions (`equallyDistant`, `fartherFrom`, `angleInSegment`, `similarSegments`);
  Defs. 6, 7, 9, 10 have no System E object and appear only through the film's numbers.
- `definitions_4_5_film`, `definition_4_slant`, `definitions_8_9_11_film`, `definition_8_moving`, `definition_10_film`
  check the film's small numbers by arithmetic. They check numbers, not the figures.

## Book III's propositions

`Prop01.lean` to `Prop37.lean`, one file for each proposition. **All 37 are proved, with no `sorry`.** `INDEX.csv`
lists the theorems.

What the proofs rest on:

- **System E's axioms**, and nothing else as an axiom.
- **Book I results as hypotheses.** Book I is a separate Lean project, so the theorems used are copied word for word
  into `FromBookI.lean` as statements. III.1 to III.4 take the ones they need one by one. III.7 to III.37 take
  `B : BookI`, which holds I.4, 7, 10, 11, 13, 20, 23, 24, 26, 32, 47 and 48. III.5, III.6 and `proposition_2`
  need none.
- **A centre.** System E has no axiom that every circle has a centre. Where Euclid finds it by III.1, the theorem takes
  `hasCentre` (or a given centre) as a hypothesis.

Shared files: `Lemmas.lean` (one midpoint, one perpendicular), `Triangles.lean` (Book I results extended to flat
triangles, right angles, perpendicular lines), `Circles.lean` (radii, tangents, halved chords, the angle at the centre
in every position), `PropDefs.lean` (definitions used in the statements).

Where the Lean differs from Euclid's text and the films:

- System E has no arcs and no areas of segments. III.24 is stated by radii, and III.26 to III.30 by angles at the
  centre and by chords.
- III.35 to III.37 state rectangles as products of lengths.
- III.16 does not cover the remark on the angle between the circle and the tangent.
- Some proofs take a shorter route than the film's. For example, III.9 and III.10 use I.7; III.23 and III.24 compare
  radii instead of laying one segment on the other; III.33 copies base angles and uses III.25; III.37 uses I.48.
  A clean build checks the theorem, not the film's steps.

## Build

```
lake exe cache get
lake build Book3
```

or run `compile_euclid.ipynb` in Colab.
