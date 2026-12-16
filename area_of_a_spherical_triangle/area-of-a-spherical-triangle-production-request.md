# Production request — Area of a spherical triangle

## Brief (from the user, in order)
1. Draw a great circle on a sphere of radius r, then the spherical triangle with angles α, β, γ.
2. State the Inclusion–Exclusion Principle and show it for 3 intersecting sets on a plane.
3. Use simple numbers to show the principle holds.
4. Step 1: area of a lune = 2θr².
5. Areas obey the Inclusion–Exclusion Principle.
6. Break the sphere into 3 sets, one for each great circle defining the triangle.
7. Show that the area of interest is the intersection of the three sets → T = r²(α+β+γ−π).

## Decisions and changes agreed with the user
- The three sets are the hemispheres H_A, H_B, H_C (side of each great circle that contains the triangle). Pairwise intersections are the lunes at the corners; the union misses only the antipodal triangle.
- The skill's default "wrong turns" section was not used: the user gave the scene order.
- Round 1 feedback: no text animation in the scenes before Inclusion–Exclusion; lunes at A, B, C in blue, green, yellow; T in pink (applied to T throughout for consistency); new check "the most right triangle in the world" (octant, 1/8 of the sphere) after Step 4; stills only for review.
- Round 2: keep the random-points check; add an equations-only (~5 s) extension for an n-gon.

- Round 3: render at 1080p60; recheck that scenes 1–2 have no text animation (checked frame by frame: every caption changes in one frame).
- Push to `gomateshwarab/manim-animations` on `main`, with a rewritten companion paper titled "Area of a Spherical Triangle". The requester supplied `Girards_Theorem.pdf` (Van Brummelen, *Heavenly Mathematics*, 2013, Ch. 7, pp. 110–113) and asked for it to be rewritten. The rewrite uses new words and frames from the film; the original excerpt is not committed.

## Errata
- The user's polygon formula "Σα + (n−2)π" has a sign error; the film shows r²(Σα − (n−2)π). Checked numerically for n = 4, 5, 7 (verify.py); the "+" form is off by more than a factor of 10, and n = 3 would not give Girard.

## Spec
Manim Community 0.22.1, Cairo renderer, 1080p60. Black stage, LaTeX text. Palette in constants at the top of the source.

## Scene plan
S1 great circle · S2 triangle · S3 inclusion–exclusion · S4 numbers · S5 lune · S6 areas obey I–E · S7 three sets · S8 algebra · S8b octant check · S9 Monte Carlo check · S11 polygon extension · S10 credits.
