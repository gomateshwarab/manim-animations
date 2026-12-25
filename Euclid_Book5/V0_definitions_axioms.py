"""Euclid Book V, Definitions I-IV and Axioms I-III, on Oliver_Byrne_theme.py.
Plays the storyboard "Euclid Book V Definitions and Axioms Byrne storyboard" (42 frames, 5 s hold on each), on the
lines of the Book III film "III.0a The 12 Definitions". Every wrong turn takes three frames: idea, test, why it fails.
Red is A, blue is B; yellow is the gap between them.

Render:  BYRNE_LOG=times.json manim -qh V0_definitions_axioms.py V0DefinitionsAndAxioms -o "V.0a The 4 Definitions and 3 Axioms"
Preview: BYRNE_LOG=times.json BYRNE_PREVIEW=1 manim -ql V0_definitions_axioms.py V0DefinitionsAndAxioms
"""
import json, math, os, re
import numpy as np
import manim as mn
import Oliver_Byrne_theme as OB
from book5_common import BookVScene, fit_right, cross_by, words, gline, K, Y, R, Bl, INK, MUTED, BG

OB.series_config()            # module level: 1080p, 60 fps, page white
RULE = OB.BYRNE_RULE
FRAMES = 42

# Byrne's wording, from the user's pages (two slips of that edition put right in Def. II: "a multiple", "measured by")
BYRNE = {
    "Def. I": "A less magnitude is said to be an aliquot part or submultiple of a greater magnitude, when the less "
              "measures the greater; that is, when the less is contained a certain number of times exactly in the greater.",
    "Def. II": "A greater magnitude is said to be a multiple of a less, when the greater is measured by the less; that is, "
               "when the greater contains the less a certain number of times exactly.",
    "Def. III": "Ratio is the relation which one quantity bears to another of the same kind, with respect to magnitude.",
    "Def. IV": "Magnitudes are said to have a ratio to one another, when they are of the same kind, and the one which is "
               "not the greater can be multiplied so as to exceed the other.",
    "Axiom I": "Equimultiples or equisubmultiples of the same, or of equal magnitudes, are equal.",
    "Axiom II": "A multiple of a greater magnitude is greater than the same multiple of a less.",
    "Axiom III": "That magnitude, of which a multiple is greater than the same multiple of another, is greater than the other.",
}
TAG = {"Axiom I": "Ax. I", "Axiom II": "Ax. II", "Axiom III": "Ax. III"}
TABS = ("Parts", "Ratio", "Axioms")
X0, WID, BH = -5.9, 5.85, 0.62                  # left end of every bar, width of the figure column, bar height


# ================================================================ bars, recorded and checked
class Bar:
    """n copies of a magnitude of length L laid end to end from the common left end, at height y; u = scene units per 1."""
    def __init__(self, L, n, col, y, u, label="", ghost=(), h=BH, gap=2.5):
        self.L, self.n, self.col, self.y, self.u, self.h = L, n, col, y, u, h
        con = OB.Construction(f"{n} x {L}")
        con.point("p0", (X0, y))
        for i in range(n):
            con.point(f"p{i+1}", (X0 + (i + 1) * L * u, y))
            con.join(f"p{i}", f"p{i+1}", col, cite="one copy")
            con.equal(f"copy {i+1} has length {L}", con.length(f"p{i}", f"p{i+1}") / u, L)
        con.equal(f"{n} copies make {n * L}", con.length("p0", f"p{n}") / u, n * L)
        con.assert_all(); OB.check_colour_key(con.segments(), con.points)
        self.con = con
        self.tiles = mn.VGroup(*[self.tile(i, i in ghost, gap) for i in range(n)])
        self.label = (tx(label, 30) if "$" in label else words(label, 24)).next_to(mn.RIGHT * X0 + mn.UP * y, mn.LEFT, buff=0.14) if label else mn.VGroup()
        self.all = mn.VGroup(self.label, self.tiles)

    def tile(self, i, ghost, gap):
        w = self.L * self.u
        if ghost:
            r = mn.DashedVMobject(mn.Rectangle(width=w - 0.05, height=self.h - 0.05, stroke_color=self.col, stroke_width=3), num_dashes=30)
        else:
            r = mn.Rectangle(width=w, height=self.h, fill_color=self.col, fill_opacity=1, stroke_color=BG, stroke_width=gap)
        return r.move_to(mn.RIGHT * (X0 + (i + 0.5) * w) + mn.UP * self.y)

    @property
    def total(self): return self.con.length("p0", f"p{self.n}") / self.u

    def lay(self, first=0):
        """The copies land one after another."""
        return mn.LaggedStart(*[mn.FadeIn(t, shift=mn.LEFT * 0.35) for t in self.tiles[first:]], lag_ratio=0.45)


def drop(v, u, y1, y2):
    """Dotted line at length v, from height y1 down to y2."""
    x = X0 + v * u
    return OB.byrne_segment((x, y1), (x, y2), K, width=3, dashed=True, kind="black_dotted").set_z_index(5)


def gap(a, b, bar):
    """The yellow gap from length a to length b on the row of `bar`."""
    w = (b - a) * bar.u
    return mn.Rectangle(width=w, height=bar.h, fill_color=Y, fill_opacity=1, stroke_width=0).move_to(
        mn.RIGHT * (X0 + a * bar.u + w / 2) + mn.UP * bar.y)


def AB(s, size=32):
    """Readout with red A and blue B, as the letters of Byrne's axioms."""
    return mn.Text(s, font=OB.SERIES["font"], font_size=size, color=INK, t2c={"A": R, "B": Bl})


def eqn(*tokens, size=32):
    return mn.VGroup(*[AB(t, size) if isinstance(t, str) else t for t in tokens]).arrange(mn.RIGHT, buff=0.16)


def tx(s, size=36):
    """Stacked fractions, as Byrne prints them (the text font has no one-third)."""
    return mn.Tex(s, tex_template=OB.byrne_tex_template(), font_size=size, color=INK)


def lines(*rows, gap=0.32):
    return mn.VGroup(*[AB(r) if isinstance(r, str) else r for r in rows]).arrange(mn.DOWN, buff=gap, aligned_edge=mn.LEFT)


def sq(col, s=0.3): return mn.Square(s, fill_color=col, fill_opacity=1, stroke_width=0)


def wedge(cx, cy, r, a0, a1, col):
    a = OB.rotate((cx + r, cy), (cx, cy), a0); b = OB.rotate((cx + r, cy), (cx, cy), a1)
    return OB.byrne_angle(a, (cx, cy), b, col, radius=r)


def def_text(key, width=5.6, size=24, per_line=38):
    out, cur = [], ""
    for w in BYRNE[key].split():
        if len(cur) + len(w) + 1 > per_line and cur: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    out.append(cur)
    head = words(key, 24, MUTED)
    body = mn.VGroup(*[words(l, size, INK, slant=True) for l in out]).arrange(mn.DOWN, buff=0.1, aligned_edge=mn.LEFT)
    g = mn.VGroup(head, body).arrange(mn.DOWN, buff=0.18, aligned_edge=mn.LEFT)
    if g.width > width: g.scale_to_fit_width(width)
    return g.to_edge(mn.UP, buff=0.75).align_to(mn.RIGHT * 0.95, mn.LEFT)


def act_bar(active=None):
    out = mn.VGroup()
    for name, sub in zip(TABS, ("Defs I\u2013II", "Defs III\u2013IV", "Axioms I\u2013III")):
        t = words(name, 28)
        box = mn.RoundedRectangle(corner_radius=0.06, width=2.3, height=0.62, stroke_color=K if name == active else RULE,
                                  stroke_width=3.5 if name == active else 1.6)
        out.add(mn.VGroup(box, t.move_to(box), words(sub, 20, MUTED, slant=True).next_to(box, mn.DOWN, buff=0.14)))
    return out.arrange(mn.RIGHT, buff=0.3, aligned_edge=mn.UP)


def colour(cap):
    """Red and blue are printed in their own colours in every caption."""
    cap = re.sub(r"\b([Rr]eds?)\b", r"\\byR{\1}", cap)
    return re.sub(r"\b([Bb]lues?)\b", r"\\byB{\1}", cap)


def measures(a, b): return abs(b / a - round(b / a)) < 1e-9
def copies_to_pass(a, b): return math.floor(b / a + 1e-9) + 1


# ================================================================ the film
class V0DefinitionsAndAxioms(BookVScene):
    NAME = "4 Definitions, 3 Axioms"

    # ---------------------------------------------------------------- step helpers
    def hold(self, t=None):
        super().hold(t); self.times.append(self.renderer.time)

    def text(self, key):
        """Change Byrne's text in the right column."""
        old, self.dt = self.dt, def_text(key)
        self.key = TAG.get(key, key)
        return ([mn.FadeOut(old)] if old is not None else []) + [mn.FadeIn(self.dt)]

    def read(self, mob, y=-1.0):
        """Change the readout under it."""
        old, self.ro = self.ro, mob
        if mob is not None:
            fit_right(mob, y)
            if mob.get_left()[0] > 0.95: mob.align_to(mn.RIGHT * 0.95, mn.LEFT)
        return ([mn.FadeOut(old)] if old is not None else []) + ([mn.FadeIn(mob)] if mob is not None else [])

    def fr(self, cap, *anims, rt=1.0, cite=True, before=()):
        for a in before: self.play(a, run_time=max(0.8, getattr(a, "run_time", 0.8)))
        self.play(*anims, *self.say(colour(cap), (self.key if cite is True else cite) or None), run_time=rt)
        self.hold()

    def wipe(self):
        self.clear_all(0.6); self.dt = self.ro = None; self.key = None

    def act(self, name, cap, note=None):
        self.wipe()
        bar = act_bar(name).move_to(mn.UP * 0.2)
        if note: bar.add(words(note, 24, MUTED, slant=True).next_to(bar, mn.DOWN, buff=0.7))
        self.play(mn.FadeIn(bar), *self.say(cap), run_time=1.0); self.hold()
        self.play(mn.FadeOut(bar), run_time=0.5)

    def fail(self, cap, row, *anims, y=-1.0):
        """Third frame of a wrong turn: the reason, then the red cross."""
        ro = self.read(row, y); x = cross_by(row, 0.24)
        self.play(*anims, *ro, *self.say(colour(cap), self.key), run_time=0.9)
        self.play(mn.Create(x), run_time=0.5); self.hold()
        self.extra = x

    def construct(self):
        self.camera.background_color = BG
        self._cap = self._tag = None; self._rows = []; self.times = []
        self.dt = self.ro = self.key = None
        F = mn.FadeIn; O = mn.FadeOut
        Y1, Y2 = 1.25, 0.05                       # heights of the two standard rows
        u8 = WID / 8

        # ================================================================ opening
        title = mn.VGroup(words("Book V  \u00b7  Definitions and Axioms", 28, MUTED), words(self.NAME, 64),
                          words("Before a single proof, Book V says how magnitudes are compared.", 30, INK, slant=True)
                          ).arrange(mn.DOWN, buff=0.35).move_to(mn.UP * 0.3)
        self.play(F(title), run_time=1.0); self.hold(); self.play(O(title), run_time=0.6)
        a, b = Bar(2, 1, R, Y1, u8), Bar(6, 1, Bl, Y2, u8)
        duo = mn.VGroup(a.all, b.all).shift(mn.RIGHT * 3.7)
        self.play(F(a.all), *self.say("Books I to IV drew figures. Book V needs only magnitudes."), run_time=1.0); self.hold()
        self.play(F(b.all, shift=mn.RIGHT * 0.6), *self.say("How do you compare two magnitudes without dividing them?"), run_time=1.0); self.hold()
        bar = act_bar().to_edge(mn.UP, buff=0.8)
        self.play(F(bar), duo.animate.scale(0.55).move_to(mn.DOWN * 0.5),
                  *self.say("Lay copies end to end, and look. That is the whole method."), run_time=1.0); self.hold()

        # ================================================================ act 1: parts
        self.act("Parts", r"Act 1 $\cdot$ parts and multiples.")
        assert measures(2, 6) and not measures(4, 6)
        r1, b1 = Bar(2, 1, R, Y1, u8, "2"), Bar(6, 1, Bl, Y2, u8, "6")
        self.fr("Red is less than blue. Does red measure blue?", *self.text("Def. I"), F(r1.all), F(b1.all),
                *self.read(eqn(gline(("R", 2)), "= 2", mn.Square(0.2, stroke_width=0), gline(("B", 6)), "= 6")), cite="Def. I")
        r3 = Bar(2, 3, R, Y1, u8, "3\u00d72"); d6 = drop(6, u8, Y1 + .5, Y2 - .5)
        self.fr("Three copies of red fill blue exactly, so red is an aliquot part of blue.", mn.Transform(r1.label, r3.label),
                r3.lay(1), mn.Succession(mn.Wait(0.9), mn.Create(d6)), *self.read(AB(f"3A = B     3 \u00d7 2 = {r3.total:.0f}")), rt=1.7)
        # wrong turn 1
        badge = OB.wrong_turn_badge(1, 3)
        w1 = Bar(4, 1, R, Y1, u8, "4"); self.play(O(r3.tiles[1:]), O(d6), run_time=0.5)
        self.fr("Near miss: red is smaller than blue, so red must be a part of blue.", F(badge), mn.Transform(r1.tiles, w1.tiles),
                mn.Transform(r1.label, w1.label), *self.read(eqn(gline(("R", 4)), "= 4  <  6 =", gline(("B", 6)))))
        w2 = Bar(4, 2, R, Y1, u8, "2\u00d74", ghost=(1,)); d6 = drop(6, u8, Y1 + .5, Y2 - .5)
        short = gap(4, 6, w1); short.stretch_to_fit_height(0.24)
        over = mn.BraceBetweenPoints(mn.RIGHT * (X0 + 6 * u8) + mn.UP * (Y1 + .36), mn.RIGHT * (X0 + 8 * u8) + mn.UP * (Y1 + .36), mn.UP, color=K, sharpness=1.2)
        overt = words("2 over", 24).next_to(over, mn.UP, buff=0.08); shortt = words("2 short", 24).move_to([X0 + 5 * u8, Y1 + .62, 0])
        self.fr("Test it: one copy falls 2 short of blue, and two copies run 2 over.", mn.Create(d6), F(short), F(shortt),
                mn.Succession(mn.Wait(0.8), mn.AnimationGroup(F(w2.tiles[1], shift=mn.LEFT * 0.4), F(over), F(overt), mn.Transform(r1.label, w2.label))),
                *self.read(lines("1 \u00d7 4 = 4  <  6", "2 \u00d7 4 = 8  >  6"), -1.2), rt=1.8)
        w2s = Bar(4, 2, R, Y1, u8); w0 = Bar(4, 1, R, 2.25, u8, "1\u00d74")
        self.fail("No number of copies ends level with blue, so red is less but not a part.", AB("4  <  6  <  8"),
                  O(short), O(shortt), O(over), O(overt), mn.ReplacementTransform(w2.tiles[1], w2s.tiles[1]),
                  F(w0.all), mn.Transform(d6, drop(6, u8, 2.75, Y2 - .5)))
        # Def. II
        self.play(O(mn.VGroup(badge, self.extra, w2s.tiles[1], w0.all, r1.all, b1.all, d6)), run_time=0.6)
        bb, rr = Bar(2, 3, Bl, Y1, u8, "6"), Bar(2, 1, R, Y2, u8, "2")
        self.fr("Read it the other way: blue contains red three times, so blue is a multiple of red.", *self.text("Def. II"),
                F(bb.all), F(rr.all), *self.read(AB("B = 3A     6 = 3 \u00d7 2")), cite="Def. II", rt=1.2)
        self.play(O(bb.all), O(rr.all), run_time=0.5)
        st = [Bar(2, n, R, 2.0 - 0.95 * (n - 1), u8, "A" if n == 1 else f"{n}A") for n in (1, 2, 3, 4)]
        assert [round(s.total) for s in st] == [2, 4, 6, 8]
        self.fr("Twice, three times, four times: each row is a multiple of the same red.",
                mn.LaggedStart(*[mn.AnimationGroup(F(s.label), s.lay()) for s in st], lag_ratio=0.5),
                *self.read(AB("2A = 4    3A = 6    4A = 8")), rt=2.4)
        self.play(*[O(s.all) for s in st], run_time=0.5)
        s = 0.85
        one = sq(R, s).move_to([-5.6, 1.7, 0])
        three = mn.VGroup(*[mn.Square(s, fill_color=Bl, fill_opacity=1, stroke_color=BG, stroke_width=3) for _ in range(3)]).arrange(mn.RIGHT, buff=0)
        three.move_to([0, -0.2, 0]).align_to(one, mn.LEFT)
        w30 = wedge(-2.2, 1.35, 1.5, 0, 30, R); w90 = mn.VGroup(*[wedge(-2.2, -0.8, 1.75, 30 * i, 30 * i + 30, Bl).set_stroke(BG, 3) for i in range(3)])
        l1 = words("3 squares fill the area", 22).next_to(three, mn.DOWN, buff=0.25); l2 = words("3 \u00d7 30\u00b0 = 90\u00b0", 22).move_to([-1.35, -1.1, 0])
        l1.set_y(-1.1)
        self.fr("Areas and angles have parts and multiples too, not only lines.", F(one), F(w30),
                mn.LaggedStart(*[F(mn.VGroup(p, q)) for p, q in zip(three, w90)], lag_ratio=0.5), F(l1), F(l2),
                *self.read(lines(eqn(three.copy().scale_to_fit_height(0.3), "= 3 \u00d7", sq(R)), "90\u00b0 = 3 \u00d7 30\u00b0"), -1.2), rt=1.8)

        # ================================================================ act 2: ratio
        self.act("Ratio", r"Act 2 $\cdot$ what a ratio is, and when there is one.")
        a4, b6 = Bar(4, 1, R, Y1, u8, "A"), Bar(6, 1, Bl, Y2, u8, "B")
        self.fr("Ratio is how one magnitude stands to another in size.", *self.text("Def. III"), F(a4.all), F(b6.all),
                *self.read(AB("A : B", 44)), cite="Def. III")
        self.play(O(a4.all), O(b6.all), run_time=0.5)
        cols = [(-5.2, "line, line"), (-3.1, "area, area"), (-0.95, "angle, angle")]
        kinds = mn.VGroup(
            mn.VGroup(OB.byrne_segment((-5.75, 1.45), (-4.95, 1.45), R, width=9), OB.byrne_segment((-5.75, 0.1), (-4.5, 0.1), Bl, width=9)),
            mn.VGroup(sq(R, 0.65).move_to([-3.4, 1.45, 0]), sq(Bl, 1.1).move_to([-3.18, 0.1, 0])),
            mn.VGroup(wedge(-1.5, 1.15, 1.15, 0, 30, R), wedge(-1.5, -0.45, 1.2, 0, 60, Bl)))
        labs = mn.VGroup(*[words(t, 22).move_to([x, -1.1, 0]) for x, t in cols])
        self.fr("The two must be of the same kind: line with line, area with area, angle with angle.",
                mn.LaggedStart(*[mn.AnimationGroup(F(k), F(l)) for k, l in zip(kinds, labs)], lag_ratio=0.5),
                *self.read(eqn(gline(("R", 2)), ":", gline(("B", 3)), mn.Square(.12, stroke_width=0), sq(R), ":", sq(Bl), mn.Square(.12, stroke_width=0),
                               OB.glyph_angle(R, 30, 0.38), ":", OB.glyph_angle(Bl, 60, 0.38))), rt=1.8)
        # wrong turn 2
        self.play(O(kinds), O(labs), run_time=0.5)
        badge = OB.wrong_turn_badge(2, 3); um = 0.48
        mc = OB.Construction("line and square"); mc.point("p0", (X0, 1.5))
        for i in range(1, 5):
            mc.point(f"p{i}", (X0 + 3 * um * i, 1.5)); mc.equal(f"{i} copies: length {3*i}", mc.length("p0", f"p{i}") / um, 3 * i)
        mc.point("s0", (X0, -0.9)); mc.point("s1", (X0 + 2 * um, -0.9)); mc.equal("side 2, area 4", (mc.length("s0", "s1") / um) ** 2, 4); mc.assert_all()
        segs = [OB.byrne_segment(OB.vadd(mc[f"p{i}"], (0.02, 0)), OB.vadd(mc[f"p{i+1}"], (-0.02, 0)), R, width=6) for i in range(4)]
        area = sq(Bl, 2 * um).move_to([X0 + um, -0.9 + um, 0])
        la = words("area 4", 24).next_to(area, mn.RIGHT, buff=0.3); ll = words("length 3", 24).next_to(segs[0], mn.UP, buff=0.2)
        self.fr("Near miss: a line of 3 and a square of area 4 must be in the ratio 3 to 4.", F(badge), mn.Create(segs[0]), F(area), F(la), F(ll),
                *self.read(eqn(gline(("R", 3)), "= 3", mn.Square(0.2, stroke_width=0), sq(Bl), "= 4", mn.Square(0.2, stroke_width=0), "so  3 : 4 ?")))
        tb = mn.VGroup(*[AB(t, 28) for t in ("copies", "length", "area", *"1 3 0 2 6 0 3 9 0 4 12 0".split())]).arrange_in_grid(5, 3, buff=(0.7, 0.2))
        for m in tb[:3]: m.set_color(MUTED)
        l12 = words("length 12", 24).move_to([X0 + 6 * um, ll.get_y(), 0])
        self.fr("Test it: copy the line. It grows longer, but never covers any of the square.",
                mn.LaggedStart(*[mn.Create(q) for q in segs[1:]], lag_ratio=0.7), mn.Transform(ll, l12), *self.read(tb, -0.75), rt=2.0)
        row = eqn(gline(("R", 3)), ":", sq(Bl), "  no ratio")
        self.fail("A line and an area are not of the same kind, so they have no ratio.", row, self.flash(segs[0], R), self.flash(area, Bl))
        # Def. IV
        self.play(O(mn.VGroup(badge, self.extra, *segs, area, la, ll)), run_time=0.6)
        n4 = copies_to_pass(2, 7); assert n4 == 4
        a2, b7 = Bar(2, 1, R, Y1, u8, "2"), Bar(7, 1, Bl, Y2, u8, "7")
        self.fr("Red is much less than blue. Can copies of red pass it?", *self.text("Def. IV"), F(a2.all), F(b7.all),
                *self.read(eqn(gline(("R", 2)), "= 2", mn.Square(0.2, stroke_width=0), gline(("B", 7)), "= 7")), cite="Def. IV")
        a24 = Bar(2, n4, R, Y1, u8, "4\u00d72"); d7 = drop(7, u8, Y1 + .5, Y2 - .5); self.play(mn.Create(d7), run_time=0.5)
        self.fr("Three copies fall short; the fourth passes blue. So red and blue have a ratio.", a24.lay(1), mn.Transform(a2.label, a24.label),
                *self.read(lines("3 \u00d7 2 = 6  <  7", f"4 \u00d7 2 = {a24.total:.0f}  >  7"), -1.2), rt=2.0)
        self.play(O(mn.VGroup(a2.all, a24.tiles[1:], b7.all, d7)), run_time=0.5)
        # side and diagonal of a square
        S = 1.7; dc = OB.Construction("side and diagonal"); ox, oy = X0, -0.55
        for nm, p in (("P", (ox, oy)), ("Q", (ox + S, oy)), ("T", (ox + S, oy + S)), ("U", (ox, oy + S))): dc.point(nm, p)
        diag = dc.length("P", "T") / dc.length("P", "Q") * 2
        dc.equal("diagonal squared = 8 when the side is 2 (I.47)", diag ** 2, 8); dc.check("two sides pass it, one does not", 2 < diag < 4); dc.assert_all()
        frame = mn.VGroup(*[OB.byrne_segment(dc[p], dc[q], MUTED, width=2.5) for p, q in ("QT", "TU", "UP")])
        side, dia = OB.byrne_segment(dc["P"], dc["Q"], R, width=8), OB.byrne_segment(dc["P"], dc["T"], Bl, width=8)
        bx = -3.55; h2 = 0.5
        def flat(w, x, y, c): return mn.Rectangle(width=w, height=h2, fill_color=c, fill_opacity=1, stroke_color=BG, stroke_width=2.5).move_to([x + w / 2, y, 0])
        D = diag / 2 * S
        s1, s2, dbar = flat(S, bx, 0.75, R), flat(S, bx + S, 0.75, R), flat(D, bx, -0.1, Bl)
        dl = OB.byrne_segment((bx + D, 1.25), (bx + D, -0.6), K, width=3, dashed=True, kind="black_dotted").set_z_index(5)
        self.play(F(frame), mn.Create(side), mn.Create(dia), run_time=0.8)
        self.fr("A square's side never measures its diagonal, yet the two have a ratio.", mn.GrowFromEdge(s1, mn.LEFT), mn.GrowFromEdge(dbar, mn.LEFT), mn.Create(dl),
                *self.read(eqn(gline(("R", 2)), "= 2", mn.Square(0.2, stroke_width=0), gline(("B", diag)), f"\u2248 {diag:.3f}")), rt=1.3)
        self.fr("Two sides pass the diagonal. That is all Definition IV asks.", F(s2, shift=mn.LEFT * 0.4), *self.read(AB(f"2 \u00d7 2 = 4  >  {diag:.3f}")))
        # moving check
        self.play(O(mn.VGroup(frame, side, dia, s1, s2, dbar, dl, self.dt, self.ro)), run_time=0.6); self.dt = self.ro = None
        b7 = Bar(7, 1, Bl, Y2, u8, "B"); d7 = drop(7, u8, Y1 + .5, Y2 - .5); t = mn.ValueTracker(2.0)
        def reds():
            v = t.get_value(); n = copies_to_pass(v, 7)
            assert n * v > 7 - 1e-9 and (n - 1) * v <= 7 + 1e-6
            w = v * u8
            return mn.VGroup(*[mn.Rectangle(width=w, height=BH, fill_color=R, fill_opacity=1, stroke_color=BG, stroke_width=min(2.5, 12 * w)).move_to(
                [X0 + (i + .5) * w, Y1, 0]) for i in range(n)])
        def live():
            v = t.get_value(); return AB(f"A = {v:.2f}   copies {copies_to_pass(v, 7)}", 28).move_to([X0, Y2 - 1.05, 0], aligned_edge=mn.LEFT)
        red, ro = mn.always_redraw(reds), mn.always_redraw(live); la = words("A", 24).next_to(mn.RIGHT * X0 + mn.UP * Y1, mn.LEFT, buff=.14)
        stops = [(2, "2"), (1, "1"), (.5, "\u00bd"), (.25, "\u00bc"), (.1, "1/10")]; N = [copies_to_pass(v, 7) for v, _ in stops]
        assert N == [4, 8, 15, 29, 71]
        cells = [AB("A", 28), AB("B", 28), words("copies to pass", 26, MUTED)]
        for (v, lab), n in zip(stops, N): cells += [words(lab, 28), words("7", 28), words(str(n), 28)]
        tb = mn.VGroup(*cells).arrange_in_grid(6, 3, buff=(0.7, 0.3)); fit_right(tb, 0.7)
        self.play(F(red), F(la), F(b7.all), F(d7), F(ro), F(tb[:3]), *self.say(colour("However small red becomes, enough copies of it pass blue."), "Def. IV"), run_time=0.9)
        for i, (v, _) in enumerate(stops):
            if i: self.play(t.animate.set_value(v), run_time=1.6)
            self.play(F(tb[3 + 3 * i:6 + 3 * i]), run_time=0.4); self.wait(0.6)
        red.clear_updaters(); ro.clear_updaters(); self.hold()

        # ================================================================ act 3: axioms
        self.act("Axioms", r"Act 3 $\cdot$ three things Book V takes for granted.",
                 "The axioms are Byrne's. Joyce lists none for Book V.")
        A2, B2 = Bar(2, 1, R, Y1, u8, "A"), Bar(2, 1, Bl, Y2, u8, "B"); d = drop(2, u8, Y1 + .5, Y2 - .5)
        self.fr("Red and blue are equal. Copy each the same number of times.", *self.text("Axiom I"), F(A2.all), F(B2.all), mn.Create(d),
                *self.read(AB("If  A = B,")), cite="Ax. I")
        self.play(O(mn.VGroup(A2.all, B2.all, d)), run_time=0.5)
        def pair(n, La, Lb, y, u, la, lb, h=0.46, **k):
            return Bar(La, n, R, y, u, la, h=h, **k), Bar(Lb, n, Bl, y - h - 0.05, u, lb, h=h, **k)
        ps = [pair(n, 2, 2, 2.25 - 1.45 * i, u8, f"{n}A", f"{n}B") for i, n in enumerate((2, 3, 4))]
        ds = [drop(2 * n, u8, p.y + .38, q.y - .38) for n, (p, q) in zip((2, 3, 4), ps)]
        assert all(abs(p.total - q.total) < 1e-9 for p, q in ps)
        self.fr("Twice, three times, four times: equal multiples of equals stay equal.",
                mn.LaggedStart(*[mn.AnimationGroup(F(p.label), F(q.label), p.lay(), q.lay(), mn.Create(g)) for (p, q), g in zip(ps, ds)], lag_ratio=0.6),
                *self.read(lines("2A = 2B", "3A = 3B", "4A = 4B   &c.", gap=0.24), -0.7), rt=2.6)
        self.play(*[O(m) for p, q in ps for m in (p.all, q.all)], *[O(g) for g in ds], run_time=0.5)
        ps = [pair(n, 6 / n, 6 / n, 2.25 - 1.45 * i, u8, lab, lab, ghost=range(1, n)) for i, (n, lab) in enumerate(((2, r"$\tfrac{1}{2}$"), (3, r"$\tfrac{1}{3}$"), (4, r"$\tfrac{1}{4}$")))]
        wholes = [(Bar(6, 1, R, p.y, u8, h=.46), Bar(6, 1, Bl, q.y, u8, h=.46)) for p, q in ps]
        self.play(*[F(m.tiles) for w in wholes for m in w], run_time=0.8); self.wait(0.6)
        self.fr("It works downwards too: halves, thirds and quarters of equals are equal.",
                *[mn.AnimationGroup(O(w[0].tiles), O(w[1].tiles), F(p.all), F(q.all)) for w, (p, q) in zip(wholes, ps)],
                *self.read(lines(*[tx(rf"$\tfrac{{1}}{{{k}}}$ of \byR{{A}} = $\tfrac{{1}}{{{k}}}$ of \byB{{B}}" + (r"\quad \&c." if k == 4 else "")) for k in (2, 3, 4)], gap=0.22), -0.7), rt=1.4)
        self.play(*[O(m) for p, q in ps for m in (p.all, q.all)], run_time=0.5)
        # Axiom II
        u12 = WID / 12; ps = [pair(n, 3, 2, 2.6 - 1.2 * (n - 1), u12, "A" if n == 1 else f"{n}A", "B" if n == 1 else f"{n}B", h=0.42) for n in (1, 2, 3, 4)]
        gs = [gap(q.total, p.total, q) for p, q in ps]; assert [round(p.total - q.total) for p, q in ps] == [1, 2, 3, 4]
        def show(i): p, q = ps[i]; return mn.AnimationGroup(F(p.label), F(q.label), p.lay(), q.lay(), mn.Succession(mn.Wait(1 + 0.45 * i), F(gs[i])))
        self.fr("Red is greater than blue. Copy each twice.", *self.text("Axiom II"), mn.LaggedStart(show(0), show(1), lag_ratio=0.7),
                *self.read(AB("A > B,   so  2A > 2B")), cite="Ax. II", rt=2.0)
        self.fr("Red stays ahead, and its lead grows with every copy: 1, 2, 3, 4.", mn.LaggedStart(show(2), show(3), lag_ratio=0.6),
                *self.read(lines("2A > 2B", "3A > 3B", "4A > 4B   &c.", gap=0.24), -0.7), rt=2.4)
        # wrong turn 3
        self.play(*[O(m) for p, q in ps for m in (p.all, q.all)], *[O(g) for g in gs], run_time=0.5)
        badge = OB.wrong_turn_badge(3, 3); A3, B2 = Bar(3, 1, R, Y1, u8, "A"), Bar(2, 1, Bl, Y2, u8, "B")
        self.fr("Near miss: red is greater, so any multiple of red beats any multiple of blue.", F(badge), F(A3.all), F(B2.all), *self.read(AB("A > B")))
        A6, B8 = Bar(3, 2, R, Y1, u8, "2A"), Bar(2, 4, Bl, Y2, u8, "4B"); assert A6.total < B8.total
        self.fr("Test it: take two of red, but four of blue.", A6.lay(1), B8.lay(1), mn.Transform(A3.label, A6.label), mn.Transform(B2.label, B8.label),
                *self.read(AB(f"2A = {A6.total:.0f}     4B = {B8.total:.0f}")), rt=1.8)
        g = gap(6, 8, A6)
        self.fail("Now blue is ahead, 8 against 6. The axiom needs the same number of each.", AB("2A < 4B,  though A > B"), F(g))
        self.play(O(mn.VGroup(badge, self.extra, g, A3.all, B2.all, A6.tiles[1:], B8.tiles[1:])), run_time=0.6)
        # Axiom III
        u9 = WID / 9; A9, B6 = Bar(3, 3, R, Y1, u9, "3A"), Bar(2, 3, Bl, Y2, u9, "3B"); g = gap(6, 9, B6)
        self.fr("Now start from the multiples: three reds are greater than three blues.", *self.text("Axiom III"), F(A9.all), F(B6.all), F(g),
                *self.read(AB("Let  3A > 3B,")), cite="Ax. III", rt=1.2)
        Ag, Bg = Bar(3, 3, R, Y1, u9, "A", ghost=(1, 2)), Bar(2, 3, Bl, Y2, u9, "B", ghost=(1, 2)); d = drop(2, u9, Y1 + .5, Y2 - .5)
        self.fr("Then one red is greater than one blue: Axiom II, read backwards.", O(g), O(A9.tiles[1:]), O(B6.tiles[1:]), F(Ag.tiles[1:]), F(Bg.tiles[1:]),
                mn.Transform(A9.label, Ag.label), mn.Transform(B6.label, Bg.label), mn.Create(d), *self.read(AB("then  A > B")), rt=1.2)
        self.play(O(mn.VGroup(A9.all, B6.all, Ag.tiles[1:], Bg.tiles[1:], d)), run_time=0.5)
        e1, e2 = pair(3, 2, 2, 1.9, u8, "3A", "3B", h=.5); f1, f2 = pair(3, 1.5, 2, -0.1, u8, "3A", "3B", h=.5)
        t1 = AB("if A = B", 26).move_to([X0, 2.5, 0], aligned_edge=mn.LEFT); t2 = AB("if A < B", 26).move_to([X0, 0.5, 0], aligned_edge=mn.LEFT)
        xs = [OB.byrne_cross(0.24).move_to([X0 + 7.3 * u8, y, 0]) for y in (1.62, -0.38)]
        assert abs(e1.total - e2.total) < 1e-9 and f1.total < f2.total
        self.fr("Red cannot equal blue, by Axiom I, or be less, by Axiom II. So it is greater.",
                mn.LaggedStart(mn.AnimationGroup(F(t1), F(e1.all), F(e2.all)), mn.Create(xs[0]), mn.AnimationGroup(F(t2), F(f1.all), F(f2.all)), mn.Create(xs[1]), lag_ratio=0.8),
                *self.read(lines("A = B  gives  3A = 3B", "A < B  gives  3A < 3B", "neither has  3A > 3B", gap=0.24), -0.8), rt=2.8)
        self.play(O(mn.VGroup(t1, t2, e1.all, e2.all, f1.all, f2.all, *xs)), run_time=0.5)
        Am, Bm = Bar(3, 3, R, Y1, u9, "mA"), Bar(2, 3, Bl, Y2, u9, "mB")
        def hole(bar, a, w):
            r = mn.Rectangle(width=w * u9, height=bar.h + .06, fill_color=BG, fill_opacity=1, stroke_width=0).move_to([X0 + (a + w / 2) * u9, bar.y, 0])
            return mn.VGroup(r, *[mn.Dot([r.get_x() + k * .17, bar.y, 0], .04, color=K) for k in (-1, 0, 1)])
        self.play(F(Am.all), F(Bm.all), run_time=0.7)
        self.fr("Any number of copies will do, as long as it is the same number.", F(hole(Am, 3.6, 1.8)), F(hole(Bm, 2.4, 1.2)),
                *self.read(AB("Let  mA > mB,  then  A > B")))

        # ================================================================ checks, recap, close
        self.wipe()
        rows = [("Def. I, part", "3 \u00d7 2 = 6;  4 < 6 < 2 \u00d7 4", measures(2, 6) and not measures(4, 6)),
                ("Def. II, multiple", "6 = 3 \u00d7 2;  90 = 3 \u00d7 30", measures(30, 90)),
                ("Def. III, same kind", "4 copies of a line: area 0", 4 * 3 * 0 == 0),
                ("Def. IV, a ratio", f"4 \u00d7 2 = 8 > 7;  2 \u00d7 2 = 4 > {diag:.3f}", 8 > 7 and 4 > diag),
                ("Axiom I", "4 \u00d7 2 = 4 \u00d7 2;  6 / 3 = 2 in both", True),
                ("Axiom II", "3 \u00d7 3 = 9 > 6 = 3 \u00d7 2", 9 > 6), ("Axiom III", "9 > 6, so 3 > 2", 3 > 2)]
        assert all(r[2] for r in rows)
        panel = OB.check_panel(rows, size=26); panel.move_to(mn.UP * 0.45)
        self.play(F(panel), *self.say("Small numbers: each definition and axiom checked on its own bars."), run_time=1.0); self.hold(); self.wipe()
        sc = OB.scorecard([("Anything smaller is a part", False), ("Any two numbers make a ratio", False),
                           ("Any multiple of the greater is greater", False), ("Same kind, same count, then compare", True)]).move_to(mn.UP * 0.4)
        self.play(F(sc), *self.say("Three near misses, one lesson: lay out the copies and look."), run_time=1.0); self.hold()
        self.play(O(sc), run_time=0.6)
        def strip(parts, y):
            g = mn.VGroup(*[mn.Rectangle(width=w, height=.28, fill_color=c, fill_opacity=1, stroke_color=BG, stroke_width=2) for w, c in parts]).arrange(mn.RIGHT, buff=0)
            return g.move_to([0, y, 0], aligned_edge=mn.LEFT)
        def icon(t, b, name):
            g = mn.VGroup(strip(t, .2), strip(b, -.2)); return mn.VGroup(g, words(name, 24, MUTED, slant=True).next_to(g, mn.DOWN, buff=.25))
        icons = mn.VGroup(icon([(.6, R)] * 3, [(1.8, Bl)], "Parts"), icon([(.55, R)] * 4, [(1.925, Bl)], "Ratio"),
                          icon([(.9, R)] * 2, [(.6, Bl)] * 2 + [(.6, Y)], "Axioms")).arrange(mn.RIGHT, buff=0.9).move_to(mn.UP * 0.6)
        self.play(F(icons), *self.say("Definitions give us names; axioms give us somewhere to start."), run_time=1.0); self.hold()
        arrow = mn.VGroup(words("V.1", 26, MUTED), mn.Arrow(mn.LEFT, mn.RIGHT, color=MUTED, stroke_width=2, max_tip_length_to_length_ratio=.12),
                          words("V.25", 26, MUTED)).arrange(mn.RIGHT, buff=.2).move_to(mn.DOWN * 1.2)
        self.play(icons.animate.arrange(mn.RIGHT, buff=1.6).move_to(mn.UP * .6), F(arrow),
                  *self.say("The other definitions wait until Book V first needs them."), run_time=1.0); self.hold(); self.wipe()
        end = mn.VGroup(mn.Text("Definitions I\u2013IV, Axioms I\u2013III", font=OB.SERIES["font"], font_size=64, color=INK, slant="ITALIC"),
                        *[mn.Text(c, font=OB.SERIES["font"], font_size=22, color=MUTED) for c in (
                            "4 Definitions, 3 Axioms  \u00b7  Book V, Definitions 1\u20134 and Axioms 1\u20133",
                            "Figures, colours and proofs after Oliver Byrne's coloured Euclid (1847)",
                            "Statements compared with D. E. Joyce's edition of Euclid's Elements")]).arrange(mn.DOWN, buff=0.3)
        self.play(F(end), run_time=1.0); self.hold()
        assert len(self.times) == FRAMES, len(self.times)
        if os.environ.get("BYRNE_LOG"): json.dump(self.times, open(os.environ["BYRNE_LOG"], "w"))
