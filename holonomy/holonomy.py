"""HOLONOMY — silent 48-second film; render class: Holonomy.

Self-contained Manim Community Edition source, written in the style of
THE THIRD SIDE. An arrow is carried around a geodesic triangle that covers
one octant of a unit sphere. It is never turned, yet it comes home turned
by 90°, which is the curvature the loop encloses (Gauss–Bonnet). The same
loop on flat paper gives no turn.
"""

from manim import *
import numpy as np


class Holonomy(ThreeDScene):
    def construct(self):
        self.camera.background_color = "#080F20"
        teal, gold, lavender = "#42DDD0", "#FFD17A", "#B9A5FF"
        ivory, white, wire_color = "#F7F4E9", "#F0F3FA", "#64758F"

        R = 2.4                       # drawn radius of the unit sphere
        PHI, THETA = 62 * DEGREES, 26 * DEGREES
        self.set_camera_orientation(phi=PHI, theta=THETA)
        view = np.array([np.sin(PHI) * np.cos(THETA),
                         np.sin(PHI) * np.sin(THETA), np.cos(PHI)])

        def unit(v):
            v = np.asarray(v, dtype=float)
            return v / np.linalg.norm(v)

        # ---------- text helpers (fixed in frame, introduced by FadeIn) ----------
        def caption(words, y=-2.95, size=30, colors=None):
            obj = Text(words, font="Inter", font_size=size, color=white,
                       t2c=colors or {}, disable_ligatures=True)
            max_height = 0.46 if size <= 26 else 0.60
            obj.scale(min(1.0, 12.5 / max(obj.width, 0.001),
                          max_height / max(obj.height, 0.001)))
            obj.move_to([0, y, 0]).set_z_index(20)
            self.add_fixed_in_frame_mobjects(obj)
            self.remove(obj)
            return obj

        def replace(old, new, duration=0.6):
            return Succession(FadeOut(old, run_time=duration / 2),
                              FadeIn(new, run_time=duration / 2),
                              rate_func=linear)

        # ---------- blueprint wireframe with hidden-line fading ----------
        def wire(fn, t0, t1, samples=120, width=1.1, front=0.42, back=0.07,
                 color=wire_color):
            pts = [fn(t) for t in np.linspace(t0, t1, samples)]
            runs, current, facing = [], [pts[0]], np.dot(pts[0], view) >= 0
            for q in pts[1:]:
                f = np.dot(q, view) >= 0
                current.append(q)
                if f != facing:
                    runs.append((facing, current))
                    current, facing = [q], f
            runs.append((facing, current))
            group = VGroup()
            for is_front, run in runs:
                if len(run) < 2:
                    continue
                seg = VMobject(stroke_color=color, stroke_width=width,
                               stroke_opacity=front if is_front else back)
                seg.set_points_as_corners(run)
                group.add(seg.set_z_index(-5 if is_front else -8))
            return group

        def sph(lon, colat):
            return R * np.array([np.sin(colat) * np.cos(lon),
                                 np.sin(colat) * np.sin(lon), np.cos(colat)])

        sphere = VGroup()
        for k in range(1, 12):                       # parallels every 15°
            c = k * PI / 12
            sphere.add(wire(lambda t, c=c: sph(t, c), 0, TAU, 160))
        for k in range(12):                          # meridians every 15°
            lon = k * PI / 12
            sphere.add(wire(lambda t, lon=lon: sph(lon, t), 0, TAU, 160))
        e1 = unit(np.cross(view, OUT))
        e2 = np.cross(view, e1)
        rim = ParametricFunction(lambda t: R * (np.cos(t) * e1 + np.sin(t) * e2),
                                 t_range=[0, TAU], color=wire_color,
                                 stroke_width=1.8, stroke_opacity=0.75)
        sphere.add(rim.set_z_index(-4))

        # ---------- the octant triangle: A on the equator, B 90° east, N pole ----------
        A, B, N = sph(0, PI / 2), sph(PI / 2, PI / 2), sph(0, 0)

        def leg_a(s):  # A -> B along the equator
            return R * np.array([np.cos(s), np.sin(s), 0.0])

        def leg_b(s):  # B -> N up the meridian at 90°
            return R * np.array([0.0, np.cos(s), np.sin(s)])

        def leg_c(s):  # N -> A down the home meridian
            return R * np.array([np.sin(s), 0.0, np.cos(s)])

        # Parallel transport along each geodesic, worked out by hand:
        # leg a keeps "north", leg b keeps "along the path", leg c keeps "west".
        def carry_a(s):
            return OUT

        def carry_b(s):
            return np.array([0.0, -np.sin(s), np.cos(s)])

        def carry_c(s):
            return np.array([0.0, -1.0, 0.0])

        def path(fn, color=ivory, width=2.0, opacity=0.9, dashed=True):
            curve = ParametricFunction(fn, t_range=[0, PI / 2],
                                       stroke_width=width, color=color,
                                       stroke_opacity=opacity)
            if dashed:
                curve = DashedVMobject(curve, num_dashes=28, dashed_ratio=0.55)
            return curve.set_z_index(2)

        dashed_legs = VGroup(path(leg_a), path(leg_b), path(leg_c))
        solid_legs = [path(fn, gold, 3.4, 1.0, dashed=False)
                      for fn in (leg_a, leg_b, leg_c)]
        corners = VGroup(*[
            Dot3D(q * 1.003, radius=0.04, color=ivory, resolution=(8, 16))
            .set_z_index(6) for q in (A, B, N)
        ])

        # ---------- arrows drawn as flat glyphs that always face the camera ----------
        def arrow_points(base, direction, length=0.78):
            u = unit(direction)
            side = np.cross(u, view)
            side = unit(side) if np.linalg.norm(side) > 1e-6 else unit(np.cross(u, OUT))
            tip_len, tip_w = 0.19, 0.085
            end = base + length * u
            neck = end - tip_len * u
            return base, neck, end, neck + tip_w * side, neck - tip_w * side

        def make_arrow(base, direction, color=gold, opacity=1.0, width=3.6):
            b, neck, end, l, r = arrow_points(base, direction)
            shaft = Line(b, neck, color=color, stroke_width=width,
                         stroke_opacity=opacity)
            tip = Polygon(end, l, r, color=color, fill_color=color,
                          fill_opacity=opacity, stroke_width=0)
            return VGroup(shaft, tip).set_z_index(7)

        def set_arrow(arrow, base, direction):
            b, neck, end, l, r = arrow_points(base, direction)
            arrow[0].put_start_and_end_on(b, neck)
            arrow[1].set_points_as_corners([end, l, r, end])

        def ghost(base, direction):
            return make_arrow(base, direction, color=gold, opacity=0.0, width=2.2)

        def carry(arrow, fn, transport, run_time, marks=(0.25, 0.5, 0.75)):
            ghosts = VGroup(*[ghost(fn(m * PI / 2), transport(m * PI / 2))
                              for m in marks])
            self.add(ghosts)

            def update(group, alpha):
                s = alpha * PI / 2
                set_arrow(group[0], fn(s), transport(s))
                for g, m in zip(group[1], marks):
                    if alpha >= m:
                        g[0].set_stroke(opacity=0.32)
                        g[1].set_fill(opacity=0.32)
            return ghosts, UpdateFromAlphaFunc(VGroup(arrow, ghosts), update,
                                               run_time=run_time,
                                               rate_func=smooth)

        # ---------- captions ----------
        title = caption("HOLONOMY", y=3.13, size=34)
        sphere_cap = caption("A unit sphere: curvature K = 1 everywhere",
                             size=27, colors={"K = 1": lavender})
        loop_cap = caption("Three great-circle arcs fence off one eighth of it",
                           size=27)
        carry_head = caption("Carry an arrow. Never turn it.", y=3.13, size=29)
        leg1 = caption("Leg 1 · along the equator · the arrow points north",
                       size=27, colors={"Leg 1": gold})
        leg2 = caption("Leg 2 · up to the pole · the arrow points along the path",
                       size=27, colors={"Leg 2": gold})
        leg3 = caption("Leg 3 · back down · the arrow keeps pointing west",
                       size=27, colors={"Leg 3": gold})
        home_head = caption("Home again, turned anyway", y=3.13, size=29)
        home_cap = caption("Start: north.  Finish: west.  α = 90°",
                           colors={"α = 90°": gold})
        gb_head = caption("The turn is the curvature inside", y=3.13, size=29)
        gb_rule = caption("α = ∬ K dA", colors={"α": gold, "K": lavender})
        gb_value = caption("α = 1 · (4π ÷ 8) = π/2 = 90°",
                           colors={"α": gold, "(4π ÷ 8)": lavender,
                                   "90°": gold})
        flat_head = caption("Control: the same loop on flat paper", y=3.13,
                            size=29)
        flat_cap = caption("K = 0, so α = 0 · the arrow comes home unchanged",
                           size=27, colors={"K = 0": lavender, "α = 0": gold})
        hero_title = caption("HOLONOMY", y=3.13, size=34)
        hero_1 = caption("A closed loop turns what it carries", y=-2.72,
                         size=24)
        hero_2 = caption("α = ∬ K dA = π/2 = 90°", y=-3.28,
                         colors={"α": gold, "K": lavender, "90°": gold})

        # s01 | 0–4: the sphere is drawn like drafting film.
        self.play(FadeIn(title, run_time=0.6),
                  Create(sphere, lag_ratio=0.02, run_time=2.4))
        self.play(FadeIn(sphere_cap, run_time=0.5))
        self.wait(1.0)

        # s02 | 4–7: the loop is constructed from three geodesics.
        self.play(replace(sphere_cap, loop_cap, 0.6),
                  Create(dashed_legs, lag_ratio=0.6, run_time=2.4),
                  FadeIn(corners, run_time=0.6))
        self.wait(1.0)

        # s03 | 7–12.5: leg 1, along the equator.
        arrow = make_arrow(A, carry_a(0))
        start_mark = make_arrow(A, carry_a(0), color=ivory, opacity=0.55,
                                width=2.4)
        self.play(replace(title, carry_head, 0.6),
                  replace(loop_cap, leg1, 0.6),
                  GrowFromPoint(arrow, A, run_time=0.8))
        self.add(start_mark)
        ghosts_a, move_a = carry(arrow, leg_a, carry_a, 3.6)
        self.play(move_a, Create(solid_legs[0], run_time=3.6,
                                 rate_func=smooth))
        self.wait(0.8)

        # s04 | 12.5–18: leg 2, up the meridian to the pole.
        ghosts_b, move_b = carry(arrow, leg_b, carry_b, 3.8)
        self.play(replace(leg1, leg2, 0.6))
        self.play(move_b, Create(solid_legs[1], run_time=3.8,
                                 rate_func=smooth))
        self.wait(0.8)

        # s05 | 18–23: leg 3, down the home meridian.
        ghosts_c, move_c = carry(arrow, leg_c, carry_c, 3.8)
        self.play(replace(leg2, leg3, 0.6))
        self.play(move_c, Create(solid_legs[2], run_time=3.8,
                                 rate_func=smooth))
        self.wait(0.8)

        # s06 | 23–28: home, compare the start and the finish arrows.
        arc_r = 0.30
        angle_arc = ParametricFunction(
            lambda t: A * 1.002 + arc_r * (np.cos(t) * OUT + np.sin(t) * DOWN),
            t_range=[0, PI / 2], color=gold, stroke_width=2.2).set_z_index(6)
        self.play(replace(carry_head, home_head, 0.6),
                  replace(leg3, home_cap, 0.6),
                  start_mark[0].animate.set_stroke(opacity=1.0),
                  start_mark[1].animate.set_fill(opacity=1.0))
        self.play(Create(angle_arc, run_time=1.2))
        self.wait(2.6)

        # s07 | 28–34: Gauss–Bonnet, the turn equals the enclosed area.
        patch = Surface(lambda u, v: 1.001 * sph(u, v),
                        u_range=[0, PI / 2], v_range=[0.0001, PI / 2],
                        resolution=(10, 10), checkerboard_colors=False,
                        fill_color=lavender, fill_opacity=0.0,
                        stroke_width=0).set_z_index(-2)
        self.add(patch)
        self.play(replace(home_head, gb_head, 0.6),
                  replace(home_cap, gb_rule, 0.6),
                  patch.animate.set_fill(lavender, opacity=0.22),
                  run_time=1.2)
        self.wait(1.6)
        self.play(replace(gb_rule, gb_value, 0.6))
        self.wait(2.6)

        # s08 | 34–43: the control experiment on flat paper.
        sphere_scene = VGroup(sphere, dashed_legs, *solid_legs, corners,
                              ghosts_a, ghosts_b, ghosts_c, arrow, start_mark,
                              angle_arc, patch)
        self.play(FadeOut(sphere_scene, run_time=0.8),
                  replace(gb_head, flat_head, 0.8),
                  FadeOut(gb_value, run_time=0.4))
        self.move_camera(phi=58 * DEGREES, theta=-90 * DEGREES, run_time=0.01)

        grid = VGroup(*[
            Line([x, -3.0, 0], [x, 3.0, 0], color=wire_color,
                 stroke_width=1.1, stroke_opacity=0.45)
            for x in np.arange(-3.0, 3.01, 0.6)
        ], *[
            Line([-3.0, y, 0], [3.0, y, 0], color=wire_color,
                 stroke_width=1.1, stroke_opacity=0.45)
            for y in np.arange(-3.0, 3.01, 0.6)
        ]).set_z_index(-5)
        sq = [np.array(c, dtype=float) for c in
              ([-1.2, -1.2, 0], [1.2, -1.2, 0], [1.2, 1.2, 0], [-1.2, 1.2, 0])]
        square = DashedVMobject(Polygon(*sq, color=ivory, stroke_width=2.0,
                                        stroke_opacity=0.9),
                                num_dashes=48).set_z_index(2)
        flat_dir = unit([1.0, 1.0, 0.0])
        view = np.array([0.0, -np.sin(58 * DEGREES), np.cos(58 * DEGREES)])
        flat_arrow = make_arrow(sq[0], flat_dir)
        flat_start = make_arrow(sq[0], flat_dir, color=ivory, opacity=0.8,
                                width=2.4)
        self.play(Create(grid, lag_ratio=0.03, run_time=1.4),
                  Create(square, run_time=1.4))
        self.play(GrowFromPoint(flat_arrow, sq[0], run_time=0.6))
        self.add(flat_start)

        flat_ghosts = VGroup(*[ghost(sq[k], flat_dir) for k in (1, 2, 3)])
        self.add(flat_ghosts)

        def walk_square(group, alpha):
            side_f = alpha * 4
            k = min(int(side_f), 3)
            f = side_f - k
            base = sq[k] + f * (sq[(k + 1) % 4] - sq[k])
            set_arrow(group[0], base, flat_dir)
            for i, g in enumerate(group[1]):
                if side_f >= i + 1:
                    g[0].set_stroke(opacity=0.32)
                    g[1].set_fill(opacity=0.32)

        self.play(UpdateFromAlphaFunc(VGroup(flat_arrow, flat_ghosts),
                                      walk_square, run_time=4.0,
                                      rate_func=linear))
        self.play(FadeIn(flat_cap, run_time=0.6))
        self.wait(2.0)

        # s09 | 43–48: settled proof on the sphere, exact answer, no fade to black.
        flat_scene = VGroup(grid, square, flat_arrow, flat_start, flat_ghosts)
        self.play(FadeOut(flat_scene, run_time=0.6),
                  FadeOut(flat_cap, run_time=0.4),
                  replace(flat_head, hero_title, 0.6))
        self.move_camera(phi=PHI, theta=THETA, run_time=0.01)
        self.play(FadeIn(sphere_scene, run_time=1.0),
                  FadeIn(hero_1, hero_2, run_time=1.0))
        self.wait(3.4)
