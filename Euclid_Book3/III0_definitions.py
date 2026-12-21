"""Euclid Book III, Definitions 1-12, on Oliver_Byrne_theme.py.
Built from the storyboard "Euclid Book III Definitions Byrne storyboard" (38 frames), on the lines of the
Book II film "II.0a The 2 Definitions": title, one-figure hook, act bar, definition cards with Byrne's
wording on the right and a corner tag, three wrong turns spread through the film, moving check,
small-number panel, recap, bridge line, "Definitions I-XII" end card.

Render:  manim -qh III0_definitions.py III0TheTwelveDefinitions -o "III.0a The 12 Definitions"
Preview: BYRNE_PREVIEW=1 manim -ql III0_definitions.py III0TheTwelveDefinitions
"""
import math
import numpy as np
import manim as mn
import Oliver_Byrne_theme as OB
from book3_common import BookIIIScene, fit_right, cross_by, words, gline, K, Y, R, Bl, INK, MUTED, BG

OB.series_config()            # module level: 1080p, 60 fps, page white

PALE = OB.BYRNE_PALE
RULE = OB.BYRNE_RULE
BYRNE = {
    1: "Equal circles are those whose diameters are equal.",
    2: "A right line is said to touch a circle when it meets the circle, and being produced does not cut it.",
    3: "Circles are said to touch one another which meet, but do not cut one another.",
    4: "Right lines are said to be equally distant from the centre of a circle when the perpendiculars "
       "drawn to them from the centre are equal.",
    5: "And the straight line on which the greater perpendicular falls is said to be farther from the centre.",
    6: "A segment of a circle is the figure contained by a straight line and the part of the circumference it cuts off.",
    7: "An angle of a segment is that contained by a straight line and a circumference of a circle.",
    8: "An angle in a segment is the angle contained by two straight lines drawn from any point in the "
       "circumference of the segment to the extremities of the straight line which is the base of the segment.",
    9: "An angle is said to stand on the part of the circumference, or the arch, intercepted between the "
       "right lines that contain the angle.",
    10: "A sector of a circle is the figure contained by two radii and the arch between them.",
    11: "Similar segments of circles are those, which contain equal angles.",
    12: "Circles which have the same centre are called concentric circles.",
}
TABS = ("Circles", "Distance", "Segments", "Sectors")
FIGX = -3.6                                      # centre of the figure column


class Frame:
    """Unit coordinates -> scene coordinates for one figure."""
    def __init__(self, centre, U):
        self.c, self.U = centre, U

    def __call__(self, x, y):
        return (self.c[0] + x * self.U, self.c[1] + y * self.U)


def L(con, p, q, U):
    return con.length(p, q) / U


def perp_len(con, c, a, b, U):
    return OB.dist(con[c], OB.foot(con[c], con[a], con[b])) / U


def finish(con):
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


# ================================================================ recorded constructions
F1 = Frame((FIGX, 0.3), 0.62)


def def1_con():
    con = OB.Construction("Def. 1")
    con.point("O1", F1(-2.6, 0)); con.point("P1", F1(-0.6, 0))
    con.point("O2", F1(2.6, 0)); con.point("P2", F1(4.6, 0))
    con.circle("O1", "P1", "red"); con.circle("O2", "P2", "blue")
    for k, o, p, q in (("red", "O1", "P1", "Q1"), ("blue", "O2", "P2", "Q2")):
        con.meet_line_circle(p, o, k, q, rule="last")
    con.join("Q1", "P1", K, cite="diameter"); con.join("Q2", "P2", K, cite="diameter")
    con.equal("diameters 4 = 4", L(con, "Q1", "P1", F1.U), L(con, "Q2", "P2", F1.U))
    con.equal("diameter 4", L(con, "Q1", "P1", F1.U), 4.0)
    con.equal("radius 2", L(con, "O1", "P1", F1.U), 2.0)
    return finish(con)


F2 = Frame((FIGX, 0.75), 0.78)


def def2_con(tilt=False):
    con = OB.Construction("Def. 2" + (" tilted" if tilt else ""))
    con.point("O", F2(0, 0)); con.point("T", F2(0, -2))
    con.circle("O", "T", "c")
    if not tilt:
        con.point("L1", F2(-3.4, -2)); con.point("L2", F2(3.4, -2))
        con.equal("centre to line = radius 2", perp_len(con, "O", "L1", "L2", F2.U), 2.0)
        con.check("the line meets the circle once", len(OB.line_circle(con["L1"], con["L2"], con["O"], 2 * F2.U)) == 1)
        con.join("O", "T", R, dashed=True, cite="radius")
    else:
        d = OB.unit((1, 0.5))
        con.point("L1", OB.vadd(con["T"], OB.vscale(d, -1.7 * F2.U)))
        con.point("L2", OB.vadd(con["T"], OB.vscale(d, 3.9 * F2.U)))
        con.meet_line_circle("L1", "L2", "c", "S", rule="last")
        con.equal("S = (8/5, -6/5)", OB.dist(con["S"], F2(1.6, -1.2)), 0.0)
        con.dist = perp_len(con, "O", "L1", "L2", F2.U)
        con.equal("distance 4/sqrt5", con.dist, 4 / math.sqrt(5))
        con.check("the tilted line is nearer than the radius: it cuts", con.dist < 2 - 0.1)
        con.join("T", "S", R, cite="inside the circle")
    return finish(con)


F3 = Frame((FIGX + 0.15, 0.62), 0.72)


def def3_con():
    con = OB.Construction("Def. 3")
    con.point("O", F3(0, 0)); con.point("Top", F3(0, 3))
    con.point("Cr", F3(0, 1.5)); con.point("Cb", F3(-2.4, -3.2))
    con.circle("O", "Top", "yellow")
    con.circle("Cr", "Top", "red")
    con.point("Tb", F3(-1.8, -2.4)); con.circle("Cb", "Tb", "blue")
    U = F3.U
    for k1, k2, nm in (("yellow", "red", "inside"), ("yellow", "blue", "outside")):
        c1, r1, _ = con.circles[k1]; c2, r2, _ = con.circles[k2]
        pts = OB.circle_circle(con[c1], r1, con[c2], r2)
        con.check(f"{nm}: the circles meet in one point only (they touch)", len(pts) == 1)
    con.equal("red touches inside: OC = 3 - 1.5", L(con, "O", "Cr", U), 3 - 1.5)
    con.equal("blue touches outside: OC = 3 + 1", L(con, "O", "Cb", U), 3 + 1)
    con.equal("red radius 1.5", L(con, "Cr", "Top", U), 1.5)
    con.equal("blue radius 1", L(con, "Cb", "Tb", U), 1.0)
    con.join("O", "Cb", None, dashed=True, cite="line of centres")
    return finish(con)


F4 = Frame((FIGX, 0.35), 0.52)


def chords_con(slant=False, far=False):
    con = OB.Construction("Defs. 4-5")
    U = F4.U
    con.point("O", F4(0, 0)); con.point("A1", F4(-4, -3)); con.circle("O", "A1", "c")
    con.point("B1", F4(4, -3)); con.point("A2", F4(0, 5)); con.point("B2", F4(-4.8, -1.4))
    for p in ("A1", "B1", "A2", "B2"):
        con.equal(f"{p} on the circle", L(con, "O", p, U), 5.0)
    con.join("A1", "B1", K, cite="chord"); con.join("A2", "B2", K, cite="chord")
    con.point("F1", OB.foot(con["O"], con["A1"], con["B1"]))
    con.point("F2", OB.foot(con["O"], con["A2"], con["B2"]))
    con.equal("chords 8 = 8", L(con, "A1", "B1", U), L(con, "A2", "B2", U))
    con.equal("chord 8", L(con, "A1", "B1", U), 8.0)
    con.equal("red perpendicular 3", L(con, "O", "F1", U), 3.0)
    con.equal("blue perpendicular 3", L(con, "O", "F2", U), 3.0)
    con.equal("blue meets its chord square", con.angle("O", "F2", "A2"), 90.0)
    con.join("O", "F2", Bl, cite="perpendicular")
    if slant:
        con.point("S", F4(2, -3))
        con.check("S on the red chord", abs(OB.cross(OB.vsub(con["B1"], con["A1"]), OB.vsub(con["S"], con["A1"]))) < 1e-9)
        con.slant = L(con, "O", "S", U)
        con.equal("slanted = sqrt 13", con.slant, math.sqrt(13))
        con.join("O", "S", R, cite="not perpendicular")
    else:
        con.join("O", "F1", R, cite="perpendicular")
    if far:
        con.point("A3", F4(1.4, 4.8)); con.point("B3", F4(5, 0))
        for p in ("A3", "B3"):
            con.equal(f"{p} on the circle", L(con, "O", p, U), 5.0)
        con.point("F3", OB.foot(con["O"], con["A3"], con["B3"]))
        con.equal("yellow perpendicular 4", L(con, "O", "F3", U), 4.0)
        con.equal("farther chord 6", L(con, "A3", "B3", U), 6.0)
        con.join("A3", "B3", None, cite="chord"); con.join("O", "F3", Y, cite="perpendicular")
    return finish(con)


F6 = Frame((FIGX, 0.35), 0.52)
STOPS = ((-5, 0), (-3, -4), (0, -5), (3, -4), (5, 0))


def seg_con(p=(0, -5), deg=None):
    """Circle radius 5, base chord E1E2 at height 3; P on the lower arc (by unit point or by angle)."""
    con = OB.Construction("Defs. 6-9")
    U = F6.U
    con.point("O", F6(0, 0)); con.point("E1", F6(-4, 3)); con.circle("O", "E1", "c")
    con.point("E2", F6(4, 3))
    con.point("Top", F6(0, 5)); con.point("Bot", F6(0, -5))
    if deg is not None:
        p = (5 * math.cos(math.radians(deg)), 5 * math.sin(math.radians(deg)))
    con.point("P", F6(*p))
    for q in ("E1", "E2", "P"):
        con.equal(f"{q} on the circle", L(con, "O", q, U), 5.0)
    con.check("P on the lower arc", con["P"][1] < con["E1"][1] - 1e-9)
    con.join("E1", "E2", K, cite="base")
    con.join("P", "E1", None); con.join("P", "E2", None)
    con.equal("base 8", L(con, "E1", "E2", U), 8.0)
    con.h_red = 5 - perp_len(con, "O", "E1", "E2", U)
    con.h_blue = 5 + perp_len(con, "O", "E1", "E2", U)
    con.equal("red height 2", con.h_red, 2.0); con.equal("blue height 8", con.h_blue, 8.0)
    con.ins = con.angle("E1", "P", "E2")
    con.cen = con.angle("E1", "O", "E2")
    con.equal("angle in the segment = acos 3/5", con.ins, math.degrees(math.acos(3 / 5)))
    con.equal("angle at the centre = 2 x angle in the segment (III.20)", con.cen, 2 * con.ins)
    return finish(con)


F10 = Frame((FIGX, 0.25), 0.95)


def sector_con():
    con = OB.Construction("Def. 10")
    r = 2
    con.point("O", F10(0, 0))
    con.point("A", F10(r * math.cos(math.radians(45)), r * math.sin(math.radians(45))))
    con.point("B", F10(r * math.cos(math.radians(135)), r * math.sin(math.radians(135))))
    con.circle("O", "A", "c")
    con.join("O", "A", K, cite="radius"); con.join("O", "B", K, cite="radius")
    con.equal("radii equal", con.length("O", "A"), con.length("O", "B"))
    con.equal("radii square to each other", con.angle("A", "O", "B"), 90.0)
    con.equal("a quarter of the circle", con.angle("A", "O", "B") / 360, 0.25)
    return finish(con)


U11 = 0.34


def similar_con(second="small"):
    """Big circle r 5, base at height 3 (angle 53.13). Second: 'small' r 2.5 base at 1.5, or 'semi' r 4 base = diameter."""
    con = OB.Construction("Def. 11 " + second)
    big, sm = Frame((-5.05, 0.35), U11), Frame((-1.45, 0.35), U11)
    con.point("O", big(0, 0)); con.point("E1", big(-4, 3)); con.point("E2", big(4, 3)); con.point("P", big(0, -5))
    con.circle("O", "E1", "big")
    if second == "small":
        r, h, half = 2.5, 1.5, 2
    else:
        r, h, half = 4, 0, 4
    con.point("o", sm(0, 0)); con.point("e1", sm(-half, h)); con.point("e2", sm(half, h)); con.point("p", sm(0, -r))
    con.circle("o", "e1", "small")
    for c, q, rr in (("O", "E1", 5), ("O", "E2", 5), ("O", "P", 5), ("o", "e1", r), ("o", "e2", r), ("o", "p", r)):
        con.equal(f"{q} on its circle", con.length(c, q) / U11, rr)
    con.join("E1", "E2", K, cite="base"); con.join("e1", "e2", None, cite="base")
    con.a = con.angle("E1", "P", "E2"); con.b = con.angle("e1", "p", "e2")
    con.base_a, con.base_b = L(con, "E1", "E2", U11), L(con, "e1", "e2", U11)
    con.r = (5, r)
    if second == "small":
        con.equal("equal angles: similar", con.a, con.b)
    else:
        con.equal("equal bases 8 = 8", con.base_a, con.base_b)
        con.equal("angle in a semicircle 90", con.b, 90.0)
        con.check("angles unequal: not similar", abs(con.a - con.b) > 1)
    return finish(con)


# ================================================================ pieces of the picture
def def_text(num, text, width=5.6, size=24, per_line=38):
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


def eqn(*tokens, size=32):
    parts = [words(t, size, INK) if isinstance(t, str) else t for t in tokens]
    return mn.VGroup(*parts).arrange(mn.RIGHT, buff=0.16)


def gang(col, deg):
    return OB.glyph_angle(col, deg, 0.3)


def gcirc(col):
    return mn.Circle(radius=0.15, stroke_color=col, stroke_width=4)


def act_bar(active=None):
    out = mn.VGroup()
    for name in TABS:
        t = words(name, 28)
        box = mn.RoundedRectangle(corner_radius=0.06, width=t.width + 0.5, height=0.62,
                                  stroke_color=K if name == active else RULE,
                                  stroke_width=3.5 if name == active else 1.6)
        out.add(mn.VGroup(box, t.move_to(box)))
    return out.arrange(mn.RIGHT, buff=0.3)


def ccirc(con, key, col=K, width=4, dashed=False):
    c, r, _ = con.circles[key]
    return OB.byrne_circle(con[c], radius=r, color=col, dashed=dashed, width=width)


def disc(con, key, col, op=1.0):
    c, r, _ = con.circles[key]
    return mn.Circle(radius=r, fill_color=col, fill_opacity=op, stroke_color=K, stroke_width=2).move_to(OB._p3(con[c]))


def arc_pts(con, key, a0, a1, n=72):
    c, r, _ = con.circles[key]
    cx, cy = con[c]
    return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)),
             cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def ang_of(con, c, p):
    return math.degrees(math.atan2(con[p][1] - con[c][1], con[p][0] - con[c][0]))


def seg_poly(con, key, c, p, q, col, op=1.0):
    """The segment cut off by chord pq, running counter-clockwise from p to q round the arc."""
    a0, a1 = ang_of(con, c, p), ang_of(con, c, q)
    if a1 < a0:
        a1 += 360
    return OB.byrne_polygon(arc_pts(con, key, a0, a1), col, op)


def bline(con, p, q, col=K, width=4, dashed=False):
    return OB.byrne_segment(con[p], con[q], col, width=width, dashed=dashed, kind="black_dotted")


# ================================================================ the film
class III0TheTwelveDefinitions(BookIIIScene):
    NAME = "The 12 Definitions"

    def construct(self):
        self.camera.background_color = BG
        self._cap = self._tag = None
        self._rows = []
        c1 = def1_con(); c2, c2t = def2_con(), def2_con(True); c3 = def3_con()
        c4, c4s, c4f = chords_con(), chords_con(slant=True), chords_con(far=True)
        c6 = seg_con()
        c10 = sector_con()
        c11, c11w = similar_con("small"), similar_con("semi")
        INS, CEN = c6.ins, c6.cen

        # ---------------------------------------------------------------- 1. title, hook, act bar
        head = words("Book III  \u00b7  Definitions", 28, MUTED)
        nm = words("The 12 Definitions", 64, INK)
        sub = words("Before a single proof, Book III names the parts of the circle it will use.", 30, INK, slant=True)
        title = mn.VGroup(head, nm, sub).arrange(mn.DOWN, buff=0.35).move_to(mn.UP * 0.3)
        self.play(mn.FadeIn(title), run_time=1.0); self.hold()
        self.play(mn.FadeOut(title), run_time=0.6)

        hook = OB.byrne_circle((0, 0.4), radius=1.7, color=K, dashed=False, width=5)
        self.step(mn.Create(hook), cap=r"Book I drew the circle. Book III looks inside it.", rt=1.4)
        ch = OB.byrne_segment((-1.36, 1.42), (1.36, 1.42), K, width=3).set_opacity(0.35)
        tg = OB.byrne_segment((-2.2, -1.3), (2.2, -1.3), K, width=3).set_opacity(0.35)
        self.play(mn.FadeIn(ch), mn.FadeIn(tg), *self.say(r"How many figures can one circle hold?"), run_time=0.8)
        self.play(mn.FadeOut(ch), mn.FadeOut(tg), run_time=0.8)
        self.hold()
        bar = act_bar().to_edge(mn.UP, buff=0.6)
        self.step(mn.FadeIn(bar), hook.animate.scale(0.45).next_to(bar, mn.DOWN, buff=0.8),
                  cap=r"Four acts, twelve names, one circle.")
        self.play(mn.FadeOut(hook), run_time=0.4)

        # ================================================================ Act 1: circles
        self.step(mn.Transform(bar, act_bar("Circles").move_to(mn.ORIGIN)),
                  cap=r"Act 1 $\cdot$ circles that match, and circles that touch.")
        self.play(mn.FadeOut(bar), run_time=0.5)

        # Def. 1
        red, blue = disc(c1, "red", R), disc(c1, "blue", Bl)
        d1, d2 = bline(c1, "Q1", "P1"), bline(c1, "Q2", "P2")
        dt = def_text(1, BYRNE[1])
        ro = eqn(gline(("K", 4)), "=", gline(("K", 4)), "= 4"); fit_right(ro, -1.0)
        self.step(mn.FadeIn(red), mn.FadeIn(blue), mn.Create(d1), mn.Create(d2), mn.Write(dt, run_time=1.4), mn.FadeIn(ro),
                  cap=r"Two circles with equal diameters are equal circles.", cite="Def. 1", rt=1.4)
        ro2 = eqn(gcirc(R), "=", gcirc(Bl), f"   radius {L(c1, 'O1', 'P1', F1.U):.0f} = {L(c1, 'O2', 'P2', F1.U):.0f}")
        fit_right(ro2, -1.0)
        mv = OB._p3(c1["O1"]) - OB._p3(c1["O2"])
        self.step(blue.animate.shift(mv).set_fill(opacity=0).set_stroke(Bl, width=6), d2.animate.shift(mv),
                  mn.FadeOut(ro), mn.FadeIn(ro2),
                  cap=r"Carried one onto the other, they fit exactly: radius 2 and radius 2.", cite="Def. 1", rt=1.6)
        self.play(mn.FadeOut(mn.VGroup(red, blue, d1, d2, ro2, dt)), run_time=0.6)

        # Def. 2
        circ2 = ccirc(c2, "c")
        tan = bline(c2, "L1", "L2", width=6)
        rad = bline(c2, "O", "T", R, width=4, dashed=True)
        dots = mn.VGroup(mn.Dot(OB._p3(c2["O"]), 0.06, color=K), mn.Dot(OB._p3(c2["T"]), 0.07, color=K))
        dt = def_text(2, BYRNE[2])
        ro = eqn(gline(("R", 2, True)), f"= {perp_len(c2, 'O', 'L1', 'L2', F2.U):.0f} = radius"); fit_right(ro, -1.2)
        self.step(mn.Create(circ2), mn.Create(tan), mn.Create(rad), mn.FadeIn(dots), mn.Write(dt, run_time=1.6), mn.FadeIn(ro),
                  cap=r"A line touches a circle when it meets it and, carried on, never cuts it.", cite="Def. 2", rt=1.6)
        # wrong turn 1/3
        badge = OB.wrong_turn_badge(1, 3)
        tilt = bline(c2t, "L1", "L2", width=6)
        self.step(mn.FadeIn(badge), mn.FadeOut(rad), mn.FadeOut(ro), mn.Transform(tan, tilt),
                  cap=r"Near miss: tilt the line. It still meets the circle at that point.", cite="Def. 2", rt=1.4)
        cut = bline(c2t, "T", "S", R, width=7)
        sdot = mn.Dot(OB._p3(c2t["S"]), 0.09, color=R)
        arow = eqn("centre to line =", f"{c2t.dist:.3f}", "<", "2"); fit_right(arow, -1.2)
        x1 = cross_by(arow)
        self.play(mn.Create(cut), mn.FadeIn(sdot), mn.FadeIn(arow), run_time=0.8)
        self.play(mn.Create(x1), *self.say(rf"Produced, it cuts the circle again: it is {c2t.dist:.3f} from the centre, less than 2."),
                  run_time=0.6)
        self.hold()
        self.play(mn.FadeOut(mn.VGroup(badge, circ2, tan, cut, sdot, dots, arow, x1, dt)), run_time=0.6)

        # Def. 3
        yel = disc(c3, "yellow", Y)
        rd = disc(c3, "red", R)
        dt = def_text(3, BYRNE[3])
        ro = eqn(f"centres {L(c3, 'O', 'Cr', F3.U):.1f} apart = 3 \u2212 1.5"); fit_right(ro, -1.0)
        tdot = mn.Dot(OB._p3(c3["Top"]), 0.06, color=K)
        self.step(mn.FadeIn(yel), mn.Write(dt, run_time=1.4), cite="Def. 3",
                  cap=r"Circles touch when they meet but do not cut one another.", rt=1.4)
        self.step(mn.GrowFromPoint(rd, OB._p3(c3["Top"])), mn.FadeIn(tdot), mn.FadeIn(ro),
                  cap=r"\byR{Red} touches \byYt{yellow} from inside: they meet at one point only.", cite="Def. 3", rt=1.2)
        bl = disc(c3, "blue", Bl)
        loc = bline(c3, "O", "Cb", K, width=3, dashed=True)
        bdot = mn.Dot(OB._p3(c3["Tb"]), 0.06, color=K)
        ro2 = eqn(f"centres {L(c3, 'O', 'Cb', F3.U):.0f} apart = 3 + 1"); fit_right(ro2, -1.8)
        self.step(mn.FadeIn(bl, shift=OB._p3(OB.vsub(c3["Cb"], c3["O"])) * 0.15), mn.Create(loc), mn.FadeIn(bdot), mn.FadeIn(ro2),
                  cap=r"\byB{Blue} touches \byYt{yellow} from outside: the centres are 3 + 1 apart.", cite="Def. 3", rt=1.2)
        self.clear_all()

        # ================================================================ Act 2: distance
        bar = act_bar("Distance").move_to(mn.ORIGIN)
        self.step(mn.FadeIn(bar), cap=r"Act 2 $\cdot$ how far a line is from the centre.")
        self.play(mn.FadeOut(bar), run_time=0.5)

        circ = ccirc(c4, "c")
        ch1, ch2 = bline(c4, "A1", "B1"), bline(c4, "A2", "B2")
        pr, pb = bline(c4, "O", "F1", R, width=6), bline(c4, "O", "F2", Bl, width=6)
        od = mn.Dot(OB._p3(c4["O"]), 0.06, color=K)
        dt = def_text(4, BYRNE[4])
        ro = eqn(gline(("R", 3)), "=", gline(("B", 3)), f"= {L(c4, 'O', 'F1', F4.U):.0f}"); fit_right(ro, -0.9)
        self.step(mn.Create(circ), mn.Create(ch1), mn.Create(ch2), mn.Create(pr), mn.Create(pb), mn.FadeIn(od),
                  mn.Write(dt, run_time=1.6), mn.FadeIn(ro),
                  cap=r"Lines are equally distant when the perpendiculars from the centre are equal.", cite="Def. 4", rt=1.6)
        ro2 = eqn(gline(("K", 8), u=0.14), "=", gline(("K", 8), u=0.14), f"= {L(c4, 'A1', 'B1', F4.U):.0f}"); fit_right(ro2, -1.8)
        self.step(self.flash(ch1, K), self.flash(ch2, K), mn.FadeIn(ro2),
                  cap=r"Here both chords are 8 long: equal chords sit at equal distances.", cite="III.14", rt=1.2)
        # wrong turn 2/3
        badge = OB.wrong_turn_badge(2, 3)
        sl = bline(c4s, "O", "S", R, width=6)
        ghost = bline(c4, "O", "F1", R, width=2.5, dashed=True).set_opacity(0.5)
        self.step(mn.FadeIn(badge), mn.FadeOut(ro2), mn.FadeOut(ro), mn.Transform(pr, sl), mn.FadeIn(ghost),
                  cap=r"Near miss: measure from the centre to the chord along any line.", cite="Def. 4", rt=1.4)
        wr = eqn(gline(("R", 3.6)), "=", f"{c4s.slant:.3f}", "\u2260", "3", "=", gline(("B", 3))); fit_right(wr, -1.0)
        x2 = cross_by(wr)
        self.play(mn.FadeIn(wr), run_time=0.6)
        self.play(mn.Create(x2), *self.say(rf"The slanted line gives {c4s.slant:.3f}, not 3: only the perpendicular measures distance."),
                  run_time=0.6)
        self.hold()
        pr2 = bline(c4, "O", "F1", R, width=6)
        self.play(mn.FadeOut(mn.VGroup(badge, wr, x2, ghost)), mn.Transform(pr, pr2), mn.FadeOut(dt), run_time=0.7)
        # Def. 5
        ch3 = bline(c4f, "A3", "B3")
        py = bline(c4f, "O", "F3", Y, width=6)
        dt = def_text(5, BYRNE[5])
        ro = eqn(gline(("Y", 4)), f"= {L(c4f, 'O', 'F3', F4.U):.0f}", ">", "3 =", gline(("R", 3))); fit_right(ro, -0.9)
        self.bring_to_front(od)
        self.step(mn.Create(ch3), mn.Create(py), mn.Write(dt, run_time=1.4), mn.FadeIn(ro),
                  cap=r"The line on which the greater perpendicular falls is farther from the centre.", cite="Def. 5", rt=1.4)
        ro2 = eqn(gline(("K", 6), u=0.14), f"= {L(c4f, 'A3', 'B3', F4.U):.0f}", "<", "8"); fit_right(ro2, -1.8)
        self.step(self.flash(ch3, K), mn.FadeIn(ro2),
                  cap=r"The farther chord is the shorter one: 6 against 8.", cite="III.15", rt=1.0)
        self.clear_all()

        # ================================================================ Act 3: segments
        bar = act_bar("Segments").move_to(mn.ORIGIN)
        self.step(mn.FadeIn(bar), cap=r"Act 3 $\cdot$ the segment and its angles.")
        self.play(mn.FadeOut(bar), run_time=0.5)

        rcap = seg_poly(c6, "c", "O", "E2", "E1", R)
        bseg = seg_poly(c6, "c", "O", "E1", "E2", Bl)
        rim = ccirc(c6, "c", K, width=2.5)
        wchord = bline(c6, "E1", "E2", BG, width=5)
        dt = def_text(6, BYRNE[6])
        ro = eqn(swatch(R), "above", swatch(Bl), "below   base", gline(("K", 8), u=0.14), f"= {L(c6, 'E1', 'E2', F6.U):.0f}")
        fit_right(ro, -0.9)
        self.step(mn.FadeIn(rcap), mn.FadeIn(bseg), mn.Create(rim), mn.Create(wchord), mn.Write(dt, run_time=1.6), mn.FadeIn(ro),
                  cap=r"A segment is bounded by a straight line and the arc it cuts off.", cite="Def. 6", rt=1.6)
        ro2 = eqn(swatch(R), f"{c6.h_red:.0f}  +", swatch(Bl), f"{c6.h_blue:.0f}  = {c6.h_red + c6.h_blue:.0f} = diameter")
        fit_right(ro2, -1.8)
        self.step(mn.FadeIn(ro2), cap=r"One chord makes two segments: \byR{red} is 2 high, \byB{blue} is 8 high.", cite="Def. 6")
        # Def. 7: the mixed angle
        a2 = ang_of(c6, "O", "E2")
        sliver = OB.byrne_polygon([c6["E2"]] + arc_pts(c6, "c", a2, a2 + 24, 24)
                                  + [OB.lerp(c6["E2"], c6["E1"], 0.24)], Y)
        kchord = bline(c6, "E1", "E2", K, width=5)
        rim2 = ccirc(c6, "c", K, width=4)
        dt7 = def_text(7, BYRNE[7])
        ro7a = eqn(swatch(Y), "between", gline(("K", 3)), "and the arc"); fit_right(ro7a, -0.9)
        ro7 = eqn("part straight, part curved: no size"); fit_right(ro7, -1.7)
        self.step(mn.FadeOut(bseg), rcap.animate.set_fill(opacity=0.22), mn.FadeOut(wchord), mn.FadeIn(kchord),
                  mn.Transform(rim, rim2), mn.FadeIn(sliver), mn.FadeOut(dt), mn.FadeOut(ro), mn.FadeOut(ro2), mn.FadeIn(dt7), mn.FadeIn(ro7a),
                  mn.FadeIn(ro7),
                  cap=r"The angle of a segment lies between the chord and the arc.", cite="Def. 7", rt=1.4)
        # Def. 8: the angle in a segment
        l1, l2 = bline(c6, "P", "E1", K, width=5), bline(c6, "P", "E2", K, width=5)
        wb = OB.byrne_angle(c6["E1"], c6["P"], c6["E2"], Bl, radius=0.72)
        pd = mn.Dot(OB._p3(c6["P"]), 0.07, color=K)
        dt8 = def_text(8, BYRNE[8])
        ro = eqn(gang(Bl, INS), f"= {INS:.2f}\u00b0"); fit_right(ro, -1.3)
        self.step(mn.FadeOut(sliver), mn.FadeOut(rcap), mn.FadeOut(dt7), mn.FadeOut(ro7), mn.FadeOut(ro7a),
                  mn.Create(l1), mn.Create(l2), mn.FadeIn(wb), mn.FadeIn(pd), mn.Write(dt8, run_time=1.8), mn.FadeIn(ro),
                  cap=r"An angle in a segment has its vertex on the arc and its lines to the base ends.",
                  cite="Def. 8", rt=1.8)
        # Def. 9: the arc it stands on
        dotted = ccirc(c6, "c", K, width=3, dashed=True)
        a1 = ang_of(c6, "O", "E1")
        stand = mn.VMobject(stroke_color=K, stroke_width=8).set_points_as_corners([OB._p3(q) for q in arc_pts(c6, "c", a2, a1)])
        r1, r2 = bline(c6, "O", "E1", K, width=3, dashed=True), bline(c6, "O", "E2", K, width=3, dashed=True)
        wy = OB.byrne_angle(c6["E1"], c6["O"], c6["E2"], Y, radius=0.5)
        dt9 = def_text(9, BYRNE[9])
        ro9 = mn.VGroup(eqn(gang(Bl, INS), f"= {INS:.2f}\u00b0"), eqn(gang(Y, 100), f"= {CEN:.2f}\u00b0")
                        ).arrange(mn.RIGHT, buff=0.7); fit_right(ro9, -1.3)
        self.step(mn.FadeOut(rim), mn.FadeOut(kchord), mn.FadeIn(dotted), mn.Create(stand), mn.Create(r1), mn.Create(r2),
                  mn.FadeIn(wy), mn.FadeOut(dt8), mn.FadeIn(dt9), mn.FadeOut(ro), mn.FadeIn(ro9),
                  cap=r"The angle stands on the arc cut off between its two lines.", cite="Def. 9", rt=1.6)
        ro9b = eqn(gang(Y, 100), "=", "2 \u00d7", gang(Bl, INS)); fit_right(ro9b, -2.1)
        self.step(mn.FadeIn(ro9b), cap=r"The \byYt{angle at the centre} is twice the \byB{angle on the arc}.", cite="III.20")

        # moving check
        self.play(mn.FadeOut(mn.VGroup(dotted, stand, r1, r2, wy, dt9, ro9, ro9b, l1, l2, wb, pd)), run_time=0.6)
        rim = ccirc(c6, "c", K, width=4); base = bline(c6, "E1", "E2", K, width=4)
        self.add(rim, base)
        th = mn.ValueTracker(270.0)
        fig = mn.always_redraw(lambda: self._moving_fig(th.get_value()))
        self.add(fig)
        heads = mn.VGroup(words("point at", 24, MUTED), gang(Bl, INS))
        stops = []
        for p in STOPS:
            cm = seg_con(p)
            stops.append((p, math.degrees(math.atan2(p[1], p[0])) % 360, cm.ins))
        assert all(abs(s[2] - INS) < 1e-6 for s in stops)
        rows_m = [mn.VGroup(words(f"({p[0]}, {p[1]})", 26), words(f"{a:.2f}\u00b0", 26)) for p, _, a in stops]
        table = mn.VGroup(*heads, *[c for r in rows_m for c in r])
        table.arrange_in_grid(rows=6, cols=2, buff=(0.8, 0.26), col_alignments="lc")
        fit_right(table, 0.3, max_w=4.4)
        self.play(mn.FadeIn(heads), *self.say(r"Slide the point round the arc: the angle in the segment never changes.", "III.21"),
                  run_time=0.8)
        for i, (p, deg, _) in enumerate(stops):
            target = deg if deg > 90 else deg + 360       # (5, 0) is 360 on the lower arc
            self.play(th.animate.set_value(target), run_time=1.0)
            self.play(mn.FadeIn(rows_m[i]), run_time=0.4)
            self.wait(0.5)
        self.play(th.animate.set_value(270.0), run_time=1.0)
        self.hold()
        fig.clear_updaters()
        self.clear_all()

        # ================================================================ Act 4: sectors
        bar = act_bar("Sectors").move_to(mn.ORIGIN)
        self.step(mn.FadeIn(bar), cap=r"Act 4 $\cdot$ sectors, similar segments, circles with one centre.")
        self.play(mn.FadeOut(bar), run_time=0.5)

        c_ = c10
        _, rr, _ = c_.circles["c"]
        sec = OB.byrne_angle(c_["A"], c_["O"], c_["B"], Y, radius=rr)
        rim = ccirc(c_, "c", K, width=4)
        ra, rb = bline(c_, "O", "A", K, width=5), bline(c_, "O", "B", K, width=5)
        od = mn.Dot(OB._p3(c_["O"]), 0.06, color=K)
        dt = def_text(10, BYRNE[10])
        ro = eqn(OB.glyph_of(sec, 0.4), "= two radii + the arc"); fit_right(ro, -0.9)
        self.step(mn.Create(rim), mn.FadeIn(sec), mn.Create(ra), mn.Create(rb), mn.FadeIn(od), mn.Write(dt, run_time=1.4),
                  mn.FadeIn(ro),
                  cap=r"A sector is bounded by two radii and the arc between them.", cite="Def. 10", rt=1.4)
        qa = OB.rotate(c_["A"], c_["O"], 180); qb = OB.rotate(c_["B"], c_["O"], 180)
        grid = mn.VGroup(OB.byrne_segment(c_["A"], qa, MUTED, width=2, dashed=True),
                         OB.byrne_segment(c_["B"], qb, MUTED, width=2, dashed=True))
        ro2 = eqn(f"{c_.angle('A', 'O', 'B'):.0f}\u00b0 of 360\u00b0 = \u00bc"); fit_right(ro2, -1.8)
        self.step(mn.Create(grid), mn.FadeIn(ro2),
                  cap=r"These radii are square to each other, so the sector is a quarter of the circle.", cite="Def. 10", rt=1.2)
        self.clear_all()

        # Def. 11
        segA = self._seg_with_angle(c11, "big", "O", "E1", "E2", "P")
        segB = self._seg_with_angle(c11, "small", "o", "e1", "e2", "p")
        dt = def_text(11, BYRNE[11])
        ro = eqn(gang(Y, c11.a), "=", gang(Y, c11.b), f"= {c11.a:.2f}\u00b0"); fit_right(ro, -0.9)
        self.step(mn.FadeIn(segA), mn.FadeIn(segB), mn.Write(dt, run_time=1.2), mn.FadeIn(ro),
                  cap=r"Similar segments contain equal angles, whatever the size of the circle.", cite="Def. 11", rt=1.4)
        # wrong turn 3/3
        badge = OB.wrong_turn_badge(3, 3)
        segW = self._seg_with_angle(c11w, "small", "o", "e1", "e2", "p")
        ro3 = eqn(gline(("K", 8), u=0.14), "=", gline(("K", 8), u=0.14), f"= {c11w.base_b:.0f}"); fit_right(ro3, -0.9)
        self.step(mn.FadeIn(badge), mn.FadeOut(ro), mn.ReplacementTransform(segB, segW), mn.FadeIn(ro3),
                  cap=r"Near miss: give the two segments equal bases.", cite="Def. 11", rt=1.4)
        wr = eqn(gang(Y, c11w.a), f"= {c11w.a:.2f}\u00b0", "\u2260", f"{c11w.b:.0f}\u00b0 =", gang(Y, c11w.b)); fit_right(wr, -1.8)
        x3 = cross_by(wr)
        self.play(mn.FadeIn(wr), run_time=0.6)
        self.play(mn.Create(x3), *self.say(rf"Equal bases, unequal angles: {c11w.a:.2f}$^\circ$ against 90$^\circ$. Not similar."),
                  run_time=0.6)
        self.hold()
        self.clear_all()

        # Def. 12
        rings = mn.VGroup(*[mn.Circle(radius=r * 0.72, fill_color=c, fill_opacity=1, stroke_color=K, stroke_width=2.5)
                            for r, c in ((3, R), (2.3, BG), (1.7, Bl), (1.0, BG))]).move_to(mn.RIGHT * FIGX + mn.UP * 0.35)
        assert all(np.allclose(m.get_center(), rings[0].get_center()) for m in rings)
        cd = mn.Dot(rings[0].get_center(), 0.07, color=K)
        dt = def_text(12, BYRNE[12])
        ro = eqn(gcirc(R), gcirc(Bl), gcirc(K), "  one centre"); fit_right(ro, -0.9)
        self.step(mn.FadeIn(rings), mn.FadeIn(cd), mn.Write(dt, run_time=1.2), mn.FadeIn(ro),
                  cap=r"Circles with the same centre are concentric.", cite="Def. 12", rt=1.4)
        note = words("Joyce has 11 definitions; this one is in Byrne only.", 24, MUTED, slant=True)
        fit_right(note, -1.8)
        self.step(mn.FadeIn(note), cap=r"Byrne adds this twelfth name; Joyce's Book III stops at eleven.", cite="Def. 12")
        self.clear_all()

        # ---------------------------------------------------------------- small numbers
        rows = [("equal circles", "diameters 4 = 4", True),
                ("touching line", f"2 = radius;  tilted {c2t.dist:.3f} < 2", c2t.dist < 2),
                ("touching circles", "3 \u2212 1.5 = 1.5;  3 + 1 = 4", True),
                ("equal distances", "3 = 3;  chords 8 = 8", True),
                ("farther line", "4 > 3;  chord 6 < 8", True),
                ("angle in a segment", f"{INS:.2f}\u00b0 at five points", all(abs(s[2] - INS) < 1e-6 for s in stops)),
                ("angle at the centre", f"{CEN:.2f}\u00b0 = 2 \u00d7 {INS:.2f}\u00b0", abs(CEN - 2 * INS) < 1e-6),
                ("sector", "90\u00b0 = \u00bc of the circle", abs(c10.angle("A", "O", "B") - 90) < 1e-6),
                ("similar segments", f"{c11.a:.2f}\u00b0 = {c11.b:.2f}\u00b0", abs(c11.a - c11.b) < 1e-6)]
        assert all(ok for *_, ok in rows)
        panel = OB.check_panel(rows, size=24)
        if panel.height > 5.6:
            panel.scale_to_fit_height(5.6)
        panel.move_to(mn.UP * 0.45)
        self.step(mn.FadeIn(panel), cap=r"Small numbers: each definition checked on the figure it names.")
        self.clear_all()

        # ---------------------------------------------------------------- recap and close
        sc = OB.scorecard([("A line that meets it touches it", False), ("Any line to the chord is distance", False),
                           ("Equal bases make segments similar", False), ("Test each figure against its definition", True)])
        sc.move_to(mn.UP * 0.4)
        self.step(mn.FadeIn(sc), cap=r"Three near misses, one lesson: test every figure against its definition.")
        self.play(mn.FadeOut(sc), run_time=0.6)

        icon1 = mn.VGroup(mn.Circle(radius=0.5, stroke_color=K, stroke_width=4),
                          OB.byrne_segment((-0.8, -0.5), (0.8, -0.5), K, width=5))
        icon2 = mn.VGroup(mn.Circle(radius=0.5, stroke_color=K, stroke_width=4),
                          OB.byrne_segment((-0.4, -0.3), (0.4, -0.3), K, width=4), OB.byrne_segment((0, 0), (0, -0.3), R, width=5))
        icon3 = mn.VGroup(mn.Sector(radius=0.5, start_angle=0, angle=math.pi, fill_color=R, fill_opacity=1, stroke_width=0),
                          mn.Sector(radius=0.5, start_angle=math.pi, angle=math.pi, fill_color=Bl, fill_opacity=1, stroke_width=0))
        icon4 = mn.VGroup(mn.Sector(radius=0.5, start_angle=math.pi / 4, angle=math.pi / 2, fill_color=Y, fill_opacity=1, stroke_width=0),
                          mn.Circle(radius=0.5, stroke_color=K, stroke_width=4))
        icons = mn.VGroup(icon1, icon2, icon3, icon4).arrange(mn.RIGHT, buff=1.0).move_to(mn.UP * 0.6)
        self.step(mn.FadeIn(icons), cap=r"Definitions give us names.")
        line = mn.VGroup(words("III.1", 26, MUTED), mn.Arrow(mn.LEFT, mn.RIGHT, color=MUTED, stroke_width=2,
                                                              max_tip_length_to_length_ratio=0.12),
                         words("III.37", 26, MUTED)).arrange(mn.RIGHT, buff=0.2).next_to(icons, mn.DOWN, buff=0.8)
        self.step(icons.animate.arrange(mn.RIGHT, buff=1.8).move_to(mn.UP * 0.6), mn.FadeIn(line),
                  cap=r"Book III puts them to work: tangents from III.16, angles in segments from III.20.")
        self.clear_all()

        # ---------------------------------------------------------------- end card (as the Book I and II definition films)
        big = mn.Text("Definitions I\u2013XII", font=OB.SERIES["font"], font_size=72, color=INK, slant="ITALIC")
        credits = ["The 12 Definitions  \u00b7  Book III, Definitions 1\u201312",
                   "Figures, colours and proofs after Oliver Byrne's coloured Euclid (1847)",
                   "Statements compared with D. E. Joyce's edition of Euclid's Elements"]
        end = mn.VGroup(big, *[mn.Text(c, font=OB.SERIES["font"], font_size=22, color=MUTED) for c in credits]
                        ).arrange(mn.DOWN, buff=0.3)
        self.play(mn.FadeIn(end), run_time=1.0)
        self.hold()

    # ---------------------------------------------------------------- helpers
    def _moving_fig(self, deg):
        cm = seg_con(deg=deg)
        return mn.VGroup(bline(cm, "P", "E1", K, width=5), bline(cm, "P", "E2", K, width=5),
                         OB.byrne_angle(cm["E1"], cm["P"], cm["E2"], Bl, radius=0.72),
                         mn.Dot(OB._p3(cm["P"]), 0.07, color=K))

    def _seg_with_angle(self, con, key, c, e1, e2, p):
        segm = seg_poly(con, key, c, e1, e2, R, 0.85)
        _, r, _ = con.circles[key]
        return mn.VGroup(segm, ccirc(con, key, K, width=3), bline(con, e1, e2, K, width=4),
                         bline(con, p, e1, K, width=4), bline(con, p, e2, K, width=4),
                         OB.byrne_angle(con[e1], con[p], con[e2], Y, radius=r * 0.3),
                         mn.Dot(OB._p3(con[p]), 0.06, color=K))
