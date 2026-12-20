"""Euclid Book II, Propositions 1-5, on Oliver_Byrne_theme.py (series look, frame order, 5 s holds).
Built from the approved storyboard "Euclid Book II, Propositions 1-5 - Byrne storyboards".

Render one film (final, 1080p 60 fps):
    manim -qh byrne_book2.py II1RectangleIntoStrips      -o "II.1 Rectangle Into Strips"
    manim -qh byrne_book2.py II2SquareIntoTwoRectangles  -o "II.2 Square Into Two Rectangles"
    manim -qh byrne_book2.py II3WholeTimesAPart          -o "II.3 Whole Times a Part"
    manim -qh byrne_book2.py II4SquareOfASum             -o "II.4 Square of a Sum"
    manim -qh byrne_book2.py II5EqualAndUnequalCuts      -o "II.5 Equal and Unequal Cuts"
Preview:  BYRNE_PREVIEW=1 manim -ql byrne_book2.py <Scene>

Every point is recorded in an OB.Construction in model units (1 unit = U scene units) and every
area, length, parallel and right angle shown on screen is checked with con.equal/con.check and
con.assert_all() before anything is drawn. Black construction lines are recorded without a colour
(Byrne draws every construction line black, whatever its length), so check_colour_key tests the
coloured lengths only.
"""
import numpy as np
import manim as mn
import Oliver_Byrne_theme as OB

OB.series_config()            # module level: 1080p, 60 fps, page-white background

HOLD = OB.SERIES["hold"]
K, Y, R, Bl = OB.BYRNE_BLACK, OB.BYRNE_YELLOW, OB.BYRNE_RED, OB.BYRNE_BLUE
COL = {"K": K, "Y": Y, "R": R, "B": Bl}
RCOL = 3.55
CREDIT2 = "Figures, colours and proofs after Oliver Byrne's coloured Euclid (1847)"
CREDIT3 = "Proof steps checked against D. E. Joyce's edition of Euclid's Elements"


# ----------------------------------------------------------------------------- plain helpers
def shoelace(pts):
    s = 0.0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        s += x0 * y1 - x1 * y0
    return abs(s) / 2


def is_rect(pts):
    """Four points, in order, make a rectangle (all angles 90 degrees)."""
    return all(abs(OB.angle_deg(pts[i - 1], pts[i], pts[(i + 1) % 4]) - 90) < 1e-6 for i in range(4))


def fit_right(g, y, max_w=5.6, right=6.6):
    """At most max_w wide, right edge at most x = right, centred on the right column (layout check B)."""
    if g.width > max_w:
        g.scale_to_fit_width(max_w)
    g.move_to(mn.RIGHT * RCOL + mn.UP * y)
    if g.get_right()[0] > right:
        g.shift(mn.LEFT * (g.get_right()[0] - right))
    return g


def cross_for(row):
    """Red cross to the right of a row, or to its left if there is no room (layout check C)."""
    x = OB.byrne_cross(0.22).next_to(row, mn.RIGHT, buff=0.3)
    if x.get_right()[0] > mn.config.frame_width / 2 - 0.35:
        x.next_to(row, mn.LEFT, buff=0.3)
    return x


def words(s, size=30, color=OB.BYRNE_INK, italic=False):
    return mn.Text(s, font=OB.SERIES["font"], font_size=size, color=color, slant="ITALIC" if italic else "NORMAL")


def cite_text(c):
    return words(f"({c})", 24, OB.BYRNE_MUTED, italic=True)


def gline(*pieces, k=0.2):
    """Byrne's coloured-line word: gline(('B',3),('R',2))."""
    g = mn.VGroup(*[OB.glyph_segment(COL[c], n * k) for c, n in pieces])
    return g.arrange(mn.RIGHT, buff=0)


def sup2():
    return words("2", 22)


def row(*tokens, cite=None, size=34):
    """A Byrne sentence. Tokens: mobjects, symbols ('=', '+', '·', '∴'), or words."""
    parts = []
    for t in tokens:
        if isinstance(t, str):
            parts.append(words({"·": "\u00b7"}.get(t, t), size if len(t) <= 2 else 28))
        else:
            parts.append(t)
    g = OB.glyph_equation(*parts, size=size)
    for i, t in enumerate(tokens):          # raise the little 2 of a square
        if isinstance(t, mn.Text) and t.text == "2":
            g[i].shift(mn.UP * 0.14 + mn.LEFT * 0.1)
    if cite:
        g.add(cite_text(cite).next_to(g, mn.RIGHT, buff=0.25))
    return g


def ind(m, s=1.04):
    """Indicate in the shape's own colour (Manim's default flashes everything yellow)."""
    subs = list(m.submobjects) if type(m) is mn.VGroup and len(m.submobjects) else [m]
    return mn.AnimationGroup(*[mn.Indicate(x, color=x.get_color(), scale_factor=s) for x in subs])


def small_sq(color, w=0.3, h=0.3):
    return mn.Rectangle(width=w, height=h, stroke_width=0, fill_color=color, fill_opacity=1)


class Fig:
    """Model units -> scene: p = origin + U * (x, y)."""

    def __init__(self, origin, U):
        self.o, self.U = np.array([origin[0], origin[1], 0.0]), U

    def p(self, xy):
        return self.o + self.U * np.array([xy[0], xy[1], 0.0])

    def rect(self, x0, y0, x1, y1, col, op=1.0):
        return OB.byrne_polygon([self.p(q) for q in [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]], col, op)

    def poly(self, pts, col, op=1.0):
        return OB.byrne_polygon([self.p(q) for q in pts], col, op)

    def seg(self, a, b, col=K, dashed=False, width=None):
        return OB.byrne_segment(self.p(a), self.p(b), col, dashed=dashed, width=width)

    def outline(self, x0, y0, x1, y1, col=R, width=4):
        return mn.Polygon(*[self.p(q) for q in [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]],
                          color=col, stroke_width=width, fill_opacity=0)

    def path(self, pieces, start, d, width=None):
        out, (x, y) = mn.VGroup(), start
        for c, n in pieces:
            q = (x + d[0] * n, y + d[1] * n)
            out.add(self.seg((x, y), q, COL[c], width=width))
            x, y = q
        return out

    def num(self, xy, s, col=OB.BYRNE_INK, size=30):
        return words(s, size, col).move_to(self.p(xy))


class Film(mn.Scene):
    """Shared helpers, as in the I.1 template."""
    NUM, NAME, ENUN = 0, "", ""

    def say(self, tex, cite=None):
        anims = []
        new = OB.caption(tex)
        if getattr(self, "_cap", None) is not None:
            anims.append(mn.FadeOut(self._cap))
        anims.append(mn.FadeIn(new))
        if cite == "":
            anims += self.untag()
        elif cite is not None:
            tag = OB.cite_tag(cite)
            if getattr(self, "_tag", None) is not None:
                anims.append(mn.FadeOut(self._tag))
            anims.append(mn.FadeIn(tag))
            self._tag = tag
        self._cap = new
        return anims

    def untag(self):
        if getattr(self, "_tag", None) is not None:
            t, self._tag = self._tag, None
            return [mn.FadeOut(t)]
        return []

    def hold(self, t=None):
        OB.byrne_hold(self, t)

    def clear_all(self, run_time=0.7):
        self.play(*[mn.FadeOut(m) for m in self.mobjects], run_time=run_time)
        self._cap = self._tag = None

    def setup_film(self):
        self.camera.background_color = OB.BYRNE_BG
        self._cap = self._tag = None
        self._right = None
        self._front = None

    def right(self, g, run_time=0.8, extra=()):
        """Replace whatever is in the right column with g."""
        anims = list(extra)
        if self._right is not None:
            anims.append(mn.FadeOut(self._right))
        anims.append(mn.FadeIn(g))
        self._right = g
        return anims

    # -- standard frames -----------------------------------------------------------
    def title(self):
        t = OB.title_card("II", self.NUM, self.NAME, self.ENUN)
        self.play(mn.FadeIn(t), run_time=1.0)
        self.hold()
        self.play(mn.FadeOut(t), run_time=0.6)

    def wrong_turn(self, n, fig, shapes, label, value, cap, cite):
        badge = OB.wrong_turn_badge(n, 3)
        panel = mn.VGroup(words(label, 30), words(value, 34, R)).arrange(mn.DOWN, buff=0.3, aligned_edge=mn.LEFT)
        fit_right(panel, 0.9, max_w=4.6)
        x = cross_for(panel)
        if n == 1:
            fig.save_state()
        self.play(mn.FadeIn(badge), fig.animate.set_opacity(0.12), *self.right(panel), *self.say(cap, cite),
                  run_time=1.0)
        self.play(mn.FadeIn(shapes), run_time=1.0)
        self.play(mn.Create(x), run_time=0.5)
        self.hold()
        self.play(mn.FadeOut(mn.VGroup(badge, shapes, x)), run_time=0.6)
        return fig

    def score(self, fig, rows, cap):
        sc = fit_right(OB.scorecard(rows), 0.6, max_w=6.6, right=6.85)
        self.play(*self.right(sc), *self.say(cap), *self.untag(), run_time=0.8)
        self.hold()
        self.play(mn.FadeOut(sc), fig.animate.restore(), run_time=0.8)
        self._right = None

    def check_numbers(self, rows, cap):
        assert all(ok for *_, ok in rows)
        panel = fit_right(OB.check_panel(rows), 0.4, max_w=6.2, right=6.85)
        self.play(*self.right(panel), *self.say(cap, "check"), run_time=0.8)
        self.hold()

    def ending(self, closing, cite=None):
        anims = [mn.FadeOut(self._right)] if self._right is not None else []
        self._right = None
        self.play(*anims, *self.say(closing, cite), run_time=0.8)
        self.hold()
        self.clear_all()
        end = OB.ending_card("theorem", [f"{self.NAME}  \u00b7  Book II, Prop. {OB._roman(self.NUM)}", CREDIT2, CREDIT3])
        self.play(mn.FadeIn(end), run_time=1.0)
        self.hold()

    def step(self, anims, cap, cite=None, rt=1.2):
        self.play(*anims, *self.say(cap, cite), run_time=rt)
        if getattr(self, "_front", None) is not None:     # a highlighted piece must not hide the lines
            self.bring_to_front(self._front)
        self.hold()

    def rows_at(self, rows, top=2.4, gap=1.05):
        """Byrne sentences stacked in the right column, each centred like Byrne's page."""
        for i, r in enumerate(rows):
            fit_right(r, top - i * gap)
        return rows


# ============================================================================== II.1
def ii1_construction():
    con = OB.Construction("II.1")
    a, d, e, c = 2.0, 1.0, 3.0, 6.0
    con.point("B", (0, a)); con.point("D", (d, a)); con.point("E", (e, a)); con.point("C", (c, a))
    con.point("A1", (2.0, -1.0)); con.point("A2", (2.0 + a, -1.0))
    con.join("B", "D", Bl, cite="given"); con.join("D", "E", R, cite="given"); con.join("E", "C", Y, cite="given")
    con.join("A1", "A2", None, cite="given")
    con.point("F", (0, -0.5), cite="I.11"); con.join("B", "F", None, cite="I.11", dashed=True)
    con.point("G", (0, 0), cite="I.3"); con.join("B", "G", None, cite="I.3")
    con.point("H", (c, 0), cite="I.31"); con.join("G", "H", None, cite="I.31")
    con.point("K", (d, 0), cite="I.31"); con.point("L", (e, 0), cite="I.31")
    for p, q in (("D", "K"), ("E", "L"), ("C", "H")):
        con.join(p, q, None, cite="I.31")
    P = con.points
    con.equal("angle CBF = 90 (I.11)", con.angle("C", "B", "F"), 90)
    con.equal("BG = A (I.3)", con.length("B", "G"), con.length("A1", "A2"))
    con.check("GH ∥ BC (I.31)", abs(OB.cross(OB.vsub(P["H"], P["G"]), OB.vsub(P["C"], P["B"]))) < 1e-9)
    for p, q in (("D", "K"), ("E", "L"), ("C", "H")):
        con.check(f"{p}{q} ∥ BG (I.31)", abs(OB.cross(OB.vsub(P[q], P[p]), OB.vsub(P["G"], P["B"]))) < 1e-9)
        con.equal(f"{p}{q} = BG (I.34)", con.length(p, q), con.length("B", "G"))
    strips = [[P["B"], P["D"], P["K"], P["G"]], [P["D"], P["E"], P["L"], P["K"]], [P["E"], P["C"], P["H"], P["L"]]]
    for s in strips:
        con.check("strip is a rectangle (Def. II.1)", is_rect(s))
    A = con.length("A1", "A2")
    con.equal("yellow strip = A·BD = 2", shoelace(strips[0]), A * con.length("B", "D"))
    con.equal("blue strip = A·DE = 4", shoelace(strips[1]), A * con.length("D", "E"))
    con.equal("red strip = A·EC = 6", shoelace(strips[2]), A * con.length("E", "C"))
    con.equal("BH = A·BC = 12 = 2+4+6", shoelace([P["B"], P["C"], P["H"], P["G"]]), sum(shoelace(s) for s in strips))
    con.equal("A·BC = 12", A * con.length("B", "C"), 12)
    # wrong turns and checks
    con.equal("WT1: 2+1+2+3 = 8", A + 1 + 2 + 3, 8)
    con.equal("WT2: 1·3 + 1·3 = 6", 1 * 3 + 1 * 3, 6)
    con.equal("WT3: slanted strips 6·2·sin60", 6 * 2 * np.sin(np.radians(60)), 6 * np.sqrt(3))
    con.equal("moving: D=2.5,E=4 -> 5+3+4", 2 * 2.5 + 2 * 1.5 + 2 * 2, 12)
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


class II1RectangleIntoStrips(Film):
    NUM, NAME = 1, "Rectangle Into Strips"
    ENUN = ("The rectangle contained by two straight lines, one of which is divided into any number of parts, "
            "is equal to the sum of the rectangles contained by the undivided line, and the several parts "
            "of the divided line.")

    def construct(self):
        self.setup_film()
        con = ii1_construction(); P = con.points
        f = Fig((-6.4, -0.3), 1.0)
        self.title()

        def strips_of(dx=1.0, ex=3.0):
            return mn.VGroup(f.rect(0, 0, dx, 2, Y), f.rect(dx, 0, ex, 2, Bl), f.rect(ex, 0, 6, 2, R))

        def frame_of(dx=1.0, ex=3.0):
            return mn.VGroup(f.seg((0, 2), (0, 0)), f.seg((0, 0), (6, 0)), f.seg((dx, 2), (dx, 0)),
                             f.seg((ex, 2), (ex, 0)), f.seg((6, 2), (6, 0)))

        bc = f.path([("B", 1), ("R", 2), ("Y", 3)], P["B"], (1, 0))
        aline = f.seg(P["A1"], P["A2"])
        whole = gline(("B", 1), ("R", 2), ("Y", 3)); blk = gline(("K", 2))
        stmt = row(whole, "·", blk, "=", gline(("B", 1)), "·", gline(("K", 2)), "+", gline(("R", 2)), "·",
                   gline(("K", 2)), "+", gline(("Y", 3)), "·", gline(("K", 2)))
        fit_right(stmt, 1.2, max_w=6.0, right=6.85)
        self.play(mn.Create(aline), mn.Create(bc), *self.right(stmt),
                  *self.say(r"Cut one line into pieces. Does the rectangle split into one rectangle per piece?",
                            "II.1"), run_time=1.6)
        self.hold()
        fig = mn.VGroup(aline, bc)

        # three wrong turns ---------------------------------------------------------------
        full = mn.VGroup(strips_of(), frame_of())
        ghost_rect = mn.VGroup(f.outline(0, 0, 6, 2, OB.BYRNE_INK, 3), f.num((3, 1), "12", size=34))
        long8 = f.path([("K", 2), ("B", 1), ("R", 2), ("Y", 3)], (0, -1.8), (1, 0), width=7)
        self.wrong_turn(1, fig, mn.VGroup(ghost_rect, long8, f.num((4, -2.25), "8", R, 30)),
                        "Add the lines", "2 + 1 + 2 + 3 = 8, not 12",
                        r"Wrong turn: add the lengths. That makes a line of 8, not an area of 12.", "a guess")
        cells = mn.VGroup(f.rect(0, 1, 3, 2, Y), f.rect(3, 0, 6, 1, Y), f.outline(0, 0, 3, 1), f.outline(3, 1, 6, 2),
                          f.seg((0, 1), (6, 1), K, dashed=True), f.seg((3, 0), (3, 2), K, dashed=True),
                          f.num((1.5, 0.5), "?", R), f.num((4.5, 1.5), "?", R))
        self.wrong_turn(2, fig, cells, "Cut both lines", "1×3 + 1×3 = 6, not 12",
                        r"Wrong turn: cut both lines and match piece to piece. Two rectangles go missing.",
                        "a guess")
        s3, h3 = np.cos(np.radians(60)) * 2, 2 - 2 * np.sin(np.radians(60))
        slant = mn.VGroup(*[f.poly([(x0, 2), (x1, 2), (x1 + s3, h3), (x0 + s3, h3)], c)
                            for x0, x1, c in [(0, 1, Y), (1, 3, Bl), (3, 6, R)]])
        self.wrong_turn(3, fig, slant, "Slant the side", f"6 · 2 · sin 60° = {6 * np.sqrt(3):.2f}",
                        r"Wrong turn: let the side lean. The strips hold only 10.39, not 12.", "Def. II.1")
        self.score(fig, [("Add the lines: 8", False), ("Cut both lines: 6", False), ("Slanted strips: 10.39", False),
                         ("Perpendicular, then parallels: 12", True)],
                   r"'Contained by' needs a right angle: the strips must be true rectangles of height A.")

        # construction -----------------------------------------------------------------------
        self.play(*self.say(r"Given: the black line A, and the line BC cut at two points.", "given"),
                  run_time=0.8)
        self._right = None
        self.hold()
        bf = f.seg(P["B"], P["F"], K, dashed=True)
        sqm = mn.Square(0.22, stroke_width=2, color=K).move_to(f.p(P["B"]) + np.array([0.11, -0.11, 0]))
        st1 = row("Draw", gline(("K", 2.5)), "⊥", gline(("B", 1), ("R", 2), ("Y", 3)), cite="I.11")
        self.step([mn.Create(bf), mn.Create(sqm), *self.right(fit_right(st1, 2.4))],
                  r"At the left end, draw a line at right angles to the cut line.", "I.11")
        bg = f.seg(P["B"], P["G"])
        arc = mn.Arc(radius=2 * f.U, start_angle=np.radians(255), angle=np.radians(40), arc_center=f.p(P["B"]),
                     color=OB.BYRNE_MUTED, stroke_width=2)
        st2 = row("and", gline(("K", 2)), "=", gline(("K", 2)), cite="I.3")
        g2 = mn.VGroup(st1, st2)
        self.play(mn.Create(arc), mn.Create(bg), mn.FadeIn(fit_right(st2, 1.4)),
                  *self.say(r"Cut off a piece of it equal to A.", "I.3"), run_time=1.4)
        self._right = g2
        self.hold()
        gh = f.seg(P["G"], P["H"])
        st3 = row("Draw", gline(("K", 3)), "∥", gline(("B", 1), ("R", 2), ("Y", 3)), cite="I.31")
        g2.add(fit_right(st3, 0.4))
        self.step([mn.FadeOut(arc), mn.FadeOut(bf), mn.Create(gh), mn.FadeIn(st3)],
                  r"Through its end, draw a line parallel to the cut line.", "I.31")
        verts = mn.VGroup(f.seg(P["D"], P["K"]), f.seg(P["E"], P["L"]), f.seg(P["C"], P["H"]))
        strips = strips_of()
        st4 = row("and", gline(("K", 1.5)), "∥", gline(("K", 2)), "three times", cite="I.31")
        g2.add(fit_right(st4, -0.6))
        self.play(mn.Create(verts), mn.FadeIn(st4), *self.say(
            r"Through each cut and the far end, draw lines parallel to the first side.", "I.31"), run_time=1.2)
        self.play(mn.FadeIn(strips), mn.FadeOut(sqm), run_time=1.0)
        self.bring_to_front(bc, bg, gh, verts)
        self.hold()
        self.play(*self.say(r"Three strips: \byYt{yellow} on the blue piece, \byB{blue} on the red, \byR{red} on the yellow."),
                  run_time=0.6)
        self.hold()
        fig = mn.VGroup(strips, bc, bg, gh, verts, aline)
        self._front = mn.VGroup(bc, bg, gh, verts)

        # proof rows -------------------------------------------------------------------------
        gY, gB, gR = (OB.glyph_of(s, 0.45) for s in strips)
        gW = OB.glyph_of(strips, 0.45)
        r1 = row(gW, "=", gY.copy(), "+", gB.copy(), "+", gR.copy())
        r2 = row(gW.copy(), "=", whole.copy(), "·", blk.copy(), cite="Def. II.1")
        r3 = row(gY.copy(), "=", gline(("B", 1)), "·", gline(("K", 2)), cite="Def. II.1")
        r4 = row(gB.copy(), "=", gline(("R", 2)), "·", gline(("K", 2)), ",", gR.copy(), "=", gline(("Y", 3)), "·",
                 gline(("K", 2)), cite="I.34")
        self.rows_at([r1, r2, r3, r4], top=2.4, gap=1.1)
        self.step(self.right(r1) + [ind(strips, 1.03)],
                  r"The whole rectangle is the three strips together.", "")
        rows = mn.VGroup(r1, r2); self._right = rows
        self.step([mn.FadeIn(r2), ind(bg)],
                  r"Its side equals A, so the whole rectangle is A by the whole cut line.", "Def. II.1")
        rows.add(r3)
        self.step([mn.FadeIn(r3), ind(strips[0], 1.05)],
                  r"The \byYt{yellow} strip is A by the blue piece.", "Def. II.1")
        rows.add(r4)
        self.step([mn.FadeIn(r4), ind(verts[0]), ind(verts[1])],
                  r"The inner sides equal A, so \byB{blue} and \byR{red} are A by the red and yellow pieces.",
                  "I.34")
        concl = row("∴", whole.copy(), "·", blk.copy(), "=", gline(("B", 1)), "·", gline(("K", 2)), "+",
                    gline(("R", 2)), "·", gline(("K", 2)), "+", gline(("Y", 3)), "·", gline(("K", 2)))
        fit_right(concl, 0.4, max_w=6.0, right=6.85)
        self.step(self.right(concl), r"So A by the whole line is A by each piece, added together.", "II.1")

        # moving check --------------------------------------------------------------------
        self._front = None
        d, e = mn.ValueTracker(1.0), mn.ValueTracker(3.0)
        live = mn.always_redraw(lambda: mn.VGroup(strips_of(d.get_value(), e.get_value()),
                                                  f.path([("B", d.get_value()), ("R", e.get_value() - d.get_value()),
                                                          ("Y", 6 - e.get_value())], P["B"], (1, 0)),
                                                  frame_of(d.get_value(), e.get_value())))

        def readout(c, fn):
            n = mn.DecimalNumber(fn(), num_decimal_places=2, font_size=34, color=OB.BYRNE_INK)
            n.add_updater(lambda m: m.set_value(fn()))
            return mn.VGroup(small_sq(c, 0.3, 0.3), words("=", 34), n).arrange(mn.RIGHT, buff=0.25), n
        rY, nY = readout(Y, lambda: 2 * d.get_value())
        rB, nB = readout(Bl, lambda: 2 * (e.get_value() - d.get_value()))
        rR, nR = readout(R, lambda: 2 * (6 - e.get_value()))
        tot = mn.DecimalNumber(12, num_decimal_places=2, font_size=34, color=OB.BYRNE_INK)
        tot.add_updater(lambda m: m.set_value(nY.get_value() + nB.get_value() + nR.get_value()))
        rT = mn.VGroup(words("total =", 30), tot).arrange(mn.RIGHT, buff=0.25)
        ro = fit_right(mn.VGroup(rY, rB, rR, rT).arrange(mn.DOWN, buff=0.35, aligned_edge=mn.LEFT), 0.8)
        self.remove(strips, bc, verts)
        self.add(live); self.bring_to_front(bg, gh)
        self.play(*self.right(ro), *self.say(r"Check: move the two cuts anywhere. The three strips always add to 12.",
                                             "check"), run_time=0.8)
        self.play(d.animate.set_value(2.5), e.animate.set_value(4.0), run_time=3.0)
        self.play(d.animate.set_value(0.6), e.animate.set_value(5.2), run_time=2.5)
        self.play(d.animate.set_value(1.0), e.animate.set_value(3.0), run_time=2.0)
        for m in (nY, nB, nR, tot):
            m.clear_updaters()
        live.clear_updaters()
        self.hold()
        A = con.length("A1", "A2")
        self.check_numbers([
            ("A = 2,  pieces 1, 2, 3", f"BC = {con.length('B', 'C'):.0f}", True),
            ("A by BC = 2 × 6", f"{A * con.length('B', 'C'):.0f}", abs(A * con.length('B', 'C') - 12) < 1e-9),
            ("2 + 4 + 6", f"{2 * 1 + 2 * 2 + 2 * 3}", True),
            ("strips measured", f"{sum(shoelace(s) for s in [[P['B'], P['D'], P['K'], P['G']], [P['D'], P['E'], P['L'], P['K']], [P['E'], P['C'], P['H'], P['L']]]):.0f}", True)],
            r"With small numbers: 2 times 6 is 12, and 2 + 4 + 6 is 12.")
        self.ending(r"Cut one side, and the rectangle cuts into strips of the same height.", "II.1")


# ============================================================================== II.2
def ii2_construction():
    con = OB.Construction("II.2")
    ac, cb = 3.0, 2.0; ab = ac + cb
    con.point("A", (0, 0)); con.point("C", (ac, 0)); con.point("B", (ab, 0))
    con.join("A", "C", Bl, cite="given"); con.join("C", "B", R, cite="given")
    con.point("D", (0, ab), cite="I.46"); con.point("E", (ab, ab), cite="I.46")
    for p, q in (("A", "D"), ("D", "E"), ("E", "B")):
        con.join(p, q, None, cite="I.46")
    con.point("F", (ac, ab), cite="I.31"); con.join("C", "F", None, cite="I.31")
    P = con.points
    con.check("ADEB is a square (I.46)", is_rect([P["A"], P["B"], P["E"], P["D"]])
              and abs(con.length("A", "D") - con.length("A", "B")) < 1e-9)
    con.check("CF ∥ AD (I.31)", abs(OB.cross(OB.vsub(P["F"], P["C"]), OB.vsub(P["D"], P["A"]))) < 1e-9)
    con.equal("square on AB = 25", shoelace([P["A"], P["B"], P["E"], P["D"]]), 25)
    con.equal("red AF = AB·AC = 15", shoelace([P["A"], P["C"], P["F"], P["D"]]), ab * ac)
    con.equal("yellow CE = AB·CB = 10", shoelace([P["C"], P["B"], P["E"], P["F"]]), ab * cb)
    con.equal("25 = 15 + 10", ab * ab, ab * ac + ab * cb)
    con.equal("WT1: 9 + 4 = 13", ac ** 2 + cb ** 2, 13)
    con.equal("WT2: 5·3 = 15", ab * ac, 15)
    con.equal("WT3 slanted left = 17.5", shoelace([(0, 0), (3, 0), (4, 5), (0, 5)]), 17.5)
    con.equal("WT3 slanted right = 7.5", shoelace([(3, 0), (5, 0), (5, 5), (4, 5)]), 7.5)
    con.equal("moving C=1: 5 + 20 = 25", 5 * 1 + 5 * 4, 25)
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


class II2SquareIntoTwoRectangles(Film):
    NUM, NAME = 2, "Square Into Two Rectangles"
    ENUN = ("If a straight line be divided into any two parts, the square of the whole line is equal to the sum "
            "of the rectangles contained by the whole line and each of its parts.")

    def construct(self):
        self.setup_film()
        con = ii2_construction(); P = con.points
        f = Fig((-6.0, -2.3), 0.85)
        self.title()
        ab = f.path([("B", 3), ("R", 2)], (0, 0), (1, 0))
        whole, bl, rl = gline(("B", 3), ("R", 2)), gline(("B", 3)), gline(("R", 2))
        stmt = fit_right(row(whole, sup2(), "=", whole.copy(), "·", bl, "+", whole.copy(), "·", rl), 1.2)
        self.play(mn.Create(ab), *self.right(stmt), *self.say(
            r"Cut a line in two. Is its square the whole times each piece, added?", "II.2"), run_time=1.4)
        self.hold()
        sides = mn.VGroup(f.seg(P["A"], P["D"]), f.seg(P["D"], P["E"]), f.seg(P["E"], P["B"]))
        fig = mn.VGroup(sides.copy(), ab)
        self.play(mn.FadeIn(fig[0]), run_time=0.6)

        def two(cx=3.0):
            return mn.VGroup(f.rect(0, 0, cx, 5, R), f.rect(cx, 0, 5, 5, Y))
        w1 = mn.VGroup(f.rect(0, 0, 3, 3, Bl), f.rect(3, 3, 5, 5, R), f.outline(3, 0, 5, 3), f.outline(0, 3, 3, 5),
                       f.num((1.5, 1.5), "9", OB.BYRNE_BG), f.num((4, 4), "4", OB.BYRNE_BG),
                       f.num((4, 1.5), "?", R), f.num((1.5, 4), "?", R))
        self.wrong_turn(1, fig, w1, "Square the pieces", "9 + 4 = 13, not 25",
                        r"Wrong turn: square each piece. That gives 13, and two corners are left over.", "a guess")
        w2 = mn.VGroup(f.rect(0, 0, 3, 5, R), f.outline(3, 0, 5, 5), f.num((1.5, 2.5), "15", OB.BYRNE_BG),
                       f.num((4, 2.5), "?", R))
        self.wrong_turn(2, fig, w2, "Whole times one piece", "5 × 3 = 15, not 25",
                        r"Wrong turn: whole times one piece. The strip of 10 is lost.", "a guess")
        w3 = mn.VGroup(f.poly([(0, 0), (3, 0), (4, 5), (0, 5)], R), f.poly([(3, 0), (5, 0), (5, 5), (4, 5)], Y),
                       f.seg((3, 0), (4, 5)), f.num((1.7, 2.5), "17.5", OB.BYRNE_BG, 28),
                       f.num((4.25, 1.6), "7.5", OB.BYRNE_INK, 24))
        self.wrong_turn(3, fig, w3, "Slant the cut", "17.5 and 7.5, not 15 and 10",
                        r"Wrong turn: a slanted cut makes pieces of 17.5 and 7.5.", "I.31")
        self.score(fig, [("Square the pieces: 13", False), ("Whole times one piece: 15", False),
                         ("Slanted cut: 17.5 + 7.5", False), ("Square, then a parallel: 25", True)],
                   r"The square must be cut by a line parallel to its side.")
        self.play(mn.FadeOut(fig[0]), *self.say(r"Given: the line cut into \byB{blue} and \byR{red}.",
                                                                  "given"), run_time=0.8)
        self.hold()
        st1 = fit_right(row("Describe", OB.glyph_of(mn.VGroup(two()), 0.45), cite="I.46"), 2.4)
        self.step([mn.Create(sides, run_time=1.6), *self.right(st1)],
                  r"On the whole line, describe a square.", "I.46", rt=1.6)
        cf = f.seg(P["C"], P["F"])
        st2 = fit_right(row("Draw", gline(("K", 5)), "∥", gline(("K", 5)), cite="I.31"), 1.4)
        grp = mn.VGroup(st1, st2); self._right = grp
        pieces = two()
        self.play(mn.Create(cf), mn.FadeIn(st2), *self.say(r"Through the cut, draw a line parallel to the side.",
                                                           "I.31"), run_time=1.0)
        self.play(mn.FadeIn(pieces), run_time=0.8)
        self.bring_to_front(sides, cf, ab)
        self.hold()
        self.play(*self.say(r"\byR{Red} stands on the blue piece and \byYt{yellow} on the red piece."), run_time=0.6)
        self.hold()
        fig = mn.VGroup(pieces, sides, cf, ab)
        self._front = mn.VGroup(sides, cf, ab)
        gS, gR, gY = OB.glyph_of(pieces, 0.5), OB.glyph_of(pieces[0], 0.5), OB.glyph_of(pieces[1], 0.5)
        r1 = row(gS, "=", gR, "+", gY)
        r2 = row(gS.copy(), "=", whole.copy(), sup2(), cite="I.46")
        r3 = row(gR.copy(), "=", gline(("K", 5)), "·", bl.copy(), "=", whole.copy(), "·", bl.copy(), cite="Def. II.1")
        r4 = row(gY.copy(), "=", gline(("K", 5)), "·", rl.copy(), "=", whole.copy(), "·", rl.copy(), cite="Def. II.1")
        self.rows_at([r1, r2, r3, r4], top=2.4, gap=1.15)
        self.step(self.right(r1), r"The square is the \byR{red} part and the \byYt{yellow} part together.", "")
        g = mn.VGroup(r1, r2); self._right = g
        self.step([mn.FadeIn(r2)], r"And it is the square on the whole line.", "I.46")
        g.add(r3)
        self.step([mn.FadeIn(r3), ind(sides[0])],
                  r"Its side equals the whole line, so \byR{red} is the whole line by the blue piece.", "Def. II.1")
        g.add(r4)
        self.step([mn.FadeIn(r4), ind(sides[2])],
                  r"Likewise \byYt{yellow} is the whole line by the red piece.", "Def. II.1")
        concl = fit_right(row("∴", whole.copy(), sup2(), "=", whole.copy(), "·", bl.copy(), "+", whole.copy(), "·",
                              rl.copy()), 0.4)
        self.step(self.right(concl), r"So the square on the line is the whole times each piece, added.", "II.2")

        self._front = None
        c = mn.ValueTracker(3.0)
        live = mn.always_redraw(lambda: mn.VGroup(two(c.get_value()), f.seg((c.get_value(), 0), (c.get_value(), 5)),
                                                  f.path([("B", c.get_value()), ("R", 5 - c.get_value())], (0, 0), (1, 0))))
        nR = mn.DecimalNumber(15, num_decimal_places=2, font_size=34, color=OB.BYRNE_INK)
        nY = mn.DecimalNumber(10, num_decimal_places=2, font_size=34, color=OB.BYRNE_INK)
        nR.add_updater(lambda m: m.set_value(5 * c.get_value())); nY.add_updater(lambda m: m.set_value(5 * (5 - c.get_value())))
        tot = mn.DecimalNumber(25, num_decimal_places=2, font_size=34, color=OB.BYRNE_INK)
        tot.add_updater(lambda m: m.set_value(nR.get_value() + nY.get_value()))
        ro = fit_right(mn.VGroup(mn.VGroup(small_sq(R), words("=", 34), nR).arrange(mn.RIGHT, buff=0.25),
                                 mn.VGroup(small_sq(Y), words("=", 34), nY).arrange(mn.RIGHT, buff=0.25),
                                 mn.VGroup(words("total =", 30), tot).arrange(mn.RIGHT, buff=0.25)
                                 ).arrange(mn.DOWN, buff=0.35, aligned_edge=mn.LEFT), 0.8)
        self.remove(pieces, cf, ab)
        self.add(live); self.bring_to_front(sides)
        self.play(*self.right(ro), *self.say(r"Check: move the cut anywhere. The two parts always make 25.", "check"),
                  run_time=0.8)
        self.play(c.animate.set_value(1.0), run_time=2.5)
        self.play(c.animate.set_value(4.3), run_time=2.5)
        self.play(c.animate.set_value(3.0), run_time=1.5)
        for m in (nR, nY, tot):
            m.clear_updaters()
        live.clear_updaters()
        self.hold()
        sq = shoelace([P["A"], P["B"], P["E"], P["D"]])
        rr = shoelace([P["A"], P["C"], P["F"], P["D"]]); yy = shoelace([P["C"], P["B"], P["E"], P["F"]])
        self.check_numbers([("pieces 3 and 2", "whole 5", True), ("square on the whole", f"{sq:.0f}", True),
                            ("5 × 3 + 5 × 2", f"{rr:.0f} + {yy:.0f} = {rr + yy:.0f}", abs(rr + yy - sq) < 1e-9)],
                           r"With small numbers: 25 is 15 + 10.")
        self.ending(r"One parallel cuts the square into the whole times each piece.", "II.2")


# ============================================================================== II.3
def ii3_construction():
    """Lettered as Joyce, laid out as Byrne p. 83: B (left) - C - A (right); BC = 3 blue, CA = 2 red."""
    con = OB.Construction("II.3")
    bc, ca = 3.0, 2.0; ab = bc + ca
    con.point("B", (0, 0)); con.point("C", (bc, 0)); con.point("A", (ab, 0))
    con.join("B", "C", Bl, cite="given"); con.join("C", "A", R, cite="given")
    con.point("D", (bc, bc), cite="I.46"); con.point("E", (0, bc), cite="I.46")
    con.join("B", "E", Bl, cite="I.46"); con.join("E", "D", Bl, cite="I.46"); con.join("D", "C", None, cite="I.46")
    con.point("F", (ab, bc), cite="I.31"); con.join("D", "F", None, cite="Post. 2"); con.join("A", "F", None, cite="I.31")
    P = con.points
    con.check("CDEB is a square on CB (I.46)", is_rect([P["B"], P["C"], P["D"], P["E"]])
              and abs(con.length("C", "D") - con.length("C", "B")) < 1e-9)
    con.check("AF ∥ CD (I.31)", abs(OB.cross(OB.vsub(P["F"], P["A"]), OB.vsub(P["D"], P["C"]))) < 1e-9)
    con.equal("AE = AB·BC = 15", shoelace([P["B"], P["A"], P["F"], P["E"]]), ab * bc)
    con.equal("red square = CB² = 9", shoelace([P["B"], P["C"], P["D"], P["E"]]), bc ** 2)
    con.equal("yellow AD = AC·CB = 6", shoelace([P["C"], P["A"], P["F"], P["D"]]), ca * bc)
    con.equal("15 = 9 + 6", ab * bc, bc ** 2 + ca * bc)
    con.equal("other form 10 = 4 + 6", ab * ca, ca ** 2 + ca * bc)
    con.equal("WT1 4 + 6 = 10", ca ** 2 + ca * bc, 10)
    con.equal("WT2 9 + 10 = 19", bc ** 2 + ab * ca, 19)
    con.equal("WT3 2·9 = 18", 2 * bc ** 2, 18)
    con.equal("moving C=4: 16 + 4 = 20", 4 ** 2 + 4 * 1, 5 * 4)
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


class II3WholeTimesAPart(Film):
    NUM, NAME = 3, "Whole Times a Part"
    ENUN = ("If a straight line be divided into any two parts, the rectangle contained by the whole line and "
            "either of its parts, is equal to the square of that part, together with the rectangle under the parts.")

    def construct(self):
        self.setup_film()
        con = ii3_construction(); P = con.points
        f = Fig((-6.2, -1.7), 1.0)
        self.title()
        line = f.path([("B", 3), ("R", 2)], (0, 0), (1, 0))
        whole, bl, rl = gline(("B", 3), ("R", 2)), gline(("B", 3)), gline(("R", 2))
        stmt = fit_right(row(whole, "·", bl, "=", bl.copy(), sup2(), "+", bl.copy(), "·", rl), 1.2)
        self.play(mn.Create(line), *self.right(stmt), *self.say(
            r"Whole times one part: is it that part's square plus the rectangle of the parts?", "II.3"), run_time=1.4)
        self.hold()
        frame = mn.VGroup(f.seg((0, 0), (0, 3), Bl), f.seg((0, 3), (3, 3), Bl), f.seg((3, 3), (3, 0)),
                          f.seg((3, 3), (5, 3)), f.seg((5, 3), (5, 0)))
        fig = mn.VGroup(frame.copy(), line)
        self.play(mn.FadeIn(fig[0]), run_time=0.6)
        w1 = mn.VGroup(f.rect(3, 0, 5, 2, R), f.rect(0, 0, 3, 2, Y), f.outline(0, 2, 5, 3),
                       f.num((4, 1), "4", OB.BYRNE_BG), f.num((1.5, 1), "6"), f.num((2.5, 2.5), "?", R))
        self.wrong_turn(1, fig, w1, "Square the other part", "4 + 6 = 10, not 15",
                        r"Wrong turn: square the red part. That gives 10: square the part you multiply by.", "a guess")
        w2 = mn.VGroup(f.rect(0, 0, 3, 3, R), f.rect(3, 0, 5, 5, Y), f.outline(3, 0, 5, 5),
                       f.num((1.5, 1.5), "9", OB.BYRNE_BG), f.num((4, 2.5), "10"))
        self.wrong_turn(2, fig, w2, "Whole times the other part", "9 + 10 = 19, not 15",
                        r"Wrong turn: add the whole times the other part. The strip is too tall: 19.", "a guess")
        w3 = mn.VGroup(f.rect(0, 0, 3, 3, R), f.rect(3, 0, 6, 3, R, 0.8), f.num((1.5, 1.5), "9", OB.BYRNE_BG),
                       f.num((4.5, 1.5), "9", OB.BYRNE_BG))
        self.wrong_turn(3, fig, w3, "Double the square", "9 + 9 = 18, not 15",
                        r"Wrong turn: two squares make 18. That works only when the parts are equal.", "a guess")
        self.score(fig, [("Square the other part: 10", False), ("Whole times other part: 19", False),
                         ("Double the square: 18", False), ("Square, then a strip: 15", True)],
                   r"Square the same part the whole line is multiplied by.")
        self.play(mn.FadeOut(fig[0]), *self.say(
            r"Given: the line cut into \byB{blue} and \byR{red}.", "given"), run_time=0.8)
        self.hold()
        sqr = f.rect(0, 0, 3, 3, R)
        st1 = fit_right(row("Describe", OB.glyph_of(sqr, 0.45), cite="I.46"), 2.4)
        sqsides = mn.VGroup(f.seg((0, 0), (0, 3), Bl), f.seg((0, 3), (3, 3), Bl), f.seg((3, 3), (3, 0)))
        self.play(mn.Create(sqsides), *self.right(st1), *self.say(r"On the \byB{blue} part, describe a square.", "I.46"),
                  run_time=1.4)
        self.play(mn.FadeIn(sqr), run_time=0.6); self.bring_to_front(sqsides, line)
        self.hold()
        strip = f.rect(3, 0, 5, 3, Y)
        top, side = f.seg((3, 3), (5, 3)), f.seg((5, 3), (5, 0))
        st2 = fit_right(row("Describe", OB.glyph_of(strip, 0.45), cite="I.31"), 1.4)
        grp = mn.VGroup(st1, st2); self._right = grp
        self.play(mn.Create(top), mn.Create(side), mn.FadeIn(st2), *self.say(
            r"Draw its top on, and through the far end draw a parallel to its side.", "I.31"), run_time=1.2)
        self.play(mn.FadeIn(strip), run_time=0.6); self.bring_to_front(sqsides, top, side, line)
        self.hold()
        fig = mn.VGroup(sqr, strip, sqsides, top, side, line)
        self._front = mn.VGroup(sqsides, top, side, line)
        both = mn.VGroup(sqr, strip)
        gW, gR, gY = OB.glyph_of(both, 0.45), OB.glyph_of(sqr, 0.45), OB.glyph_of(strip, 0.45)
        r1 = row(gW, "=", gR, "+", gY)
        r2 = row(gW.copy(), "=", whole.copy(), "·", bl.copy(), cite="Def. II.1")
        r3 = row(gR.copy(), "=", bl.copy(), sup2(), ",", gY.copy(), "=", bl.copy(), "·", rl.copy(), cite="Def. II.1")
        self.rows_at([r1, r2, r3], top=2.4, gap=1.15)
        self.step(self.right(r1), r"The whole rectangle is the \byR{red} square and the \byYt{yellow} strip.", "")
        g = mn.VGroup(r1, r2); self._right = g
        self.step([mn.FadeIn(r2), ind(sqsides[0])],
                  r"Its side equals the blue part, so it is the whole line by the blue part.", "Def. II.1")
        g.add(r3)
        self.step([mn.FadeIn(r3)], r"\byR{Red} is the square on blue; \byYt{yellow} is blue by red.", "Def. II.1")
        concl = fit_right(row("∴", whole.copy(), "·", bl.copy(), "=", bl.copy(), sup2(), "+", bl.copy(), "·", rl.copy()),
                          0.4)
        self.step(self.right(concl), r"So the whole times a part is the part's square plus the rectangle of the parts.",
                  "II.3")
        # Byrne's 'in a similar manner'
        sq2, st2b = f.rect(3, 0, 5, 2, R), f.rect(0, 0, 3, 2, Y)
        other = mn.VGroup(st2b, sq2, f.outline(0, 0, 5, 2, K, 3), f.seg((3, 0), (3, 2)), line.copy())
        concl2 = fit_right(row(whole.copy(), "·", rl.copy(), "=", rl.copy(), sup2(), "+", bl.copy(), "·", rl.copy()), 0.4)
        self.play(fig.animate.set_opacity(0.12), *self.right(concl2), *self.say(
            r"The same holds for the other part: 5 times 2 is 4 plus 6.", "II.3"), run_time=1.0)
        self.play(mn.FadeIn(other), run_time=0.8)
        self.hold()
        self.play(mn.FadeOut(other), fig.animate.set_opacity(1), run_time=0.8)

        self._front = None
        c = mn.ValueTracker(3.0)
        live = mn.always_redraw(lambda: mn.VGroup(
            f.rect(0, 0, c.get_value(), c.get_value(), R), f.rect(c.get_value(), 0, 5, c.get_value(), Y),
            f.outline(0, 0, 5, c.get_value(), K, 3), f.seg((c.get_value(), 0), (c.get_value(), c.get_value())),
            f.path([("B", c.get_value()), ("R", 5 - c.get_value())], (0, 0), (1, 0))))
        nS = mn.DecimalNumber(9, num_decimal_places=2, font_size=34, color=OB.BYRNE_INK)
        nY = mn.DecimalNumber(6, num_decimal_places=2, font_size=34, color=OB.BYRNE_INK)
        nW = mn.DecimalNumber(15, num_decimal_places=2, font_size=34, color=OB.BYRNE_INK)
        nS.add_updater(lambda m: m.set_value(c.get_value() ** 2))
        nY.add_updater(lambda m: m.set_value(c.get_value() * (5 - c.get_value())))
        nW.add_updater(lambda m: m.set_value(5 * c.get_value()))
        ro = fit_right(mn.VGroup(mn.VGroup(small_sq(R), words("=", 34), nS).arrange(mn.RIGHT, buff=0.25),
                                 mn.VGroup(small_sq(Y), words("=", 34), nY).arrange(mn.RIGHT, buff=0.25),
                                 mn.VGroup(words("5 × part =", 30), nW).arrange(mn.RIGHT, buff=0.25)
                                 ).arrange(mn.DOWN, buff=0.35, aligned_edge=mn.LEFT), 0.8)
        self.remove(fig)
        self.add(live)
        self.play(*self.right(ro), *self.say(r"Check: move the cut. Square plus strip is always 5 times the part.",
                                             "check"), run_time=0.8)
        self.play(c.animate.set_value(4.0), run_time=2.0)
        self.play(c.animate.set_value(1.5), run_time=2.5)
        self.play(c.animate.set_value(3.0), run_time=1.5)
        for m in (nS, nY, nW):
            m.clear_updaters()
        live.clear_updaters()
        self.hold()
        AE = shoelace([P["B"], P["A"], P["F"], P["E"]]); S = shoelace([P["B"], P["C"], P["D"], P["E"]])
        Yv = shoelace([P["C"], P["A"], P["F"], P["D"]])
        self.check_numbers([("parts 3 and 2", "whole 5", True),
                            ("5 × 3", f"{AE:.0f} = {S:.0f} + {Yv:.0f}", abs(AE - S - Yv) < 1e-9),
                            ("5 × 2", f"{5 * 2} = 4 + 6", 5 * 2 == 4 + 6)],
                           r"With small numbers: 15 is 9 + 6, and 10 is 4 + 6.")
        self.ending(r"Whole times a part: the part's square, plus the rectangle of the parts.", "II.3")


# ============================================================================== II.4
def ii4_construction():
    """Lettered as Joyce, laid out as Byrne p. 84: B bottom-left, C, A bottom-right; CB = 3 blue, AC = 2 red."""
    con = OB.Construction("II.4")
    cb, ac = 3.0, 2.0; ab = cb + ac
    con.point("B", (0, 0)); con.point("C", (cb, 0)); con.point("A", (ab, 0))
    con.join("B", "C", Bl, cite="given"); con.join("C", "A", R, cite="given")
    con.point("D", (ab, ab), cite="I.46"); con.point("E", (0, ab), cite="I.46")
    for p, q in (("A", "D"), ("D", "E"), ("E", "B")):
        con.join(p, q, None, cite="I.46")
    con.join("B", "D", None, cite="Post. 1")
    con.point("F", (cb, ab), cite="I.31")
    G = OB.line_line(con["C"], con["F"], con["B"], con["D"])
    con.point("G", G, cite="I.31"); con.join("C", "F", None, cite="I.31")
    con.point("K", (0, G[1]), cite="I.31"); con.point("H", (ab, G[1]), cite="I.31"); con.join("K", "H", None, cite="I.31")
    P = con.points
    con.equal("angle ABD = angle ADB (I.5)", con.angle("A", "B", "D"), con.angle("A", "D", "B"))
    con.equal("angle CGB = angle ADB (I.29)", con.angle("C", "G", "B"), con.angle("A", "D", "B"))
    con.equal("CG = CB (I.6)", con.length("C", "G"), con.length("C", "B"))
    con.check("CGKB is a square (I.34, I.29)", is_rect([P["B"], P["C"], P["G"], P["K"]])
              and abs(con.length("C", "G") - con.length("C", "B")) < 1e-9)
    con.check("GHDF is a square on HG = AC", is_rect([P["G"], P["H"], P["D"], P["F"]])
              and abs(con.length("G", "H") - con.length("A", "C")) < 1e-9
              and abs(con.length("G", "F") - con.length("G", "H")) < 1e-9)
    ag = shoelace([P["C"], P["A"], P["H"], P["G"]]); ge = shoelace([P["K"], P["G"], P["F"], P["E"]])
    con.equal("complements equal (I.43)", ag, ge)
    con.equal("complement = AC·CB = 6", ag, ac * cb)
    con.equal("25 = 9 + 4 + 2·6", ab ** 2, cb ** 2 + ac ** 2 + 2 * ac * cb)
    con.equal("WT1 13", cb ** 2 + ac ** 2, 13); con.equal("WT2 19", cb ** 2 + ac ** 2 + ac * cb, 19)
    con.check("WT3 cross at 2.5: no piece is a square", all(w != 2.5 and (5 - 2.5) != w for w in (3, 2)))
    con.equal("moving C=4: 16 + 1 + 8 = 25", 16 + 1 + 2 * 4, 25)
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


class II4SquareOfASum(Film):
    NUM, NAME = 4, "Square of a Sum"
    ENUN = ("If a straight line be divided into any two parts, the square of the whole line is equal to the squares "
            "of the parts, together with twice the rectangle contained by the parts.")

    def construct(self):
        self.setup_film()
        con = ii4_construction(); P = con.points
        f = Fig((-6.0, -2.3), 0.85)
        self.title()

        def pieces(cx=3.0, gy=None):
            gy = cx if gy is None else gy
            return mn.VGroup(f.rect(0, 0, cx, gy, Bl), f.rect(cx, gy, 5, 5, R), f.rect(cx, 0, 5, gy, Y),
                             f.rect(0, gy, cx, 5, Y))
        line = f.path([("B", 3), ("R", 2)], (0, 0), (1, 0))
        whole, bl, rl = gline(("B", 3), ("R", 2)), gline(("B", 3)), gline(("R", 2))
        stmt = fit_right(row(whole, sup2(), "=", bl, sup2(), "+", rl, sup2(), "+", "twice", bl.copy(), "·", rl.copy()), 1.2)
        self.play(mn.Create(line), *self.right(stmt), *self.say(
            r"Is the square on the whole the two squares, plus twice the rectangle?", "II.4"), run_time=1.4)
        self.hold()
        sides = mn.VGroup(f.seg(P["A"], P["D"]), f.seg(P["D"], P["E"]), f.seg(P["E"], P["B"]))
        fig = mn.VGroup(sides.copy(), line)
        self.play(mn.FadeIn(fig[0]), run_time=0.6)
        w1 = mn.VGroup(f.rect(0, 0, 3, 3, Bl), f.rect(3, 3, 5, 5, R), f.outline(3, 0, 5, 3), f.outline(0, 3, 3, 5),
                       f.num((1.5, 1.5), "9", OB.BYRNE_BG), f.num((4, 4), "4", OB.BYRNE_BG))
        self.wrong_turn(1, fig, w1, "Just the two squares", "9 + 4 = 13, not 25",
                        r"Wrong turn: just the two squares. That makes 13; two corners are empty.", "a guess")
        w2 = mn.VGroup(f.rect(0, 0, 3, 3, Bl), f.rect(3, 3, 5, 5, R), f.rect(3, 0, 5, 3, Y), f.outline(0, 3, 3, 5),
                       f.num((1.5, 4), "?", R))
        self.wrong_turn(2, fig, w2, "Only one rectangle", "9 + 4 + 6 = 19, not 25",
                        r"Wrong turn: add one rectangle. There are two, and they are equal.", "I.43")
        w3 = mn.VGroup(pieces(3, 2.5), f.seg((0, 2.5), (5, 2.5)), f.seg((3, 0), (3, 5)), f.seg((0, 0), (5, 5)),
                       f.num((1.5, 1.25), "7.5", OB.BYRNE_BG))
        self.wrong_turn(3, fig, w3, "Cross anywhere", "3 × 2.5 = 7.5, not 9",
                        r"Wrong turn: draw the cross off the diagonal. Then no piece is a square.", "I.6")
        self.score(fig, [("Just the two squares: 13", False), ("Only one rectangle: 19", False),
                         ("Cross anywhere: 7.5, not 9", False), ("Diagonal, then parallels: 25", True)],
                   r"The cross must go through the diagonal.")
        self.play(mn.FadeOut(fig[0]), *self.say(
            r"Given: the line cut into \byB{blue} and \byR{red}.", "given"), run_time=0.8)
        self.hold()
        sq = pieces()
        st1 = fit_right(row("Describe", OB.glyph_of(mn.Square(1, stroke_color=K, stroke_width=4), 0.45), cite="I.46"), 2.4)
        self.step([mn.Create(sides, run_time=1.6), *self.right(st1)], r"On the whole line, describe a square.", "I.46",
                  rt=1.6)
        bd = f.seg(P["B"], P["D"])
        st2 = fit_right(row("draw", gline(("K", 4)), cite="Post. 1"), 1.5)
        grp = mn.VGroup(st1, st2); self._right = grp
        self.step([mn.Create(bd), mn.FadeIn(st2)], r"Draw the diagonal.", "Post. 1")
        cf = f.seg((3, 0), (3, 5))
        st3 = fit_right(row("and", gline(("K", 2.5)), "∥", gline(("K", 2.5)), ",", gline(("K", 2.5)), "∥",
                            gline(("K", 2.5)), cite="I.31"), 0.6)
        grp.add(st3)
        self.step([mn.Create(cf), mn.FadeIn(st3)], r"Through the cut, draw a parallel to the side; it crosses the diagonal.",
                  "I.31")
        kh = f.seg(P["K"], P["H"])
        self.play(mn.Create(kh), *self.say(r"Through that crossing, draw a parallel to the line.", "I.31"), run_time=1.0)
        self.play(mn.FadeIn(sq), run_time=0.8)
        self.bring_to_front(sides, bd, cf, kh, line)
        self.hold()
        fig = mn.VGroup(sq, sides, bd, cf, kh, line)
        self._front = mn.VGroup(sides, bd, cf, kh, line)
        # proof with angles
        wY = OB.byrne_angle(f.p(P["A"]), f.p(P["B"]), f.p(P["D"]), Y, radius=0.55)
        wB = OB.byrne_angle(f.p(P["A"]), f.p(P["D"]), f.p(P["B"]), Bl, radius=0.55)
        wR = OB.byrne_angle(f.p(P["C"]), f.p(P["G"]), f.p(P["B"]), R, radius=0.45)
        aY, aB, aR = OB.glyph_angle(Y, 45), OB.glyph_angle(Bl, 45), OB.glyph_angle(R, 45)
        r1 = row(aB, "=", aY, cite="I.5")
        r2 = row(aB.copy(), "=", aR, cite="I.29")
        r3 = row("∴", aY.copy(), "=", aR.copy())
        self.rows_at([r1, r2, r3], top=2.4, gap=1.0)
        self.step([mn.FadeIn(wY), mn.FadeIn(wB), *self.right(r1)],
                  r"The square's sides are equal, so the angles at the ends of the diagonal are equal.", "I.5")
        g = mn.VGroup(r1, r2); self._right = g
        self.step([mn.FadeIn(wR), mn.FadeIn(r2)], r"The line through the cut is parallel to the side: the \byR{red} angle equals the \byB{blue}.", "I.29")
        g.add(r3)
        self.step([mn.FadeIn(r3)], r"So the \byYt{yellow} and \byR{red} angles are equal.", "C.N. 1")
        gB, gR, gY = OB.glyph_of(sq[0], 0.5), OB.glyph_of(sq[1], 0.4), OB.glyph_of(sq[2], 0.45)
        r4 = row(gB, "=", bl.copy(), sup2(), cite="I.6, I.29, I.34")
        r5 = row(gR, "=", rl.copy(), sup2())
        r6 = row(gY, "=", gY.copy(), "=", bl.copy(), "·", rl.copy(), cite="I.43")
        self.rows_at([r4, r5, r6], top=2.4, gap=1.1)
        self.step(self.right(r4, extra=[mn.FadeOut(wY), mn.FadeOut(wR), mn.FadeOut(wB), ind(sq[0], 1.03)]),
                  r"Then two sides are equal, and the angles are right: the \byB{blue} figure is a square.", "I.6")
        g = mn.VGroup(r4, r5); self._right = g
        self.step([mn.FadeIn(r5), ind(sq[1], 1.05)],
                  r"For the same reasons the \byR{red} figure is the square on the red part.", "I.34")
        g.add(r6)
        self.step([mn.FadeIn(r6), ind(sq[2], 1.03), ind(sq[3], 1.03)],
                  r"The two \byYt{yellow} complements are equal; each is blue by red.", "I.43")
        concl = fit_right(row("∴", whole.copy(), sup2(), "=", bl.copy(), sup2(), "+", rl.copy(), sup2(), "+", "twice",
                              bl.copy(), "·", rl.copy()), 0.4)
        self.step(self.right(concl), r"So the square on the whole is both squares, plus twice the rectangle.", "II.4")

        self._front = None
        c = mn.ValueTracker(3.0)
        live = mn.always_redraw(lambda: mn.VGroup(pieces(c.get_value()), f.seg((c.get_value(), 0), (c.get_value(), 5)),
                                                  f.seg((0, c.get_value()), (5, c.get_value())),
                                                  f.path([("B", c.get_value()), ("R", 5 - c.get_value())], (0, 0), (1, 0))))
        nums = [mn.DecimalNumber(v, num_decimal_places=2, font_size=34, color=OB.BYRNE_INK) for v in (9, 4, 12, 25)]
        nums[0].add_updater(lambda m: m.set_value(c.get_value() ** 2))
        nums[1].add_updater(lambda m: m.set_value((5 - c.get_value()) ** 2))
        nums[2].add_updater(lambda m: m.set_value(2 * c.get_value() * (5 - c.get_value())))
        nums[3].add_updater(lambda m: m.set_value(nums[0].get_value() + nums[1].get_value() + nums[2].get_value()))
        ro = fit_right(mn.VGroup(mn.VGroup(small_sq(Bl), words("=", 34), nums[0]).arrange(mn.RIGHT, buff=0.25),
                                 mn.VGroup(small_sq(R), words("=", 34), nums[1]).arrange(mn.RIGHT, buff=0.25),
                                 mn.VGroup(small_sq(Y), small_sq(Y), words("=", 34), nums[2]).arrange(mn.RIGHT, buff=0.2),
                                 mn.VGroup(words("total =", 30), nums[3]).arrange(mn.RIGHT, buff=0.25)
                                 ).arrange(mn.DOWN, buff=0.35, aligned_edge=mn.LEFT), 0.8)
        self.remove(sq, cf, kh, line)
        self.add(live); self.bring_to_front(sides, bd)
        self.play(*self.right(ro), *self.say(r"Check: move the cut. The four pieces always make 25.", "check"), run_time=0.8)
        self.play(c.animate.set_value(4.0), run_time=2.0)
        self.play(c.animate.set_value(1.5), run_time=2.5)
        self.play(c.animate.set_value(3.0), run_time=1.5)
        for m in nums:
            m.clear_updaters()
        live.clear_updaters()
        self.hold()
        b2 = shoelace([P["B"], P["C"], P["G"], P["K"]]); r2v = shoelace([P["G"], P["H"], P["D"], P["F"]])
        y1 = shoelace([P["C"], P["A"], P["H"], P["G"]]); y2 = shoelace([P["K"], P["G"], P["F"], P["E"]])
        self.check_numbers([("parts 3 and 2", "whole 5", True),
                            ("square on the whole", f"{shoelace([P['B'], P['A'], P['D'], P['E']]):.0f}", True),
                            ("9 + 4 + 2 × 6", f"{b2:.0f} + {r2v:.0f} + {y1:.0f} + {y2:.0f} = {b2 + r2v + y1 + y2:.0f}",
                             abs(b2 + r2v + y1 + y2 - 25) < 1e-9)],
                           r"With small numbers: 25 is 9 + 4 + 12.")
        self.ending(r"Two squares on the diagonal, two equal rectangles off it.", "II.4")


# ============================================================================== II.5
def ii5_construction():
    """Lettered as Joyce, laid out as Byrne p. 85 (line vertical): B top, D, C, A bottom.
    DB = 3 red, CD = 2 blue, CA = 5 yellow; C bisects AB."""
    con = OB.Construction("II.5")
    con.point("A", (0, 0)); con.point("C", (0, 5)); con.point("D", (0, 7)); con.point("B", (0, 10))
    con.join("B", "D", R, cite="given"); con.join("D", "C", Bl, cite="given"); con.join("C", "A", Y, cite="given")
    con.point("E", (5, 5), cite="I.46"); con.point("F", (5, 10), cite="I.46")
    for p, q in (("C", "E"), ("E", "F"), ("F", "B")):
        con.join(p, q, None, cite="I.46")
    con.join("B", "E", None, cite="Post. 1")
    Hx = OB.line_line(con["D"], (5, 7), con["B"], con["E"])
    con.point("H", Hx, cite="I.31"); con.point("G", (5, 7), cite="I.31"); con.join("D", "G", None, cite="I.31")
    con.point("M", (Hx[0], 10), cite="I.31"); con.point("L", (Hx[0], 5), cite="I.31"); con.point("K", (Hx[0], 0), cite="I.31")
    con.join("M", "K", None, cite="I.31"); con.join("A", "K", None, cite="I.31")
    P = con.points
    a = lambda *n: shoelace([P[x] for x in n])
    con.equal("C bisects AB", con.length("A", "C"), con.length("C", "B"))
    con.check("CEFB is a square (I.46)", is_rect([P["C"], P["E"], P["F"], P["B"]]) and abs(con.length("C", "E") - 5) < 1e-9)
    con.equal("CH = HF (I.43)", a("C", "D", "H", "L"), a("H", "G", "F", "M"))
    con.equal("CM = DF", a("C", "L", "M", "B"), a("D", "G", "F", "B"))
    con.equal("AL = CM (I.36)", a("A", "K", "L", "C"), a("C", "L", "M", "B"))
    con.equal("AH = AD·DB = 21", a("A", "K", "H", "D"), con.length("A", "D") * con.length("D", "B"))
    con.equal("gnomon = AH", a("C", "E", "F", "B") - a("L", "E", "G", "H"), a("A", "K", "H", "D"))
    con.check("LG is a square on CD", is_rect([P["L"], P["E"], P["G"], P["H"]])
              and abs(con.length("L", "E") - con.length("C", "D")) < 1e-9
              and abs(con.length("E", "G") - con.length("C", "D")) < 1e-9)
    con.check("DM is a square on DB", abs(con.length("D", "H") - con.length("D", "B")) < 1e-9)
    con.equal("AD·DB + CD² = CB²", con.length("A", "D") * con.length("D", "B") + con.length("C", "D") ** 2,
              con.length("C", "B") ** 2)
    con.equal("WT1 21", 7 * 3, 21); con.equal("WT2 29", 25 + 4, 29)
    con.check("WT3 AL (15) ≠ HF (6)", abs(a("A", "K", "L", "C") - a("H", "G", "F", "M")) > 1)
    con.equal("moving CD=1: 6·4 + 1", 6 * 4 + 1, 25); con.equal("moving CD=4: 9·1 + 16", 9 * 1 + 16, 25)
    con.equal("Joyce quadratic: 5 ± √(25 − 21)", (5 + np.sqrt(25 - 21)) * (5 - np.sqrt(25 - 21)), 21)
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


class II5EqualAndUnequalCuts(Film):
    NUM, NAME = 5, "Equal and Unequal Cuts"
    ENUN = ("If a straight line be divided into two equal parts and also into two unequal parts, the rectangle "
            "contained by the unequal parts, together with the square of the line between the points of section, "
            "is equal to the square of half that line.")

    def construct(self):
        self.setup_film()
        con = ii5_construction(); P = con.points
        f = Fig((-4.6, -2.45), 0.54)
        self.title()

        def parts(dd=2.0, black=True):
            hx, dy = 5 - dd, 5 + dd
            g = mn.VGroup(f.rect(0, dy, hx, 10, Bl), f.rect(hx, dy, 5, 10, Y), f.rect(0, 5, hx, dy, Y),
                          f.rect(hx, 5, 5, dy, R))
            if black:
                g.add(f.rect(0, 0, hx, 5, K))
            return g
        line = f.path([("R", 3), ("B", 2), ("Y", 5)], (0, 10), (0, -1))
        rl, bl, yl = gline(("R", 3)), gline(("B", 2)), gline(("Y", 5))
        by, rb = gline(("B", 2), ("Y", 5)), gline(("R", 3), ("B", 2))
        stmt = fit_right(row(rl, "·", by, "+", bl, sup2(), "=", yl, sup2(), "=", rb, sup2()), 1.2)
        self.play(mn.Create(line), *self.right(stmt), *self.say(
            r"Unequal parts' rectangle plus the square between the cuts: is it the half-square?", "II.5"), run_time=1.4)
        self.hold()
        sq = mn.VGroup(f.seg(P["C"], P["E"]), f.seg(P["E"], P["F"]), f.seg(P["F"], P["B"]))
        fig = mn.VGroup(sq.copy(), line)
        self.play(mn.FadeIn(fig[0]), run_time=0.6)
        w1 = mn.VGroup(f.rect(0, 0, 3, 7, K, 0.9), f.num((1.5, 3.5), "21", OB.BYRNE_BG),
                       f.outline(0, 5, 5, 10), f.num((3.9, 8.6), "25", R))
        self.wrong_turn(1, fig, w1, "Forget the middle square", "7 × 3 = 21, not 25",
                        r"Wrong turn: the rectangle alone is 21. The square on the half is 25.", "a guess")
        w2 = mn.VGroup(f.rect(0, 0, 3, 7, K, 0.9), f.num((1.5, 3.5), "21", OB.BYRNE_BG), f.rect(5.6, 5, 7.6, 7, R),
                       f.num((6.6, 6), "4", OB.BYRNE_BG))
        self.wrong_turn(2, fig, w2, "Add on the wrong side", "25 + 4 = 29, not 21",
                        r"Wrong turn: add the small square to the big one. That makes 29.", "a guess")
        w3 = mn.VGroup(f.rect(0, 0, 3, 5, K), f.rect(3, 7, 5, 10, Y), f.num((1.5, 2.5), "15", OB.BYRNE_BG),
                       f.num((4, 8.5), "6"))
        self.wrong_turn(3, fig, w3, "Black = complement?", "15 is not 6",
                        r"Wrong turn: call the black rectangle equal to a complement. I.43 does not say so.", "I.43")
        self.score(fig, [("Forget the square: 21", False), ("Wrong side: 29", False),
                         ("Black = complement: 15, 6", False), ("Gnomon plus square: 25", True)],
                   r"Turn the rectangle into a gnomon, then add the small square.")
        self.play(mn.FadeOut(fig[0]), *self.say(
            r"Given: a line cut equally between \byB{blue} and \byYt{yellow}, and unequally between \byR{red} and \byB{blue}.",
            "given"), run_time=0.8)
        self.hold()
        st1 = fit_right(row("Describe", OB.glyph_of(parts(black=False), 0.5), cite="I.46"), 2.4)
        self.step([mn.Create(sq, run_time=1.6), *self.right(st1)], r"On the upper half, describe a square.", "I.46", rt=1.6)
        be = f.seg(P["B"], P["E"])
        st2 = fit_right(row("draw", gline(("K", 3)), cite="Post. 1"), 1.5)
        grp = mn.VGroup(st1, st2); self._right = grp
        self.step([mn.Create(be), mn.FadeIn(st2)], r"Draw its diagonal.", "Post. 1")
        dg, mk = f.seg(P["D"], P["G"]), f.seg(P["M"], P["L"])
        top4 = parts(black=False)
        st3 = fit_right(row("and", gline(("K", 2)), "∥", gline(("K", 2)), "three times", cite="I.31"), 0.6)
        grp.add(st3)
        self.play(mn.Create(dg), mn.Create(mk), mn.FadeIn(st3), *self.say(
            r"Through the unequal cut draw a parallel, and through its crossing another.", "I.31"), run_time=1.2)
        self.play(mn.FadeIn(top4), run_time=0.8); self.bring_to_front(sq, be, dg, mk, line)
        self.hold()
        lk, ak = f.seg(P["L"], P["K"]), f.seg(P["A"], P["K"])
        blk = f.rect(0, 0, 3, 5, K)
        self.play(mn.Create(lk), mn.Create(ak), *self.say(r"Draw the second line on down, and close it off at the bottom.",
                                                          "I.31"), run_time=1.0)
        self.play(mn.FadeIn(blk), run_time=0.6); self.bring_to_front(line)
        self.hold()
        self.play(*self.say(r"\byB{Blue} is the square on the red piece; \byR{red} is the square on the blue piece."),
                  run_time=0.6)
        self.hold()
        fig = mn.VGroup(top4, blk, sq, be, dg, mk, lk, ak, line)
        self._front = mn.VGroup(sq, be, dg, mk, lk, ak, line)
        gBlk, gCol = OB.glyph_of(blk, 0.6), OB.glyph_of(mn.VGroup(top4[0], top4[2]), 0.6)
        gY1, gY2 = OB.glyph_of(top4[2], 0.3), OB.glyph_of(top4[1], 0.45)
        gGn = OB.glyph_of(mn.VGroup(top4[0], top4[1], top4[2]), 0.55)
        gYK = OB.glyph_of(mn.VGroup(top4[2].copy(), blk.copy()), 0.7)
        r1 = row(gBlk, "=", gCol, cite="I.36")
        r2 = row(gY1, "=", gY2, cite="I.43")
        r3 = row("∴", gGn, "=", gYK, "=", rl.copy(), "·", by.copy(), cite="C.N. 2")
        self.rows_at([r1, r2, r3], top=2.3, gap=1.35)
        self.step(self.right(r1) + [ind(blk, 1.03)],
                  r"The two halves are equal, so the black rectangle equals the column above it.", "I.36")
        g = mn.VGroup(r1, r2); self._right = g
        self.step([mn.FadeIn(r2), ind(top4[1], 1.05), ind(top4[2], 1.05)],
                  r"The two \byYt{yellow} complements are equal.", "I.43")
        g.add(r3)
        self.step([mn.FadeIn(r3)], r"So the gnomon equals black plus the lower yellow: red by blue-and-yellow.", "C.N. 2")
        gR, gS = OB.glyph_of(top4[3], 0.4), OB.glyph_of(top4, 0.55)
        r4 = row(gR, "=", bl.copy(), sup2(), cite="II.4")
        r5 = row(gS, "=", rb.copy(), sup2())
        r6 = row(gS.copy(), "=", OB.glyph_of(mn.VGroup(top4[3].copy(), top4[2].copy(), blk.copy()), 0.7), cite="C.N. 2")
        self.rows_at([r4, r5, r6], top=2.3, gap=1.3)
        self.step(self.right(r4) + [ind(top4[3], 1.08)],
                  r"The \byR{red} figure is the square on the blue piece.", "II.4")
        g = mn.VGroup(r4, r5); self._right = g
        self.step([mn.FadeIn(r5)], r"The whole figure is the square on the half line.", "I.46")
        g.add(r6)
        self.step([mn.FadeIn(r6)], r"Add \byR{red} to both: the half-square is the rectangle plus the red square.", "C.N. 2")
        concl = fit_right(row("∴", rl.copy(), "·", by.copy(), "+", bl.copy(), sup2(), "=", yl.copy(), sup2(), "=",
                              rb.copy(), sup2()), 0.4)
        self.step(self.right(concl), r"So the rectangle of the unequal parts, plus the middle square, is the half-square.",
                  "II.5")

        self._front = None
        dd = mn.ValueTracker(2.0)
        live = mn.always_redraw(lambda: mn.VGroup(
            parts(dd.get_value()), f.seg((0, 5 + dd.get_value()), (5, 5 + dd.get_value())),
            f.seg((5 - dd.get_value(), 10), (5 - dd.get_value(), 0)), f.seg((0, 0), (5 - dd.get_value(), 0)),
            f.path([("R", 5 - dd.get_value()), ("B", dd.get_value()), ("Y", 5)], (0, 10), (0, -1))))
        nums = [mn.DecimalNumber(v, num_decimal_places=2, font_size=34, color=OB.BYRNE_INK) for v in (21, 4, 25)]
        nums[0].add_updater(lambda m: m.set_value((5 + dd.get_value()) * (5 - dd.get_value())))
        nums[1].add_updater(lambda m: m.set_value(dd.get_value() ** 2))
        nums[2].add_updater(lambda m: m.set_value(nums[0].get_value() + nums[1].get_value()))
        ro = fit_right(mn.VGroup(mn.VGroup(words("AD · DB =", 30), nums[0]).arrange(mn.RIGHT, buff=0.25),
                                 mn.VGroup(small_sq(R), words("=", 34), nums[1]).arrange(mn.RIGHT, buff=0.25),
                                 mn.VGroup(words("total =", 30), nums[2]).arrange(mn.RIGHT, buff=0.25)
                                 ).arrange(mn.DOWN, buff=0.35, aligned_edge=mn.LEFT), 0.8)
        self.remove(top4, blk, dg, mk, lk, ak, line)
        self.add(live); self.bring_to_front(sq, be)
        self.play(*self.right(ro), *self.say(r"Check: move the unequal cut. Rectangle plus square stays 25.", "check"),
                  run_time=0.8)
        self.play(dd.animate.set_value(1.0), run_time=2.0)
        self.play(dd.animate.set_value(4.0), run_time=2.5)
        self.play(dd.animate.set_value(2.0), run_time=1.5)
        for m in nums:
            m.clear_updaters()
        live.clear_updaters()
        self.hold()
        AD, DB, CD, CB = (con.length(*s) for s in (("A", "D"), ("D", "B"), ("C", "D"), ("C", "B")))
        self.check_numbers([("AD, DB, CD", f"{AD:.0f}, {DB:.0f}, {CD:.0f}", True),
                            ("7 × 3 + 2 × 2", f"{AD * DB + CD ** 2:.0f}", abs(AD * DB + CD ** 2 - 25) < 1e-9),
                            ("half-square 5 × 5", f"{CB ** 2:.0f}", True),
                            ("sum 10, product 21", "5 ± 2 = 7 and 3", True)],
                           r"With small numbers: 21 + 4 is 25. Two numbers adding to 10 with product 21 are 7 and 3.")
        self.ending(r"The unequal parts' rectangle is the half-square minus the square between the cuts.", "II.5")
