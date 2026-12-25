"""Euclid Book VI, Definitions 1-4, on Oliver_Byrne_theme.py.
Plays the storyboard "Euclid Book VI Definitions Byrne storyboard" (43 frames, 5 s hold on each), on the lines of the
Book III film "III.0a The 12 Definitions". Every wrong turn takes at least three frames: idea, test, why it fails.
Numbers come from verify_VI0.py (exact, sympy); every figure is also recorded and measured as it is drawn.

Render:  BYRNE_LOG=times.json manim -qh VI0_definitions.py VI0TheFourDefinitions -o "VI.0a The 4 Definitions"
Preview: BYRNE_LOG=times.json BYRNE_PREVIEW=1 manim -ql VI0_definitions.py VI0TheFourDefinitions
"""
import json, os, re
import numpy as np
import manim as mn
import Oliver_Byrne_theme as OB
from book6_common import BookVIScene, fit_right, cross_by, words, gline, K, Y, R, Bl, INK, MUTED, BG
from verify_VI0 import N, TRI, TRI2, PAR, PAR2, SQ, RC, SQ5, RH, YT, BP, KT, RP

OB.series_config()            # module level: 1080p, 60 fps, page white
RULE, PALE, OCHRE = OB.BYRNE_RULE, "#E6DCC6", "#8F6600"
FRAMES = 43
BYRNE = {
    "Def. 1": "Rectilinear figures are said to be similar, when they have their several angles equal, each to each, "
              "and the sides about the equal angles proportional.",
    "Def. 2": "Two sides of one figure are said to be reciprocally proportional to two sides of another figure when one "
              "of the sides of the first is to the second, as the remaining side of the second is to the remaining side of the first.",
    "Def. 3": "A straight line is said to be cut in extreme and mean ratio, when the whole is to the greater segment, "
              "as the greater segment is to the less.",
    "Def. 4": "The altitude of any figure is the straight line drawn from its vertex perpendicular to its base, or the base produced.",
}
TABS = ("Similar", "Reciprocal", "Mean ratio", "Altitude")
G, LS = N["g"], N["l"]
f2 = lambda x: f"{x:.2f}\u00b0"
F, O = mn.FadeIn, mn.FadeOut
SP = lambda w=0.12: mn.Square(w, stroke_width=0, fill_opacity=0)


# ================================================================ figures in unit coordinates, recorded and measured
class Sheet:
    """Maps unit coordinates to the figure column (or to any box)."""
    def __init__(self, x0, x1, y0, y1, box=(-6.35, 0.35, -1.75, 2.65)):
        self.U = min((box[1] - box[0]) / (x1 - x0), (box[3] - box[2]) / (y1 - y0))
        self.ox = (box[0] + box[1]) / 2 - self.U * (x0 + x1) / 2
        self.oy = (box[2] + box[3]) / 2 - self.U * (y0 + y1) / 2

    def __call__(self, x, y): return (self.ox + self.U * float(x), self.oy + self.U * float(y))
    def v(self, x, y): return np.array([*self(x, y), 0.0])
    def seg(self, p, q, c=K, w=8, dash=False):
        return OB.byrne_segment(self(*p), self(*q), c, width=w, dashed=dash, kind="outline" if w >= 4 else "black_dotted")
    def num(self, p, t, c=INK, dx=0.0, dy=0.0, size=26): return words(str(t), size, c).move_to(self.v(*p) + np.array([dx, dy, 0]))
    def square(self, v, sx, sy, s=0.24, c=K):
        x, y, _ = self.v(*v)
        return mn.VMobject(stroke_color=c, stroke_width=3).set_points_as_corners([[x + sx * s, y, 0], [x + sx * s, y + sy * s, 0], [x, y + sy * s, 0]])


class Poly:
    """A straight-sided figure; its sides and angles are measured on the drawn points and must match `sides`."""
    def __init__(self, sh, pts, sides=None, at=(0, 0)):
        self.sh, self.P = sh, [(float(x) + at[0], float(y) + at[1]) for x, y in pts]
        self.con = con = OB.Construction("figure")
        for i, p in enumerate(self.P): con.point(f"p{i}", sh(*p))
        n = self.n = len(self.P)
        for i in range(n):
            con.join(f"p{i}", f"p{(i + 1) % n}")
            if sides: con.equal(f"side {i} = {sides[i]}", self.length(i), sides[i])
        con.assert_all()
        self.c = np.mean([sh.v(*p) for p in self.P], axis=0)

    def length(self, i): return self.con.length(f"p{i}", f"p{(i + 1) % self.n}") / self.sh.U
    def angle(self, i): return self.con.angle(f"p{i - 1 if i else self.n - 1}", f"p{i}", f"p{(i + 1) % self.n}")
    def fill(self, c, op=1.0): return OB.byrne_polygon([self.sh(*p) for p in self.P], c, op)
    def outline(self, w=6):
        return mn.Polygon(*[self.sh.v(*p) for p in self.P], stroke_color=K, stroke_width=w, fill_opacity=0).set_z_index(3)
    def side(self, i, c, dash=False, w=9, rev=False):
        a, b = self.P[i], self.P[(i + 1) % self.n]
        return self.sh.seg(*((b, a) if rev else (a, b)), c, w, dash).set_z_index(4)
    def wedge(self, i, c, r): return OB.byrne_angle(self.sh(*self.P[i - 1]), self.sh(*self.P[i]), self.sh(*self.P[(i + 1) % self.n]), c, radius=r)
    def label(self, i, c=INK, d=0.32, size=26):
        a, b = self.sh.v(*self.P[i]), self.sh.v(*self.P[(i + 1) % self.n]); m = (a + b) / 2
        nrm = np.array([-(b - a)[1], (b - a)[0], 0]); nrm /= np.linalg.norm(nrm)
        if np.dot(nrm, m - self.c) < 0: nrm = -nrm
        L = self.length(i); return words(f"{L:.0f}" if abs(L - round(L)) < 1e-6 else f"{L:.2f}", size, c).move_to(m + d * nrm)


# ================================================================ text column
def def_text(key, width=5.6, size=24, per_line=38):
    out, cur = [], ""
    for w in BYRNE[key].split():
        if len(cur) + len(w) + 1 > per_line and cur: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    out.append(cur)
    ls = [mn.Text(l, font=OB.SERIES["font"], font_size=size, color=INK, slant="ITALIC", disable_ligatures=True) for l in out]
    body = mn.VGroup(*ls).arrange(mn.DOWN, buff=0.1, aligned_edge=mn.LEFT)
    g = mn.VGroup(words(key, 24, MUTED), body).arrange(mn.DOWN, buff=0.18, aligned_edge=mn.LEFT)
    if g.width > width: g.scale_to_fit_width(width)
    g.chars = [c for l, t in zip(ls, out) for c, ch in zip(l, t if len(l) == len(t) else t.replace(" ", "")) if ch != " "]; g.string = "".join(out).replace(" ", "")
    assert len(g.chars) == len(g.string), (len(g.chars), len(g.string))
    return g.to_edge(mn.UP, buff=0.75).align_to(mn.RIGHT * 0.95, mn.LEFT)


def eqn(*tokens, size=30):
    return mn.VGroup(*[words(t, size) if isinstance(t, str) else t for t in tokens]).arrange(mn.RIGHT, buff=0.14)
def lines(*rows, gap=0.32):
    return mn.VGroup(*[words(r, 30) if isinstance(r, str) else r for r in rows]).arrange(mn.DOWN, buff=gap, aligned_edge=mn.LEFT)
def L_(c, n=2.4, dash=False): return gline((c, n, dash))
def A_(c, deg): return OB.glyph_angle(c, deg, 0.36)
def S_(c, w=0.3, h=0.3): return mn.Rectangle(width=w, height=h, fill_color=c, fill_opacity=1, stroke_width=0)


def act_bar(active=None):
    out = mn.VGroup()
    for i, name in enumerate(TABS):
        box = mn.RoundedRectangle(corner_radius=0.06, width=2.3, height=0.62, stroke_color=K if name == active else RULE,
                                  stroke_width=3.5 if name == active else 1.6)
        t = words(name, 28).move_to(box); t.shift(mn.UP * (box.get_center()[1] - t[0].get_center()[1]))      # capitals level
        out.add(mn.VGroup(box, t, words(f"Def. {i + 1}", 20, MUTED, slant=True).next_to(box, mn.DOWN, buff=0.14)))
    return out.arrange(mn.RIGHT, buff=0.3, aligned_edge=mn.UP)


def colour(cap):
    cap = re.sub(r"\b([Rr]ed)\b", r"\\byR{\1}", cap); cap = re.sub(r"\b([Bb]lue)\b", r"\\byB{\1}", cap)
    return re.sub(r"\b([Yy]ellow)\b", r"\\byYt{\1}", cap)


# ================================================================ the film
class VI0TheFourDefinitions(BookVIScene):
    NAME = "The 4 Definitions"

    def hold(self, t=None):
        super().hold(t); self.times.append(self.renderer.time)

    def text(self, key):
        old, self.dt = self.dt, def_text(key); self.key, self.lit = key, False
        return ([O(old)] if old is not None else []) + [F(self.dt)]

    def light(self, *phrases):
        """Byrne's words under discussion stay dark; the rest of the definition fades."""
        keep = set()
        for ph in phrases:
            s = ph.replace(" ", ""); i = self.dt.string.index(s); keep |= set(range(i, i + len(s)))
        self.lit = True
        return [mn.VGroup(*[c for i, c in enumerate(self.dt.chars) if i not in keep]).animate.set_opacity(0.28),
                mn.VGroup(*[self.dt.chars[i] for i in sorted(keep)]).animate.set_opacity(1)]

    def read(self, mob, y=-1.0):
        old, self.ro = self.ro, mob
        if mob is not None:
            fit_right(mob, y)
            if mob.get_left()[0] > 0.95: mob.align_to(mn.RIGHT * 0.95, mn.LEFT)
        return ([O(old)] if old is not None else []) + ([F(mob)] if mob is not None else [])

    def fr(self, cap, *anims, rt=1.0, cite=None, light=(), keep=False):
        extra = self.light(*light) if light else []
        if not light and self.lit and not keep:
            extra = [mn.VGroup(*self.dt.chars).animate.set_opacity(1)]; self.lit = False
        self.play(*anims, *extra, *self.say(colour(cap), cite or self.key), run_time=rt); self.hold()

    def fail(self, cap, row, *anims, y=-1.0, light=()):
        ro = self.read(row, y); x = cross_by(row, 0.24); extra = self.light(*light) if light else []
        self.play(*anims, *ro, *extra, *self.say(colour(cap), self.key), run_time=1.0)
        self.play(mn.Create(x), run_time=0.5); self.hold(); self.extra = x

    def wipe(self):
        self.clear_all(0.6); self.dt = self.ro = self.key = None; self.lit = False

    def act(self, name, cap):
        self.wipe(); bar = act_bar(name).move_to(mn.UP * 0.2)
        self.play(F(bar), *self.say(cap), run_time=1.0); self.hold(); self.play(O(bar), run_time=0.5)

    def off(self, *m, rt=0.5): self.play(O(mn.VGroup(*m)), run_time=rt)

    def construct(self):
        self.camera.background_color = BG
        self._cap = self._tag = None; self._rows = []; self.times = []
        self.dt = self.ro = self.key = None; self.lit = False
        lag = lambda *a, r=0.5: mn.LaggedStart(*a, lag_ratio=r)

        # ================================================================ opening
        title = mn.VGroup(words("Book VI  \u00b7  Definitions", 28, MUTED), words(self.NAME, 64),
                          words("Before a single proof, Book VI names the shapes and ratios it will use.", 30, INK, slant=True)
                          ).arrange(mn.DOWN, buff=0.35).move_to(mn.UP * 0.3)
        self.play(F(title), run_time=1.0); self.hold(); self.play(O(title), run_time=0.6)
        wide = Sheet(-.6, 21, -.6, 8.6, box=(-5, 5, -1.7, 2.7)); t1, t2 = Poly(wide, TRI, (6, 5, 5)), Poly(wide, TRI2, (12, 10, 10), at=(8, 0))
        a, b = t1.fill(Bl), t2.fill(Bl); home = a.get_center(); a.move_to(mn.UP * 0.4)
        self.play(F(a), *self.say("Book V compared sizes. Book VI compares shapes."), run_time=1.0); self.hold()
        self.play(a.animate.move_to(home), run_time=0.8)
        self.play(mn.GrowFromPoint(b, b.get_corner(mn.DL)), *self.say("When do two figures have the same shape?"), run_time=1.0); self.hold()
        self.play(F(act_bar().to_edge(mn.UP, buff=0.8)), mn.VGroup(a, b).animate.scale(0.45).move_to(mn.DOWN * 0.7),
                  *self.say("Four acts, four names: one definition to each act."), run_time=1.0); self.hold()

        # ================================================================ act 1: similar
        self.act("Similar", r"Act 1 $\cdot$ figures of the same shape.")
        sh = Sheet(-1, 21, -1.2, 9); t1, t2 = Poly(sh, TRI, (6, 5, 5)), Poly(sh, TRI2, (12, 10, 10), at=(8, 0))
        for i, d in ((0, N["base"]), (1, N["base"]), (2, N["apex"])):
            for t in (t1, t2): assert abs(t.angle(i) - d) < 1e-6
        a, b = t1.fill(Bl), t2.fill(Bl)
        self.fr("Similar figures pass two tests: equal angles, and proportional sides.", *self.text("Def. 1"), F(a), F(b),
                *self.read(eqn(mn.Triangle(fill_color=Bl, fill_opacity=1, stroke_width=0).scale(.18), "similar to",
                               mn.Triangle(fill_color=Bl, fill_opacity=1, stroke_width=0).scale(.32))))
        def tri_angles(): return [(t1.wedge(i, c, .34), t2.wedge(i, c, .68)) for i, c in ((0, Y), (1, Y), (2, R))]
        ws = tri_angles()
        self.fr("First test: the angles are equal, each to each.", lag(*[lag(F(p), F(q)) for p, q in ws], r=.6),
                *self.read(lines(eqn(A_(Y, 53), f"= {f2(N['base'])}, in both"), eqn(A_(R, 74), f"= {f2(N['apex'])}, in both"))),
                rt=2.0, light=("several angles equal, each to each",))
        s1, s2, s3, s4 = t1.side(2, R, rev=True), t1.side(0, K), t2.side(2, R, True, rev=True), t2.side(0, K, True)
        ls = [t1.label(2, R), t1.label(0), t2.label(2, R), t2.label(0)]
        self.fr("Second test: the sides about each equal angle are in the same ratio.", a.animate.set_opacity(.22), b.animate.set_opacity(.22),
                O(mn.VGroup(*ws[1], *ws[2])), lag(*[mn.AnimationGroup(mn.Create(s), F(l)) for s, l in zip((s1, s2, s3, s4), ls)]),
                *self.read(lines(eqn(L_("R", 2), ":", L_("K", 2.4), "=", L_("R", 4, True), ":", L_("K", 4.8, True)), "5 : 6 = 10 : 12")),
                rt=2.2, light=("the sides about the equal angles proportional",))
        self.off(a, b, *ws[0], s1, s2, s3, s4, *ls)
        shp = Sheet(-1.2, 24, -1.6, 9); p1, p2 = Poly(shp, PAR, (4, 5, 4, 5)), Poly(shp, PAR2, (8, 10, 8, 10), at=(9, 0))
        assert all(abs(p1.angle(i) - p2.angle(i)) < 1e-6 for i in range(4)) and abs(p1.angle(0) - N["pa"]) < 1e-6
        parts = [p1.fill(R), p2.fill(R), p1.wedge(0, Y, .36), p2.wedge(0, Y, .72), p1.side(0, K), p1.side(3, Bl, rev=True), p2.side(0, K, True),
                 p2.side(3, Bl, True, rev=True), p1.label(0), p1.label(3, Bl), p2.label(0), p2.label(3, Bl)]
        self.fr("It works for any straight-sided figure: these parallelograms are similar too.", F(parts[0]), F(parts[1]),
                mn.Succession(mn.Wait(.6), mn.AnimationGroup(*[F(m) for m in parts[2:]])),
                *self.read(lines(eqn(L_("K", 2), ":", L_("B", 2.5), "=", L_("K", 4, True), ":", L_("B", 5, True)), "4 : 5 = 8 : 10")), rt=1.8)
        # wrong turn 1
        self.off(*parts)
        badge = OB.wrong_turn_badge(1, 3); w = Sheet(-1, 16, -1.4, 6)
        q1, q2 = Poly(w, SQ, (4,) * 4), Poly(w, RC, (8, 4, 8, 4), at=(6.5, 0))
        assert all(abs(q.angle(i) - 90) < 1e-6 for q in (q1, q2) for i in range(4))
        o1, o2 = q1.outline(), q2.outline(); g1 = [q1.wedge(i, Y, .36) for i in range(4)]; g2 = [q2.wedge(i, Y, .36) for i in range(4)]
        self.fr("The idea: equal angles are enough to make two figures similar.", F(badge), mn.Create(o1), mn.Create(o2), lag(*[F(m) for m in g1 + g2], r=.2),
                *self.read(eqn(OB.byrne_angle((1, 0), (0, 0), (0, 1), Y, radius=.36), "= 90\u00b0, in all eight corners")), rt=1.6)
        l1 = [q1.label(0), q1.label(3), q2.label(0), q2.label(3)]
        self.fr("The test: compare the sides about a right angle in each figure.", lag(*[F(m) for m in l1]),
                *self.read(lines("4 : 4 = 1", "8 : 4 = 2")), rt=1.4)
        self.fail("It fails: the sides are not proportional. A square is not a long rectangle.", words("4 : 4  \u2260  8 : 4", 32),
                  light=("the sides about the equal angles proportional",))
        q3, q4 = Poly(w, SQ5, (5,) * 4), Poly(w, RH, (5,) * 4, at=(7, 0)); assert abs(q4.angle(0) - N["rh"]) < 1e-6
        l2 = [q3.label(0), q3.label(3), q4.label(0), q4.label(3)]
        self.play(O(self.extra), run_time=.4)
        self.fail(rf"Proportional sides alone fail too: every side is 5, but 90$^\circ$ is not {N['rh']:.2f}$^\circ$.",
                  lines("5 : 5 = 5 : 5", eqn(OB.byrne_angle((1, 0), (0, 0), (0, 1), Y, radius=.36), f"= 90\u00b0  \u2260  {f2(N['rh'])} =", A_(Bl, 53))),
                  mn.Transform(o1, q3.outline()), mn.Transform(o2, q4.outline()), *[mn.Transform(m, q3.wedge(i, Y, .36)) for i, m in enumerate(g1)],
                  *[mn.Transform(m, q4.wedge(i, Bl if i % 2 == 0 else R, .42)) for i, m in enumerate(g2)], *[mn.Transform(m, n) for m, n in zip(l1, l2)],
                  light=("several angles equal, each to each",))
        self.off(badge, self.extra, o1, o2, *g1, *g2, *l1)
        a, b, ws = t1.fill(Bl), t2.fill(Bl), tri_angles()
        self.fr("Triangles are special: there, either test on its own brings the other with it.", F(a), F(b), *[F(m) for p in ws for m in p],
                *self.read(lines("the angles give the sides:  VI.4", "the sides give the angles:  VI.5")), cite="VI.4, VI.5")

        # ================================================================ act 2: reciprocal
        self.act("Reciprocal", r"Act 2 $\cdot$ when one side gains what the other gives up.")
        u = Sheet(-1, 12.4, -1.6, 5)
        def rect(x, wd, ht): return Poly(u, [(0, 0), (wd, 0), (wd, ht), (0, ht)], (wd, ht, wd, ht), at=(x, 0))
        def dress(p, cw, ch):
            tint = {Y: OCHRE}
            return mn.VGroup(p.fill(PALE), p.outline(2.5), p.side(0, cw, w=10), p.side(3, ch, w=10, rev=True), p.label(0, tint.get(cw, cw)), p.label(3, tint.get(ch, ch)))
        A, B = rect(0, 6, 2), rect(8, 4, 3); da, db = dress(A, R, Y), dress(B, Bl, K)
        self.fr("Two sides of one figure, two sides of another: red, yellow and blue, black.", *self.text("Def. 2"), F(da), F(db),
                *self.read(lines(eqn("first:", L_("R", 3), "= 6", SP(), L_("Y", 1), "= 2"), eqn("second:", L_("B", 2), "= 4", SP(), L_("K", 1.5), "= 3")), -1.2))
        gl = [L_("R", 3), L_("B", 2), L_("K", 1.5), L_("Y", 1)]; row = eqn(gl[0], ":", gl[1], "=", gl[2], ":", gl[3]); nums = words("6 : 4 = 3 : 2", 30)
        both = lines(row, nums); old = self.ro; self.read(both, -1.2)
        self.play(O(old), run_time=.4)
        fly = [mn.TransformFromCopy(m, g) for m, g in zip((da[2], db[2], db[3], da[3]), gl)]
        self.fr("First is to second, as second is to first: the order turns round.", mn.LaggedStart(*fly, lag_ratio=.45),
                mn.Succession(mn.Wait(1.6), mn.AnimationGroup(F(row[1]), F(row[3]), F(row[5]), F(nums))), rt=2.4,
                light=("one of the sides of the first is to the second", "as the remaining side of the second is to the remaining side of the first"))
        assert 6 * 3 != 0 and abs((A.length(0) / B.length(0)) - (B.length(3) / A.length(3))) < 1e-6
        # wrong turn 2
        badge = OB.wrong_turn_badge(2, 3); C = rect(8, 3, 1); dc = dress(C, Bl, K)
        gl = [L_("R", 3), L_("B", 1.5), L_("Y", 1), L_("K", .5)]; row = eqn(gl[0], ":", gl[1], "=", gl[2], ":", gl[3]); n1 = words("6 : 3 = 2 : 1", 30)
        self.fr("The idea: reciprocal just means proportional, in the same order both times.", F(badge), mn.Transform(db, dc), *self.read(lines(row, n1), -1.2))
        assert abs(A.length(0) / C.length(0) - 2) < 1e-6 and abs(C.length(3) / A.length(3) - .5) < 1e-6
        x3, x4 = gl[2].get_center(), gl[3].get_center()
        self.play(O(n1), gl[2].animate(path_arc=2.2).move_to(x4), gl[3].animate(path_arc=2.2).move_to(x3), run_time=1.0)
        self.fr("The test: put them in the order of Def. 2, and the ratios are 2 and one half.",
                *self.read(lines(eqn(L_("R", 3), ":", L_("B", 1.5), "= 6 : 3 = 2"), eqn(L_("K", .5), ":", L_("Y", 1), "= 1 : 2 = \u00bd")), -1.2))
        D = rect(8, 3, 4); assert abs(A.length(0) / D.length(0) - D.length(3) / A.length(3)) < 1e-6
        dash = mn.DashedVMobject(mn.Polygon(*[u.v(*p) for p in D.P], stroke_color=K, stroke_width=4), num_dashes=36); l4 = D.label(1)
        good = eqn("6 : 3 = 4 : 2", SP(), OB.byrne_tick(.18)); bad = words("6 : 3  \u2260  1 : 2", 30); grp = lines(good, bad); self_ro = self.read(grp, -1.2)
        x = cross_by(bad, .2)
        self.play(*self_ro, mn.Create(dash), F(l4), *self.say("It fails: beside a side of 3, the other side must be 4, not 1.", "Def. 2"), run_time=1.2)
        self.play(mn.Create(x), run_time=.5); self.hold()
        self.off(badge, x, dash, l4)
        grid = mn.VGroup(*[mn.Line(u.v(x0 + i, 0), u.v(x0 + i, h)) for x0, wd, h in ((0, 6, 2), (8, 4, 3)) for i in range(1, wd)],
                         *[mn.Line(u.v(x0, j), u.v(x0 + wd, j)) for x0, wd, h in ((0, 6, 2), (8, 4, 3)) for j in range(1, h)]).set_stroke(K, 2)
        self.play(mn.Transform(db, dress(B, Bl, K)), run_time=.8)
        self.fr("With equal angles, reciprocal sides mean equal areas.", mn.Create(grid), *self.read(words("6 \u00d7 2 = 12 = 4 \u00d7 3", 32), -1.2), cite="VI.14", rt=1.4)

        # ================================================================ act 3: mean ratio
        self.act("Mean ratio", r"Act 3 $\cdot$ one line, one cut, one ratio used twice.")
        ln = Sheet(0, 10, -3, 3, box=(-6.1, 0.1, -1.4, 2.4)); con = OB.Construction("cut")
        for nm, p in (("A", (0, 0)), ("C", (G, 0)), ("B", (10, 0))): con.point(nm, ln(*p))
        ac, cb, ab = con.length("A", "C"), con.length("C", "B"), con.length("A", "B")
        con.equal("whole : greater = greater : less", ab / ac, ac / cb); con.equal("ratio", ab / ac, N["phi"]); con.assert_all()
        whole, red, yel = ln.seg((0, 1), (10, 1), K, 12), ln.seg((0, -.6), (G, -.6), R, 12), ln.seg((G, -.6), (10, -.6), Y, 12)
        cut = ln.seg((G, 1), (G, -1.1), K, 3, True).set_z_index(5)
        t10, tg, tl = ln.num((5, 1), 10, dy=.36), ln.num((G / 2, -.6), "6.180", R, dy=-.38), ln.num((5 + G / 2, -.6), "3.820", OCHRE, dy=-.38)
        self.fr("The whole is to the greater part, as the greater part is to the less.", *self.text("Def. 3"), mn.Create(whole), F(t10),
                mn.Succession(mn.Wait(.8), mn.AnimationGroup(mn.Create(cut), F(red), F(yel), F(tg), F(tl))),
                *self.read(eqn(L_("K", 5), ":", L_("R", 3.09), "=", L_("R", 3.09), ":", L_("Y", 1.91))), rt=2.0)
        st = lambda y, a, c: ln.seg((0, y), (a, y), c, 14)
        keep = [m.copy() for m in (whole, red, yel, t10, tg, tl)]
        d1, d2 = ln.seg((10, 2), (G, .1), K, 3, True), ln.seg((G, .1), (LS, -1.8), K, 3, True)
        v1, v2 = ln.num(((10 + G) / 2, 1.05), "\u00f7 1.618", MUTED, dx=.8, dy=-.1, size=22), ln.num(((G + LS) / 2, -.85), "\u00f7 1.618", MUTED, dx=.8, dy=-.1, size=22)
        self.fr("Whole, greater, less: each step down is the same ratio, about 1.618.", O(cut), mn.Transform(whole, st(2, 10, K)), mn.Transform(red, st(.1, G, R)),
                mn.Transform(yel, st(-1.8, LS, Y)), t10.animate.move_to(ln.v(5, 2) + mn.UP * .36), tg.animate.move_to(ln.v(G / 2, .1) + mn.UP * .36), tl.animate.move_to(ln.v(LS / 2, -1.8) + mn.UP * .36),
                mn.Succession(mn.Wait(1.0), mn.AnimationGroup(mn.Create(d1), F(v1))), mn.Succession(mn.Wait(1.7), mn.AnimationGroup(mn.Create(d2), F(v2))),
                *self.read(lines("10 : 6.180 = 6.180 : 3.820", "about 1.618, both times")), rt=2.6)
        cut = ln.seg((G, 1), (G, -1.1), K, 3, True).set_z_index(5)
        self.play(O(mn.VGroup(d1, d2, v1, v2)), *[mn.Transform(m, k) for m, k in zip((whole, red, yel, t10, tg, tl), keep)], mn.Create(cut), run_time=1.0)
        self.play(*self.read(lines(eqn("extremes:", L_("K", 5), "and", L_("Y", 1.91)), eqn("mean:", L_("R", 3.09), "twice"))), *self.light("extreme and mean ratio"),
                  *self.say("The whole and the less are the extremes; the greater is the mean between them.", "Def. 3"), run_time=1.0)
        self.play(self.flash(whole, K), self.flash(yel, Y), run_time=.8); self.play(self.flash(red, R), run_time=.6); self.play(self.flash(red, R), run_time=.6); self.hold()
        # moving check
        self.play(O(mn.VGroup(red, yel, cut, tg, tl)), O(self.dt), O(self.ro), run_time=.6); self.dt = self.ro = None; self.lit = False
        t = mn.ValueTracker(5.0)
        def parts():
            x = t.get_value(); assert 0 < x < 10
            return mn.VGroup(ln.seg((0, -.6), (x, -.6), R, 12), ln.seg((x, -.6), (10, -.6), Y, 12), mn.Line(ln.v(x, 1), ln.v(x, -1.1), color=K, stroke_width=3).set_z_index(5))
        def live():
            x = t.get_value()
            return mn.VGroup(ln.num((x / 2, -.6), f"{x:.3f}", R, dy=-.38), ln.num((5 + x / 2, -.6), f"{10 - x:.3f}", OCHRE, dy=-.38))
        pa, lv = mn.always_redraw(parts), mn.always_redraw(live)
        head = [L_("R", 2.4), eqn(L_("K", 3), ":", L_("R", 1.9)), eqn(L_("R", 1.9), ":", L_("Y", 1.2))]; cells = list(head)
        for i, (x, p, q) in enumerate(N["stops"]):
            assert abs(p - 10 / x) < 1e-9 and abs(q - x / (10 - x)) < 1e-9 and (abs(p - q) < 1e-9) == (i == 3)
            cells += [words(f"{v:.3f}", 28) for v in (x, p, q)]
        tb = mn.VGroup(*cells).arrange_in_grid(6, 3, buff=(.7, .32)); fit_right(tb, .7)
        self.play(F(pa), F(lv), F(tb[:3]), *self.say("Slide the cut along: the two ratios agree at one place only.", "Def. 3"), run_time=1.0)
        for i, (x, _, _) in enumerate(N["stops"]):
            if i: self.play(t.animate.set_value(x), run_time=1.6)
            self.play(F(tb[3 + 3 * i:6 + 3 * i]), run_time=.4); self.wait(.6)
        self.play(t.animate.set_value(G), mn.Create(mn.SurroundingRectangle(tb[12:15], color=K, stroke_width=3, buff=.14)), run_time=1.2)
        pa.clear_updaters(); lv.clear_updaters(); self.hold()
        # II.11
        box = [m for m in self.mobjects if isinstance(m, mn.SurroundingRectangle)]
        self.play(O(tb), *[O(m) for m in box], O(pa), O(lv), O(whole), O(t10), run_time=.6)
        sq = Sheet(-.4, 19.6, -1.6, 7); s, r = Poly(sq, [(0, 0), (G, 0), (G, G), (0, G)], (G,) * 4), Poly(sq, [(0, 0), (10, 0), (10, LS), (0, LS)], (10, LS, 10, LS), at=(7.4, 0))
        assert abs(s.length(0) ** 2 - r.length(0) * r.length(1)) < 1e-6 and abs(s.length(0) ** 2 - N["g2"]) < 1e-6
        fs, frr, base, lr = s.fill(R), r.fill(Y), r.side(0, K, w=9), ln.seg((0, 0), (1, 0), R)
        self.play(*self.text("Def. 3"), mn.Create(s.side(0, R, w=6)), mn.Create(base), run_time=.8)
        self.fr("You have met this cut before: the red square equals the yellow rectangle.", mn.GrowFromEdge(fs, mn.DOWN), mn.GrowFromEdge(frr, mn.DOWN),
                F(sq.num((G / 2, 0), "6.180", R, dy=-.36)), F(sq.num((12.4, 0), 10, dy=-.36)), F(sq.num((17.4, LS / 2), "3.820", OCHRE, dx=.46, size=24)),
                *self.read(lines(eqn(S_(R), "=", S_(Y, .46, .2)), "both about 38.197")), cite="II.11", rt=1.4)

        # ================================================================ act 4: altitude
        self.act("Altitude", r"Act 4 $\cdot$ how high a figure stands.")
        H = Sheet(-2, 19, -1.8, 13); pol = {c: Poly(H, P) for c, P in (("y", YT), ("b", BP), ("k", KT), ("r", RP))}
        for p in pol.values(): assert abs(max(y for _, y in p.P) - 12) < 1e-9 and min(y for _, y in p.P) == 0
        def drop(sh_, x, c, dx=0.0, y0=0, y1=12, w=5): return sh_.seg((x + dx, y1), (x + dx, y0), c, w, True).set_z_index(5)
        def alt(sh_, k, dx=0.0, w=5):
            """Byrne's figure with its broken altitude: (figure, base produced, altitude)."""
            f = Poly(sh_, {"y": YT, "b": BP, "k": KT, "r": RP}[k], at=(dx, 0)).fill({"y": Y, "b": Bl, "k": K, "r": R}[k])
            if k in "yr": return f, mn.VGroup(), mn.VGroup(drop(sh_, 7.5, BG, dx, w=w))
            if k == "b": return f, mn.VGroup(sh_.seg((5 + dx, 0), (14 + dx, 0), Bl, w, True)), mn.VGroup(drop(sh_, 9, BG, dx, 20 / 3, 12, w), drop(sh_, 9, Bl, dx, 0, 20 / 3, w), drop(sh_, 14, Bl, dx, w=w))
            return f, mn.VGroup(sh_.seg((7 + dx, 0), (12 + dx, 0), K, w, True)), mn.VGroup(drop(sh_, 12, K, dx, w=w))
        y_ = alt(H, "y"); ex = mn.VGroup(H.square((7.5, 0), -1, 1), H.num((7.5, 5), 12, dx=.32))
        self.fr("The altitude runs from the vertex, perpendicular to the base.", *self.text("Def. 4"), F(y_[0]), mn.Succession(mn.Wait(.7), mn.AnimationGroup(mn.Create(y_[2]), F(ex))),
                *self.read(words("altitude = 12", 32)), rt=1.7)
        self.off(y_[0], y_[2], ex)
        b_ = alt(H, "b"); ex = mn.VGroup(H.square((14, 0), -1, 1), H.square((9, 0), -1, 1), H.num((14, 6), 12, dx=.34), H.num((9, 3), 12, dx=.32))
        self.fr("When a figure leans past its base, produce the base to meet the perpendicular.", F(b_[0]), mn.Succession(mn.Wait(.6), mn.Create(b_[1])),
                mn.Succession(mn.Wait(1.4), mn.AnimationGroup(mn.Create(b_[2]), F(ex))), *self.read(lines("altitude = 12,", "from either upper corner")), rt=2.4, light=("or the base produced",))
        self.off(*b_, ex)
        # wrong turn 3
        badge = OB.wrong_turn_badge(3, 3); kc = pol["k"]; f = kc.fill(K); slant = kc.side(1, R, w=10, rev=True)
        assert abs(kc.length(1) - 13) < 1e-6 and abs(180 - kc.angle(1) - N["slant"]) < 1e-6
        self.fr("The idea: take the side from the vertex down to the base as the altitude.", F(badge), F(f), mn.Succession(mn.Wait(.6), mn.Create(slant)),
                *self.read(eqn(L_("R", 3), "vertex to base")), rt=1.5)
        prod = H.seg((7, 0), (17, 0), K, 5, True); wd = OB.byrne_angle(H(12, 12), H(7, 0), H(17, 0), Y, radius=.62); l13 = H.num((9.5, 6), 13, R, dx=.4, dy=-.1)
        self.fr(rf"The test: the side measures 13, and meets the base at {N['slant']:.2f}$^\circ$.", mn.Create(prod), F(wd), F(l13),
                *self.read(lines(eqn(L_("R", 3), "= 13"), eqn(A_(Y, 67), f"= {f2(N['slant'])}"))), rt=1.2)
        perp = H.seg((12, 12), (12, 0), Bl, 9); ex = mn.VGroup(H.square((12, 0), 1, 1), H.num((12, 6), 12, Bl, dx=.34), H.num((9.5, 0), 5, dy=-.34), H.num((3.5, 0), 7, dy=-.34))
        self.fail(rf"It fails: {N['slant']:.2f}$^\circ$ is not a right angle. The perpendicular is 12.",
                  lines(eqn(L_("B", 2.8), "= 12 < 13 =", L_("R", 3)), eqn(A_(Y, 67), f"= {f2(N['slant'])}  \u2260  90\u00b0")),
                  l13.animate.move_to(H.v(9.5, 6) + np.array([-.34, .3, 0])).set_color(BG), mn.Create(perp), F(ex), light=("perpendicular",))
        k_ = alt(H, "k"); ex2 = mn.VGroup(H.square((12, 0), -1, 1), H.num((12, 6), 12, dx=.34))
        self.play(O(mn.VGroup(badge, self.extra, slant, prod, wd, l13, perp, ex)), run_time=.6)
        self.fr("Outside the figure, but still its altitude: the base produced makes room for it.", mn.Create(k_[1]), mn.Succession(mn.Wait(.6), mn.AnimationGroup(mn.Create(k_[2]), F(ex2))),
                *self.read(words("altitude = 12", 32)), rt=1.6, light=("or the base produced",))
        self.off(f, k_[1], k_[2], ex2)
        r_ = alt(H, "r"); ex = mn.VGroup(H.square((7.5, 0), -1, 1, c=BG), H.num((7.5, 5), 12, BG, dx=.32))
        self.fr("``Any figure'': a five-sided one has an altitude too.", F(r_[0]), mn.Succession(mn.Wait(.7), mn.AnimationGroup(mn.Create(r_[2]), F(ex))),
                *self.read(words("altitude = 12", 32)), rt=1.7, light=("any figure",))
        self.play(O(mn.VGroup(r_[0], r_[2], ex)), O(self.dt), O(self.ro), run_time=.6); self.dt = self.ro = None; self.lit = False
        W = Sheet(-.5, 64, -1, 13, box=(-6.2, 6.2, -1.6, 2.6)); four = [alt(W, k, dx, 4) for k, dx in (("y", 0), ("b", 17.5), ("k", 34.5), ("r", 49.5 - 1))]
        top, bot = W.seg((-.5, 12), (64, 12), K, 2.5, True), W.seg((-.5, 0), (64, 0), K, 2.5, True); t12 = words("all four are 12 high", 28, MUTED, slant=True).move_to([0, -1.55, 0])
        self.fr("Byrne's four figures: very different shapes, one altitude.", lag(*[mn.AnimationGroup(*[F(m) for m in g if len(m) or m is g[0]]) for g in four], r=.4),
                mn.Succession(mn.Wait(1.4), mn.AnimationGroup(mn.Create(top), mn.Create(bot), F(t12))), rt=2.4)
        self.play(O(mn.VGroup(*[m for g in four for m in g], top, bot, t12)), run_time=.6)
        E2 = Sheet(-1, 15.6, -1.6, 5.4); e1, e2 = Poly(E2, TRI, (6, 5, 5)), Poly(E2, TRI, (6, 5, 5), at=(8.8, 0)); fx, fy = N["F"]
        foot = OB.foot(E2(*e2.P[1]), E2(*e2.P[0]), E2(*e2.P[2])); assert OB.near(foot, E2(fx + 8.8, fy)) and abs(OB.dist(foot, E2(*e2.P[1])) / E2.U - 4.8) < 1e-6
        h1, h2 = E2.seg((3, 4), (3, 0), Bl, 6, True), E2.seg((14.8, 0), (fx + 8.8, fy), Bl, 6, True)
        mk = E2.square((3, 0), 1, 1, .18); mk2 = E2.square((0, 0), 1, 1, .18); a_ = np.arctan2(4, 3); mk2.shift(np.array([*foot, 0]) - E2.v(0, 0)).rotate(a_ - np.pi / 2 - np.pi / 2, about_point=np.array([*foot, 0]))
        left = [e1.fill(Bl, .22), e1.side(0, K), h1, mk, e1.label(0), E2.num((3, 1.5), 4, Bl, dx=.26)]
        right = [e2.fill(Bl, .22), e2.side(2, R), h2, mk2, e2.label(2, R), E2.num(((14.8 + fx + 8.8) / 2, fy / 2), 4.8, Bl, dx=-.12, dy=-.34, size=24)]
        self.fr("The altitude belongs to its base: choose another base, and it changes.", *self.text("Def. 4"), lag(mn.AnimationGroup(*[F(m) for m in left]), mn.AnimationGroup(*[F(m) for m in right]), r=.8),
                *self.read(lines(eqn(L_("K", 2.4), "= 6, altitude 4"), eqn(L_("R", 2), "= 5, altitude 4.8"), "6 \u00d7 4 = 24 = 5 \u00d7 4.8"), -1.0), rt=2.0)
        self.off(*left, *right)
        V = Sheet(-.5, 30, -2.4, 14); ya, ka = alt(V, "y", 0, 4), alt(V, "k", 17, 4); ln12 = V.seg((0, 12), (29.6, 12), K, 3, True)
        areas = [abs(sum(float(P[i][0] * P[(i + 1) % 3][1] - P[(i + 1) % 3][0] * P[i][1]) for i in range(3))) / 2 for P in (YT, KT)]; assert areas == [90, 42]
        self.fr("Triangles with one altitude are to each other as their bases.", F(ya[0]), F(ka[0]), mn.Succession(mn.Wait(.6), mn.AnimationGroup(mn.Create(ln12), *[F(m) for m in (ya[2], ka[1], ka[2])],
                F(V.num((7.5, 0), 15, dy=-.34)), F(V.num((20.5, 0), 7, dy=-.34)))),
                *self.read(lines(eqn(mn.Triangle(fill_color=Y, fill_opacity=1, stroke_width=0).scale(.24), ":", mn.Triangle(fill_color=K, fill_opacity=1, stroke_width=0).scale(.24)), "90 : 42 = 15 : 7")), cite="VI.1", rt=1.8)

        # ================================================================ checks, recap, close
        self.wipe()
        rows = [("Def. 1, triangles", "5 : 6 = 10 : 12", 5 * 12 == 6 * 10), ("Def. 1, parallelograms", "4 : 5 = 8 : 10", 4 * 10 == 5 * 8),
                ("Def. 2, 6 by 2 and 4 by 3", "6 : 4 = 3 : 2,  12 = 12", 6 * 2 == 4 * 3),
                ("Def. 3, line of 10", f"{10 / round(G, 3):.3f} = {round(G, 3) / round(LS, 3):.3f}", abs(10 / G - G / LS) < 1e-9),
                ("Def. 3, square and rectangle", f"{G * G:.3f} = {10 * LS:.3f}", abs(G * G - 10 * LS) < 1e-9),
                ("Def. 4, black triangle", "12 upright, 13 slanting", 5 ** 2 + 12 ** 2 == 13 ** 2), ("Def. 4, two bases", "6 \u00d7 4 = 5 \u00d7 4.8", abs(24 - 5 * 4.8) < 1e-9)]
        assert all(r[2] for r in rows)
        panel = OB.check_panel(rows, size=26).move_to(mn.UP * 0.45)
        self.play(F(panel), *self.say("Small numbers: each definition checked on the figure it names."), run_time=1.0); self.hold(); self.wipe()
        sc = OB.scorecard([("Equal angles make figures similar", False), ("Reciprocal means the same order twice", False),
                           ("The slanting side is the altitude", False), ("Test each figure against its definition", True)]).move_to(mn.UP * 0.4)
        self.play(F(sc), *self.say("Three near misses, one lesson: test every figure against its definition."), run_time=1.0); self.hold(); self.play(O(sc), run_time=0.6)
        def level(g, buff):
            """Icons in a row, their figures standing on one line and their names on another."""
            g.arrange(mn.RIGHT, buff=buff).move_to(mn.UP * .6)
            for m in g: m.shift(mn.UP * (.45 - m[0].get_bottom()[1])); m[1].shift(mn.UP * (0 - m[1][0].get_center()[1]))
            return g
        q = Sheet(0, 10, 0, 10, box=(0, 1.6, 0, 1.6)); z = lambda P, k=1.0, dx=0.0: [(x * k + dx, y * k) for x, y in [(float(a), float(b)) for a, b in P]]
        i1 = mn.VGroup(Poly(q, z(TRI, .7)).fill(Bl), Poly(q, z(TRI, 1.4, 4.8)).fill(Bl))
        i2 = mn.VGroup(Poly(q, z([(0, 0), (6, 0), (6, 2), (0, 2)])).fill(R), Poly(q, z([(0, 0), (4, 0), (4, 3), (0, 3)], 1, 7.4)).fill(Bl))
        i3 = mn.VGroup(q.seg((0, 2), (G, 2), R, 12), q.seg((G, 2), (10, 2), Y, 12), q.seg((G, 1), (G, 3), K, 3))
        i4 = mn.VGroup(*[m for m in alt(Sheet(0, 14, 0, 14, box=(0, 1.2, 0, 1.2)), "k", 0, 3)])
        icons = mn.VGroup(*[mn.VGroup(g, words(t, 22, MUTED, slant=True).next_to(g, mn.DOWN, buff=.25)) for g, t in zip((i1, i2, i3, i4), TABS)]); level(icons, .7)
        self.play(F(icons), *self.say("Definitions give us names."), run_time=1.0); self.hold()
        arrow = mn.VGroup(words("VI.1", 26, MUTED), mn.Arrow(mn.LEFT, mn.RIGHT, color=MUTED, stroke_width=2, max_tip_length_to_length_ratio=.12), words("VI.33", 26, MUTED)).arrange(mn.RIGHT, buff=.2).move_to(mn.DOWN * 1.2)
        self.play(mn.Transform(icons, level(icons.copy(), 1.4)), F(arrow),
                  *self.say("Book VI puts them to work: altitude in VI.1, similar figures from VI.4, the cut in VI.30."), run_time=1.0); self.hold(); self.wipe()
        end = mn.VGroup(mn.Text("Definitions I\u2013IV", font=OB.SERIES["font"], font_size=72, color=INK, slant="ITALIC"),
                        *[mn.Text(c, font=OB.SERIES["font"], font_size=22, color=MUTED) for c in (
                            "The 4 Definitions  \u00b7  Book VI, Definitions 1\u20134",
                            "Figures, colours and proofs after Oliver Byrne's coloured Euclid (1847)",
                            "Statements compared with D. E. Joyce's edition of Euclid's Elements")]).arrange(mn.DOWN, buff=0.3)
        self.play(F(end), run_time=1.0); self.hold()
        assert len(self.times) == FRAMES, len(self.times)
        if os.environ.get("BYRNE_LOG"): json.dump(self.times, open(os.environ["BYRNE_LOG"], "w"))
