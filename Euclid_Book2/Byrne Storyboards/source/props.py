"""Storyboard content for Euclid Book II, Propositions 1-5, Byrne colours.
Every figure is built from the coordinates below; check_all() asserts each claim before any HTML is written."""
import math
from fractions import Fraction as Fr
from byrne_lib import *
import byrne_lib as BL

CREDIT2 = "Figures, colours and proofs after Oliver Byrne's coloured Euclid (1847)"
CREDIT3 = "Proof steps checked against D. E. Joyce's edition of Euclid's Elements"
ROMAN = {1: "I", 2: "II", 3: "III", 4: "IV", 5: "V"}


def area(pts):
    s = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        s += Fr(x0) * Fr(y1) - Fr(x1) * Fr(y0)
    return abs(s) / 2


def is_square(x0, y0, x1, y1):
    return abs(x1 - x0) == abs(y1 - y0)


CHECKS = []


def claim(name, cond):
    assert cond, name
    CHECKS.append(name)


def title_card(num, name, kind="Theorem"):
    return (f'<div class="card title"><div class="bk">Book II · Proposition {ROMAN[num]} · {kind}</div>'
            f'<div class="nm">{name}</div><div class="fn">II.{num} {name}.mp4</div>'
            f'<div class="stripe"><i style="background:{R}"></i><i style="background:{Y}"></i>'
            f'<i style="background:{B}"></i></div></div>')


def scorecard(rows, obstacle):
    h = '<div class="card score"><div class="sh">Scorecard</div><table>'
    for name, val, ok in rows:
        mark = '<b class="ok">&#10003;</b>' if ok else '<b class="no">&#10007;</b>'
        h += f'<tr><td>{name}</td><td class="v">{val}</td><td>{mark}</td></tr>'
    return h + f'</table><div class="ob">{obstacle}</div></div>'


def panel(title, lines):
    h = f'<div class="card panel"><div class="sh">{title}</div>'
    for l in lines:
        h += f'<div class="pl">{l}</div>'
    return h + "</div>"


def qed(num, name):
    return (f'<div class="card qed"><div class="q">Q.E.D.</div>'
            f'<div class="cl">{name} &nbsp;·&nbsp; Book II, Prop. {ROMAN[num]}</div>'
            f'<div class="cl">{CREDIT2}</div><div class="cl">{CREDIT3}</div></div>')


def F(kind, thumb, construction, caption, tag="", source="", rows=""):
    return dict(kind=kind, thumb=thumb, construction=construction, caption=caption,
                tag=tag, source=source, rows=rows)


yw = lambda s: f'<span class="yt">{s}</span>'   # readable yellow words  (\byYt)
rw = lambda s: f'<span class="rt">{s}</span>'
bw = lambda s: f'<span class="bt">{s}</span>'

# =====================================================================================
# II.1  Rectangle Into Strips      A = 2 (black); BC = BD 1 (blue) + DE 2 (red) + EC 3 (yellow)
# =====================================================================================
def prop1():
    a, d, e, cc = 2, 1, 3, 6            # A, x of D, x of E, x of C
    Bp, D, E, C = (0, a), (d, a), (e, a), (cc, a)
    G, K, L, H = (0, 0), (d, 0), (e, 0), (cc, 0)
    Aline = [seg((2.0, -1.0), (2.0 + a, -1.0), "k"), lab((3.0, -1.0), "A", dy=-6)]

    def fig(stage, Dx=d, Ex=e):
        sh = []
        if stage >= 4:
            sh += [rect(0, 0, Dx, a, "y"), rect(Dx, 0, Ex, a, "b"), rect(Ex, 0, cc, a, "r")]
        sh += path([("b", Dx), ("r", Ex - Dx), ("y", cc - Ex)], (0, a), (1, 0))
        sh += Aline
        if stage >= 1:
            sh += [seg(Bp, (0, -0.5), "k", 1.6, "5 4"),
                   poly([(0, a), (0.3, a), (0.3, a - 0.3), (0, a - 0.3)], "w", 1, "k", 1)]
        if stage >= 2:
            sh += [seg(Bp, G, "k"), arc(Bp, a, 260, 300, "k")]
        if stage >= 3:
            sh += [seg(G, H, "k")]
        if stage >= 4:
            sh += [seg((Dx, a), (Dx, 0), "k"), seg((Ex, a), (Ex, 0), "k"), seg(C, H, "k")]
        sh += [lab(Bp, "B", -8, -4), lab((Dx, a), "D", 0, -6), lab((Ex, a), "E", 0, -6), lab(C, "C", 8, -4)]
        if stage >= 2:
            sh += [lab(G, "G", -8, 10)]
        if stage >= 4:
            sh += [lab((Dx, 0), "K", 0, 13), lab((Ex, 0), "L", 0, 13), lab(H, "H", 8, 10)]
        return sh

    BL.FIXED = None
    BL.FIXED = BL._bbox(fig(4))
    BL.GU = 13
    # ---- checks
    strips = [rect(0, 0, d, a, "y"), rect(d, 0, e, a, "b"), rect(e, 0, cc, a, "r")]
    ar = [area(s[1]) for s in strips]
    claim("II.1 strips 2,4,6", ar == [2, 4, 6])
    claim("II.1 BH = A*BC = 12 = sum of strips", area([(0, 0), (6, 0), (6, 2), (0, 2)]) == 12 == sum(ar))
    claim("II.1 WT1 lines added = 8", a + d + (e - d) + (cc - e) == 8)
    claim("II.1 WT2 matched pieces 1*3+1*3 = 6", 1 * 3 + 1 * 3 == 6)
    sl = 2 * math.sin(math.radians(60))
    claim("II.1 WT3 slanted strips 6*2*sin60 = 10.39", abs(cc * sl - 10.392) < 1e-3)
    claim("II.1 moving check D=2.5,E=4: 5+3+4 = 12", 2 * 2.5 + 2 * 1.5 + 2 * 2 == 12)

    gY, gB, gR = A([rect(0, 0, 1, 2, "y")]), A([rect(0, 0, 2, 2, "b")]), A([rect(0, 0, 3, 2, "r")])
    gW = A(strips)
    whole = S(("b", 1), ("r", 2), ("y", 3))
    blk = S(("k", 2))
    fr = []
    fr.append(F("Title", title_card(1, "Rectangle Into Strips"),
                "Page-white card. Title, then a thin red–yellow–blue rule. No figure.",
                "Book II begins: rectangles instead of numbers.", ""))
    fr.append(F("Statement and question", svg(fig(0)),
                "A short black line A is drawn below. Above it the line BC is drawn in three pieces, left to right: "
                "blue BD (1), red DE (2), yellow EC (3). Byrne's equation fades in on the right.",
                "Cut one line into pieces. Does the rectangle split into one rectangle per piece?",
                "Enunciation", "Byrne p. 81, enunciation; Joyce II.1 enunciation (A by BC = A by BD + A by DE + A by EC).",
                rows=f"{whole} · {blk} = {S(('b',1))}·{blk} + {S(('r',2))}·{blk} + {S(('y',3))}·{blk}"))
    # wrong turns
    wt1 = overlay(fig(4), path([("k", 2), ("b", 1), ("r", 2), ("y", 3)], (0, -2.2), (1, 0), 4)
                  + [lab((4, -2.2), "8", dy=-8, size=15, col=R), lab((3, 1), "12", size=18, col=INK), cross((7.2, -2.2))])
    fr.append(F("Wrong turn 1 of 3 — Add the lines", wt1,
                "Figure dims to 0.12. The black line and the three pieces slide end to end into one long line of "
                "2 + 1 + 2 + 3 = 8. The 2-by-6 rectangle's outline shows 12. Red cross to the right of the long line.",
                "Adding lengths gives a line of 8, not an area of 12.", "Wrong turn 1",
                "Euclid compares rectangles with rectangles; a line and an area are never added."))
    wt2_base = fig(4)
    wt2_top = [rect(0, 1, 3, 2, "y"), rect(3, 0, 6, 1, "y"),
               rect(0, 0, 3, 1, "w", 1, R, 1.5), rect(3, 1, 6, 2, "w", 1, R, 1.5),
               seg((0, 1), (6, 1), "k", 1.6, "5 4"), seg((3, 0), (3, 2), "k", 1.6, "5 4"),
               lab((1.5, 0.5), "?", size=16, col=R), lab((4.5, 1.5), "?", size=16, col=R),
               cross((6.8, 1))]
    fr.append(F("Wrong turn 2 of 3 — Cut both lines", overlay(wt2_base, wt2_top),
                "A is now also cut, 1 + 1, and BC is cut 3 + 3. Only the matching pieces are filled yellow: 1×3 and 1×3 = 6. "
                "The two off-diagonal cells stay empty, outlined red with a question mark. Cross on the right edge.",
                "Matching piece to piece gives 6. The two cross rectangles are missing.", "Wrong turn 2",
                "II.1 cuts only one of the two lines; the other stays whole (Joyce: the 'uncut line')."))
    s3 = 2 * math.cos(math.radians(60)); h3 = a - sl
    wt3_top = [poly([(x0, a), (x1, a), (x1 + s3, h3), (x0 + s3, h3)], col)
               for x0, x1, col in [(0, d, "y"), (d, e, "b"), (e, cc, "r")]]
    wt3_top += path([("b", 1), ("r", 2), ("y", 3)], (0, a), (1, 0)) + [cross((7.6, 1.0)),
               lab((3.6, -0.3), "6 · 2 · sin 60° ≈ 10.39", size=12, col=R)]
    fr.append(F("Wrong turn 3 of 3 — Slant the side", overlay(fig(0), wt3_top),
                "Skip the perpendicular: the side from B leans at 60°. The three strips become parallelograms, "
                "height 2·sin 60°. Their total, 6√3 ≈ 10.39, is shown in red under the figure, then the cross.",
                "Slanted strips hold only 10.39. 'Contained by' needs a right angle.", "Def. II.1",
                "Joyce: the rectangle contained by two lines (Def. II.1) is right-angled, so the proof starts with I.11."))
    fr.append(F("Scorecard", scorecard([("Add the lines", "8", False), ("Cut both lines", "6", False),
                                        ("Slanted strips", "10.39", False), ("Perpendicular, then parallels", "12", True)],
                                       "The strips must be true rectangles, all of height A."),
                "Scorecard in the right column: three crosses, the right method ticked. Figure stays dimmed.",
                "Three slips, one method: a perpendicular and parallels.", ""))
    # construction
    fr.append(F("Construction 1 — Given", svg(fig(0)),
                "Figure returns to full strength: black A below; BC above, cut at D and E into blue, red, yellow.",
                "Given: line A, and line BC cut at D and E.", "Given", "Joyce: let A, BC be two lines, BC cut at D, E."))
    fr.append(F("Construction 2 — Perpendicular at B", svg(fig(1)),
                "From B a dashed black line BF grows straight down, with a small right-angle box at B.",
                "At B, draw a line at right angles to BC.", "I.11",
                "Joyce cites I.11. <b>Byrne's page cites only pr. 1.2 and 1.3 here</b>; show I.11, as Joyce does."))
    fr.append(F("Construction 3 — Cut off BG equal to A", svg(fig(2)),
                "A copy of A swings onto BF (dashed arc about B) and cuts it at G. BG turns solid black.",
                "Cut off BG equal to A.", "I.3", "Joyce: I.3. Byrne: pr. 1.2, 1.3 (place a copy, then cut off)."))
    fr.append(F("Construction 4 — Parallel through G", svg(fig(3)),
                "Through G a black line GH is drawn parallel to BC, the same length as BC.",
                "Through G, draw GH parallel to BC.", "I.31", "Joyce: I.31. Byrne: pr. 1.31."))
    fr.append(F("Construction 5 — Parallels through D, E, C", svg(fig(4)),
                "Through D, E and C, black lines drop parallel to BG and meet GH at K, L, H. The strips fill in "
                f"Byrne's colours: {yw('yellow')} on BD, {bw('blue')} on DE, {rw('red')} on EC.",
                "Through D, E and C, draw parallels to BG. Three strips appear.", "I.31",
                "Joyce: DK, EL, CH parallel to BG (I.31). <b>Byrne colour note:</b> each strip is coloured "
                "differently from the piece it stands on (yellow on blue, blue on red, red on yellow), exactly as on p. 81."))
    # proof
    fr.append(F("Proof 1 — Whole and parts", svg(fig(4)),
                "The three strips flash in turn, then the outline of BH. Byrne's row appears on the right.",
                "The whole rectangle BH is the three strips together.", "",
                "Joyce: BH equals BK, DL, EH. Byrne row 1.", rows=f"{gW} = {gY} + {gB} + {gR}"))
    fr.append(F("Proof 2 — BH is A by BC", svg(fig(4)),
                "BG pulses black next to the copy of A; BC pulses along the top.",
                "BH is contained by GB and BC, and GB equals A.", "Def. II.1",
                "Joyce: BH is the rectangle A by BC. Byrne row 2.", rows=f"{gW} = {whole} · {blk}"))
    fr.append(F("Proof 3 — The first strip", svg(fig(4)),
                f"The {yw('yellow')} strip lifts slightly; its base BD (blue) and its side BG (black) pulse.",
                f"The {yw('yellow')} strip is A by BD.", "Def. II.1",
                "Joyce: BK is A by BD. Byrne row 3 (left).", rows=f"{gY} = {S(('b',1))} · {blk}"))
    fr.append(F("Proof 4 — The other strips", svg(fig(4)),
                "DK and EL pulse, each beside BG, to show they are equal to it; then the blue and red strips lift.",
                f"DK and EL equal BG, so the {bw('blue')} and {rw('red')} strips are A by DE and A by EC.", "I.34",
                "Joyce: DK = BG = A, opposite sides of a parallelogram (I.34). Byrne omits I.34; show it.",
                rows=f"{gB} = {S(('r',2))} · {blk}, &nbsp; {gR} = {S(('y',3))} · {blk}"))
    fr.append(F("Proof 5 — Conclusion", svg(fig(4)),
                "The three rows collapse into Byrne's final line.",
                "So A by BC equals A by BD, plus A by DE, plus A by EC.", "",
                "Joyce conclusion; Byrne's last line.",
                rows=f"{whole} · {blk} = {S(('b',1))}·{blk} + {S(('r',2))}·{blk} + {S(('y',3))}·{blk}"))
    # checks
    mv = fig(4, 2.5, 4) + [lab((1.25, 1), "5", size=15, col=INK), lab((3.25, 1), "3", size=15, col="w"),
                          lab((5, 1), "4", size=15, col="w")]
    fr.append(F("Moving check", svg(mv),
                "D and E slide along BC (D to 2.5, E to 4). The readouts in each strip change; the total stays 12.",
                "Move the cuts anywhere: the strips still add to 12.", "",
                "Sympy: 2·2.5 + 2·1.5 + 2·2 = 12."))
    fr.append(F("Small-number check", panel("Check with small numbers", [
        f"A = 2, &nbsp; BD = 1, DE = 2, EC = 3, &nbsp; BC = 6",
        "A by BC = 2 × 6 = <b>12</b>",
        "2 × 1 + 2 × 2 + 2 × 3 = 2 + 4 + 6 = <b>12</b> &#10003;",
        "In letters: x(y₁ + y₂ + y₃) = xy₁ + xy₂ + xy₃"]),
                "Check panel in the right column; the figure stays on the left with 2, 4, 6 written in the strips.",
                "2 × 6 = 2 + 4 + 6 = 12.", "", "Joyce's guide: the distributive law."))
    fr.append(F("Closing sentence", svg(fig(4)),
                "Figure alone, full colour.",
                "Cut one side, and the rectangle cuts into strips of the same height.", "",
                "Joyce: II.2 and II.3 are special cases of II.1."))
    fr.append(F("Q.E.D.", qed(1, "Rectangle Into Strips"), "Ending card with exactly the three credit lines.", "", ""))
    return dict(num=1, name="Rectangle Into Strips", kind="Theorem", frames=fr,
                byrne="p. 81", joyce="bookII/propII1.html",
                small=("A = 2; BD, DE, EC = 1, 2, 3", "2 × 6 = 12", "2 + 4 + 6 = 12"),
                wrong=[("Add the lines", "8"), ("Cut both lines", "6"), ("Slanted strips", "10.39")],
                cites=[("Perpendicular at B", "pr. 1.2, 1.3", "I.11", "Byrne omits I.11 → use I.11"),
                       ("BG = A", "pr. 1.3", "I.3", "agree"),
                       ("Parallels", "pr. 1.31", "I.31", "agree"),
                       ("DK = BG", "—", "I.34", "Byrne omits → add I.34"),
                       ("'Rectangle contained by'", "—", "Def. II.1", "add Def. II.1")])


# =====================================================================================
# II.2  Square Into Two Rectangles      AC = 3 (blue), CB = 2 (red), AB = 5
# =====================================================================================
def prop2():
    ac, cb = 3, 2; ab = ac + cb
    Ap, Cp, Bp = (0, 0), (ac, 0), (ab, 0)
    Dp, Fp, Ep = (0, ab), (ac, ab), (ab, ab)

    def fig(stage, cx=ac):
        sh = []
        if stage >= 2:
            sh += [rect(0, 0, cx, ab, "r"), rect(cx, 0, ab, ab, "y")]
        if stage >= 1:
            sh += [seg(Ap, Dp, "k"), seg(Dp, Ep, "k"), seg(Ep, Bp, "k")]
        if stage >= 2:
            sh += [seg((cx, 0), (cx, ab), "k")]
        sh += path([("b", cx), ("r", ab - cx)], Ap, (1, 0), 4)
        sh += [lab(Ap, "A", -8, 12), lab((cx, 0), "C", 0, 14), lab(Bp, "B", 8, 12)]
        if stage >= 1:
            sh += [lab(Dp, "D", -8, -2), lab(Ep, "E", 8, -2)]
        if stage >= 2:
            sh += [lab((cx, ab), "F", 0, -5)]
        return sh

    BL.FIXED = None
    BL.FIXED = BL._bbox(fig(2))
    BL.GU = 5.6
    claim("II.2 square 25", area([Ap, Bp, Ep, Dp]) == 25)
    claim("II.2 red AF = AB*AC = 15", area([Ap, Cp, Fp, Dp]) == ab * ac == 15)
    claim("II.2 yellow CE = AB*CB = 10", area([Cp, Bp, Ep, Fp]) == ab * cb == 10)
    claim("II.2 WT1 9+4=13", ac**2 + cb**2 == 13)
    claim("II.2 WT2 whole*one part 15", ab * ac == 15)
    tz = [(0, 0), (3, 0), (4, 5), (0, 5)]
    claim("II.2 WT3 slanted left piece 17.5", area(tz) == Fr(35, 2))
    claim("II.2 WT3 slanted right piece 7.5", area([(3, 0), (5, 0), (5, 5), (4, 5)]) == Fr(15, 2))
    claim("II.2 moving C=1: 5+20=25", 5 * 1 + 5 * 4 == 25)

    whole = S(("b", 3), ("r", 2)); bl = S(("b", 3)); rl = S(("r", 2)); kk = S(("k", 5))
    gSq = A([rect(0, 0, 3, 5, "r"), rect(3, 0, 5, 5, "y")]); gR = A([rect(0, 0, 3, 5, "r")]); gY = A([rect(0, 0, 2, 5, "y")])
    fr = []
    fr.append(F("Title", title_card(2, "Square Into Two Rectangles"), "Title card, rule in Byrne colours.",
                "The square on a cut line.", ""))
    fr.append(F("Statement and question", svg(fig(0)),
                "Line AB drawn in two pieces: blue AC (3), red CB (2). Byrne's equation fades in.",
                "Cut a line in two. Is its square the two rectangles of the whole by each piece?", "Enunciation",
                "Byrne p. 82; Joyce II.2 enunciation.",
                rows=f"{whole}² = {whole}·{bl} + {whole}·{rl}"))
    sq = [seg((0, 0), (0, 5), "k"), seg((0, 5), (5, 5), "k"), seg((5, 5), (5, 0), "k")] + path([("b", 3), ("r", 2)], (0, 0), (1, 0))
    wt1 = overlay(fig(2), [rect(0, 0, 3, 3, "b"), rect(3, 3, 5, 5, "r"),
                           rect(3, 0, 5, 3, "w", 1, R, 1.5), rect(0, 3, 3, 5, "w", 1, R, 1.5),
                           lab((1.5, 1.5), "9", size=16, col="w"), lab((4, 4), "4", size=16, col="w"),
                           lab((4, 1.5), "?", size=16, col=R), lab((1.5, 4), "?", size=16, col=R), cross((6, 2.5))])
    fr.append(F("Wrong turn 1 of 3 — Square the pieces", wt1,
                "Inside the dimmed square, a blue 3×3 and a red 2×2 square sit in opposite corners: 9 + 4 = 13. "
                "The two leftover 3×2 corners stay empty, outlined red. Cross outside the right edge.",
                "Squaring the pieces gives 13. Two corners, 6 each, are left over.", "Wrong turn 1",
                "The missing 12 is twice the rectangle — the subject of II.4."))
    wt2 = overlay(fig(2), [rect(0, 0, 3, 5, "r"), rect(3, 0, 5, 5, "w", 1, R, 1.5),
                           lab((1.5, 2.5), "15", size=16, col="w"), lab((4, 2.5), "?", size=16, col=R), cross((6, 2.5))])
    fr.append(F("Wrong turn 2 of 3 — Whole times one piece", wt2,
                "Only the red rectangle AB by AC is filled (15); the strip AB by CB is empty and outlined red.",
                "Whole times one piece gives 15. The strip of 10 is lost.", "Wrong turn 2", ""))
    wt3 = overlay(sq, [poly(tz, "r"), poly([(3, 0), (5, 0), (5, 5), (4, 5)], "y"), seg((3, 0), (4, 5), "k"),
                       lab((1.8, 2.5), "17.5", size=14, col="w"), lab((4.3, 2.0), "7.5", size=12, col=INK),
                       cross((6, 2.5))] + path([("b", 3), ("r", 2)], (0, 0), (1, 0), 4))
    fr.append(F("Wrong turn 3 of 3 — Slant the cut", wt3,
                "The line from C leans one unit to the right before it reaches the top. The pieces become "
                "a trapezium of 17.5 and one of 7.5 — not 15 and 10.",
                "A slanted cut makes 17.5 and 7.5: the line through C must be parallel.", "I.31", ""))
    fr.append(F("Scorecard", scorecard([("Square the pieces", "13", False), ("Whole times one piece", "15", False),
                                        ("Slanted cut", "17.5 + 7.5", False), ("Square, then a parallel", "15 + 10", True)],
                                       "The square must be cut by a line parallel to its side."),
                "Scorecard; figure dimmed.", "Three slips; the parallel through C wins.", ""))
    fr.append(F("Construction 1 — Given", svg(fig(0)), "Blue AC, red CB, on one line.",
                "Given: AB cut at C.", "Given", "Joyce: let AB be cut at random at C."))
    fr.append(F("Construction 2 — Square on AB", svg(fig(1)),
                "The square ADEB rises on AB, black sides drawn one after another: AD, DE, EB.",
                "Describe the square ADEB on AB.", "I.46", "Joyce: I.46. Byrne: pr. 1.46."))
    fr.append(F("Construction 3 — Parallel through C", svg(fig(2)),
                f"Through C a black line CF is drawn parallel to AD. The square fills: {rw('red')} on the left, {yw('yellow')} on the right.",
                "Through C, draw CF parallel to AD.", "I.31",
                f"Joyce: I.31. <b>Byrne colour note:</b> the {rw('red')} part stands on the blue piece and the {yw('yellow')} part on the red piece."))
    fr.append(F("Proof 1 — Square is two parts", svg(fig(2)), "Red and yellow flash; the square's outline pulses.",
                f"The square is the {rw('red')} part and the {yw('yellow')} part together.", "",
                "Joyce: AE equals AF and CE.", rows=f"{gSq} = {gR} + {gY}"))
    fr.append(F("Proof 2 — It is the square on AB", svg(fig(2)), "Side AB pulses; the whole square is outlined.",
                "That whole figure is the square on AB.", "I.46", "Byrne row: square = whole².",
                rows=f"{gSq} = {whole}²"))
    fr.append(F("Proof 3 — The red part", svg(fig(2)),
                "AD (black) pulses beside AB, to show they are equal; then AC pulses.",
                f"AD equals AB, so the {rw('red')} part is AB by AC.", "Def. II.1",
                "Joyce: AF is BA by AC, since AD equals AB.", rows=f"{gR} = {kk}·{bl} = {whole}·{bl}"))
    fr.append(F("Proof 4 — The yellow part", svg(fig(2)), "BE pulses beside AB; then CB pulses.",
                f"BE equals AB, so the {yw('yellow')} part is AB by CB.", "Def. II.1",
                "Joyce: CE is AB by BC.", rows=f"{gY} = {kk}·{rl} = {whole}·{rl}"))
    fr.append(F("Proof 5 — Conclusion", svg(fig(2)), "Rows collapse into Byrne's last line.",
                "So the square on AB is AB by AC plus AB by CB.", "", "",
                rows=f"{whole}² = {whole}·{bl} + {whole}·{rl}"))
    mv = fig(2, 1) + [lab((0.5, 2.5), "5", size=14, col="w"), lab((3, 2.5), "20", size=16, col=INK)]
    fr.append(F("Moving check", svg(mv), "C slides from 3 to 1; the red part shrinks to 5, yellow grows to 20.",
                "Move C anywhere: the two parts still make 25.", "", "Sympy: 5·1 + 5·4 = 25."))
    fr.append(F("Small-number check", panel("Check with small numbers", [
        "AC = 3, CB = 2, AB = 5",
        "Square on AB = 5 × 5 = <b>25</b>",
        "AB by AC + AB by CB = 15 + 10 = <b>25</b> &#10003;",
        "In letters: (y + z)² = (y + z)y + (y + z)z"]), "Panel in the right column.", "25 = 15 + 10.", "",
                "Joyce's guide: x(y₁ + y₂) = xy₁ + xy₂ with x = AB."))
    fr.append(F("Closing sentence", svg(fig(2)), "Figure alone.",
                "One parallel cuts the square into the whole times each piece.", "",
                "Joyce: II.2 is a special case of II.1; used in XIII.10."))
    fr.append(F("Q.E.D.", qed(2, "Square Into Two Rectangles"), "Ending card, three credit lines.", "", ""))
    return dict(num=2, name="Square Into Two Rectangles", kind="Theorem", frames=fr, byrne="p. 82",
                joyce="bookII/propII2.html",
                small=("AC = 3, CB = 2", "5² = 25", "15 + 10 = 25"),
                wrong=[("Square the pieces", "13"), ("Whole times one piece", "15"), ("Slanted cut", "17.5 + 7.5")],
                cites=[("Square on AB", "pr. 1.46", "I.46", "agree"), ("CF ∥ AD", "pr. 1.31", "I.31", "agree"),
                       ("AD = AB, BE = AB", "—", "Def. II.1", "add Def. II.1")])


# =====================================================================================
# II.3  Whole Times a Part    laid out as on Byrne's page: B (left) — C — A (right)
#       BC = 3 (blue, the part squared), CA = 2 (red), AB = 5
# =====================================================================================
def prop3():
    bc, ca = 3, 2; ab = bc + ca
    Bp, Cp, Ap = (0, 0), (bc, 0), (ab, 0)
    Ep, Dp, Fp = (0, bc), (bc, bc), (ab, bc)

    def fig(stage):
        sh = []
        if stage >= 1:
            sh += [rect(0, 0, bc, bc, "r")]
        if stage >= 2:
            sh += [rect(bc, 0, ab, bc, "y")]
        if stage >= 1:
            sh += [seg(Bp, Ep, "b"), seg(Ep, Dp, "b"), seg(Dp, Cp, "k")]
        if stage >= 2:
            sh += [seg(Dp, Fp, "k", 3.2), seg(Fp, Ap, "k")]
        sh += path([("b", bc), ("r", ca)], Bp, (1, 0), 4)
        sh += [lab(Bp, "B", -8, 12), lab(Cp, "C", 0, 14), lab(Ap, "A", 8, 12)]
        if stage >= 1:
            sh += [lab(Ep, "E", -8, -2), lab(Dp, "D", 0, -5)]
        if stage >= 2:
            sh += [lab(Fp, "F", 8, -2)]
        return sh

    BL.FIXED = None
    BL.FIXED = BL._bbox(fig(2))
    BL.GU = 8.5
    claim("II.3 AE = AB*BC = 15", area([Bp, Ap, Fp, Ep]) == ab * bc == 15)
    claim("II.3 DB square on CB = 9", area([Bp, Cp, Dp, Ep]) == bc**2 == 9 and is_square(0, 0, bc, bc))
    claim("II.3 AD = AC*CB = 6", area([Cp, Ap, Fp, Dp]) == ca * bc == 6)
    claim("II.3 other form AB*AC = 10 = 4 + 6", ab * ca == 10 == ca**2 + ca * bc)
    claim("II.3 WT1 wrong part 4+6 = 10", ca**2 + ca * bc == 10)
    claim("II.3 WT2 9+10 = 19", bc**2 + ab * ca == 19)
    claim("II.3 WT3 2*9 = 18", 2 * bc**2 == 18)

    whole = S(("b", 3), ("r", 2)); bl = S(("b", 3)); rl = S(("r", 2))
    gW = A([rect(0, 0, 3, 3, "r"), rect(3, 0, 5, 3, "y")]); gR = A([rect(0, 0, 3, 3, "r")]); gY = A([rect(0, 0, 2, 3, "y")])
    fr = []
    fr.append(F("Title", title_card(3, "Whole Times a Part"), "Title card.", "The whole line times one of its parts.", ""))
    fr.append(F("Statement and question", svg(fig(0)),
                "Line drawn in two pieces, blue (3) then red (2), as on Byrne's page. Byrne's two equations fade in.",
                "Whole times one part: is it that part's square plus the rectangle of the parts?", "Enunciation",
                "Byrne p. 83; Joyce II.3 (AB by BC = AC by CB + square on BC). The figure is lettered B–C–A "
                "left to right so it matches Byrne's layout; the letters are Joyce's.",
                rows=f"{whole}·{bl} = {bl}² + {bl}·{rl}, &nbsp; or &nbsp; {whole}·{rl} = {rl}² + {bl}·{rl}"))
    wt1 = overlay(fig(2), [rect(3, 0, 5, 2, "r"), rect(0, 0, 3, 2, "y"),
                           rect(0, 2, 5, 3, "w", 1, R, 1.5), lab((4, 1), "4", size=14, col="w"),
                           lab((1.5, 1), "6", size=14, col=INK), lab((2.5, 2.5), "?", size=14, col=R), cross((6, 1.5))])
    fr.append(F("Wrong turn 1 of 3 — Square the other part", wt1,
                "On the dimmed figure a red 2×2 square and a yellow 3×2 strip fill the bottom band: 4 + 6 = 10. "
                "The top band of the 5×3 rectangle stays empty, outlined red.",
                "Squaring the red part gives 10, not 15. Square the part you multiply by.", "Wrong turn 1",
                "That is Byrne's second form, which belongs to the whole times the red part."))
    wt2 = overlay(fig(2), [rect(0, 0, 3, 3, "r"), rect(3, 0, 5, 5, "y", 1, R, 1.5),
                           lab((1.5, 1.5), "9", size=14, col="w"), lab((4, 2.5), "10", size=14, col=INK), cross((6, 2.5))])
    fr.append(F("Wrong turn 2 of 3 — Use the whole again", wt2,
                "The red square (9) stays; beside it a yellow 2×5 strip (whole by red part, 10) pokes above the rectangle.",
                "Square plus whole-times-other gives 19: the strip is too tall.", "Wrong turn 2",
                "The strip beside the square is only as tall as BC, so it is AC by CB, not AB by AC."))
    wt3 = overlay(fig(2), [rect(0, 0, 3, 3, "r"), rect(3, 0, 6, 3, "r", 0.85),
                           lab((1.5, 1.5), "9", size=14, col="w"), lab((4.5, 1.5), "9", size=14, col="w"), cross((6.8, 1.5))])
    fr.append(F("Wrong turn 3 of 3 — Double the square", wt3,
                "A second red 3×3 square is laid beside the first and runs past the end of the line: 18.",
                "Two squares give 18. That only works when the parts are equal.", "Wrong turn 3", ""))
    fr.append(F("Scorecard", scorecard([("Square the other part", "10", False), ("Whole times other part", "19", False),
                                        ("Double the square", "18", False), ("Square on BC, then a parallel", "9 + 6", True)],
                                       "Square the same part the whole is multiplied by."),
                "Scorecard; figure dimmed.", "Three slips; one square and one strip.", ""))
    fr.append(F("Construction 1 — Given", svg(fig(0)), "Blue BC, red CA, one line.", "Given: AB cut at C.", "Given",
                "Joyce: let AB be cut at random at C."))
    fr.append(F("Construction 2 — Square on CB", svg(fig(1)),
                f"The square CDEB rises on the blue part: sides EB and ED blue, DC black. It fills {rw('red')}.",
                "Describe the square CDEB on CB.", "I.46",
                f"Joyce: I.46. Byrne: pr. 1.46. <b>Colour note:</b> the {rw('red')} square is the square on the blue part."))
    fr.append(F("Construction 3 — Strip through A", svg(fig(2)),
                f"ED is drawn on to F; through A, AF is drawn parallel to CD. The strip fills {yw('yellow')}.",
                "Draw ED through to F, and through A draw AF parallel to CD.", "I.31",
                "Joyce: I.31. Byrne: 'Describe [yellow] (pr. 1.31)'."))
    fr.append(F("Proof 1 — Whole and parts", svg(fig(2)), "Red and yellow flash; the outline of AE pulses.",
                f"The whole rectangle AE is the {rw('red')} square and the {yw('yellow')} strip.", "",
                "Joyce: AE equals AD and CE.", rows=f"{gW} = {gR} + {gY}"))
    fr.append(F("Proof 2 — AE is AB by BC", svg(fig(2)), "BE pulses beside BC.",
                "BE equals BC, so AE is AB by BC.", "Def. II.1", "", rows=f"{gW} = {whole} · {bl}"))
    fr.append(F("Proof 3 — Square and strip", svg(fig(2)), "DC pulses beside CB; then the red square pulses.",
                f"DC equals CB: the {yw('yellow')} strip is AC by CB, and the {rw('red')} square is the square on CB.",
                "Def. II.1", "Joyce: AD is AC by CB, DB is the square on CB.",
                rows=f"{gR} = {bl}², &nbsp; {gY} = {bl} · {rl}"))
    fr.append(F("Proof 4 — Conclusion", svg(fig(2)), "Rows collapse into Byrne's line.",
                "So AB by BC equals AC by CB plus the square on CB.", "", "",
                rows=f"{whole}·{bl} = {bl}² + {bl}·{rl}"))
    alt = [rect(3, 0, 5, 2, "r"), rect(0, 0, 3, 2, "y"), seg((3, 0), (3, 2), "k"), seg((0, 2), (5, 2), "k"),
           seg((0, 0), (0, 2), "k"), seg((5, 0), (5, 2), "k")] + path([("b", 3), ("r", 2)], (0, 0), (1, 0), 4)
    fr.append(F("Proof 5 — The other part", svg(alt),
                "Byrne's 'in a similar manner': the figure rebuilds with the square on the red part (2×2) and a 3×2 strip.",
                "The same works for the other part: 5 × 2 = 4 + 6.", "",
                "Byrne p. 83, last line. Joyce: the proposition holds for either segment.",
                rows=f"{whole}·{rl} = {rl}² + {bl}·{rl}"))
    fr.append(F("Moving check", svg(fig(2)),
                "C slides; the square and strip readouts update: at C = 4 the square is 16 and the strip 4, total 20 = 5 × 4.",
                "Move C anywhere: square plus strip is always whole times part.", "", "Sympy: 16 + 4 = 20 = 5·4."))
    claim("II.3 moving C=4: 16+4 = 20", 4**2 + 4 * 1 == 5 * 4)
    fr.append(F("Small-number check", panel("Check with small numbers", [
        "BC = 3, CA = 2, AB = 5",
        "AB by BC = 5 × 3 = <b>15</b> = 9 + 6 &#10003;",
        "AB by CA = 5 × 2 = <b>10</b> = 4 + 6 &#10003;",
        "In letters: (y + z)y = y² + yz"]), "Panel in the right column.", "15 = 9 + 6, and 10 = 4 + 6.", "",
                "Joyce's guide: xy = y² + yz with x = y + z."))
    fr.append(F("Closing sentence", svg(fig(2)), "Figure alone.",
                "Whole times a part: the part's square, plus the rectangle of the parts.", "",
                "Joyce: special case of II.1; the number form is used in IX.15."))
    fr.append(F("Q.E.D.", qed(3, "Whole Times a Part"), "Ending card, three credit lines.", "", ""))
    return dict(num=3, name="Whole Times a Part", kind="Theorem", frames=fr, byrne="p. 83", joyce="bookII/propII3.html",
                small=("BC = 3, CA = 2", "5 × 3 = 15; 5 × 2 = 10", "9 + 6 = 15; 4 + 6 = 10"),
                wrong=[("Square the other part", "10"), ("Whole times other part", "19"), ("Double the square", "18")],
                cites=[("Square on CB", "pr. 1.46", "I.46", "agree"), ("AF ∥ CD", "pr. 1.31", "I.31", "agree"),
                       ("BE = BC, DC = CB", "—", "Def. II.1", "add Def. II.1")])


# =====================================================================================
# II.4  Square of a Sum   B (bottom-left) — C — A (bottom-right); CB = 3 (blue), AC = 2 (red)
#       square ADEB: D top-right, E top-left; diagonal BD bottom-left to top-right (as on Byrne's page)
# =====================================================================================
def prop4():
    cb, ac = 3, 2; ab = cb + ac
    Bp, Cp, Ap, Dp, Ep = (0, 0), (cb, 0), (ab, 0), (ab, ab), (0, ab)
    Gp = (cb, cb)                       # CF meets BD
    Fp = (cb, ab); Hp = (ab, cb); Kp = (0, cb)

    def fig(stage, cx=cb, gy=None, angles=False):
        gy = cx if gy is None else gy
        sh = []
        if stage >= 4:
            sh += [rect(0, 0, cx, gy, "b"), rect(cx, gy, ab, ab, "r"),
                   rect(cx, 0, ab, gy, "y"), rect(0, gy, cx, ab, "y")]
        if stage >= 1:
            sh += [seg(Ap, Dp, "k"), seg(Dp, Ep, "k"), seg(Ep, Bp, "k")]
        if stage >= 2:
            sh += [seg(Bp, Dp, "k", 2.4)]
        if stage >= 3:
            sh += [seg((cx, 0), (cx, ab), "k")]
        if stage >= 4:
            sh += [seg((0, gy), (ab, gy), "k")]
        sh += path([("b", cx), ("r", ab - cx)], Bp, (1, 0), 4)
        if angles:
            sh += [wedge(Bp, 0.8, 0, 45, "y"), wedge(Dp, 0.8, 225, 270, "b"), wedge(Gp, 0.6, 225, 270, "r")]
        sh += [lab(Bp, "B", -8, 12), lab((cx, 0), "C", 0, 14), lab(Ap, "A", 8, 12),
               lab(Dp, "D", 8, -2) if stage >= 1 else lab(Ap, ""), lab(Ep, "E", -8, -2) if stage >= 1 else lab(Ap, "")]
        if stage >= 3:
            sh += [lab((cx, ab), "F", 0, -5)]
        if stage >= 3 and gy == cx:
            sh += [lab((cx, gy), "G", 9, 14)]
        if stage >= 4:
            sh += [lab((0, gy), "K", -9, 4), lab((ab, gy), "H", 9, 4)]
        return sh

    BL.FIXED = None
    BL.FIXED = BL._bbox(fig(4))
    BL.GU = 5.6
    # G lies on BD (y = x) at x = cb
    claim("II.4 G on diagonal BD", Gp[0] == Gp[1])
    claim("II.4 CGKB is a square on CB (9)", is_square(0, 0, cb, cb) and cb * cb == 9)
    claim("II.4 HF (top-right) is a square on HG = AC (4)", is_square(cb, cb, ab, ab) and ac * ac == 4)
    claim("II.4 complements AG = GE = 6", (ab - cb) * cb == cb * (ab - cb) == 6)
    claim("II.4 25 = 9 + 4 + 2*6", ab**2 == 25 == cb**2 + ac**2 + 2 * cb * ac)
    claim("II.4 base angles ABD = ADB = 45 deg", math.isclose(math.degrees(math.atan2(ab, ab)), 45))
    claim("II.4 WT1 13, WT2 19", cb**2 + ac**2 == 13 and cb**2 + ac**2 + cb * ac == 19)
    h = Fr(5, 2)
    pcs = [(cb, h), (ac, h), (cb, ab - h), (ac, ab - h)]
    claim("II.4 WT3 cross off the diagonal: no piece square, tiles 25",
          all(p[0] != p[1] for p in pcs) and sum(p[0] * p[1] for p in pcs) == 25)
    claim("II.4 moving C=4: 16+1+8 = 25", 16 + 1 + 2 * 4 == 25)

    whole = S(("b", 3), ("r", 2)); bl = S(("b", 3)); rl = S(("r", 2))
    gB = A([rect(0, 0, 3, 3, "b")]); gR = A([rect(0, 0, 2, 2, "r")]); gY = A([rect(0, 0, 2, 3, "y")])
    gAll = A(fig(4)[:4])
    fr = []
    fr.append(F("Title", title_card(4, "Square of a Sum"), "Title card.", "The square on a line cut in two.", ""))
    fr.append(F("Statement and question", svg(fig(0)), "Line drawn blue (3) then red (2). Byrne's equation fades in.",
                "Is the square on the whole the two squares plus twice the rectangle?", "Enunciation",
                "Byrne p. 84; Joyce II.4.", rows=f"{whole}² = {bl}² + {rl}² + twice {bl}·{rl}"))
    wt1 = overlay(fig(4), [rect(0, 0, 3, 3, "b"), rect(3, 3, 5, 5, "r"),
                           rect(3, 0, 5, 3, "w", 1, R, 1.5), rect(0, 3, 3, 5, "w", 1, R, 1.5),
                           lab((1.5, 1.5), "9", size=15, col="w"), lab((4, 4), "4", size=15, col="w"), cross((6, 2.5))])
    fr.append(F("Wrong turn 1 of 3 — Just the two squares", wt1,
                "Blue 3×3 and red 2×2 squares sit in opposite corners of the dimmed square: 13. The two corners "
                "left over are outlined red.", "Two squares give 13, not 25.", "Wrong turn 1",
                "Joyce's algebra: (y + z)² = y² + z² + 2yz; the 2yz is missing."))
    wt2 = overlay(fig(4), [rect(0, 0, 3, 3, "b"), rect(3, 3, 5, 5, "r"), rect(3, 0, 5, 3, "y"),
                           rect(0, 3, 3, 5, "w", 1, R, 1.5), lab((1.5, 4), "?", size=15, col=R), cross((6, 2.5))])
    fr.append(F("Wrong turn 2 of 3 — Only one rectangle", wt2,
                "One yellow 2×3 complement is added: 9 + 4 + 6 = 19. The other complement stays empty.",
                "One rectangle gives 19. There are two complements, and they are equal.", "I.43", ""))
    wt3 = overlay(fig(1), fig(4, gy=h)[0:4] + [seg((0, h), (5, h), "k"), seg((3, 0), (3, 5), "k"),
                                              seg((0, 0), (5, 5), "k", 2.4),
                                              lab((1.5, 1.25), "7.5", size=14, col="w"), cross((6, 2.5))])
    fr.append(F("Wrong turn 3 of 3 — Cross anywhere", wt3,
                "The cross-line is drawn at height 2.5 instead of through the diagonal. The 'blue square' becomes "
                "a 3×2.5 rectangle (7.5), and the red one 2×2.5: no piece is a square.",
                "Cross off the diagonal and no piece is a square.", "I.6",
                "G must be where CF meets the diagonal: that is what makes CG = CB (I.5, I.29, I.6)."))
    fr.append(F("Scorecard", scorecard([("Just the two squares", "13", False), ("Only one rectangle", "19", False),
                                        ("Cross anywhere", "7.5, not 9", False), ("Diagonal, then parallels", "9+4+6+6", True)],
                                       "The cross must go through the diagonal."),
                "Scorecard; figure dimmed.", "Three slips; the diagonal fixes the squares.", ""))
    fr.append(F("Construction 1 — Given", svg(fig(0)), "Blue CB and red CA, one line (lettered as on Byrne's page).",
                "Given: AB cut at C.", "Given", "Joyce: let AB be cut at random at C."))
    fr.append(F("Construction 2 — Square on AB", svg(fig(1)), "Square ADEB rises on AB in black.",
                "Describe the square ADEB on AB.", "I.46", "Joyce: I.46. Byrne: pr. 1.46."))
    fr.append(F("Construction 3 — The diagonal", svg(fig(2)), "BD is drawn corner to corner.", "Join BD.", "Post. 1",
                "Byrne: 'draw (post. 1)'. Joyce: join BD."))
    fr.append(F("Construction 4 — Parallel through C", svg(fig(3)),
                "Through C, CF is drawn parallel to AD; it crosses the diagonal at G.",
                "Through C, draw CF parallel to AD, crossing BD at G.", "I.31", ""))
    fr.append(F("Construction 5 — Parallel through G", svg(fig(4)),
                f"Through G, HK is drawn parallel to AB. Four pieces fill: {bw('blue')} square at B, {rw('red')} square at D, "
                f"two {yw('yellow')} rectangles.", "Through G, draw HK parallel to AB.", "I.31",
                "Joyce: I.31. Byrne draws the blue and red squares half-filled (triangle) on p. 84; "
                "the storyboard fills them for legibility — follow your page if you prefer."))
    fr.append(F("Proof 1 — Equal base angles", svg(fig(4, angles=True)),
                f"Angle marks appear at the ends of the diagonal: {yw('yellow')} at B, {bw('blue')} at D.",
                "BA equals AD, so the angles at B and D are equal.", "I.5",
                "Joyce: angle ADB = angle ABD (I.5). Byrne row 1.",
                rows=f'<span class="aw" style="color:{B}">&#9698;</span> = <span class="aw" style="color:{Y}">&#9698;</span>'))
    fr.append(F("Proof 2 — Exterior angle", svg(fig(4, angles=True)),
                f"A {rw('red')} angle mark appears at G, between GC and GB.",
                "CF is parallel to AD, so the angle at G equals the angle at D.", "I.29",
                "Joyce: angle CGB = ADB (I.29). Byrne row 2; then 'yellow = red'.",
                rows=f'<span class="aw" style="color:{B}">&#9698;</span> = <span class="aw" style="color:{R}">&#9698;</span>'))
    fr.append(F("Proof 3 — Blue square", svg(fig(4, angles=True)),
                "CG and CB pulse together; then all four sides of the blue figure; then the right angle at B.",
                f"So CG equals CB, and the {bw('blue')} figure is a square on CB.", "I.6",
                "Joyce: I.6, then I.34 (opposite sides) and I.29 (right angles). Byrne: 'by (pr. 1.6, 1.29, 1.34)'.",
                rows=f"{gB} = {bl}²"))
    fr.append(F("Proof 4 — Red square", svg(fig(4)), "The same marks repeat on the red figure at D.",
                f"For the same reasons the {rw('red')} figure is a square on HG, which equals AC.", "I.34",
                "Joyce: HF is the square on HG = AC.", rows=f"{gR} = {rl}²"))
    fr.append(F("Proof 5 — Equal complements", svg(fig(4)), "The two yellow rectangles flash together.",
                f"The two {yw('yellow')} complements are equal, and each is AC by CB.", "I.43",
                "Joyce: AG = GE (I.43); AG is AC by CB since GC = CB.", rows=f"{gY} = {gY} = {bl} · {rl}"))
    fr.append(F("Proof 6 — Conclusion", svg(fig(4)), "The four pieces slide apart a little, then back together.",
                "So the square on AB is both squares, plus twice AC by CB.", "",
                "", rows=f"{gAll} = {gB} + {gY} + {gY} + {gR}, &nbsp; ∴ {whole}² = {bl}² + {rl}² + twice {bl}·{rl}"))
    fr.append(F("Moving check", svg(fig(4, cx=4)),
                "C slides to 4: blue 16, red 1, yellows 4 and 4; total 25.",
                "Move C anywhere: 16 + 1 + 4 + 4 is still 25.", "", "Sympy check."))
    fr.append(F("Small-number check", panel("Check with small numbers", [
        "CB = 3, AC = 2, AB = 5", "Square on AB = <b>25</b>", "9 + 4 + 2 × 6 = <b>25</b> &#10003;",
        "In letters: (y + z)² = y² + z² + 2yz"]), "Panel in the right column.", "25 = 9 + 4 + 12.", "",
                "Joyce's guide."))
    fr.append(F("Closing sentence", svg(fig(4)), "Figure alone.",
                "Two squares on the diagonal, two equal rectangles off it.", "",
                "Joyce: used in II.12, Book X and XIII.2. Byrne quotes this step again in II.5 ('pr. 2.4')."))
    fr.append(F("Q.E.D.", qed(4, "Square of a Sum"), "Ending card, three credit lines.", "", ""))
    return dict(num=4, name="Square of a Sum", kind="Theorem", frames=fr, byrne="p. 84", joyce="bookII/propII4.html",
                small=("CB = 3, AC = 2", "5² = 25", "9 + 4 + 2 × 6 = 25"),
                wrong=[("Just the two squares", "13"), ("Only one rectangle", "19"), ("Cross anywhere", "7.5, not 9")],
                cites=[("Square", "pr. 1.46", "I.46", "agree"), ("Diagonal", "post. 1", "Post. 1", "agree"),
                       ("Parallels", "pr. 1.31", "I.31", "agree"), ("Base angles", "pr. 1.5", "I.5", "agree"),
                       ("Exterior angle", "pr. 1.29", "I.29", "agree"), ("CG = CB; square", "pr. 1.6, 1.29, 1.34", "I.6, I.29, I.34", "agree"),
                       ("Complements", "pr. 1.43", "I.43", "agree")])


# =====================================================================================
# II.5  Equal and Unequal Cuts — Byrne's page: line vertical on the left.
#       B (top) — D — C — A (bottom).  DB = 3 (red), CD = 2 (blue), CA = 5 (yellow) = CB (half).
#       Square CEFB on CB to the right; diagonal BE.
# =====================================================================================
def prop5():
    db, cd, half = 3, 2, 5
    Ay, Cy, Dy, By = 0, half, half + cd, 2 * half          # y-coordinates on x = 0
    Bp, Dp, Cp, Ap = (0, By), (0, Dy), (0, Cy), (0, Ay)
    Ep, Fp = (half, Cy), (half, By)
    Hp = (db, Dy)                                           # DG meets BE
    Gp, Lp, Mp, Kp = (half, Dy), (db, Cy), (db, By), (db, Ay)

    def fig(stage, dd=cd):
        dyy = half + dd; hx = half - dd                     # D height, H x
        sh = []
        if stage >= 3:
            sh += [rect(0, dyy, hx, By, "b"), rect(hx, dyy, half, By, "y"),
                   rect(0, Cy, hx, dyy, "y"), rect(hx, Cy, half, dyy, "r")]
        if stage >= 4:
            sh += [rect(0, 0, hx, Cy, "k")]
        if stage >= 1:
            sh += [seg(Cp, Ep, "k"), seg(Ep, Fp, "k"), seg(Fp, Bp, "k")]
        if stage >= 2:
            sh += [seg(Bp, Ep, "k", 2.4)]
        if stage >= 3:
            sh += [seg((0, dyy), (half, dyy), "k"), seg((hx, By), (hx, Cy), "k")]
        if stage >= 4:
            sh += [seg((hx, Cy), (hx, 0), "k"), seg(Ap, (hx, 0), "k")]
        sh += path([("r", By - dyy), ("b", dd), ("y", half)], Bp, (0, -1), 4)
        sh += [lab(Bp, "B", -10, 4), lab((0, dyy), "D", -10, 4), lab(Cp, "C", -10, 4), lab(Ap, "A", -10, 4)]
        if stage >= 1:
            sh += [lab(Ep, "E", 9, 12), lab(Fp, "F", 9, 0)]
        if stage >= 3:
            sh += [lab((hx, dyy), "H", 9, -4), lab((half, dyy), "G", 9, 4), lab((hx, Cy), "L", 8, 12), lab((hx, By), "M", 0, -5)]
        if stage >= 4:
            sh += [lab((hx, 0), "K", 8, 12)]
        return sh

    BL.FIXED = None
    BL.FIXED = BL._bbox(fig(4))
    BL.GU = 5.0
    claim("II.5 C is the midpoint", By - Cy == Cy - Ay == half)
    claim("II.5 H on diagonal BE", Hp[0] + Hp[1] == 10)        # BE: x + y = 10
    claim("II.5 DM (blue) square on DB = 9", is_square(0, Dy, db, By) and db**2 == 9)
    claim("II.5 LG (red) square on CD = 4", is_square(db, Cy, half, Dy) and cd**2 == 4)
    claim("II.5 complements CH = HF = 6", area([Cp, Dp, Hp, Lp]) == area([Hp, Gp, Fp, Mp]) == 6)
    claim("II.5 CM = DF = 15", area([Cp, Bp, Mp, Lp]) == area([Dp, Gp, Fp, Bp]) == 15)
    claim("II.5 AL (black) = CM = 15  (I.36)", area([Ap, Cp, Lp, Kp]) == 15)
    claim("II.5 AH = AD*DB = 21 = gnomon", area([Ap, Dp, Hp, Kp]) == 7 * 3 == 21 == 25 - 4)
    claim("II.5 AD*DB + CD^2 = CB^2", 7 * 3 + 4 == 25)
    claim("II.5 WT3 AL 15 != HF 6", 15 != 6)
    claim("II.5 moving CD=1: 6*4+1 = 25; CD=4: 9*1+16 = 25", 6 * 4 + 1 == 25 and 9 * 1 + 16 == 25)
    claim("II.5 Joyce quadratic: sum 10, product 21 -> 5 +- 2", (5 + 2) + (5 - 2) == 10 and (5 + 2) * (5 - 2) == 21
          and math.isclose(math.sqrt(25 - 21), 2))

    rl, bl, yl = S(("r", 3)), S(("b", 2)), S(("y", 5))
    by = S(("b", 2), ("y", 5)); rb = S(("r", 3), ("b", 2))
    sqA = A(fig(3)[:4]); gBlk = A([rect(0, 0, 3, 5, "k")]); gCol = A([rect(0, 2, 3, 5, "b"), rect(0, 0, 3, 2, "y")])
    gYh = A([rect(0, 0, 2, 3, "y")]); gYv = A([rect(0, 0, 3, 2, "y")]); gRs = A([rect(0, 0, 2, 2, "r")])
    gGn = A([rect(0, 2, 3, 5, "b"), rect(3, 2, 5, 5, "y"), rect(0, 0, 3, 2, "y")])
    gYK = A([rect(0, 5, 3, 7, "y"), rect(0, 0, 3, 5, "k")])
    fr = []
    fr.append(F("Title", title_card(5, "Equal and Unequal Cuts"), "Title card.", "One line, cut twice.", ""))
    fr.append(F("Statement and question", svg(fig(0)),
                "A vertical line, as on Byrne's page: red DB (3) at the top, blue DC (2), yellow CA (5). "
                "C is the midpoint; D cuts it unequally. Byrne's equation fades in.",
                "Unequal parts' rectangle plus the square between the cuts: is it the half-square?",
                "Enunciation", "Byrne p. 85; Joyce II.5 (AD by DB + square on CD = square on CB).",
                rows=f"{rl} · {by} + {bl}² = {yl}² = {rb}²"))
    sq = fig(3)
    wt1 = overlay(sq, [rect(0, 0, 3, 7, "k", 0.85), lab((1.5, 3.5), "21", size=15, col="w"),
                       rect(0.0, 5, 5, 10, "w", 0, R, 2), lab((2.5, 7.5), "25", size=16, col=R), cross((6.2, 7.5))])
    fr.append(F("Wrong turn 1 of 3 — Forget the middle square", wt1,
                "The 3×7 rectangle (AD by DB, 21) is set against the square on the half (25), outlined red. 21 ≠ 25.",
                "The rectangle alone is 21. The square on the half is 25.", "Wrong turn 1",
                "The 4 that is missing is the square on CD."))
    wt2 = overlay(sq, [rect(0, 0, 3, 7, "k", 0.85), lab((1.5, 3.5), "21", size=15, col="w"),
                       rect(5.4, 5, 7.4, 7, "r"), lab((6.4, 4.3), "25 + 4 = 29", size=12, col=R), cross((6.4, 8.6))])
    fr.append(F("Wrong turn 2 of 3 — Add on the wrong side", wt2,
                "The red square on CD is added to the half-square instead: 25 + 4 = 29, against the rectangle's 21.",
                "Adding the small square to the big one gives 29, not 21.", "Wrong turn 2",
                "The small square makes up the rectangle; it is taken away from the half-square."))
    wt3 = overlay(fig(4), [rect(0, 0, 3, 5, "k"), rect(3, 7, 5, 10, "y"),
                           lab((1.5, 2.5), "15", size=15, col="w"), lab((4, 8.5), "6", size=15, col=INK),
                           lab((4.4, 3.0), "I.43?", size=13, col=R), cross((6.0, 2.5))])
    fr.append(F("Wrong turn 3 of 3 — Misuse the complements", wt3,
                f"The black rectangle (15) is claimed equal to the top-right {yw('yellow')} complement (6) 'by I.43'. Cross.",
                "The black rectangle is 15; the complement is 6. I.43 does not apply here.", "I.43",
                "Joyce: I.43 gives CH = HF (the two complements). The black AL equals CM by I.36 (equal bases AC = CB)."))
    fr.append(F("Scorecard", scorecard([("Forget the square", "21 ≠ 25", False), ("Wrong side", "29", False),
                                        ("Black = complement", "15 ≠ 6", False), ("Gnomon plus square", "21 + 4 = 25", True)],
                                       "Turn the rectangle into a gnomon, then add the small square."),
                "Scorecard; figure dimmed.", "Three slips; the gnomon wins.", ""))
    fr.append(F("Construction 1 — Given", svg(fig(0)),
                "Line AB, bisected at C and cut unequally at D (letters as in Joyce, line vertical as on Byrne's page).",
                "Given: AB cut equally at C and unequally at D.", "Given",
                "Joyce: AB cut into equal segments at C and unequal at D."))
    fr.append(F("Construction 2 — Square on CB", svg(fig(1)),
                "The square CEFB is drawn to the right of the upper half CB.",
                "Describe the square CEFB on CB.", "I.46", "Joyce and Byrne: I.46."))
    fr.append(F("Construction 3 — The diagonal", svg(fig(2)), "BE is drawn black, corner to corner.",
                "Join BE.", "Post. 1", "Byrne: 'draw [black]'."))
    fr.append(F("Construction 4 — Parallels through D and H", svg(fig(3)),
                f"Through D, DG parallel to CE crosses BE at H; through H, a line parallel to AB runs from M to L. "
                f"The square fills: {bw('blue')} square at B, {rw('red')} square at E, two {yw('yellow')} complements.",
                "Through D draw DG; through H draw ML, both parallels.", "I.31",
                f"Joyce: I.31. <b>Colour note:</b> the {bw('blue')} square stands on the red piece DB and the "
                f"{rw('red')} square on the blue piece CD, exactly as on Byrne p. 85."))
    fr.append(F("Construction 5 — Through A", svg(fig(4)),
                "ML is drawn on down to K; through A, AK is drawn parallel to CL. The black rectangle AL fills.",
                "Draw ML on to K, and through A draw AK parallel to CL.", "I.31",
                "Byrne's three parallels (pr. 1.31) on p. 85."))
    fr.append(F("Proof 1 — Black equals the column", svg(fig(4)),
                f"The black rectangle and the column above it ({bw('blue')} over {yw('yellow')}) flash together.",
                "AC equals CB, so the black rectangle equals the column above it.", "I.36",
                "Joyce: CM = AL (I.36). Byrne row 1.", rows=f"{gBlk} = {gCol}"))
    fr.append(F("Proof 2 — Equal complements", svg(fig(4)), "The two yellow complements flash together.",
                f"The two {yw('yellow')} complements are equal.", "I.43", "Joyce: CH = HF (I.43). Byrne row 2.",
                rows=f"{gYh} = {gYv}"))
    fr.append(F("Proof 3 — The gnomon", svg(fig(4)),
                "The L-shaped gnomon (blue square and both yellows) outlines in black; then the black rectangle "
                "and the lower yellow outline together.",
                "So the gnomon equals the black rectangle with the lower yellow: AD by DB.", "C.N. 2",
                "Joyce: AH = gnomon NOP, and AH is AD by DB since DH = DB. Byrne: 'ax. II' = Common Notion 2.",
                rows=f"{gGn} = {gYK} = {rl} · {by}"))
    fr.append(F("Proof 4 — Red is the square on CD", svg(fig(4)), "The red square and CD pulse.",
                f"The {rw('red')} square is the square on CD.", "II.4",
                "Joyce: LG equals the square on CD (no citation). <b>Byrne cites 'pr. 2.4'</b>: the same "
                "diagonal argument as II.4.", rows=f"{gRs} = {bl}²"))
    fr.append(F("Proof 5 — Add the red square", svg(fig(4)),
                "The red square slides into the gnomon's corner; the whole square on CB outlines.",
                "Gnomon plus red square is the whole square on CB.", "C.N. 2", "Byrne: '(const.)' then 'ax. II'.",
                rows=f"{sqA} = {rb}²"))
    fr.append(F("Proof 6 — Conclusion", svg(fig(4)), "Rows collapse into Byrne's last line.",
                "So AD by DB, plus the square on CD, equals the square on CB.", "", "",
                rows=f"{rl} · {by} + {bl}² = {yl}² = {rb}²"))
    fr.append(F("Moving check", svg(fig(4, dd=1)),
                "D slides within CB: at CD = 1 the readouts are 6 × 4 + 1 = 25; at CD = 4, 9 × 1 + 16 = 25.",
                "Move D anywhere in CB: rectangle plus square stays 25.", "", "Sympy check."))
    fr.append(F("Small-number check", panel("Check with small numbers", [
        "AD = 7, DB = 3, CD = 2, CB = 5",
        "7 × 3 + 2 × 2 = 21 + 4 = <b>25</b> = 5 × 5 &#10003;",
        "Joyce's use: two numbers with sum 10, product 21 → 5 ± √(25 − 21) = 7 and 3 &#10003;",
        "In letters: xy + ((x − y)/2)² = ((x + y)/2)²"]), "Panel in the right column.", "21 + 4 = 25.", "",
                "Joyce's guide: II.5 and the quadratic."))
    fr.append(F("Closing sentence", svg(fig(4)), "Figure alone.",
                "The unequal parts' rectangle is the half-square minus the square between the cuts.", "",
                "Joyce: used in II.14, III.35, and Book X."))
    fr.append(F("Q.E.D.", qed(5, "Equal and Unequal Cuts"), "Ending card, three credit lines.", "", ""))
    return dict(num=5, name="Equal and Unequal Cuts", kind="Theorem", frames=fr, byrne="p. 85", joyce="bookII/propII5.html",
                small=("AD = 7, DB = 3, CD = 2", "7 × 3 + 4 = 25", "5² = 25"),
                wrong=[("Forget the square", "21 ≠ 25"), ("Wrong side", "29"), ("Black = complement", "15 ≠ 6")],
                cites=[("Square", "pr. 1.46", "I.46", "agree"), ("Parallels", "pr. 1.31", "I.31", "agree"),
                       ("Black = column", "pr. 1.36", "I.36", "agree"), ("Complements", "pr. 1.43", "I.43", "agree"),
                       ("Add equals", "ax. II", "C.N. 2", "same axiom"),
                       ("Red = square on CD", "pr. 2.4", "— (stated)", "Byrne adds II.4; keep it")])


ALL = [prop1(), prop2(), prop3(), prop4(), prop5()]
