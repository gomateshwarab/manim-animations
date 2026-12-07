"""Area of a Circle: nested rings unwrap into a triangle.

A disk is cut into thin rings. Each ring is sliced at the bottom and
straightened into a strip of length 2*pi*rho. Stacked, the strips form a
triangle with base 2*pi*r and height r, so A = 1/2 * (2*pi*r) * r = pi*r^2.

Render (no LaTeX needed):
    manim -qm circle_area_unwrapped.py CircleAreaUnwrapped
"""
import numpy as np
from manim import (
    DEGREES, PI, UP, DOWN, LEFT, RIGHT, OUT,
    AnimationGroup, Create, FadeIn, FadeOut, LaggedStart, Line, ThreeDAxes,
    Text, ThreeDScene, ValueTracker, VGroup, VMobject, Write, always_redraw,
    linear, smooth, rate_functions,
)

BG = "#0b1626"
TAN = "#E3A55B"
TAN_EDGE = "#F7DDB3"
CYAN = "#5CE1E6"
GRID = "#2a3b55"
SERIF = "DejaVu Serif"

R = 1.8          # disk radius
N = 14           # number of rings
DR = R / N       # ring thickness
SAMPLES = 90     # points per ring edge
LIFT = 0.9       # how high a ring arcs while it unrolls


def ring_points(rho, t):
    """Outline of the ring with outer radius rho, unrolled by fraction t.

    The ring is cut at its bottom point (0, -rho). Unrolling keeps that end
    pinned and lowers the curvature from 1/rho to 0, so the outer edge always
    has length 2*pi*rho. At t = 1 it is a strip lying along y = -rho, from
    x = 0 to x = 2*pi*rho.
    """
    length = 2 * PI * rho
    s = np.linspace(0, length, SAMPLES)
    k = (1 - t) / rho                       # curvature
    z = LIFT * np.sin(PI * t) * (rho / R)   # arc up mid-unroll, land flat
    if k < 1e-6:
        outer = np.stack([s, np.full_like(s, -rho), np.full_like(s, z)], 1)
        inner = outer + np.array([0, DR, 0])
    else:
        # Arc of curvature k tangent to y = -rho at the origin of s.
        cy = -rho + 1 / k
        ang = k * s
        outer = np.stack([np.sin(ang) / k, -rho + 2 * np.sin(ang / 2) ** 2 / k,
                          np.full_like(s, z)], 1)
        ri = 1 / k - DR
        inner = np.stack([ri * np.sin(ang), cy - ri * np.cos(ang),
                          np.full_like(s, z)], 1)
    return np.vstack([outer, inner[::-1], outer[:1]])


def make_ring(rho, tracker, i):
    def build():
        m = VMobject()
        m.set_points_as_corners(ring_points(rho, tracker.get_value()))
        # The same colour lighter toward the centre, like the original.
        fill = TAN if i % 2 else "#D99A52"
        m.set_fill(fill, opacity=0.95).set_stroke(TAN_EDGE, width=1.2)
        return m
    return always_redraw(build)


class CircleAreaUnwrapped(ThreeDScene):
    def construct(self):
        self.camera.background_color = BG
        self.set_camera_orientation(phi=62 * DEGREES, theta=-62 * DEGREES, zoom=1.15)

        # --- stage: faint grid and axes ------------------------------------
        grid = VGroup(*[
            Line([x, -6, 0], [x, 6, 0]) for x in np.arange(-6, 15, 1)
        ], *[
            Line([-6, y, 0], [15, y, 0]) for y in np.arange(-6, 7, 1)
        ]).set_stroke(GRID, width=1, opacity=0.6)
        axes = ThreeDAxes(x_range=[-4, 13], y_range=[-5, 5], z_range=[-2, 2],
                          x_length=17, y_length=10, z_length=4, tips=False)
        axes.set_stroke("#8a9bb5", width=1.2, opacity=0.6)

        title = Text("Area of a Circle", font=SERIF, font_size=34).to_edge(UP, buff=0.3)
        self.add_fixed_in_frame_mobjects(title)
        self.remove(title)
        self.play(FadeIn(grid), Create(axes), Write(title), run_time=1.5)

        # --- the disk as nested rings ------------------------------------
        trackers = [ValueTracker(0) for _ in range(N)]
        radii = [DR * (i + 1) for i in range(N)]
        rings = [make_ring(rho, trk, i) for i, (rho, trk) in enumerate(zip(radii, trackers))]
        self.play(LaggedStart(*[FadeIn(r, scale=0.6) for r in rings], lag_ratio=0.12),
                  run_time=2.5)
        self.begin_ambient_camera_rotation(rate=0.06)
        self.wait(0.5)

        # --- one ring is a thin strip: dA ~ 2*pi*rho * d(rho) ------------------
        k = 9
        hi = VMobject().set_points_as_corners(ring_points(radii[k], 0)).shift(OUT * 0.01)
        hi.set_fill(CYAN, opacity=0.35).set_stroke(CYAN, width=3)
        radius = Line([0, 0, 0.02], [radii[k] * np.cos(-PI / 4), radii[k] * np.sin(-PI / 4), 0.02])
        radius.set_stroke(CYAN, width=3)
        rho_lbl = Text("ρ", font=SERIF, font_size=28, color=CYAN).move_to(
            radius.get_center() + np.array([0.25, 0.15, 0.05]))
        dA = Text("dA ≈ 2πρ · dρ", font=SERIF, font_size=30).to_edge(DOWN, buff=0.4)
        self.add_fixed_in_frame_mobjects(dA)
        self.remove(dA)
        self.play(FadeIn(hi), Create(radius), FadeIn(rho_lbl), Write(dA), run_time=1.5)
        self.wait(2)
        self.play(FadeOut(hi), FadeOut(radius), FadeOut(rho_lbl), FadeOut(dA), run_time=1)

        # --- cut along the bottom radius -----------------------------------
        cut = Line([0, 0, 0.03], [0, -R, 0.03]).set_stroke(CYAN, width=4)
        self.play(Create(cut), run_time=0.8)

        # Faint ghosts of the original circles stay behind as a reference.
        ghosts = VGroup(*[
            VMobject().set_points_as_corners(ring_points(rho, 0)[:SAMPLES])
            for rho in radii[1::2]
        ]).set_stroke("#8a9bb5", width=1, opacity=0.35).set_fill(opacity=0)
        self.add(ghosts)
        self.bring_to_back(ghosts, grid)

        # --- unwrap: outer rings first, every ring arcs up and lands flat -----
        self.stop_ambient_camera_rotation()
        unroll = AnimationGroup(*[
            trk.animate(rate_func=smooth).set_value(1) for trk in reversed(trackers)
        ], lag_ratio=0.08)
        self.play(FadeOut(cut), run_time=0.4)
        self.move_camera(phi=50 * DEGREES, theta=-82 * DEGREES, zoom=0.85,
                         frame_center=np.array([PI * R - 0.6, -R / 2, 0]),
                         added_anims=[unroll], run_time=7, rate_func=linear)
        for r in rings:
            r.clear_updaters()

        # --- read off the triangle -----------------------------------------
        apex, corner, tip = (np.array([0, 0, 0.03]), np.array([0, -R, 0.03]),
                             np.array([2 * PI * R, -R, 0.03]))
        hyp = Line(apex, tip).set_stroke(CYAN, width=5)
        base = Line(corner, tip).set_stroke(CYAN, width=3)
        height = Line(apex, corner).set_stroke(CYAN, width=3)
        base_lbl = Text("2πr", font=SERIF, font_size=34, color=CYAN).move_to(
            [PI * R, -R - 0.45, 0.03])
        h_lbl = Text("r", font=SERIF, font_size=34, color=CYAN).move_to([-0.4, -R / 2, 0.03])
        self.play(Create(hyp), run_time=1.2)
        self.play(Create(base), Create(height), FadeIn(base_lbl), FadeIn(h_lbl), run_time=1.2)

        formula = Text("A = ½ · 2πr · r = πr²", font=SERIF, font_size=34).to_edge(DOWN, buff=0.4)
        self.add_fixed_in_frame_mobjects(formula)
        self.remove(formula)
        self.play(Write(formula), run_time=1.5)

        # --- final orbit -----------------------------------------------------
        self.move_camera(phi=38 * DEGREES, theta=-100 * DEGREES, zoom=0.9,
                         run_time=4, rate_func=rate_functions.ease_in_out_sine)
        self.wait(1.5)
