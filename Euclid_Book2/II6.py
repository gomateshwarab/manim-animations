"""Euclid II.6, Bisected and Extended, on Oliver_Byrne_theme.py.
Render: manim -qh II6.py Prop6BisectedExtended -o "II.6 Bisected and Extended"
"""
import numpy as np
import manim as mn
import Oliver_Byrne_theme as OB
from book2_common import *

OB.series_config()
U = 1.1
ORIGIN = (-6.2, 1.45)


def ii6_construction(d=1.0, half=2.0):
    """AB = 2*half bisected at C, produced to D with BD = d; square CEFD below; the figure of Joyce II.6."""
    f = Frame(ORIGIN, U)
    s = half + d
    con = OB.Construction("II.6")
    pts = dict(A=(0, 0), C=(half, 0), B=(2 * half, 0), D=(2 * half + d, 0),
               E=(half, -s), F=(2 * half + d, -s), G=(2 * half, -s), H=(2 * half, -d),
               K=(0, -d), L=(half, -d), M=(2 * half + d, -d))
    for n, (x, y) in pts.items():
        con.point(n, f(x, y))
    con.join("A", "C", Y, cite="given"); con.join("C", "B", Bl, cite="given"); con.join("B", "D", R, cite="given")
    for p, q in ("CE", "EF", "FD"):
        con.join(p, q, None, cite="I.46")
    con.join("D", "E", None, cite="Post. 1")
    con.join("B", "G", None, cite="I.31", dashed=True)
    con.join("K", "M", None, cite="I.31", dashed=True)
    con.join("A", "K", None, cite="I.31", dashed=True)
    L_ = lambda p, q: con.length(p, q) / U
    A_ = lambda *n: area_u(con, n, U)
    con.equal("AC = CB", L_("A", "C"), L_("C", "B"))
    con.equal("CEFD is a square", L_("C", "E"), L_("C", "D"))
    con.check("H on the diagonal DE", abs(OB.cross(OB.vsub(con["E"], con["D"]), OB.vsub(con["H"], con["D"]))) < 1e-9)
    con.equal("DM = DB", L_("D", "M"), L_("B", "D"))
    con.equal("AL = CH (I.36)", A_("A", "C", "L", "K"), A_("C", "B", "H", "L"))
    con.equal("CH = HF (I.43)", A_("C", "B", "H", "L"), A_("H", "M", "F", "G"))
    con.equal("LG = square on CB", A_("L", "H", "G", "E"), L_("C", "B") ** 2)
    con.equal("AM = AD by DB", A_("A", "D", "M", "K"), L_("A", "D") * L_("D", "B"))
    con.equal("gnomon = AM", A_("C", "B", "H", "L") + A_("B", "D", "M", "H") + A_("H", "M", "F", "G"),
              A_("A", "D", "M", "K"))
    con.equal("II.6: AD.DB + CB^2 = CD^2", L_("A", "D") * L_("D", "B") + L_("C", "B") ** 2, L_("C", "D") ** 2)
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


def pieces(con):
    return dict(AL=piece(con, "ACLK", K), CH=piece(con, "CBHL", Y), BM=piece(con, "BDMH", Bl),
                LG=piece(con, "LHGE", R), HF=piece(con, "HMFG", Y))


def line_mobs(con):
    d = dict(AC=seg(con, "A", "C", Y), CB=seg(con, "C", "B", Bl), BD=seg(con, "B", "D", R),
                sq=mn.VGroup(blk(con, "C", "E"), blk(con, "E", "F"), blk(con, "F", "D")),
                DE=blk(con, "D", "E"), BG=blk(con, "B", "G", True),
                KM=blk(con, "K", "M", True), AK=blk(con, "A", "K", True))
    for m in d.values():
        m.set_z_index(2)
    return d


def full_figure(con):
    p, l = pieces(con), line_mobs(con)
    return mn.VGroup(*p.values(), l["sq"], l["DE"], l["BG"], l["KM"], l["AK"], l["AC"], l["CB"], l["BD"])


class Prop6BisectedExtended(BookIIScene):
    NUM, NAME, ROMAN = 6, "Bisected and Extended", "VI"
    ENUN = ("If a straight line is bisected and a straight line is added to it in a straight line, the rectangle "
            "contained by the whole with the added line and the added line, together with the square on the half, "
            "equals the square on the line made up of the half and the added line.")

    def construct(self):
        self.camera.background_color = BG
        self._cap = self._tag = None; self._rows = []
        con = ii6_construction()
        P, Ln = pieces(con), line_mobs(con)
        n = lambda p, q: round(con.length(p, q) / U, 9)

        # glyphs
        WHOLE = lambda: gline(("Y", 2), ("B", 2), ("R", 1))
        RED, BLUE = lambda: gline(("R", 1)), lambda: gline(("B", 2))
        stmt = eq_row(WHOLE(), "·", RED(), "+", gsq(("B", 2)), "=", gsq(("B", 2), ("R", 1)))

        # 1. title, the given line, the question
        self.title()
        self.step(mn.Create(Ln["AC"]), mn.Create(Ln["CB"]),
                  cap=r"A straight line is cut in half: the \byYt{yellow} and \byB{blue} halves are equal.", cite="given")
        self.step(mn.Create(Ln["BD"]), cap=r"Then it is produced by any length: the \byR{red} line.", cite="given")
        fit_right(stmt, 1.2)
        self.step(mn.FadeIn(stmt), cap=r"Whole line by \byR{red}, plus the square on \byB{blue}: is that the square on "
                                       r"\byB{blue} and \byR{red}?")
        self.play(mn.FadeOut(stmt), run_time=0.5)

        # 2. three wrong turns over the dimmed figure
        fig = full_figure(con)
        self.play(mn.FadeIn(fig), mn.FadeOut(mn.VGroup(Ln["AC"], Ln["CB"], Ln["BD"])), run_time=0.6)
        sq_CD = OB.byrne_polygon([con["C"], con["D"], con["F"], con["E"]], BG, 0, edge=K).set_stroke(width=4)
        row_AM = OB.byrne_polygon([con["A"], con["D"], con["M"], con["K"]], BG, 0, edge=K).set_stroke(width=4)
        wt1_vals = (n("A", "D") * n("D", "B"), n("C", "D") ** 2, n("C", "B") ** 2)
        self.wrong_turn(1, fig, mn.VGroup(row_AM, sq_CD), [
            words("Copy II.5:", 28, slant=True),
            eq_row(WHOLE(), "·", RED(), "+", gsq(("B", 2), ("R", 1)), "=", gsq(("B", 2))),
            words(f"{wt1_vals[0]:g} + {wt1_vals[1]:g} = {wt1_vals[0] + wt1_vals[1]:g},  not {wt1_vals[2]:g}", 30, R)],
            r"Wrong turn: copy II.5. With the point past the end, the squares swap roles: 14 is not 4.", "II.5")
        claim_wt1 = wt1_vals[0] + wt1_vals[1] == 14 and wt1_vals[2] == 4
        q = lambda p: words("?", 34, R).move_to(p)
        ab_rect = OB.byrne_polygon([con["A"], con["B"], con["H"], con["K"]], K, 0.9)
        miss = OB.byrne_polygon([con["B"], con["D"], con["M"], con["H"]], BG, 0, edge=R).set_stroke(width=4)
        wt2 = (n("A", "B") * n("B", "D"), n("C", "B") ** 2)
        self.wrong_turn(2, fig, mn.VGroup(ab_rect, P["LG"].copy(), miss, q(miss.get_center())), [
            words("Rectangle on the first line only:", 28, slant=True),
            eq_row(gline(("Y", 2), ("B", 2)), "·", RED(), "+", gsq(("B", 2))),
            words(f"{wt2[0]:g} + {wt2[1]:g} = {wt2[0] + wt2[1]:g},  not {n('C', 'D') ** 2:g}", 30, R)],
            r"Wrong turn: the rectangle on the first line only gives 8, not 9. A small square goes missing.")
        y1 = OB.byrne_polygon([con["C"], con["B"], con["H"], con["L"]], BG, 0, edge=R).set_stroke(width=4)
        y2 = OB.byrne_polygon([con["H"], con["M"], con["F"], con["G"]], BG, 0, edge=R).set_stroke(width=4)
        wt3 = (n("C", "B") ** 2, n("B", "D") ** 2)
        self.wrong_turn(3, fig, mn.VGroup(P["LG"].copy(), P["BM"].copy(), y1, y2, q(y1.get_center()), q(y2.get_center())), [
            words("Square each part:", 28, slant=True),
            eq_row(gsq(("B", 2)), "+", gsq(("R", 1))),
            words(f"{wt3[0]:g} + {wt3[1]:g} = {wt3[0] + wt3[1]:g},  not {n('C', 'D') ** 2:g}", 30, R)],
            r"Wrong turn: square each part. 5 is not 9: two rectangles are missing.", "II.4")
        assert claim_wt1 and wt2[0] + wt2[1] == 8 and wt3[0] + wt3[1] == 5
        self.score([("Copy II.5: 14, not 4", False), ("Rectangle on the first line: 8, not 9", False),
                    ("Square each part: 5, not 9", False), ("Euclid: cut up the square, 9 = 9", True)],
                   r"Three wrong turns. Euclid's way: build the square on \byB{blue} and \byR{red}, and cut it up.")
        self.play(mn.FadeOut(fig), run_time=0.6)

        # 3. construction
        self.add(Ln["AC"], Ln["CB"], Ln["BD"])
        st = eq_row("Describe", gof(Ln["sq"]), "draw", gline(("K", 3)))
        fit_right(st, 2.7)
        self.step(mn.Create(Ln["sq"]), cap=r"On the \byB{blue} and \byR{red} line together, describe a square.", cite="I.46")
        self.step(mn.Create(Ln["DE"]), cap=r"Draw its diagonal, from the end of \byR{red} to the far corner.", cite="Post. 1")
        self.step(mn.Create(Ln["BG"]), cap=r"Through the point between \byB{blue} and \byR{red}, draw a parallel to the side.",
                  cite="I.31")
        self.step(mn.Create(Ln["KM"]), mn.Create(Ln["AK"]),
                  cap=r"Through the crossing on the diagonal, and through the far end, draw two more parallels.", cite="I.31")

        # 4. proof rows
        r1 = eq_row(gof(P["AL"]), "=", gof(P["CH"]))
        self.play(mn.FadeIn(P["AL"]), mn.FadeIn(P["CH"]), *self.put_row(r1), *self.say(
            r"The black and \byYt{yellow} rectangles stand on equal bases, \byYt{yellow} and \byB{blue}: they are equal.",
            "I.36"), run_time=1.0)
        self.play(mn.FadeIn(r1), run_time=0.5); self.hold()
        r2 = eq_row(gof(P["CH"]), "=", gof(P["HF"]), "=", gof(P["AL"]))
        self.step(mn.FadeIn(P["HF"]), mn.FadeIn(r2), *self.put_row(r2),
                  cap=r"The two \byYt{yellow} pieces are complements about the diagonal, so they are equal.", cite="I.43")
        gnomon = mn.VGroup(P["CH"], P["BM"], P["HF"])
        row = mn.VGroup(P["AL"], P["CH"], P["BM"])
        r3 = eq_row(gof(P["CH"], P["BM"], P["HF"]), "=", gof(P["AL"], P["CH"], P["BM"]))
        self.step(mn.FadeIn(P["BM"]), mn.FadeIn(r3), *self.put_row(r3),
                  cap=r"Add the small \byB{blue} square to each: the L-shape equals the whole top row.", cite="C.N. 2")
        r4 = eq_row(gof(P["AL"], P["CH"], P["BM"]), "=", WHOLE(), "·", RED())
        self.step(self.flash(row, K), mn.FadeIn(r4), *self.put_row(r4),
                  cap=r"The top row is the whole line by its height, and the height equals \byR{red}.")
        r5 = eq_row(gof(P["LG"]), "=", gsq(("B", 2)))
        self.step(mn.FadeIn(P["LG"]), mn.FadeIn(r5), *self.put_row(r5),
                  cap=r"The \byR{red} square is the square on the \byB{blue} half.", cite="II.4 (Byrne)")
        r6 = eq_row(WHOLE(), "·", RED(), "+", gsq(("B", 2)), "=", gof(*P.values()), "=", gsq(("B", 2), ("R", 1)))
        self.step(self.flash(mn.VGroup(*P.values()), R), mn.FadeIn(r6), *self.put_row(r6),
                  cap=r"Add the \byR{red} square to both: rectangle and half's square fill the square.", cite="C.N. 2")
        self.step(cap=r"So the rectangle plus the square on the half is the square on "
                                                    r"\byB{blue} and \byR{red}.")

        # 5. moving check: D slides
        self.clear_all()
        dv = mn.ValueTracker(1.0)
        mov = mn.always_redraw(lambda: full_figure(ii6_construction(dv.get_value())))
        lhs = mn.DecimalNumber(9, num_decimal_places=2, font_size=36, color=INK)
        rhs = mn.DecimalNumber(9, num_decimal_places=2, font_size=36, color=INK)
        lhs.add_updater(lambda m: m.set_value((4 + dv.get_value()) * dv.get_value() + 4))
        rhs.add_updater(lambda m: m.set_value((2 + dv.get_value()) ** 2))
        ro = mn.VGroup(eq_row(WHOLE(), "·", RED(), "+", gsq(("B", 2)), "=", lhs),
                       eq_row(gsq(("B", 2), ("R", 1)), "=", rhs)).arrange(mn.DOWN, buff=0.45, aligned_edge=mn.LEFT)
        fit_right(ro, 0.8)
        self.add(mov)
        self.play(mn.FadeIn(ro), *self.say(r"Check: slide the end of \byR{red}. Both sides change, and stay equal.",
                                           "check"), run_time=0.6)
        self.play(dv.animate.set_value(0.5), run_time=1.8)
        self.play(dv.animate.set_value(2.0), run_time=2.6)
        self.play(dv.animate.set_value(1.0), run_time=1.6)
        for m in (lhs, rhs, mov):
            m.clear_updaters()
        self.hold()
        self.play(mn.FadeOut(ro), run_time=0.5)

        # 6. small numbers
        rows = [("half = 2, red = 1", f"{n('C', 'B'):g}, {n('B', 'D'):g}", True),
                ("whole by red", f"{n('A', 'D'):g} x {n('D', 'B'):g} = {n('A', 'D') * n('D', 'B'):g}", True),
                ("square on the half", f"{n('C', 'B') ** 2:g}", True),
                ("sum", f"{n('A', 'D') * n('D', 'B') + n('C', 'B') ** 2:g}", True),
                ("square on half + red", f"{n('C', 'D'):g}^2 = {n('C', 'D') ** 2:g}",
                 abs(n('A', 'D') * n('D', 'B') + n('C', 'B') ** 2 - n('C', 'D') ** 2) < 1e-9)]
        assert all(ok for *_, ok in rows)
        panel = OB.check_panel(rows).scale(0.85)
        fit_right(panel, 0.5)
        self.step(mn.FadeIn(panel), cap=r"With small numbers: 5 by 1 is 5, plus 4 is 9, and 3 squared is 9.")
        self.play(mn.FadeOut(panel), run_time=0.5)
        self.ending(r"Bisect a line and extend it: the rectangle plus the half's square is one square.", "II.6")
