# The Print Gallery

M. C. Escher's 1956 lithograph *Print Gallery* (Prentententoonstelling) shows a
young man looking at a print of a harbour town. The town curls round and comes
back as the gallery he is standing in. In 2003, de Smit and Lenstra showed that
the picture is one complex power map applied to an ordinary self-similar drawing:
$h(w)=w^{\alpha}$ with $\alpha=\frac{2\pi i+\log 256}{2\pi i}$. This film rebuilds
the lithograph that way, starting from the four straight studies made by the
Leiden project, and fills in the white hole Escher left in the middle.

[Full movie](print-gallery.mp4) ·
[Preview GIF](print-gallery.gif) (0:51–1:06, the finished gallery and its self-similar zoom) ·
[Contact sheet](print-gallery-contact-sheet.png) ·
[Manim source](print_gallery.py) ·
[Production request](print-gallery-production-request.md) ·
[Paper](paper/de-Smit-Lenstra-2003-The-Mathematical-Structure-of-Eschers-Print-Gallery.pdf)

**72.2 s, rendered at 1920 × 1080, 30 fps (20.0 MB).**

## The argument, act by act

| Act | Time | What the viewer sees | The claim |
|---|---|---|---|
| 0 | 0:00–0:10 | The four Leiden studies p2-1 … p2-4, each with a coral box marking the next. | Each study is a 4× zoom into the one before, and p2-4 zooms back into p2-1, so four steps make one 256× cycle. |
| 1 | 0:10–0:20 | The stacked studies as one straight picture, zoomed 256× around its centre without a cut. | $f(256z)=f(z)$. |
| 2 | 0:20–0:27 | The plane is cut along a ray and unrolled into the logarithmic plane. | $\zeta=\log z$: circles about the centre become vertical lines, and zooming becomes sliding sideways. |
| 3 | 0:27–0:35 | The unrolled picture slides one full period; blue lattice lines and the coral vector $\log 256+2\pi i$. | $F(\zeta)=f(e^\zeta)$ is doubly periodic, with periods $\log 256$ and $2\pi i$. This is the Leiden picture P4. |
| 4 | 0:35–0:44 | The whole picture rotates and scales; the coral vector turns upright. | Multiplying by $\alpha=1-0.8825i$ sends $\log 256+2\pi i$ to $2\pi i$. |
| 5 | 0:44–0:51 | The strip rolls back up around one centre. | $g(w)=F(\Lambda+\alpha\log w)$, with $w=e^t$. |
| 6 | 0:51–1:06 | The finished Print Gallery, then a continuous zoom into its centre that ends on the frame it started from. | $g(\gamma w)=g(w)$ with $\gamma=\exp\frac{2\pi i\log 256}{2\pi i+\log 256}$: the picture contains itself rotated by 157.6256° and shrunk by 22.5837×. |

## How it was made

The request is in [`prompt.txt`](prompt.txt) (plain text) and
[`print-gallery-production-request.md`](print-gallery-production-request.md).
The operating Claude session wrote the scene directly from it. **The Mythos
six-agent chain was not run**, so this record has no stage artifacts
(`01_intent.json` … `08_review.json`) and no `manifest.json`; the JSON files
in this folder are the measurements behind the film (listed below). The film was
checked by the operator from rendered frames.

The work went in four steps. Each was shown and checked before the film was
written.

1. **Register the studies.** Each pair of studies (p2-1→p2-2, p2-2→p2-3,
   p2-3→p2-4, p2-4→p2-1) was matched by template matching and then refined with
   the scale held fixed. Every pair registers at exactly 4× with no rotation
   (correlation 0.73–0.85 on blurred line art). The measured shifts are the
   `STUDY_SHIFT` constants in the scene, and composing them gives the Droste
   centre.
2. **Rebuild P4.** The stacked straight picture, pulled back by the
   exponential, gives the doubly periodic picture. Each point comes from the
   finest study that contains it, with studies feathered over 70 px at their
   edges. P4 measures 547.3 px for $\log 256$ and 619.5 px for $2\pi$ (the same
   98.6 px per unit both ways), and our picture was fitted to P4's offset and
   orientation (`TILE_U0`, `TILE_V0`). The Leiden artists shaded P4 by hand.
   This rebuild keeps the pencil line work of the studies.
3. **Rotate and scale, then exponentiate.** These are exact maps on the
   rebuilt picture. The framing constant $\Lambda=\log\kappa$ was solved from
   five landmarks matched against Escher's lithograph: the man's nose and the
   top of his head, the woman at the window, the figure on the roof and the
   boatman. The residuals are about 0.1 in $\log$ (≈ 10 % in scale and 6° in
   angle). The rest of the mismatch is Escher's own grid, which de Smit and
   Lenstra note is not exactly conformal.
4. **Film.** Manim scene `PrintGallery`.

## Rendering technique

- **One tile, exact maps.** `build_tile()` writes one period cell of the
  doubly periodic picture at 600 px per unit of $\zeta$ (3327 × 3770 px).
  Every frame of the picture panel is that tile sampled through a closed-form
  complex map: the straight zoom $\log z-s\log256$, the unroll
  $\frac1t\log(1+tKp)$, the linear map $\Lambda_\tau+\alpha^\tau Kp$, the roll-up,
  and the gallery $\Lambda+\alpha\log w$. No frame is hand-made or
  interpolated in pixel space.
- **Honest in-betweens.** The unroll family $\frac1t\log(1+tKp)$ is the
  identity (up to scale) at $t=1$ and $\log$ as $t\to0$. In between, the cut
  along a ray is visible, which is where the plane is opened up.
- **Seamless loops.** The 256× zoom in act 1 and the γ-zoom in act 6 end on
  the frame they start from, because the maps are exactly periodic.
- **Filtering.** The tile has a six-level mip pyramid. Each panel pixel picks
  its level from the local derivative of $\zeta$, which prevents shimmer where
  the map compresses the picture strongly.
- **Study seams.** Studies are feathered over 70 px inside each nested frame.
  Beyond p2-1's outer edge the studies hold no data at that scale, so the
  picture continues one 256× level down (drawn in p2-4), feathered over 45 px.
- **Stage.** Mythos ink background `#0c0c0b`, ivory and fog text in DM Sans,
  gold formulas, and the line art on a warm paper panel in a gold frame.

## Render and verification

```
cd print_gallery && manim -r 1920,1080 --fps 30 print_gallery.py PrintGallery
```

The scene rebuilds `print_gallery_assets/print_gallery_tile.png` from the four
studies if it is missing (about 6 s). The full render took 8 min 29 s on
two CPU cores. FFprobe reports 72.2 s, 1920 × 1080, 30 fps, H.264,
2,165 frames, and FFmpeg decoded the file without errors. The contact
sheet samples the actual movie
([`print_gallery_contact_sheet.py`](print_gallery_contact_sheet.py));
the preview GIF uses the repository's two-pass palette recipe (`src/mythos/gifs.py`) at 560 px, 10 fps.

Numbers on screen, checked in code: $\alpha=1-0.882542i$,
$|\gamma|=22.583684528618$, and $\arg\gamma=157.625596083°$. These match the
paper's 22.5836845286 and 157.6255960832.

## Known limits

- The film is line art. The Leiden team's greyscale was painted by hand on
  their P4 and cannot be recovered from the studies.
- The studies are 900 px. Where the power map magnifies most (the upper-right
  town and the corners), the gallery is softer than the centre.
- The final framing is fitted to Escher's print from five landmarks. It agrees
  in layout, not stroke for stroke, because Escher's grid is not exactly
  conformal.

## Files

| File | What it is |
|---|---|
| `print-gallery.mp4` | The film, 1920 × 1080, 30 fps. |
| `print-gallery.gif` | Preview of 0:51–1:06. |
| `print-gallery-contact-sheet.png` | 16 frames sampled from the film. |
| `print_gallery.py` | The Manim scene (`PrintGallery`), including `build_tile()`. |
| `print_gallery_contact_sheet.py` | Makes the contact sheet from the MP4. |
| `print_gallery_assets/` | The four Leiden studies p2-1 … p2-4 and the rebuilt periodic tile. |
| `prompt.txt`, `print-gallery-production-request.md` | The production request. |
| `paper/` | de Smit & Lenstra, *Notices of the AMS* 50(4), 2003. |
| `registration.json` | Study-to-study registration (4× scale, measured shifts); the `STUDY_SHIFT` constants. |
| `registration_ecc_affine_attempt.json` | The first, free-affine registration; one pair drifted, so it was replaced. Not used. |
| `p4_fit.json` | P4 periods, orientation and offset (`TILE_U0`, `TILE_V0`). |
| `p5_landmark_fit.json` | The five landmarks and the solved centre and `LAMBDA`. |
| `p5_edge_fit_rejected.json` | The rejected automatic framing fit. Not used. |
| `tile_meta.json` | Size, density and periods of the tile; α and γ. |

## Sources and rights

- B. de Smit and H. W. Lenstra Jr., "The Mathematical Structure of Escher's
  Print Gallery", *Notices of the AMS* 50(4), 446–451, 2003.
- Leiden project *Escher and the Droste effect*
  (pub.math.leidenuniv.nl/~smitbde/escherdroste): studies by Hans Richter and
  Jacqueline Hofstra.
- Video walkthrough: https://www.youtube.com/watch?v=ldxFjLJ3rVY (short demo: https://www.youtube.com/shorts/Y7ImxZ_YhJk).

M. C. Escher's works are © The M. C. Escher Company. The four studies are the
Leiden project's. Clear permission before you publish the film or commit the
study images to a public repository.
