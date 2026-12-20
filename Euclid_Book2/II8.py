"""Euclid II.8, Four Rectangles and Square, on Oliver_Byrne_theme.py.
Byrne proves it with II.4 and II.7; Euclid's own eight-piece gnomon (Joyce) is shown as an extra step.
Render: manim -qh II8.py Prop8FourRectangles -o "II.8 Four Rectangles and Square"
"""
import manim as mn
import Oliver_Byrne_theme as OB
from book2_common import *

OB.series_config()
U = 0.72
ORIGIN = (-5.9, -2.4)
X = 5.0


def ii8_construction(z=2.0):
    """AB = 5 cut at C with CB = z, produced to D with BD = CB; square on AD; diagonal DE; grid of parallels."""
    f = Frame(ORIGIN, U)
    y, s = X - z, X + z
    con = OB.Construction("II.8")
    xs, hs = [0, y, X, s], [0, z, 2 * z, s]
    for i, a in enumerate(xs):
        for j, b in enumerate(hs):
            con.point(f"_{i}{j}", f(a, b))
    for nm, key in dict(A="_00", C="_10", B="_20", D="_30", E="_03", F="_33").items():
        con.point(nm, con[key])
    con.join("A", "C", Bl, cite="given"); con.join("C", "B", R, cite="given"); con.join("B", "D", Y, cite="I.3")
    for p, q in ("AE", "EF", "FD"):
        con.join(p, q, None, cite="I.46")
    con.join("D", "E", None, cite="Post. 1")
    for p, q in (("_10", "_13"), ("_20", "_23"), ("_01", "_31"), ("_02", "_32")):
        con.join(p, q, None, cite="I.31", dashed=True)
    L_ = lambda p, q: con.length(p, q) / U
    for k in ("_21", "_12"):
        con.check(f"{k} on the diagonal", abs(OB.cross(OB.vsub(con["E"], con["D"]), OB.vsub(con[k], con["D"]))) < 1e-9)
    con.equal("BD = CB (I.3)", L_("B", "D"), L_("C", "B"))
    cell = lambda i, j: area_u(con, (f"_{i}{j}", f"_{i+1}{j}", f"_{i+1}{j+1}", f"_{i}{j+1}"), U)
    gnom = sum(cell(i, j) for i in range(3) for j in range(3) if (i, j) != (0, 2))
    con.equal("corner square = AC^2", cell(0, 2), L_("A", "C") ** 2)
    con.equal("gnomon = 4 AB.BC", gnom, 4 * L_("A", "B") * L_("C", "B"))
    con.equal("II.4 on AD", L_("A", "D") ** 2, L_("A", "B") ** 2 + L_("B", "D") ** 2 + 2 * L_("A", "B") * L_("B", "D"))
    con.equal("II.7 on AB", L_("A", "B") ** 2 + L_("C", "B") ** 2, 2 * L_("A", "B") * L_("C", "B") + L_("A", "C") ** 2)
    con.equal("II.8", L_("A", "D") ** 2, 4 * L_("A", "B") * L_("C", "B") + L_("A", "C") ** 2)
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


def cellpoly(con, i0, j0, i1, j1, col, op=0.95):
    return OB.byrne_polygon([con[f"_{i0}{j0}"], con[f"_{i1}{j0}"], con[f"_{i1}{j1}"], con[f"_{i0}{j1}"]], col, op)


def ii4_pieces(con):
    return dict(sqAB=cellpoly(con, 0, 1, 2, 3, OB.BYRNE_PALE), sqBD=cellpoly(con, 2, 0, 3, 1, Y),
                r1=cellpoly(con, 0, 0, 2, 1, K), r2=cellpoly(con, 2, 1, 3, 3, K))


def ii7_pieces(con):
    return dict(sqAC=cellpoly(con, 0, 2, 1, 3, Bl), sqCB=cellpoly(con, 1, 1, 2, 2, R),
                k1=cellpoly(con, 0, 1, 1, 2, K), k2=cellpoly(con, 1, 2, 2, 3, K), sqBD=cellpoly(con, 2, 0, 3, 1, R),
                r1=cellpoly(con, 0, 0, 2, 1, K), r2=cellpoly(con, 2, 1, 3, 3, K))


def gnomon_pieces(con, nums=False):
    g = mn.VGroup()
    labels = mn.VGroup()
    for i in range(3):
        for j in range(3):
            if (i, j) == (0, 2):
                continue
            a = area_u(con, (f"_{i}{j}", f"_{i+1}{j}", f"_{i+1}{j+1}", f"_{i}{j+1}"), U)
            sq = abs(con[f"_{i+1}{j}"][0] - con[f"_{i}{j}"][0] - (con[f"_{i}{j+1}"][1] - con[f"_{i}{j}"][1])) < 1e-9
            p = cellpoly(con, i, j, i + 1, j + 1, R if sq else K)
            g.add(p)
            if nums:
                c = p.get_center() + (mn.RIGHT * 0.17 + mn.UP * 0.17 if sq else 0)
                labels.add(words(f"{a:g}", 26, "#FFFFFF").move_to(c))
    return g, labels


def line_mobs(con):
    d = dict(AC=seg(con, "A", "C", Bl), CB=seg(con, "C", "B", R), BD=seg(con, "B", "D", Y),
             sq=mn.VGroup(blk(con, "A", "E"), blk(con, "E", "F"), blk(con, "F", "D")), DE=blk(con, "D", "E"),
             vert=mn.VGroup(blk(con, "_10", "_13", True), blk(con, "_20", "_23", True)),
             hor=mn.VGroup(blk(con, "_01", "_31", True), blk(con, "_02", "_32", True)))
    for m in d.values():
        m.set_z_index(2)
    return d


def full_figure(con, nums=False):
    g, lab = gnomon_pieces(con, nums)
    corner = cellpoly(con, 0, 2, 1, 3, Bl)
    l = line_mobs(con)
    return mn.VGroup(corner, g, *l.values(), lab)


class Prop8FourRectangles(BookIIScene):
    NUM, NAME, ROMAN = 8, "Four Rectangles and Square", "VIII"
    ENUN = ("If a straight line is cut at random, then four times the rectangle contained by the whole and one of "
            "the segments plus the square on the remaining segment equals the square described on the whole and "
            "the aforesaid segment as on one straight line.")

    def construct(self):
        self.camera.background_color = BG
        self._cap = self._tag = None; self._rows = []
        con = ii8_construction()
        Ln = line_mobs(con)
        n = lambda p, q: round(con.length(p, q) / U, 9)
        AB, CB, AC, AD = n("A", "B"), n("C", "B"), n("A", "C"), n("A", "D")
        WHOLE, RED = (lambda: gline(("B", 3), ("R", 2))), (lambda: gline(("R", 2)))
        ALL = lambda: gsq(("B", 3), ("R", 2), ("Y", 2))
        stmt = eq_row(ALL(), "=", "4", "·", WHOLE(), "·", RED(), "+", gsq(("B", 3)))

        self.title()
        self.step(mn.Create(Ln["AC"]), mn.Create(Ln["CB"]),
                  cap=r"A straight line is cut anywhere: into \byB{blue} and \byR{red}.", cite="given")
        self.step(mn.Create(Ln["BD"]), cap=r"Produce it by the \byYt{yellow} line, equal to \byR{red}.", cite="I.3")
        fit_right(stmt, 1.2)
        self.step(mn.FadeIn(stmt), cap=r"Is the square on the long line four rectangles whole by \byR{red}, plus \byB{blue} squared?")
        self.play(mn.FadeOut(stmt), run_time=0.5)

        fig = full_figure(con)
        self.play(mn.FadeIn(fig), mn.FadeOut(mn.VGroup(Ln["AC"], Ln["CB"], Ln["BD"])), run_time=0.6)
        corner = OB.byrne_polygon([con[x] for x in ("_02", "_12", "_13", "_03")], BG, 0, edge=R).set_stroke(width=5)
        v1 = 4 * AB * CB
        self.wrong_turn(1, fig, mn.VGroup(corner, words("?", 40, R).move_to(corner)), [
            words("Just the four rectangles:", 28, slant=True),
            eq_row("4", "·", WHOLE(), "·", RED()),
            words(f"4 x {AB * CB:g} = {v1:g},  not {AD ** 2:g}", 30, R)],
            r"Wrong turn: four rectangles alone give 40, not 49. The corner square is missing.")
        small = OB.byrne_polygon([con["_02"], OB.vadd(con["_02"], (CB * U, 0)), OB.vadd(con["_03"], (CB * U, 0)),
                                  OB.vadd(con["_03"], (0, 0))], R, 0.95)
        small = cellpoly(con, 0, 2, 1, 3, BG, 0)
        sq_red = OB.byrne_polygon([OB.vadd(con["_03"], (0, -CB * U)), OB.vadd(con["_03"], (CB * U, -CB * U)),
                                   OB.vadd(con["_03"], (CB * U, 0)), con["_03"]], R, 0.95)
        v2 = v1 + CB ** 2
        self.wrong_turn(2, fig, mn.VGroup(corner.copy(), sq_red), [
            words("Corner square on the wrong part:", 28, slant=True),
            eq_row("4", "·", WHOLE(), "·", RED(), "+", gsq(("R", 2))),
            words(f"{v1:g} + {CB ** 2:g} = {v2:g},  not {AD ** 2:g}", 30, R)],
            r"Wrong turn: put the square on \byR{red} in the corner. 44 is not 49.")
        g, lab = gnomon_pieces(con, nums=True)
        v3 = 8 * AC * CB + AC ** 2
        self.wrong_turn(3, fig, mn.VGroup(g, lab, Ln["DE"].copy()), [
            words("All eight pieces alike:", 28, slant=True),
            words(f"8 x {AC * CB:g} + {AC ** 2:g} = {v3:g},  not {AD ** 2:g}", 30, R)],
            r"Wrong turn: take Euclid's eight pieces as all alike. Four are 6, but four are only 4.", "I.43")
        assert v1 == 40 and v2 == 44 and v3 == 57
        self.score([("Four rectangles alone: 40", False), ("Square on red: 44", False),
                    ("Eight equal pieces: 57", False), ("Byrne: II.4, then II.7, 49", True)],
                   r"Three wrong turns. Byrne's way leans on two earlier propositions: II.4 and II.7.")
        self.play(mn.FadeOut(fig), run_time=0.6)

        self.add(Ln["AC"], Ln["CB"], Ln["BD"])
        self.step(mn.Create(Ln["sq"]), cap=r"On the whole produced line describe a square.", cite="I.46")
        self.step(mn.Create(Ln["DE"]), cap=r"Draw its diagonal.", cite="Post. 1")
        self.step(mn.Create(Ln["vert"]), mn.Create(Ln["hor"]),
                  cap=r"Draw parallels through the cuts, and through their crossings with the diagonal.", cite="I.31")

        P4 = ii4_pieces(con)
        r1 = eq_row(ALL(), "=", gsq(("Y", 2)), "+", gsq(("B", 3), ("R", 2)), "+", "2", WHOLE(), "·", gline(("Y", 2)))
        self.step(*[mn.FadeIn(m) for m in P4.values()], mn.FadeIn(r1), *self.put_row(r1),
                  cap=r"By II.4: the big square is two squares and two black rectangles whole by \byYt{yellow}.", cite="II.4")
        P7 = ii7_pieces(con)
        r2 = eq_row(gsq(("R", 2)), "+", gsq(("B", 3), ("R", 2)), "=", "2", WHOLE(), "·", RED(), "+", gsq(("B", 3)))
        self.step(*[mn.FadeOut(m) for m in P4.values()], *[mn.FadeIn(m) for m in P7.values()], mn.FadeIn(r2),
                  *self.put_row(r2),
                  cap=r"By II.7: the two squares are twice whole by \byR{red}, plus the \byB{blue} square.", cite="II.7")
        r3 = stmt.copy()
        self.step(self.flash(mn.VGroup(P7["r1"], P7["r2"], P7["k1"], P7["k2"]), K), mn.FadeIn(r3), *self.put_row(r3),
                  cap=r"\byYt{Yellow} equals \byR{red}, so it is four rectangles whole by \byR{red}, plus \byB{blue} squared.")
        g, lab = gnomon_pieces(con, nums=True)
        r4 = words(f"4 x ({AC * CB:g} + {CB * CB:g}) + {AC ** 2:g} = {AD ** 2:g}", 32)
        self.step(*[mn.FadeOut(m) for m in P7.values()], mn.FadeIn(cellpoly(con, 0, 2, 1, 3, Bl)), mn.FadeIn(g),
                  mn.FadeIn(lab), *self.clear_rows(), mn.FadeIn(r4), *self.put_row(r4),
                  cap=r"Euclid's own route: the L is four black and four \byR{red} pieces, four times whole by \byR{red}.",
                  cite="I.43, I.36")

        self.clear_all()
        zv = mn.ValueTracker(2.0)
        mov = mn.always_redraw(lambda: full_figure(ii8_construction(zv.get_value())))
        lhs = mn.DecimalNumber(49, num_decimal_places=2, font_size=36, color=INK)
        rhs = mn.DecimalNumber(49, num_decimal_places=2, font_size=36, color=INK)
        lhs.add_updater(lambda m: m.set_value((5 + zv.get_value()) ** 2))
        rhs.add_updater(lambda m: m.set_value(20 * zv.get_value() + (5 - zv.get_value()) ** 2))
        ro = mn.VGroup(eq_row(ALL(), "=", lhs), eq_row("4", "·", WHOLE(), "·", RED(), "+", gsq(("B", 3)), "=", rhs)
                       ).arrange(mn.DOWN, buff=0.45, aligned_edge=mn.LEFT)
        fit_right(ro, 0.8)
        self.add(mov)
        self.play(mn.FadeIn(ro), *self.say(r"Check: move the cut. Both sides change, and stay equal.", "check"), run_time=0.6)
        self.play(zv.animate.set_value(1.0), run_time=1.8)
        self.play(zv.animate.set_value(2.8), run_time=2.4)
        self.play(zv.animate.set_value(2.0), run_time=1.4)
        for m in (lhs, rhs, mov):
            m.clear_updaters()
        self.hold()
        self.play(mn.FadeOut(ro), run_time=0.5)

        rows = [("whole 5, blue 3, red 2", f"{AB:g}, {AC:g}, {CB:g}", True),
                ("long line squared", f"{AD:g}^2 = {AD ** 2:g}", True),
                ("four rectangles", f"4 x {AB:g} x {CB:g} = {4 * AB * CB:g}", True),
                ("plus blue squared", f"{4 * AB * CB:g} + {AC ** 2:g} = {4 * AB * CB + AC ** 2:g}",
                 abs(AD ** 2 - 4 * AB * CB - AC ** 2) < 1e-9)]
        assert all(ok for *_, ok in rows)
        panel = OB.check_panel(rows).scale(0.85)
        fit_right(panel, 0.5)
        self.step(mn.FadeIn(panel), cap=r"With small numbers: 7 squared is 49, and 4 by 5 by 2 is 40, plus 9 is 49.")
        self.play(mn.FadeOut(panel), run_time=0.5)
        self.ending(r"Whole and part as one line, squared: four rectangles, plus the other part squared.", "II.8")
