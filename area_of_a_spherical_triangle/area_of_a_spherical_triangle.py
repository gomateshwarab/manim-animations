"""Area of a spherical triangle -- a Manim Community film.

Argument: inclusion-exclusion applied to the three hemispheres cut out by the
great circles of the triangle's sides gives T = r^2 (alpha + beta + gamma - pi).

Render all scenes:  bash production/render_all.sh
"""
from manim import *
import numpy as np

# ---------------------------------------------------------------- palette
SPHERE_COL = BLUE_E
GC_COL = "#E05A6A"        # great circles / triangle sides
SET_X, SET_Y, SET_Z = "#4FC3F7", "#FFB74D", "#BA68C8"   # three sets
ANGLE_COL = TEAL_B         # angles and lunes
ACCENT = YELLOW            # boxed results
TRI_COL = "#FF7EB6"        # the triangle T (pink)
LUNE_COLS = (BLUE_C, GREEN_C, YELLOW_C)   # lunes at A, B, C
RIGHT_COL, WRONG_COL = GREEN, RED
NOTE = GREY_B

R = 2.3                    # sphere radius on screen (the "r" of the film)
PHI, THETA = 65 * DEGREES, 25 * DEGREES   # camera looks at lat 25N, lon 25E


# ---------------------------------------------------------------- geometry
def sph(lat, lon):
    lat, lon = np.radians(lat), np.radians(lon)
    return np.array([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)])


A, B, C = sph(65, 20), sph(5, -15), sph(0, 65)   # unit vectors (same as verify.py)


def unit(v):
    return v / np.linalg.norm(v)


def tangent(P, Q):
    return unit(Q - (P @ Q) * P)


def corner_angle(P, Q, Rr):
    return float(np.arccos(np.clip(tangent(P, Q) @ tangent(P, Rr), -1, 1)))


ALPHA, BETA, GAMMA = corner_angle(A, B, C), corner_angle(B, C, A), corner_angle(C, A, B)


def cam_dir(phi=PHI, theta=THETA):
    return np.array([np.sin(phi) * np.cos(theta), np.sin(phi) * np.sin(theta), np.cos(phi)])


def screen_right(theta=THETA):
    return np.array([-np.sin(theta), np.cos(theta), 0.0])


def slerp(P, Q, n=80):
    w = np.arccos(np.clip(P @ Q, -1, 1))
    t = np.linspace(0, 1, n)[:, None]
    return (np.sin((1 - t) * w) * P + np.sin(t * w) * Q) / np.sin(w)


def great_circle_pts(P, Q, n=240):
    """Full great circle through unit vectors P and Q."""
    u = unit(P)
    v = unit(np.cross(np.cross(P, Q), u))
    t = np.linspace(0, TAU, n)[:, None]
    return np.cos(t) * u + np.sin(t) * v


def curve(pts, color, width=4, scale=R * 1.004, view=None, back_opacity=0.18):
    """Polyline on the sphere. Parts facing away from `view` are dimmed."""
    pts = np.asarray(pts) * scale
    if view is None:
        return VMobject(stroke_color=color, stroke_width=width).set_points_as_corners(pts)
    front = pts @ view > 0
    group = VGroup()
    start = 0
    for i in range(1, len(pts) + 1):
        if i == len(pts) or front[i] != front[start]:
            seg = pts[start:min(i + 1, len(pts))]
            if len(seg) >= 2:
                op = 1.0 if front[start] else back_opacity
                group.add(VMobject(stroke_color=color, stroke_width=width,
                                   stroke_opacity=op).set_points_as_corners(seg))
            start = i
    return group


def make_sphere(opacity=0.12):
    s = Surface(
        lambda u, v: R * np.array([np.cos(u) * np.cos(v), np.cos(u) * np.sin(v), np.sin(u)]),
        u_range=[-PI / 2, PI / 2], v_range=[0, TAU], resolution=(18, 36),
        fill_color=SPHERE_COL, fill_opacity=opacity, stroke_color=BLUE_D,
        stroke_width=0.4, stroke_opacity=0.25, checkerboard_colors=False)
    return s


def region(fn, u_range, v_range, color, opacity=0.55, res=(12, 24)):
    return Surface(fn, u_range=u_range, v_range=v_range, resolution=res,
                   fill_color=color, fill_opacity=opacity, stroke_width=0,
                   checkerboard_colors=False)


def hemisphere(n, color, opacity=0.4):
    n = unit(n)
    u = unit(np.cross(n, [0.3, 0.2, 0.93] if abs(n[2]) < 0.9 else [1, 0, 0]))
    v = np.cross(n, u)
    return region(lambda s, t: R * 1.006 * (np.cos(s) * n + np.sin(s) * (np.cos(t) * u + np.sin(t) * v)),
                  [0, PI / 2], [0, TAU], color, opacity, res=(10, 32))


def lune(P, Q, Rr, color, opacity=0.6):
    """Lune at vertex P between great circles PQ and PR (contains the triangle)."""
    e1 = tangent(P, Q)
    t2 = tangent(P, Rr)
    ang = np.arccos(np.clip(e1 @ t2, -1, 1))
    e2 = unit(t2 - (t2 @ e1) * e1)
    return region(lambda s, t: R * 1.01 * (np.cos(s) * P + np.sin(s) * (np.cos(t) * e1 + np.sin(t) * e2)),
                  [0, PI], [0, ang], color, opacity, res=(24, 8))


def tri_patch(P, Q, Rr, color, opacity=0.85):
    return region(lambda s, t: R * 1.014 * unit((1 - s) * P + s * ((1 - t) * Q + t * Rr)),
                  [0, 1], [0, 1], color, opacity, res=(10, 10))


def angle_arc_pts(P, Q, Rr, rho=0.17, n=30):
    t1, t2 = tangent(P, Q), tangent(P, Rr)
    ang = np.arccos(np.clip(t1 @ t2, -1, 1))
    s = np.linspace(0, 1, n)[:, None]
    d = (np.sin((1 - s) * ang) * t1 + np.sin(s * ang) * t2) / np.sin(ang)
    return np.cos(rho) * P + np.sin(rho) * d, unit(np.cos(2.8 * rho) * P + np.sin(2.8 * rho) * d[n // 2])


# ---------------------------------------------------------------- base classes
class SphereScene(ThreeDScene):
    shift_left = 0.0   # move the sphere left on screen to free room on the right

    def setup_camera(self, phi=PHI, theta=THETA, shift=None):
        shift = self.shift_left if shift is None else shift
        self.set_camera_orientation(phi=phi, theta=theta)
        self.off = -shift * screen_right(theta)   # 3D offset that moves the sphere left on screen

    def place(self, *mobs):
        for m in mobs:
            m.shift(self.off)
        return mobs[0] if len(mobs) == 1 else mobs

    def fixed(self, *mobs):
        self.add_fixed_in_frame_mobjects(*mobs)
        self.remove(*mobs)
        return mobs[0] if len(mobs) == 1 else mobs

    def label3d(self, tex, pos, color=WHITE, scale=0.8):
        m = MathTex(tex, color=color).scale(scale).move_to(pos + getattr(self, "off", ORIGIN))
        self.add_fixed_orientation_mobjects(m)
        self.remove(m)
        return m

    def caption(self, *lines, color=WHITE, scale=0.62, edge=DOWN):
        m = VGroup(*[Tex(l, color=color).scale(scale) for l in lines]).arrange(DOWN, buff=0.12)
        m.to_edge(edge, buff=0.35)
        return self.fixed(m)

    def triangle_mobs(self, view, labels=True, angles=True, angle_values=False):
        g = {}
        g["circles"] = VGroup(*[curve(great_circle_pts(P, Q), GC_COL, 1.6, view=view, back_opacity=0.12)
                                for P, Q in [(B, C), (C, A), (A, B)]]).set_stroke(opacity=0.45)
        g["sides"] = VGroup(*[curve(slerp(P, Q), GC_COL, 5) for P, Q in [(A, B), (B, C), (C, A)]])
        g["dots"] = VGroup(*[Dot3D(P * R * 1.01, radius=0.05, color=WHITE) for P in (A, B, C)])
        if labels:
            g["labels"] = VGroup(*[self.label3d(n, P * R * 1.13) for n, P in zip("ABC", (A, B, C))])
        if angles:
            arcs, labs = VGroup(), VGroup()
            for P, Q, Rr, sym, val in [(A, B, C, r"\alpha", ALPHA), (B, C, A, r"\beta", BETA),
                                       (C, A, B, r"\gamma", GAMMA)]:
                pts, lab = angle_arc_pts(P, Q, Rr)
                arcs.add(curve(pts, ANGLE_COL, 4, scale=R * 1.012))
                text = sym + (rf"={np.degrees(val):.1f}^\circ" if angle_values else "")
                labs.add(self.label3d(text, lab * R * 1.02, ANGLE_COL, 0.6))
            g["arcs"], g["angle_labels"] = arcs, labs
        for k in ("circles", "sides", "dots", "arcs"):
            if k in g:
                self.place(g[k])
        return g


def title_bar(text):
    return Tex(text, color=WHITE).scale(0.8).to_edge(UP, buff=0.3)


# ================================================================ Scene 1
# Scenes 1-2: all wording appears instantly (no text animation), by request.
class S1GreatCircle(SphereScene):
    def swap(self, old, new):
        if old is not None:
            self.remove(old)
        self.add(new)
        return new

    def construct(self):
        self.setup_camera()
        view = cam_dir()
        title = self.fixed(title_bar(r"Area of a spherical triangle"))
        self.add(title)
        sphere = make_sphere()
        self.play(FadeIn(sphere), run_time=1.5)
        O = Dot3D(ORIGIN, radius=0.05, color=WHITE)
        rad_end = sph(0, 25 + 90) * R
        radius = DashedLine(ORIGIN, rad_end, color=WHITE, stroke_width=3)
        rlab = self.label3d("r", rad_end * 0.5 + np.array([0, 0, 0.25]))
        cap = self.swap(None, self.caption(r"A sphere of radius $r$."))
        self.add(rlab)
        self.play(FadeIn(O), Create(radius))
        self.wait(1.5)

        small = [sph(55, lon) for lon in np.linspace(0, 360, 200)]
        small_c = curve(small, NOTE, 3, view=view)
        cap = self.swap(cap, self.caption(r"A \emph{small} circle: its centre is \emph{not} the centre of the sphere.",
                                          color=NOTE))
        self.play(Create(small_c), run_time=2)
        self.wait(1.5)

        eq = curve(great_circle_pts(sph(0, 0), sph(0, 90)), GC_COL, 5, view=view)
        disk = Surface(lambda u, v: np.array([u * np.cos(v), u * np.sin(v), 0]),
                       u_range=[0, R], v_range=[0, TAU], resolution=(4, 36),
                       fill_color=GC_COL, fill_opacity=0.18, stroke_width=0, checkerboard_colors=False)
        cap = self.swap(cap, self.caption(r"A \textbf{great circle}: the sphere cut by a plane through its centre.",
                                          r"Its centre is the centre of the sphere and its radius is $r$."))
        self.play(FadeOut(small_c), Create(eq), FadeIn(disk), run_time=2.5)
        self.wait(2.5)
        cap = self.swap(cap, self.caption(r"On a sphere, great circles play the role of straight lines."))
        self.wait(2.5)
        self.remove(cap, rlab)
        self.play(*[FadeOut(m) for m in (disk, eq, radius, O)], run_time=1)
        self.wait(0.3)


# ================================================================ Scene 2
class S2Triangle(S1GreatCircle):
    def construct(self):
        self.setup_camera()
        view = cam_dir()
        title = self.fixed(title_bar(r"Area of a spherical triangle"))
        sphere = make_sphere()
        self.add(title, sphere)
        g = self.triangle_mobs(view, angle_values=True)

        cap = self.swap(None, self.caption(r"Three great circles\dots"))
        self.play(LaggedStart(*[Create(c) for c in g["circles"]], lag_ratio=0.5), run_time=3)
        cap = self.swap(cap, self.caption(r"\dots cut out a \textbf{spherical triangle} $ABC$: "
                                          r"its sides are arcs of great circles."))
        self.add(g["labels"])
        self.play(LaggedStart(*[Create(s) for s in g["sides"]], lag_ratio=0.4), FadeIn(g["dots"]), run_time=3)
        self.wait(1.5)
        cap = self.swap(cap, self.caption(r"Its angles are the angles between the great circles at each corner."))
        self.add(g["angle_labels"])
        self.play(Create(g["arcs"]), run_time=2.5)
        self.wait(2)
        sdeg = np.degrees(ALPHA + BETA + GAMMA)
        cap = self.swap(cap, self.caption(rf"$\alpha+\beta+\gamma = {sdeg:.1f}^\circ$ \;---\; more than $180^\circ$!"))
        self.wait(2.5)
        T = tri_patch(A, B, C, TRI_COL, 0.55)
        cap = self.swap(cap, self.caption(r"Question: what is the area $T$ of the triangle, "
                                          r"in terms of $r$, $\alpha$, $\beta$, $\gamma$?", color=TRI_COL))
        self.play(FadeIn(T), run_time=1.5)
        self.wait(3)


# ================================================================ Venn helpers (2D)
def venn(center=ORIGIN, rad=1.25, fill=0.18):
    cs = [Circle(radius=rad, color=c, fill_color=c, fill_opacity=fill, stroke_width=4)
          for c in (SET_X, SET_Y, SET_Z)]
    cs[0].move_to(center + rad * 0.62 * np.array([-0.866, 0.5, 0]))
    cs[1].move_to(center + rad * 0.62 * np.array([0.866, 0.5, 0]))
    cs[2].move_to(center + rad * 0.62 * np.array([0, -1, 0]))
    labs = VGroup(
        MathTex("X", color=SET_X).next_to(cs[0], UL, buff=-0.25),
        MathTex("Y", color=SET_Y).next_to(cs[1], UR, buff=-0.25),
        MathTex("Z", color=SET_Z).next_to(cs[2], DOWN, buff=0.1))
    return VGroup(*cs), labs


def region_centers(center=ORIGIN, rad=1.25):
    k = rad * 0.62
    pX = center + k * np.array([-0.866, 0.5, 0])
    pY = center + k * np.array([0.866, 0.5, 0])
    pZ = center + k * np.array([0, -1, 0])
    c = center
    return {
        "X": pX + (pX - c) * 0.75, "Y": pY + (pY - c) * 0.75, "Z": pZ + (pZ - c) * 0.75,
        "XY": c + (pX + pY - 2 * c) * 0.75 + UP * 0.05, "YZ": c + (pY + pZ - 2 * c) * 0.75,
        "ZX": c + (pZ + pX - 2 * c) * 0.75, "XYZ": c,
    }


IE_FORMULA = (r"|X\cup Y\cup Z|", "=", r"|X|+|Y|+|Z|", r"-|X\cap Y|-|Y\cap Z|-|Z\cap X|",
              r"+|X\cap Y\cap Z|")


# ================================================================ Scene 3
class S3InclusionExclusion(Scene):
    def construct(self):
        head = title_bar(r"The Inclusion--Exclusion Principle")
        self.play(Write(head))
        words = VGroup(
            Tex(r"To measure the union of three sets:"),
            Tex(r"\textbf{add} the three sets, \textbf{subtract} the three pairwise overlaps,"),
            Tex(r"then \textbf{add back} the triple overlap."),
        ).scale(0.7).arrange(DOWN, buff=0.15).next_to(head, DOWN, buff=0.4)
        formula = MathTex(*IE_FORMULA).scale(0.8).next_to(words, DOWN, buff=0.35)
        formula[2].set_color(GREEN_B)
        formula[3].set_color(RED_B)
        formula[4].set_color(GREEN_B)
        self.play(FadeIn(words, shift=DOWN * 0.2), run_time=2)
        self.wait(1.5)
        self.play(Write(formula), run_time=3)
        self.wait(1.5)

        circles, labs = venn(center=LEFT * 3.2 + DOWN * 1.6, rad=1.05)
        self.play(LaggedStart(*[DrawBorderThenFill(c) for c in circles], lag_ratio=0.3), FadeIn(labs), run_time=2)

        # why every region is counted exactly once
        rc = region_centers(center=LEFT * 3.2 + DOWN * 1.6, rad=1.05)
        tallies = [
            ("X", r"\text{in one set: } 1 = 1"),
            ("XY", r"\text{in two sets: } 2-1 = 1"),
            ("XYZ", r"\text{in all three: } 3-3+1 = 1"),
        ]
        panel = VGroup()
        for i, (key, tex) in enumerate(tallies):
            dot = Dot(rc[key], color=WHITE, radius=0.07)
            line = MathTex(tex).scale(0.65)
            panel.add(VGroup(dot, line))
        lines = VGroup(*[p[1] for p in panel]).arrange(DOWN, aligned_edge=LEFT, buff=0.3)
        lines.move_to(RIGHT * 2.3 + DOWN * 1.6)
        note = Tex(r"Each point is counted exactly \emph{once} in total.", color=ACCENT).scale(0.65)
        note.next_to(lines, DOWN, buff=0.35)
        for p in panel:
            arrow = Arrow(p[0].get_center(), p[1].get_left(), buff=0.12, stroke_width=2,
                          color=GREY_B, max_tip_length_to_length_ratio=0.06)
            self.play(FadeIn(p[0], scale=2), GrowArrow(arrow), Write(p[1]), run_time=1.6)
            self.wait(1.2)
            self.play(FadeOut(arrow), run_time=0.4)
        self.play(Write(note))
        self.wait(3)


# ================================================================ Scene 4
REG = {"X": 5, "Y": 4, "Z": 6, "XY": 2, "YZ": 3, "ZX": 1, "XYZ": 2}


class S4Numbers(Scene):
    def construct(self):
        head = title_bar(r"Check it with numbers")
        self.add(head)
        center = LEFT * 3.6 + DOWN * 0.3
        circles, labs = venn(center=center, rad=1.55, fill=0.12)
        rc = region_centers(center=center, rad=1.55)
        nums = VGroup(*[MathTex(str(v)).scale(0.9).move_to(rc[k]) for k, v in REG.items()])
        cap = Tex(r"Each number is how many elements lie in that piece.", color=NOTE).scale(0.6)
        cap.to_edge(DOWN, buff=0.35)
        self.play(FadeIn(circles), FadeIn(labs), run_time=1.5)
        self.play(LaggedStart(*[FadeIn(n, scale=1.5) for n in nums], lag_ratio=0.15), FadeIn(cap), run_time=2.5)
        self.wait(1)

        def s(*keys):
            return [k for k in REG if all(x in k for x in keys)]

        rows = [
            (r"|X|", s("X"), SET_X), (r"|Y|", s("Y"), SET_Y), (r"|Z|", s("Z"), SET_Z),
            (r"|X\cap Y|", s("X", "Y"), WHITE), (r"|Y\cap Z|", s("Y", "Z"), WHITE),
            (r"|Z\cap X|", s("Z", "X"), WHITE), (r"|X\cap Y\cap Z|", s("X", "Y", "Z"), WHITE),
        ]
        table = VGroup()
        for name, keys, col in rows:
            vals = [REG[k] for k in keys]
            tex = name + "=" + "+".join(map(str, vals)) + "=" + str(sum(vals)) if len(vals) > 1 \
                else name + "=" + str(sum(vals))
            table.add(MathTex(tex, color=col).scale(0.62))
        table.arrange(DOWN, aligned_edge=LEFT, buff=0.16).move_to(RIGHT * 2.6 + UP * 0.9)
        for (name, keys, col), row in zip(rows, table):
            hl = VGroup(*[nums[list(REG).index(k)] for k in keys])
            self.play(Write(row), hl.animate.set_color(ACCENT), run_time=1.0)
            self.play(hl.animate.set_color(WHITE), run_time=0.35)
        self.wait(0.8)
        ie = MathTex(r"|X\cup Y\cup Z|", "=", "10+11+12", "-4-5-3", "+2", "=", "23").scale(0.72)
        ie[2].set_color(GREEN_B); ie[3].set_color(RED_B); ie[4].set_color(GREEN_B)
        ie.next_to(table, DOWN, buff=0.45)
        self.play(Write(ie), run_time=2.5)
        self.wait(1)
        direct = MathTex(r"\text{Direct count: }5+4+6+2+3+1+2=23\ \checkmark").scale(0.68).set_color(RIGHT_COL)
        direct.next_to(ie, DOWN, buff=0.35)
        self.play(*[n.animate.set_color(ACCENT) for n in nums], run_time=0.8)
        self.play(Write(direct), *[n.animate.set_color(WHITE) for n in nums], run_time=2)
        self.wait(3)


# ================================================================ Scene 5
class S5Lune(SphereScene):
    shift_left = 2.6

    def construct(self):
        phi, theta = 70 * DEGREES, -20 * DEGREES
        self.setup_camera(phi=phi, theta=theta)
        view = cam_dir(phi, theta)
        head = self.fixed(title_bar(r"Step 1: the area of a lune"))
        sphere = self.place(make_sphere(0.1))
        self.add(head, sphere)
        N, S = np.array([0, 0, 1.0]), np.array([0, 0, -1.0])
        lon0 = -60 * DEGREES
        th = ValueTracker(70 * DEGREES)

        def meridian(lon):
            return [np.array([np.cos(lat) * np.cos(lon), np.cos(lat) * np.sin(lon), np.sin(lat)])
                    for lat in np.linspace(PI / 2, -PI / 2, 60)]

        def lune_surface():
            t = max(th.get_value(), 0.02)
            return region(lambda s, u: R * 1.006 * np.array([np.sin(s) * np.cos(lon0 + u),
                                                              np.sin(s) * np.sin(lon0 + u), np.cos(s)]),
                          [0, PI], [0, t], ANGLE_COL, 0.7, res=(16, max(2, int(t / (TAU / 36)) + 1)))

        m0 = self.place(curve(meridian(lon0), GC_COL, 4, view=view))
        m1 = always_redraw(lambda: curve(meridian(lon0 + th.get_value()), GC_COL, 4, view=view).shift(self.off))
        lune_m = always_redraw(lambda: lune_surface().shift(self.off))
        poles = self.place(VGroup(Dot3D(N * R * 1.01, radius=0.05), Dot3D(S * R * 1.01, radius=0.05)))

        def theta_arc():
            t = th.get_value()
            pts = [np.array([np.sin(0.22) * np.cos(lon0 + u), np.sin(0.22) * np.sin(lon0 + u), np.cos(0.22)])
                   for u in np.linspace(0, t, 30)]
            return curve(pts, WHITE, 3, scale=R * 1.012)

        arc = always_redraw(lambda: theta_arc().shift(self.off))
        tlab = self.label3d(r"\theta", np.array([0.75, -0.2, R * 1.12]), WHITE, 0.8)

        txt = VGroup(
            Tex(r"A \textbf{lune}: the part of the sphere between"),
            Tex(r"two great half-circles that meet at"),
            Tex(r"opposite points, at an angle $\theta$."),
        ).scale(0.6).arrange(DOWN, aligned_edge=LEFT, buff=0.1).to_corner(UR, buff=0.5).shift(DOWN * 0.6)
        self.fixed(txt)
        self.play(FadeIn(poles), Create(m0), Create(m1), FadeIn(txt), run_time=2)
        self.play(FadeIn(lune_m), Create(arc), FadeIn(tlab), run_time=1.5)
        self.wait(1.5)

        p1 = MathTex(r"\text{Area}\ \propto\ \theta", color=WHITE).scale(0.75)
        p1.next_to(txt, DOWN, buff=0.5, aligned_edge=LEFT)
        self.fixed(p1)
        sub = Tex(r"Two copies side by side: angle $2\theta$, area doubled.",
                  color=NOTE).scale(0.5).next_to(p1, DOWN, buff=0.15, aligned_edge=LEFT)
        self.fixed(sub)
        self.play(Write(p1), FadeIn(sub))
        self.play(th.animate.set_value(140 * DEGREES), run_time=2.5)
        self.wait(1)
        p2 = MathTex(r"\theta=2\pi\ \Rightarrow\ \text{whole sphere}=4\pi r^2").scale(0.7)
        p2.next_to(sub, DOWN, buff=0.35, aligned_edge=LEFT)
        self.fixed(p2)
        self.play(th.animate.set_value(TAU - 0.001), run_time=3.5)
        self.play(Write(p2))
        self.wait(1.5)
        self.play(th.animate.set_value(70 * DEGREES), run_time=2.5)
        p3 = MathTex(r"\text{Area(lune)}", "=", r"\frac{\theta}{2\pi}\cdot 4\pi r^2", "=", r"2\theta r^2").scale(0.75)
        p3.next_to(p2, DOWN, buff=0.4, aligned_edge=LEFT)
        box = SurroundingRectangle(p3[4], color=ACCENT, buff=0.1)
        self.fixed(p3, box)
        self.play(Write(p3), run_time=2.5)
        self.play(Create(box), p3[4].animate.set_color(ACCENT))
        chk = MathTex(r"\text{check: }\theta=\pi\ \Rightarrow\ 2\pi r^2=\text{a hemisphere}",
                      color=RIGHT_COL).scale(0.6).next_to(p3, DOWN, buff=0.35, aligned_edge=LEFT)
        self.fixed(chk)
        self.play(th.animate.set_value(PI), FadeIn(chk), run_time=2)
        self.wait(3)


# ================================================================ Scene 6
class S6AreasObeyIE(Scene):
    def construct(self):
        head = title_bar(r"Step 2: areas obey Inclusion--Exclusion")
        self.add(head)
        circles, labs = venn(center=LEFT * 3.6 + UP * 0.45, rad=1.3, fill=0.35)
        self.play(FadeIn(circles), FadeIn(labs), run_time=1.5)
        l1 = Tex(r"Replace ``number of elements'' by ``area'':").scale(0.65)
        l2 = MathTex(r"|S|\;=\;\text{area of }S").scale(0.75).set_color(ACCENT)
        l3 = Tex(r"Area adds up over pieces that do not overlap,").scale(0.6)
        l4 = Tex(r"and the boundary curves themselves have zero area.").scale(0.6)
        l5 = Tex(r"So the same bookkeeping holds:").scale(0.65)
        grp = VGroup(l1, l2, l3, l4, l5).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        grp.move_to(RIGHT * 2.7 + UP * 1.2)
        for m in (l1, l2):
            self.play(Write(m), run_time=1.3)
        self.wait(1)
        # cut the Venn diagram into its 7 pieces
        self.play(circles.animate.set_fill(opacity=0.12), run_time=0.6)
        self.play(FadeIn(l3), FadeIn(l4), run_time=1.5)
        self.play(*[c.animate.set_stroke(width=8) for c in circles], run_time=0.6)
        self.play(*[c.animate.set_stroke(width=4) for c in circles], run_time=0.6)
        self.wait(1)
        self.play(FadeIn(l5))
        formula = MathTex(*IE_FORMULA).scale(0.72)
        formula[2].set_color(GREEN_B); formula[3].set_color(RED_B); formula[4].set_color(GREEN_B)
        formula.to_edge(DOWN, buff=0.85)
        self.play(Write(formula), run_time=2.5)
        note = Tex(r"$|\cdot|$ now means area.", color=NOTE).scale(0.55).next_to(formula, DOWN, buff=0.2)
        self.play(FadeIn(note))
        self.wait(3)


# ================================================================ Scene 7
def flip_about(u):
    """Rotation by pi about the unit axis u (through the sphere's centre)."""
    return lambda v: 2 * (v @ u) * u - v


class S7ThreeSets(SphereScene):
    shift_left = 2.6

    def construct(self):
        self.setup_camera()
        view = cam_dir()
        head = self.fixed(title_bar(r"Step 3: three sets, one for each great circle"))
        sphere = self.place(make_sphere(0.1))
        g = self.triangle_mobs(view)
        self.add(head, sphere, g["circles"], g["sides"], g["dots"], g["labels"], g["arcs"], g["angle_labels"])

        top = RIGHT * 3.25 + UP * 2.75

        def panel(*lines, color=WHITE, scale=0.58, anchor=None):
            m = VGroup(*[Tex(l, color=color).scale(scale) for l in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
            m.move_to(top if anchor is None else anchor, aligned_edge=UP)
            return self.fixed(m)

        nA = unit(np.cross(B, C)); nA *= np.sign(nA @ A)
        nB = unit(np.cross(C, A)); nB *= np.sign(nB @ B)
        nC = unit(np.cross(A, B)); nC *= np.sign(nC @ C)
        info = [("A", nA, SET_X, (B, C)), ("B", nB, SET_Y, (C, A)), ("C", nC, SET_Z, (A, B))]

        txt = panel(r"Each great circle cuts the sphere into two",
                    r"halves (hemispheres). For each one, keep",
                    r"the half that contains the triangle.")
        self.play(FadeIn(txt))
        self.wait(2)
        lines = VGroup()
        for name, n, col, (P, Q) in info:
            other = "".join(x for x in "ABC" if x != name)
            l = MathTex(r"H_" + name, r"=\text{side of circle }" + other + r"\text{ containing }" + name).scale(0.58)
            l[0].set_color(col)
            lines.add(l)
        lines.arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(txt, DOWN, buff=0.3, aligned_edge=LEFT)
        for (name, n, col, (P, Q)), l in zip(info, lines):
            hem = self.place(hemisphere(n, col, 0.4))
            gc = self.place(curve(great_circle_pts(P, Q), col, 6, view=view))
            self.fixed(l)
            self.play(Create(gc), run_time=1.2)
            self.play(FadeIn(hem), Write(l), run_time=1.6)
            self.wait(1.5)
            self.play(FadeOut(hem), FadeOut(gc), run_time=0.8)
        harea = MathTex(r"|H_A|=|H_B|=|H_C|=2\pi r^2").scale(0.62)
        harea.next_to(lines, DOWN, buff=0.25, aligned_edge=LEFT)
        self.fixed(harea)
        self.play(Write(harea))
        self.wait(2)

        # --- pairwise intersections are lunes
        sets_summary = VGroup(harea.copy()).move_to(top, aligned_edge=UP + LEFT).align_to(txt, LEFT)
        self.fixed(sets_summary)
        self.play(FadeOut(txt), FadeOut(lines), ReplacementTransform(harea, sets_summary), run_time=1.2)
        txt2 = Tex(r"Two of the sets overlap in a \textbf{lune}:").scale(0.58)
        txt2.next_to(sets_summary, DOWN, buff=0.35, aligned_edge=LEFT)
        self.fixed(txt2)
        self.play(FadeIn(txt2))
        pairs = [
            (r"|H_B\cap H_C|", r"\text{lune at }A", r"2\alpha r^2", (A, B, C)),
            (r"|H_C\cap H_A|", r"\text{lune at }B", r"2\beta r^2", (B, C, A)),
            (r"|H_A\cap H_B|", r"\text{lune at }C", r"2\gamma r^2", (C, A, B)),
        ]
        plines = VGroup(*[MathTex(a, "=", b, "=", c).scale(0.6) for a, b, c, _ in pairs])
        plines.arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(txt2, DOWN, buff=0.2, aligned_edge=LEFT)
        for (a, b, c, (P, Q, Rr)), pl in zip(pairs, plines):
            col = LUNE_COLS["ABC".index(b[-1])]
            L = self.place(lune(P, Q, Rr, col, 0.72))
            pl[4].set_color(col)
            self.fixed(pl)
            self.play(FadeIn(L), Write(pl), run_time=1.8)
            self.wait(1.5)
            self.play(FadeOut(L), run_time=0.7)
        lune_note = Tex(r"(a lune of angle $\theta$ has area $2\theta r^2$)", color=NOTE).scale(0.5)
        lune_note.next_to(plines, DOWN, buff=0.12, aligned_edge=LEFT)
        self.fixed(lune_note)
        self.play(FadeIn(lune_note))
        self.wait(0.8)

        # --- the triple intersection is the triangle
        T = self.place(tri_patch(A, B, C, TRI_COL, 0.9))
        tline = MathTex(r"|H_A\cap H_B\cap H_C|", "=", "T").scale(0.66).set_color(TRI_COL)
        tline.next_to(lune_note, DOWN, buff=0.3, aligned_edge=LEFT)
        self.fixed(tline)
        tcap = self.caption(r"All three sets overlap exactly in the triangle: the area we want.", color=TRI_COL)
        L3 = self.place(VGroup(*[lune(P, Q, Rr, col, 0.3) for (_, _, _, (P, Q, Rr)), col in zip(pairs, LUNE_COLS)]))
        self.play(FadeIn(L3), run_time=1.2)
        self.play(FadeIn(T), Write(tline), FadeIn(tcap), run_time=2)
        self.play(FadeOut(L3))
        self.wait(2.5)

        # --- the union: turn the sphere round to see what is missed
        ucap = self.caption(r"Which points lie in \emph{none} of the three sets? Turn the sphere round\dots")
        self.play(FadeOut(tcap), FadeIn(ucap))
        self.play(*[FadeOut(m) for m in (g["circles"], g["labels"], g["angle_labels"], g["arcs"])], run_time=0.6)
        up = np.cross(view, screen_right())
        centre = self.off
        body = VGroup(sphere, g["sides"], g["dots"], T)
        self.play(Rotate(body, PI, axis=up, about_point=centre), run_time=4)
        self.play(FadeOut(T), FadeOut(g["sides"]), FadeOut(g["dots"]), run_time=0.8)
        f = flip_about(unit(up))
        Ap, Bp, Cp = f(-A), f(-B), f(-C)          # where A', B', C' now sit
        circles2 = self.place(VGroup(*[curve(great_circle_pts(f(P), f(Q)), GC_COL, 1.6, view=view, back_opacity=0.1)
                                      for P, Q in [(B, C), (C, A), (A, B)]]).set_stroke(opacity=0.5))
        Tp = self.place(tri_patch(Ap, Bp, Cp, WHITE, 0.75))
        sidesp = self.place(VGroup(*[curve(slerp(P, Q), WHITE, 4) for P, Q in [(Ap, Bp), (Bp, Cp), (Cp, Ap)]]))
        Tplab = self.label3d(r"T'", unit(Ap + Bp + Cp) * R * 1.03, BLACK, 0.85)
        plabs = VGroup(*[self.label3d(n + "'", P * R * 1.13, WHITE, 0.6) for n, P in zip("ABC", (Ap, Bp, Cp))])
        self.play(Create(circles2), run_time=1.2)
        ucap2 = self.caption(r"Only the opposite triangle $T'=A'B'C'$ is missed.",
                             r"It is a copy of $T$ turned through the centre, so its area is also $T$.")
        self.play(FadeIn(Tp), Create(sidesp), FadeIn(Tplab), FadeIn(plabs), FadeOut(ucap), FadeIn(ucap2), run_time=2)
        uline = MathTex(r"|H_A\cup H_B\cup H_C|", "=", r"4\pi r^2-T").scale(0.66)
        uline.next_to(tline, DOWN, buff=0.25, aligned_edge=LEFT)
        self.fixed(uline)
        self.play(Write(uline), run_time=1.8)
        self.wait(3.5)


# ================================================================ Scene 8
class S8Algebra(Scene):
    def construct(self):
        head = title_bar(r"Step 4: put the pieces into Inclusion--Exclusion")
        self.add(head)
        l0 = MathTex(r"|H_A\cup H_B\cup H_C|", "=", r"|H_A|+|H_B|+|H_C|",
                     r"-|H_A\cap H_B|-|H_B\cap H_C|-|H_C\cap H_A|", r"+|H_A\cap H_B\cap H_C|").scale(0.68)
        l1 = MathTex(r"4\pi r^2-T", "=", r"3\cdot 2\pi r^2", r"-\left(2\gamma r^2+2\alpha r^2+2\beta r^2\right)",
                     r"+T").scale(0.8)
        l2 = MathTex(r"2T", "=", r"2r^2(\alpha+\beta+\gamma)-2\pi r^2").scale(0.8)
        l3 = MathTex(r"T", "=", r"r^2(\alpha+\beta+\gamma-\pi)").scale(1.05)
        l0.scale_to_fit_width(min(l0.width, 13.2))
        lines = VGroup(l0, l1, l2, l3).arrange(DOWN, buff=0.62).next_to(head, DOWN, buff=0.45)
        for m in (l0, l1):
            m[2].set_color(GREEN_B); m[3].set_color(RED_B); m[4].set_color(GREEN_B)
        self.play(Write(l0), run_time=3)
        self.wait(1)
        # braces naming the pieces
        b = [Brace(l0[k], DOWN, buff=0.05, color=GREY_B) for k in (0, 2, 3, 4)]
        bl = [MathTex(t, color=GREY_B).scale(0.5).next_to(br, DOWN, buff=0.05)
              for t, br in zip([r"4\pi r^2-T", r"3\ \text{hemispheres}", r"3\ \text{lunes}", r"T"], b)]
        self.play(*[GrowFromCenter(x) for x in b], *[FadeIn(x) for x in bl], run_time=1.5)
        self.wait(2)
        self.play(*[FadeOut(x) for x in b + bl], run_time=0.5)
        self.play(FadeIn(l1, shift=DOWN * 0.3), run_time=2)
        self.wait(2)
        note = Tex(r"add $T$ to both sides and use $6\pi r^2-4\pi r^2=2\pi r^2$", color=NOTE).scale(0.55)
        note.next_to(l2, DOWN, buff=0.08)
        self.play(Write(l2), FadeIn(note), run_time=2)
        self.wait(1.5)
        self.play(Write(l3), run_time=2)
        box = SurroundingRectangle(l3, color=ACCENT, buff=0.18)
        self.play(Create(box), l3.animate.set_color(ACCENT))
        self.wait(1.5)
        excess = Tex(r"The angles add up to \emph{more} than $\pi$; the excess times $r^2$ is the area.",
                     color=WHITE).scale(0.6).next_to(box, DOWN, buff=0.35)
        self.play(FadeIn(excess))
        self.wait(2)
        s = np.degrees(ALPHA + BETA + GAMMA)
        E = ALPHA + BETA + GAMMA - PI
        ex = MathTex(rf"\text{{Our triangle: }}\alpha+\beta+\gamma={s:.2f}^\circ\ \Rightarrow\ "
                     rf"T=r^2\cdot {np.degrees(E):.2f}^\circ\cdot\tfrac{{\pi}}{{180^\circ}}\approx {E:.3f}\,r^2"
                     ).scale(0.62).next_to(excess, DOWN, buff=0.3)
        self.play(Write(ex), run_time=2.5)
        self.wait(3.5)


# ================================================================ Scene 8b
class S8bRightTriangle(SphereScene):
    """Check: the octant triangle has three right angles and is 1/8 of the sphere."""
    shift_left = 2.6

    def construct(self):
        phi, theta = np.arccos(1 / np.sqrt(3)), 45 * DEGREES   # look straight down (1,1,1)
        self.setup_camera(phi=phi, theta=theta)
        view = cam_dir(phi, theta)
        head = self.fixed(title_bar(r"Check: ``the most right triangle in the world''"))
        sphere = self.place(make_sphere(0.1))
        self.add(head, sphere)
        P1, P2, P3 = np.array([1.0, 0, 0]), np.array([0, 1.0, 0]), np.array([0, 0, 1.0])

        circles = self.place(VGroup(*[curve(great_circle_pts(P, Q), GC_COL, 1.8, view=view, back_opacity=0.15)
                                      for P, Q in [(P1, P2), (P2, P3), (P3, P1)]]).set_stroke(opacity=0.6))
        sides = self.place(VGroup(*[curve(slerp(P, Q), GC_COL, 5) for P, Q in [(P1, P2), (P2, P3), (P3, P1)]]))
        dots = self.place(VGroup(*[Dot3D(P * R * 1.01, radius=0.05, color=WHITE) for P in (P1, P2, P3)]))
        labs = VGroup(*[self.label3d(n, P * R * 1.14) for n, P in zip("ABC", (P1, P2, P3))])

        txt = VGroup(Tex(r"Corners on the three axes:"),
                     Tex(r"every angle is a right angle.")).scale(0.6).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        txt.move_to(RIGHT * 3.3 + UP * 2.6, aligned_edge=UP)
        self.fixed(txt)
        self.play(Create(circles), FadeIn(txt), run_time=2)
        self.play(LaggedStart(*[Create(x) for x in sides], lag_ratio=0.4), FadeIn(dots), FadeIn(labs), run_time=2.5)

        # right-angle marks: small squares on the sphere at each corner
        marks = VGroup()
        for P, Q, Rr in [(P1, P2, P3), (P2, P3, P1), (P3, P1, P2)]:
            d = 0.16
            a = unit(P + d * tangent(P, Q))
            c = unit(P + d * tangent(P, Rr))
            b = unit(P + d * (tangent(P, Q) + tangent(P, Rr)))
            marks.add(curve([a, b, c], WHITE, 3, scale=R * 1.012))
        self.place(marks)
        T = self.place(tri_patch(P1, P2, P3, TRI_COL, 0.6))
        self.play(Create(marks), FadeIn(T), run_time=1.5)

        eqs = VGroup(
            MathTex(r"\alpha=\beta=\gamma=90^\circ=\tfrac{\pi}{2}"),
            MathTex(r"T=r^2\left(3\cdot\tfrac{\pi}{2}-\pi\right)=\tfrac{\pi}{2}\,r^2"),
            MathTex(r"\frac{T}{4\pi r^2}=\frac{\pi/2}{4\pi}=\frac18=0.125"),
        ).scale(0.68).arrange(DOWN, aligned_edge=LEFT, buff=0.32).next_to(txt, DOWN, buff=0.45, aligned_edge=LEFT)
        self.fixed(*eqs)
        for e in eqs:
            self.play(Write(e), run_time=1.6)
            self.wait(1)
        box = SurroundingRectangle(eqs[2], color=ACCENT, buff=0.1)
        self.fixed(box)
        self.play(Create(box))
        self.wait(1)

        see = VGroup(Tex(r"And we can see it: the three great circles"),
                     Tex(r"cut the sphere into 8 equal copies.")).scale(0.6).arrange(DOWN, aligned_edge=LEFT, buff=0.1)
        see.next_to(eqs, DOWN, buff=0.45, aligned_edge=LEFT)
        self.fixed(see)
        copies = VGroup()
        for sx in (1, -1):
            for sy in (1, -1):
                for sz in (1, -1):
                    if (sx, sy, sz) == (1, 1, 1):
                        continue
                    Q1, Q2, Q3 = sx * P1, sy * P2, sz * P3
                    if (Q1 @ view + Q2 @ view + Q3 @ view) > -0.2:   # copies we can see
                        copies.add(tri_patch(Q1, Q2, Q3, TRI_COL, 0.22))
        self.place(copies)
        self.play(FadeIn(see), LaggedStart(*[FadeIn(c) for c in copies], lag_ratio=0.3), run_time=2.5)
        ok = MathTex(r"\tfrac18 \text{ of the sphere}\ \checkmark", color=RIGHT_COL).scale(0.7)
        ok.next_to(see, DOWN, buff=0.3, aligned_edge=LEFT)
        self.fixed(ok)
        self.play(Write(ok))
        self.wait(3)


# ================================================================ Scene 9
class S9Check(SphereScene):
    shift_left = 2.6

    def construct(self):
        self.setup_camera()
        view = cam_dir()
        head = self.fixed(title_bar(r"Check: throw random points at the sphere"))
        sphere = self.place(make_sphere(0.1))
        g = self.triangle_mobs(view, labels=False, angles=False)
        self.add(head, sphere, g["sides"])

        rng = np.random.default_rng(2026)   # same stream as production/verify.py
        X = rng.normal(size=(4_000_000, 3))
        X /= np.linalg.norm(X, axis=1)[:, None]
        nA = np.cross(B, C); nA *= np.sign(nA @ A)
        nB = np.cross(C, A); nB *= np.sign(nB @ B)
        nC = np.cross(A, B); nC *= np.sign(nC @ C)
        inside = (X @ nA > 0) & (X @ nB > 0) & (X @ nC > 0)

        first = X[:1500]
        shown = [(p, ins) for p, ins in zip(first, inside[:1500]) if p @ view > 0.15]
        dots = VGroup(*[Dot3D(p * R * 1.012, radius=0.022, color=TRI_COL if ins else GREY_B,
                              resolution=(3, 3)) for p, ins in shown]).shift(self.off)

        expl = VGroup(
            Tex(r"Random points, uniform on the sphere:"),
            MathTex(r"T\approx 4\pi r^2\times\frac{\#\text{ inside }T}{n}"),
        ).scale(0.6).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        expl.move_to(RIGHT * 3.0 + UP * 2.1, aligned_edge=UP)
        self.fixed(expl)
        self.play(FadeIn(expl))
        self.play(LaggedStart(*[FadeIn(d) for d in dots], lag_ratio=0.004), run_time=4)

        rows = VGroup(MathTex(r"n", r"\#\text{ inside}", r"T/r^2\approx").scale(0.6))
        for n in (100, 1_000, 10_000, 100_000, 1_000_000):
            h = int(inside[:n].sum())
            rows.add(MathTex(f"{n:,}".replace(",", r"{,}"), str(h), f"{4*np.pi*h/n:.4f}").scale(0.6))
        # align columns
        for row in rows:
            row[0].move_to(np.array([0, 0, 0])); row[1].move_to(np.array([1.9, 0, 0])); row[2].move_to(np.array([3.6, 0, 0]))
        rows.arrange(DOWN, buff=0.18)
        for row in rows:
            row[0].set_x(0, direction=RIGHT); row[1].set_x(1.9); row[2].set_x(3.6)
        rows.next_to(expl, DOWN, buff=0.4, aligned_edge=LEFT)
        self.fixed(rows)
        self.play(FadeIn(rows[0]))
        for row in rows[1:]:
            self.play(FadeIn(row, shift=DOWN * 0.1), run_time=0.9)
            self.wait(0.4)
        E = ALPHA + BETA + GAMMA - PI
        exact = MathTex(rf"\text{{Girard: }}\alpha+\beta+\gamma-\pi={E:.4f}\ \checkmark", color=RIGHT_COL).scale(0.65)
        exact.next_to(rows, DOWN, buff=0.4, aligned_edge=LEFT)
        self.fixed(exact)
        self.play(Write(exact), run_time=1.8)
        foot = self.caption(rf"Drawn: {len(shown)} of the first 1{{,}}500 points (those facing us).", color=NOTE, scale=0.5)
        self.play(FadeIn(foot))
        self.wait(3.5)


# ================================================================ Scene 11 (extension)
class S11Polygon(Scene):
    """Extension: spherical polygon, derived by equations only (about 5 s)."""
    def construct(self):
        head = title_bar(r"Extension: a spherical polygon with $n$ sides")
        self.add(head)
        given = MathTex(r"\text{corners } P_1,\dots,P_n,\quad \text{angles } \alpha_1,\dots,\alpha_n",
                        color=NOTE).scale(0.65)
        e1 = MathTex(r"R", "=", r"T_1\cup T_2\cup\dots\cup T_{n-2}",
                     r"\quad(\text{cut from }P_1\text{ into }n-2\text{ triangles})").scale(0.72)
        e2 = MathTex(r"\text{Area}(R)", "=", r"\sum_{k=1}^{n-2} r^2\left(a_k+b_k+c_k-\pi\right)").scale(0.72)
        e3 = MathTex(r"\sum_{k=1}^{n-2}\left(a_k+b_k+c_k\right)", "=", r"\alpha_1+\alpha_2+\dots+\alpha_n").scale(0.72)
        e4 = MathTex(r"\text{Area}(R)", "=", r"r^2\Big(\alpha_1+\alpha_2+\dots+\alpha_n-(n-2)\pi\Big)").scale(0.85)
        e1[3].set_color(NOTE).scale(0.8)
        grp = VGroup(given, e1, e2, e3, e4).arrange(DOWN, buff=0.38).next_to(head, DOWN, buff=0.45)
        self.add(given)
        for e in (e1, e2, e3):
            self.play(Write(e), run_time=1.0)
            self.wait(0.15)
        self.play(Write(e4), run_time=1.1)
        box = SurroundingRectangle(e4, color=ACCENT, buff=0.15)
        n3 = MathTex(r"n=3:\ \ r^2(\alpha+\beta+\gamma-\pi)\ \checkmark", color=RIGHT_COL).scale(0.65)
        n3.next_to(box, DOWN, buff=0.3)
        self.play(Create(box), e4.animate.set_color(ACCENT), FadeIn(n3), run_time=0.6)
        self.wait(2)


# ================================================================ Scene 10
class S10Credits(Scene):
    def construct(self):
        head = Tex(r"Area of a spherical triangle").scale(0.9).to_edge(UP, buff=0.5)
        res = MathTex(r"T=r^2(\alpha+\beta+\gamma-\pi)", color=ACCENT).scale(0.9).next_to(head, DOWN, buff=0.4)
        lines = VGroup(
            Tex(r"\textbf{Sources}"),
            Tex(r"Inclusion--exclusion principle (and its form for areas/measures) --- Wikipedia"),
            Tex(r"Area of a lune, $2\theta R^2$ --- J.~C.~Polking, \emph{Geometry of the Sphere}, part 3 (Rice University, 1999)"),
            Tex(r"Girard's theorem by lunes --- J.~C.~Polking, \emph{Geometry of the Sphere}, part 4 (Rice University, 1999)"),
            Tex(r"Girard's theorem and spherical excess --- Wikipedia, \emph{Spherical trigonometry}"),
            Tex(r"The hemisphere form of the argument was checked numerically in \texttt{production/verify.py}."),
            Tex(r"Made with Manim Community v0.22.1"),
        ).scale(0.5).arrange(DOWN, buff=0.22).next_to(res, DOWN, buff=0.6)
        lines[0].scale(1.2)
        lines[-2:].set_color(NOTE)
        self.play(FadeIn(head), Write(res))
        self.play(LaggedStart(*[FadeIn(l) for l in lines], lag_ratio=0.25), run_time=3)
        self.wait(4)
