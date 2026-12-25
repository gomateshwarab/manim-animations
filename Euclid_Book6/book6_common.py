"""Shared helpers for the Book VI definitions film (copied from book5_common.py), built on Oliver_Byrne_theme.py
in the structure of the approved I.1 template (prop1_template.py)."""
import numpy as np
import manim as mn
import Oliver_Byrne_theme as OB

HOLD = OB.SERIES["hold"]
K, Y, R, Bl = OB.BYRNE_BLACK, OB.BYRNE_YELLOW, OB.BYRNE_RED, OB.BYRNE_BLUE
INK, MUTED, BG = OB.BYRNE_INK, OB.BYRNE_MUTED, OB.BYRNE_BG
COLS = {"K": K, "Y": Y, "R": R, "B": Bl}
RCOL = 3.55
GU = 0.22          # glyph length of one unit


# ---------------------------------------------------------------- layout (skill check B)
def fit_right(g, y, max_w=5.6, right=6.6):
    if g.width > max_w:
        g.scale_to_fit_width(max_w)
    g.move_to(mn.RIGHT * RCOL + mn.UP * y)
    if g.get_right()[0] > right:
        g.shift(mn.LEFT * (g.get_right()[0] - right))
    return g


def cross_by(row, size=0.22):
    """Skill check C: the cross goes right of its row, or left if there is no room."""
    x = OB.byrne_cross(size).next_to(row, mn.RIGHT, buff=0.3)
    if x.get_right()[0] > mn.config.frame_width / 2 - 0.35:
        x.next_to(row, mn.LEFT, buff=0.3)
    return x


def words(s, size=28, color=INK, slant=False):
    return mn.Text(s, font=OB.SERIES["font"], font_size=size, color=color, slant="ITALIC" if slant else "NORMAL")


# ---------------------------------------------------------------- glyphs
def gline(*parts, u=GU):
    """Byrne line glyph: parts ('Y', 2) or ('K', 4, True) for dashed."""
    segs = [OB.glyph_segment(COLS[p[0]], p[1] * u, dashed=len(p) > 2 and p[2]) for p in parts]
    return mn.VGroup(*segs).arrange(mn.RIGHT, buff=0)


def gsq(*parts, u=GU):
    g = gline(*parts, u=u)
    two = words("2", 24).next_to(g, mn.RIGHT, buff=0.04).align_to(g, mn.UP).shift(mn.UP * 0.12)
    return mn.VGroup(g, two)


def gof(*mobs, h=0.42):
    return OB.glyph_of(mn.VGroup(*[m.copy() for m in mobs]), height=h)


def eq_row(*tokens, size=32):
    return OB.glyph_equation(*tokens, size=size)


# ---------------------------------------------------------------- geometry helpers
def shoelace(pts):
    s = 0.0
    for i in range(len(pts)):
        x0, y0 = pts[i][:2]; x1, y1 = pts[(i + 1) % len(pts)][:2]
        s += x0 * y1 - x1 * y0
    return abs(s) / 2


class Frame:
    """Unit coordinates -> scene coordinates for one figure."""
    def __init__(self, origin, U):
        self.O, self.U = np.array(origin, float), U

    def __call__(self, x, y):
        return (self.O[0] + x * self.U, self.O[1] + y * self.U)


def area_u(con, names, U):
    return shoelace([con[n] for n in names]) / U ** 2


def piece(con, names, col, op=0.95):
    return OB.byrne_polygon([con[n] for n in names], col, op)


def seg(con, p, q, col=K, dashed=False, width=None):
    return OB.byrne_segment(con[p], con[q], col, width=width or (OB.STROKE["side"] if col != K else 4),
                            dashed=dashed, kind="black_dotted")


def blk(con, p, q, dashed=False):
    return OB.byrne_segment(con[p], con[q], K, width=4 if not dashed else 3.2, dashed=dashed, kind="black_dotted")


# ---------------------------------------------------------------- scene base
class BookVIScene(mn.Scene):
    BOOK = "VI"
    NUM, NAME, ROMAN, ENUN = 0, "", "", ""

    def say(self, tex, cite=None):
        anims = []
        new = OB.caption(tex)
        if getattr(self, "_cap", None) is not None:
            anims.append(mn.FadeOut(self._cap))
        anims.append(mn.FadeIn(new))
        if cite is not None:
            tag = OB.cite_tag(cite)
            if getattr(self, "_tag", None) is not None:
                anims.append(mn.FadeOut(self._tag))
            anims.append(mn.FadeIn(tag))
            self._tag = tag
        elif getattr(self, "_tag", None) is not None:      # no citation for this step: remove the old tag
            anims.append(mn.FadeOut(self._tag))
            self._tag = None
        self._cap = new
        return anims

    def hold(self, t=None):
        OB.byrne_hold(self, t)

    def clear_all(self, run_time=0.7):
        if self.mobjects:
            self.play(*[mn.FadeOut(m) for m in self.mobjects], run_time=run_time)
        self._cap = self._tag = None
        self._rows = []

    def step(self, *anims, cap=None, cite=None, rt=1.0):
        extra = self.say(cap, cite) if cap else []
        self.play(*anims, *extra, run_time=rt)
        self.hold()

    # proof rows stacked in the right column, restarting at the top when full
    def put_row(self, r, top=2.7, bottom=-2.4, gap=0.42):
        if r.width > 5.6:
            r.scale_to_fit_width(5.6)
        rows = getattr(self, "_rows", [])
        y = top if not rows else rows[-1].get_bottom()[1] - gap - r.height / 2
        old = []
        if y - r.height / 2 < bottom:
            old = rows
            rows = []
            y = top
        r.move_to(mn.RIGHT * RCOL + mn.UP * y)
        r.align_to(mn.RIGHT * 0.85, mn.LEFT)
        if r.get_right()[0] > 6.6:
            r.shift(mn.LEFT * (r.get_right()[0] - 6.6))
        rows.append(r)
        self._rows = rows
        return [mn.FadeOut(m) for m in old]

    def clear_rows(self):
        rows = getattr(self, "_rows", [])
        self._rows = []
        return [mn.FadeOut(m) for m in rows]

    def flash(self, mob, color):
        """Highlight in the shape's own colour (Manim's default would flash yellow)."""
        return mn.Indicate(mob, color=color, scale_factor=1.04)

    def veil(self, mob):
        """Dim a figure to about 0.12 under a wrong turn (a page-white sheet over it)."""
        v = mn.Rectangle(width=mob.width + 0.4, height=mob.height + 0.4, fill_color=BG, fill_opacity=0.88,
                         stroke_width=0).move_to(mob)
        return v

    def title(self):
        t = OB.title_card(self.BOOK, self.NUM, self.NAME, self.ENUN)
        if t.height > 7.0:                      # long enunciations (II.10) must not leave the frame
            t.scale_to_fit_height(7.0)
        t.move_to(mn.ORIGIN)
        self.play(mn.FadeIn(t), run_time=1.0); self.hold()
        self.play(mn.FadeOut(t), run_time=0.6)

    def wrong_turn(self, n, fig, overlay, panel_lines, cap, cite=None, cross_row=None):
        badge = OB.wrong_turn_badge(n, 3)
        v = self.veil(fig)
        panel = mn.VGroup(*panel_lines).arrange(mn.DOWN, buff=0.3, aligned_edge=mn.LEFT)
        fit_right(panel, 0.9)
        row = panel[cross_row if cross_row is not None else -1]
        x = cross_by(row)
        self.play(mn.FadeIn(badge), mn.FadeIn(v), mn.FadeIn(overlay), mn.FadeIn(panel), *self.say(cap, cite), run_time=1.0)
        self.play(mn.Create(x), run_time=0.5); self.hold()
        self.play(mn.FadeOut(mn.VGroup(badge, v, overlay, panel, x)), run_time=0.6)

    def score(self, rows, cap):
        sc = OB.scorecard(rows)
        fit_right(sc, 0.6, max_w=6.6, right=6.85)
        self.play(mn.FadeIn(sc), *self.say(cap), run_time=0.8); self.hold()
        self.play(mn.FadeOut(sc), run_time=0.6)

    def ending(self, closing_cap, cite=None):
        self.play(*self.say(closing_cap, cite), run_time=0.8); self.hold()
        self.clear_all()
        end = OB.ending_card("theorem", [
            f"{self.NAME}  \u00b7  Book VI, Prop. {self.ROMAN}",
            "Figures, colours and proofs after Oliver Byrne's coloured Euclid (1847)",
            "Proof steps checked against D. E. Joyce's edition of Euclid's Elements",
        ])
        self.play(mn.FadeIn(end), run_time=1.0)
        self.hold()
