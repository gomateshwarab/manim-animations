"""Euclid II.7, Whole and One Part, on Oliver_Byrne_theme.py.
Render: manim -qh II7.py Prop7WholeAndOnePart -o "II.7 Whole and One Part"
"""
import manim as mn
import Oliver_Byrne_theme as OB
from book2_common import *

OB.series_config()
U = 0.95
ORIGIN = (-5.9, -2.35)
W = 5.0


def ii7_construction(z=2.0):
    """AB = 5 cut at C with CB = z; square ADEB above AB; diagonal BD; parallels through C and G (Joyce II.7)."""
    f = Frame(ORIGIN, U)
    y = W - z
    con = OB.Construction("II.7")
    pts = dict(A=(0, 0), C=(y, 0), B=(W, 0), D=(0, W), E=(W, W), G=(y, z), F=(W, z), H=(0, z), K=(y, W))
    for n_, (a, b) in pts.items():
        con.point(n_, f(a, b))
    con.join("A", "C", Bl, cite="given"); con.join("C", "B", R, cite="given")
    for p, q in ("AD", "DE", "EB"):
        con.join(p, q, None, cite="I.46")
    con.join("B", "D", None, cite="Post. 1")
    con.join("C", "K", None, cite="I.31", dashed=True); con.join("H", "F", None, cite="I.31", dashed=True)
    L_ = lambda p, q: con.length(p, q) / U
    A_ = lambda *n: area_u(con, n, U)
    con.check("G on the diagonal BD", abs(OB.cross(OB.vsub(con["D"], con["B"]), OB.vsub(con["G"], con["B"]))) < 1e-9)
    con.equal("AG = GE (I.43)", A_("A", "C", "G", "H"), A_("G", "F", "E", "K"))
    con.equal("CF is the square on CB", A_("C", "B", "F", "G"), L_("C", "B") ** 2)
    con.equal("DG is the square on AC", A_("H", "G", "K", "D"), L_("A", "C") ** 2)
    con.equal("AF = AB by BC", A_("A", "B", "F", "H"), L_("A", "B") * L_("C", "B"))
    con.equal("CE = AB by BC", A_("C", "B", "E", "K"), L_("A", "B") * L_("C", "B"))
    con.equal("AF + CE = gnomon + CF", A_("A", "B", "F", "H") + A_("C", "B", "E", "K"),
              (L_("A", "B") ** 2 - L_("A", "C") ** 2) + L_("C", "B") ** 2)
    con.equal("II.7", L_("A", "B") ** 2 + L_("C", "B") ** 2, 2 * L_("A", "B") * L_("C", "B") + L_("A", "C") ** 2)
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


def pieces(con):
    return dict(AG=piece(con, "ACGH", Y), CF=piece(con, "CBFG", Bl), GE=piece(con, "GFEK", K), DG=piece(con, "HGKD", R))


def line_mobs(con):
    d = dict(AC=seg(con, "A", "C", Bl), CB=seg(con, "C", "B", R),
             sq=mn.VGroup(blk(con, "A", "D"), blk(con, "D", "E"), blk(con, "E", "B")),
             BD=blk(con, "B", "D"), CK=blk(con, "C", "K", True), HF=blk(con, "H", "F", True))
    for m in d.values():
        m.set_z_index(2)
    return d


def full_figure(con):
    p, l = pieces(con), line_mobs(con)
    return mn.VGroup(*p.values(), *l.values())


class Prop7WholeAndOnePart(BookIIScene):
    NUM, NAME, ROMAN = 7, "Whole and One Part", "VII"
    ENUN = ("If a straight line is cut at random, then the sum of the square on the whole and that on one of the "
            "segments equals twice the rectangle contained by the whole and the said segment plus the square on "
            "the remaining segment.")

    def construct(self):
        self.camera.background_color = BG
        self._cap = self._tag = None; self._rows = []
        con = ii7_construction()
        P, Ln = pieces(con), line_mobs(con)
        n = lambda p, q: round(con.length(p, q) / U, 9)
        WHOLE, RED, BLUE = (lambda: gline(("B", 3), ("R", 2))), (lambda: gline(("R", 2))), (lambda: gline(("B", 3)))
        stmt = eq_row(gsq(("B", 3), ("R", 2)), "+", gsq(("R", 2)), "=", "2", WHOLE(), "·", RED(), "+", gsq(("B", 3)))
        ab, cb, ac = n("A", "B"), n("C", "B"), n("A", "C")

        self.title()
        self.step(mn.Create(Ln["AC"]), mn.Create(Ln["CB"]),
                  cap=r"A straight line is cut anywhere: into \byB{blue} and \byR{red}.", cite="given")
        fit_right(stmt, 1.2)
        self.step(mn.FadeIn(stmt), cap=r"Whole squared plus \byR{red} squared: twice whole by \byR{red}, plus \byB{blue} squared?")
        self.play(mn.FadeOut(stmt), run_time=0.5)

        fig = full_figure(con)
        self.play(mn.FadeIn(fig), mn.FadeOut(mn.VGroup(Ln["AC"], Ln["CB"])), run_time=0.6)
        q = lambda p: words("?", 34, R).move_to(p)
        out = lambda names: OB.byrne_polygon([con[x] for x in names], BG, 0, edge=R).set_stroke(width=4)
        o1, o2 = out("ACGH"), out("GFEK")
        v1 = ac ** 2 + 2 * cb ** 2
        self.wrong_turn(1, fig, mn.VGroup(P["DG"].copy(), P["CF"].copy(), o1, o2, q(o1.get_center()), q(o2.get_center())), [
            words("Square term by term:", 28, slant=True),
            eq_row(gsq(("B", 3)), "+", gsq(("R", 2)), "+", gsq(("R", 2))),
            words(f"{ac ** 2:g} + {cb ** 2:g} + {cb ** 2:g} = {v1:g},  not {ab ** 2 + cb ** 2:g}", 30, R)],
            r"Wrong turn: square the whole part by part. 17 is not 29: two rectangles are missing.", "II.4")
        v2 = 2 * ab * ac + cb ** 2
        big = OB.byrne_polygon([con["A"], con["B"], OB.vadd(con["B"], (0, ac * U)), OB.vadd(con["A"], (0, ac * U))],
                               BG, 0, edge=R).set_stroke(width=4)
        self.wrong_turn(2, fig, big, [
            words("Rectangle on the other part:", 28, slant=True),
            eq_row("2", WHOLE(), "·", BLUE(), "+", gsq(("R", 2))),
            words(f"{2 * ab * ac:g} + {cb ** 2:g} = {v2:g},  not {ab ** 2 + cb ** 2:g}", 30, R)],
            r"Wrong turn: use the rectangle on \byB{blue} instead. 34 is not 29.")
        strip = OB.byrne_polygon([con[x] for x in "ABFH"], BG, 0, edge=Y).set_stroke(width=6)
        col = OB.byrne_polygon([con[x] for x in "CBEK"], BG, 0, edge=K).set_stroke(width=6)
        v3, gn = 2 * ab * cb, ab ** 2 - ac ** 2
        self.wrong_turn(3, fig, mn.VGroup(P["CF"].copy(), strip, col), [
            words("Strip and column fill the L:", 28, slant=True),
            words(f"{ab * cb:g} + {ab * cb:g} = {v3:g},  but the L is {gn:g}", 30, R)],
            r"Wrong turn: strip and column overlap in the \byB{blue} square. 20 is not the 16 of the L.")
        assert v1 == 17 and v2 == 34 and v3 == 20 and gn == 16
        self.score([("Term by term: 17, not 29", False), ("Other part: 34, not 29", False),
                    ("Overlap ignored: 20, not 16", False), ("Euclid: the square on the whole, 29", True)],
                   r"Three wrong turns. Euclid's way: one square on the whole line, cut in four.")
        self.play(mn.FadeOut(fig), run_time=0.6)

        self.add(Ln["AC"], Ln["CB"])
        self.step(mn.Create(Ln["sq"]), cap=r"On the whole line describe a square.", cite="I.46")
        self.step(mn.Create(Ln["BD"]), cap=r"Draw its diagonal.", cite="Post. 1")
        self.step(mn.Create(Ln["CK"]), cap=r"Where \byB{blue} meets \byR{red}, draw a parallel to the side.", cite="I.31")
        self.step(mn.Create(Ln["HF"]), cap=r"Through its crossing with the diagonal, draw a parallel to the base.", cite="I.31")

        r1 = eq_row(gof(P["AG"]), "=", gof(P["GE"]))
        self.step(mn.FadeIn(P["AG"]), mn.FadeIn(P["GE"]), mn.FadeIn(r1), *self.put_row(r1),
                  cap=r"The \byYt{yellow} and black pieces are complements about the diagonal: equal.", cite="I.43")
        r2 = eq_row(gof(P["AG"], P["CF"]), "=", gof(P["CF"], P["GE"]))
        self.step(mn.FadeIn(P["CF"]), mn.FadeIn(r2), *self.put_row(r2),
                  cap=r"Add the \byB{blue} square to each: the bottom strip equals the right column.", cite="C.N. 2")
        r3 = eq_row(gof(P["CF"]), "=", gsq(("R", 2)), ",", gof(P["AG"], P["CF"]), "=", WHOLE(), "·", RED())
        self.step(self.flash(mn.VGroup(P["AG"], P["CF"]), Y), mn.FadeIn(r3), *self.put_row(r3),
                  cap=r"The \byB{blue} square is the square on \byR{red}, so each is whole by \byR{red}.", cite="II.4 (Byrne)")
        r4 = eq_row(gof(P["DG"]), "=", gsq(("B", 3)))
        self.step(mn.FadeIn(P["DG"]), mn.FadeIn(r4), *self.put_row(r4),
                  cap=r"The \byR{red} square is the square on \byB{blue}.", cite="II.4 (Byrne)")
        r5 = eq_row(gof(P["AG"], P["CF"]), "+", gof(P["CF"], P["GE"]), "+", gof(P["DG"]), "=",
                    gof(*P.values()), "+", gof(P["CF"]))
        self.step(mn.FadeIn(r5), *self.put_row(r5),
                  cap=r"Strip, column and \byR{red} square fill the whole square, with \byB{blue} counted twice.", cite="C.N. 2")
        r6 = stmt.copy()
        self.step(mn.FadeIn(r6), *self.put_row(r6),
                  cap=r"So whole squared plus \byR{red} squared is twice whole by \byR{red}, plus \byB{blue} squared.")

        self.clear_all()
        zv = mn.ValueTracker(2.0)
        mov = mn.always_redraw(lambda: full_figure(ii7_construction(zv.get_value())))
        lhs = mn.DecimalNumber(29, num_decimal_places=2, font_size=36, color=INK)
        rhs = mn.DecimalNumber(29, num_decimal_places=2, font_size=36, color=INK)
        lhs.add_updater(lambda m: m.set_value(25 + zv.get_value() ** 2))
        rhs.add_updater(lambda m: m.set_value(10 * zv.get_value() + (5 - zv.get_value()) ** 2))
        ro = mn.VGroup(eq_row(gsq(("B", 3), ("R", 2)), "+", gsq(("R", 2)), "=", lhs),
                       eq_row("2", WHOLE(), "·", RED(), "+", gsq(("B", 3)), "=", rhs)).arrange(mn.DOWN, buff=0.45, aligned_edge=mn.LEFT)
        fit_right(ro, 0.8)
        self.add(mov)
        self.play(mn.FadeIn(ro), *self.say(r"Check: move the cut. Both sides change, and stay equal.", "check"), run_time=0.6)
        self.play(zv.animate.set_value(1.0), run_time=1.8)
        self.play(zv.animate.set_value(3.5), run_time=2.6)
        self.play(zv.animate.set_value(2.0), run_time=1.6)
        for m in (lhs, rhs, mov):
            m.clear_updaters()
        self.hold()
        self.play(mn.FadeOut(ro), run_time=0.5)

        rows = [("whole 5, blue 3, red 2", f"{ab:g}, {ac:g}, {cb:g}", True),
                ("whole sq. + red sq.", f"{ab ** 2:g} + {cb ** 2:g} = {ab ** 2 + cb ** 2:g}", True),
                ("twice whole by red", f"2 x {ab:g} x {cb:g} = {2 * ab * cb:g}", True),
                ("plus blue squared", f"{2 * ab * cb:g} + {ac ** 2:g} = {2 * ab * cb + ac ** 2:g}",
                 abs(ab ** 2 + cb ** 2 - 2 * ab * cb - ac ** 2) < 1e-9)]
        assert all(ok for *_, ok in rows)
        panel = OB.check_panel(rows).scale(0.85)
        fit_right(panel, 0.5)
        self.step(mn.FadeIn(panel), cap=r"With small numbers: 25 + 4 = 29, and 2 by 5 by 2 is 20, plus 9 is 29.")
        self.play(mn.FadeOut(panel), run_time=0.5)
        self.ending(r"Whole squared plus one part squared: twice their rectangle, plus the other part squared.", "II.7")
