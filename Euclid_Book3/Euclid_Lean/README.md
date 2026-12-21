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

## Build

```
lake exe cache get
lake build Book3
```

or run `compile_euclid.ipynb` in Colab.
