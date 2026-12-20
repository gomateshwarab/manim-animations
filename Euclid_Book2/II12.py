"""Euclid II.12, Obtuse Triangle Excess, on Oliver_Byrne_theme.py.
Built from the storyboard "Euclid II.11-II.14 Byrne storyboards".
Render: manim -qh II12.py Prop12ObtuseExcess -o "II.12 Obtuse Triangle Excess"
"""
import math
import manim as mn
import Oliver_Byrne_theme as OB
from book2_common import *

OB.series_config()
U = 0.8
ORIGIN = (-4.0, -0.9)       # the obtuse vertex A
GL = 0.16


def ii12_construction(deg=120.0):
    """CA = 5, AB = 3, the angle at A = deg (obtuse). BD from B perpendicular to CA produced (I.12),
    meeting it at D beyond A. With deg = 120 the sides are 5, 3, 7. Joyce II.12."""
    f = Frame(ORIGIN, U)
    th = math.radians(deg)
    con = OB.Construction("II.12")
    pts = dict(A=(0, 0), C=(5, 0), B=(3 * math.cos(th), 3 * math.sin(th)), D=(3 * math.cos(th), 0))
    for n_, (a, b) in pts.items():
        con.point(n_, f(a, b))
    con.join("A", "B", R, cite="given"); con.join("B", "C", Bl, cite="given")
    con.join("B", "D", Y, cite="I.12")
    con.join("C", "A", None, cite="given"); con.join("A", "D", None, cite="Post. 2")
    Ln = lambda p, q: con.length(p, q) / U
    sq = lambda p, q: Ln(p, q) ** 2
    con.check("angle at A obtuse", con.angle("B", "A", "C") > 90)
    con.equal("BD perpendicular to CD", con.angle("B", "D", "C"), 90.0)
    con.check("D falls outside, beyond A", con["D"][0] < con["A"][0])
    con.equal("II.4: CD^2 = CA^2 + AD^2 + 2 CA.AD", sq("C", "D"), sq("C", "A") + sq("A", "D") + 2 * Ln("C", "A") * Ln("A", "D"))
    con.equal("I.47: CB^2 = CD^2 + DB^2", sq("C", "B"), sq("C", "D") + sq("D", "B"))
    con.equal("I.47: AB^2 = AD^2 + DB^2", sq("A", "B"), sq("A", "D") + sq("D", "B"))
    con.equal("II.12", sq("C", "B"), sq("C", "A") + sq("A", "B") + 2 * Ln("C", "A") * Ln("A", "D"))
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


def mobs(con):
    m = dict(CA=blk(con, "C", "A"), AB=seg(con, "A", "B", R), BC=seg(con, "B", "C", Bl))
    if con.length("A", "D") > 1e-3:
        m["AD"] = blk(con, "A", "D", True)
        m["BD"] = seg(con, "B", "D", Y)
        m["ra"] = OB.byrne_right_angle(con["B"], con["D"], con["C"], MUTED, radius=0.22)
    return m


def full(con):
    return mn.VGroup(*mobs(con).values())


class Prop12ObtuseExcess(BookIIScene):
    NUM, NAME, ROMAN = 12, "Obtuse Triangle Excess", "XII"
    ENUN = ("In obtuse-angled triangles the square on the side opposite the obtuse angle is greater than the sum "
            "of the squares on the sides containing the obtuse angle by twice the rectangle contained by one of the "
            "sides about the obtuse angle, namely that on which the perpendicular falls, and the straight line cut "
            "off outside by the perpendicular towards the obtuse angle.")

    def construct(self):
        self.camera.background_color = BG
        self._cap = self._tag = None; self._rows = []
        con = ii12_construction()
        M = mobs(con)
        n = lambda p, q: con.length(p, q) / U
        CA, AB, CB, AD, BD, CD = n("C", "A"), n("A", "B"), n("B", "C"), n("A", "D"), n("B", "D"), n("C", "D")
        assert abs(CB - 7) < 1e-9 and abs(AD - 1.5) < 1e-9
        k, kd = ("K", CA), ("K", AD, True)
        stmt = mn.VGroup(eq_row(gsq(("B", CB), u=GL), ">", gsq(k, u=GL), "+", gsq(("R", AB), u=GL)),
                         eq_row("by", "2", "·", gline(k, u=GL), "·", gline(kd, u=GL))
                         ).arrange(mn.DOWN, buff=0.35, aligned_edge=mn.LEFT)

        self.title()
        self.step(mn.Create(M["CA"]), mn.Create(M["AB"]), mn.Create(M["BC"]),
                  cap=r"A triangle with an obtuse angle between black and \byR{red}.", cite="given")
        fit_right(stmt, 1.5)
        self.step(mn.FadeIn(stmt),
                  cap=r"The \byB{blue} side faces it: its square beats the other two by twice a rectangle.",
                  cite="II.12")
        self.play(mn.FadeOut(stmt), run_time=0.5)

        # ---------------------------------------------------------------- wrong turns (5, 3, 7)
        self.play(mn.Create(M["AD"]), mn.Create(M["BD"]), mn.FadeIn(M["ra"]), run_time=0.6)
        fig = full(con).copy()
        self.remove(*M.values()); self.add(fig)
        py = CA ** 2 + AB ** 2
        self.wrong_turn(1, fig, mn.VGroup(), [
            words("Use Pythagoras anyway:", 28, slant=True),
            words(f"{CA ** 2:g} + {AB ** 2:g} = {py:g},  but {CB ** 2:g}", 30, R)],
            r"Wrong turn: use Pythagoras anyway. 25 and 9 make 34, not 49.")
        once = py + CA * AD
        self.wrong_turn(2, fig, mn.VGroup(), [
            words("Add the rectangle only once:", 28, slant=True),
            words(f"{py:g} + {CA * AD:g} = {once:g},  but {CB ** 2:g}", 30, R)],
            r"Wrong turn: add the rectangle once. 41.5 is still short of 49.")
        thick = OB.byrne_segment(con["C"], con["D"], K, width=9, dashed=True, kind="black_dotted")
        whole = py + 2 * CA * CD
        self.wrong_turn(3, fig, thick, [
            words("Use the whole base line:", 28, slant=True),
            words(f"{py:g} + 2 x {CA:g} x {CD:g} = {whole:g}", 30, R)],
            r"Wrong turn: use the whole base, not the piece outside. 99 is far too big.")
        assert (round(py, 9), round(once, 9), round(whole, 9)) == (34, 41.5, 99)
        self.score([("Pythagoras: 34", False), ("Rectangle once: 41.5", False), ("Whole base: 99", False),
                    ("Euclid: twice the outside piece, 49", True)],
                   r"Three wrong turns. Euclid squares the produced line, then uses the right angles.")
        self.play(mn.FadeOut(fig), run_time=0.6)

        # ---------------------------------------------------------------- construction and proof
        self.add(M["CA"], M["AB"], M["BC"])
        self.step(mn.Create(M["AD"]), cap=r"Produce the black side beyond the obtuse angle.", cite="Post. 2")
        self.step(mn.Create(M["BD"]), mn.FadeIn(M["ra"]),
                  cap=r"From the top drop a \byYt{yellow} perpendicular to it. It falls outside the triangle.",
                  cite="I.12")
        r1 = eq_row(gsq(k, kd, u=GL), "=", gsq(k, u=GL), "+", gsq(kd, u=GL), "+", "2", "·", gline(k, u=GL), "·",
                    gline(kd, u=GL))
        self.step(self.flash(mn.VGroup(M["CA"], M["AD"]), K), mn.FadeIn(r1), *self.put_row(r1),
                  cap=r"The produced line is cut at the vertex: its square is two squares and twice the rectangle.",
                  cite="II.4")
        r2 = eq_row("add", gsq(("Y", BD), u=GL), "to both sides")
        self.step(self.flash(M["BD"], Y), mn.FadeIn(r2), *self.put_row(r2),
                  cap=r"Add the square on the \byYt{yellow} perpendicular to both sides.")
        r3 = eq_row(gsq(k, kd, u=GL), "+", gsq(("Y", BD), u=GL), "=", gsq(("B", CB), u=GL))
        self.step(self.flash(M["BC"], Bl), mn.FadeIn(r3), *self.put_row(r3),
                  cap=r"The big right triangle: the produced line and \byYt{yellow} give the \byB{blue} square.",
                  cite="I.47")
        r4 = eq_row(gsq(kd, u=GL), "+", gsq(("Y", BD), u=GL), "=", gsq(("R", AB), u=GL))
        self.step(self.flash(M["AB"], R), mn.FadeIn(r4), *self.put_row(r4),
                  cap=r"The small right triangle: dotted and \byYt{yellow} give the \byR{red} square.", cite="I.47")
        r5 = eq_row(gsq(("B", CB), u=GL), "=", gsq(k, u=GL), "+", gsq(("R", AB), u=GL), "+", "2", "·",
                    gline(k, u=GL), "·", gline(kd, u=GL))
        self.step(mn.FadeIn(r5), *self.put_row(r5),
                  cap=r"So \byB{blue} squared is black and \byR{red} squared, plus twice the outside rectangle.")

        # ---------------------------------------------------------------- moving check
        self.clear_all()
        dv = mn.ValueTracker(120.0)
        mov = mn.always_redraw(lambda: full(ii12_construction(dv.get_value())))
        ad = lambda: -3 * math.cos(math.radians(dv.get_value()))
        lh = mn.DecimalNumber(49, num_decimal_places=2, font_size=36, color=INK)
        rh = mn.DecimalNumber(49, num_decimal_places=2, font_size=36, color=INK)
        bc2 = lambda: (lambda c: (c.length("B", "C") / U) ** 2)(ii12_construction(dv.get_value()))
        lh.add_updater(lambda m: m.set_value(bc2()))      # measured from the drawn figure
        rh.add_updater(lambda m: m.set_value(25 + 9 + 10 * ad()))
        ro = mn.VGroup(eq_row(gsq(("B", CB), u=GL), "=", lh),
                       eq_row(gsq(k, u=GL), "+", gsq(("R", AB), u=GL), "+", "2", "·", gline(k, u=GL), "·",
                              gline(kd, u=GL), "=", rh)).arrange(mn.DOWN, buff=0.45, aligned_edge=mn.LEFT)
        fit_right(ro, 1.4)
        self.add(mov)
        self.play(mn.FadeIn(ro), *self.say(r"Check: open and close the obtuse angle. Both sides change, and stay equal.",
                                           "check"), run_time=0.6)
        self.play(dv.animate.set_value(100), run_time=1.6)
        self.play(dv.animate.set_value(160), run_time=2.4)
        self.play(dv.animate.set_value(120), run_time=1.4)
        for m in (lh, rh, mov):
            m.clear_updaters()
        self.hold()
        self.play(mn.FadeOut(ro), run_time=0.5)

        rows = [("sides about the angle", f"{CA:g} and {AB:g}", True),
                ("piece outside", f"{AD:g}", True),
                ("produced line squared", f"{CD ** 2:g} = 25 + 2.25 + 15", abs(CD ** 2 - 42.25) < 1e-9),
                ("blue squared", f"{CD ** 2:g} + {BD ** 2:g} = {CB ** 2:.0f}", abs(CB ** 2 - 49) < 1e-9),
                ("black, red, rectangles", f"25 + 9 + 2 x 5 x 1.5 = {py + 2 * CA * AD:g}", abs(py + 2 * CA * AD - CB ** 2) < 1e-9)]
        assert all(ok for *_, ok in rows)
        panel = OB.check_panel(rows).scale(0.85)
        fit_right(panel, 1.2)
        self.step(mn.FadeIn(panel), cap=r"With small numbers: sides 5, 3 and 7, piece 1.5. Then 25 + 9 + 15 = 49.")
        self.play(mn.FadeOut(panel), run_time=0.5)
        self.ending(r"Opposite an obtuse angle the square exceeds the other two by twice the outside rectangle.",
                    "II.12")
