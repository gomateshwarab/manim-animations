"""Euclid II.13, Acute Triangle Deficit, on Oliver_Byrne_theme.py.
Built from the storyboard "Euclid II.11-II.14 Byrne storyboards".
Both of Byrne's cases: the perpendicular inside (Joyce's case) and outside (Byrne's second figure).
Render: manim -qh II13.py Prop13AcuteDeficit -o "II.13 Acute Triangle Deficit"
"""
import manim as mn
import Oliver_Byrne_theme as OB
from book2_common import *

OB.series_config()
U = 0.38
ORIGIN = (-6.0, -2.25)      # the acute vertex B
GL = 0.065


def ii13_construction(xa=5.0, bc=14.0, h=12.0):
    """B at the origin, C at bc on the base, A at (xa, h); the angle at B is acute. AD from A
    perpendicular to BC or BC produced (I.12). (5, 14, 12) is the 13-14-15 triangle (Joyce's case:
    D inside); (9, 5, 12) puts D beyond C (Byrne's second case)."""
    f = Frame(ORIGIN, U)
    con = OB.Construction("II.13")
    for n_, (a, b) in dict(B=(0, 0), C=(bc, 0), A=(xa, h), D=(xa, 0)).items():
        con.point(n_, f(a, b))
    con.join("A", "B", R, cite="given"); con.join("A", "C", Bl, cite="given")
    con.join("A", "D", Y, cite="I.12")
    con.join("B", "C", None, cite="given")
    Ln = lambda p, q: con.length(p, q) / U
    sq = lambda p, q: Ln(p, q) ** 2
    con.check("angle at B acute", con.angle("A", "B", "C") < 90)
    if Ln("C", "D") > 1e-9:
        con.equal("AD perpendicular", con.angle("A", "D", "C"), 90.0)
    con.equal("II.7 on the base line", sq("B", "C") + sq("B", "D"), 2 * Ln("B", "C") * Ln("B", "D") + sq("C", "D"))
    con.equal("I.47 left", sq("A", "B"), sq("B", "D") + sq("A", "D"))
    con.equal("I.47 right", sq("A", "C"), sq("A", "D") + sq("D", "C"))
    con.equal("II.13", sq("A", "C"), sq("B", "C") + sq("A", "B") - 2 * Ln("B", "C") * Ln("B", "D"))
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


def mobs(con):
    xa, bc = (con["D"][0] - ORIGIN[0]) / U, (con["C"][0] - ORIGIN[0]) / U
    m = dict(AB=seg(con, "A", "B", R), AC=seg(con, "A", "C", Bl), AD=seg(con, "A", "D", Y))
    if xa < bc - 1e-3:                       # foot inside: the base is the dashed piece BD and the piece DC
        m["BD"] = blk(con, "B", "D", True); m["DC"] = blk(con, "D", "C")
        m["ra"] = OB.byrne_right_angle(con["A"], con["D"], con["C"], MUTED, radius=0.22)
    else:                                    # foot outside: the base BC and the dotted piece CD
        m["BC"] = blk(con, "B", "C")
        if xa > bc + 1e-3:
            m["CD"] = blk(con, "C", "D", True)
            m["ra"] = OB.byrne_right_angle(con["A"], con["D"], con["B"], MUTED, radius=0.22)
    return m


def full(con):
    return mn.VGroup(*mobs(con).values())


class Prop13AcuteDeficit(BookIIScene):
    NUM, NAME, ROMAN = 13, "Acute Triangle Deficit", "XIII"
    ENUN = ("In acute-angled triangles the square on the side opposite the acute angle is less than the sum of the "
            "squares on the sides containing the acute angle by twice the rectangle contained by one of the sides "
            "about the acute angle, namely that on which the perpendicular falls, and the straight line cut off "
            "within by the perpendicular towards the acute angle.")

    def construct(self):
        self.camera.background_color = BG
        self._cap = self._tag = None; self._rows = []
        con = ii13_construction()
        M = mobs(con)
        n = lambda c, p, q: c.length(p, q) / U
        BC, AB, AC, BD, DC, AD = (n(con, *s) for s in ("BC", "AB", "AC", "BD", "DC", "AD"))
        assert (round(BC), round(AB), round(AC), round(BD)) == (14, 13, 15, 5)
        kd, kc, kw = ("K", BD, True), ("K", DC), ("K", BC)
        stmt = mn.VGroup(eq_row(gsq(("B", AC), u=GL), "<", gsq(kd, kc, u=GL), "+", gsq(("R", AB), u=GL)),
                         eq_row("by", "2", "·", gline(kd, kc, u=GL), "·", gline(kd, u=GL))
                         ).arrange(mn.DOWN, buff=0.35, aligned_edge=mn.LEFT)
        base = mn.VGroup(M["BD"], M["DC"])

        self.title()
        self.step(mn.Create(base), mn.Create(M["AB"]), mn.Create(M["AC"]),
                  cap=r"A triangle with an acute angle between the black base and \byR{red}.", cite="given")
        fit_right(stmt, 1.5)
        self.step(mn.FadeIn(stmt),
                  cap=r"The \byB{blue} side faces it: its square falls short of the other two by twice a rectangle.",
                  cite="II.13")
        self.play(mn.FadeOut(stmt), run_time=0.5)

        # ---------------------------------------------------------------- wrong turns (13, 14, 15)
        self.play(mn.Create(M["AD"]), mn.FadeIn(M["ra"]), run_time=0.6)
        fig = full(con).copy()
        self.remove(*M.values()); self.add(fig)
        py = BC ** 2 + AB ** 2
        self.wrong_turn(1, fig, mn.VGroup(), [
            words("Use Pythagoras:", 28, slant=True),
            words(f"{BC ** 2:.0f} + {AB ** 2:.0f} = {py:.0f},  but {AC ** 2:.0f}", 30, R)],
            r"Wrong turn: use Pythagoras. 196 and 169 make 365, but blue squared is 225.")
        add = py + 2 * BC * BD
        self.wrong_turn(2, fig, mn.VGroup(), [
            words("Add the rectangle, as for an obtuse angle:", 28, slant=True),
            words(f"{py:.0f} + {2 * BC * BD:.0f} = {add:.0f}", 30, R)],
            r"Wrong turn: add the rectangle, as in the last proposition. 505 is further off.")
        thick = OB.byrne_segment(con["D"], con["C"], K, width=10, dashed=True, kind="black_dotted")
        other = py - 2 * BC * DC
        self.wrong_turn(3, fig, thick, [
            words("Use the piece on the far side:", 28, slant=True),
            words(f"{py:.0f} - {2 * BC * DC:.0f} = {other:.0f}", 30, R)],
            r"Wrong turn: use the piece beyond the foot, not the piece by the acute angle. 113.")
        assert (round(py), round(add), round(other)) == (365, 505, 113)
        self.score([("Pythagoras: 365", False), ("Add the rectangle: 505", False), ("Far piece: 113", False),
                    ("Euclid: take twice it away, 225", True)],
                   r"Three wrong turns. Euclid cuts the base at the foot, then uses the right angles.")
        self.play(mn.FadeOut(fig), run_time=0.6)

        # ---------------------------------------------------------------- first case
        self.add(base, M["AB"], M["AC"])
        self.step(mn.Create(M["AD"]), mn.FadeIn(M["ra"]),
                  cap=r"First case: from the top drop a \byYt{yellow} perpendicular. It falls inside the base.",
                  cite="I.12")
        r1 = eq_row(gsq(kd, kc, u=GL), "+", gsq(kd, u=GL), "=", "2", "·", gline(kd, kc, u=GL), "·",
                    gline(kd, u=GL), "+", gsq(kc, u=GL))
        self.step(self.flash(base, K), mn.FadeIn(r1), *self.put_row(r1),
                  cap=r"The base is cut at the foot: base and dashed squares are twice the rectangle and the rest.",
                  cite="II.7")
        r2 = eq_row("add", gsq(("Y", AD), u=GL), "to both sides")
        self.step(self.flash(M["AD"], Y), mn.FadeIn(r2), *self.put_row(r2),
                  cap=r"Add the square on the \byYt{yellow} perpendicular to both sides.")
        r3 = eq_row(gsq(kd, kc, u=GL), "+", gsq(("R", AB), u=GL), "=", "2", "·", gline(kd, kc, u=GL), "·",
                    gline(kd, u=GL), "+", gsq(("B", AC), u=GL))
        self.step(self.flash(mn.VGroup(M["AB"], M["AC"]), R), mn.FadeIn(r3), *self.put_row(r3),
                  cap=r"Right angles at the foot: dashed and \byYt{yellow} make \byR{red}; \byYt{yellow} and the rest make \byB{blue}.",
                  cite="I.47")
        r4 = stmt.copy()
        self.step(mn.FadeIn(r4), *self.put_row(r4),
                  cap=r"So \byB{blue} squared falls short of the other two by twice the base times the dashed piece.")

        # ---------------------------------------------------------------- second case (Byrne)
        self.clear_all()
        c2 = ii13_construction(9.0, 5.0, 12.0)
        M2 = mobs(c2)
        BC2, BD2, CD2, AB2, AC2 = (n(c2, *s) for s in ("BC", "BD", "CD", "AB", "AC"))
        kb, kx = ("K", BC2), ("K", CD2, True)
        self.step(mn.Create(M2["BC"]), mn.Create(M2["AB"]), mn.Create(M2["AC"]),
                  cap=r"Second case: the angle at the far end is obtuse.", cite="given")
        self.step(mn.Create(M2["CD"]), mn.Create(M2["AD"]), mn.FadeIn(M2["ra"]),
                  cap=r"Now the \byYt{yellow} perpendicular falls outside, on the base produced.", cite="I.12")
        s1 = eq_row(gsq(kb, kx, u=GL), "+", gsq(kb, u=GL), "=", "2", "·", gline(kb, kx, u=GL), "·",
                    gline(kb, u=GL), "+", gsq(kx, u=GL))
        self.step(self.flash(mn.VGroup(M2["BC"], M2["CD"]), K), mn.FadeIn(s1), *self.put_row(s1),
                  cap=r"The produced line is cut at the end of the base: the same rule as before.", cite="II.7")
        s2 = eq_row(gsq(("B", AC2), u=GL), "<", gsq(kb, u=GL), "+", gsq(("R", AB2), u=GL), "by", "2", "·",
                    gline(kb, u=GL), "·", gline(kb, kx, u=GL))
        self.step(self.flash(M2["AD"], Y), mn.FadeIn(s2), *self.put_row(s2),
                  cap=r"Add \byYt{yellow} squared and use the right angles: \byB{blue} squared again falls short.",
                  cite="I.47")
        assert abs(AB2 ** 2 + BC2 ** 2 - (2 * BC2 * BD2 + AC2 ** 2)) < 1e-9

        # ---------------------------------------------------------------- moving check
        self.clear_all()
        xv = mn.ValueTracker(5.0)
        mov = mn.always_redraw(lambda: full(ii13_construction(xv.get_value())))
        lh = mn.DecimalNumber(225, num_decimal_places=1, font_size=36, color=INK)
        rh = mn.DecimalNumber(225, num_decimal_places=1, font_size=36, color=INK)
        lh.add_updater(lambda m: m.set_value((ii13_construction(xv.get_value()).length("A", "C") / U) ** 2))
        rh.add_updater(lambda m: m.set_value(196 + xv.get_value() ** 2 + 144 - 28 * xv.get_value()))
        ro = mn.VGroup(eq_row(gsq(("B", AC), u=GL), "=", lh),
                       eq_row(gsq(kw, u=GL), "+", gsq(("R", AB), u=GL), "-", "2", "·", gline(kw, u=GL), "·",
                              gline(kd, u=GL), "=", rh)).arrange(mn.DOWN, buff=0.45, aligned_edge=mn.LEFT)
        fit_right(ro, 1.4)
        self.add(mov)
        self.play(mn.FadeIn(ro), *self.say(r"Check: slide the top across. The foot passes the end of the base; still equal.",
                                           "check"), run_time=0.6)
        self.play(xv.animate.set_value(2.0), run_time=1.4)
        self.play(xv.animate.set_value(15.5), run_time=3.0)
        self.play(xv.animate.set_value(5.0), run_time=1.6)
        for m in (lh, rh, mov):
            m.clear_updaters()
        self.hold()
        self.play(mn.FadeOut(ro), run_time=0.5)

        rows = [("base, red, blue", f"{BC:.0f}, {AB:.0f}, {AC:.0f}", True),
                ("perpendicular, dashed piece", f"{AD:.0f}, {BD:.0f}", True),
                ("base and red squared", f"196 + 169 = {py:.0f}", True),
                ("take twice 14 x 5", f"{py:.0f} - 140 = {py - 2 * BC * BD:.0f}", abs(py - 2 * BC * BD - AC ** 2) < 1e-9),
                ("second case", f"225 + 25 = 90 + 160", abs(AB2 ** 2 + BC2 ** 2 - 250) < 1e-9)]
        assert all(ok for *_, ok in rows)
        panel = OB.check_panel(rows).scale(0.85)
        fit_right(panel, 1.2)
        self.step(mn.FadeIn(panel), cap=r"With small numbers: sides 13, 14, 15. Then 196 + 169 - 140 = 225.")
        self.play(mn.FadeOut(panel), run_time=0.5)
        self.ending(r"Opposite an acute angle the square falls short by twice the rectangle.", "II.13")
