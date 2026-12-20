"""Euclid Book II, Definitions 1-2, on Oliver_Byrne_theme.py.
Built from the storyboard "Euclid Book II Definitions Byrne storyboard" (31 frames), on the lines of the
Book I film "I.0a The 35 Definitions": title, one-figure hook, act bar, definition cards with Byrne's
wording on the right and a corner tag, three wrong turns spread through the film, moving check,
small-number panel, recap, bridge line, "Definitions I-II" end card.

Render:  manim -qh II0_definitions.py II0TheTwoDefinitions -o "II.0a The 2 Definitions"
Preview: BYRNE_PREVIEW=1 manim -ql II0_definitions.py II0TheTwoDefinitions
"""
import math
import numpy as np
import manim as mn
import Oliver_Byrne_theme as OB
from book2_common import BookIIScene, fit_right, cross_by, words, gline, K, Y, R, Bl, INK, MUTED, BG

OB.series_config()            # module level: 1080p, 60 fps, page white

PALE = OB.BYRNE_PALE
RULE = OB.BYRNE_RULE
BYRNE1 = ("A rectangle or a right angled parallelogram is said to be contained "
          "by any two of its adjacent or conterminous sides.")
BYRNE2 = ("In a parallelogram, the figure composed of one of the parallelograms about the diagonal, "
          "together with the two complements, is called a Gnomon.")


# ================================================================ recorded constructions
U1 = 1.0                                   # Def. 1: one unit
O1 = (-5.0, -1.75)                         # lower-left corner of the rectangle


def def1_con(kind="rect"):
    """Def. 1 figures: 'rect' 3 by 2, 'lean' same sides at 60 degrees, 'square' 3 by 3."""
    con = OB.Construction(f"Def. 1 {kind}")
    con.point("A", O1)
    con.point("B", (O1[0] + 3 * U1, O1[1]))
    if kind == "lean":
        d = (2 * U1 * math.cos(math.radians(60)), 2 * U1 * math.sin(math.radians(60)))
    elif kind == "square":
        d = (0, 3 * U1)
    else:
        d = (0, 2 * U1)
    con.point("D", OB.vadd(con["A"], d))
    con.point("C", OB.vadd(con["B"], d))
    con.join("A", "B", K, cite="given")
    con.join("A", "D", R, cite="given")
    con.join("B", "C", None); con.join("D", "C", None)
    area = OB.dist(con["A"], con["B"]) * abs(d[1]) / U1 ** 2
    con.equal("black = 3", con.length("A", "B") / U1, 3.0)
    if kind == "rect":
        con.equal("red = 2", con.length("A", "D") / U1, 2.0)
        con.equal("right angle at the corner", con.angle("B", "A", "D"), 90.0)
        con.equal("black . red = 6", area, 6.0)
    elif kind == "lean":
        con.equal("red still 2", con.length("A", "D") / U1, 2.0)
        con.equal("angle 60", con.angle("B", "A", "D"), 60.0)
        con.equal("area 3 sqrt 3", area, 3 * math.sqrt(3))
        con.check("area is not 6", abs(area - 6) > 0.5)
    else:
        con.equal("red = black = 3", con.length("A", "D") / U1, 3.0)
        con.equal("square 9", area, 9.0)
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    con.area = area
    return con


U2 = 0.75                                  # Def. 2: one unit
O2 = (-5.95, -2.15)
LEAN2 = 0.3                                # the parallelogram leans 0.3 units right per unit up


def pt2(u, v):
    return (O2[0] + U2 * (u + LEAN2 * v), O2[1] + U2 * v)


def area_of(con, names):
    pts = [con[n] for n in names]
    s = sum(pts[i][0] * pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0] * pts[i][1] for i in range(4))
    return abs(s) / 2 / U2 ** 2


PIECES = {"bl": "AGEH", "br": "GBKE", "tr": "EKCL", "tl": "HELD"}


def def2_con(k=3.0, off_v=None):
    """Parallelogram base 5, height 5. E on the diagonal at k/5 (or at (k, off_v) for wrong turn 2);
    parallels through E (I.31) cut it into four pieces."""
    con = OB.Construction("Def. 2")
    con.point("A", pt2(0, 0)); con.point("B", pt2(5, 0)); con.point("C", pt2(5, 5)); con.point("D", pt2(0, 5))
    for p, q in ("AB", "BC", "CD", "DA"):
        con.join(p, q, None)
    con.join("A", "C", None, cite="diagonal")
    E = OB.lerp(con["A"], con["C"], k / 5) if off_v is None else pt2(k, off_v)
    con.point("E", E, cite="on the diagonal" if off_v is None else "off the diagonal")
    con.parallel_through("E", "A", "B", "_ex")
    con.meet_lines("E", "_ex", "A", "D", "H"); con.meet_lines("E", "_ex", "B", "C", "K")
    con.parallel_through("E", "A", "D", "_ey")
    con.meet_lines("E", "_ey", "A", "B", "G"); con.meet_lines("E", "_ey", "D", "C", "L")
    a = {p: area_of(con, n) for p, n in PIECES.items()}
    whole = area_of(con, "ABCD")
    con.equal("whole = 25", whole, 25.0)
    con.equal("pieces fill the whole", sum(a.values()), whole)
    on = abs(OB.cross(OB.vsub(con["C"], con["A"]), OB.vsub(con["E"], con["A"]))) < 1e-9
    if off_v is None:
        con.check("E on the diagonal", on)
        con.equal("blue = k^2", a["bl"], k * k)
        con.equal("red = (5-k)^2", a["tr"], (5 - k) ** 2)
        con.equal("complements equal (I.43)", a["tl"], a["br"])
        con.equal("gnomon blue+yellows = whole - red", a["bl"] + a["tl"] + a["br"], whole - a["tr"])
        con.equal("gnomon red+yellows = whole - blue", a["tr"] + a["tl"] + a["br"], whole - a["bl"])
    else:
        con.check("E off the diagonal", not on)
        con.check("'complements' unequal", abs(a["tl"] - a["br"]) > 1)
    con.assert_all()
    con.a, con.whole = a, whole
    return con


# ================================================================ small pieces of the picture
def def_text(num, text, width=5.5, size=24, per_line=36):
    lines, cur = [], ""
    for w in text.split():
        if len(cur) + len(w) + 1 > per_line and cur:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    lines.append(cur)
    head = words(f"Def. {num}", 24, MUTED)
    body = mn.VGroup(*[words(l, size, INK, slant=True) for l in lines]).arrange(mn.DOWN, buff=0.1, aligned_edge=mn.LEFT)
    g = mn.VGroup(head, body).arrange(mn.DOWN, buff=0.18, aligned_edge=mn.LEFT)
    if g.width > width:
        g.scale_to_fit_width(width)
    g.to_edge(mn.UP, buff=0.75).align_to(mn.RIGHT * 0.95, mn.LEFT)
    return g


def swatch(col, w=0.26, h=0.36):
    return mn.Rectangle(width=w, height=h, fill_color=col, fill_opacity=1, stroke_width=0)


def swatches(*cols):
    return mn.VGroup(*[swatch(c, 0.2) for c in cols]).arrange(mn.RIGHT, buff=0)


def num(s, size=32):
    return words(s, size, INK)


def eqn(*tokens, size=32):
    parts = [num(t, size) if isinstance(t, str) else t for t in tokens]
    return mn.VGroup(*parts).arrange(mn.RIGHT, buff=0.16)


def sq2(col):
    g = gline((col, 2))
    two = words("2", 22).next_to(g, mn.RIGHT, buff=0.04).align_to(g, mn.UP).shift(mn.UP * 0.14)
    return mn.VGroup(g, two)


def act_bar(active=None):
    out = mn.VGroup()
    for name in ("Rectangle", "Gnomon"):
        t = words(name, 28)
        box = mn.RoundedRectangle(corner_radius=0.06, width=t.width + 0.5, height=0.62,
                                  stroke_color=K if name == active else RULE,
                                  stroke_width=3.5 if name == active else 1.6)
        out.add(mn.VGroup(box, t.move_to(box)))
    return out.arrange(mn.RIGHT, buff=0.3)


def polys(con, names, cols, ops=None):
    ops = ops or {}
    return mn.VGroup(*[OB.byrne_polygon([con[n] for n in PIECES[p]], cols[p], ops.get(p, 1.0)) for p in names])


def outline(con, dashed_diag=True, diag=True):
    g = mn.VGroup(*[OB.byrne_segment(con[p], con[q], K, width=3) for p, q in ("AB", "BC", "CD", "DA")])
    if diag:
        g.add(OB.byrne_segment(con["A"], con["C"], K, width=3.2, dashed=dashed_diag, kind="black_dotted"))
    return g


def cuts(con, dashed=False):
    return mn.VGroup(OB.byrne_segment(con["H"], con["K"], K, width=3, dashed=dashed, kind="black_dotted"),
                     OB.byrne_segment(con["G"], con["L"], K, width=3, dashed=dashed, kind="black_dotted"))


COL2 = {"bl": Bl, "tr": R, "tl": Y, "br": Y}


# ================================================================ the film
class II0TheTwoDefinitions(BookIIScene):
    NAME = "The 2 Definitions"

    def construct(self):
        self.camera.background_color = BG
        self._cap = self._tag = None
        self._rows = []
        rect, lean, square = def1_con("rect"), def1_con("lean"), def1_con("square")
        c3 = def2_con(3.0)
        off = def2_con(3.0, off_v=2.0)
        a = c3.a

        # ---------------------------------------------------------------- 1. title, hook, act bar
        head = words("Book II  \u00b7  Definitions", 28, MUTED)
        nm = words("The 2 Definitions", 64, INK)
        sub = words("Before a single proof, Book II names the two areas it will use.", 30, INK, slant=True)
        title = mn.VGroup(head, nm, sub).arrange(mn.DOWN, buff=0.35).move_to(mn.UP * 0.3)
        self.play(mn.FadeIn(title), run_time=1.0); self.hold()
        self.play(mn.FadeOut(title), run_time=0.6)

        hook = OB.byrne_polygon([rect[n] for n in "ABCD"], Bl).move_to(mn.UP * 0.4)
        self.step(mn.FadeIn(hook), cap=r"Book I measured lines and angles. Book II measures areas.")
        self.step(mn.Indicate(hook, color=Bl, scale_factor=1.04),
                  cap=r"Can an area stand for two lines multiplied?")
        bar = act_bar().to_edge(mn.UP, buff=0.6)
        self.step(mn.FadeIn(bar), hook.animate.scale(0.45).next_to(bar, mn.DOWN, buff=0.8),
                  cap=r"Two acts, two names, one rectangle.")
        bar1 = act_bar("Rectangle").move_to(mn.ORIGIN)
        self.play(mn.FadeOut(hook), run_time=0.4)
        self.step(mn.Transform(bar, bar1), cap=r"Act 1 $\cdot$ the rectangle.")
        self.play(mn.FadeOut(bar), run_time=0.5)

        # ---------------------------------------------------------------- 2. Def. 1
        fill = OB.byrne_polygon([rect[n] for n in "ABCD"], Bl, 0.9)
        ra = OB.byrne_right_angle(rect["B"], rect["A"], rect["D"], K, radius=0.3)
        dt1 = def_text(1, BYRNE1)
        self.step(mn.FadeIn(fill), mn.FadeIn(ra), mn.Write(dt1, run_time=1.6),
                  cap=r"A rectangle is a right-angled parallelogram.", cite="Def. 1", rt=1.6)

        blk = OB.byrne_segment(rect["A"], rect["B"], K)
        red = OB.byrne_segment(rect["A"], rect["D"], R)
        ro1 = mn.VGroup(eqn(gline(("K", 3)), "=", "3"), eqn(gline(("R", 2)), "=", "2")).arrange(mn.DOWN, buff=0.3, aligned_edge=mn.LEFT)
        fit_right(ro1, -0.4)
        self.step(mn.Create(blk), mn.Create(red), mn.FadeIn(ro1),
                  cap=r"The two sides that meet at the right angle contain it.", cite="Def. 1", rt=1.2)

        short = eqn(OB.glyph_of(mn.VGroup(fill, blk, red), 0.42), "=", gline(("K", 3)), "\u00b7", gline(("R", 2)))
        fit_right(short, -1.9)
        self.step(mn.FadeIn(short),
                  cap=r"So the rectangle is written simply as black $\cdot$ \byR{red}.")

        grid = mn.VGroup(*[OB.byrne_segment(OB.vadd(O1, (x * U1, 0)), OB.vadd(O1, (x * U1, 2 * U1)), BG, width=2.5) for x in (1, 2)],
                         OB.byrne_segment(OB.vadd(O1, (0, U1)), OB.vadd(O1, (3 * U1, U1)), BG, width=2.5))
        n6 = eqn(gline(("K", 3)), "\u00b7", gline(("R", 2)), "=", f"3 \u00b7 2 = {rect.area:.0f}")
        fit_right(n6, -1.9)
        self.step(mn.Create(grid), mn.FadeOut(short), mn.FadeIn(n6),
                  cap=r"With black 3 and \byR{red} 2, six unit squares fill it: black $\cdot$ \byR{red} $=6$.", rt=1.2)

        # wrong turn 1/3: lean the red side
        badge = OB.wrong_turn_badge(1, 3)
        lfill = OB.byrne_polygon([lean[n] for n in "ABCD"], Bl, 0.9)
        lred = OB.byrne_segment(lean["A"], lean["D"], R)
        wedge = OB.byrne_angle(lean["B"], lean["A"], lean["D"], Y, radius=0.42)
        ro2 = mn.VGroup(eqn(gline(("K", 3)), "=", "3"), eqn(gline(("R", 2)), "=", "2"),
                        eqn(OB.glyph_angle(Y, 60, 0.3), "=", "60\u00b0")).arrange(mn.DOWN, buff=0.3, aligned_edge=mn.LEFT)
        fit_right(ro2, -0.6)
        self.step(mn.FadeIn(badge), mn.FadeOut(grid), mn.FadeOut(ra), mn.FadeOut(n6), mn.FadeOut(ro1),
                  mn.Transform(fill, lfill), mn.Transform(red, lred), mn.FadeIn(wedge), mn.FadeIn(ro2),
                  cap=r"Near miss: lean the \byR{red} side over. Black and \byR{red} still meet at a corner.",
                  cite="Def. 1", rt=1.6)
        ghost = mn.VGroup(*[OB.byrne_segment(rect[p], rect[q], MUTED, width=2, dashed=True) for p, q in ("BC", "CD", "DA")])
        arow = eqn("area =", f"{lean.area:.3f}", "\u2260", "6")
        fit_right(arow, -2.15)
        x1 = cross_by(arow)
        self.play(mn.Create(ghost), mn.FadeIn(arow), run_time=0.8)
        self.play(mn.Create(x1), *self.say(rf"Without the right angle, black and \byR{{red}} no longer give 6: only {lean.area:.3f}."),
                  run_time=0.6)
        self.hold()
        sq_fill = OB.byrne_polygon([square[n] for n in "ABCD"], Bl, 0.9)
        sq_red = OB.byrne_segment(square["A"], square["D"], R)
        ra2 = OB.byrne_right_angle(square["B"], square["A"], square["D"], K, radius=0.3)
        ro3 = eqn(gline(("K", 3)), "=", gline(("R", 3)), "= 3")
        fit_right(ro3, -0.4)
        self.step(mn.FadeOut(mn.VGroup(badge, ghost, arow, x1, wedge, ro2)),
                  mn.Transform(fill, sq_fill), mn.Transform(red, sq_red), mn.FadeIn(ra2), mn.FadeIn(ro3),
                  cap=r"If the adjacent sides are equal, the rectangle is a square.", cite="Def. 1", rt=1.6)
        ro4 = eqn(gline(("K", 3)), "\u00b7", gline(("R", 3)), "=", sq2("K"), "=", sq2("R"), f"= {square.area:.0f}")
        fit_right(ro4, -1.6)
        self.step(mn.FadeIn(ro4), cap=r"Then black $\cdot$ black is written black$^2$: here $3\cdot 3=9$.")
        self.clear_all()

        # ---------------------------------------------------------------- 3. Def. 2
        bar = act_bar("Gnomon").move_to(mn.ORIGIN)
        self.step(mn.FadeIn(bar), cap=r"Act 2 $\cdot$ the gnomon.")
        self.play(mn.FadeOut(bar), run_time=0.5)

        whole = OB.byrne_polygon([c3[n] for n in "ABCD"], PALE, 0.8)
        sides = outline(c3, diag=False)
        dt2 = def_text(2, BYRNE2)
        self.step(mn.FadeIn(whole), mn.Create(sides), mn.Write(dt2, run_time=1.8),
                  cap=r"Start with any parallelogram.", cite="Def. 2", rt=1.8)
        diag = OB.byrne_segment(c3["A"], c3["C"], K, width=3.2)
        self.step(mn.Create(diag), cap=r"Draw its diagonal, corner to corner.", cite="Def. 2")

        t = mn.ValueTracker(0.0)
        dot = mn.always_redraw(lambda: mn.Dot(OB._p3(OB.lerp(c3["A"], c3["C"], t.get_value())), radius=0.07, color=K))
        self.add(dot)
        self.play(t.animate.set_value(0.6), run_time=1.6)
        dot.clear_updaters()
        cl = cuts(c3, dashed=True)
        self.step(mn.Create(cl), cap=r"Through a point on the diagonal, draw lines parallel to the sides.",
                  cite="I.31", rt=1.4)

        P = {p: OB.byrne_polygon([c3[n] for n in PIECES[p]], COL2[p]) for p in PIECES}
        dashdiag = OB.byrne_segment(c3["A"], c3["C"], K, width=3.2, dashed=True, kind="black_dotted")
        solid_cuts = cuts(c3)
        front = mn.VGroup(sides, solid_cuts, dashdiag, dot)
        ro5 = mn.VGroup(eqn(OB.glyph_of(P["bl"], 0.4), "=", f"{a['bl']:.0f}"),
                        eqn(OB.glyph_of(P["tr"], 0.4), "=", f"{a['tr']:.0f}")).arrange(mn.DOWN, buff=0.3, aligned_edge=mn.LEFT)
        fit_right(ro5, -1.2)
        self.play(mn.FadeIn(P["bl"]), mn.FadeIn(P["tr"]), mn.ReplacementTransform(cl, solid_cuts),
                  mn.ReplacementTransform(diag, dashdiag), mn.FadeIn(ro5),
                  *self.say(r"\byB{Blue} and \byR{red} lie about the diagonal: it runs through each, corner to corner.",
                            "Def. 2"), run_time=1.2)
        self.bring_to_front(front); self.hold()

        ro6 = eqn(OB.glyph_of(P["tl"], 0.4), "=", OB.glyph_of(P["br"], 0.4), f"= {a['tl']:.0f}")
        fit_right(ro6, -2.3)
        self.play(mn.FadeIn(P["tl"]), mn.FadeIn(P["br"]), mn.FadeIn(ro6),
                  *self.say(r"The two \byYt{yellow} pieces left over are the complements.", "I.43"), run_time=1.0)
        self.bring_to_front(front); self.hold()

        g1 = eqn(OB.glyph_of(mn.VGroup(P["bl"].copy(), P["tl"].copy(), P["br"].copy()), 0.5),
                 "=", f"{a['bl']:.0f} + {a['tl']:.0f} + {a['br']:.0f} = {a['bl'] + a['tl'] + a['br']:.0f}")
        fit_right(g1, -1.6)
        self.step(P["tr"].animate.set_fill(opacity=0.12), mn.FadeOut(ro5), mn.FadeOut(ro6), mn.FadeIn(g1),
                  cap=r"One piece about the diagonal, with both complements, is a gnomon.", cite="Def. 2", rt=1.2)
        g2 = eqn(OB.glyph_of(mn.VGroup(P["tr"].copy().set_fill(opacity=1), P["tl"].copy(), P["br"].copy()), 0.5),
                 "=", f"{a['tr']:.0f} + {a['tl']:.0f} + {a['br']:.0f} = {a['tr'] + a['tl'] + a['br']:.0f}")
        fit_right(g2, -1.6)
        self.step(P["tr"].animate.set_fill(opacity=1), P["bl"].animate.set_fill(opacity=0.12),
                  mn.ReplacementTransform(g1, g2),
                  cap=r"\byR{Red} with the two complements is the other gnomon.", cite="Def. 2", rt=1.2)
        self.play(P["bl"].animate.set_fill(opacity=1), mn.FadeOut(g2), run_time=0.6)

        # wrong turn 2/3: the point off the diagonal
        badge = OB.wrong_turn_badge(2, 3)
        Q = {p: OB.byrne_polygon([off[n] for n in PIECES[p]], Y if p in ("tl", "br") else PALE) for p in PIECES}
        qcuts, qdot = cuts(off), mn.Dot(OB._p3(off["E"]), radius=0.07, color=K)
        qfront = mn.VGroup(sides, qcuts, dashdiag, qdot)
        self.play(mn.FadeIn(badge), *[mn.ReplacementTransform(P[p], Q[p]) for p in PIECES],
                  mn.ReplacementTransform(solid_cuts, qcuts), mn.ReplacementTransform(dot, qdot),
                  *self.say(r"Near miss: cut through a point just off the diagonal.", "Def. 2"), run_time=1.4)
        self.bring_to_front(qfront); self.hold()
        wr = eqn(OB.glyph_of(Q["tl"], 0.4), "=", f"{off.a['tl']:.0f}", "\u2260", f"{off.a['br']:.0f}", "=",
                 OB.glyph_of(Q["br"], 0.4))
        fit_right(wr, -1.4)
        x2 = cross_by(wr)
        self.play(mn.FadeIn(wr), run_time=0.6)
        self.play(mn.Create(x2), *self.say(
            rf"Now no piece lies about the diagonal, and the \byYt{{yellows}} are {off.a['tl']:.0f} and {off.a['br']:.0f}."),
            run_time=0.6)
        self.hold()

        # wrong turn 3/3: three of the four pieces
        badge3 = OB.wrong_turn_badge(3, 3)
        P = {p: OB.byrne_polygon([c3[n] for n in PIECES[p]], COL2[p]) for p in PIECES}
        P["br"].set_fill(opacity=0.12)
        dot = mn.Dot(OB._p3(c3["E"]), radius=0.07, color=K)
        solid_cuts = cuts(c3)
        front = mn.VGroup(sides, solid_cuts, dashdiag, dot)
        self.play(mn.FadeOut(mn.VGroup(badge, wr, x2)), mn.FadeIn(badge3),
                  *[mn.ReplacementTransform(Q[p], P[p]) for p in PIECES],
                  mn.ReplacementTransform(qcuts, solid_cuts), mn.ReplacementTransform(qdot, dot),
                  *self.say(r"Near miss: take any three of the four pieces.", "Def. 2"), run_time=1.4)
        self.bring_to_front(front); self.hold()
        three = a["bl"] + a["tr"] + a["tl"]
        w3 = mn.VGroup(eqn(OB.glyph_of(mn.VGroup(P["bl"].copy(), P["tr"].copy(), P["tl"].copy()), 0.5), "=", f"{three:.0f}"),
                       eqn("about the diagonal: 2"), eqn("complements: 1")).arrange(mn.DOWN, buff=0.28, aligned_edge=mn.LEFT)
        fit_right(w3, -1.1)
        x3 = cross_by(w3[0])
        self.play(mn.FadeIn(w3), run_time=0.6)
        self.play(mn.Create(x3), *self.say(r"Two diagonal pieces and one complement: a staircase, not a gnomon."),
                  run_time=0.6)
        self.hold()
        self.play(mn.FadeOut(mn.VGroup(badge3, w3, x3, dt2)), P["br"].animate.set_fill(opacity=1), run_time=0.7)

        # ---------------------------------------------------------------- 4. moving check
        self.remove(*P.values(), solid_cuts, dot)
        k = mn.ValueTracker(3.0)
        fig = mn.always_redraw(lambda: self._moving_fig(k.get_value()))
        self.add(fig); self.bring_to_front(sides, dashdiag)
        heads = mn.VGroup(words("point", 24, MUTED), swatch(Bl), swatch(R), swatch(Y), swatch(Y),
                          swatches(Y, Bl, Y))
        cells = [heads]
        mv = []
        for kk in (1, 2, 3, 4):
            cm = def2_con(float(kk)); A_ = cm.a
            mv.append((kk, A_["bl"], A_["tr"], A_["tl"], A_["br"], A_["bl"] + A_["tl"] + A_["br"]))
        rows_m = [mn.VGroup(words(f"{m[0]}/5", 26), *[words(f"{v:.0f}", 26) for v in m[1:]]) for m in mv]
        cells = mn.VGroup(*heads, *[c for r in rows_m for c in r])
        cells.arrange_in_grid(rows=5, cols=6, buff=(0.45, 0.3), col_alignments="cccccc")
        table = cells
        fit_right(table, 0.6, max_w=5.4)
        self.play(*[mn.FadeIn(h) for h in heads], k.animate.set_value(1.0),
                  *self.say(r"Slide the point along the diagonal: the \byYt{yellows} always match.", "I.43"),
                  run_time=1.6)
        for i, kk in enumerate((1, 2, 3, 4)):
            if kk != 1:
                self.play(k.animate.set_value(float(kk)), run_time=1.2)
            self.play(mn.FadeIn(rows_m[i]), run_time=0.4)
            self.wait(0.6)
        self.play(k.animate.set_value(3.0), run_time=1.0)
        self.hold()
        fig.clear_updaters()
        self.play(mn.FadeOut(table), run_time=0.5)

        # ---------------------------------------------------------------- 5. small numbers
        rows = [("whole, base 5 by height 5", f"{c3.whole:.0f}", abs(c3.whole - 25) < 1e-9),
                ("blue + red + yellows", f"{a['bl']:.0f} + {a['tr']:.0f} + {a['tl']:.0f} + {a['br']:.0f} = {sum(a.values()):.0f}",
                 abs(sum(a.values()) - 25) < 1e-9),
                ("gnomon around red", f"{a['bl'] + a['tl'] + a['br']:.0f} = 25 \u2212 {a['tr']:.0f}",
                 abs(a['bl'] + a['tl'] + a['br'] - (25 - a['tr'])) < 1e-9),
                ("gnomon around blue", f"{a['tr'] + a['tl'] + a['br']:.0f} = 25 \u2212 {a['bl']:.0f}",
                 abs(a['tr'] + a['tl'] + a['br'] - (25 - a['bl'])) < 1e-9),
                ("rectangle black \u00b7 red", f"3 \u00b7 2 = {rect.area:.0f}", abs(rect.area - 6) < 1e-9)]
        assert all(ok for *_, ok in rows)
        panel = fit_right(OB.check_panel(rows, size=24), 0.3, max_w=6.0, right=6.85)
        self.step(mn.FadeIn(panel), cap=r"Small numbers: each gnomon is the whole minus the other corner piece.")
        self.clear_all()

        # ---------------------------------------------------------------- 6. recap and close
        sc = OB.scorecard([("Leaning sides contain it", False), ("Cut through any point", False),
                           ("Any three pieces", False), ("Test each figure against its definition", True)])
        sc.move_to(mn.UP * 0.4)
        self.step(mn.FadeIn(sc), cap=r"Three near misses, one lesson: test every figure against its definition.",
                  cite="Def. 2")
        self.play(mn.FadeOut(sc), run_time=0.6)

        icon1 = mn.VGroup(OB.byrne_polygon([(0, 0), (1.2, 0), (1.2, 0.8), (0, 0.8)], Bl),
                          OB.byrne_segment((0, 0), (1.2, 0), K, width=5), OB.byrne_segment((0, 0), (0, 0.8), R, width=5))
        icon2 = mn.VGroup(OB.byrne_polygon([(0, 0), (0.6, 0), (0.6, 0.5), (0, 0.5)], Bl),
                          OB.byrne_polygon([(0, 0.5), (0.6, 0.5), (0.6, 0.85), (0, 0.85)], Y),
                          OB.byrne_polygon([(0.6, 0), (0.95, 0), (0.95, 0.5), (0.6, 0.5)], Y))
        icons = mn.VGroup(icon1, icon2).arrange(mn.RIGHT, buff=1.4, aligned_edge=mn.DOWN).move_to(mn.UP * 0.6)
        self.step(mn.FadeIn(icons), cap=r"Definitions give us names.")
        line = mn.VGroup(words("II.1", 26, MUTED), mn.Arrow(mn.LEFT, mn.RIGHT, color=MUTED, stroke_width=2,
                                                             max_tip_length_to_length_ratio=0.12),
                         words("II.14", 26, MUTED)).arrange(mn.RIGHT, buff=0.2).next_to(icons, mn.DOWN, buff=0.8)
        self.step(icons.animate.arrange(mn.RIGHT, buff=2.4, aligned_edge=mn.DOWN).move_to(mn.UP * 0.6), mn.FadeIn(line),
                  cap=r"Book II puts them to work: rectangles from II.1, gnomons in II.5 to II.8.")
        self.clear_all()

        # ---------------------------------------------------------------- 7. end card (as Book I's definitions film)
        big = mn.Text("Definitions I\u2013II", font=OB.SERIES["font"], font_size=72, color=INK, slant="ITALIC")
        credits = ["The 2 Definitions  \u00b7  Book II, Definitions 1\u20132",
                   "Figures, colours and proofs after Oliver Byrne's coloured Euclid (1847)",
                   "Statements compared with D. E. Joyce's edition of Euclid's Elements"]
        end = mn.VGroup(big, *[mn.Text(c, font=OB.SERIES["font"], font_size=22, color=MUTED) for c in credits]
                        ).arrange(mn.DOWN, buff=0.3)
        self.play(mn.FadeIn(end), run_time=1.0)
        self.hold()

    # moving-check figure at any k (each frame rebuilt from a fresh, checked construction)
    def _moving_fig(self, kk):
        cm = def2_con(kk)
        g = mn.VGroup(*[OB.byrne_polygon([cm[n] for n in PIECES[p]], COL2[p]) for p in PIECES])
        g.add(cuts(cm), mn.Dot(OB._p3(cm["E"]), radius=0.07, color=K))
        return g
