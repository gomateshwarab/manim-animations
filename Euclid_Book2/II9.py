"""Euclid II.9, Unequal Parts Doubled, on Oliver_Byrne_theme.py.
Render: manim -qh II9.py Prop9UnequalPartsDoubled -o "II.9 Unequal Parts Doubled"
"""
import manim as mn
import Oliver_Byrne_theme as OB
from book2_common import *

OB.series_config()
U = 0.8
ORIGIN = (-6.5, -1.5)
HALF = 4.0


def ii9_construction(cd=1.0, height=None):
    """AB = 8 cut equally at C and unequally at D (CD = cd). CE at right angles, CE = AC (I.11, I.3);
    DF parallel to CE meets EB at F; FG parallel to AB meets CE at G (Joyce II.9).
    height != None builds wrong turn 3 (CE of another length)."""
    f = Frame(ORIGIN, U)
    h = HALF if height is None else height
    dx = HALF + cd
    Fy = h * (2 * HALF - dx) / HALF                  # F on EB
    con = OB.Construction("II.9")
    pts = dict(A=(0, 0), C=(HALF, 0), D=(dx, 0), B=(2 * HALF, 0), E=(HALF, h), F=(dx, Fy), G=(HALF, Fy))
    for n_, (a, b) in pts.items():
        con.point(n_, f(a, b))
    con.join("A", "C", Bl, cite="given"); con.join("C", "D", Y, cite="given"); con.join("D", "B", R, cite="given")
    con.join("C", "E", Bl if height is None else None, cite="I.11, I.3", dashed=True)
    for p, q in ("AE", "EF", "FB", "GF", "AF"):
        con.join(p, q, None)
    con.join("D", "F", R if height is None else None, cite="I.31", dashed=True)
    L_ = lambda p, q: con.length(p, q) / U
    sq = lambda p, q: L_(p, q) ** 2
    if height is None:
        con.equal("CE = AC", L_("C", "E"), L_("A", "C"))
        con.equal("angle AEB right", con.angle("A", "E", "B"), 90.0)
        con.equal("angle EAC half right", con.angle("E", "A", "C"), 45.0)
        con.equal("EG = GF", L_("E", "G"), L_("G", "F"))
        con.equal("GF = CD", L_("G", "F"), L_("C", "D"))
        con.equal("DF = DB", L_("D", "F"), L_("D", "B"))
        con.equal("AE^2 = 2 AC^2", sq("A", "E"), 2 * sq("A", "C"))
        con.equal("EF^2 = 2 CD^2", sq("E", "F"), 2 * sq("C", "D"))
        con.equal("AF^2 = AE^2 + EF^2", sq("A", "F"), sq("A", "E") + sq("E", "F"))
        con.equal("AF^2 = AD^2 + DF^2", sq("A", "F"), sq("A", "D") + sq("D", "F"))
        con.equal("II.9", sq("A", "D") + sq("D", "B"), 2 * (sq("A", "C") + sq("C", "D")))
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


def line_mobs(con, wrong=False):
    d = dict(AC=seg(con, "A", "C", Bl), CD=seg(con, "C", "D", Y), DB=seg(con, "D", "B", R),
             CE=OB.byrne_segment(con["C"], con["E"], K if wrong else Bl, width=5, dashed=True, kind="blue_dotted"),
             AE=blk(con, "A", "E", True), EF=blk(con, "E", "F"), FB=blk(con, "F", "B"),
             DF=OB.byrne_segment(con["D"], con["F"], R, width=5, dashed=True, kind="red_dotted"),
             GF=blk(con, "G", "F"), AF=blk(con, "A", "F"))
    return d


def angles(con):
    a = lambda p, v, q, c, r=0.42: OB.byrne_angle(con[p], con[v], con[q], c, radius=r)
    return dict(A=a("B", "A", "E", Y, 0.6), El=a("A", "E", "C", Y), Er=a("C", "E", "B", R), B=a("E", "B", "A", Bl, 0.6),
                F1=a("G", "F", "E", R, 0.3), F2=a("B", "F", "D", K, 0.3))


def full_figure(con):
    l = line_mobs(con)
    return mn.VGroup(*angles(con).values(), *l.values())


class Prop9UnequalPartsDoubled(BookIIScene):
    NUM, NAME, ROMAN = 9, "Unequal Parts Doubled", "IX"
    ENUN = ("If a straight line is cut into equal and unequal segments, then the sum of the squares on the unequal "
            "segments of the whole is double the sum of the square on the half and the square on the straight line "
            "between the points of section.")

    def construct(self):
        self.camera.background_color = BG
        self._cap = self._tag = None; self._rows = []
        con = ii9_construction()
        Ln, An = line_mobs(con), angles(con)
        n = lambda p, q: round(con.length(p, q) / U, 9)
        AD, DB, AC, CD = n("A", "D"), n("D", "B"), n("A", "C"), n("C", "D")
        LEFT_ = lambda: gline(("B", 4), ("Y", 1))
        stmt = eq_row(gsq(("B", 4), ("Y", 1)), "+", gsq(("R", 3)), "=", "2", "·", gsq(("B", 4)), "+", "2", "·", gsq(("Y", 1)))

        self.title()
        self.step(mn.Create(Ln["AC"]), mn.Create(Ln["CD"]), mn.Create(Ln["DB"]),
                  cap=r"A line is cut in half at the end of \byB{blue}, and unequally at the end of \byYt{yellow}.",
                  cite="given")
        fit_right(stmt, 1.4)
        self.step(mn.FadeIn(stmt), cap=r"Do the squares on the unequal parts make twice \byB{blue} squared plus twice \byYt{yellow} squared?")
        self.play(mn.FadeOut(stmt), run_time=0.5)

        fig = full_figure(con)
        self.play(mn.FadeIn(fig), mn.FadeOut(mn.VGroup(Ln["AC"], Ln["CD"], Ln["DB"])), run_time=0.6)
        lhs = AD ** 2 + DB ** 2
        self.wrong_turn(1, fig, mn.VGroup(), [
            words("Forget the doubling:", 28, slant=True),
            eq_row(gsq(("B", 4), ("Y", 1)), "+", gsq(("R", 3)), "=", gsq(("B", 4)), "+", gsq(("Y", 1))),
            words(f"{AD ** 2:g} + {DB ** 2:g} = {lhs:g},  but {AC ** 2:g} + {CD ** 2:g} = {AC ** 2 + CD ** 2:g}", 30, R)],
            r"Wrong turn: leave out the doubling. 34 against 17: exactly half.")
        self.wrong_turn(2, fig, mn.VGroup(), [
            words("Double the half only:", 28, slant=True),
            eq_row(gsq(("B", 4), ("Y", 1)), "+", gsq(("R", 3)), "=", "2", "·", gsq(("B", 4))),
            words(f"{lhs:g},  but 2 x {AC ** 2:g} = {2 * AC ** 2:g}", 30, R)],
            r"Wrong turn: double only the half's square. 32 is not 34: the piece between the cuts counts.")
        w = ii9_construction(height=3.0)
        wl = line_mobs(w, wrong=True)
        wg = mn.VGroup(*[wl[k] for k in ("AC", "CD", "DB", "CE", "AE", "EF", "FB", "DF", "AF")])
        sq_w = lambda p, q: (w.length(p, q) / U) ** 2
        v_a, v_b = sq_w("A", "E") + sq_w("E", "F"), sq_w("A", "F")
        self.wrong_turn(3, fig, wg, [
            words("Upright of any height (3, not 4):", 28, slant=True),
            words(f"angle at the top: {w.angle('A', 'E', 'B'):.1f} degrees", 28),
            words(f"{v_a:.2f}  is not  {v_b:.2f}", 30, R)],
            r"Wrong turn: make the upright any height. The angle at its top is not right, so I.47 fails.", "I.47")
        assert lhs == 34 and abs(v_a - 26.5625) < 1e-9 and abs(v_b - 30.0625) < 1e-9
        self.score([("No doubling: 17, not 34", False), ("Half only: 32, not 34", False),
                    ("Upright any height: no right angle", False), ("Euclid: right triangles, 34 = 34", True)],
                   r"Three wrong turns. Euclid's way: build right-angled triangles and use I.47.")
        self.play(mn.FadeOut(fig), run_time=0.6)

        self.add(Ln["AC"], Ln["CD"], Ln["DB"])
        ra = OB.byrne_right_angle(con["A"], con["C"], con["E"], OB.BYRNE_MUTED, radius=0.25)
        self.step(mn.Create(Ln["CE"]), mn.FadeIn(ra),
                  cap=r"At the midpoint raise a line at right angles, equal to \byB{blue}.", cite="I.11, I.3")
        self.step(mn.Create(Ln["AE"]), mn.Create(Ln["EF"]), mn.Create(Ln["FB"]), mn.FadeOut(ra),
                  cap=r"Join its top to both ends of the line.", cite="Post. 1")
        self.step(mn.Create(Ln["DF"]), cap=r"From the end of \byYt{yellow}, draw the \byR{red} parallel up to the sloping line.",
                  cite="I.31")
        self.step(mn.Create(Ln["GF"]), mn.Create(Ln["AF"]),
                  cap=r"Across to the upright draw a parallel to the base, and join the far end.", cite="I.31")

        r1 = eq_row(OB.glyph_angle(Y, 45), "=", OB.glyph_angle(Y, 45), "=", "half a right angle")
        self.step(mn.FadeIn(An["A"]), mn.FadeIn(An["El"]), mn.FadeIn(r1), *self.put_row(r1),
                  cap=r"The left triangle has two equal sides, so the \byYt{yellow} angles are equal: half right each.",
                  cite="I.5, I.32")
        r2 = eq_row(OB.glyph_angle(Y, 45), "+", OB.glyph_angle(R, 45), "=", "a right angle")
        self.step(mn.FadeIn(An["Er"]), mn.FadeIn(An["B"]), mn.FadeIn(r2), *self.put_row(r2),
                  cap=r"The same on the right. So the \byYt{yellow} and \byR{red} angles at the top make a right angle.",
                  cite="I.5, I.32")
        r3 = eq_row(gline(("K", 1)), "=", gline(("Y", 1)), ",", gline(("R", 3, True)), "=", gline(("R", 3)))
        self.step(mn.FadeIn(An["F1"]), mn.FadeIn(An["F2"]), mn.FadeIn(r3), *self.put_row(r3),
                  cap=r"Half right angles again at the new point: the short black line equals \byYt{yellow}, and \byR{red} equals \byR{red}.",
                  cite="I.29, I.6, I.34")
        r4 = eq_row(gsq(("K", 5.7, True)), "=", "2", "·", gsq(("B", 4)))
        self.step(self.flash(Ln["AE"], K), mn.FadeIn(r4), *self.put_row(r4),
                  cap=r"In the left triangle, the dotted line squared is twice \byB{blue} squared.", cite="I.47")
        r5 = eq_row(gsq(("K", 1.4)), "=", "2", "·", gsq(("Y", 1)))
        self.step(self.flash(Ln["EF"], K), mn.FadeIn(r5), *self.put_row(r5),
                  cap=r"In the small triangle, the top black line squared is twice \byYt{yellow} squared.", cite="I.47")
        r6 = eq_row(gsq(("K", 5.8)), "=", "2", "·", gsq(("B", 4)), "+", "2", "·", gsq(("Y", 1)))
        self.step(self.flash(Ln["AF"], K), mn.FadeIn(r6), *self.put_row(r6),
                  cap=r"The angle at the top is right, so the long black line squared is the sum: twice each.", cite="I.47")
        r7 = eq_row(gsq(("K", 5.8)), "=", gsq(("B", 4), ("Y", 1)), "+", gsq(("R", 3)))
        self.step(self.flash(Ln["DF"], R), mn.FadeIn(r7), *self.put_row(r7),
                  cap=r"It is also the hypotenuse over the \byR{red} upright, which equals \byR{red}.", cite="I.47")
        r8 = stmt.copy()
        self.step(mn.FadeIn(r8), *self.put_row(r8),
                  cap=r"So the unequal parts squared make twice \byB{blue} squared and twice \byYt{yellow} squared.")

        self.clear_all()
        dv = mn.ValueTracker(1.0)
        mov = mn.always_redraw(lambda: full_figure(ii9_construction(dv.get_value())))
        lh = mn.DecimalNumber(34, num_decimal_places=2, font_size=36, color=INK)
        rh = mn.DecimalNumber(34, num_decimal_places=2, font_size=36, color=INK)
        lh.add_updater(lambda m: m.set_value((4 + dv.get_value()) ** 2 + (4 - dv.get_value()) ** 2))
        rh.add_updater(lambda m: m.set_value(2 * (16 + dv.get_value() ** 2)))
        ro = mn.VGroup(eq_row(gsq(("B", 4), ("Y", 1)), "+", gsq(("R", 3)), "=", lh),
                       eq_row("2", "·", gsq(("B", 4)), "+", "2", "·", gsq(("Y", 1)), "=", rh)
                       ).arrange(mn.DOWN, buff=0.45, aligned_edge=mn.LEFT)
        fit_right(ro, 1.2)
        self.add(mov)
        self.play(mn.FadeIn(ro), *self.say(r"Check: move the unequal cut. Both sides change, and stay equal.", "check"),
                  run_time=0.6)
        self.play(dv.animate.set_value(0.3), run_time=1.6)
        self.play(dv.animate.set_value(3.0), run_time=2.6)
        self.play(dv.animate.set_value(1.0), run_time=1.8)
        for m in (lh, rh, mov):
            m.clear_updaters()
        self.hold()
        self.play(mn.FadeOut(ro), run_time=0.5)

        rows = [("blue 4, yellow 1, red 3", f"{AC:g}, {CD:g}, {DB:g}", True),
                ("unequal parts squared", f"{AD ** 2:g} + {DB ** 2:g} = {lhs:g}", True),
                ("doubled squares", f"2 x {AC ** 2:g} + 2 x {CD ** 2:g} = {2 * (AC ** 2 + CD ** 2):g}",
                 abs(lhs - 2 * (AC ** 2 + CD ** 2)) < 1e-9),
                ("long black line", f"{n('A', 'F') ** 2:.0f} both ways", abs(n('A', 'F') ** 2 - 34) < 1e-6)]
        assert all(ok for *_, ok in rows)
        panel = OB.check_panel(rows).scale(0.85)
        fit_right(panel, 0.9)
        self.step(mn.FadeIn(panel), cap=r"With small numbers: 25 + 9 = 34, and twice 16 plus twice 1 is 34.")
        self.play(mn.FadeOut(panel), run_time=0.5)
        self.ending(r"Unequal parts squared: double the half's square and the middle piece's square.", "II.9")
