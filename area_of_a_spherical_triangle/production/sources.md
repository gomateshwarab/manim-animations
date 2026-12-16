# Sources (all opened in this session)

| Source | URL | Used for |
|---|---|---|
| Wikipedia, *Inclusion–exclusion principle* | https://en.wikipedia.org/wiki/Inclusion%E2%80%93exclusion_principle | Statement for three sets (add, subtract pairwise, add back triple); the measure-theory form, which says the identities hold for any measure — the basis of Scene 6 "areas obey inclusion–exclusion". |
| J. C. Polking, *Geometry of the Sphere* 3 (Rice University, 1999), mirror at CUNY CSI | https://www.math.csi.cuny.edu/~ikofman/Polking/gos3.html | Area of a lune = 2R²·(lunar angle), proved by splitting a hemisphere into equal lunes (Scene 5). |
| J. C. Polking, *Geometry of the Sphere* 4 (Rice University, 1999), mirror at CUNY CSI | https://www.math.csi.cuny.edu/~ikofman/Polking/gos4.html | Girard's theorem by lunes; the antipodal triangle T′ has the same area as T (Scene 7). |
| G. Van Brummelen, *Heavenly Mathematics: The Forgotten Art of Spherical Trigonometry* (Princeton University Press, 2013), Chapter 7 *Areas, Angles, and Polyhedra*, pp. 110–113 | Supplied by the requester as `Girards_Theorem.pdf` (4 pages); book identified from its running heads and the JSTOR table of contents (https://www.jstor.org/stable/j.ctt1r2fvb) | Rewritten in new words as the companion paper: lune area (πθ/90 on a unit sphere, θ in degrees), Girard's proof with three lunes and a hemisphere, Girard's history (1595–1632, *Invention nouvelle*, 1629; Cavalieri's later proof), polygon area by an interior point. Not included in the repository. |
| Wikipedia, *Spherical trigonometry* | https://en.wikipedia.org/wiki/Spherical_trigonometry | Girard's theorem, area = R²(A+B+C−π), and the term "spherical excess" (Scenes 8, 10). |

Note: Polking's proof counts six lunes covering the sphere; Van Brummelen's proof adds three lunes and groups four triangles into a hemisphere. The film uses the user's requested inclusion–exclusion form with three hemispheres; that arrangement is our own and is checked numerically in `production/verify.py` (rows 8–11 of verification.md), not taken from a source.
