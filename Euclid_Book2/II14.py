"""Euclid II.14, Squaring a Rectilinear Figure, on Oliver_Byrne_theme.py.
Built from the storyboard "Euclid II.11-II.14 Byrne storyboards".
Render: manim -qh II14.py Prop14SquaringFigure -o "II.14 Squaring a Rectilinear Figure"
"""
import math
import manim as mn
import Oliver_Byrne_theme as OB
from book2_common import *

OB.series_config()
U = 0.29
ORIGIN = (-6.1, 0.75)       # the corner B of the rectangle
GL = 0.13
PENT = [(0, -11), (7, -11), (8, -8), (3, -5), (0, -7)]      # the given figure: area 36


def ii14_construction(be=9.0):
    """Given figure A (area 36). Rectangle BCDE with BE = be, ED = 36/be, equal to A (I.45).
    BE produced to F with EF = ED (I.3); BF bisected at G (I.10); semicircle on BF (Post. 3);
    DE produced to meet it at H (Post. 2); join GH. Joyce II.14."""
    f = Frame(ORIGIN, U)
    ed = 36.0 / be
    g = (be + ed) / 2
    eh = math.sqrt(g ** 2 - (be - g) ** 2)
    con = OB.Construction("II.14")
    pts = dict(B=(0, 0), E=(be, 0), D=(be, -ed), C=(0, -ed), F=(be + ed, 0), G=(g, 0), H=(be, eh))
    for i, p in enumerate(PENT):
        pts[f"P{i}"] = p
    for n_, (a, b) in pts.items():
        con.point(n_, f(a, b))
    con.join("E", "D", Y, cite="I.45"); con.join("E", "H", Bl, cite="Post. 2"); con.join("G", "H", R, cite="Post. 1")
    for p, q in ("BE", "EF", "BG", "GF", "BC", "CD"):
        con.join(p, q, None)
    Ln = lambda p, q: con.length(p, q) / U
    area = shoelace([con[f"P{i}"] for i in range(5)]) / U ** 2
    con.equal("figure A has area 36", area, 36.0)
    con.equal("rectangle BD = A", Ln("B", "E") * Ln("E", "D"), area)
    con.equal("EF = ED", Ln("E", "F"), Ln("E", "D"))
    con.equal("BG = GF", Ln("B", "G"), Ln("G", "F"))
    con.equal("GH = GF (H on the semicircle)", Ln("G", "H"), Ln("G", "F"))
    con.equal("angle at E right", con.angle("G", "E", "H"), 90.0) if be != ed else None
    con.equal("II.5: BE.EF + EG^2 = GF^2", Ln("B", "E") * Ln("E", "F") + Ln("E", "G") ** 2, Ln("G", "F") ** 2)
    con.equal("I.47: GH^2 = HE^2 + EG^2", Ln("G", "H") ** 2, Ln("H", "E") ** 2 + Ln("E", "G") ** 2)
    con.equal("II.14: EH^2 = A", Ln("E", "H") ** 2, area)
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


def semi(con, c, r_units, col=R, width=4, a0=0.0, a1=math.pi):
    return mn.Arc(radius=r_units * U, start_angle=a0, angle=a1 - a0, arc_center=mn.np.array([*con[c], 0]),
                  color=col, stroke_width=width)


def parts(con):
    Ln = lambda p, q: con.length(p, q) / U
    return dict(fig=OB.byrne_polygon([con[f"P{i}"] for i in range(5)], Y),
                rect=piece(con, "BEDC", R),
                BE=blk(con, "B", "E"), ED=seg(con, "E", "D", Y), EF=blk(con, "E", "F", True),
                BG=OB.byrne_segment(con["B"], con["G"], K, width=2.4, dashed=True, kind="outline"),
                arc=semi(con, "G", Ln("G", "F")), EH=seg(con, "E", "H", Bl), GH=seg(con, "G", "H", R))


def moving(con):
    p = parts(con)
    return mn.VGroup(p["rect"], p["BE"], p["ED"], p["EF"], p["arc"], p["EH"], p["GH"])


class Prop14SquaringFigure(BookIIScene):
    NUM, NAME, ROMAN = 14, "Squaring a Rectilinear Figure", "XIV"
    ENUN = "To construct a square equal to a given rectilinear figure."

    def construct(self):
        self.camera.background_color = BG
        self._cap = self._tag = None; self._rows = []
        con = ii14_construction()
        Pm = parts(con)
        n = lambda p, q: con.length(p, q) / U
        BE, ED, GF, GE, EH = n("B", "E"), n("E", "D"), n("G", "F"), n("G", "E"), n("E", "H")
        assert (BE, ED, EH) == (9, 4, 6) or abs(EH - 6) < 1e-9
        f = Frame(ORIGIN, U)
        stmt = eq_row(gsq(("B", EH), u=GL * 2), "=", gof(Pm["fig"]))

        self.title()
        self.step(mn.FadeIn(Pm["fig"]), cap=r"A figure with straight sides is given, in \byYt{yellow}.", cite="given")
        fit_right(stmt, 1.6)
        self.step(mn.FadeIn(stmt), cap=r"Make a square equal to it.", cite="II.14")
        self.play(mn.FadeOut(stmt), run_time=0.5)

        # ---------------------------------------------------------------- wrong turns (9 by 4)
        self.play(mn.FadeIn(Pm["rect"]), mn.Create(Pm["BE"]), mn.Create(Pm["ED"]), run_time=0.6)
        fig = mn.VGroup(Pm["fig"], Pm["rect"], Pm["BE"], Pm["ED"]).copy()
        self.remove(Pm["fig"], Pm["rect"], Pm["BE"], Pm["ED"]); self.add(fig)
        av = (BE + ED) / 2
        o1 = mn.VGroup(Pm["rect"].copy(), OB.byrne_polygon([f(0, -ED), f(av, -ED), f(av, av - ED), f(0, av - ED)],
                                                          Bl, 0.0, edge=Bl).set_stroke(width=4))
        self.wrong_turn(1, fig, o1, [
            words("Use the average of the two sides:", 28, slant=True),
            words(f"{av:g} x {av:g} = {av ** 2:g},  but the figure is 36", 30, R)],
            r"Wrong turn: take the average of the sides. 6.5 squared is 42.25, not 36.")
        o2 = mn.VGroup(Pm["rect"].copy(), OB.byrne_segment(con["E"], f(2 * BE, 0), K, width=3.2, dashed=True,
                                                         kind="black_dotted"),
                       semi(con, "E", BE, R, 3, 0, math.pi / 2), OB.byrne_segment(con["E"], f(BE, BE), Bl,
                                                                                  width=OB.STROKE["side"]))
        self.wrong_turn(2, fig, o2, [
            words("Produce the line by the long side:", 28, slant=True),
            words(f"the upright is {BE:g}:  {BE:g} x {BE:g} = {BE ** 2:g}", 30, R)],
            r"Wrong turn: produce the line by the long side. The square is 81.")
        o3 = mn.VGroup(Pm["rect"].copy(),
                       mn.Arc(radius=BE / 2 * U, start_angle=0, angle=math.pi,
                              arc_center=mn.np.array([*f(BE / 2, 0), 0]), color=R, stroke_width=4))
        self.wrong_turn(3, fig, o3, [
            words("Draw the semicircle on the long side alone:", 28, slant=True),
            words("it meets the upright at its foot: 0", 30, R)],
            r"Wrong turn: a semicircle on the long side alone meets the upright at its foot.")
        self.score([("Average side: 42.25", False), ("Produce by the long side: 81", False),
                    ("Circle on one side: 0", False), ("Euclid: produce by the short side, 36", True)],
                   r"Three wrong turns. Euclid produces the long side by the short one.")
        self.play(mn.FadeOut(fig), run_time=0.6)

        # ---------------------------------------------------------------- construction
        self.add(Pm["fig"])
        self.step(mn.FadeIn(Pm["rect"]), mn.Create(Pm["BE"]), mn.Create(Pm["ED"]),
                  cap=r"Make a \byR{red} rectangle equal to the \byYt{yellow} figure.", cite="I.45")
        swing = semi(con, "E", ED, MUTED, 3, -math.pi / 2, 0)
        self.step(mn.Create(swing), mn.Create(Pm["EF"]),
                  cap=r"Produce its long side by a dotted line equal to the short \byYt{yellow} side.", cite="I.3")
        self.step(mn.Create(Pm["BG"]), mn.FadeOut(swing), cap=r"Halve the whole line.", cite="I.10")
        self.step(mn.Create(Pm["arc"]), cap=r"On it describe a \byR{red} semicircle about the midpoint.", cite="Post. 3")
        self.step(mn.Create(Pm["EH"]), cap=r"Produce the \byYt{yellow} side up to the semicircle: the \byB{blue} line.",
                  cite="Post. 2")
        self.step(mn.Create(Pm["GH"]), cap=r"Join the midpoint to that point: a \byR{red} radius.", cite="Post. 1")

        # ---------------------------------------------------------------- proof
        kb, kf, kg = ("K", BE), ("K", ED, True), ("K", GE, True)
        r1 = eq_row(gline(kb, u=GL), "·", gline(kf, u=GL), "+", gsq(kg, u=GL), "=", gsq(("R", GF), u=GL))
        self.step(self.flash(mn.VGroup(Pm["BE"], Pm["EF"]), K), mn.FadeIn(r1), *self.put_row(r1),
                  cap=r"The line is cut equally and unequally: rectangle plus the middle square is the half squared.",
                  cite="II.5")
        r2 = eq_row(gsq(("R", GF), u=GL), "=", gsq(("B", EH), u=GL), "+", gsq(kg, u=GL))
        self.step(self.flash(Pm["GH"], R), mn.FadeIn(r2), *self.put_row(r2),
                  cap=r"The half equals the \byR{red} radius, and the angle at the foot is right.", cite="I.47")
        r3 = eq_row(gline(kb, u=GL), "·", gline(kf, u=GL), "=", gsq(("B", EH), u=GL))
        self.step(mn.FadeIn(r3), *self.put_row(r3),
                  cap=r"Take the middle square from both: the rectangle equals \byB{blue} squared.", cite="C.N. 3")
        sqm = OB.byrne_polygon([f(BE + 1, 0), f(BE + 1 + EH, 0), f(BE + 1 + EH, -EH), f(BE + 1, -EH)], Bl, 0.95)
        r4 = eq_row(gsq(("B", EH), u=GL), "=", gof(Pm["rect"]), "=", gof(Pm["fig"]))
        self.step(mn.FadeIn(sqm), mn.FadeIn(r4), *self.put_row(r4),
                  cap=r"The dotted line equals \byYt{yellow}, so the square on \byB{blue} equals the figure.")

        # ---------------------------------------------------------------- moving check
        self.clear_all()
        bv = mn.ValueTracker(9.0)
        mov = mn.always_redraw(lambda: moving(ii14_construction(bv.get_value())))
        lh = mn.DecimalNumber(6, num_decimal_places=3, font_size=36, color=INK)
        lh.add_updater(lambda m: m.set_value(ii14_construction(bv.get_value()).length("E", "H") / U))
        ro = mn.VGroup(eq_row(gline(kb, u=GL), "·", gline(("Y", ED), u=GL), "=", "36"),
                       eq_row(gline(("B", EH), u=GL), "=", lh)).arrange(mn.DOWN, buff=0.45, aligned_edge=mn.LEFT)
        fit_right(ro, 1.4)
        self.add(mov)
        self.play(mn.FadeIn(ro), *self.say(r"Check: reshape the rectangle, keeping its area. The \byB{blue} line stays 6.",
                                           "check"), run_time=0.6)
        self.play(bv.animate.set_value(12.0), run_time=2.0)
        self.play(bv.animate.set_value(6.4), run_time=2.4)
        self.play(bv.animate.set_value(9.0), run_time=1.4)
        lh.clear_updaters(); mov.clear_updaters()
        self.hold()
        self.play(mn.FadeOut(ro), run_time=0.5)

        area = shoelace([con[f"P{i}"] for i in range(5)]) / U ** 2
        rows = [("yellow figure", f"area {area:.0f}", abs(area - 36) < 1e-9),
                ("red rectangle", f"{BE:g} x {ED:g} = {BE * ED:g}", abs(BE * ED - 36) < 1e-9),
                ("half line, middle piece", f"{GF:g}, {GE:g}", True),
                ("rectangle + middle sq.", f"36 + {GE ** 2:g} = {GF ** 2:g}", abs(36 + GE ** 2 - GF ** 2) < 1e-9),
                ("blue line", f"{GF ** 2:g} - {GE ** 2:g} = 36, so {EH:g}", abs(EH - 6) < 1e-9)]
        assert all(ok for *_, ok in rows)
        panel = OB.check_panel(rows).scale(0.85)
        fit_right(panel, 1.2)
        self.step(mn.FadeIn(panel), cap=r"With small numbers: a 9 by 4 rectangle gives a \byB{blue} side of 6, and 6 x 6 = 36.")
        self.play(mn.FadeOut(panel), run_time=0.5)
        self.ending(r"Any figure with straight sides can be turned into a square of the same size.", "II.14")
