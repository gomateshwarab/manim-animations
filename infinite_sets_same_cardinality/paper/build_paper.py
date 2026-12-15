"""
Build the rewritten companion paper for the film, with figures drawn from the mathematics.

    python paper/build_paper.py        (run from infinite_sets_same_cardinality/)

Needs: matplotlib, reportlab, sympy, Pillow and the DejaVu fonts (fonts-dejavu-core).
Writes paper/Infinite-Sets-Same-Cardinality.pdf and the figure PNGs in paper/figures/.
"""
import os
import sympy as sp
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle, Ellipse, FancyArrowPatch
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Image, KeepTogether,
                                HRFlowable, Table, TableStyle)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.fonts import addMapping
from PIL import Image as PI

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "figures")
OUT = os.path.join(HERE, "Infinite-Sets-Same-Cardinality.pdf")
os.makedirs(FIG, exist_ok=True)

BLUE, ORANGE, PINK, INK = "#4F8FCB", "#E8A04B", "#D9605F", "#222222"

# ---------- exact checks behind every number quoted in the text ----------
x, y = sp.symbols("x y", positive=True)
assert sp.solve_univariate_inequality(1 / x > 1, x, relational=False) == sp.Interval.open(0, 1)
assert sp.simplify((1 / (1 / y)) - y) == 0
assert sp.simplify(1 / x - 1 / y - (y - x) / (x * y)) == 0
assert sp.Rational(1, 1000) ** -1 == 1000 and sp.Rational(1, 10000) ** -1 == 10000
assert str(sp.N(1 / sp.Rational("1729.641"), 12)).startswith("0.000578154")
assert sp.solve(sp.Eq(1 / sp.Symbol("n"), sp.Rational(3, 10))) == [sp.Rational(10, 3)]
assert sp.solve(sp.Eq(1 / sp.Symbol("n"), 1 / sp.sqrt(2))) == [sp.sqrt(2)]
t = sp.Symbol("t", real=True)
g = sp.tan(sp.pi * (t - sp.Rational(1, 2)))
assert sp.simplify(sp.diff(g, t) - sp.pi / sp.sin(sp.pi * t) ** 2) == 0
assert sp.limit(g, t, 0, "+") == -sp.oo and sp.limit(g, t, 1, "-") == sp.oo
s = sp.Symbol("s", real=True)
assert sp.simplify(g.subs(t, sp.atan(s) / sp.pi + sp.Rational(1, 2)) - s) == 0


# ---------- figures ----------
def axis(ax, xmax, labels, blue_to=1.0):
    ax.add_patch(Rectangle((0, 0), blue_to, 0.18, color=BLUE, alpha=0.85, lw=0))
    ax.add_patch(Rectangle((blue_to, 0), xmax - blue_to, 0.18, color=ORANGE, alpha=0.85, lw=0))
    ax.annotate("", xy=(xmax + 0.6, 0), xytext=(0, 0),
                arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2))
    for v, lab in labels:
        ax.plot([v, v], [-0.08, 0.08], color=INK, lw=1)
        ax.text(v, -0.32, lab, ha="center", va="top", fontsize=10)
    ax.axis("off")


def fig1():
    f, ax = plt.subplots(figsize=(7, 1.4))
    axis(ax, 8, [(0, "0"), (1, "1"), (2, "2"), (4, "4"), (6, "6")])
    ax.text(0.5, 0.45, "(0, 1)", ha="center", color=BLUE, fontsize=10)
    ax.text(4.5, 0.45, "(1, ∞) — continues without end", ha="center", color=ORANGE, fontsize=10)
    ax.set_xlim(-0.3, 8.9); ax.set_ylim(-0.8, 0.9)
    p = os.path.join(FIG, "fig1_two_sets.png"); f.savefig(p, dpi=220, bbox_inches="tight"); plt.close(f)
    return p


def fig2():
    f, ax = plt.subplots(figsize=(7, 3.0))
    axis(ax, 18, [(0, "0"), (1, "1"), (2, "2"), (17, "17")])
    for a, b in [(1 / 2, 2), (1 / 17, 17), (4 / 5, 5 / 4), (1 / 3.14159265, 3.14159265), (1 / 9, 9)]:
        c, w = (a + b) / 2, b - a
        ax.add_patch(Arc((c, 0.18), w, min(w, 6.5), theta1=0, theta2=180, color=PINK, lw=1.4))
        ax.plot([a], [0.18], "o", color="#2F5F8F", ms=3); ax.plot([b], [0.18], "o", color="#9A5B12", ms=3)
    ax.set_xlim(-0.3, 19); ax.set_ylim(-0.8, 3.6)
    p = os.path.join(FIG, "fig2_reciprocal_arcs.png"); f.savefig(p, dpi=220, bbox_inches="tight"); plt.close(f)
    return p


def fig3():
    f, ax = plt.subplots(figsize=(5.2, 3.6))
    for cx, col, lab in [(0, ORANGE, "X = ℕ"), (3, BLUE, "Y = {1/n}")]:
        ax.add_patch(Ellipse((cx, 0), 1.3, 4.4, fill=False, color=col, lw=1.6))
        ax.text(cx, 2.45, lab, ha="center", color=col, fontsize=11)
    xs = ["1", "2", "3", "4", "5"]; ys = ["1", "1/2", "1/3", "1/4", "1/5"]
    for i, (a, b) in enumerate(zip(xs, ys)):
        yy = 1.5 - 0.65 * i
        ax.text(0, yy, a, ha="center", va="center", fontsize=11)
        ax.text(3, yy, b, ha="center", va="center", fontsize=11)
        ax.add_patch(FancyArrowPatch((0.3, yy), (2.55, yy), arrowstyle="-|>", mutation_scale=12, color=PINK, lw=1.3))
    ax.text(0, -1.75, "⋮", ha="center", fontsize=13); ax.text(3, -1.75, "⋮", ha="center", fontsize=13)
    ax.text(1.45, 1.85, "n ↦ 1/n", ha="center", fontsize=10, color=PINK)
    ax.set_xlim(-1, 4); ax.set_ylim(-2.5, 2.8); ax.axis("off")
    p = os.path.join(FIG, "fig3_naturals_bijection.png"); f.savefig(p, dpi=220, bbox_inches="tight"); plt.close(f)
    return p


F1, F2, F3 = fig1(), fig2(), fig3()

# ---------- document ----------
D = "/usr/share/fonts/truetype/dejavu/"
for n, f in [("DS", "DejaVuSans.ttf"), ("DS-B", "DejaVuSans-Bold.ttf"), ("DS-I", "DejaVuSans-Oblique.ttf"),
             ("DS-BI", "DejaVuSans-BoldOblique.ttf"), ("DSer", "DejaVuSerif.ttf"), ("DSer-I", "DejaVuSerif-Italic.ttf")]:
    pdfmetrics.registerFont(TTFont(n, D + f))
addMapping("DS", 0, 0, "DS"); addMapping("DS", 1, 0, "DS-B"); addMapping("DS", 0, 1, "DS-I"); addMapping("DS", 1, 1, "DS-BI")

GREY = HexColor("#666666")
body = ParagraphStyle("b", fontName="DS", fontSize=10.5, leading=15.5, spaceAfter=7, alignment=4)
disp = ParagraphStyle("d", parent=body, fontName="DSer", alignment=1, spaceBefore=3, spaceAfter=9)
h1 = ParagraphStyle("h1", fontName="DS-B", fontSize=19, leading=24, alignment=1, spaceAfter=4)
sub = ParagraphStyle("s", parent=body, alignment=1, textColor=GREY, fontSize=10)
h2 = ParagraphStyle("h2", fontName="DS-B", fontSize=12.5, leading=17, spaceBefore=10, spaceAfter=5)
thm = ParagraphStyle("thm", parent=body, leftIndent=6 * mm, rightIndent=6 * mm, backColor=HexColor("#F4F1EA"),
                     borderPadding=(5, 6, 5, 6), spaceBefore=6, spaceAfter=12)
cap = ParagraphStyle("c", parent=body, fontName="DS-I", fontSize=9, textColor=GREY, alignment=1, spaceAfter=10)
abs_ = ParagraphStyle("a", parent=body, fontSize=9.8, leading=14, leftIndent=10 * mm, rightIndent=10 * mm)


def v(s): return f'<font name="DSer-I">{s}</font>'


X, Y_, A, B, N, M = v("x"), v("y"), v("a"), v("b"), v("n"), v("m")
W = A4[0] - 44 * mm
S = []
P = lambda t, st=body: S.append(Paragraph(t, st))


def fig(p, c, w=W * 0.92):
    iw, ih = PI.open(p).size
    S.append(KeepTogether([Image(p, width=w, height=w * ih / iw), Spacer(1, 3), Paragraph(c, cap)]))


P("Infinite Sets Can Have the Same Cardinality", h1)
P("A short exposition, rewritten from an answer by Alon Amit on Quora", sub)
P("Companion to the Manim film in this folder · December 2026", sub)
S.append(HRFlowable(width="100%", thickness=0.6, color=HexColor("#BBBBBB"), spaceBefore=8, spaceAfter=8))
P("<b>Abstract.</b> Two sets have the same cardinality when their elements can be paired off with none left over "
  "on either side. We show that the open interval (0, 1) and the ray (1, ∞) have the same cardinality, using the "
  f"single map {X} ↦ 1/{X}, and that the same map pairs the natural numbers with their reciprocals. A closing "
  "remark gives one explicit pairing of (0, 1) with the whole real line, which answers the original question.", abs_)

P("1. What “the same size” means", h2)
P("For finite sets we compare sizes by counting. For infinite sets counting stops making sense, so we compare them "
  f"by pairing instead. A map {v('f')} : {v('A')} → {v('B')} is a <i>bijection</i> when every element of {v('B')} is the image of "
  f"exactly one element of {v('A')}. Equivalently, {v('f')} is one-to-one (different inputs give different outputs) and onto "
  f"(every element of {v('B')} is reached). If such a map exists we write |{v('A')}| = |{v('B')}| and say the sets have the same cardinality.")
P("The surprise is that a set can have the same cardinality as a set that seems far larger, and even as a part of itself.")

P("2. Two sets that look very different", h2)
P(f"Colour the numbers strictly between 0 and 1 blue, and the numbers greater than 1 orange. On the number line (Figure 1) "
  "the blue part has length one. The orange part has no end. It seems obvious that there are more orange numbers.")
fig(F1, "Figure 1. The blue set (0, 1) and the orange set (1, ∞).")

P("3. Pairing by reciprocals", h2)
P(f"Send each blue number {X} to its reciprocal 1/{X}. For example 1/2 goes to 2, 1/17 to 17, 4/5 to 5/4, and 1/π to π. "
  "Figure 2 draws each pair as an arc.")
fig(F2, "Figure 2. Each blue number joined to its reciprocal. Short arcs crowd near 1, while long arcs reach far to the right.")
P(f"<b>Proposition 1.</b> The map {v('f')}({X}) = 1/{X} is a bijection from (0, 1) onto (1, ∞). Hence |(0, 1)| = |(1, ∞)|.", thm)
P("<i>Proof.</i> There are four things to check.")
P(f"(i) <i>It is defined everywhere on (0, 1).</i> Every blue number is non-zero, so it has a reciprocal.")
P(f"(ii) <i>Blue goes to orange.</i> If 0 &lt; {X} &lt; 1, dividing 1 &gt; {X} by the positive number {X} gives 1/{X} &gt; 1.")
P(f"(iii) <i>Onto.</i> Take any {Y_} &gt; 1. Then {X} = 1/{Y_} satisfies 0 &lt; {X} &lt; 1, and {v('f')}({X}) = {Y_}.")
P(f"(iv) <i>One-to-one.</i> If 0 &lt; {A} &lt; {B}, then 1/{A} − 1/{B} = ({B} − {A})/({A}{B}) &gt; 0, so 1/{A} &gt; 1/{B}. "
  "Different blue numbers therefore have different images. ∎")

P("4. Crowded on one side, spread out on the other", h2)
P("The pairing distorts distances badly. The nearby numbers 0.001 and 0.0001 go to 1000 and 10000, which are far apart. "
  "But distortion does not lose anything. Every orange number between 1000 and 10000 has a partner between 0.0001 and 0.001. "
  "For instance, 1729.641 is the image of 1/1729.641 = 0.000578154…. A bijection only has to pair elements; it does not "
  "have to preserve lengths.")

P("5. The natural numbers and their reciprocals", h2)
P(f"Restrict the same rule to the natural numbers ℕ = {{1, 2, 3, …}}. Let {v('Y')} = {{1, 1/2, 1/3, …}}, the set of all 1/{N}.")
P(f"<b>Proposition 2.</b> The map {v('g')}({N}) = 1/{N} is a bijection from ℕ onto {v('Y')}. Hence |ℕ| = |{v('Y')}|.", thm)
P(f"<i>Proof.</i> It is onto because {v('Y')} is defined as the set of values 1/{N}. It is one-to-one because "
  f"1/{N} − 1/{M} = ({M} − {N})/({N}{M}), which is non-zero when {N} ≠ {M}. ∎")
fig(F3, "Figure 3. The bijection n ↦ 1/n from ℕ onto Y.", W * 0.55)
P(f"This pairing does <i>not</i> fill the interval. The number 0.3 is not in {v('Y')}, because 1/{N} = 0.3 forces {N} = 10/3, "
  f"which is not a natural number. Similarly 1/√2 is missing, because it would need {N} = √2. In fact {v('Y')} contains no number "
  f"strictly between 1/({N}+1) and 1/{N}, for any {N}. So {v('Y')} is a thin part of (0, 1), even though it is infinite.")

P("6. From (0, 1) to all real numbers", h2)
P("Amit's answer notes that other functions finish the job, and mentions arctan. One concrete choice is")
P(f"{v('h')}({X}) = tan(π({X} − ½)),  0 &lt; {X} &lt; 1.", disp)
P(f"Its derivative π / sin²(π{X}) is positive, so {v('h')} is strictly increasing and therefore one-to-one. As {X} → 0⁺ it tends "
  f"to −∞, and as {X} → 1⁻ it tends to +∞, so it takes every real value. Its inverse is {Y_} ↦ arctan({Y_})/π + ½. Hence "
  "|(0, 1)| = |ℝ|, which answers the question in the title of Amit's answer. The idea is the same as in Section 3: an "
  "interval can be stretched onto a much longer set without skipping any point.")

P("7. Note on sources", h2)
P("The blue/orange picture, the reciprocal pairing, the examples 1/2, 1/17, 4/5, 1/π and 1729.641, and the mention of "
  "arctan come from Alon Amit's answer on Quora to “How does the set of all real numbers have the same cardinality as the "
  "set of all real numbers between 0 and 1?”. The text and figures here are new. Section 5 and the explicit map in "
  "Section 6 were added for this companion. Every number and identity in this paper is checked with sympy when the PDF is "
  "built (paper/build_paper.py).")


def footer(c, d):
    c.saveState(); c.setFont("DS", 8); c.setFillColor(GREY)
    c.drawString(22 * mm, 11 * mm, "Infinite Sets Can Have the Same Cardinality · companion paper")
    c.drawRightString(A4[0] - 22 * mm, 11 * mm, str(d.page)); c.restoreState()


SimpleDocTemplate(OUT, pagesize=A4, leftMargin=22 * mm, rightMargin=22 * mm, topMargin=20 * mm, bottomMargin=20 * mm,
                  title="Infinite Sets Can Have the Same Cardinality",
                  author="Companion paper, rewritten from an answer by Alon Amit").build(S, onFirstPage=footer, onLaterPages=footer)
print("wrote", OUT)
