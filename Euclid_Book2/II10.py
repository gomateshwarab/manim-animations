"""Euclid II.10, Extended Parts Doubled, on Oliver_Byrne_theme.py.
Render: manim -qh II10.py Prop10ExtendedPartsDoubled -o "II.10 Extended Parts Doubled"
"""
import manim as mn
import Oliver_Byrne_theme as OB
from book2_common import *

OB.series_config()
U = 1.05
ORIGIN = (-6.2, 0.4)
HALF = 2.0


def ii10_construction(bd=1.0):
    """AB = 4 bisected at C, produced to D (BD = bd). CE at right angles, CE = AC; EF parallel to AD,
    DF parallel to CE; EB and FD produced meet at G below AD (Post. 5); join AG (Joyce II.10)."""
    f = Frame(ORIGIN, U)
    dx = 2 * HALF + bd
    con = OB.Construction("II.10")
    pts = dict(A=(0, 0), C=(HALF, 0), B=(2 * HALF, 0), D=(dx, 0), E=(HALF, HALF), F=(dx, HALF), G=(dx, 2 * HALF - dx))
    for n_, (a, b) in pts.items():
        con.point(n_, f(a, b))
    con.join("A", "C", R, cite="given"); con.join("C", "B", Y, cite="given"); con.join("B", "D", Bl, cite="given")
    con.join("C", "E", R, cite="I.11, I.3")
    for p, q in ("AE", "EB", "EF", "BG", "DG", "AG"):
        con.join(p, q, None)
    con.join("F", "D", R, cite="I.31")
    L_ = lambda p, q: con.length(p, q) / U
    sq = lambda p, q: L_(p, q) ** 2
    G2 = OB.line_line(con["E"], con["B"], con["F"], con["D"])
    con.check("EB and FD meet at G below the line", OB.near(G2, con["G"]) and con["G"][1] < con["A"][1])
    con.equal("CE = AC", L_("C", "E"), L_("A", "C"))
    con.equal("angle AEB right", con.angle("A", "E", "B"), 90.0)
    con.equal("BD = DG", L_("B", "D"), L_("D", "G"))
    con.equal("EF = FG", L_("E", "F"), L_("F", "G"))
    con.equal("EF = CD", L_("E", "F"), L_("C", "D"))
    con.equal("AE^2 = 2 AC^2", sq("A", "E"), 2 * sq("A", "C"))
    con.equal("EG^2 = 2 CD^2", sq("E", "G"), 2 * sq("C", "D"))
    con.equal("AG^2 = AE^2 + EG^2", sq("A", "G"), sq("A", "E") + sq("E", "G"))
    con.equal("AG^2 = AD^2 + DG^2", sq("A", "G"), sq("A", "D") + sq("D", "G"))
    con.equal("II.10", sq("A", "D") + sq("B", "D"), 2 * (sq("A", "C") + sq("C", "D")))
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


def line_mobs(con):
    return dict(AC=seg(con, "A", "C", R), CB=seg(con, "C", "B", Y), BD=seg(con, "B", "D", Bl),
                CE=seg(con, "C", "E", R), AE=blk(con, "A", "E", True), EB=blk(con, "E", "B"),
                EF=blk(con, "E", "F", True), FD=seg(con, "F", "D", R),
                BG=blk(con, "B", "G", True), DG=blk(con, "D", "G", True), AG=blk(con, "A", "G"))


def angles(con):
    a = lambda p, v, q, c, r=0.4: OB.byrne_angle(con[p], con[v], con[q], c, radius=r)
    return dict(A=a("B", "A", "E", K, 0.55), El=a("A", "E", "C", Y), Er=a("C", "E", "B", Y),
                B=a("E", "B", "A", R, 0.45), Bg=a("D", "B", "G", R, 0.3), Gb=a("B", "G", "D", Bl, 0.35),
                Gf=a("E", "G", "F", Bl, 0.55))


def full_figure(con):
    an = angles(con)
    return mn.VGroup(an["A"], an["El"], an["Er"], an["B"], *line_mobs(con).values())


class Prop10ExtendedPartsDoubled(BookIIScene):
    NUM, NAME, ROMAN = 10, "Extended Parts Doubled", "X"
    ENUN = ("If a straight line is bisected, and a straight line is added to it in a straight line, then the square "
            "on the whole with the added straight line and the square on the added straight line both together are "
            "double the sum of the square on the half and the square described on the straight line made up of the "
            "half and the added straight line as on one straight line.")

    def construct(self):
        self.camera.background_color = BG
        self._cap = self._tag = None; self._rows = []
        con = ii10_construction()
        Ln, An = line_mobs(con), angles(con)
        n = lambda p, q: round(con.length(p, q) / U, 9)
        AD, BD, AC, CD = n("A", "D"), n("B", "D"), n("A", "C"), n("C", "D")
        stmt = eq_row(gsq(("R", 2), ("Y", 2), ("B", 1)), "+", gsq(("B", 1)), "=", "2", "·", gsq(("Y", 2)), "+",
                      "2", "·", gsq(("Y", 2), ("B", 1)))

        self.title()
        self.step(mn.Create(Ln["AC"]), mn.Create(Ln["CB"]),
                  cap=r"A straight line is cut in half: \byR{red} and \byYt{yellow} are equal.", cite="given")
        self.step(mn.Create(Ln["BD"]), cap=r"It is produced by any length: the \byB{blue} line.", cite="given")
        fit_right(stmt, 1.8)
        self.step(mn.FadeIn(stmt), cap=r"Whole squared plus \byB{blue} squared: twice the half's square plus twice \byYt{yellow}-\byB{blue} squared?")
        self.play(mn.FadeOut(stmt), run_time=0.5)

        fig = full_figure(con)
        self.play(mn.FadeIn(fig), mn.FadeOut(mn.VGroup(Ln["AC"], Ln["CB"], Ln["BD"])), run_time=0.6)
        lhs = AD ** 2 + BD ** 2
        self.wrong_turn(1, fig, mn.VGroup(), [
            words("Forget the doubling:", 28, slant=True),
            words(f"{AD ** 2:g} + {BD ** 2:g} = {lhs:g},  but {AC ** 2:g} + {CD ** 2:g} = {AC ** 2 + CD ** 2:g}", 30, R)],
            r"Wrong turn: leave out the doubling. 26 against 13: exactly half.")
        self.wrong_turn(2, fig, mn.VGroup(), [
            words("Leave out the added square:", 28, slant=True),
            eq_row(gsq(("R", 2), ("Y", 2), ("B", 1)), "=", "2", "·", gsq(("Y", 2)), "+", "2", "·", gsq(("Y", 2), ("B", 1))),
            words(f"{AD ** 2:g},  but 2 x ({AC ** 2:g} + {CD ** 2:g}) = {2 * (AC ** 2 + CD ** 2):g}", 30, R)],
            r"Wrong turn: drop the square on \byB{blue}. 25 is one short of 26.")
        f = Frame(ORIGIN, U)
        up = mn.VGroup(OB.byrne_segment(con["D"], f(5, 2.75), R, width=5, dashed=True, kind="red_dotted"),
                       OB.byrne_segment(con["E"], f(1.25, 2.75), K, width=4, dashed=True, kind="black_dotted"),
                       Ln["CE"].copy(), Ln["EB"].copy(), Ln["EF"].copy(), Ln["FD"].copy(),
                       Ln["AC"].copy(), Ln["CB"].copy(), Ln["BD"].copy())
        gap_top = OB.dist(f(5, 2.75), f(1.25, 2.75)) / U
        self.wrong_turn(3, fig, up, [
            words("Look for the meeting point above:", 28, slant=True),
            words(f"the lines are {gap_top:.1f} apart and spreading", 28, R)],
            r"Wrong turn: extend the lines upward. They spread apart; they meet only below the line.", "Post. 5")
        assert lhs == 26 and AC ** 2 + CD ** 2 == 13 and AD ** 2 == 25
        self.score([("No doubling: 13, not 26", False), ("No added square: 25, not 26", False),
                    ("Meeting point above: none", False), ("Euclid: right triangles below, 26", True)],
                   r"Three wrong turns. Euclid's way: right triangles, with the meeting point below the line.")
        self.play(mn.FadeOut(fig), run_time=0.6)

        self.add(Ln["AC"], Ln["CB"], Ln["BD"])
        ra = OB.byrne_right_angle(con["A"], con["C"], con["E"], OB.BYRNE_MUTED, radius=0.25)
        self.step(mn.Create(Ln["CE"]), mn.FadeIn(ra),
                  cap=r"At the midpoint raise the \byR{red} line at right angles, equal to the half.", cite="I.11, I.3")
        self.step(mn.Create(Ln["AE"]), mn.Create(Ln["EB"]), mn.FadeOut(ra),
                  cap=r"Join its top to both ends of the first line.", cite="Post. 1")
        self.step(mn.Create(Ln["EF"]), mn.Create(Ln["FD"]),
                  cap=r"Draw a parallel to the base through the top, and the \byR{red} parallel from the far end.",
                  cite="I.31")
        self.step(mn.Create(Ln["BG"]), mn.Create(Ln["DG"]), mn.Create(Ln["AG"]),
                  cap=r"The sloping line and the \byR{red} parallel, produced, meet below. Join that point to the start.",
                  cite="Post. 5")

        r1 = eq_row(OB.glyph_angle(K, 45), "=", OB.glyph_angle(Y, 45), ",", OB.glyph_angle(R, 45), "=",
                    OB.glyph_angle(Y, 45))
        self.step(mn.FadeIn(An["A"]), mn.FadeIn(An["El"]), mn.FadeIn(An["Er"]), mn.FadeIn(An["B"]), mn.FadeIn(r1),
                  *self.put_row(r1),
                  cap=r"Both triangles on the \byR{red} upright have equal sides: every angle shown is half right.",
                  cite="I.5, I.32")
        r2 = eq_row(OB.glyph_angle(Y, 90), "=", "a right angle")
        self.step(self.flash(mn.VGroup(An["El"], An["Er"]), Y), mn.FadeIn(r2), *self.put_row(r2),
                  cap=r"So the two \byYt{yellow} angles at the top make a right angle.", cite="I.32")
        r3 = eq_row(gline(("K", 1, True)), "=", gline(("B", 1)))
        self.step(mn.FadeIn(An["Bg"]), mn.FadeIn(An["Gb"]), mn.FadeIn(r3), *self.put_row(r3),
                  cap=r"Below \byB{blue}, a small triangle with two half right angles: its upright equals \byB{blue}.",
                  cite="I.15, I.29, I.6")
        r4 = eq_row(gline(("K", 3, True)), "=", gline(("R", 3)), "=", gline(("Y", 2), ("B", 1)))
        self.step(mn.FadeIn(An["Gf"]), mn.FadeIn(r4), *self.put_row(r4),
                  cap=r"In the big right triangle the dotted top equals the long \byR{red} side, and equals \byYt{yellow}-\byB{blue}.",
                  cite="I.34, I.6")
        r5 = eq_row(gsq(("K", 2.8, True)), "=", "2", "·", gsq(("R", 2)))
        self.step(self.flash(Ln["AE"], K), mn.FadeIn(r5), *self.put_row(r5),
                  cap=r"The dotted line on the left, squared, is twice the half squared.", cite="I.47")
        r6 = eq_row(gsq(("K", 4.2)), "=", "2", "·", gsq(("Y", 2), ("B", 1)))
        self.step(self.flash(mn.VGroup(Ln["EB"], Ln["BG"]), K), mn.FadeIn(r6), *self.put_row(r6),
                  cap=r"The sloping line down to the meeting point, squared, is twice \byYt{yellow}-\byB{blue} squared.",
                  cite="I.47")
        r7 = eq_row(gsq(("K", 5.1)), "=", gsq(("R", 2), ("Y", 2), ("B", 1)), "+", gsq(("B", 1)))
        self.step(self.flash(Ln["AG"], K), mn.FadeIn(r7), *self.put_row(r7),
                  cap=r"The long black line squared is that sum, and also the whole squared plus \byB{blue} squared.",
                  cite="I.47")
        r8 = stmt.copy()
        self.step(mn.FadeIn(r8), *self.put_row(r8),
                  cap=r"So whole squared plus \byB{blue} squared is double the two squares.")

        self.clear_all()
        dv = mn.ValueTracker(1.0)
        mov = mn.always_redraw(lambda: full_figure(ii10_construction(dv.get_value())))
        lh = mn.DecimalNumber(26, num_decimal_places=2, font_size=36, color=INK)
        rh = mn.DecimalNumber(26, num_decimal_places=2, font_size=36, color=INK)
        lh.add_updater(lambda m: m.set_value((4 + dv.get_value()) ** 2 + dv.get_value() ** 2))
        rh.add_updater(lambda m: m.set_value(2 * (4 + (2 + dv.get_value()) ** 2)))
        ro = mn.VGroup(eq_row(gsq(("R", 2), ("Y", 2), ("B", 1)), "+", gsq(("B", 1)), "=", lh),
                       eq_row("2", "·", gsq(("Y", 2)), "+", "2", "·", gsq(("Y", 2), ("B", 1)), "=", rh)
                       ).arrange(mn.DOWN, buff=0.45, aligned_edge=mn.LEFT)
        fit_right(ro, 1.4)
        self.add(mov)
        self.play(mn.FadeIn(ro), *self.say(r"Check: slide the end of \byB{blue}. Both sides change, and stay equal.",
                                           "check"), run_time=0.6)
        self.play(dv.animate.set_value(0.5), run_time=1.6)
        self.play(dv.animate.set_value(1.8), run_time=2.4)
        self.play(dv.animate.set_value(1.0), run_time=1.6)
        for m in (lh, rh, mov):
            m.clear_updaters()
        self.hold()
        self.play(mn.FadeOut(ro), run_time=0.5)

        rows = [("half 2, blue 1", f"{AC:g}, {BD:g}", True),
                ("whole sq. + blue sq.", f"{AD ** 2:g} + {BD ** 2:g} = {lhs:g}", True),
                ("doubled squares", f"2 x {AC ** 2:g} + 2 x {CD ** 2:g} = {2 * (AC ** 2 + CD ** 2):g}",
                 abs(lhs - 2 * (AC ** 2 + CD ** 2)) < 1e-9),
                ("long black line", f"{n('A', 'G') ** 2:.0f} both ways", abs(n('A', 'G') ** 2 - 26) < 1e-6)]
        assert all(ok for *_, ok in rows)
        panel = OB.check_panel(rows).scale(0.85)
        fit_right(panel, 1.2)
        self.step(mn.FadeIn(panel), cap=r"With small numbers: 25 + 1 = 26, and twice 4 plus twice 9 is 26.")
        self.play(mn.FadeOut(panel), run_time=0.5)
        self.ending(r"Bisect and extend: whole and added squares are double the half's and the rest's.", "II.10")
