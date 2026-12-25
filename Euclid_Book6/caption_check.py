"""Caption-size check for Byrne Euclid films.

OB.caption() fits each caption into one line at the bottom of the frame. A caption that is too
long doesn't wrap: it is scaled down, and a 150-character caption comes out unreadably small.
This script runs a scene as a dry run (no video is written), measures every caption at full size
and lists the ones the theme shrinks.

Usage (from the folder holding the scene file and Oliver_Byrne_theme.py):
    python caption_check.py my_film.py SceneName [SceneName ...]

Exit code 1 if any caption is shrunk below 95 % of full size. Shorten those captions,
or split one into two say() steps, each with its own hold.
"""
import importlib.util
import os
import sys

import manim as mn

sys.path.insert(0, os.getcwd())
import Oliver_Byrne_theme as OB  # noqa: E402

LIMIT = 0.95      # a caption may shrink to 95 % of full size; below that it reads as small print

_orig = OB.caption
_found = []


def _measuring_caption(tex, width=12.6, size=OB.CAPTION_FONT_SIZE, buff=0.35):
    t = mn.Tex(r"\itshape " + tex, tex_template=OB.byrne_tex_template(), font_size=size,
               tex_environment=f"minipage}}{{{width * 0.85:.2f}in")
    _found.append((min(1.0, width / t.width), tex))
    return _orig(tex, width, size, buff)


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    path, scenes = argv[1], argv[2:]
    OB.caption = _measuring_caption
    spec = importlib.util.spec_from_file_location("film_under_check", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mn.config.dry_run = True
    bad_total = 0
    for name in scenes:
        _found.clear()
        getattr(mod, name)().render()
        bad = [(s, t) for s, t in _found if s < LIMIT]
        print(f"\n{name}: {len(_found)} captions, {len(bad)} shrunk below {LIMIT:.0%}")
        for s, t in bad:
            print(f"  {s:.2f}  {t[:110]}")
        bad_total += len(bad)
    return 1 if bad_total else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
