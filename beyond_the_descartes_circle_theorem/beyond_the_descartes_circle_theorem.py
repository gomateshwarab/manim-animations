"""Beyond the Descartes Circle Theorem — a Manim CE film.

Source: J. C. Lagarias, C. L. Mallows, A. R. Wilks, arXiv:math/0101066v1 (2001).
Structure follows Math-To-Manim paper films (timed beats, fixed captions).
Every on-screen equation is checked in verify.py / verification.md.

Stills:  STILLS=1 manim -s -qh beyond_the_descartes_circle_theorem.py Act1Kissing   (writes stills/*.png at each mark)
Film:    manim -qh beyond_the_descartes_circle_theorem.py Act1Kissing Act2Descartes ...
"""
import os
import numpy as np
from manim import *

FONT = "Fira Sans"
INK = "#0B1020"
CYAN = "#4DDBF2"
CORAL = "#FF806F"
GOLD = "#FFD479"
VIOLET = "#AD94FF"
PALE = "#E9EEF8"
MUTED = "#8A96B3"

config.background_color = INK
STILLS = os.environ.get("STILLS") == "1"

MathTex.set_default(color=PALE)


# ---------------------------------------------------------------- geometry
ROOT = [(-1, 0j), (2, 1 + 0j), (2, -1 + 0j), (3, 2j)]  # (bend, bend*centre)


def packing(maxb):
    """Apollonian packing from (-1,2,2,3) using (2.1) and (2.4), exact integers."""
    out = [(b, bz, 0) for b, bz in ROOT]

    def refl(q, j):
        o = [q[k] for k in range(4) if k != j]
        return 2 * sum(x[0] for x in o) - q[j][0], 2 * sum(x[1] for x in o) - q[j][1]

    def rec(q, i, g):
        for j in range(4):
            if j == i:
                continue
            nb, nbz = refl(q, j)
            if nb > maxb:
                continue
            n = list(q)
            n[j] = (nb, nbz)
            out.append((nb, nbz, g))
            rec(n, j, g + 1)

    rec(ROOT, -1, 1)
    return out


def circ(b, bz, scale, origin, color=CYAN, width=2.0):
    z = bz / b
    c = Circle(radius=scale / abs(b), color=color, stroke_width=width)
    c.move_to(origin + scale * np.array([z.real, z.imag, 0]))
    return c


def label(b, bz, scale, origin, size=None, color=GOLD):
    z = bz / b
    r = scale / abs(b)
    t = Text(str(b), font=FONT, color=color, font_size=size or max(10, min(40, 95 * r)))
    t.move_to(origin + scale * np.array([z.real, z.imag, 0]))
    return t


# ---------------------------------------------------------------- film base
class FilmMixin:
    def film_setup(self, start):
        self.elapsed = float(start)
        self.cap = None
        self.head = None
        self.n_mark = 0

    def _fix(self, m):
        if isinstance(self, ThreeDScene):
            self.add_fixed_in_frame_mobjects(m)
        else:
            self.add(m)

    def _unfix(self, m):
        if m is None:
            return
        if isinstance(self, ThreeDScene):
            self.remove_fixed_in_frame_mobjects(m)
        self.remove(m)

    def header(self, text):
        self._unfix(self.head)
        self.head = Text(text, font=FONT, font_size=30, color=PALE, weight=SEMIBOLD)
        self.head.to_edge(UP, buff=0.35)
        self.head.add_background_rectangle(color=INK, opacity=0.85, buff=0.12)
        self._fix(self.head)

    def caption(self, text):
        self._unfix(self.cap)
        self.cap = Text(text, font=FONT, font_size=24, color=PALE)
        if self.cap.width > 13:
            self.cap.scale_to_fit_width(13)
        self.cap.to_edge(DOWN, buff=0.35)
        self.cap.add_background_rectangle(color=INK, opacity=0.85, buff=0.12)
        self._fix(self.cap)

    def play_for(self, seconds, *anims):
        self.play(*anims, run_time=seconds)
        self.elapsed += seconds

    def until(self, t):
        rem = t - self.elapsed
        if rem < -1e-3:
            raise ValueError(f"beat overran: at {self.elapsed:.2f}s, wanted {t}s")
        if rem > 1e-4:
            self.wait(rem)
        self.elapsed = float(t)

    def mark(self, name):
        if not STILLS:
            return
        from PIL import Image
        os.makedirs("stills", exist_ok=True)
        self.renderer.update_frame(self, ignore_skipping=True)
        Image.fromarray(self.renderer.get_frame()).convert("RGB").save(
            f"stills/{type(self).__name__}_{self.n_mark:02d}_{name}.png")
        self.n_mark += 1


# ---------------------------------------------------------------- Act 1  0–20 s
class Act1Kissing(FilmMixin, Scene):
    def construct(self):
        self.film_setup(0)
        title = Text("Beyond the Descartes Circle Theorem", font=FONT, font_size=46, color=PALE, weight=SEMIBOLD)
        sub = Text("after Lagarias, Mallows & Wilks (2001)", font=FONT, font_size=26, color=MUTED)
        VGroup(title, sub).arrange(DOWN, buff=0.3)
        self.play_for(1.5, FadeIn(title, shift=UP * 0.2), FadeIn(sub))
        self.mark("title")
        self.until(4)
        self.play_for(0.8, FadeOut(title), FadeOut(sub))

        self.header("Four circles, each touching the other three")
        s, y = 1.25, 0.35
        panels = []
        # (a) all external: bends 2,2,3,15
        o = np.array([-5.1, y - 0.2, 0])
        pa = VGroup(*[circ(b, bz, s, o) for b, bz in [(2, 1), (2, -1), (3, 2j), (15, 4j)]])
        # (b) enclosed: -1,2,2,3
        o = np.array([-1.75, y, 0])
        pb = VGroup(*[circ(b, bz, s * 0.95, o) for b, bz in ROOT])
        # (c) a line and three circles: 0,1,1,4
        o = np.array([1.7, y - 0.55, 0])
        k = 0.62
        pc = VGroup(Line(o + k * np.array([-2.3, 0, 0]), o + k * np.array([2.3, 0, 0]), color=CYAN),
                    Circle(radius=k, color=CYAN).move_to(o + k * np.array([-1, 1, 0])),
                    Circle(radius=k, color=CYAN).move_to(o + k * np.array([1, 1, 0])),
                    Circle(radius=k / 4, color=CYAN).move_to(o + k * np.array([0, 0.25, 0])))
        # (d) two parallel lines: 0,0,1,1
        o = np.array([5.1, y, 0])
        pd = VGroup(Line(o + k * np.array([-2.3, 1, 0]), o + k * np.array([2.3, 1, 0]), color=CYAN),
                    Line(o + k * np.array([-2.3, -1, 0]), o + k * np.array([2.3, -1, 0]), color=CYAN),
                    Circle(radius=k, color=CYAN).move_to(o + k * np.array([-1, 0, 0])),
                    Circle(radius=k, color=CYAN).move_to(o + k * np.array([1, 0, 0])))
        bends = ["2, 2, 3, 15", "-1, 2, 2, 3", "0, 1, 1, 4", "0, 0, 1, 1"]
        tags = VGroup()
        for p, x, txt in zip([pa, pb, pc, pd], [-5.1, -1.75, 1.7, 5.1], bends):
            tags.add(Text("bends  " + txt.replace("-", "−"), font=FONT, font_size=22, color=GOLD).move_to([x, -1.9, 0]))
        self.caption("A Descartes configuration: four mutually tangent circles (straight lines allowed)")
        self.play_for(4, LaggedStart(*[Create(p) for p in [pa, pb, pc, pd]], lag_ratio=0.25))
        self.mark("four_configurations")
        self.until(11)
        self.caption("Bend b = 1/r.  A line has bend 0;  a circle that encloses the others gets a negative bend")
        self.play_for(1.5, FadeIn(tags))
        self.play_for(1, pb[0].animate.set_color(CORAL))
        self.mark("bends")
        self.until(20)


# ---------------------------------------------------------------- Act 2  20–45 s
class Act2Descartes(FilmMixin, Scene):
    def construct(self):
        self.film_setup(20)
        self.header("Descartes' circle theorem")
        s, o = 2.25, np.array([-3.7, 0.05, 0])
        circles = VGroup(*[circ(b, bz, s, o) for b, bz in ROOT])
        circles[0].set_color(CORAL)
        labels = VGroup(*[label(b, bz, s, o, size=34) for b, bz in ROOT[1:]])
        labels.add(Text("−1", font=FONT, color=CORAL, font_size=30).move_to(o + np.array([-2.15, -1.75, 0])))
        self.caption("Start from the example the paper builds its picture on: bends −1, 2, 2, 3")
        self.play_for(2.5, Create(circles), FadeIn(labels))
        eq = MathTex(r"\sum_{j=1}^{4} b_j^{2}", r"=", r"\tfrac{1}{2}\Big(\sum_{j=1}^{4} b_j\Big)^{2}", font_size=52)
        eq.move_to([3.2, 1.3, 0])
        self.until(26)
        self.caption("Sum of the squared bends equals half the square of their sum")
        self.play_for(2, Write(eq))
        self.mark("theorem")
        self.until(32)
        lhs = MathTex(r"(-1)^2+2^2+2^2+3^2", r"=", r"18", font_size=44).move_to([3.2, -0.2, 0])
        rhs = MathTex(r"\tfrac12(-1+2+2+3)^2", r"=", r"\tfrac12\cdot 36", r"=", r"18", font_size=44).move_to([3.2, -1.3, 0])
        lhs[2].set_color(GOLD); rhs[4].set_color(GOLD)
        self.caption("Check it with the example: both sides come to 18")
        self.play_for(2, Write(lhs))
        self.play_for(2, Write(rhs))
        self.mark("check_18")
        self.until(39)
        hist = Text("Descartes 1643 · Steiner 1826 · Beecroft 1842\nSoddy 1936  (dates as cited in the paper)",
                    font=FONT, font_size=22, color=MUTED, line_spacing=1.2).move_to([3.2, -2.45, 0])
        self.caption("Found again and again: Steiner, Beecroft and Soddy each rediscovered it")
        self.play_for(1.2, FadeIn(hist))
        self.mark("history")
        self.until(45)


# ---------------------------------------------------------------- Act 3  45–75 s
class Act3Packing(FilmMixin, Scene):
    def construct(self):
        self.film_setup(45)
        self.header("Swap one circle: an Apollonian packing")
        s, o = 3.05, np.array([-3.35, -0.2, 0])
        P = packing(200)
        base = VGroup(*[circ(b, bz, s, o) for b, bz, g in P if g == 0])
        base[0].set_color(CORAL)
        self.add(base)
        eq = MathTex(r"b_4 + b_4'", r"=", r"2(b_1+b_2+b_3)", font_size=46).move_to([3.4, 1.6, 0])
        self.caption("Three tangent circles have exactly two circles tangent to all of them; their bends sum simply")
        self.play_for(2, Write(eq))
        self.until(51)
        c15 = circ(15, 4j, s, o, color=GOLD, width=3)
        ex = MathTex(r"-1", r"+", r"15", r"=", r"2(2+2+3)", font_size=46).move_to([3.4, 0.4, 0])
        ex[2].set_color(GOLD)
        self.caption("Replace the outer circle (−1) by the other circle tangent to 2, 2, 3: its bend is 15")
        self.play_for(2, Create(c15), Write(ex))
        self.mark("swap_15")
        self.until(59)
        gens = {}
        for b, bz, g in P:
            if g >= 1:
                gens.setdefault(min(g, 5), []).append((b, bz))
        self.caption("Repeat for every circle, forever: every bend stays an integer")
        self.remove(c15)
        drawn = VGroup()
        for g in sorted(gens):
            grp = VGroup(*[circ(b, bz, s, o, width=1.6 if b < 60 else 1.0) for b, bz in gens[g]])
            drawn.add(grp)
            self.play_for(1.4, Create(grp, lag_ratio=0.02))
        labs = VGroup(*[label(b, bz, s, o) for b, bz, g in P if b > 0 and s / b > 0.11])
        self.play_for(1.5, FadeIn(labs))
        note = Text("Figure 3 of the paper, rebuilt\nfrom (2.1) and (2.4)", font=FONT, font_size=24,
                    color=MUTED, line_spacing=1.3).move_to([3.4, -1.3, 0])
        self.play_for(1, FadeIn(note))
        self.mark("packing")
        self.until(75)


# ---------------------------------------------------------------- Act 4  75–105 s
class Act4Complex(FilmMixin, Scene):
    def construct(self):
        self.film_setup(75)
        self.header("The centres obey the same law")
        s, o = 2.6, np.array([-3.7, -0.2, 0])
        cs = VGroup(*[circ(b, bz, s, o) for b, bz in ROOT]); cs[0].set_color(CORAL)
        dots = VGroup(*[Dot(o + s * np.array([(bz / b).real, (bz / b).imag, 0]), color=GOLD, radius=0.05)
                        for b, bz in ROOT])
        self.add(cs)
        tab = MathTex(r"\begin{array}{c|cccc} b & -1 & 2 & 2 & 3\\ z & 0 & \tfrac12 & -\tfrac12 & \tfrac23 i\\ "
                      r"bz & 0 & 1 & -1 & 2i\end{array}", font_size=40).move_to([3.0, 1.75, 0])
        self.caption("Write each centre as a complex number z = x + iy, then multiply by the bend")
        self.play_for(2, FadeIn(dots), Write(tab))
        self.mark("table")
        self.until(83)
        eq = MathTex(r"\sum_{j=1}^{4} (b_j z_j)^{2}", r"=", r"\tfrac{1}{2}\Big(\sum_{j=1}^{4} b_j z_j\Big)^{2}",
                     font_size=42).move_to([3.0, 0.15, 0])
        num = MathTex(r"0+1+1+(2i)^2 = -2", r"\qquad", r"\tfrac12(2i)^2=-2", font_size=38).move_to([3.0, -0.9, 0])
        self.caption("Complex Descartes theorem: the products b·z satisfy the very same quadratic relation")
        self.play_for(2, Write(eq))
        self.play_for(1.5, Write(num))
        self.mark("complex_theorem")
        self.until(94)
        c15 = circ(15, 4j, s, o, color=GOLD, width=3)
        d15 = Dot(o + s * np.array([0, 4 / 15, 0]), color=GOLD, radius=0.05)
        lin = MathTex(r"15\,z' + (-1)\cdot 0 = 2(1-1+2i)", r"\;\Rightarrow\;", r"z'=\tfrac{4i}{15}",
                      font_size=38).move_to([3.0, -2.0, 0])
        lin[2].set_color(GOLD)
        self.caption("So new centres come from the linear rule (2.4): b₄z₄ + b₄′z₄′ = 2(b₁z₁ + b₂z₂ + b₃z₃)")
        self.play_for(2, Create(c15), FadeIn(d15), Write(lin))
        self.mark("new_centre")
        self.until(105)


# ---------------------------------------------------------------- Act 5  105–130 s
class Act5Matrix(FilmMixin, Scene):
    def construct(self):
        self.film_setup(105)
        self.header("One matrix equation holds it all")
        q = MathTex(r"Q_2 = I_4 - \tfrac12\,\mathbf{1}\mathbf{1}^{T}", font_size=42).move_to([-4.2, 2.2, 0])
        m = MathTex(r"M=\begin{pmatrix}-1&0&0\\2&1&0\\2&-1&0\\3&0&2\end{pmatrix}", font_size=40).move_to([-4.2, 0.2, 0])
        r = MathTex(r"M^{T}Q_2M=\begin{pmatrix}0&0&0\\0&2&0\\0&0&2\end{pmatrix}", font_size=42).move_to([2.6, 0.9, 0])
        hint = Text("rows of M:  (b, bx, by)", font=FONT, font_size=24, color=MUTED).move_to([-4.2, -1.9, 0])
        self.caption("Each circle gives a row (b, bx, by). The Descartes form Q₂ turns the four rows into diag(0, 2, 2)")
        self.play_for(2, Write(q), Write(m), FadeIn(hint))
        self.play_for(2, Write(r))
        note = Text("Corner entry 0 is Descartes' theorem.\nThe 2s encode the complex version.\n"
                    "This characterises Descartes configurations.", font=FONT, font_size=24, color=PALE,
                    line_spacing=1.2).move_to([2.6, -1.3, 0])
        self.play_for(1.2, FadeIn(note))
        self.mark("M_matrix")
        self.until(115)
        self.play_for(0.8, *[FadeOut(x) for x in [q, m, r, hint, note]])
        w = MathTex(r"W=\begin{pmatrix}1&-1&0&0\\0&2&1&0\\0&2&-1&0\\1&3&0&2\end{pmatrix}", font_size=38).move_to([-4.3, 1.4, 0])
        w2 = MathTex(r"W^{T}Q_2W=\begin{pmatrix}0&-4&0&0\\-4&0&0&0\\0&0&2&0\\0&0&0&2\end{pmatrix}",
                     font_size=36).move_to([-4.0, -1.2, 0])
        self.caption("Add a column b̄: the bend each circle gets after inversion in the unit circle")
        self.play_for(2, Write(w), Write(w2))
        # inversion picture: original (left) -> inverted (right)
        s1, o1 = 1.3, np.array([1.3, 0.3, 0])
        orig = VGroup(*[circ(b, bz, s1, o1) for b, bz in ROOT])
        s2, o2 = 0.62, np.array([4.6, -0.3, 0])
        inv = VGroup(Circle(radius=s2, color=CYAN).move_to(o2),
                     Line(o2 + s2 * np.array([-1, -1.6, 0]), o2 + s2 * np.array([-1, 3.6, 0]), color=CYAN),
                     Line(o2 + s2 * np.array([1, -1.6, 0]), o2 + s2 * np.array([1, 3.6, 0]), color=CYAN),
                     Circle(radius=s2, color=GOLD).move_to(o2 + s2 * np.array([0, 2, 0])))
        arrow = Arrow(o1 + RIGHT * 1.45, o2 + LEFT * 0.8 + UP * 0.6, color=MUTED, buff=0.1)
        tags = VGroup(Text("bends −1, 2, 2, 3", font=FONT, font_size=22, color=GOLD).next_to(orig, DOWN, 0.25),
                      Text("bends 1, 0, 0, 1", font=FONT, font_size=22, color=GOLD).move_to(o2 + DOWN * 1.35))
        self.play_for(2.5, Create(orig), GrowArrow(arrow), Create(inv), FadeIn(tags))
        self.caption("Inversion swaps the first two columns: the b̄ column (1, 0, 0, 1) is the new picture's bends")
        self.mark("W_inversion")
        self.until(130)


# ---------------------------------------------------------------- Act 6  130–165 s
K = 1.7


def plane_pt(x, y):
    return np.array([K * x, K * y, 0.0])


def sphere_pt(x, y):
    d = 1 + x * x + y * y
    return K * np.array([2 * x / d, 2 * y / d, (1 - x * x - y * y) / d])


def hyp_pt(x, y):
    D = 1 - x * x - y * y
    return K * np.array([2 * x / D, 2 * y / D, 2 / D - 1])


def lifted_circle(b, bz, f, color, umax=None, n=240):
    z = bz / b
    r = 1 / abs(b)
    pts = []
    segs = VGroup()
    for t in np.linspace(0, 2 * np.pi, n):
        x, y = z.real + r * np.cos(t), z.imag + r * np.sin(t)
        ok = True
        if umax is not None:
            D = 1 - x * x - y * y
            ok = D > 1e-6 and (2 / D - 1) <= umax
        if ok:
            pts.append(f(x, y))
        elif len(pts) > 1:
            segs.add(VMobject(color=color, stroke_width=2.5).set_points_smoothly(pts)); pts = []
        else:
            pts = []
    if len(pts) > 1:
        segs.add(VMobject(color=color, stroke_width=2.5).set_points_smoothly(pts))
    return segs


class Act6Geometries(FilmMixin, ThreeDScene):
    def construct(self):
        self.film_setup(130)
        self.set_camera_orientation(phi=68 * DEGREES, theta=-50 * DEGREES, zoom=1.05, frame_center=[0, 0, 0.1])
        self.header("Plane, sphere and hyperbolic space")
        cfg = ROOT + [(15, 4j)]
        col = lambda b, c: GOLD if b == 15 else c
        disk = Circle(radius=K, color=MUTED, stroke_width=1.5)
        plane = Square(side_length=3.6 * K, fill_color=CYAN, fill_opacity=0.05, stroke_width=0)
        def hemi(v0, v1, op):
            return Surface(lambda u, v: K * np.array([np.cos(u) * np.sin(v), np.sin(u) * np.sin(v), np.cos(v)]),
                           u_range=[0, TAU], v_range=[v0, v1], resolution=(24, 8), fill_color=VIOLET,
                           fill_opacity=op, stroke_color=VIOLET, stroke_width=0.4, stroke_opacity=2.5 * op)
        sphere = VGroup(hemi(0, PI / 2, 0.12), hemi(PI / 2, PI, 0.04))
        hyp = Surface(lambda u, v: K * np.array([v * np.cos(u), v * np.sin(u), np.sqrt(1 + v * v)]),
                      u_range=[0, TAU], v_range=[0, 1.9], resolution=(24, 8),
                      fill_color=CORAL, fill_opacity=0.08, stroke_color=CORAL, stroke_width=0.4, stroke_opacity=0.35)
        P0 = np.array([0, 0, -K])
        pole = Dot3D(point=P0, color=PALE, radius=0.06)
        flat = VGroup(*[lifted_circle(b, bz, plane_pt, col(b, CYAN)) for b, bz in cfg])
        self.caption("Our circles in the plane, inside the unit circle (the bend-15 circle in gold)")
        self.add(plane, disk)
        self.play_for(2, Create(flat))
        self.mark("plane")
        self.until(137)
        caps = VGroup(*[lifted_circle(b, bz, sphere_pt, col(b, VIOLET)) for b, bz in cfg])
        self.caption("Stereographic projection from the south pole lifts them to caps on the sphere")
        self.play_for(2.5, FadeIn(sphere), FadeIn(pole), TransformFromCopy(flat, caps))
        self.move_camera(phi=76 * DEGREES, theta=-25 * DEGREES, run_time=3); self.elapsed += 3
        t = -25 * DEGREES
        right = np.array([-np.sin(t), np.cos(t), 0])
        pole_lab = Text("pole (−1, 0, 0)", font=FONT, font_size=22, color=PALE).move_to(P0 + 1.25 * right)
        self.add_fixed_orientation_mobjects(pole_lab)
        self.mark("sphere")
        self.until(146)
        hcs = VGroup(*[lifted_circle(b, bz, hyp_pt, col(b, CORAL), umax=2.1) for b, bz in cfg[1:]])
        p15 = [hyp_pt(0, 4 / 15 + 1 / 15), hyp_pt(0, 4 / 15 - 1 / 15)]
        rays = VGroup(*[Line3D(start=P0, end=p + 0.35 * (p - P0), color=GOLD, thickness=0.014) for p in p15])
        self.caption("…and onto the hyperboloid. Lines from the pole meet the gold circle in all three worlds")
        self.remove(pole_lab)
        self.play_for(2.5, FadeIn(hyp), Create(hcs), Create(rays))
        self.move_camera(phi=72 * DEGREES, theta=-80 * DEGREES, zoom=0.66, frame_center=[0, 0, 0.9], run_time=3)
        self.elapsed += 3
        self.mark("hyperboloid")
        self.until(154)
        tab = MathTex(r"\begin{array}{lccccc} \text{Euclidean } b & -1 & 2 & 2 & 3 & 15\\ "
                      r"\text{spherical } \cot\alpha & 0 & 1 & 1 & 2 & 8\\ "
                      r"\text{hyperbolic } \coth s & -1 & 1 & 1 & 1 & 7\end{array}", font_size=30)
        eqs = VGroup(MathTex(r"\textstyle\sum \cot^2\alpha_j = \tfrac12\big(\sum\cot\alpha_j\big)^2 - 2", font_size=30),
                     MathTex(r"\textstyle\sum \coth^2 s_j = \tfrac12\big(\sum\coth s_j\big)^2 + 2", font_size=30)
                     ).arrange(DOWN, buff=0.25)
        box = VGroup(tab, eqs).arrange(DOWN, buff=0.45).to_edge(RIGHT, buff=0.4).shift(UP * 0.2)
        bg = BackgroundRectangle(box, color=INK, fill_opacity=0.9, buff=0.2)
        t = -80 * DEGREES
        right = np.array([-np.sin(t), np.cos(t), 0])
        self.caption("Each geometry has its own Descartes theorem, with −2 or +2 (sums over the first four circles)")
        self.move_camera(frame_center=np.array([0, 0, 0.9]) + 3.4 * right, run_time=1.5); self.elapsed += 1.5
        self.add_fixed_in_frame_mobjects(bg, box)
        self.play_for(2, FadeIn(bg), Write(box))
        self.mark("three_theorems")
        self.until(165)


# ---------------------------------------------------------------- Act 7  165–190 s
class Act7Sequences(FilmMixin, ThreeDScene):
    def construct(self):
        self.film_setup(165)
        self.set_camera_orientation(phi=65 * DEGREES, theta=-40 * DEGREES, zoom=0.62, frame_center=[0, 0, -1.3])
        self.header("Three integer sequences, one recurrence")
        rows = MathTex(r"\begin{array}{rrrrrrrrr} E: & -1 & 2 & 2 & 3 & 15 & 38 & 110 & 323\\ "
                       r"S: & 0 & 1 & 1 & 2 & 8 & 21 & 61 & 178\\ "
                       r"H: & -1 & 1 & 1 & 1 & 7 & 17 & 49 & 145\end{array}", font_size=44).move_to([0, 1.0, 0])
        rec = MathTex(r"x_{n+1}=2x_n+2x_{n-1}+2x_{n-2}-x_{n-3}", r"\qquad", r"S+H=E", font_size=42).move_to([0, -1.0, 0])
        rec[2].set_color(GOLD)
        self.caption("Keep swapping the largest circle: Euclidean, spherical and hyperbolic bends all follow (2.1)")
        self.add_fixed_in_frame_mobjects(rows, rec)
        self.play_for(2.5, Write(rows))
        self.play_for(1.5, Write(rec))
        self.mark("sequences")
        self.until(174)
        self.play_for(0.8, FadeOut(rows), FadeOut(rec))
        self.remove_fixed_in_frame_mobjects(rows, rec)
        self.header("In every dimension: Soddy–Gossett")
        a = 1 / np.sqrt(2)
        cents = [a * np.array(v) for v in [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]]
        balls = VGroup(*[Sphere(center=c, radius=1, resolution=(18, 12), fill_opacity=0.25,
                                checkerboard_colors=[CYAN, CYAN], stroke_width=0.3, stroke_color=CYAN) for c in cents])
        inner = Sphere(radius=1 / (2 + np.sqrt(6)), resolution=(12, 8),
                       checkerboard_colors=[GOLD, GOLD], fill_opacity=1, stroke_width=0)
        eq = MathTex(r"\sum_{j=1}^{n+2} b_j^2=\tfrac1n\Big(\sum_{j=1}^{n+2} b_j\Big)^2", r"\qquad",
                     r"n=3:\; b_5 = 2+\sqrt6", font_size=34).to_edge(DOWN, buff=1.05)
        eq[2].set_color(GOLD)
        self.caption("Four unit spheres leave room for one more: its bend is 2 + √6")
        self.add_fixed_in_frame_mobjects(eq)
        self.play_for(2.5, FadeIn(balls), FadeIn(inner), Write(eq))
        self.begin_ambient_camera_rotation(rate=0.15)
        self.wait(3); self.elapsed += 3
        self.stop_ambient_camera_rotation()
        self.mark("soddy_spheres")
        self.until(183)
        self.play_for(0.8, FadeOut(balls), FadeOut(inner), FadeOut(eq))
        self._unfix(self.cap); self._unfix(self.head)
        card = VGroup(
            Text("Source", font=FONT, font_size=26, color=MUTED),
            Text("J. C. Lagarias, C. L. Mallows, A. R. Wilks,", font=FONT, font_size=30, color=PALE),
            Text("“Beyond the Descartes Circle Theorem”, arXiv:math/0101066v1 (2001)", font=FONT, font_size=30, color=PALE),
            Text("Equations checked with exact arithmetic for this film; historical dates as cited in the paper.",
                 font=FONT, font_size=22, color=MUTED),
            Text("Built with Manim Community, following Math-To-Manim paper-film conventions.", font=FONT,
                 font_size=22, color=MUTED),
        ).arrange(DOWN, buff=0.28)
        self.add_fixed_in_frame_mobjects(card)
        self.play_for(1.2, FadeIn(card))
        self.mark("end_card")
        self.until(190)
