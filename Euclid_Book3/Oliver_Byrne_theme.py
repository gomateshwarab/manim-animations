"""
Oliver_Byrne_theme.py
=====================

A reusable colour scheme and Manim toolkit in the style of Oliver Byrne's
"The First Six Books of the Elements of Euclid" (1847), as used in the
Byrne I.47 (Pythagoras) storyboard.

    from Oliver_Byrne_theme import *
    apply_byrne_config()                       # page-white background, etc.

    class MyScene(Scene):
        def construct(self):
            tri = byrne_triangle(A, B, C)        # yellow a, blue b, red c
            self.play(Create(tri))
            self.play(FadeIn(caption(r"The square on $\\byR{c}$ equals $\\byY{a}^2+\\byB{b}^2$.")))

Works without Manim too: the palette, roles, LaTeX preamble and rule
checks are plain Python, so other tools (matplotlib, SVG, web) can import them.

Colour rules (the "Byrne key" settled in the storyboard)
---------------------------------------------------------
  sides     a = 3 yellow,  b = 4 blue,  c = 5 red (the hypotenuse)
  squares   a^2 black,     b^2 red,     c^2 blue (its far edge drawn red dotted)
  split     the black dotted perpendicular cuts c into p (yellow rectangle) and q (blue rectangle)
  movers    triangles that slide or turn are pale, with edges coloured by length (3/4/5)
  3D        right faces OAB black, OBC red, OCA yellow; slanted face ABC blue (plays c^2)
  marks     right answer: blue tick; wrong answer: red cross; right-angle wedges: yellow
  timing    every step holds still for SERIES["hold"] = 5 s after it plays (byrne_hold(self))
  text      italic serif captions in a band under the figure, never over it;
            letters take their side's colour (a yellow, b blue, c red, p yellow, q blue)
"""
from __future__ import annotations

import math
import shutil
import subprocess

__all__ = [
    # palette
    "BYRNE_RED", "BYRNE_YELLOW", "BYRNE_BLUE", "BYRNE_BLACK", "BYRNE_BG", "BYRNE_INK", "BYRNE_MUTED",
    "BYRNE_RULE", "BYRNE_PALE", "BYRNE_PALETTE", "GHOST_OPACITY",
    # roles
    "SIDE_COLOR", "SIDE_LENGTH", "SQUARE_COLOR", "SQUARE_ON_LENGTH", "RECT_COLOR", "FACE_COLOR",
    "MARK_COLOR", "TEX_COLOR_NAME",
    # styles
    "STROKE", "DASH", "FONT_SERIF", "FONT_MONO", "CAPTION_FONT_SIZE",
    # latex
    "BYRNE_LATEX_PREAMBLE", "byrne_tex_template", "has_latex_package",
    # rules
    "BYRNE_UNIT", "set_byrne_unit", "side_color_for_length", "square_color_for_side", "check_side", "check_square", "check_face",
    # manim helpers (available when manim is installed)
    "apply_byrne_config", "byrne_side", "byrne_dotted", "byrne_triangle", "byrne_square_on",
    "byrne_rect", "byrne_pale_triangle", "byrne_glyph_side", "byrne_glyph_square", "byrne_wedge",
    "byrne_tick", "byrne_cross", "caption", "byrne_mathtex", "byrne_text", "ghost",
    "MANIM_AVAILABLE",
]

# ---------------------------------------------------------------------------
# 1. Palette
# ---------------------------------------------------------------------------
BYRNE_RED = "#D7301F"     # vermilion
BYRNE_YELLOW = "#F2B417"  # chrome yellow
BYRNE_BLUE = "#1F4E8C"    # deep blue
BYRNE_BLACK = "#1A1715"   # printer's black
BYRNE_BG = "#FDFBF5"      # page white (the stage)
BYRNE_INK = "#2B2520"     # text ink
BYRNE_MUTED = "#62584D"   # secondary text (passes 4.5:1 on the page white)
BYRNE_RULE = "#D9CFBC"    # hairlines, grid lines
BYRNE_PALE = "#E6DCC6"    # fill of triangles that move (keeps the key clean)
GHOST_OPACITY = 0.22      # dimmed parts of a figure

BYRNE_PALETTE = {
    "red": BYRNE_RED, "yellow": BYRNE_YELLOW, "blue": BYRNE_BLUE, "black": BYRNE_BLACK,
    "bg": BYRNE_BG, "ink": BYRNE_INK, "muted": BYRNE_MUTED, "rule": BYRNE_RULE, "pale": BYRNE_PALE,
}

# ---------------------------------------------------------------------------
# 2. Roles: what each colour means
# ---------------------------------------------------------------------------
SIDE_COLOR = {"a": BYRNE_YELLOW, "b": BYRNE_BLUE, "c": BYRNE_RED}
SIDE_LENGTH = {"a": 3, "b": 4, "c": 5}                     # the reference 3-4-5 triangle
SQUARE_COLOR = {"a": BYRNE_BLACK, "b": BYRNE_RED, "c": BYRNE_BLUE}
SQUARE_ON_LENGTH = {3: BYRNE_BLACK, 4: BYRNE_RED, 5: BYRNE_BLUE}
RECT_COLOR = {"p": BYRNE_YELLOW, "q": BYRNE_BLUE}           # c*p = a^2, c*q = b^2
FACE_COLOR = {"OAB": BYRNE_BLACK, "OBC": BYRNE_RED, "OCA": BYRNE_YELLOW, "ABC": BYRNE_BLUE}
MARK_COLOR = {"right": BYRNE_BLUE, "wrong": BYRNE_RED, "right_angle": BYRNE_YELLOW,
              "perpendicular": BYRNE_BLACK, "join": BYRNE_BLACK, "c2_edge": BYRNE_RED}
TEX_COLOR_NAME = {BYRNE_YELLOW: "BYellow", BYRNE_BLUE: "BBlue", BYRNE_RED: "BRed", BYRNE_BLACK: "BBlack"}

# ---------------------------------------------------------------------------
# 3. Styles (Manim units; frame is 14.22 x 8)
# ---------------------------------------------------------------------------
STROKE = {"side": 8, "glyph": 7, "edge": 4, "join": 3, "hairline": 1.5}
DASH = {  # (dash_length, dashed_ratio) for DashedLine
    "red_dotted": (0.06, 0.45),     # edge of the c^2 square
    "blue_dotted": (0.04, 0.35),    # matching edge in side-angle-side
    "black_dotted": (0.06, 0.40),   # the perpendicular
    "outline": (0.12, 0.55),        # dashed construction outlines
}
def _font_available(family: str) -> bool:
    """True if fontconfig knows the font family (False if fc-list is missing)."""
    if not shutil.which("fc-list"):
        return False
    try:
        out = subprocess.run(["fc-list", ":", "family"], capture_output=True, text=True, timeout=10).stdout
        return any(family.lower() == f.strip().lower() for line in out.splitlines() for f in line.split(","))
    except Exception:
        return False

FONT_SERIF_WANTED = "Libre Caslon Text"
# Fallback order: Libre Caslon, then TeX Gyre Pagella (the Palatino the LaTeX captions fall back to),
# so titles and captions never end up in two different faces or in a sans-serif.
FONT_SERIF = next((f for f in (FONT_SERIF_WANTED, "TeX Gyre Pagella", "Palatino Linotype", "Palatino")
                   if _font_available(f)), FONT_SERIF_WANTED)
FONT_MONO = "JetBrains Mono"
CAPTION_FONT_SIZE = 30

# ---------------------------------------------------------------------------
# 4. LaTeX
# ---------------------------------------------------------------------------
def has_latex_package(name: str) -> bool:
    """True if `kpsewhich name.sty` finds the package."""
    if not shutil.which("kpsewhich"):
        return False
    try:
        out = subprocess.run(["kpsewhich", f"{name}.sty"], capture_output=True, text=True, timeout=10)
        return bool(out.stdout.strip())
    except Exception:
        return False

def _hex(c: str) -> str:
    return c.lstrip("#").upper()

BYRNE_LATEX_PREAMBLE = "\n".join([
    r"\usepackage{xcolor}",
    rf"\definecolor{{BRed}}{{HTML}}{{{_hex(BYRNE_RED)}}}",
    rf"\definecolor{{BYellow}}{{HTML}}{{{_hex(BYRNE_YELLOW)}}}",
    rf"\definecolor{{BBlue}}{{HTML}}{{{_hex(BYRNE_BLUE)}}}",
    rf"\definecolor{{BBlack}}{{HTML}}{{{_hex(BYRNE_BLACK)}}}",
    rf"\definecolor{{BInk}}{{HTML}}{{{_hex(BYRNE_INK)}}}",
    rf"\definecolor{{BMuted}}{{HTML}}{{{_hex(BYRNE_MUTED)}}}",
    rf"\definecolor{{BYellowText}}{{HTML}}{{8F6600}}",   # = BYRNE_YELLOW_TEXT, readable yellow for words
    # colour wrappers: \byY{a}, \byB{b}, \byR{c}, \byK{OAB}
    r"\newcommand{\byY}[1]{{\color{BYellow}#1}}",
    r"\newcommand{\byB}[1]{{\color{BBlue}#1}}",
    r"\newcommand{\byR}[1]{{\color{BRed}#1}}",
    r"\newcommand{\byK}[1]{{\color{BBlack}#1}}",
    r"\newcommand{\byYt}[1]{{\color{BYellowText}#1}}",   # yellow WORDS in captions (5:1 contrast)
    # the usual letters, pre-coloured
    r"\newcommand{\Ya}{\byY{a}}", r"\newcommand{\Bb}{\byB{b}}", r"\newcommand{\Rc}{\byR{c}}",
    r"\newcommand{\Yp}{\byY{p}}", r"\newcommand{\Bq}{\byB{q}}",
])

def byrne_tex_template(font: str | None = None):
    """Manim TexTemplate with the Byrne colours and a serif text face.

    font: 'librecaslon' (Caslon, as in the storyboard; in TeX Live's fonts-extra),
          'mathpazo' (Palatino, nearly always present), or None to pick the first available.
    """
    from manim import TexTemplate
    if font is None:
        font = "librecaslon" if has_latex_package("librecaslon") else ("mathpazo" if has_latex_package("mathpazo") else "")
    tpl = TexTemplate()
    pre = BYRNE_LATEX_PREAMBLE
    if font == "librecaslon":
        pre += "\n\\usepackage[T1]{fontenc}\n\\usepackage{librecaslon}"
    elif font:
        pre += f"\n\\usepackage{{{font}}}"
    tpl.add_to_preamble(pre)
    return tpl

# ---------------------------------------------------------------------------
# 5. Rules (plain Python): use these to keep every figure consistent
# ---------------------------------------------------------------------------
BYRNE_UNIT = [1.0]   # scene length of one unit of the 3-4-5 triangle; change with set_byrne_unit()

def set_byrne_unit(unit: float) -> None:
    """Tell the rule checks how long 1 unit is in your scene (e.g. 0.62 if the 3-4-5 triangle is drawn at 0.62)."""
    BYRNE_UNIT[0] = float(unit)

def side_color_for_length(length: float, unit: float | None = None, tol: float = 1e-4) -> str:
    """Colour of a side of the 3-4-5 triangle by its length in units (3 yellow, 4 blue, 5 red)."""
    length = length / (unit or BYRNE_UNIT[0])
    for letter, L in SIDE_LENGTH.items():
        if abs(length - L) < tol:
            return SIDE_COLOR[letter]
    raise ValueError(f"no Byrne side colour for length {length} (rule: 3 yellow, 4 blue, 5 red)")

def square_color_for_side(length: float, unit: float | None = None, tol: float = 1e-4) -> str:
    """Colour of the square on a side of the 3-4-5 triangle, by side in units (3 black, 4 red, 5 blue)."""
    length = length / (unit or BYRNE_UNIT[0])
    for L, col in SQUARE_ON_LENGTH.items():
        if abs(length - L) < tol:
            return col
    raise ValueError(f"no Byrne square colour for side {length} (rule: 3 black, 4 red, 5 blue)")

def check_side(color: str, length: float, unit: float | None = None) -> None:
    want = side_color_for_length(length, unit)
    if want != color:
        raise AssertionError(f"side of length {length} is {color}, should be {want}")

def check_square(color: str, side: float, unit: float | None = None) -> None:
    want = square_color_for_side(side, unit)
    if want != color:
        raise AssertionError(f"square on side {side} is {color}, should be {want}")

def check_face(name: str, color: str) -> None:
    if FACE_COLOR[name] != color:
        raise AssertionError(f"face {name} is {color}, should be {FACE_COLOR[name]}")

# ---------------------------------------------------------------------------
# 6. Manim helpers
# ---------------------------------------------------------------------------
try:
    import numpy as np
    from manim import (DashedLine, Line, Polygon, Square, Rectangle, Sector, Tex, MathTex, Text,
                       VGroup, VMobject, config, DOWN, ORIGIN, PI)
    MANIM_AVAILABLE = True
except Exception:  # manim not installed: palette, roles and rules still work
    MANIM_AVAILABLE = False

def _need_manim():
    if not MANIM_AVAILABLE:
        raise ImportError("This helper needs Manim Community (pip install manim).")

def _p3(p):
    p = list(p)
    return np.array(p + [0.0] * (3 - len(p)), dtype=float)

def apply_byrne_config(frame_rate: int | None = None) -> None:
    """Page-white background; call once at the top of your scene file."""
    _need_manim()
    config.background_color = BYRNE_BG
    if frame_rate:
        config.frame_rate = frame_rate

def byrne_side(p, q, letter: str | None = None, color: str | None = None, width: float | None = None):
    """A side of the triangle. Give letter 'a'|'b'|'c', or a colour; with neither, the colour comes from its length."""
    _need_manim()
    p, q = _p3(p), _p3(q)
    col = color or (SIDE_COLOR[letter] if letter else side_color_for_length(float(np.linalg.norm(q - p))))
    return Line(p, q, color=col, stroke_width=width or STROKE["side"])

def byrne_dotted(p, q, kind: str = "black_dotted", color: str | None = None, width: float | None = None):
    """Dotted line: 'black_dotted' (perpendicular), 'red_dotted' (edge of c^2), 'blue_dotted', 'outline'."""
    _need_manim()
    dash_length, ratio = DASH[kind]
    col = color or {"black_dotted": BYRNE_BLACK, "red_dotted": BYRNE_RED, "blue_dotted": BYRNE_BLUE}.get(kind, BYRNE_INK)
    return DashedLine(_p3(p), _p3(q), color=col, dash_length=dash_length, dashed_ratio=ratio,
                      stroke_width=width or STROKE["edge"])

def byrne_triangle(A, B, C, letters=("a", "b", "c")):
    """Triangle as three coloured sides: BA = a (yellow), CA = b (blue), BC = c (red) by default.
    Pass letters=None to colour each side from its length (3/4/5)."""
    _need_manim()
    if letters is None:
        return VGroup(byrne_side(A, B), byrne_side(A, C), byrne_side(B, C))
    la, lb, lc = letters
    return VGroup(byrne_side(B, A, la), byrne_side(C, A, lb), byrne_side(B, C, lc))

def byrne_square_on(p, q, outward=None, color: str | None = None, opacity: float = 1.0):
    """Filled square built on segment pq, on the side away from point `outward` (or to the left of p->q).
    Colour from the rule (side 3 black, 4 red, 5 blue) unless given."""
    _need_manim()
    p, q = _p3(p), _p3(q)
    v = q - p
    n = np.array([-v[1], v[0], 0.0])
    if outward is not None and np.dot(n, ((p + q) / 2) - _p3(outward)) < 0:
        n = -n
    col = color or square_color_for_side(float(np.linalg.norm(v)))
    return Polygon(p, q, q + n, p + n, color=col, fill_color=col, fill_opacity=opacity, stroke_width=0)

def byrne_rect(corners, which: str, opacity: float = 1.0):
    """p (yellow) or q (blue) rectangle from four corners."""
    _need_manim()
    col = RECT_COLOR[which]
    return Polygon(*[_p3(c) for c in corners], color=col, fill_color=col, fill_opacity=opacity, stroke_width=0)

def byrne_pale_triangle(P, Q, R, label: str | None = None):
    """A moving triangle: pale fill, each edge coloured by its length (3 yellow, 4 blue, 5 red)."""
    _need_manim()
    pts = [_p3(P), _p3(Q), _p3(R)]
    body = Polygon(*pts, color=BYRNE_PALE, fill_color=BYRNE_PALE, fill_opacity=1, stroke_width=0)
    edges = VGroup(*[Line(pts[i], pts[(i + 1) % 3], stroke_width=STROKE["edge"],
                          color=side_color_for_length(float(np.linalg.norm(pts[(i + 1) % 3] - pts[i]))))
                     for i in range(3)])
    g = VGroup(body, edges)
    if label:
        g.add(byrne_text(label, size=22, color=BYRNE_MUTED).move_to(sum(pts) / 3))
    return g

def byrne_glyph_side(letter: str, unit: float = 0.12, width: float | None = None):
    """A side used as a word in a glyph sentence: length 3/4/5 x unit, so the 3:4:5 ratio holds everywhere."""
    _need_manim()
    L = SIDE_LENGTH[letter] * unit
    return Line(ORIGIN, [L, 0, 0], color=SIDE_COLOR[letter], stroke_width=width or STROKE["glyph"])

def byrne_glyph_square(letter: str, unit: float = 0.06):
    """A square used as a word: side 3/4/5 x unit (areas 9:16:25), coloured black/red/blue."""
    _need_manim()
    s = SIDE_LENGTH[letter] * unit
    col = SQUARE_COLOR[letter]
    return Square(side_length=s, color=col, fill_color=col, fill_opacity=1, stroke_width=0)

def byrne_wedge(center, start_deg: float, angle_deg: float, radius: float = 0.35, color: str = BYRNE_YELLOW):
    """Filled angle mark (Byrne's quarter-discs); yellow for right angles by default."""
    _need_manim()
    return Sector(radius=radius, start_angle=math.radians(start_deg), angle=math.radians(angle_deg),
                  color=color, fill_color=color, fill_opacity=1, stroke_width=0).shift(_p3(center))

def byrne_tick(size: float = 0.35):
    _need_manim()
    return VMobject(color=MARK_COLOR["right"], stroke_width=8).set_points_as_corners(
        [[-size, 0, 0], [-size * 0.35, -size * 0.7, 0], [size, size * 0.8, 0]])

def byrne_cross(size: float = 0.3):
    _need_manim()
    return VGroup(Line([-size, -size, 0], [size, size, 0]), Line([-size, size, 0], [size, -size, 0])).set_stroke(
        MARK_COLOR["wrong"], 8)

def ghost(mob, opacity: float = GHOST_OPACITY):
    """Dim part of a figure (keeps its colour, lowers its opacity)."""
    _need_manim()
    return mob.set_opacity(opacity)

def byrne_text(s: str, size: float = 30, color: str = BYRNE_INK, italic: bool = True):
    """Pango text in Libre Caslon Text (install the font; falls back to the system serif)."""
    _need_manim()
    return Text(s, font=FONT_SERIF, font_size=size, color=color, slant="ITALIC" if italic else "NORMAL")

def byrne_mathtex(*tex: str, size: float = 40, **kw):
    """MathTex with Byrne colours available (\\Ya, \\Bb, \\Rc, \\Yp, \\Bq, \\byR{...} etc.)."""
    _need_manim()
    m = MathTex(*tex, tex_template=byrne_tex_template(), font_size=size, color=BYRNE_INK, **kw)
    return m

def caption(tex: str, width: float = 12.6, size: float = CAPTION_FONT_SIZE, buff: float = 0.35):
    """Caption band: the whole step in words plus its equation, italic, bottom edge, never over the figure.
    Use $...$ for maths and the colour macros, e.g.
    caption(r"So the red square equals the blue rectangle: $\\Bb^2=\\Rc\\,\\Bq=16$.")"""
    _need_manim()
    t = Tex(r"\itshape " + tex, tex_template=byrne_tex_template(), font_size=size, color=BYRNE_INK,
            tex_environment=f"minipage}}{{{width * 0.85:.2f}in")
    if t.width > width:
        t.scale_to_fit_width(width)
    return t.to_edge(DOWN, buff=buff)


# ===========================================================================
# EXTENSION: series settings, plane geometry, Euclid's constructions,
# general shapes, glyph equations and the standard film cards.
# Everything in sections 7-9 is plain Python (no Manim needed), so verify.py
# and the storyboard generators can use exactly the same points as the films.
# ===========================================================================

# ---------------------------------------------------------------------------
# 7. Series settings: one place for what must match across all films
# ---------------------------------------------------------------------------
BYRNE_YELLOW_TEXT = "#8F6600"   # ochre for yellow TEXT (5.0:1 on page white; chrome yellow is 1.8:1)

SERIES = {
    "frame_rate": 60,
    "pixel_width": 1920,
    "pixel_height": 1080,
    "labels": False,            # Byrne's figures carry no letters; True shows small muted A, B, C
    "label_color": BYRNE_MUTED,
    "label_size": 22,
    "font": FONT_SERIF,
    "point_dots": False,        # draw small dots at named points
    # frame order every proposition follows
    "frame_order": ("title", "statement", "wrong_turns", "scorecard", "proof", "check", "ending"),
    "hold": 5.0,                # seconds every step stays on screen after its animation (the viewing rule)
    "wrong_turns": 3,
    "ending": "Q.E.D.",         # every film, theorems and problems alike (Byrne's usage)           # how many wrong turns follow the statement
    # length targets (seconds) by tier
    "tier_seconds": {"flagship": (150, 240), "standard": (75, 120), "short": (30, 60)},
}

def series_config(final: bool = True) -> None:
    """Apply the series render settings. Call it ONCE AT MODULE LEVEL, right after the imports:

        from Oliver_Byrne_theme import *
        series_config()                 # final films: 1080p, 60 fps, page-white background
        # series_config(final=False)    # quick previews: background only, -ql/-qm decide size and fps
        # or keep series_config() and run:  BYRNE_PREVIEW=1 manim -ql film.py Scene

    Do NOT call it inside construct(): by then Manim has opened the video at the
    command-line frame rate, and changing it there plays the film back too slowly."""
    _need_manim()
    import os
    config.background_color = BYRNE_BG
    if os.environ.get("BYRNE_PREVIEW"):     # BYRNE_PREVIEW=1 manim -ql ...  -> quick preview, CLI size/fps
        final = False
    if final:
        config.frame_rate = SERIES["frame_rate"]
        config.pixel_width = SERIES["pixel_width"]
        config.pixel_height = SERIES["pixel_height"]

def hold_time(seconds: float | None = None) -> float:
    """The viewing hold: SERIES['hold'] (5 s) unless a different time is given for one step."""
    return float(SERIES["hold"] if seconds is None else seconds)

def byrne_hold(scene, seconds: float | None = None) -> None:
    """Series rule: after every step, keep the frame still for SERIES['hold'] seconds (5 s)
    so the viewer can read it. Call it after each step's self.play(...):

        self.play(Create(circle), FadeIn(caption(...)))
        byrne_hold(self)                 # 5 s
        byrne_hold(self, 8)              # a longer hold for one dense frame
    """
    scene.wait(hold_time(seconds))

def ending_for(kind: str = "theorem") -> str:
    """Closing words of every film: Q.E.D., as Byrne prints it, for theorems AND problems.
    (Euclid himself ends a problem with Q.E.F.; the series follows Byrne. Change SERIES['ending'] to alter.)"""
    if kind.lower() not in ("problem", "construction", "theorem"):
        raise ValueError("kind must be 'problem' or 'theorem'")
    return SERIES["ending"]

def film_filename(book: str, prop: int, name: str, ext: str = "mp4") -> str:
    """Standard file name, e.g. film_filename('I', 5, 'Bridge of Asses') -> 'I.5 Bridge of Asses.mp4'.
    Only letters, digits, spaces and . _ - survive, so links never break."""
    clean = "".join(ch for ch in name.replace("&", "and") if ch.isalnum() or ch in " ._-")
    clean = " ".join(clean.split())
    return f"{book}.{prop} {clean}.{ext}"


# ---------------------------------------------------------------------------
# 8. Plane geometry (plain Python; points are (x, y) tuples)
# ---------------------------------------------------------------------------
EPS = 1e-9

class ConstructionError(ValueError):
    """Raised when a construction step is impossible, e.g. two circles that never meet
    (Euclid's own unstated assumption in I.1 and I.22)."""

def P(x: float, y: float) -> tuple:
    return (float(x), float(y))

def _xy(p):
    return (float(p[0]), float(p[1]))

def vadd(p, q):  return (p[0] + q[0], p[1] + q[1])
def vsub(p, q):  return (p[0] - q[0], p[1] - q[1])
def vscale(p, k): return (p[0] * k, p[1] * k)
def dot(p, q):   return p[0] * q[0] + p[1] * q[1]
def cross(p, q): return p[0] * q[1] - p[1] * q[0]
def norm(p):     return math.hypot(p[0], p[1])
def dist(p, q):  return norm(vsub(p, q))
def unit(p):
    n = norm(p)
    if n < EPS:
        raise ConstructionError("zero-length direction")
    return (p[0] / n, p[1] / n)
def midpoint(p, q): return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
def lerp(p, q, t):  return (p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t)

def rotate(p, center, deg: float):
    """Rotate p about center by deg (counter-clockwise)."""
    a = math.radians(deg)
    x, y = vsub(p, center)
    return (center[0] + x * math.cos(a) - y * math.sin(a), center[1] + x * math.sin(a) + y * math.cos(a))

def direction_deg(p, q) -> float:
    """Direction of p->q in degrees, in [0, 360)."""
    return math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])) % 360

def angle_deg(a, v, b) -> float:
    """The angle a-v-b in degrees, 0..180 (Euclid's angles are never reflex)."""
    u, w = unit(vsub(a, v)), unit(vsub(b, v))
    return math.degrees(math.atan2(abs(cross(u, w)), dot(u, w)))

def side_of(p, a, b) -> int:
    """+1 if p is left of the directed line a->b, -1 if right, 0 if on it."""
    c = cross(vsub(b, a), vsub(p, a))
    return 0 if abs(c) < 1e-9 * max(1.0, dist(a, b)) else (1 if c > 0 else -1)

def foot(p, a, b):
    """Foot of the perpendicular from p to line ab."""
    d = vsub(b, a)
    t = dot(vsub(p, a), d) / dot(d, d)
    return lerp(a, b, t)

def reflect(p, a, b):
    f = foot(p, a, b)
    return (2 * f[0] - p[0], 2 * f[1] - p[1])

def produce(a, b, length: float):
    """Extend ab beyond b by `length` (Post. 2)."""
    return vadd(b, vscale(unit(vsub(b, a)), length))

def on_ray(v, through, length: float):
    """The point at `length` from v along the ray v->through."""
    return vadd(v, vscale(unit(vsub(through, v)), length))

def circle_circle(c1, r1: float, c2, r2: float) -> list:
    """Meeting points of two circles: [] , [p] (touching) or [p, q], q left of c1->c2 first."""
    d = dist(c1, c2)
    if d < EPS or d > r1 + r2 + EPS or d < abs(r1 - r2) - EPS:
        return []
    a = (r1 * r1 - r2 * r2 + d * d) / (2 * d)
    h2 = r1 * r1 - a * a
    m = lerp(c1, c2, a / d)
    if h2 <= EPS:
        return [m]
    h = math.sqrt(h2)
    n = (-(c2[1] - c1[1]) / d, (c2[0] - c1[0]) / d)       # left normal of c1->c2
    return [vadd(m, vscale(n, h)), vsub(m, vscale(n, h))]

def line_circle(a, b, c, r: float) -> list:
    """Meeting points of LINE ab (not just the segment) with a circle, ordered along a->b."""
    d = vsub(b, a)
    f = vsub(a, c)
    A, B, C = dot(d, d), 2 * dot(f, d), dot(f, f) - r * r
    disc = B * B - 4 * A * C
    if disc < -EPS:
        return []
    disc = max(disc, 0.0)
    s = math.sqrt(disc)
    ts = sorted({(-B - s) / (2 * A), (-B + s) / (2 * A)})
    return [lerp(a, b, t) for t in ts]

def line_line(a, b, c, d):
    """Meeting point of lines ab and cd, or None if parallel."""
    r, s = vsub(b, a), vsub(d, c)
    den = cross(r, s)
    if abs(den) < EPS:
        return None
    t = cross(vsub(c, a), s) / den
    return lerp(a, b, t)

def near(p, q, tol: float = 1e-6) -> bool:
    return dist(p, q) < tol

def pick(points: list, rule):
    """Choose one of several meeting points.
    rule: 'first' | 'last' | ('left', a, b) | ('right', a, b) | ('near', p) | ('far', p)
          | ('not', p)  (the one that is not p, e.g. the second meeting of a circle and a line)."""
    if not points:
        raise ConstructionError("nothing to pick: the lines or circles do not meet")
    if rule == "first":
        return points[0]
    if rule == "last":
        return points[-1]
    kind = rule[0]
    if kind in ("left", "right"):
        want = 1 if kind == "left" else -1
        ok = [p for p in points if side_of(p, rule[1], rule[2]) == want]
        if not ok:
            raise ConstructionError(f"no meeting point on the {kind} of the line")
        return ok[0]
    if kind == "near":
        return min(points, key=lambda p: dist(p, rule[1]))
    if kind == "far":
        return max(points, key=lambda p: dist(p, rule[1]))
    if kind == "not":
        ok = [p for p in points if not near(p, rule[1])]
        if not ok:
            raise ConstructionError("only the excluded point is there")
        return ok[0]
    raise ValueError(f"unknown pick rule {rule!r}")


# ---------------------------------------------------------------------------
# 9. Construction recorder: Euclid's steps, with citations, checks and colours
# ---------------------------------------------------------------------------
class Step:
    """One recorded step. kind: 'point' | 'segment' | 'circle' | 'meet'."""
    __slots__ = ("kind", "names", "cite", "color", "note", "group", "dashed")

    def __init__(self, kind, names, cite="", color=None, note="", group=None, dashed=False):
        self.kind, self.names, self.cite, self.color = kind, tuple(names), cite, color
        self.note, self.group, self.dashed = note, group, dashed

    def __repr__(self):
        return f"Step({self.kind} {'-'.join(self.names)} [{self.cite}]{' ' + self.note if self.note else ''})"


class Construction:
    """Record a ruler-and-compass construction the way Euclid writes it.

        con = Construction("I.1")
        con.point("A", (0, 0)); con.point("B", (4, 0))
        con.equilateral("A", "B", "C", detail="full")   # circles, meeting point, joins
        con.points["C"]                                   # (2.0, 3.464...)
        con.checks()                                      # every claim, as (text, passed)

    Every step keeps its citation (Post. 1-3, I.1, I.9, ...), so the same object feeds
    the film, the storyboard captions and verify.py.

    detail='full' records the sub-steps (circles, meetings, joins), for the proposition itself.
    detail='cite' records only the result with its citation, the way later propositions
    simply say "by I.1".
    """

    def __init__(self, name: str = ""):
        self.name = name
        self.points: dict = {}
        self.circles: dict = {}          # key -> (centre name, radius)
        self.steps: list = []
        self._checks: list = []
        self._group = None

    # -- basic records -----------------------------------------------------
    def __getitem__(self, name):
        return self.points[name]

    def point(self, name: str, xy, cite: str = "given", note: str = ""):
        self.points[name] = _xy(xy)
        self.steps.append(Step("point", [name], cite, note=note, group=self._group))
        return self.points[name]

    def join(self, p: str, q: str, color: str | None = None, cite: str = "Post. 1", dashed: bool = False, note: str = ""):
        """Draw the straight line pq (Post. 1)."""
        self._need(p, q)
        self.steps.append(Step("segment", [p, q], cite, color, note, self._group, dashed))
        return self

    def produce(self, a: str, b: str, name: str, length: float | None = None, through: str | None = None,
                color: str | None = None, cite: str = "Post. 2", draw: bool = True):
        """Extend ab beyond b to a new point `name`, by `length` or until it is as long as b->through."""
        self._need(a, b)
        L = length if length is not None else dist(self[b], self[through])
        self.points[name] = produce(self[a], self[b], L)
        self.steps.append(Step("point", [name], cite, note=f"{a}{b} produced", group=self._group))
        if draw:
            self.steps.append(Step("segment", [b, name], cite, color, "", self._group))
        return self.points[name]

    def circle(self, centre: str, through: str, key: str | None = None, color: str | None = None,
               cite: str = "Post. 3", dashed: bool = True, radius_from: tuple | None = None):
        """Circle with centre `centre` through point `through` (Post. 3).
        radius_from=('X','Y') uses the length XY instead (only after I.2/I.3 make that legitimate)."""
        self._need(centre)
        r = dist(self[radius_from[0]], self[radius_from[1]]) if radius_from else dist(self[centre], self[through])
        key = key or f"circle {centre}{through}"
        self.circles[key] = (centre, r, through)
        self.steps.append(Step("circle", [centre, through], cite, color, key, self._group, dashed))
        return key

    def meet_circles(self, k1: str, k2: str, name: str, rule=("left", None, None), cite: str = "",
                     note: str = "the circles meet (Euclid assumes this)"):
        c1, r1, _ = self.circles[k1]
        c2, r2, _ = self.circles[k2]
        pts = circle_circle(self[c1], r1, self[c2], r2)
        if not pts:
            raise ConstructionError(f"{k1} and {k2} do not meet: {self.name or 'this construction'} fails here")
        if isinstance(rule, tuple) and rule[0] in ("left", "right") and rule[1] is None:
            rule = (rule[0], self[c1], self[c2])
        self.points[name] = pick(pts, rule)
        self.steps.append(Step("meet", [name], cite, note=note, group=self._group))
        return self.points[name]

    def meet_line_circle(self, a: str, b: str, k: str, name: str, rule="last", cite: str = "", note: str = ""):
        c, r, _ = self.circles[k]
        pts = line_circle(self[a], self[b], self[c], r)
        self.points[name] = pick(pts, self._rule(rule))
        self.steps.append(Step("meet", [name], cite, note=note, group=self._group))
        return self.points[name]

    def meet_lines(self, a: str, b: str, c: str, d: str, name: str, cite: str = "", note: str = ""):
        x = line_line(self[a], self[b], self[c], self[d])
        if x is None:
            raise ConstructionError(f"{a}{b} and {c}{d} are parallel: they never meet")
        self.points[name] = x
        self.steps.append(Step("meet", [name], cite, note=note, group=self._group))
        return x

    # -- Euclid's Book I problems as reusable steps -------------------------
    def equilateral(self, a: str, b: str, apex: str, side: str = "left", detail: str = "cite",
                    colors: tuple = (None, None, None)):
        """I.1: equilateral triangle on ab, apex on the given side of a->b."""
        with self._as("I.1", detail):
            if detail == "full":
                k1 = self.circle(a, b, key=f"circle {a}{b}", cite="Post. 3")
                k2 = self.circle(b, a, key=f"circle {b}{a}", cite="Post. 3")
                self.meet_circles(k1, k2, apex, rule=(side, self[a], self[b]))
            else:
                self.point(apex, rotate(self[b], self[a], 60 if side == "left" else -60), cite="I.1")
            self.join(a, apex, colors[0]); self.join(b, apex, colors[1])
        self.check(f"{a}{apex} = {b}{apex} = {a}{b} (I.1)",
                   abs(dist(self[a], self[apex]) - dist(self[a], self[b])) < 1e-6
                   and abs(dist(self[b], self[apex]) - dist(self[a], self[b])) < 1e-6)
        return self[apex]

    def place_length(self, at: str, x: str, y: str, name: str, toward: str | None = None, detail: str = "cite"):
        """I.2: at point `at`, a straight line equal to xy (drawn toward `toward`, or along x->y if not given)."""
        L = dist(self[x], self[y])
        with self._as("I.2", detail):
            if detail == "full":
                # Euclid's collapsing-compass construction
                d = f"_{name}D"
                self.equilateral(at, x, d, detail="cite")
                self.circle(x, y, key=f"circle {x}{y}")
                e = f"_{name}E"
                self.produce(d, x, e, length=L, draw=True)
                self.circle(d, e, key=f"circle {d}{e}")
                self.produce(d, at, name, length=dist(self[d], self[e]) - dist(self[d], self[at]))
            else:
                direction = vsub(self[toward], self[at]) if toward else vsub(self[y], self[x])
                self.point(name, vadd(self[at], vscale(unit(direction), L)), cite="I.2")
                self.join(at, name)
        self.check(f"{at}{name} = {x}{y} (I.2)", abs(dist(self[at], self[name]) - L) < 1e-6)
        return self[name]

    def cut_off(self, a: str, b: str, x: str, y: str, name: str, detail: str = "cite"):
        """I.3: from the longer line ab, cut off a{name} equal to the shorter xy."""
        L = dist(self[x], self[y])
        if L > dist(self[a], self[b]) + 1e-9:
            raise ConstructionError(f"I.3 needs {x}{y} shorter than {a}{b}")
        with self._as("I.3", detail):
            if detail == "full":
                k = self.circle(a, b, key=f"circle {a}={x}{y}", radius_from=(x, y))
                self.meet_line_circle(a, b, k, name, rule=("near", self[b]))
            else:
                self.point(name, on_ray(self[a], self[b], L), cite="I.3")
        self.check(f"{a}{name} = {x}{y} (I.3)", abs(dist(self[a], self[name]) - L) < 1e-6)
        return self[name]

    def bisect_angle(self, a: str, v: str, b: str, name: str, detail: str = "cite"):
        """I.9: a point `name` on the bisector of angle a-v-b."""
        with self._as("I.9", detail):
            r = min(dist(self[v], self[a]), dist(self[v], self[b]))
            if detail == "full":
                d, e = f"_{name}D", f"_{name}E"
                self.point(d, on_ray(self[v], self[a], r), cite="I.3")
                self.point(e, on_ray(self[v], self[b], r), cite="I.3")
                self.join(d, e, dashed=True)
                far = side_of(self[v], self[d], self[e])
                self.equilateral(d, e, name, side="left" if far < 0 else "right", detail="cite")
            else:
                u = unit(vadd(unit(vsub(self[a], self[v])), unit(vsub(self[b], self[v]))))
                self.point(name, vadd(self[v], vscale(u, r)), cite="I.9")
            self.join(v, name)
        self.check(f"angle {a}{v}{name} = angle {name}{v}{b} (I.9)",
                   abs(angle_deg(self[a], self[v], self[name]) - angle_deg(self[name], self[v], self[b])) < 1e-6)
        return self[name]

    def bisect_segment(self, a: str, b: str, name: str, detail: str = "cite"):
        """I.10: the midpoint of ab."""
        with self._as("I.10", detail):
            if detail == "full":
                c = f"_{name}C"
                self.equilateral(a, b, c, detail="cite")
                self.bisect_angle(a, c, b, f"_{name}F", detail="cite")
                self.meet_lines(c, f"_{name}F", a, b, name, cite="I.10")
            else:
                self.point(name, midpoint(self[a], self[b]), cite="I.10")
        self.check(f"{a}{name} = {name}{b} (I.10)", abs(dist(self[a], self[name]) - dist(self[name], self[b])) < 1e-6)
        return self[name]

    def perpendicular_at(self, a: str, b: str, p: str, name: str, side: str = "left", detail: str = "cite",
                         length: float | None = None):
        """I.11: from point p on line ab, a perpendicular p{name} on the given side of a->b."""
        L = length or dist(self[a], self[b]) / 2
        with self._as("I.11", detail):
            if detail == "full":
                r = min(dist(self[p], self[a]), dist(self[p], self[b])) * 0.6
                d, e = f"_{name}D", f"_{name}E"
                self.point(d, on_ray(self[p], self[a], r), cite="I.3")
                self.point(e, on_ray(self[p], self[b], r), cite="I.3")
                # apex on the wanted side of a->b; the side flips if d->e runs against a->b
                same = dot(vsub(self[e], self[d]), vsub(self[b], self[a])) > 0
                s = side if same else ("right" if side == "left" else "left")
                self.equilateral(d, e, name, side=s, detail="cite")
            else:
                n = unit(vsub(self[b], self[a]))
                n = (-n[1], n[0]) if side == "left" else (n[1], -n[0])
                self.point(name, vadd(self[p], vscale(n, L)), cite="I.11")
            self.join(p, name)
        self.check(f"{p}{name} ⟂ {a}{b} (I.11)",
                   abs(dot(unit(vsub(self[name], self[p])), unit(vsub(self[b], self[a])))) < 1e-6)
        return self[name]

    def perpendicular_from(self, p: str, a: str, b: str, name: str, detail: str = "cite"):
        """I.12: drop a perpendicular from p (off the line) to line ab; `name` is its foot."""
        if side_of(self[p], self[a], self[b]) == 0:
            raise ConstructionError("I.12 needs the point off the line (use I.11 on the line)")
        with self._as("I.12", detail):
            if detail == "full":
                # a point on the far side, a circle through it, then bisect the chord
                n = unit(vsub(self[b], self[a]))
                s = side_of(self[p], self[a], self[b])
                off = (n[1], -n[0]) if s > 0 else (-n[1], n[0])
                z = f"_{name}D"
                self.point(z, vadd(foot(self[p], self[a], self[b]), vscale(off, dist(self[p], self[a]) * 0.5 + 0.5)))
                k = self.circle(p, z, key=f"circle {p}{z}")
                pts = line_circle(self[a], self[b], self[p], self.circles[k][1])
                g, e = f"_{name}G", f"_{name}E"
                self.point(g, pts[0], cite="meet"); self.point(e, pts[-1], cite="meet")
                self.bisect_segment(g, e, name, detail="cite")
            else:
                self.point(name, foot(self[p], self[a], self[b]), cite="I.12")
            self.join(p, name)
        self.check(f"{p}{name} ⟂ {a}{b} (I.12)",
                   abs(dot(unit(vsub(self[name], self[p])), unit(vsub(self[b], self[a])))) < 1e-6)
        return self[name]

    def copy_angle(self, a: str, v: str, b: str, at: str, along: str, name: str, side: str = "left",
                   detail: str = "cite"):
        """I.23: at point `at`, on the line at->along, an angle equal to a-v-b, its new arm through `name`."""
        ang = angle_deg(self[a], self[v], self[b])
        L = dist(self[v], self[a])
        with self._as("I.23", detail):
            self.point(name, rotate(on_ray(self[at], self[along], L), self[at], ang if side == "left" else -ang),
                       cite="I.23" if detail == "cite" else "I.22")
            self.join(at, name)
        self.check(f"angle {along}{at}{name} = angle {a}{v}{b} (I.23)",
                   abs(angle_deg(self[along], self[at], self[name]) - ang) < 1e-6)
        return self[name]

    def parallel_through(self, p: str, a: str, b: str, name: str, length: float | None = None, detail: str = "cite"):
        """I.31: through p, a line p{name} parallel to ab (same direction as a->b)."""
        L = length or dist(self[a], self[b])
        with self._as("I.31", detail):
            self.point(name, vadd(self[p], vscale(unit(vsub(self[b], self[a])), L)), cite="I.31")
            self.join(p, name)
        self.check(f"{p}{name} ∥ {a}{b} (I.31)",
                   abs(cross(unit(vsub(self[name], self[p])), unit(vsub(self[b], self[a])))) < 1e-6)
        return self[name]

    # -- checks ---------------------------------------------------------------
    def check(self, text: str, passed: bool):
        self._checks.append((text, bool(passed)))
        return passed

    def equal(self, text: str, x: float, y: float, tol: float = 1e-6):
        return self.check(f"{text}  ({x:.4f} = {y:.4f})", abs(x - y) < tol)

    def checks(self) -> list:
        return list(self._checks)

    def assert_all(self):
        bad = [t for t, ok in self._checks if not ok]
        if bad:
            raise AssertionError(f"{self.name}: failed checks: {bad}")
        return len(self._checks)

    def length(self, p: str, q: str) -> float:
        return dist(self[p], self[q])

    def angle(self, a: str, v: str, b: str) -> float:
        return angle_deg(self[a], self[v], self[b])

    def segments(self) -> list:
        """(p, q, color) for every drawn segment, for check_colour_key()."""
        return [(s.names[0], s.names[1], s.color) for s in self.steps if s.kind == "segment"]

    def describe(self) -> str:
        """Plain-text list of steps with citations (storyboard captions, README)."""
        out = []
        for i, s in enumerate(self.steps, 1):
            nm = "".join(n for n in s.names if not n.startswith("_"))
            out.append(f"{i:2d}. {s.kind:7s} {nm:8s} [{s.cite}] {s.note}".rstrip())
        return "\n".join(out)

    # -- helpers ------------------------------------------------------------
    def _need(self, *names):
        for n in names:
            if n not in self.points:
                raise KeyError(f"point {n!r} is not defined yet")

    def _rule(self, rule):
        if isinstance(rule, tuple) and len(rule) == 2 and isinstance(rule[1], str):
            return (rule[0], self[rule[1]])
        if isinstance(rule, tuple) and len(rule) == 3 and isinstance(rule[1], str):
            return (rule[0], self[rule[1]], self[rule[2]])
        return rule

    class _Group:
        def __init__(self, con, cite, detail):
            self.con, self.cite, self.detail = con, cite, detail
        def __enter__(self):
            self.prev = self.con._group
            self.con._group = self.prev or self.cite
        def __exit__(self, *exc):
            self.con._group = self.prev
            return False

    def _as(self, cite, detail):
        if detail not in ("full", "cite"):
            raise ValueError("detail must be 'full' or 'cite'")
        return Construction._Group(self, cite, detail)


def check_colour_key(segments, points: dict, tol: float = 1e-6) -> None:
    """Byrne's rule inside one figure: one colour = one magnitude.
    segments: [(p, q, colour)] with point names; raises if two lines of the same colour differ in length.
    (Different colours CAN be equal: Byrne often colours two lines apart and then proves them equal.)"""
    by_colour: dict = {}
    for p, q, col in segments:
        if col is None:
            continue
        by_colour.setdefault(col, []).append((p, q, dist(points[p], points[q])))
    for col, items in by_colour.items():
        L0 = items[0][2]
        for p, q, L in items[1:]:
            if abs(L - L0) > tol * max(1.0, L0):
                raise AssertionError(f"colour {col}: {items[0][0]}{items[0][1]} = {L0:.4f} "
                                     f"but {p}{q} = {L:.4f} (one colour must mean one length)")


# ---------------------------------------------------------------------------
# 10. General shapes (Manim): any segment, circle, angle, polygon, label
# ---------------------------------------------------------------------------
def byrne_segment(p, q, color: str = BYRNE_BLACK, width: float | None = None, dashed: bool = False,
                  kind: str = "outline"):
    """A line of any colour and length (byrne_side is for the 3-4-5 key)."""
    _need_manim()
    if dashed:
        dl, ratio = DASH[kind]
        return DashedLine(_p3(p), _p3(q), color=color, dash_length=dl, dashed_ratio=ratio,
                          stroke_width=width or STROKE["edge"])
    return Line(_p3(p), _p3(q), color=color, stroke_width=width or STROKE["side"])

def byrne_circle(centre, radius: float | None = None, through=None, color: str = BYRNE_INK,
                 dashed: bool = True, width: float | None = None):
    """A construction circle. With `through`, it starts at that point, so Create() sweeps like a compass."""
    _need_manim()
    from manim import Arc, DashedVMobject, TAU
    c = _p3(centre)
    if through is not None:
        r = float(np.linalg.norm(_p3(through) - c))
        start = math.atan2(through[1] - centre[1], through[0] - centre[0])
    else:
        r, start = float(radius), 0.0
    arc = Arc(radius=r, start_angle=start, angle=TAU, arc_center=c, color=color,
              stroke_width=width or STROKE["join"])
    if dashed:
        n = max(24, int(r * 18))
        return DashedVMobject(arc, num_dashes=n, dashed_ratio=0.55)
    return arc

def byrne_angle(a, v, b, color: str = BYRNE_RED, radius: float = 0.4, opacity: float = 1.0):
    """Byrne's filled angle wedge for angle a-v-b (always the angle under 180 degrees)."""
    _need_manim()
    s = math.atan2(a[1] - v[1], a[0] - v[0])
    e = math.atan2(b[1] - v[1], b[0] - v[0])
    sweep = (e - s + math.pi) % (2 * math.pi) - math.pi      # signed, in (-pi, pi]
    return Sector(radius=radius, start_angle=s, angle=sweep, color=color, fill_color=color,
                  fill_opacity=opacity, stroke_width=0).shift(_p3(v))

def byrne_right_angle(a, v, b, color: str = BYRNE_YELLOW, radius: float = 0.35):
    """Right angle as Byrne draws it: a quarter disc (checks the angle really is 90 degrees)."""
    if abs(angle_deg(_xy(a), _xy(v), _xy(b)) - 90) > 1e-4:
        raise AssertionError("byrne_right_angle: the angle is not 90 degrees")
    return byrne_angle(a, v, b, color=color, radius=radius)

def byrne_polygon(points, color: str = BYRNE_RED, opacity: float = 1.0, edge: str | None = None):
    """A filled region (triangle, parallelogram, ...): Byrne's solid colour areas."""
    _need_manim()
    return Polygon(*[_p3(p) for p in points], color=edge or color, fill_color=color, fill_opacity=opacity,
                   stroke_width=STROKE["hairline"] if edge else 0)

def byrne_figure_triangle(A, B, C, colors=(BYRNE_RED, BYRNE_YELLOW, BYRNE_BLUE), width: float | None = None):
    """Triangle with sides AB, BC, CA in the given colours (any lengths)."""
    _need_manim()
    return VGroup(byrne_segment(A, B, colors[0], width), byrne_segment(B, C, colors[1], width),
                  byrne_segment(C, A, colors[2], width))

def byrne_label(name: str, at, away_from=None, offset: float = 0.28, force: bool = False):
    """Small muted point letter. Hidden unless SERIES['labels'] is True (or force=True):
    returns an empty VGroup then, so scenes need no if-statements."""
    _need_manim()
    if not (SERIES["labels"] or force):
        return VGroup()
    p = _p3(at)
    if away_from is not None:
        d = p - _p3(away_from)
        n = np.linalg.norm(d)
        d = d / n if n > 1e-9 else np.array([0, 1, 0.0])
    else:
        d = np.array([0, 1, 0.0])
    return Text(name, font=SERIES["font"], font_size=SERIES["label_size"], color=SERIES["label_color"],
                slant="ITALIC").move_to(p + d * offset)


def construction_mobjects(con: Construction, colors: dict | None = None, hide_helpers: bool = True,
                          circle_color: str = BYRNE_MUTED) -> list:
    """Turn a Construction into [(Step, mobject)] in order, ready to animate.
    colors: {'AB': BYRNE_RED, ...} overrides segment colours (either letter order).
    Helper points (names starting with '_') get no label."""
    _need_manim()
    colors = colors or {}
    out = []
    pts = con.points
    centroid = tuple(sum(c) / len(pts) for c in zip(*pts.values())) if pts else (0, 0)
    for s in con.steps:
        if s.kind == "segment":
            p, q = s.names
            col = colors.get(p + q) or colors.get(q + p) or s.color or BYRNE_BLACK
            out.append((s, byrne_segment(pts[p], pts[q], col, dashed=s.dashed)))
        elif s.kind == "circle":
            c, t = s.names
            centre, r, through = con.circles[s.note]
            out.append((s, byrne_circle(pts[c], through=pts[through], color=s.color or circle_color, dashed=s.dashed)
                        if abs(dist(pts[c], pts[through]) - r) < 1e-9 else
                        byrne_circle(pts[c], radius=r, color=s.color or circle_color, dashed=s.dashed)))
        elif s.kind in ("point", "meet"):
            n = s.names[0]
            if hide_helpers and n.startswith("_"):
                continue
            g = VGroup(byrne_label(n, pts[n], away_from=centroid))
            if SERIES["point_dots"]:
                from manim import Dot
                g.add(Dot(_p3(pts[n]), radius=0.04, color=BYRNE_INK))
            if len(g):
                out.append((s, g))
    return out

def play_construction(scene, con: Construction, colors: dict | None = None, step_time: float = 0.8,
                      pause: float | None = None, on_step=None):
    """Animate a Construction step by step: lines and circles draw in, letters fade in.
    After each step the frame holds for SERIES['hold'] seconds (5 s) unless pause= is given.
    on_step(step, mobject) is called after each step (e.g. to update a caption)."""
    pause = hold_time(pause)
    _need_manim()
    from manim import Create, FadeIn
    drawn = VGroup()
    for s, m in construction_mobjects(con, colors):
        anim = FadeIn(m) if s.kind in ("point", "meet") else Create(m)
        scene.play(anim, run_time=step_time)
        drawn.add(m)
        if on_step:
            on_step(s, m)
        if pause:
            scene.wait(pause)
    return drawn


# ---------------------------------------------------------------------------
# 11. Glyph equations for any shape
# ---------------------------------------------------------------------------
def glyph_segment(color: str, length: float = 0.5, dashed: bool = False, width: float | None = None):
    """A coloured line used as a word."""
    _need_manim()
    return byrne_segment((0, 0), (length, 0), color, width or STROKE["glyph"], dashed=dashed)

def glyph_angle(color: str, deg: float = 50, radius: float = 0.3):
    """A coloured wedge used as a word (keep deg close to the real angle so the reader matches them)."""
    _need_manim()
    return Sector(radius=radius, start_angle=0, angle=math.radians(deg), color=color, fill_color=color,
                  fill_opacity=1, stroke_width=0)

def glyph_of(mob, height: float = 0.45):
    """A shrunken copy of any part of the figure, used as a word: the most Byrne-like glyph.
    e.g. glyph_of(red_triangle)  ->  a small red triangle with the same shape."""
    _need_manim()
    g = mob.copy()
    if g.height > 1e-6:
        g.scale_to_fit_height(height)
    if g.width > 1.6 * height * 2:
        g.scale_to_fit_width(1.6 * height * 2)
    return g

_GLYPH_SYMBOLS = {"=": "=", "+": "+", "-": "\u2212", ">": ">", "<": "<", "∴": "\u2234", "therefore": "\u2234",
                  "and": "and", "≠": "\u2260", "(": "(", ")": ")", "×": "\u00d7"}

def glyph_equation(*tokens, buff: float = 0.18, size: float = 40, color: str = BYRNE_INK):
    """Build a Byrne sentence from glyphs and symbols, e.g.
        glyph_equation(glyph_angle(BYRNE_RED, 40), "+", glyph_angle(BYRNE_BLUE, 70), "=", glyph_of(ext_angle))
    Strings become serif symbols (no LaTeX needed)."""
    _need_manim()
    parts = []
    for t in tokens:
        if isinstance(t, str):
            parts.append(Text(_GLYPH_SYMBOLS.get(t, t), font=SERIES["font"], font_size=size, color=color))
        else:
            parts.append(t)
    from manim import RIGHT
    return VGroup(*parts).arrange(RIGHT, buff=buff)


# ---------------------------------------------------------------------------
# 12. Standard film cards (same look in every film)
# ---------------------------------------------------------------------------
def cite_tag(cite: str, size: float = 22):
    """Small muted citation for the top-right corner, e.g. 'I.4' or 'Post. 3'."""
    _need_manim()
    from manim import UR
    return Text(cite, font=SERIES["font"], font_size=size, color=BYRNE_MUTED, slant="ITALIC").to_corner(UR, buff=0.4)

def title_card(book: str, prop: int, name: str, statement: str | None = None, also: str | None = None):
    """Title: 'Book I · Proposition V', the 2-4 word name, optional other name and the enunciation."""
    _need_manim()
    from manim import UP, DOWN
    roman = _roman(prop)
    head = Text(f"Book {book}  \u00b7  Proposition {roman}", font=SERIES["font"], font_size=28, color=BYRNE_MUTED)
    nm = Text(name, font=SERIES["font"], font_size=64, color=BYRNE_INK)
    g = VGroup(head, nm)
    if also:
        g.add(Text(also, font=SERIES["font"], font_size=28, color=BYRNE_RED, slant="ITALIC"))
    if statement:
        g.add(_wrapped(statement, 30, 11.0))
    g.arrange(DOWN, buff=0.35)
    return g.move_to(UP * 0.2)

def wrong_turn_badge(n: int | None = None, of: int | None = None):
    """Red frame border plus 'WRONG TURN 2/3' label: add it to any frame that shows a wrong turn."""
    _need_manim()
    from manim import Rectangle, UL, config as cfg
    border = Rectangle(width=cfg.frame_width - 0.25, height=cfg.frame_height - 0.25, color=BYRNE_RED,
                       stroke_width=6)
    lab = "WRONG TURN" + (f"  {n}/{of}" if n and of else (f"  {n}" if n else ""))
    t = Text(lab, font=SERIES["font"], font_size=24, color=BYRNE_RED, weight="BOLD").to_corner(UL, buff=0.4)
    return VGroup(border, t)

def scorecard(rows, size: float = 28):
    """rows: [(text, ok)] -> ticks and crosses, one per line (the summary after the wrong turns)."""
    _need_manim()
    from manim import RIGHT, DOWN, LEFT
    lines = []
    for text, ok in rows:
        mark = byrne_tick(0.18) if ok else byrne_cross(0.15)
        lines.append(VGroup(mark, Text(text, font=SERIES["font"], font_size=size, color=BYRNE_INK)).arrange(RIGHT, buff=0.3))
    return VGroup(*lines).arrange(DOWN, buff=0.3, aligned_edge=LEFT)

def check_panel(rows, title: str = "Check with small numbers", size: float = 28):
    """rows: [(left, right, ok)] e.g. ('AB = AC', '5.000 = 5.000', True)."""
    _need_manim()
    from manim import RIGHT, DOWN, LEFT
    head = Text(title, font=SERIES["font"], font_size=size + 4, color=BYRNE_INK, slant="ITALIC")
    lines = [head]
    for left, right, ok in rows:
        mark = byrne_tick(0.16) if ok else byrne_cross(0.13)
        lines.append(VGroup(Text(left, font=SERIES["font"], font_size=size, color=BYRNE_INK),
                            Text(right, font=FONT_MONO, font_size=size - 4, color=BYRNE_MUTED), mark)
                     .arrange(RIGHT, buff=0.35))
    return VGroup(*lines).arrange(DOWN, buff=0.28, aligned_edge=LEFT)

def ending_card(kind: str, credits=()):
    """Q.E.D. (SERIES['ending']), then credit lines."""
    _need_manim()
    from manim import DOWN
    big = Text(ending_for(kind), font=SERIES["font"], font_size=72, color=BYRNE_INK, slant="ITALIC")
    g = VGroup(big, *[Text(c, font=SERIES["font"], font_size=22, color=BYRNE_MUTED) for c in credits])
    return g.arrange(DOWN, buff=0.3)

def _roman(n: int) -> str:
    vals = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
            (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s; n -= v
    return out

def _wrapped(text: str, size: float, width: float):
    words, lines, cur = text.split(), [], ""
    per_line = max(20, int(width * 95 / size))
    for w in words:
        if len(cur) + len(w) + 1 > per_line and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        lines.append(cur)
    from manim import DOWN
    return VGroup(*[Text(l, font=SERIES["font"], font_size=size, color=BYRNE_INK, slant="ITALIC") for l in lines]
                  ).arrange(DOWN, buff=0.12)


__all__ += [
    "BYRNE_YELLOW_TEXT", "SERIES", "series_config", "hold_time", "byrne_hold", "ending_for", "film_filename",
    "EPS", "ConstructionError", "P", "vadd", "vsub", "vscale", "dot", "cross", "norm", "dist", "unit",
    "midpoint", "lerp", "rotate", "direction_deg", "angle_deg", "side_of", "foot", "reflect", "produce",
    "on_ray", "circle_circle", "line_circle", "line_line", "near", "pick",
    "Step", "Construction", "check_colour_key",
    "byrne_segment", "byrne_circle", "byrne_angle", "byrne_right_angle", "byrne_polygon",
    "byrne_figure_triangle", "byrne_label", "construction_mobjects", "play_construction",
    "glyph_segment", "glyph_angle", "glyph_of", "glyph_equation",
    "cite_tag", "title_card", "wrong_turn_badge", "scorecard", "check_panel", "ending_card",
]


# ---------------------------------------------------------------------------
# 13. Self-test (plain Python): `python Oliver_Byrne_theme.py`
# ---------------------------------------------------------------------------
def selftest(trials: int = 2000, seed: int = 1) -> int:
    """Run every construction on random figures, both detail levels; returns the number of checks passed."""
    import random
    rnd = random.Random(seed)
    n = 0
    for _ in range(trials):
        A = P(rnd.uniform(-3, 3), rnd.uniform(-2, 2))
        B = vadd(A, P(rnd.uniform(1, 4), rnd.uniform(-2, 2)))
        C = vadd(A, P(rnd.uniform(-2, 3), rnd.uniform(1.5, 3)))
        for detail in ("full", "cite"):
            con = Construction("selftest")
            con.point("A", A); con.point("B", B); con.point("C", C)
            con.equilateral("A", "B", "E", detail=detail)
            con.bisect_angle("B", "A", "C", "F", detail=detail)
            con.bisect_segment("A", "B", "M", detail=detail)
            con.perpendicular_at("A", "B", "M", "N", detail=detail)
            con.perpendicular_from("C", "A", "B", "D", detail=detail)
            con.copy_angle("B", "A", "C", "B", "A", "G", side="right", detail=detail)
            con.parallel_through("C", "A", "B", "H", detail=detail)
            if dist(A, C) < dist(A, B):
                con.cut_off("A", "B", "A", "C", "K", detail=detail)
            con.place_length("C", "A", "B", "L", detail=detail)
            # the right side of a->b really is chosen
            assert side_of(con["E"], A, B) == 1 and side_of(con["N"], A, B) == 1
            n += con.assert_all()
    # Euclid's gap in I.22: circles that never meet must raise, not draw nonsense
    con = Construction("gap")
    con.point("A", (0, 0)); con.point("B", (10, 0)); con.point("X", (1, 0)); con.point("Y", (11, 0))
    k1 = con.circle("A", "X"); k2 = con.circle("B", "Y")
    try:
        con.meet_circles(k1, k2, "Z")
        raise AssertionError("circles that do not meet were not caught")
    except ConstructionError:
        n += 1
    # colour key: one colour, one length
    pts = {"A": (0, 0), "B": (3, 0), "C": (0, 4)}
    check_colour_key([("A", "B", BYRNE_RED), ("A", "C", BYRNE_BLUE)], pts)
    try:
        check_colour_key([("A", "B", BYRNE_RED), ("A", "C", BYRNE_RED)], pts)
        raise AssertionError("colour key did not catch two lengths in one colour")
    except AssertionError as e:
        if "not catch" in str(e):
            raise
        n += 1
    assert ending_for("problem") == "Q.E.D." and ending_for("theorem") == "Q.E.D."
    assert hold_time() == 5.0 and hold_time(8) == 8.0
    assert film_filename("I", 5, "Bridge of Asses") == "I.5 Bridge of Asses.mp4"
    assert film_filename("I", 26, "ASA & AAS: Congruence") == "I.26 ASA and AAS Congruence.mp4"
    return n + 3


# ---------------------------------------------------------------------------
# 14. Demo: `manim -s -qm Oliver_Byrne_theme.py ByrneThemeDemo`
# ---------------------------------------------------------------------------
if MANIM_AVAILABLE:
    from manim import Scene, FadeIn, Create, LEFT, RIGHT, UP

    class ByrneThemeDemo(Scene):
        """Byrne's I.47 figure with the theme: 3-4-5 triangle, three squares, p/q split, a glyph line, a caption."""
        def construct(self):
            apply_byrne_config()
            self.camera.background_color = BYRNE_BG
            s = 0.62
            set_byrne_unit(s)
            B, C, A = np.array([0, 0, 0]), np.array([5, 0, 0]) * s, np.array([1.8, 2.4, 0]) * s
            fig = VGroup()
            sq_a = byrne_square_on(B, A, outward=C)          # black, side 3
            sq_b = byrne_square_on(A, C, outward=B)          # red, side 4
            E, D = C + np.array([0, -5, 0]) * s, B + np.array([0, -5, 0]) * s
            L0, L1 = np.array([A[0], 0, 0]), np.array([A[0], D[1], 0])
            rect_p = byrne_rect([B, L0, L1, D], "p")         # yellow
            rect_q = byrne_rect([L0, C, E, L1], "q")         # blue
            fig.add(sq_a, sq_b, rect_p, rect_q, byrne_dotted(C, E, "red_dotted"), byrne_dotted(A, L1),
                    byrne_triangle(A, B, C))
            fig.move_to(LEFT * 3.2 + UP * 0.55)
            glyphs = VGroup(byrne_glyph_square("b"), MathTex("+", color=BYRNE_INK), byrne_glyph_square("a"),
                            MathTex("=", color=BYRNE_INK), byrne_glyph_square("c")).arrange(RIGHT, buff=0.2)
            eq = byrne_mathtex(r"\Ya^2+\Bb^2=\Rc^2", size=56)
            right = VGroup(byrne_text("Byrne theme", size=40), glyphs, eq).arrange(DOWN, buff=0.5).move_to(RIGHT * 3.4 + UP * 1.0)
            cap = caption(r"The black and red squares fill the blue square on red: "
                          r"$\Ya^2+\Bb^2=\Rc\,\Yp+\Rc\,\Bq=\Rc^2$, that is $9+16=25$.")
            self.add(fig, right, cap)

# ---------------------------------------------------------------------------
# 15. Demo of the extension: `manim -qm Oliver_Byrne_theme.py ByrneConstructionDemo`
#     (stills: add -s; each part is its own scene method so you can copy it)
# ---------------------------------------------------------------------------
if MANIM_AVAILABLE:
    from manim import Write as _Write, FadeOut as _FadeOut, Create as _Create, Transform as _Transform

    class ByrneConstructionDemo(Scene):
        """I.1 with the construction recorder: compass circles sweep, the apex is found,
        a wrong turn, the glyph equation, a small-number check and Q.E.D."""
        def construct(self):
            self.camera.background_color = BYRNE_BG   # series_config() belongs at module level
            # 1. title
            t = title_card("I", 1, "Equilateral Triangle",
                           "On a given finite straight line to describe an equilateral triangle.")
            self.play(FadeIn(t)); self.wait(1); self.play(_FadeOut(t))

            # 2. the construction, recorded once (same points verify.py would check)
            con = Construction("I.1")
            con.point("A", (-1.25, -0.35)); con.point("B", (1.25, -0.35))
            con.join("A", "B", BYRNE_BLUE, cite="given")
            con.equilateral("A", "B", "C", detail="full", colors=(BYRNE_YELLOW, BYRNE_RED))
            con.assert_all()
            colors = {"AB": BYRNE_BLUE, "AC": BYRNE_YELLOW, "BC": BYRNE_RED}
            check_colour_key([(p, q, colors.get(p + q, c)) for p, q, c in con.segments()], con.points)

            fig = VGroup()
            tag = cite_tag("Post. 1")
            self.add(tag)
            def on_step(step, mob):
                fig.add(mob)
                self.remove(self._tag); self._tag = cite_tag(step.cite or step.group or ""); self.add(self._tag)
            self._tag = tag
            play_construction(self, con, colors, step_time=0.9, on_step=on_step)

            # 3. a wrong turn: guess the apex height instead of using the circles
            guess = con["A"][0] / 2 + con["B"][0] / 2, con["A"][1] + con.length("A", "B") / 2
            bad = byrne_figure_triangle(con["A"], con["B"], guess,
                                        colors=(BYRNE_BLUE, BYRNE_MUTED, BYRNE_MUTED)).set_opacity(0.8)
            badge = wrong_turn_badge(1, 3)
            note = caption(rf"Guess the height as half of $AB$: the sides come out "
                           rf"{dist(con['A'], guess):.3f}, not {con.length('A', 'B'):.3f}.")
            self.play(fig.animate.set_opacity(0.12))                     # the real figure steps back
            self.play(FadeIn(badge), _Create(bad), FadeIn(note)); self.wait(1.5)
            self.play(_FadeOut(badge), _FadeOut(bad), _FadeOut(note))
            self.play(fig.animate.set_opacity(1))

            # 4. glyph equation built from shrunken copies of the real sides
            A, B, C = con["A"], con["B"], con["C"]
            ga, gb, gc = (glyph_segment(BYRNE_YELLOW), glyph_segment(BYRNE_BLUE), glyph_segment(BYRNE_RED))
            eq = glyph_equation(ga, "=", gb, "=", gc).to_edge(UP, buff=0.6)
            self.play(FadeIn(eq))

            # 5. small-number check panel from the recorder's own checks
            rows = [("AC = AB", f"{con.length('A','C'):.3f} = {con.length('A','B'):.3f}", True),
                    ("BC = AB", f"{con.length('B','C'):.3f} = {con.length('A','B'):.3f}", True),
                    ("angle at C", f"{con.angle('A','C','B'):.1f}\u00b0", abs(con.angle('A','C','B') - 60) < 1e-6)]
            panel = check_panel(rows).scale(0.75).to_edge(RIGHT, buff=0.5).shift(DOWN * 1.2)
            wedge = byrne_angle(A, C, B, BYRNE_RED, radius=0.45).shift(LEFT * 2.6)
            self.play(fig.animate.shift(LEFT * 2.6), eq.animate.shift(LEFT * 2.6))   # make room for the panel
            self.play(FadeIn(panel), FadeIn(wedge)); self.wait(1.5)

            # 6. ending
            end = ending_card("problem", ["Byrne 1847, p. 1", "Proof checked against Joyce's Elements"])
            self.play(*[_FadeOut(m) for m in self.mobjects]); self.play(FadeIn(end)); self.wait(1)

    class ByrneShapesGallery(Scene):
        """One still showing the general shapes: angles, a right angle, a filled region,
        construction circles, a parallel, glyphs of a real figure part, and the cards."""
        def construct(self):
            self.camera.background_color = BYRNE_BG   # series_config() belongs at module level
            con = Construction("gallery")
            con.point("A", (-5.6, -1.6)); con.point("B", (-1.6, -1.6)); con.point("C", (-4.6, 1.4))
            con.join("A", "B", BYRNE_BLUE); con.join("B", "C", BYRNE_YELLOW); con.join("C", "A", BYRNE_RED)
            con.perpendicular_from("C", "A", "B", "D")
            con.parallel_through("C", "A", "B", "E", length=3.5)
            k = con.circle("A", "D", dashed=True)
            fig = VGroup(*[m for _, m in construction_mobjects(con)])
            red_area = byrne_polygon([con["A"], con["D"], con["C"]], BYRNE_RED, opacity=0.25)
            ang_a = byrne_angle(con["B"], con["A"], con["C"], BYRNE_RED, 0.5)
            ang_b = byrne_angle(con["C"], con["B"], con["A"], BYRNE_BLUE, 0.5)
            rt = byrne_right_angle(con["C"], con["D"], con["B"], radius=0.3)
            
            self.add(red_area, fig, ang_a, ang_b, rt)
            eq = glyph_equation(glyph_of(ang_a.copy()), "+", glyph_of(ang_b.copy()), "<",
                                glyph_angle(BYRNE_BLACK, 180, 0.3), size=36)
            eq.move_to(RIGHT * 3.4 + UP * 2.6)
            sc = scorecard([("Guess the apex height", False), ("Two circles, one meeting point", True)]
                           ).scale(0.75).move_to(RIGHT * 3.4 + UP * 0.9)
            s1 = con.length("A", "D") + con.length("D", "B")
            ck = check_panel([("AD + DB = AB", f"{s1:.3f} = {con.length('A', 'B'):.3f}",
                               abs(s1 - con.length("A", "B")) < 1e-9)]).scale(0.7).move_to(RIGHT * 3.4 + DOWN * 0.7)
            cap = caption(r"Angles at $A$ and $B$ together are less than two right angles \textit{(I.17)}.")
            self.add(eq, sc, ck, cap, cite_tag("I.17"))

if __name__ == "__main__":
    print(f"selftest: {selftest()} checks passed")
