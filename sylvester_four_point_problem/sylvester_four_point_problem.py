from manim import *
import numpy as np

# ---------- shared style ----------
R_DISC = 2.4
PT_COL = {"P": BLUE_C, "Q": TEAL_C, "R": GREEN_C, "S": YELLOW_C}
GOOD, BAD = GREEN_C, RED_C
O_COL = GREY_B


def disc(center=ORIGIN, r=R_DISC):
    return Circle(radius=r, color=GREY_B, stroke_width=3).set_fill(GREY_E, 0.35).move_to(center)


def random_points(rng, n, r=R_DISC):
    rr = np.sqrt(rng.random(n)) * r * 0.97
    a = rng.random(n) * TAU
    return [np.array([x, y, 0.0]) for x, y in zip(rr * np.cos(a), rr * np.sin(a))]


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def in_tri(s, a, b, c):
    d = [cross(a, b, s), cross(b, c, s), cross(c, a, s)]
    return all(x > 0 for x in d) or all(x < 0 for x in d)


def inner_index(pts):
    for i in range(4):
        o = [pts[j] for j in range(4) if j != i]
        if in_tri(pts[i], *o):
            return i
    return None


def hull_mob(pts, center=ORIGIN):
    """Quadrilateral (green) or triangle + red inner point."""
    pts = [p + center for p in pts]
    k = inner_index([p - center for p in pts])
    dots = VGroup(*[Dot(p, radius=0.07, color=WHITE) for p in pts])
    if k is None:
        c = sum(pts) / 4
        order = sorted(pts, key=lambda p: np.arctan2(p[1] - c[1], p[0] - c[0]))
        shape = Polygon(*order, color=GOOD, stroke_width=4).set_fill(GOOD, 0.25)
    else:
        tri = [pts[j] for j in range(4) if j != k]
        shape = Polygon(*tri, color=BAD, stroke_width=4).set_fill(BAD, 0.2)
        dots[k].set_color(BAD).scale(1.3)
    return VGroup(shape, dots), k is None


def tex(s, **kw):
    return Tex(s, **kw)


def sol_tag(n, who):
    return tex(rf"Solution {n} $\cdot$ {who}", color=GREY_B).scale(0.5).to_corner(DR, buff=0.2)


# ---------- Scene 1: the problem ----------
class S1_Problem(Scene):
    def construct(self):
        title = tex(r"Putnam 2006 \;$\cdot$\; Problem A6").scale(1.1).to_edge(UP)
        self.play(Write(title))
        stmt = tex(r"Four points are chosen uniformly and independently\\"
                   r"at random inside a circle. What is the probability\\"
                   r"that they are the vertices of a \emph{convex} quadrilateral?").scale(0.8)
        stmt.next_to(title, DOWN, buff=0.5)
        self.play(FadeIn(stmt, shift=UP * 0.2))
        self.wait(2)
        self.play(FadeOut(stmt))

        D = disc(LEFT * 3.2 + DOWN * 0.5, 2.6)
        self.play(Create(D))
        rng = np.random.default_rng(7)
        labels = VGroup(
            tex(r"convex", color=GOOD).scale(0.9),
            tex(r"not convex", color=BAD).scale(0.9),
        )
        tally = VGroup()
        shown = None
        examples = []
        while len(examples) < 6:
            pts = random_points(rng, 4, 2.6)
            ok = inner_index(pts) is None
            if [e[1] for e in examples].count(ok) < 3:
                examples.append((pts, ok))
        examples = [examples[i] for i in (0, 3, 1, 4, 2, 5)] if len(examples) == 6 else examples
        for pts, _ in examples:
            mob, ok = hull_mob(pts, D.get_center())
            lab = (labels[0] if ok else labels[1]).copy().move_to(RIGHT * 3.2 + UP * 1.2)
            if shown is None:
                self.play(FadeIn(mob[1]), run_time=0.6)
                self.play(Create(mob[0]), FadeIn(lab), run_time=0.8)
            else:
                self.play(ReplacementTransform(shown[0], mob), ReplacementTransform(shown[1], lab), run_time=0.9)
            self.wait(0.5)
            shown = (mob, lab)
        q = MathTex(r"P(\text{convex}) = \;?", font_size=60).move_to(RIGHT * 3.2 + DOWN * 0.8)
        self.play(Write(q))
        self.wait(2)


# ---------- Scene 2: reduce to expected triangle area ----------
class S2_Reduce(Scene):
    def construct(self):
        head = tex(r"When does it fail?").scale(1.0).to_edge(UP)
        self.play(Write(head))
        # four small discs, each with a different point inside the triangle
        names = ["P", "Q", "R", "S"]
        base = [0.78*np.array([-1.0, -0.7, 0]), 0.78*np.array([1.1, -0.6, 0]), 0.78*np.array([0.0, 1.1, 0])]
        inner = np.array([0.05, -0.1, 0])
        minis = VGroup()
        for k in range(4):
            c = np.array([-4.95 + 3.3 * k, 0.6, 0])
            d = disc(c, 1.45)
            outer_names = [n for i, n in enumerate(names) if i != k]
            tri = Polygon(*[b + c for b in base], color=BAD, stroke_width=3).set_fill(BAD, 0.15)
            ds = VGroup()
            for b, n in zip(base, outer_names):
                ds.add(Dot(b + c, radius=0.06, color=PT_COL[n]))
                ds.add(MathTex(n, font_size=30, color=PT_COL[n]).next_to(b + c, normalize(b) * 0.6 + UP * 0.0, buff=0.08))
            ds.add(Dot(inner + c, radius=0.08, color=PT_COL[names[k]]))
            ds.add(MathTex(names[k], font_size=30, color=PT_COL[names[k]]).next_to(inner + c, RIGHT, buff=0.08))
            minis.add(VGroup(d, tri, ds))
        self.play(LaggedStart(*[FadeIn(m) for m in minis], lag_ratio=0.3), run_time=2.5)
        note = tex(r"Not convex $\iff$ one point lies inside the triangle of the other three.\\"
                   r"Four such cases, mutually exclusive (ties have probability $0$).").scale(0.7)
        note.next_to(minis, DOWN, buff=0.45)
        self.play(FadeIn(note))
        self.wait(2.5)

        e1 = MathTex(r"P(\text{convex})", r"=", r"1 - 4\,P(S \in \triangle PQR)", font_size=48)
        e2 = MathTex(r"P(S\in\triangle PQR)", r"=", r"\frac{\mathbb{E}\,[PQR]}{\pi}", font_size=48)
        e3 = MathTex(r"P(\text{convex})", r"=", r"1 - \frac{4}{\pi}\,\mathbb{E}\,[PQR]", font_size=54)
        grp = VGroup(e1, e2).arrange(DOWN, buff=0.45).to_edge(DOWN, buff=0.5)
        self.play(FadeOut(note), minis.animate.scale(0.75).shift(UP * 0.55))
        self.play(Write(e1))
        self.wait(1)
        self.play(Write(e2))
        side = tex(r"(disc radius $1$, area $\pi$;\; $[XYZ]$ = area of $\triangle XYZ$)", color=GREY_B).scale(0.55).next_to(e2, DOWN, buff=0.15)
        self.play(FadeIn(side))
        self.wait(1.5)
        e3.move_to(grp)
        self.play(FadeOut(side), ReplacementTransform(VGroup(e1, e2), e3))
        box = SurroundingRectangle(e3, color=YELLOW, buff=0.2)
        self.play(Create(box))
        goal = tex(r"Goal: the average area of a random triangle in the disc.", color=YELLOW).scale(0.7)
        goal.next_to(box, UP, buff=0.3)
        self.play(FadeIn(goal))
        self.wait(2.5)


# ---------- Scene 3: split around the centre ----------
class S3_Split(Scene):
    def build(self, P, Q, R, c):
        O = c
        rays = VGroup()
        primes = VGroup()
        for p, n in zip((P, Q, R), "PQR"):
            u = normalize(p - O)
            pp = O + u * R_DISC
            rays.add(DashedLine(O, pp, color=GREY_B, stroke_width=2))
            primes.add(Dot(pp, radius=0.06, color=PT_COL[n]),
                       MathTex(n + "'", font_size=32, color=PT_COL[n]).next_to(pp, u, buff=0.1))
        dots = VGroup()
        for p, n in zip((P, Q, R), "PQR"):
            dots.add(Dot(p, radius=0.075, color=PT_COL[n]),
                     MathTex(n, font_size=34, color=PT_COL[n]).next_to(p, DR * 0.5, buff=0.06))
        odot = VGroup(Dot(O, radius=0.06, color=WHITE), MathTex("O", font_size=32).next_to(O, DL, buff=0.06))
        return rays, primes, dots, odot

    def construct(self):
        self.add(sol_tag(1, "Daniel Kane"))
        c = LEFT * 3.3 + DOWN * 0.3
        D = disc(c)
        head = tex(r"Split $\triangle PQR$ around the centre $O$").to_edge(UP)
        self.play(Write(head), Create(D))
        P, Q, R = c + np.array([1.5, 0.6, 0]), c + np.array([-1.3, 1.2, 0]), c + np.array([-0.2, -1.7, 0])
        rays, primes, dots, odot = self.build(P, Q, R, c)
        tri = Polygon(P, Q, R, color=WHITE, stroke_width=3).set_fill(WHITE, 0.1)
        self.play(FadeIn(odot), FadeIn(dots), Create(tri))
        self.play(Create(rays), FadeIn(primes))
        eq = MathTex(r"[PQR] = \pm[OPQ] \pm [OQR] \pm [ORP]", font_size=44).move_to(RIGHT * 3.1 + UP * 1.8)
        self.play(Write(eq))
        sub = [Polygon(c, P, Q, color=BLUE, stroke_width=2).set_fill(BLUE, 0.35),
               Polygon(c, Q, R, color=TEAL, stroke_width=2).set_fill(TEAL, 0.35),
               Polygon(c, R, P, color=GREEN, stroke_width=2).set_fill(GREEN, 0.35)]
        caseA = tex(r"$P',Q',R'$ \emph{not} on a semicircle:\\$O$ is inside, all signs $+$").scale(0.7)
        caseA.next_to(eq, DOWN, buff=0.5)
        self.play(LaggedStart(*[FadeIn(s) for s in sub], lag_ratio=0.4), FadeIn(caseA))
        eqA = MathTex(r"[PQR] = [OPQ] + [OQR] + [ORP]", font_size=40).next_to(caseA, DOWN, buff=0.35)
        self.play(Write(eqA))
        self.wait(2)
        self.play(*[FadeOut(m) for m in (*sub, caseA, eqA, tri, rays, primes, dots)])

        # semicircle case, two subcases
        head2 = tex(r"$P',Q',R'$ on a semicircle, in that order").to_edge(UP)
        self.play(ReplacementTransform(head, head2), FadeOut(eq))
        configs = [
            (c + np.array([2.0, 0.15, 0]), c + np.array([0.4, 0.5, 0]), c + np.array([-1.7, 1.35, 0]),
             r"$Q$ inside $\triangle OPR$", r"[PQR] = [ORP] - [OPQ] - [OQR]"),
            (c + np.array([1.0, 0.1, 0]), c + np.array([1.0, 1.7, 0]), c + np.array([-1.1, 0.75, 0]),
             r"$Q$ outside $\triangle OPR$", r"[PQR] = [OPQ] + [OQR] - [ORP]"),
        ]
        prev = None
        for P, Q, R, lab, form in configs:
            rays, primes, dots, odot2 = self.build(P, Q, R, c)
            semi = Arc(radius=R_DISC, start_angle=0, angle=PI, arc_center=c, color=YELLOW, stroke_width=7)
            opr = Polygon(c, P, R, color=GREEN, stroke_width=2).set_fill(GREEN, 0.2)
            tri = Polygon(P, Q, R, color=WHITE, stroke_width=4).set_fill(WHITE, 0.15)
            L = tex(lab).scale(0.8).move_to(RIGHT * 3.1 + UP * 1.4)
            F = MathTex(form, font_size=40).next_to(L, DOWN, buff=0.4)
            grp = VGroup(semi, opr, tri, rays, primes, dots, L, F)
            if prev is None:
                self.play(Create(semi), FadeIn(rays), FadeIn(primes), FadeIn(dots))
                self.play(FadeIn(opr), Create(tri), Write(L))
                self.play(Write(F))
            else:
                self.play(ReplacementTransform(prev, grp), run_time=1.5)
            self.wait(2)
            prev = grp
        self.wait(1)


# ---------- Scene 4: how often the semicircle case happens ----------
class S4_Semicircle(Scene):
    def construct(self):
        self.add(sol_tag(1, "Daniel Kane"))
        head = tex(r"How often do $P',Q',R'$ fit in a semicircle?").to_edge(UP)
        self.play(Write(head))
        c = LEFT * 3.3 + DOWN * 0.4
        circ = Circle(radius=R_DISC, color=GREY_B).move_to(c)
        self.play(Create(circ))
        angs = [0.0, 0.9, 2.3]
        cases = VGroup()
        for k, (n) in enumerate("PQR"):
            pass
        cols = [PT_COL["P"], PT_COL["Q"], PT_COL["R"]]
        dots = VGroup(*[Dot(c + R_DISC * np.array([np.cos(a), np.sin(a), 0]), radius=0.08, color=col)
                        for a, col in zip(angs, cols)])
        labs = VGroup(*[MathTex(n + "'", font_size=32, color=col).next_to(d, d.get_center() - c, buff=0.1)
                        for n, d, col in zip("PQR", dots, cols)])
        self.play(FadeIn(dots), FadeIn(labs))
        semi = Arc(radius=R_DISC, start_angle=0, angle=PI, arc_center=c, color=YELLOW, stroke_width=8)
        self.play(Create(semi))
        t1 = tex(r"Fix $P'$. The other two land in the half-circle\\clockwise-ahead of it with chance $\tfrac12\cdot\tfrac12=\tfrac14$.").scale(0.7)
        t1.move_to(RIGHT * 3.2 + UP * 1.6)
        self.play(FadeIn(t1))
        self.wait(2)
        t2 = tex(r"The same holds starting from $Q'$ or $R'$,\\and these three events never overlap.").scale(0.7).next_to(t1, DOWN, buff=0.4)
        self.play(FadeIn(t2))
        eq = MathTex(r"P(\text{semicircle}) = 3\cdot\tfrac14 = \tfrac34", font_size=48).next_to(t2, DOWN, buff=0.5)
        self.play(Write(eq))
        self.play(Create(SurroundingRectangle(eq, color=YELLOW)))
        # animate other two dots moving to show both cases
        tr = ValueTracker(0)

        def mover(i, a0, a1):
            def f(m):
                a = a0 + (a1 - a0) * tr.get_value()
                m.move_to(c + R_DISC * np.array([np.cos(a), np.sin(a), 0]))
            return f
        dots[2].add_updater(mover(2, 2.3, 3.9))
        labs[2].add_updater(lambda m: m.next_to(dots[2], dots[2].get_center() - c, buff=0.1))
        tri = always_redraw(lambda: Polygon(*[d.get_center() for d in dots], color=WHITE, stroke_width=2).set_fill(WHITE, 0.1))
        cen = Dot(c, radius=0.06, color=WHITE)
        self.play(FadeIn(tri), FadeIn(cen), FadeOut(semi))
        self.play(tr.animate.set_value(1), run_time=2.5)
        t3 = tex(r"Otherwise the triangle $P'Q'R'$ contains $O$: chance $\tfrac14$.").scale(0.65)
        t3.next_to(eq, DOWN, buff=0.6)
        self.play(FadeIn(t3))
        t4 = tex(r"(This is the 2D cousin of Putnam 1992 A6,\\the problem in 3Blue1Brown's video.)", color=GREY_B).scale(0.55)
        t4.next_to(t3, DOWN, buff=0.3)
        self.play(FadeIn(t4))
        self.wait(3)


# ---------- Scene 5: average of [OPQ] ----------
class S5_EOPQ(Scene):
    def construct(self):
        self.add(sol_tag(1, "Daniel Kane"))
        head = tex(r"Step 1: the average of $[OPQ]$").to_edge(UP)
        self.play(Write(head))
        c = LEFT * 4.0 + DOWN * 0.2
        D = disc(c, 2.1)
        P = c + 1.6 * np.array([np.cos(0.3), np.sin(0.3), 0])
        Q = c + 1.2 * np.array([np.cos(1.9), np.sin(1.9), 0])
        tri = Polygon(c, P, Q, color=BLUE, stroke_width=3).set_fill(BLUE, 0.35)
        l1 = MathTex("r_1", font_size=32).move_to((c + P) / 2 + DOWN * 0.25)
        l2 = MathTex("r_2", font_size=32).move_to((c + Q) / 2 + LEFT * 0.25)
        ang = Angle(Line(c, P), Line(c, Q), radius=0.4, color=YELLOW)
        th = MathTex(r"\theta", font_size=32, color=YELLOW).move_to(c + 0.65 * np.array([np.cos(1.1), np.sin(1.1), 0]))
        self.play(Create(D), FadeIn(tri), FadeIn(VGroup(l1, l2, ang, th)),
                  FadeIn(Dot(c, radius=0.05)), FadeIn(Dot(P, radius=0.07, color=PT_COL["P"])),
                  FadeIn(Dot(Q, radius=0.07, color=PT_COL["Q"])))
        lines = VGroup(
            MathTex(r"[OPQ] = \tfrac12\, r_1 r_2 \sin\theta"),
            tex(r"$r$ has density $2r$ on $[0,1]$;\; $\theta$ is uniform on $[0,\pi]$", color=GREY_B).scale(0.7),
            MathTex(r"\mathbb{E}[OPQ] = \tfrac12\left(\int_0^1 2r^2\,dr\right)^{\!2}\cdot\frac1\pi\int_0^\pi \sin\theta\,d\theta"),
            MathTex(r"= \tfrac12\cdot\tfrac49\cdot\tfrac2\pi = \frac{4}{9\pi}"),
            MathTex(r"\mathbb{E}\big[\,[OPQ]+[OQR]+[ORP]\,\big] = \frac{4}{3\pi}", color=YELLOW),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).scale(0.85).move_to(RIGHT * 2.1 + DOWN * 0.2)
        # density graph inset
        ax = Axes(x_range=[0, 1, 1], y_range=[0, 2, 1], x_length=1.6, y_length=1.2, tips=False,
                  axis_config={"stroke_width": 2}).next_to(D, DOWN, buff=0.2).shift(RIGHT * 0.1)
        for m in lines[:2]:
            self.play(Write(m) if isinstance(m, MathTex) else FadeIn(m))
            self.wait(0.8)
        g = ax.plot(lambda x: 2 * x, color=TEAL)
        gl = MathTex("2r", font_size=26, color=TEAL).next_to(ax, RIGHT, buff=0.1)
        self.play(Create(ax), Create(g), FadeIn(gl), run_time=1)
        for m in lines[2:]:
            self.play(Write(m))
            self.wait(1.2)
        self.play(Create(SurroundingRectangle(lines[4], color=YELLOW)))
        self.wait(2)


# ---------- Scene 6: the semicircle correction ----------
class S6_Correction(Scene):
    def construct(self):
        self.add(sol_tag(1, "Daniel Kane"))
        head = tex(r"Step 2: correct for the semicircle case").to_edge(UP)
        self.play(Write(head))
        defs = tex(r"Write $\Sigma=[OPQ]+[OQR]+[ORP]$, \; $\chi = 1$ if $Q$ is inside $\triangle OPR$,\\"
                   r"$\mathbb{E}'$ = average over the case where $P',Q',R'$ lie on a semicircle in that order.").scale(0.65)
        defs.next_to(head, DOWN, buff=0.3)
        self.play(FadeIn(defs))
        cases = MathTex(r"\Sigma - [PQR] = \begin{cases} 2\big([OPQ]+[OQR]\big) & Q \text{ inside } \triangle OPR\\ 2\,[OPR] & Q \text{ outside}\end{cases}", font_size=40)
        cases.next_to(defs, DOWN, buff=0.4)
        self.play(Write(cases))
        self.wait(2)

        # centroid fact
        self.play(FadeOut(cases), FadeOut(defs))
        X, Y, Z = np.array([-5.6, -2.6, 0]), np.array([-2.0, -2.6, 0]), np.array([-4.4, 0.6, 0])
        T0 = Polygon(X, Y, Z, color=GREEN, stroke_width=3).set_fill(GREEN, 0.15)
        G = (X + Y + Z) / 3
        lab = VGroup(MathTex("O", font_size=30).next_to(X, DL, buff=0.05),
                     MathTex("R", font_size=30, color=PT_COL["R"]).next_to(Y, DR, buff=0.05),
                     MathTex("P", font_size=30, color=PT_COL["P"]).next_to(Z, UP, buff=0.05))
        self.play(Create(T0), FadeIn(lab))
        rng = np.random.default_rng(3)
        qd = Dot(G, radius=0.07, color=PT_COL["Q"])
        sub = always_redraw(lambda: VGroup(
            Polygon(X, Z, qd.get_center(), color=BLUE, stroke_width=1).set_fill(BLUE, 0.4),
            Polygon(Z, Y, qd.get_center(), color=TEAL, stroke_width=1).set_fill(TEAL, 0.4)))
        self.add(sub, qd)
        fact = tex(r"If $Q$ is uniform in $\triangle OPR$, then\\$[OPQ]+[OQR]$ averages $\tfrac23[OPR]$\\(the centroid splits it into thirds).").scale(0.65)
        fact.move_to(RIGHT * 3.0 + UP * 1.3)
        self.play(FadeIn(fact))
        for _ in range(5):
            a, b = rng.random(2)
            if a + b > 1:
                a, b = 1 - a, 1 - b
            self.play(qd.animate.move_to(X + a * (Y - X) + b * (Z - X)), run_time=0.6)
        self.play(qd.animate.move_to(G), run_time=0.6)
        self.wait(1)
        steps = VGroup(
            MathTex(r"\mathbb{E}'(\Sigma-[PQR]) = 2\,\mathbb{E}'[OPR] - \tfrac23\,\mathbb{E}'(\chi[OPR])"),
            MathTex(r"\mathbb{E}'[OPR] = \tfrac12\left(\tfrac23\right)^{2}\!\int_0^\pi \tfrac{2\theta}{\pi^2}\sin\theta\,d\theta = \frac{4}{9\pi}"),
            MathTex(r"\mathbb{E}'(\chi[OPR]) = \mathbb{E}'\!\left(\frac{2[OPR]^2}{\theta}\right) = \frac{1}{8\pi}"),
            MathTex(r"\mathbb{E}'(\Sigma-[PQR]) = \frac{8}{9\pi}-\frac{1}{12\pi} = \frac{29}{36\pi}", color=YELLOW),
        ).arrange(DOWN, buff=0.35, aligned_edge=LEFT).scale(0.7).move_to(RIGHT * 2.6 + DOWN * 1.4)
        self.play(fact.animate.shift(UP * 0.5).scale(0.9))
        for s in steps:
            self.play(Write(s))
            self.wait(1.2)
        self.play(Create(SurroundingRectangle(steps[3], color=YELLOW)))
        self.wait(2)


# ---------- Scene 7: assemble + Monte Carlo ----------
class S7_Answer(Scene):
    def construct(self):
        head = tex(r"Three roads, one number").to_edge(UP)
        self.play(Write(head))
        e = VGroup(
            tex(r"Kane, Savitt and Elkies all find"),
            MathTex(r"\mathbb{E}[PQR] = \frac{35}{48\pi}"),
            MathTex(r"P(\text{convex}) = 1 - \frac4\pi\cdot\frac{35}{48\pi}"),
            MathTex(r"= 1 - \frac{35}{12\pi^2} \approx 0.7045", color=YELLOW),
        ).arrange(DOWN, buff=0.4, aligned_edge=LEFT).scale(0.85).move_to(LEFT * 2.8 + DOWN * 0.2)
        for m in e:
            self.play(Write(m))
            self.wait(1)
        box = SurroundingRectangle(e[3], color=YELLOW)
        self.play(Create(box))

        # Monte Carlo check
        c = RIGHT * 4.0 + DOWN * 0.1
        D = disc(c, 2.0)
        mc_t = tex(r"Simulation check").scale(0.7).next_to(D, UP, buff=0.2)
        self.play(Create(D), FadeIn(mc_t))
        rng = np.random.default_rng(11)
        N = 600
        trials = [random_points(rng, 4, 2.0) for _ in range(N)]
        conv = np.array([inner_index(p) is None for p in trials])
        cum = np.cumsum(conv) / np.arange(1, N + 1)
        k = ValueTracker(0)

        def cur():
            i = int(min(N - 1, k.get_value()))
            return hull_mob(trials[i], c)[0]
        shape = always_redraw(cur)
        est = DecimalNumber(0, num_decimal_places=3, font_size=40)
        est.add_updater(lambda m: m.set_value(cum[int(min(N - 1, k.get_value()))]))
        cnt = Integer(1, font_size=32)
        cnt.add_updater(lambda m: m.set_value(int(min(N - 1, k.get_value())) + 1))
        l1 = tex("trials:").scale(0.65); l2 = tex("fraction convex:").scale(0.65)
        labs = VGroup(l1, l2).arrange(DOWN, aligned_edge=RIGHT, buff=0.25).next_to(D, DOWN, buff=0.25).shift(LEFT * 0.6)
        cnt.add_updater(lambda m: m.next_to(l1, RIGHT, buff=0.15))
        est.add_updater(lambda m: m.next_to(l2, RIGHT, buff=0.15))
        row = VGroup(labs, cnt, est)
        self.add(shape, row)
        self.play(k.animate.set_value(N - 1), run_time=9, rate_func=lambda t: t ** 2)
        self.wait(2.5)


# ---------- Scene 8: credits ----------
class S8_Credits(Scene):
    def construct(self):
        ans = MathTex(r"P(\text{convex}) = 1 - \frac{35}{12\pi^2}", font_size=54, color=YELLOW).to_edge(UP, buff=0.4)
        lines = VGroup(
            tex(r"Solution: Daniel Kane, as written up in Kiran Kedlaya \& Lenny Ng,\\"
                r"\emph{Solutions to the 67th William Lowell Putnam Mathematical Competition} (2006)."),
            tex(r"Second solution: David Savitt (same write-up). Third solution: Noam Elkies, as presented in\\Sheree T. Sharpe, \emph{Random Hyperplanes of a Convex Body, Sylvester's Problem and Crofton's Formula}\\(M.A. thesis, University of Georgia, 2007), \S1.1.3."),
            tex(r"A classic instance of Sylvester's four-point problem (see MathWorld, \emph{Sylvester's Four-Point Problem})."),
            tex(r"Related viewing: 3Blue1Brown, \emph{The hardest problem on the hardest test} (2017)."),
        ).arrange(DOWN, buff=0.35).scale(0.6).next_to(ans, DOWN, buff=0.5)
        self.play(Write(ans))
        self.play(LaggedStart(*[FadeIn(l) for l in lines], lag_ratio=0.5))
        self.wait(4)


# ---------- Scene 2b: tempting first attempts that fail ----------
def cross_mark(m):
    x = MathTex(r"\boldsymbol{\times}", color=RED_C, font_size=60).next_to(m, RIGHT, buff=0.25)
    return AnimationGroup(m.animate.set_color(RED_C), FadeIn(x, scale=1.6))


class S2b_Pitfalls(Scene):
    def title_card(self, n, txt):
        t = tex(rf"Wrong turn {n}: \;{txt}").scale(0.9).to_edge(UP)
        return t

    def construct(self):
        intro = tex(r"Before the real solution:\\a few tempting first attempts").scale(1.1)
        self.play(Write(intro))
        self.wait(1.5)
        self.play(FadeOut(intro))
        rng = np.random.default_rng(4)

        # --- 1. wrong sampling ---
        h = self.title_card(1, r"pick $r$ and $\theta$ uniformly")
        self.play(Write(h))
        cL, cR = LEFT * 3.3 + DOWN * 0.4, RIGHT * 3.3 + DOWN * 0.4
        DL_, DR_ = disc(cL, 2.1), disc(cR, 2.1)
        n = 500
        r1, a1 = rng.random(n), rng.random(n) * TAU
        r2, a2 = np.sqrt(rng.random(n)), rng.random(n) * TAU
        dl = VGroup(*[Dot(cL + 2.1 * r * np.array([np.cos(a), np.sin(a), 0]), radius=0.025, color=RED_C) for r, a in zip(r1, a1)])
        dr = VGroup(*[Dot(cR + 2.1 * r * np.array([np.cos(a), np.sin(a), 0]), radius=0.025, color=GREEN_C) for r, a in zip(r2, a2)])
        tl = MathTex(r"r \sim \text{Uniform}[0,1]", font_size=34, color=RED_C).next_to(DL_, UP, buff=0.15)
        tr = MathTex(r"r \text{ has density } 2r", font_size=34, color=GREEN_C).next_to(DR_, UP, buff=0.15)
        self.play(Create(DL_), Create(DR_), FadeIn(tl), FadeIn(tr))
        self.play(LaggedStart(*[FadeIn(d) for d in dl], lag_ratio=0.004),
                  LaggedStart(*[FadeIn(d) for d in dr], lag_ratio=0.004), run_time=2.5)
        bl = tex(r"clumps at the centre:\\simulation gives $\approx 0.631$", color=RED_C).scale(0.6).next_to(DL_, DOWN, buff=0.15)
        br = tex(r"truly uniform:\\simulation gives $\approx 0.704$", color=GREEN_C).scale(0.6).next_to(DR_, DOWN, buff=0.15)
        self.play(FadeIn(bl), FadeIn(br))
        self.play(cross_mark(tl))
        lesson = tex(r"A ring of radius $r$ has length $2\pi r$, so a uniform point has density $2r$.", color=YELLOW).scale(0.6).to_edge(DOWN, buff=0.1)
        self.play(FadeIn(lesson))
        self.wait(2.5)
        self.play(*[FadeOut(m) for m in self.mobjects])

        # --- 2. points on the boundary ---
        h = self.title_card(2, r"look at the boundary")
        self.play(Write(h))
        c = LEFT * 3.3 + DOWN * 0.3
        D = disc(c, 2.3)
        on = [c + 2.3 * np.array([np.cos(a), np.sin(a), 0]) for a in (0.3, 1.9, 3.4, 5.0)]
        quad = Polygon(*on, color=GOOD, stroke_width=4).set_fill(GOOD, 0.2)
        self.play(Create(D), FadeIn(VGroup(*[Dot(p, color=WHITE) for p in on])), Create(quad))
        t1 = tex(r"Four points \emph{on} the circle are always convex.\\So `most of the time' it should be convex: $P\approx 1$?").scale(0.62).move_to(RIGHT * 2.9 + UP * 1.3)
        self.play(FadeIn(t1))
        self.wait(1.5)
        inner = [c + np.array([1.4, 0.9, 0]), c + np.array([-1.5, 0.6, 0]), c + np.array([0.1, -1.6, 0])]
        hide = c + np.array([0.0, 0.1, 0])
        tri = Polygon(*inner, color=BAD, stroke_width=4).set_fill(BAD, 0.2)
        self.play(FadeOut(quad), *[FadeOut(m) for m in self.mobjects if isinstance(m, VGroup) and m is not D and m is not t1 and m is not h])
        self.play(Create(tri), FadeIn(VGroup(*[Dot(p, color=WHITE) for p in inner])), FadeIn(Dot(hide, radius=0.1, color=BAD)))
        t2 = tex(r"But interior points can hide inside a triangle,\\and a random point sits near the edge far less\\often than this picture suggests.").scale(0.62).next_to(t1, DOWN, buff=0.5)
        self.play(FadeIn(t2), cross_mark(t1))
        self.wait(2.5)
        self.play(*[FadeOut(m) for m in self.mobjects])

        # --- 3. the 'average triangle' ---
        h = self.title_card(3, r"use an `average' triangle")
        self.play(Write(h))
        steps = VGroup(
            tex(r"Average distance between two random points in the unit disc:"),
            MathTex(r"\mathbb{E}\,|PQ| = \frac{128}{45\pi} \approx 0.905"),
            tex(r"Equilateral triangle with that side:"),
            MathTex(r"\tfrac{\sqrt3}{4}(0.905)^2 \approx 0.355 \;\Rightarrow\; P \approx 1-\tfrac{4}{\pi}(0.355) \approx 0.548"),
        ).arrange(DOWN, buff=0.3).scale(0.75).shift(UP * 0.4)
        for s in steps:
            self.play(FadeIn(s) if isinstance(s, Tex) else Write(s))
            self.wait(0.8)
        self.play(cross_mark(steps[3]))
        why = tex(r"Area is not a function of the average side length:\\$\mathbb{E}[f(X)] \neq f(\mathbb{E}[X])$. \;The true $\mathbb{E}[PQR] \approx 0.232$.", color=YELLOW).scale(0.7)
        why.next_to(steps, DOWN, buff=0.5)
        self.play(FadeIn(why))
        self.wait(3)
        self.play(*[FadeOut(m) for m in self.mobjects])

        # --- 4. shoelace and integrate ---
        h = self.title_card(4, r"brute-force the shoelace formula")
        self.play(Write(h))
        f1 = MathTex(r"[PQR] = \tfrac12\Big|\,(x_Q-x_P)(y_R-y_P)-(x_R-x_P)(y_Q-y_P)\,\Big|", font_size=40).shift(UP * 1.6)
        self.play(Write(f1))
        f2 = tex(r"Drop the absolute value to make it easy?\\Swapping $P$ and $Q$ flips the sign, so the signed area averages to zero:").scale(0.65).next_to(f1, DOWN, buff=0.45)
        f3 = MathTex(r"\mathbb{E}[\text{signed area}] = 0 \;\Rightarrow\; P(\text{convex}) = 1", font_size=42).next_to(f2, DOWN, buff=0.35)
        self.play(FadeIn(f2))
        self.play(Write(f3))
        self.play(cross_mark(f3))
        f4 = tex(r"Keep it, and you face a 6-dimensional integral\\cut into regions by the sign of the determinant.", color=GREY_B).scale(0.65).next_to(f3, DOWN, buff=0.45)
        self.play(FadeIn(f4))
        self.wait(1.5)
        key = tex(r"The real difficulty is that absolute value.\\Three ways around it: \textbf{Kane} (signs from the centre), \textbf{Savitt} (chords),\\and \textbf{Elkies} (farthest point to the edge).", color=YELLOW).scale(0.7).to_edge(DOWN, buff=0.4)
        self.play(FadeIn(key))
        self.wait(3)
        self.play(*[FadeOut(m) for m in self.mobjects])

        # --- summary ---
        names = [r"uniform $r$", r"boundary intuition", r"average triangle", r"signed area", r"the truth"]
        vals = [r"$\approx 0.631$", r"$\approx 1$", r"$\approx 0.548$", r"$= 1$", r"$\approx 0.7045$"]
        rows = VGroup()
        for i, (a, b) in enumerate(zip(names, vals)):
            col = GREEN_C if i == 4 else RED_C
            L = tex(a, color=col).scale(0.8)
            Rr = tex(b, color=col).scale(0.8)
            rows.add(VGroup(L, Rr))
        for i, r_ in enumerate(rows):
            r_[0].move_to(LEFT * 1.0 + DOWN * (0.6 * i - 0.6), aligned_edge=RIGHT)
            r_[1].move_to(RIGHT * 0.4 + DOWN * (0.6 * i - 0.6), aligned_edge=LEFT)
        rows[4].shift(DOWN * 0.3)
        sep = Line(LEFT * 3.5, RIGHT * 2.5, color=GREY_B, stroke_width=2).move_to(DOWN * 1.6)
        truth = VGroup(rows[4], sep)
        rows = VGroup(*rows[:4])
        sumgrp = VGroup(tex(r"Wrong turns, scored").scale(0.9).move_to(UP * 1.6), rows, truth)
        self.play(FadeIn(sumgrp[0]))
        self.play(LaggedStart(*[FadeIn(r_) for r_ in rows], lag_ratio=0.3))
        self.play(FadeIn(truth))
        self.wait(2.5)


# ---------- Scene 6b: Kane's result ----------
class S6b_KaneResult(Scene):
    def construct(self):
        self.add(sol_tag(1, "Daniel Kane"))
        head = tex(r"Kane's answer").to_edge(UP)
        self.play(Write(head))
        e = VGroup(
            MathTex(r"\mathbb{E}[PQR] = \mathbb{E}[\Sigma] - \tfrac34\,\mathbb{E}'(\Sigma-[PQR])"),
            tex(r"(the semicircle case happens with probability $\tfrac34$)", color=GREY_B).scale(0.6),
            MathTex(r"= \frac{4}{3\pi} - \frac34\cdot\frac{29}{36\pi} = \frac{35}{48\pi}", color=YELLOW),
        ).arrange(DOWN, buff=0.45)
        for m in e:
            self.play(Write(m) if isinstance(m, MathTex) else FadeIn(m))
            self.wait(0.8)
        self.play(Create(SurroundingRectangle(e[2], color=YELLOW)))
        self.wait(2)


# ---------- helpers for Savitt ----------
def halfplane(A, B, X, big=30):
    """Big polygon: the side of line AB that contains X."""
    d = normalize(B - A)
    n = np.array([-d[1], d[0], 0])
    if np.dot(X - A, n) < 0:
        n = -n
    return Polygon(A - big * d, A + big * d, A + big * d + big * n, A - big * d + big * n)


# ---------- Scene 9: Savitt ----------
class S9_Savitt(Scene):
    def construct(self):
        self.add(sol_tag(2, "David Savitt"))
        head = tex(r"Solution 2: cut the disc along the triangle's sides").to_edge(UP)
        self.play(Write(head))
        c = LEFT * 3.4 + DOWN * 0.4
        Rr = 2.5
        D = Circle(radius=Rr, color=GREY_B, stroke_width=3).move_to(c)
        P, Q, R = c + np.array([1.2, 0.5, 0]), c + np.array([-1.0, 0.9, 0]), c + np.array([-0.1, -1.1, 0])
        self.play(Create(D))
        def region(*hps, col, op=0.45):
            base = Circle(radius=Rr).move_to(c)
            return Intersection(base, *hps, color=col, fill_opacity=op, stroke_width=1.5, stroke_color=col)
        a = Polygon(P, Q, R).set_fill(YELLOW, 0.5).set_stroke(YELLOW, 2)
        bs, cs = VGroup(), VGroup()
        verts = {"P": P, "Q": Q, "R": R}
        for X, Y, Z in [(P, Q, R), (Q, R, P), (R, P, Q)]:
            # b region opposite Z across XY, between the other two lines
            bs.add(region(halfplane(X, Y, 2 * X - Z), halfplane(Y, Z, X), halfplane(Z, X, Y), col=BLUE_C))
            # c region at vertex X: beyond X
            cs.add(region(halfplane(X, Y, 2 * X - Z), halfplane(X, Z, 2 * X - Y), col=RED_C))
        lines = VGroup()
        for X, Y in [(P, Q), (Q, R), (R, P)]:
            d = normalize(Y - X)
            # chord endpoints: solve |X + t d - c| = Rr
            w = X - c
            bq = np.dot(w, d); cq = np.dot(w, w) - Rr ** 2
            t1, t2 = -bq - np.sqrt(bq ** 2 - cq), -bq + np.sqrt(bq ** 2 - cq)
            lines.add(Line(X + t1 * d, X + t2 * d, color=WHITE, stroke_width=2))
        dots = VGroup(*[Dot(v, radius=0.07, color=PT_COL[n]) for n, v in verts.items()])
        self.play(FadeIn(dots))
        self.play(Create(lines), run_time=1.5)
        self.play(FadeIn(a), FadeIn(bs), FadeIn(cs))
        la = MathTex("a", font_size=34).move_to((P + Q + R) / 3)
        lb = VGroup(*[MathTex(f"b_{i+1}", font_size=30).move_to(b.get_center()) for i, b in enumerate(bs)])
        lc = VGroup(*[MathTex(f"c_{i+1}", font_size=30).move_to(cc.get_center()) for i, cc in enumerate(cs)])
        self.play(FadeIn(la), FadeIn(lb), FadeIn(lc))
        key = VGroup(
            tex(r"7 regions. \;$A=\mathbb{E}[a]$, $B=\mathbb{E}[b_i]$, $C=\mathbb{E}[c_i]$:").scale(0.65),
            MathTex(r"A + 3B + 3C = \pi", font_size=40),
            tex(r"A 4th point $S$ spoils convexity iff it lands in\\$a$ (inside the triangle) or in some $c_i$ (a vertex gets trapped):").scale(0.6),
            MathTex(r"\tfrac{4A}{\pi} = P(\text{not convex}) = \tfrac{A + 3C}{\pi}\;\Rightarrow\; C = A", font_size=36),
            MathTex(r"4A + 3B = \pi", font_size=40, color=YELLOW),
        ).arrange(DOWN, buff=0.28).move_to(RIGHT * 3.3 + DOWN * 0.2)
        for m in key:
            self.play(Write(m) if isinstance(m, MathTex) else FadeIn(m))
            self.wait(0.9)
        # flash the non-convex regions
        self.play(Indicate(VGroup(a, *cs), color=RED_C, scale_factor=1.0), run_time=1.5)
        self.wait(1.5)
        self.play(*[FadeOut(m) for m in self.mobjects if m is not head])
        self.add(sol_tag(2, "David Savitt"))

        # chord part
        head2 = tex(r"One more equation, from a single chord").to_edge(UP)
        self.play(ReplacementTransform(head, head2))
        c = LEFT * 3.6 + DOWN * 0.4
        D = Circle(radius=Rr, color=GREY_B, stroke_width=3).move_to(c)
        hval = 0.55
        y = c[1] - hval * Rr
        half = Rr * np.sqrt(1 - hval ** 2)
        seg = Intersection(Circle(radius=Rr).move_to(c), Rectangle(width=6, height=3).move_to([c[0], y - 1.5, 0]),
                           color=BLUE_C, fill_opacity=0.45, stroke_width=1)
        chord = Line([c[0] - half, y, 0], [c[0] + half, y, 0], color=WHITE)
        Dd, Ee = Dot([c[0] - 0.9, y, 0], color=PT_COL["P"]), Dot([c[0] + 0.6, y, 0], color=PT_COL["Q"])
        Ff = Dot(c + np.array([0.6, 1.2, 0]), color=PT_COL["R"])
        hl = Line(c, [c[0], y, 0], color=YELLOW)
        lab = VGroup(MathTex("D", font_size=30).next_to(Dd, UP, buff=0.08), MathTex("E", font_size=30).next_to(Ee, UP, buff=0.08),
                     MathTex("F", font_size=30).next_to(Ff, UP, buff=0.08), MathTex("h", font_size=30, color=YELLOW).next_to(hl, LEFT, buff=0.08),
                     Dot(c, radius=0.05))
        self.play(Create(D), Create(chord), FadeIn(Dd), FadeIn(Ee), FadeIn(Ff), FadeIn(lab), Create(hl))
        self.play(FadeIn(seg))
        txt = VGroup(
            tex(r"Side of line $PQ$ away from $R$ \;=\; $b + c + c$,\\so its average area is $B + 2C = B + 2A$.").scale(0.6),
            tex(r"Distance $h$ from $O$ to the line through two random points:").scale(0.6),
            MathTex(r"f(h) = \frac{16}{3\pi}(1-h^2)^{3/2}", font_size=36),
            tex(r"Smaller cap: \; $A(h) = \tfrac{\pi}{2} - \arcsin h - h\sqrt{1-h^2}$").scale(0.6),
            MathTex(r"B + 2A = \frac{2}{\pi}\int_0^1 A(h)\big(\pi - A(h)\big) f(h)\,dh = \frac{35 + 24\pi^2}{72\pi}", font_size=32),
            MathTex(r"\text{with } 4A + 3B = \pi:\quad A = \frac{35}{48\pi}", font_size=40, color=YELLOW),
        ).arrange(DOWN, buff=0.28).move_to(RIGHT * 3.0 + DOWN * 0.2)
        for m in txt:
            self.play(Write(m) if isinstance(m, MathTex) else FadeIn(m))
            self.wait(1.0)
        self.play(Create(SurroundingRectangle(txt[-1], color=YELLOW)))
        self.wait(2.5)


# ---------- Scene 10: Elkies ----------
class S10_Elkies(Scene):
    def construct(self):
        self.add(sol_tag(3, "Noam Elkies"))
        head = tex(r"Solution 3: push the farthest point to the edge").to_edge(UP)
        self.play(Write(head))
        c = LEFT * 3.6 + DOWN * 0.3
        Rr = 2.4
        D = disc(c, Rr)
        P = c + np.array([1.3, 0.9, 0]) * 1.0
        Q = c + np.array([-0.6, 0.5, 0])
        R = c + np.array([0.2, -0.8, 0])
        cmax = np.linalg.norm(P - c)
        self.play(Create(D), FadeIn(Dot(c, radius=0.05)))
        dts = VGroup(Dot(P, color=PT_COL["P"]), Dot(Q, color=PT_COL["Q"]), Dot(R, color=PT_COL["R"]))
        tri = Polygon(P, Q, R, color=WHITE, stroke_width=3).set_fill(WHITE, 0.12)
        self.play(FadeIn(dts), Create(tri))
        ring = DashedVMobject(Circle(radius=cmax, color=YELLOW).move_to(c), num_dashes=40)
        rad = Line(c, P, color=YELLOW)
        cl = MathTex("c", font_size=32, color=YELLOW).next_to(rad.get_center(), UP, buff=0.05)
        self.play(Create(ring), Create(rad), FadeIn(cl))
        t = VGroup(
            tex(r"Let $c$ = distance from $O$ to the farthest of $P,Q,R$.").scale(0.6),
            MathTex(r"P(c \le r) = (r^2)^3 = r^6 \;\Rightarrow\; \text{density } 6c^5", font_size=34),
            tex(r"Given $c$: one point is on the circle of radius $c$, the other two\\are uniform inside it. Scaling by $c$ multiplies area by $c^2$:").scale(0.6),
            MathTex(r"\mathbb{E}\big([PQR]\,\big|\,c\big) = c^2\,\mathcal{E}", font_size=36),
            tex(r"$\mathcal{E}$ = average area with one vertex \emph{on} the unit circle.").scale(0.6),
        ).arrange(DOWN, buff=0.3).move_to(RIGHT * 3.1 + DOWN * 0.1)
        for m in t:
            self.play(Write(m) if isinstance(m, MathTex) else FadeIn(m))
            self.wait(0.9)
        self.wait(1)
        keep_tag = sol_tag(3, "Noam Elkies")
        self.play(*[FadeOut(m) for m in self.mobjects if m is not head])
        self.add(keep_tag)

        # polar coordinates about a boundary point
        head2 = tex(r"Polar coordinates centred on the boundary point $C$").to_edge(UP)
        self.play(ReplacementTransform(head, head2))
        c = LEFT * 3.6 + DOWN * 0.1
        D = disc(c, 1.9)
        Cpt = c + DOWN * 1.9
        self.play(Create(D), FadeIn(Dot(Cpt, color=YELLOW)), FadeIn(MathTex("C", font_size=32, color=YELLOW).next_to(Cpt, DOWN, buff=0.08)))
        fan = VGroup()
        for th in np.linspace(0.15, PI - 0.15, 9):
            L = 2 * 1.9 * np.sin(th)
            fan.add(Line(Cpt, Cpt + L * np.array([np.cos(th), np.sin(th), 0]), color=GREY_B, stroke_width=1.5))
        self.play(LaggedStart(*[Create(l) for l in fan], lag_ratio=0.1))
        A_, B_ = (0.7, 1.0), (2.2, 1.6)  # (theta, rho)
        pa = Cpt + B_[1] * np.array([np.cos(B_[0]), np.sin(B_[0]), 0])
        pb = Cpt + A_[1] * np.array([np.cos(A_[0]), np.sin(A_[0]), 0])
        tri = Polygon(Cpt, pa, pb, color=TEAL, stroke_width=3).set_fill(TEAL, 0.35)
        self.play(FadeIn(tri), FadeIn(Dot(pa)), FadeIn(Dot(pb)))
        eqs = VGroup(
            tex(r"Seen from $C$, the disc is $0 \le \rho \le 2\sin\theta$, \; $0\le\theta\le\pi$.").scale(0.6),
            MathTex(r"[\,C\,X\,X'\,] = \tfrac12\,\rho\rho'\,\big|\sin(\theta-\theta')\big|", font_size=36),
            MathTex(r"\mathcal{E} = \frac{1}{\pi^2}\iint\!\!\iint \tfrac12\rho\rho'\,|\sin(\theta-\theta')|\;\rho\,d\rho\,d\theta\;\rho'\,d\rho'\,d\theta'", font_size=32),
            MathTex(r"= \frac{32}{9\pi^2}\int_0^\pi\!\!\int_0^\pi \sin^3\theta\,\sin^3\theta'\,|\sin(\theta-\theta')|\,d\theta\,d\theta' = \frac{35}{36\pi}", font_size=32),
            MathTex(r"\mathbb{E}[PQR] = \int_0^1 6c^5\cdot c^2\,\mathcal{E}\,dc = \frac34\cdot\frac{35}{36\pi} = \frac{35}{48\pi}", font_size=36, color=YELLOW),
        ).arrange(DOWN, buff=0.3).move_to(RIGHT * 2.6 + DOWN * 0.2)
        for m in eqs:
            self.play(Write(m) if isinstance(m, MathTex) else FadeIn(m))
            self.wait(1.0)
        self.play(Create(SurroundingRectangle(eqs[-1], color=YELLOW)))
        note = tex(r"MathWorld calls Crofton's formula with polar coordinates the easiest route to this mean area.", color=GREY_B).scale(0.45).to_edge(DOWN, buff=0.55)
        self.play(FadeIn(note))
        self.wait(2.5)
