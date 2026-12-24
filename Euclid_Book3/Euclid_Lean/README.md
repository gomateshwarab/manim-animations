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

`Prop01.lean` to `Prop37.lean`, one file for each proposition. `INDEX.csv` gives the status of each.

- **III.1 to III.6 are proved** (no `sorry`). III.5 and III.6 use System E alone, and so does `proposition_2`.
  III.1, III.3, III.4 and `proposition_2_euclid` also use I.5, I.8, I.16, I.19 or I.26. Book I is a separate Lean
  project, so these enter as named hypotheses, copied word for word into `FromBookI.lean`.
- **III.7 to III.37 are statements only.** Each has its theorem statement, the film's proof steps as comments,
  and `sorry` in place of the proof. Lean accepts the statement but has not checked any proof of it.
- `Lemmas.lean`: a segment has one midpoint, and one perpendicular at a point of a line (both proved).
- `PropDefs.lean`: definitions used by the statements of III.6 to III.37 (equal circles, touching, chords).
- System E has no arcs or areas of segments, so III.24 and III.26 to III.30 are stated by radii, by angles at the
  centre and by chords. III.35 to III.37 state rectangles as products of lengths. The file headers say so.
- System E has no axiom that every circle has a centre, so III.1 takes the centre as given and proves that the
  constructed point is it.

The workflow's "Check no sorry" step fails for Book III until III.7 to III.37 are proved.

## Build

```
lake exe cache get
lake build Book3
```

or run `compile_euclid.ipynb` in Colab.
