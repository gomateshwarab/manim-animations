"""Euclid II.11, Golden Cut of a Line, on Oliver_Byrne_theme.py.
Built from the storyboard "Euclid II.11-II.14 Byrne storyboards".
Render: manim -qh II11.py Prop11GoldenCut -o "II.11 Golden Cut of a Line"
"""
import math
import manim as mn
import Oliver_Byrne_theme as OB
from book2_common import *

OB.series_config()
U = 1.65
ORIGIN = (-4.7, -2.45)      # the corner C of the square on AB
S5 = math.sqrt(5)
GL = 0.55                   # glyph length of one unit in this film


def ii11_construction(L=2.0):
    """AB = L. Square ABDC below AB (I.46); AC bisected at E (I.10); CA produced to F with EF = EB
    (I.3); square AFGH on AF (I.46), H on AB; GH produced to K on CD (Post. 2). Joyce II.11."""
    f = Frame(ORIGIN, U)
    x = L * (S5 - 1) / 2                     # AF = AH
    con = OB.Construction("II.11")
    pts = dict(A=(0, L), B=(L, L), C=(0, 0), D=(L, 0), E=(0, L / 2), F=(0, L + x), G=(x, L + x),
               H=(x, L), K=(x, 0))
    for n_, (a, b) in pts.items():
        con.point(n_, f(a, b))
    con.join("A", "B", R, cite="given")
    con.join("A", "E", Bl, cite="I.10"); con.join("E", "C", Bl, cite="I.10")
    con.join("A", "F", Y, cite="I.3"); con.join("A", "H", Y, cite="I.46")
    for p, q in ("BD", "CD", "BE", "FG", "GH", "HK", "HB"):
        con.join(p, q, None)
    Ln = lambda p, q: con.length(p, q) / U
    con.equal("ABDC square", Ln("A", "B"), Ln("B", "D"))
    con.equal("AE = EC", Ln("A", "E"), Ln("E", "C"))
    con.equal("EF = EB", Ln("E", "F"), Ln("E", "B"))
    con.equal("AF = FG = AH", Ln("A", "F"), Ln("A", "H"))
    con.equal("angle at A right", con.angle("B", "A", "E"), 90.0)
    con.equal("II.6: CF.FA + AE^2 = EF^2", Ln("C", "F") * Ln("F", "A") + Ln("A", "E") ** 2, Ln("E", "F") ** 2)
    con.equal("I.47: EB^2 = AB^2 + AE^2", Ln("E", "B") ** 2, Ln("A", "B") ** 2 + Ln("A", "E") ** 2)
    con.equal("FK = AD", Ln("C", "F") * Ln("F", "A"), Ln("A", "B") ** 2)
    con.equal("FH = HD", Ln("A", "H") ** 2, Ln("H", "B") * Ln("B", "D"))
    con.equal("II.11: AB.HB = AH^2", Ln("A", "B") * Ln("H", "B"), Ln("A", "H") ** 2)
    con.assert_all()
    OB.check_colour_key(con.segments(), con.points)
    return con


def pieces(con):
    return dict(sq=piece(con, "ABDC", OB.BYRNE_PALE, 1.0), strip=piece(con, "AHKC", Y),
                small=piece(con, "FGHA", Bl), rect=piece(con, "HBDK", Bl))


def lines(con):
    d = dict(AB=seg(con, "A", "B", R), AE=seg(con, "A", "E", Bl), EC=seg(con, "E", "C", Bl),
                AC=blk(con, "A", "C"), BD=blk(con, "B", "D"), CD=blk(con, "C", "D"), BE=blk(con, "B", "E"),
                AF=seg(con, "A", "F", Y), FG=blk(con, "F", "G"), GH=blk(con, "G", "H"),
                HK=blk(con, "H", "K", True), AH=seg(con, "A", "H", Y), HB=blk(con, "H", "B", True))
    for m in d.values():
        m.set_z_index(2)                     # lines above the coloured pieces
    return d


def final_figure(con):
    p, l = pieces(con), lines(con)
    return mn.VGroup(p["strip"], p["small"], p["rect"], l["AE"], l["EC"], l["BE"], l["BD"], l["CD"], l["FG"],
                     l["GH"], l["HK"], l["AF"], l["AH"], l["HB"])


class Prop11GoldenCut(BookIIScene):
    NUM, NAME, ROMAN = 11, "Golden Cut of a Line", "XI"
    ENUN = ("To cut a given straight line so that the rectangle contained by the whole and one of the segments "
            "equals the square on the remaining segment.")

    def construct(self):
        self.camera.background_color = BG
        self._cap = self._tag = None; self._rows = []
        con = ii11_construction()
        P, Ln = pieces(con), lines(con)
        n = lambda p, q: con.length(p, q) / U
        AB, AH, HB, EB = n("A", "B"), n("A", "H"), n("H", "B"), n("E", "B")
        f = Frame(ORIGIN, U)
        whole = lambda: gline(("R", 2), u=GL)
        stmt = eq_row(whole(), "·", gline(("K", HB, True), u=GL), "=", gsq(("Y", AH), u=GL))

        self.title()
        self.step(mn.Create(Ln["AB"]), cap=r"A straight line is given, in \byR{red}.", cite="given")
        fit_right(stmt, 1.6)
        self.step(mn.FadeIn(stmt),
                  cap=r"Cut it so the whole times one part equals the square on the other part.", cite="II.11")
        self.play(mn.FadeOut(stmt), run_time=0.5)

        # ---------------------------------------------------------------- wrong turns (AB = 2)
        fig = mn.VGroup(Ln["AB"])
        A_, B_ = (0, 2), (2, 2)
        M = 1.0
        o1 = mn.VGroup(OB.byrne_polygon([f(0, 2), f(M, 2), f(M, 2 + M), f(0, 2 + M)], Y, 0.9),
                       OB.byrne_polygon([f(0, 2), f(2, 2), f(2, 2 - M), f(0, 2 - M)], Bl, 0.45),
                       OB.byrne_segment(f(*A_), f(*B_), R, width=OB.STROKE["side"]))
        assert 2 * M != M ** 2
        self.wrong_turn(1, fig, o1, [
            words("Cut at the middle:", 28, slant=True),
            words(f"rectangle 2 x 1 = 2,  square 1 x 1 = 1", 30, R)],
            r"Wrong turn: cut at the middle. The rectangle is 2, the square only 1.")
        h2 = 2 - AH                                  # the right length laid off from B
        r2, s2 = 2 * AH, h2 ** 2
        o2 = mn.VGroup(OB.byrne_polygon([f(0, 2), f(h2, 2), f(h2, 2 + h2), f(0, 2 + h2)], Y, 0.9),
                       OB.byrne_polygon([f(0, 2), f(2, 2), f(2, 2 - AH), f(0, 2 - AH)], Bl, 0.45),
                       OB.byrne_segment(f(*A_), f(*B_), R, width=OB.STROKE["side"]))
        self.wrong_turn(2, fig, o2, [
            words("Lay the length off from the wrong end:", 28, slant=True),
            words(f"rectangle {r2:.2f},  square {s2:.2f}", 30, R)],
            r"Wrong turn: lay the length off from the far end. 2.47 against 0.58.")
        a3 = 2 * math.sqrt(2) - 1                    # diagonal BC swung about E
        r3, s3 = 2 * (2 - a3), a3 ** 2
        o3 = mn.VGroup(OB.byrne_polygon([f(0, 0), f(2, 0), f(2, 2), f(0, 2)], OB.BYRNE_PALE, 1.0),
                       OB.byrne_segment(f(2, 2), f(0, 0), K, width=3.2, dashed=True, kind="black_dotted"),
                       OB.byrne_segment(f(0, 2), f(0, 1), Bl, width=OB.STROKE["side"]),
                       OB.byrne_segment(f(0, 1), f(0, 0), Bl, width=OB.STROKE["side"]),
                       OB.byrne_segment(f(0, 2), f(a3, 2), Y, width=OB.STROKE["side"]),
                       OB.byrne_segment(f(a3, 2), f(2, 2), K, width=4, dashed=True, kind="black_dotted"))
        self.wrong_turn(3, fig, o3, [
            words("Swing the diagonal instead:", 28, slant=True),
            words(f"rectangle {r3:.2f},  square {s3:.2f}", 30, R)],
            r"Wrong turn: swing the diagonal, not the line to the midpoint. The cut lands too near the end.")
        assert abs(r2 - s2) > 1 and abs(r3 - s3) > 1
        self.score([("Middle: 2 against 1", False), (f"Far end: {r2:.2f} against {s2:.2f}", False),
                    (f"Diagonal: {r3:.2f} against {s3:.2f}", False), ("Euclid: swing the midpoint line", True)],
                   r"Three wrong turns. Euclid swings the line from the midpoint of a side.")

        # ---------------------------------------------------------------- construction
        self.step(mn.FadeIn(P["sq"]), mn.Create(Ln["AC"]), mn.Create(Ln["BD"]), mn.Create(Ln["CD"]),
                  cap=r"On the \byR{red} line describe a square.", cite="I.46")
        self.step(mn.Create(Ln["AE"]), mn.Create(Ln["EC"]), mn.FadeOut(Ln["AC"]), mn.Create(Ln["BE"]),
                  cap=r"Halve its side: two \byB{blue} halves. Join the midpoint to the far corner.", cite="I.10")
        arc = mn.Arc(radius=n("E", "B") * U, start_angle=math.atan2(1, 2), angle=math.pi / 2 - math.atan2(1, 2),
                     arc_center=mn.np.array([*con["E"], 0]), color=MUTED, stroke_width=3)
        arc = mn.DashedVMobject(arc, num_dashes=18, dashed_ratio=0.55)
        self.step(mn.Create(arc), mn.Create(Ln["AF"]),
                  cap=r"Swing that black line up about the midpoint: the side grows by the \byYt{yellow} line.",
                  cite="I.3")
        self.step(mn.FadeIn(P["small"]), mn.Create(Ln["FG"]), mn.Create(Ln["GH"]),
                  cap=r"On the \byYt{yellow} line describe a square, in \byB{blue}. Its corner falls on the \byR{red} line.",
                  cite="I.46")
        self.step(mn.Create(Ln["HK"]), cap=r"Draw its side on, down through the big square.", cite="Post. 2")
        self.step(mn.FadeIn(P["strip"]), mn.FadeIn(P["rect"]), mn.FadeOut(P["sq"]), mn.FadeOut(Ln["AB"]),
                  mn.FadeOut(arc), mn.Create(Ln["AH"]), mn.Create(Ln["HB"]),
                  cap=r"The \byR{red} line is cut: a long \byYt{yellow} part and a short dotted part.")
        self.add(Ln["AE"], Ln["EC"], Ln["BE"], Ln["AF"], Ln["FG"], Ln["GH"])

        # ---------------------------------------------------------------- proof
        column = mn.VGroup(P["small"].copy(), P["strip"].copy())
        bigsq = mn.VGroup(P["strip"].copy(), P["rect"].copy())
        r1 = eq_row(gof(*column), "+", gsq(("B", 1), u=GL), "=", gsq(("K", EB), u=GL))
        self.step(self.flash(mn.VGroup(P["small"], P["strip"]), Bl), mn.FadeIn(r1), *self.put_row(r1),
                  cap=r"The side is halved and the \byYt{yellow} line added: column plus \byB{blue} squared is the black squared.",
                  cite="II.6")
        r2 = eq_row(gsq(("K", EB), u=GL), "=", gsq(("R", 2), u=GL), "+", gsq(("B", 1), u=GL))
        self.step(self.flash(Ln["BE"], K), mn.FadeIn(r2), *self.put_row(r2),
                  cap=r"The black line swung up equals the black line joined: its square is \byR{red}'s plus \byB{blue}'s.",
                  cite="I.47")
        r3 = eq_row(gof(*column), "=", gof(*bigsq))
        self.step(mn.FadeIn(r3), *self.put_row(r3),
                  cap=r"Take \byB{blue} squared from both: the tall column equals the square on the \byR{red} line.",
                  cite="C.N. 3")
        r4 = eq_row(gof(P["small"]), "=", gof(P["rect"]))
        self.step(self.flash(P["strip"], Y), mn.FadeIn(r4), *self.put_row(r4),
                  cap=r"Take away the shared \byYt{yellow} strip: the \byB{blue} square equals the \byB{blue} rectangle.",
                  cite="C.N. 3")
        r5 = stmt.copy()
        self.step(self.flash(P["rect"], Bl), mn.FadeIn(r5), *self.put_row(r5),
                  cap=r"That rectangle is the whole times the short part: so it equals the square on the long part.")

        # ---------------------------------------------------------------- moving check
        self.clear_all()
        lv = mn.ValueTracker(2.0)
        mov = mn.always_redraw(lambda: final_figure(ii11_construction(lv.get_value())))
        lh = mn.DecimalNumber(1.528, num_decimal_places=3, font_size=36, color=INK)
        rh = mn.DecimalNumber(1.528, num_decimal_places=3, font_size=36, color=INK)
        gr = lambda L: L * (S5 - 1) / 2
        lh.add_updater(lambda m: m.set_value(lv.get_value() * (lv.get_value() - gr(lv.get_value()))))
        rh.add_updater(lambda m: m.set_value(gr(lv.get_value()) ** 2))
        ro = mn.VGroup(eq_row(whole(), "·", gline(("K", HB, True), u=GL), "=", lh),
                       eq_row(gsq(("Y", AH), u=GL), "=", rh)).arrange(mn.DOWN, buff=0.45, aligned_edge=mn.LEFT)
        fit_right(ro, 1.4)
        self.add(mov)
        self.play(mn.FadeIn(ro), *self.say(r"Check: change the length of the line. Both sides change, and stay equal.",
                                           "check"), run_time=0.6)
        self.play(lv.animate.set_value(1.6), run_time=1.6)
        self.play(lv.animate.set_value(2.15), run_time=2.4)
        self.play(lv.animate.set_value(2.0), run_time=1.2)
        for m in (lh, rh, mov):
            m.clear_updaters()
        self.hold()
        self.play(mn.FadeOut(ro), run_time=0.5)

        rows = [("whole line, half", f"{AB:g}, {n('A', 'E'):g}", True),
                ("black line squared", f"4 + 1 = {EB ** 2:.0f}", abs(EB ** 2 - 5) < 1e-9),
                ("long part, sqrt 5 - 1", f"{AH:.3f}", abs(AH - (S5 - 1)) < 1e-9),
                ("whole x short part", f"2 x {HB:.3f} = {AB * HB:.3f}", True),
                ("long part squared", f"{AH:.3f}^2 = {AH ** 2:.3f}", abs(AB * HB - AH ** 2) < 1e-9)]
        assert all(ok for *_, ok in rows)
        panel = OB.check_panel(rows).scale(0.85)
        fit_right(panel, 1.2)
        self.step(mn.FadeIn(panel), cap=r"With small numbers: a line of 2 gives both sides $6-2\sqrt5 \approx 1.528$.")
        self.play(mn.FadeOut(panel), run_time=0.5)
        self.ending(r"A line is cut so the whole times one part is the square on the other.", "II.11")
