# Production request: The Print Gallery

The request behind [`print_gallery.py`](print_gallery.py). The operating Claude session wrote the scene directly from this request. The Mythos six-agent chain was not run, so there are no stage artifacts (`01_intent.json` … `08_review.json`) for this film.

> Recreate M. C. Escher's lithograph *Print Gallery* (Prentententoonstelling, 1956) the way de Smit and Lenstra explain it in "The Mathematical Structure of Escher's Print Gallery" (Notices of the AMS 50(4), 2003), and as the video at https://www.youtube.com/watch?v=ldxFjLJ3rVY describes it (short demo: https://www.youtube.com/shorts/Y7ImxZ_YhJk).
>
> Start from the four straight studies made by the Leiden project *Escher and the Droste effect* (p2-1 … p2-4). Each is a 4× zoom into the one before, and the fourth zooms back into the first. Stack them into one straight picture with f(256 z) = f(z) and show the seamless 256× zoom. Take the logarithm and unroll the plane into the doubly periodic picture F(ζ) = f(e^ζ), with periods log 256 and 2πi. This is the picture the Leiden team shaded by hand (their P4). Rotate and scale it by α = (2πi + log 256)/(2πi), so that the lattice vector log 256 + 2πi becomes 2πi. Then exponentiate. The result, g(w) = f(κ·w^α), is the Print Gallery with its white centre filled in. It contains itself rotated by 157.6256° and shrunk by 22.5837×; end on that self-similar zoom.
>
> Every picture on screen must be sampled through the exact complex map from one reconstructed periodic tile; no hand-made in-betweens. The final framing must match Escher's lithograph: the young man on the left, the print sweeping round into the town, the woman at the window, the gallery arches along the bottom. Check the reconstructed tile against the Leiden P4 and the final frame against Escher's print.
>
> Art direction: the Mythos ink stage (#0c0c0b) with ivory and fog text and gold for the formulas. The line art sits on a warm paper panel in a thin gold frame. One idea per act, with a short caption column beside the picture. 1920 × 1080, 30 fps, about 70 seconds.
