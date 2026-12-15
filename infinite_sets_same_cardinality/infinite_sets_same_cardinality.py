"""
Infinite Sets Can Have the Same Cardinality — Manim Community film (v0.22.1).

Nine scenes, rendered separately and joined with ffmpeg (see README.md):
  S1_Question, S2_BlueOrange, S3_Matching, S4_FlippedNaturals, S5_SetBijection,
  S6_Checks, S7_DenseSparse, S8_Conclusion, S9_Credits

Maths content is based on Alon Amit's Quora answer to "How does the set of all real
numbers have the same cardinality as the set of all real numbers between 0 and 1?".
Every on-screen LaTeX string lives in TEX below and is verified in verify_maths.py and
gate3_verification.md.

Environment variables (only for stills):
  STILL=1      skip each scene's final fade-out so `manim -s` saves the last frame
  STILL_MID=1  stop S5_SetBijection after |X| = |Y| (midpoint still)
"""
from manim import *
import os

STILL = os.environ.get('STILL') == '1'
KEY_HOLD = 2  # seconds held after each key equation


def outro(scene, *mobs):
    if STILL:
        return
    scene.play(*[FadeOut(m) for m in (mobs or scene.mobjects)])

FONT = "Inter"
BLUE_N = "#6FA8DC"    # blue numbers, as in the hand-drawn figure
ORANGE_N = "#F6B26B"  # orange numbers
PINK = "#E88A8A"      # matching arcs
GREY = "#9AA0A6"

# Every on-screen LaTeX string lives here; the Gate 3 table mirrors these keys.
TEX = {
    "S1_blue":   r"0 < x < 1",
    "S2_orange": r"1 < x",
    "S3_map":    r"x \;\longmapsto\; \frac{1}{x}",
    "S4_ex1":    r"\tfrac{1}{2} \mapsto 2",
    "S4_ex2":    r"\tfrac{1}{17} \mapsto 17",
    "S4_ex3":    r"\tfrac{4}{5} \mapsto \tfrac{5}{4}",
    "S4_ex4":    r"\tfrac{1}{\pi} \mapsto \pi",
    "S5_check1": r"0<x<1 \;\Rightarrow\; \frac{1}{x} > 1",
    "S5_check2": r"x \neq 0 \;\Rightarrow\; \frac{1}{x} \text{ exists}",
    "S6_check3": r"y > 1 \;\Rightarrow\; x=\frac{1}{y},\;\; 0<x<1",
    "S7_check4": r"0<a<b \;\Rightarrow\; \frac{1}{a} > \frac{1}{b}",
    "S8_n1":     r"0.001 \mapsto 1000",
    "S8_n2":     r"0.0001 \mapsto 10000",
    "S8_n3":     r"1729.641 \mapsto 0.000578154\ldots",
    "N_rule":    r"n \;\longmapsto\; \frac{1}{n}",
    "N_ex1":     r"1 \mapsto 1",
    "N_ex2":     r"2 \mapsto \tfrac{1}{2}",
    "N_ex3":     r"13 \mapsto \tfrac{1}{13}",
    "N_ex4":     r"25 \mapsto \tfrac{1}{25}",
    "B_f":       r"f : X \to Y, \qquad f(n) = \frac{1}{n}",
    "B_X":       r"X = \mathbb{N} = \{1, 2, 3, \dots\}",
    "B_Y":       r"Y = \{1, \tfrac{1}{2}, \tfrac{1}{3}, \dots\}",
    "B_inj":     r"n \neq m \;\Rightarrow\; \tfrac{1}{n} \neq \tfrac{1}{m}",
    "B_onto":    r"y = \tfrac{1}{n} \in Y \;\Rightarrow\; f(n) = y",
    "B_card":    r"\bigl|X\bigr| = \bigl|Y\bigr|",
    "B_miss1":   r"0.3 \notin Y: \;\; \tfrac{1}{n} = 0.3 \;\Rightarrow\; n = \tfrac{10}{3} \notin \mathbb{N}",
    "B_miss2":   r"\tfrac{1}{\sqrt{2}} \notin Y: \;\; \tfrac{1}{n} = \tfrac{1}{\sqrt{2}} \;\Rightarrow\; n = \sqrt{2} \notin \mathbb{N}",
    "S9_card":   r"\bigl|(0,1)\bigr| \;=\; \bigl|(1,\infty)\bigr|",
}


def T(s, size=34, color=WHITE, **kw):
    return Text(s, font=FONT, font_size=size, color=color, **kw)


def bands(line, x_max, y_h=0.28):
    """Blue band on (0,1) and orange band on (1, x_max), drawn just above the line."""
    p0, p1, p2 = line.n2p(0), line.n2p(1), line.n2p(x_max)
    blue = Rectangle(width=p1[0] - p0[0], height=y_h, fill_color=BLUE_N,
                     fill_opacity=0.85, stroke_width=0)
    blue.move_to(p0, aligned_edge=DL)
    orange = Rectangle(width=p2[0] - p1[0], height=y_h, fill_color=ORANGE_N,
                       fill_opacity=0.85, stroke_width=0)
    orange.move_to(p1, aligned_edge=DL)
    return blue, orange


def arc_between(line, a, b, angle=-PI * 0.6):
    return ArcBetweenPoints(line.n2p(min(a, b)) + UP * 0.28,
                            line.n2p(max(a, b)) + UP * 0.28,
                            angle=angle, color=PINK, stroke_width=3)


class S1_Question(Scene):
    def construct(self):
        title = T("Infinite Sets Can Have the Same Cardinality", 42).to_edge(UP, buff=1.0)
        self.play(Write(title), run_time=2)
        self.wait(0.8)
        q = T("How does the set of all real numbers have the same cardinality\n"
              "as the set of all real numbers between 0 and 1?", 26, GREY, line_spacing=1.2)
        q.next_to(title, DOWN, buff=0.8)
        self.play(FadeIn(q, shift=UP * 0.2), run_time=1.5)
        self.wait(1)
        s = T("Start with something simpler.", 30, ORANGE_N).next_to(q, DOWN, buff=1.0)
        self.play(FadeIn(s, shift=UP * 0.2))
        self.wait(1.5)
        outro(self)


class S2_BlueOrange(Scene):
    def construct(self):
        line = NumberLine(x_range=[0, 8, 1], length=12, include_numbers=False,
                          include_tip=True, color=WHITE).shift(DOWN * 1.2)
        nums = VGroup(*[MathTex(str(i), font_size=30).next_to(line.n2p(i), DOWN)
                        for i in (0, 1)])
        self.play(Create(line), FadeIn(nums))
        blue, orange = bands(line, 7.6)

        bl = MathTex(TEX["S1_blue"], color=BLUE_N, font_size=44)
        bl_t = T("the blue numbers", 28, BLUE_N)
        VGroup(bl, bl_t).arrange(DOWN, buff=0.25).move_to(LEFT * 4.2 + UP * 1.6)
        self.play(GrowFromEdge(blue, LEFT), Write(bl), FadeIn(bl_t))
        self.wait(KEY_HOLD)  # 2 s hold after key equation
        self.wait(0.8)

        ol = MathTex(TEX["S2_orange"], color=ORANGE_N, font_size=44)
        ol_t = T("the orange numbers", 28, ORANGE_N)
        VGroup(ol, ol_t).arrange(DOWN, buff=0.25).move_to(RIGHT * 2.4 + UP * 1.6)
        self.play(GrowFromEdge(orange, LEFT), Write(ol), FadeIn(ol_t), run_time=2)
        self.wait(KEY_HOLD)  # 2 s hold after key equation
        forever = T("…keeps going forever", 26, ORANGE_N).next_to(line.get_end(), UP, buff=0.5).shift(LEFT * 1.2)
        self.play(FadeIn(forever, shift=RIGHT * 0.3))
        self.wait(0.8)

        ask = T("Which are there more of?", 34).to_edge(UP, buff=0.5)
        self.play(Write(ask))
        self.wait(0.6)
        ans = T("More orange? Obviously.", 30, GREY).next_to(ask, DOWN, buff=0.25)
        self.play(FadeIn(ans))
        self.wait(1.5)
        outro(self)


class S3_Matching(Scene):
    def construct(self):
        line = NumberLine(x_range=[0, 18, 1], length=12.6, include_tip=True,
                          tick_size=0.06, color=WHITE).shift(DOWN * 2.6)
        labels = VGroup(*[MathTex(str(i), font_size=24).next_to(line.n2p(i), DOWN, buff=0.15)
                          for i in (0, 1, 2, 17)])
        blue, orange = bands(line, 17.6)
        self.add(line, labels, blue, orange)

        rule = MathTex(TEX["S3_map"], font_size=56).to_corner(UL, buff=0.6)
        sub = T("match each blue x with the orange 1/x", 26, GREY).next_to(rule, RIGHT, buff=0.6)
        self.play(Write(rule), FadeIn(sub))
        self.wait(KEY_HOLD)  # 2 s hold after key equation
        self.wait(0.8)

        pairs = [(1 / 2, 2, "S4_ex1", -PI * 0.9), (1 / 17, 17, "S4_ex2", -PI * 0.35),
                 (4 / 5, 5 / 4, "S4_ex3", -PI * 0.9), (1 / PI, PI, "S4_ex4", -PI * 0.8)]
        listing = VGroup()
        for i, (bx, ox, key, ang) in enumerate(pairs):
            arc = arc_between(line, bx, ox, ang)
            dots = VGroup(Dot(line.n2p(bx) + UP * 0.14, 0.06, color=BLUE_E),
                          Dot(line.n2p(ox) + UP * 0.14, 0.06, color="#B45F06"))
            tex = MathTex(TEX[key], font_size=40)
            if i == 0:
                tex.next_to(rule, DOWN, buff=0.6, aligned_edge=LEFT)
            else:
                tex.next_to(listing[-1], RIGHT, buff=0.8)
            listing.add(tex)
            self.play(FadeIn(dots), Create(arc), Write(tex), run_time=1.4)
            self.wait(KEY_HOLD)  # 2 s hold after key equation
            self.wait(0.4)
        etc = T("…and so on.", 26, GREY).next_to(listing, RIGHT, buff=0.8)
        self.play(FadeIn(etc))
        self.wait(1.5)
        outro(self)


class S4_FlippedNaturals(Scene):
    """Scene 3 flipped: orange (n >= 1) on the left, blue running 1 -> 0 on the right."""
    def construct(self):
        L, M, R, y0 = -6.0, 0.8, 6.3, -2.5

        def pos(v):
            if v >= 1:
                return np.array([M - (v - 1) / 25 * (M - L), y0, 0])
            return np.array([M + (1 - v) * (R - M), y0, 0])

        head = T("Flip it: orange on the left, blue from 1 down to 0 on the right", 28).to_edge(UP, buff=0.4)
        rule = MathTex(TEX["N_rule"], font_size=50).next_to(head, DOWN, buff=0.35).to_edge(LEFT, buff=0.6)
        sub = T("send each natural number n to 1/n", 24, GREY).next_to(rule, RIGHT, buff=0.5)
        self.play(FadeIn(head))

        axis = VGroup(Arrow(pos(1), np.array([L - 0.7, y0, 0]), buff=0, stroke_width=3,
                            max_tip_length_to_length_ratio=0.03, color=WHITE),
                      Line(pos(1), pos(0), color=WHITE, stroke_width=3))
        h = 0.28
        orange = Rectangle(width=M - L, height=h, fill_color=ORANGE_N, fill_opacity=0.85,
                           stroke_width=0).move_to(np.array([L, y0, 0]), aligned_edge=DL)
        blue = Rectangle(width=R - M, height=h, fill_color=BLUE_N, fill_opacity=0.85,
                         stroke_width=0).move_to(np.array([M, y0, 0]), aligned_edge=DL)
        ticks = VGroup(*[Line(pos(v) + DOWN * 0.08, pos(v) + UP * 0.08, color=WHITE)
                         for v in (25, 13, 2, 1, 1 / 2, 0)])
        labs = VGroup(*[MathTex(t, font_size=26).next_to(pos(v), DOWN, buff=0.18)
                        for t, v in (("25", 25), ("13", 13), ("2", 2), ("1", 1),
                                     (r"\tfrac12", 0.5), ("0", 0))])
        more = T("← keeps going", 20, ORANGE_N).next_to(np.array([L, y0, 0]), DOWN, buff=0.5).shift(RIGHT * 0.6)
        mag = T("blue part magnified", 20, BLUE_N).next_to(pos(0.25), DOWN, buff=0.55)
        self.play(Create(axis), FadeIn(orange), FadeIn(blue), FadeIn(ticks), FadeIn(labs),
                  FadeIn(more), FadeIn(mag), run_time=1.5)
        self.play(Write(rule), FadeIn(sub))
        self.wait(KEY_HOLD)  # 2 s hold after key equation

        listing = VGroup()
        one = Dot(pos(1) + UP * 0.14, 0.07, color=WHITE)
        t1 = MathTex(TEX["N_ex1"], font_size=38).next_to(rule, DOWN, buff=0.55, aligned_edge=LEFT)
        listing.add(t1)
        note = T("(1 sits on the boundary)", 20, GREY).next_to(pos(1), DOWN, buff=0.75)
        self.play(FadeIn(one), Write(t1), FadeIn(note), run_time=1.2)
        self.wait(KEY_HOLD)  # 2 s hold after key equation
        self.wait(0.4)
        for n, key, ang in ((2, "N_ex2", -PI * 0.8), (13, "N_ex3", -PI * 0.3), (25, "N_ex4", -PI * 0.42)):
            arc = ArcBetweenPoints(pos(n) + UP * h, pos(1 / n) + UP * h, angle=ang,
                                   color=PINK, stroke_width=3)
            dots = VGroup(Dot(pos(n) + UP * 0.14, 0.06, color="#B45F06"),
                          Dot(pos(1 / n) + UP * 0.14, 0.06, color=BLUE_E))
            tex = MathTex(TEX[key], font_size=38).next_to(listing[-1], RIGHT, buff=0.8)
            listing.add(tex)
            self.play(FadeIn(dots), Create(arc), Write(tex), run_time=1.4)
            self.wait(KEY_HOLD)  # 2 s hold after key equation
            self.wait(0.4)
        etc = T("…and so on.", 24, GREY).next_to(listing, RIGHT, buff=0.8)
        self.play(FadeIn(etc))
        self.wait(1.5)
        outro(self)


class S5_SetBijection(Scene):
    def construct(self):
        f = MathTex(TEX["B_f"], font_size=46).to_edge(UP, buff=0.4)
        self.play(Write(f))
        self.wait(KEY_HOLD)  # 2 s hold after key equation
        cx, cy = -5.0, -0.7
        ex = Ellipse(width=2.2, height=4.8, color=ORANGE_N, stroke_width=3).move_to([cx, cy, 0])
        ey = Ellipse(width=2.2, height=4.8, color=BLUE_N, stroke_width=3).move_to([cx + 3.6, cy, 0])
        xl = MathTex(TEX["B_X"], font_size=32, color=ORANGE_N).next_to(ex, UP, buff=0.2)
        yl = MathTex(TEX["B_Y"], font_size=32, color=BLUE_N).next_to(ey, UP, buff=0.2)
        xs = VGroup(*[MathTex(t, font_size=34) for t in ("1", "2", "3", "4", "5", r"\vdots")])
        ys = VGroup(*[MathTex(t, font_size=34) for t in ("1", r"\tfrac12", r"\tfrac13", r"\tfrac14", r"\tfrac15", r"\vdots")])
        for grp, e in ((xs, ex), (ys, ey)):
            for i, m in enumerate(grp):
                m.move_to(e.get_center() + UP * (1.75 - 0.7 * i))
        self.play(Create(ex), Create(ey), FadeIn(xl), FadeIn(yl), FadeIn(xs), FadeIn(ys))
        arrows = VGroup(*[Arrow(xs[i].get_right(), ys[i].get_left(), buff=0.18, stroke_width=3,
                                color=PINK, max_tip_length_to_length_ratio=0.12) for i in range(5)])
        self.play(LaggedStart(*[GrowArrow(a) for a in arrows], lag_ratio=0.3), run_time=2)
        self.wait(0.5)

        x0 = 0.3
        rows = VGroup(
            VGroup(T("one-to-one", 24, GREY), MathTex(TEX["B_inj"], font_size=34)),
            VGroup(T("onto", 24, GREY), MathTex(TEX["B_onto"], font_size=34)),
        )
        for i, r in enumerate(rows):
            r[0].move_to([x0, 1.3 - 1.2 * i, 0], aligned_edge=LEFT)
            r[1].next_to(r[0], DOWN, buff=0.2, aligned_edge=LEFT)
        card = MathTex(TEX["B_card"], font_size=48, color=ORANGE_N).move_to([x0, -1.3, 0], aligned_edge=LEFT)
        for r in rows:
            self.play(FadeIn(r[0]), Write(r[1]), run_time=1.2)
            self.wait(KEY_HOLD)  # 2 s hold after key equation
            self.wait(0.5)
        self.play(Write(card))
        self.wait(KEY_HOLD)  # 2 s hold after key equation
        self.wait(1.5)
        if os.environ.get("STILL_MID") == "1":
            return

        self.play(FadeOut(rows), FadeOut(card))
        but = T("But Y is not all of (0, 1):", 26, ORANGE_N).move_to([x0, 1.3, 0], aligned_edge=LEFT)
        m1 = MathTex(TEX["B_miss1"], font_size=32).next_to(but, DOWN, buff=0.4, aligned_edge=LEFT)
        m2 = MathTex(TEX["B_miss2"], font_size=32).next_to(m1, DOWN, buff=0.4, aligned_edge=LEFT)
        last = T("Y skips every number strictly between 1/2 and 1,\n"
                 "strictly between 1/3 and 1/2, and so on.",
                 21, GREY, line_spacing=1.2).next_to(m2, DOWN, buff=0.5, aligned_edge=LEFT)
        self.play(FadeIn(but))
        self.play(Write(m1), run_time=1.5)
        self.wait(KEY_HOLD)  # 2 s hold after key equation
        self.play(Write(m2), run_time=1.5)
        self.wait(KEY_HOLD)  # 2 s hold after key equation
        self.play(FadeIn(last))
        self.wait(2.5)
        outro(self)


class S6_Checks(Scene):
    def construct(self):
        head = T("Is it a perfect matching?", 38).to_edge(UP, buff=0.5)
        self.play(Write(head))
        rows = [
            ("Is every blue number's match orange?", "S5_check1"),
            ("Does every blue number get a match?", "S5_check2"),
            ("Is every orange number matched?", "S6_check3"),
            ("Do two blue numbers share a match?", "S7_check4"),
        ]
        answers = ["Yes", "Yes", "Yes", "No"]
        grid = VGroup()
        for (q, key), a in zip(rows, answers):
            qt = T(q, 25)
            at = T(a, 26, GREEN if a == "Yes" else RED)
            mt = MathTex(TEX[key], font_size=36)
            grid.add(VGroup(qt, at, mt))
        for i, r in enumerate(grid):
            r[0].move_to(LEFT * 6.8 + UP * (1.7 - 1.25 * i), aligned_edge=LEFT)
            r[1].move_to(RIGHT * 0.5 + UP * (1.7 - 1.25 * i))
            r[2].move_to(RIGHT * 1.25 + UP * (1.7 - 1.25 * i), aligned_edge=LEFT)
        for r in grid:
            self.play(FadeIn(r[0]), run_time=0.7)
            self.play(FadeIn(r[1], scale=1.3), Write(r[2]), run_time=1.2)
            self.wait(KEY_HOLD)  # 2 s hold after key equation
            self.wait(0.6)
        foot = T("Everyone is matched. Nobody is left out. No two share a match.",
                 26, ORANGE_N).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(foot, shift=UP * 0.2))
        self.wait(2)
        outro(self)


class S7_DenseSparse(Scene):
    def construct(self):
        head = T("Dense on the left, sparse on the right", 34).to_edge(UP, buff=0.4)
        self.play(Write(head))
        top = NumberLine(x_range=[0, 0.0012, 0.0001], length=11, tick_size=0.05,
                         color=BLUE_N).shift(UP * 1.1)
        bot = NumberLine(x_range=[0, 11000, 1000], length=11, tick_size=0.05,
                         color=ORANGE_N).shift(DOWN * 1.9)
        tl = T("blue, magnified", 22, BLUE_N).next_to(top, UP, buff=0.6).align_to(top, LEFT)
        bl = T("orange", 22, ORANGE_N).next_to(bot, DOWN, buff=0.6).align_to(bot, LEFT)
        tnums = VGroup(*[MathTex(s, font_size=26, color=BLUE_N).next_to(top.n2p(v), UP, buff=0.15)
                         for s, v in (("0", 0), ("0.0001", 0.0001), ("0.001", 0.001))])
        bnums = VGroup(*[MathTex(s, font_size=26, color=ORANGE_N).next_to(bot.n2p(v), DOWN, buff=0.15)
                         for s, v in (("0", 0), ("1000", 1000), ("10000", 10000))])
        self.play(Create(top), Create(bot), FadeIn(tl), FadeIn(bl), FadeIn(tnums), FadeIn(bnums))

        l1 = Line(top.n2p(0.001), bot.n2p(1000), color=PINK, stroke_width=3)
        l2 = Line(top.n2p(0.0001), bot.n2p(10000), color=PINK, stroke_width=3)
        e1 = MathTex(TEX["S8_n1"], font_size=32).move_to(LEFT * 3.4 + DOWN * 0.4)
        e2 = MathTex(TEX["S8_n2"], font_size=32).move_to(RIGHT * 3.4 + DOWN * 0.4)
        self.play(Create(l1), Write(e1))
        self.wait(KEY_HOLD)  # 2 s hold after key equation
        self.play(Create(l2), Write(e2))
        self.wait(KEY_HOLD)  # 2 s hold after key equation
        self.wait(1)
        miss = T("Is any number between 1000 and 10000 missed?", 26, GREY).next_to(head, DOWN, buff=0.2)
        self.play(FadeIn(miss), FadeOut(e1), FadeOut(e2))

        y = ValueTracker(1000)
        bd = always_redraw(lambda: Dot(bot.n2p(y.get_value()), 0.08, color=ORANGE_N))
        td = always_redraw(lambda: Dot(top.n2p(1 / y.get_value()), 0.08, color=BLUE_N))
        ln = always_redraw(lambda: Line(td.get_center(), bd.get_center(), color=PINK, stroke_width=4))
        self.play(FadeIn(bd), FadeIn(td), FadeIn(ln))
        self.play(y.animate.set_value(10000), run_time=4, rate_func=smooth)
        self.play(y.animate.set_value(1729.641), run_time=2.5, rate_func=smooth)
        e3 = MathTex(TEX["S8_n3"], font_size=34).move_to(DOWN * 3.15 + LEFT * 0.6)
        self.play(Write(e3))
        self.wait(KEY_HOLD)  # 2 s hold after key equation
        none = T("None missed.", 30, ORANGE_N).next_to(e3, RIGHT, buff=0.6)
        self.play(FadeIn(none))
        self.wait(2)
        outro(self)


class S8_Conclusion(Scene):
    def construct(self):
        words = VGroup(*[T(w, 48) for w in ("Every.", "Number.", "Is.", "Matched.")]).arrange(RIGHT, buff=0.35)
        words.shift(UP * 1.6)
        for w in words:
            self.play(FadeIn(w, scale=1.2), run_time=0.45)
        self.wait(0.5)
        card = MathTex(TEX["S9_card"], font_size=64)
        card[0][1:6].set_color(BLUE_N)
        card[0][-6:-1].set_color(ORANGE_N)
        cap = T("Same cardinality: the numbers between 0 and 1 and the numbers greater than 1",
                24, GREY).next_to(card, DOWN, buff=0.4)
        self.play(Write(card), run_time=1.5)
        self.wait(KEY_HOLD)  # 2 s hold after key equation
        self.play(FadeIn(cap))
        self.wait(2)
        self.play(FadeOut(words), FadeOut(cap), card.animate.scale(0.7).to_edge(UP, buff=0.6))
        txt = T("To match (0, 1) with all the real numbers, swap 1/x for a different function,\n"
                "such as one built from arctan(x). There are many, and it hardly matters which.",
                26, line_spacing=1.3).shift(UP * 0.2)
        heart = T("Sets of real numbers can be paired up in a stretchy way\nwithout missing anyone.",
                  32, ORANGE_N, line_spacing=1.3).next_to(txt, DOWN, buff=0.7)
        self.play(FadeIn(txt))
        self.wait(2.5)
        self.play(FadeIn(heart, shift=UP * 0.2))
        self.wait(3)
        outro(self)


class S9_Credits(Scene):
    def construct(self):
        c = VGroup(T("Based on an answer by Alon Amit on Quora", 30),
                   T("“How does the set of all real numbers have the same cardinality\n"
                     "as the set of all real numbers between 0 and 1?”", 22, GREY, line_spacing=1.2)
                   ).arrange(DOWN, buff=0.4)
        self.play(FadeIn(c))
        self.wait(3)
        outro(self)


SCENES = ["S1_Question", "S2_BlueOrange", "S3_Matching", "S4_FlippedNaturals",
          "S5_SetBijection", "S6_Checks", "S7_DenseSparse", "S8_Conclusion", "S9_Credits"]
