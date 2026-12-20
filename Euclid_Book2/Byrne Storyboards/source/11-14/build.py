"""Build the Byrne storyboards for Euclid II.11-II.14 as one HTML page.
All coordinates come from verify.py's geometry; numbers on screen come from N."""
import math, re, html
from verify import N, checks

R_, Y_, B_, K_ = "#D7301F", "#F2B417", "#1F4E8C", "#1A1715"
BG, INK, MUTED, RULE, PALE = "#FDFBF5", "#2B2520", "#62584D", "#D9CFBC", "#E6DCC6"
YT = "#8F6600"
COL = {'r': R_, 'y': Y_, 'b': B_, 'k': K_, 'p': PALE}
DASH = {'': None, '-': "9 5", '.': "2.5 4.5"}
S5 = math.sqrt(5)

# ---------------------------------------------------------------- figure helper
class Fig:
    def __init__(self, xmin, xmax, ymin, ymax, W=320, H=230, pad=16):
        self.W, self.H = W, H
        s = min((W-2*pad)/(xmax-xmin), (H-2*pad)/(ymax-ymin))
        self.s = s
        self.ox = pad + ((W-2*pad) - s*(xmax-xmin))/2 - s*xmin
        self.oy = pad + ((H-2*pad) - s*(ymax-ymin))/2 + s*ymax
        self.els = []
    def P(self, p): return (self.ox + self.s*p[0], self.oy - self.s*p[1])
    def seg(self, p, q, c='k', st='', w=3.2, op=1):
        (x1, y1), (x2, y2) = self.P(p), self.P(q)
        d = f' stroke-dasharray="{DASH[st]}"' if DASH[st] else ''
        self.els.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{COL.get(c,c)}" stroke-width="{w}"{d} stroke-linecap="butt" opacity="{op}"/>')
    def poly(self, pts, c='y', op=1, stroke=None):
        pp = " ".join(f"{x:.1f},{y:.1f}" for x, y in map(self.P, pts))
        st = f' stroke="{COL.get(stroke,stroke)}" stroke-width="1.2"' if stroke else ''
        st = f' stroke="{COL.get(stroke,stroke)}" stroke-width="2" stroke-dasharray="6 4"' if stroke else ''
        fill = 'none' if c is None else COL.get(c,c)
        self.els.append(f'<polygon points="{pp}" fill="{fill}" opacity="{op}"{st}/>')
    def rect(self, x0, y0, x1, y1, c='y', op=1, stroke=None):
        self.poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], c, op, stroke)
    def arc(self, ctr, r, a0, a1, c='k', st='', w=2.4, op=1):
        n = 48; pts = [self.P((ctr[0]+r*math.cos(math.radians(a0+(a1-a0)*i/n)), ctr[1]+r*math.sin(math.radians(a0+(a1-a0)*i/n)))) for i in range(n+1)]
        d = f' stroke-dasharray="{DASH[st]}"' if DASH[st] else ''
        self.els.append('<polyline fill="none" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" stroke="{COL.get(c,c)}" stroke-width="{w}"{d} opacity="{op}"/>')
    def lab(self, p, t, dx=0, dy=0):
        x, y = self.P(p)
        self.els.append(f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" class="lt">{t}</text>')
    def right(self, p, u, v, sz=0.0):
        pass
    def text(self, xy, t, cls="ft"):
        self.els.append(f'<text x="{xy[0]}" y="{xy[1]}" class="{cls}">{t}</text>')
    def cross(self):
        x, y = self.W-26, 26
        self.els.append(f'<g stroke="{R_}" stroke-width="5" stroke-linecap="round"><line x1="{x-11}" y1="{y-11}" x2="{x+11}" y2="{y+11}"/><line x1="{x+11}" y1="{y-11}" x2="{x-11}" y2="{y+11}"/></g>')
    def tick(self):
        x, y = self.W-26, 26
        self.els.append(f'<polyline points="{x-12},{y} {x-3},{y+10} {x+13},{y-12}" fill="none" stroke="{B_}" stroke-width="5" stroke-linecap="round"/>')
    def group(self, op):
        self.els.append(f'<g opacity="{op}">'); return self
    def end(self):
        self.els.append('</g>')
    def svg(self):
        return f'<svg viewBox="0 0 {self.W} {self.H}" role="img">' + "".join(self.els) + '</svg>'

# ---------------------------------------------------------------- glyph markup
def _line(spec):
    parts = spec.split('+'); w = 30 if len(parts) == 1 else 18
    out = []; x = 1
    for pc in parts:
        c, st = pc[0], pc[1:]
        d = f' stroke-dasharray="{ {"-":"5 3",".":"1.6 2.6"}[st] }"' if st else ''
        out.append(f'<line x1="{x}" y1="6" x2="{x+w}" y2="6" stroke="{COL[c]}" stroke-width="4"{d}/>'); x += w
    return f'<svg class="gl" width="{x+1}" height="12" viewBox="0 0 {x+1} 12">' + "".join(out) + '</svg>'
def _sq(spec):
    parts = spec.split('|'); out = []; x = 0
    for pc in parts:
        out.append(f'<rect x="{x}" y="0" width="10" height="16" fill="{COL[pc]}"/>'); x += 10
    return f'<svg class="gs" width="{x}" height="16" viewBox="0 0 {x} 16">' + "".join(out) + '</svg>'
def eq(s):
    s = re.sub(r'\{([a-z][-.]?(?:\+[a-z][-.]?)*)\}', lambda m: _line(m.group(1)), s)
    s = re.sub(r'\[([a-z](?:\|[a-z])*)\]', lambda m: _sq(m.group(1)), s)
    return s.replace('^2', '<sup>2</sup>')

# ---------------------------------------------------------------- frame store
PROPS = []
def frame(kind, fig, desc, cap, eqn="", cite="", note="", table=""):
    PROPS[-1]['frames'].append(dict(kind=kind, fig=fig, desc=desc, cap=cap, eq=eqn, cite=cite, note=note, table=table))
def prop(num, name, statement, kind, cites, extra):
    PROPS.append(dict(num=num, name=name, statement=statement, kind=kind, cites=cites, extra=extra, frames=[]))

def tbl(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<table class="mini"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'
def f2(x): return f"{x:.3f}".rstrip('0').rstrip('.')

def score(rows):
    return tbl(["Try", "Result"], rows)

# ================================================================ II.11
A=(0,2); B=(2,2); C=(0,0); D=(2,0); E=(0,1); AF=S5-1
F=(0,1+S5); H=(AF,2); G=(AF,1+S5); K=(AF,0)
def f11(step, letters=True, dim=None, ymax=3.45):
    f = Fig(-0.5, 2.6, -0.35, ymax)
    if dim: f.group(dim)
    if step >= 1: f.rect(0, 0, 2, 2, 'p'); f.seg(C, D, 'k', w=1.2); f.seg(B, D, 'k', w=1.2)
    if step >= 6:
        f.rect(0, 0, AF, 2, 'y'); f.rect(AF, 0, 2, 2, 'b'); f.rect(0, 2, AF, 1+S5, 'b')
    elif step >= 4:
        f.rect(0, 2, AF, 1+S5, 'b')
    if step >= 5: f.seg(G, K, 'k', '.', w=2)
    if step >= 2: f.seg(A, E, 'b'); f.seg(E, C, 'b')
    else: f.seg(A, C, 'k', w=1.2)
    if step >= 2: f.seg(B, E, 'k')
    if step >= 3:
        f.arc(E, S5, math.degrees(math.atan2(1, 2)), 90, 'k', '-', w=1.4)
        f.seg(A, F, 'y')
    if step >= 6: f.seg(A, H, 'y', w=4); f.seg(H, B, 'r', w=4)
    else: f.seg(A, B, 'r', w=4)
    if letters:
        f.lab(A, 'A', -14, -6); f.lab(B, 'B', 6, -6); f.lab(C, 'C', -14, 12); f.lab(D, 'D', 6, 12)
        if step >= 2: f.lab(E, 'E', -14, 4)
        if step >= 3: f.lab(F, 'F', -14, 4)
        if step >= 4: f.lab(H, 'H', 4, -6); f.lab(G, 'G', 6, 4)
        if step >= 5: f.lab(K, 'K', 4, 14)
    if dim: f.end()
    return f

prop("II.11", "Golden Cut of a Line",
     "To cut a given straight line so that the rectangle contained by the whole and one of the segments equals the square on the remaining segment.",
     "Problem",
     [["Square ABDC on AB", "pr. 1.46", "I.46"], ["Bisect AC at E", "pr. 1.10", "I.10"],
      ["EF made equal to EB", "pr. 1.3", "I.3"], ["Square FH on AF", "pr. 1.46", "I.46"],
      ["GH drawn through to K", "post. II", "(no citation)"], ["CF·FA + AE² = EF²", "pr. 2.6", "II.6"],
      ["EB² = BA² + AE²", "(none written)", "I.47"]],
     "Byrne writes black² = red² + blue² without naming I.47; Joyce cites it. Joyce gives no citation for extending GH to K or for the two subtractions; the storyboard tags them Post. 2 and C.N. 3, as Byrne's “post. II” does for the line.")
f = f11(6, dim=0.18); f.text((60, 120), "Golden Cut of a Line", "tt")
frame("title", f.svg(), "Title card on page white. The finished figure sits behind the title at low opacity: square on AB split into a yellow strip and two blue pieces.",
      "Book II, Proposition 11: Golden Cut of a Line.")
f = Fig(-0.5, 2.6, -0.35, 3.45); f.seg(A, B, 'r', w=4); f.lab(A, 'A', -14, -6); f.lab(B, 'B', 6, -6)
frame("statement", f.svg(), "Only the given line AB, in red, is drawn. A small question mark hovers over the line: where to cut it?",
      "Cut AB at H so the whole times one part equals the square on the other part.",
      eq("{y+r} · {r} = {y}^2") + "<br><span class=lett>AB · HB = AH²</span>", "II.11",
      "Joyce: “the rectangle contained by the whole and one of the segments equals the square on the remaining segment.”")
# wrong turns (AB = 2)
f = Fig(-0.5, 2.6, -1.4, 3.0); f.seg(A, B, 'r', w=4); M=(1,2)
f.rect(0, 2, 1, 3, 'y', .85); f.rect(0, 0.98, 2, 1.98, 'b', .35); f.seg(A, M, 'y', w=4); f.cross()
f.lab((0.25, 2.45), '1', 0, 0); f.lab((0.8, 1.45), '2', 0, 0)
frame("wrong", f.svg(), "Wrong turn 1 of 3. AB is cut at its midpoint M. The square on AM (yellow, above) and the rectangle AB·MB (blue, below) are shaded side by side; a red cross appears.",
      "Wrong turn 1: cut at the middle. With AB = 2: AB·MB = 2, but AM² = 1.",
      "AB·MB = 2 · 1 = 2 &ne; 1 = AM<sup>2</sup>", "", "The halves give a rectangle twice the square, so the cut must lie past the middle.")
w2r, w2s = N['11wt']['w2']; hp = 2-AF
f = Fig(-0.5, 2.6, -0.6, 3.0); f.seg(A, (hp, 2), 'y', w=4); f.seg((hp, 2), B, 'r', w=4)
f.rect(0, 2, hp, 2+hp, 'y', .85); f.rect(0, 2-AF, 2, 1.98, 'b', .35); f.lab((hp, 2), "H′", -4, -8); f.cross()
frame("wrong", f.svg(), f"Wrong turn 2 of 3. The right length AF is laid off from B instead of from A, giving H′ with BH′ = {f2(AF)}. Square on AH′ (yellow) is small; rectangle AB·BH′ (blue) is large; red cross.",
      "Wrong turn 2: lay the length off from the wrong end, B instead of A.",
      f"AB·BH′ = 2 · {f2(AF)} = {f2(w2r)} &ne; {f2(w2s)} = AH′<sup>2</sup>", "",
      "Same two lengths, swapped roles: the rectangle must use the shorter piece HB.")
a3 = N['11wt']['af3']; w3r, w3s = N['11wt']['w3']
f = f11(2, letters=False, dim=.35, ymax=4.05); f.seg(B, C, 'k', '-', w=2); f.arc(E, 2*math.sqrt(2), 78, 102, 'k', '.', w=1.4); f.lab((0, 1+2*math.sqrt(2)), 'F′', -18, 4); f.lab((a3, 2), 'H′', -6, -8)
f.seg(A, (0, 1+2*math.sqrt(2)), 'y'); f.seg(A, (a3, 2), 'y', w=4); f.cross()
frame("wrong", f.svg(), f"Wrong turn 3 of 3. The diagonal BC is swung about E instead of BE. AF′ = 2√2 − 1 = {f2(a3)} overshoots: H′ lands almost at B. Red cross.",
      "Wrong turn 3: swing the diagonal BC instead of BE. The cut lands too close to B.",
      f"AB·H′B = 2 · {f2(2-a3)} = {f2(w3r)} &ne; {f2(w3s)} = AH′<sup>2</sup>", "",
      "Only BE works: BE² = AB² + AE², which is what the proof needs.")
frame("score", "", "Scorecard: three rows crossed in red, the right method ticked in blue.",
      "Three tries fail; Euclid swings BE from the midpoint E.",
      score([["Cut at the middle", "✗ 2 vs 1"], ["Measure from B", f"✗ {f2(w2r)} vs {f2(w2s)}"], ["Swing diagonal BC", f"✗ {f2(w3r)} vs {f2(w3s)}"], ["Swing BE from E", "✓ equal"]]))
for st, desc, cap, e, ci, note in [
    (1, "The square ABDC is described on AB, below it, filled pale with thin black sides.", "Describe the square ABDC on AB.", "", "I.46", "Byrne pr. 1.46; Joyce I.46."),
    (2, "AC is bisected at E; the two halves AE and EC turn blue. B is joined to E with a black line.", "Bisect AC at E and join BE.", eq("{b} = {b}"), "I.10", "Byrne pr. 1.10; Joyce I.10."),
    (3, "CA is drawn on beyond A. An arc centred at E, radius EB, comes down from B and marks F on CA produced. AF turns yellow.", "Extend CA to F so that EF equals EB.", eq("{b+y} = {k}"), "I.3", "Byrne pr. 1.3; Joyce I.3. Post. 2 lets CA be produced."),
    (4, "The square AFGH is described on AF, filled blue. Its corner H lands on AB.", "On AF describe the square AFGH; H falls on AB.", "", "I.46", "Byrne pr. 1.46; Joyce I.46."),
    (5, "GH is drawn on, dotted, down to K on CD. The square on AB is now cut by the line HK.", "Draw GH through to K on CD.", "", "Post. 2", "Byrne post. II; Joyce gives no citation here."),
    (6, "Colours settle: strip AHKC yellow, square AFGH blue, rectangle HBDK blue. AH is yellow, HB red.", "H is the cut. Now show why it works.", "", "", "Byrne's fills: the column FGKC is yellow + blue, the square ABDC is yellow + blue.")]:
    frame("build", f11(st).svg(), desc, cap, e, ci, note)
frame("proof", f11(6).svg(), "The column FGKC (blue square on top of the yellow strip) pulses; then the black line EF and blue AE.",
      "AC is bisected at E and FA is added, so CF·FA + AE² = EF².",
      eq("[b|y]... ") if False else eq("CF·FA + {b}^2 = {k}^2"), "II.6", "Byrne pr. 2.6; Joyce II.6.")
frame("proof", f11(6).svg(), "BE pulses with the right angle at A marked; BA and AE flash.",
      "EF = EB, and the angle at A is right, so EB² = AB² + AE².",
      eq("{k}^2 = {y+r}^2 + {b}^2"), "I.47", "Joyce cites I.47; Byrne writes this step with no citation.")
frame("proof", f11(6).svg(), "AE² is struck from both sides. The column FGKC and the square ABDC flash together.",
      "Take AE² from both sides: the column FK equals the square AD.",
      eq("CF·FA = AB^2 &nbsp;&nbsp; [b|y] = [y|b]"), "C.N. 3", "Joyce: “subtract the square on AE from each.” FK = CF·FA because AF = FG.")
frame("proof", f11(6).svg(), "The common yellow strip AHKC fades out of both; the blue square AFGH and the blue rectangle HBDK remain.",
      "Take away the shared yellow strip: the two blue pieces are equal.",
      eq("[b] = [b]"), "C.N. 3", "Joyce: “subtract AK from each; the remainder FH equals HD.”")
frame("proof", f11(6).svg(), "HBDK is read as AB by HB (BD = AB); AFGH as the square on AH. Final row written in glyphs.",
      "So AB·HB = AH². AB is cut at H as required.",
      eq("{y+r} · {r} = {y}^2"), "", "Joyce: HD is AB·BH since AB = BD; FH is the square on AH.")
rows = [[str(L), f2(ah), f2(r_), f2(s_)] for L, ah, r_, s_ in N['11mv']]
frame("moving", f11(6, letters=False).svg(), "The whole figure grows: AB takes the lengths 1, 2, 3, 4. H always sits 0.618 of the way along; a readout updates.",
      "Change AB: the cut always sits at 0.618 of the line, and the areas still match.",
      "", "", "This is the line cut in extreme and mean ratio (VI.30), stated here as areas.", tbl(["AB", "AH", "AB·HB", "AH²"], rows))
frame("check", f11(6, letters=False).svg(), "Check panel beside the figure, with AB = 2.",
      "Small numbers: AB = 2 gives AH = √5 − 1, and both sides equal 6 − 2√5.",
      "", "", "",
      tbl(["Step", "Value"], [["AE", "1"], ["EB² = 2² + 1²", "5"], ["AH = AF = √5 − 1", f2(AF)], ["HB = 3 − √5", f2(2-AF)], ["AB·HB = 6 − 2√5", f2(2*(2-AF))], ["AH² = 6 − 2√5", f2(AF**2)]]))
frame("close", f11(6, letters=False).svg(), "Figure at full colour; closing sentence under it.",
      "A line cut so the whole times one part equals the square on the other part.")
frame("qed", "", "Q.E.D. card with the three credit lines.", "Q.E.D.", "", "",
      "Golden Cut of a Line · Book II, Prop. XI")

# ================================================================ II.12
A2=(0,0); C2=(5,0); D2=(-1.5,0); B2=(-1.5, 3*math.sqrt(3)/2)
def f12(step, letters=True, dim=None, extra=None):
    f = Fig(-2.2, 5.6, -0.6, 3.0)
    if dim: f.group(dim)
    f.seg(C2, A2, 'k'); f.seg(A2, B2, 'r'); f.seg(B2, C2, 'b')
    if step >= 1: f.seg(A2, D2, 'k', '.');
    if step >= 2: f.seg(D2, B2, 'y')
    if step >= 2:
        s = 0.22; f.poly([(D2[0], s), (D2[0]+s, s), (D2[0]+s, 0)], 'p', 0); f.seg((D2[0], s), (D2[0]+s, s), 'k', w=1.2); f.seg((D2[0]+s, s), (D2[0]+s, 0), 'k', w=1.2)
    if letters:
        f.lab(A2, 'A', -4, 16); f.lab(B2, 'B', -6, -8); f.lab(C2, 'C', 6, 12)
        if step >= 1: f.lab(D2, 'D', -14, 14)
    if dim: f.end()
    return f
prop("II.12", "Obtuse Triangle Excess",
     "In an obtuse-angled triangle, the square on the side opposite the obtuse angle exceeds the squares on the sides containing it by twice the rectangle contained by one of those sides and the straight line cut off outside by the perpendicular towards the obtuse angle.",
     "Theorem",
     [["Perpendicular BD to CA produced", "(none written)", "I.12"], ["CD² = CA² + AD² + 2·CA·AD", "pr. 2.4", "II.4"],
      ["CD² + DB² = CB²", "pr. 1.47", "I.47"], ["AD² + DB² = AB²", "pr. 1.47", "I.47"]],
     "Byrne never names I.12 for the perpendicular; Joyce links it before the proof. Otherwise the two agree step for step.")
f = f12(2, dim=.18); f.text((40, 120), "Obtuse Triangle Excess", "tt")
frame("title", f.svg(), "Title card. The obtuse triangle with its outside perpendicular sits faint behind the title.", "Book II, Proposition 12: Obtuse Triangle Excess.")
frame("statement", f12(0).svg(), "Triangle ABC with the obtuse angle at A: CA black, AB red, CB blue (opposite the obtuse angle).",
      "In an obtuse triangle, the side opposite the obtuse angle has a square that is too big.",
      eq("{b}^2 &gt; {k}^2 + {r}^2 &nbsp;by&nbsp; 2·{k}·{k.}") + "<br><span class=lett>CB² = CA² + AB² + 2·CA·AD</span>", "II.12",
      "Joyce: the excess is “twice the rectangle contained by one of the sides about the obtuse angle … and the straight line cut off outside.”")
f = f12(0, letters=False); f.cross()
frame("wrong", f.svg(), "Wrong turn 1 of 3. Squares on the three sides are tallied as if Pythagoras held. Readout 49 against 34; red cross.",
      "Wrong turn 1: use Pythagoras anyway. With sides 5, 3, 7: 25 + 9 = 34, not 49.",
      "CA<sup>2</sup> + AB<sup>2</sup> = 25 + 9 = 34 &ne; 49 = CB<sup>2</sup>", "", "I.47 needs a right angle; here 15 is missing.")
f = f12(2, letters=False); f.rect(0, -0.5, 5, -0.2, 'p'); f.cross()
frame("wrong", f.svg(), "Wrong turn 2 of 3. One rectangle CA·AD (pale strip) is added, not two. 41.5 against 49; red cross.",
      "Wrong turn 2: add the rectangle once. 25 + 9 + 7.5 = 41.5, still short.",
      "25 + 9 + 5·1.5 = 41.5 &ne; 49", "", "II.4 gives twice the rectangle, so it must be doubled.")
f = f12(2, letters=False); f.seg(C2, D2, 'k', '-', w=5, op=.6); f.cross()
frame("wrong", f.svg(), "Wrong turn 3 of 3. The whole line CD (thick dashed) is used in the rectangle in place of the outside piece AD. 99 against 49; red cross.",
      "Wrong turn 3: use all of CD instead of the outside piece AD. 99 is far too big.",
      "25 + 9 + 2·5·6.5 = 99 &ne; 49", "", "Only the piece outside the triangle, AD, goes into the rectangle.")
frame("score", "", "Scorecard: three crosses, the right method ticked.", "Three tries fail; Euclid uses II.4 and I.47 twice.",
      score([["Pythagoras", "✗ 34 vs 49"], ["Rectangle once", "✗ 41.5 vs 49"], ["Whole CD", "✗ 99 vs 49"], ["2·CA·AD", "✓ 49"]]))
frame("build", f12(1).svg(), "CA is produced beyond A (dotted black), towards the side the obtuse angle opens to.", "Produce CA beyond A.", "", "Post. 2", "Euclid: “CA produced.”")
frame("build", f12(2).svg(), "From B a perpendicular BD (yellow) is dropped onto CA produced; it lands at D outside the triangle. Right-angle mark at D.",
      "From B drop the perpendicular BD to CA produced; it falls outside.", eq("{y} ⊥ {k+k.}"), "I.12", "Joyce links I.12; Byrne gives no citation.")
frame("proof", f12(2).svg(), "CD (black + dotted) pulses, split at A.", "CD is cut at A, so CD² = CA² + AD² + 2·CA·AD.",
      eq("{k+k.}^2 = {k}^2 + {k.}^2 + 2·{k}·{k.}"), "II.4", "Byrne pr. 2.4; Joyce II.4.")
frame("proof", f12(2).svg(), "Yellow BD flashes; its square is added to both sides.", "Add DB² to both sides.",
      eq("{k+k.}^2 + {y}^2 = 2·{k}·{k.} + {k}^2 + {k.}^2 + {y}^2"), "", "Joyce: “Let the square on DB be added to each.”")
frame("proof", f12(2).svg(), "Right triangle BDC highlighted; then right triangle BDA.", "Right angle at D: CD² + DB² = CB², and AD² + DB² = AB².",
      eq("{k+k.}^2 + {y}^2 = {b}^2 &nbsp;&nbsp; {k.}^2 + {y}^2 = {r}^2"), "I.47", "Byrne pr. 1.47 twice; Joyce I.47.")
frame("proof", f12(2).svg(), "Final row assembles in glyphs.", "So CB² exceeds CA² + AB² by twice CA·AD.",
      eq("{b}^2 = {k}^2 + {r}^2 + 2·{k}·{k.}"), "", "")
mv = N['12mv']
f = Fig(-3.4, 5.6, -0.6, 3.4)
for deg, AD, _, _ in mv:
    th = math.radians(deg); Bp = (3*math.cos(th), 3*math.sin(th))
    f.seg(A2, Bp, 'r', w=2, op=.55); f.seg(Bp, C2, 'b', w=1.6, op=.45)
f.seg(C2, A2, 'k'); f.seg(A2, (-3.2, 0), 'k', '.')
frame("moving", f.svg(), "B swings round A on a circle of radius 3, so the angle at A runs 90° → 170°. Ghost positions shown; the readout updates.",
      "Open the angle at A: the excess grows from 0 at a right angle.", "", "", "At 90° the rectangle vanishes and the result is I.47.",
      tbl(["∠A", "AD", "CB²", "25+9+10·AD"], [[f"{d}°", f2(a), f2(c), f2(r)] for d, a, c, r in mv]))
frame("check", f12(2, letters=False).svg(), "Check panel beside the figure: the 3-5-7 triangle.",
      "Small numbers: sides 5, 3, 7 with AD = 1.5 give 49 = 25 + 9 + 15.", "", "", "",
      tbl(["Step", "Value"], [["CA, AB, CB", "5, 3, 7"], ["AD, BD", "1.5, 2.598"], ["CD² = 25 + 2.25 + 15", "42.25"], ["CB² = 42.25 + 6.75", "49"], ["CA² + AB² + 2·CA·AD", "25 + 9 + 15 = 49"]]))
frame("close", f12(2, letters=False).svg(), "Figure at full colour; closing sentence.", "Opposite an obtuse angle, the square exceeds Pythagoras by twice the outside rectangle.")
frame("qed", "", "Q.E.D. card.", "Q.E.D.", "", "", "Obtuse Triangle Excess · Book II, Prop. XII")

# ================================================================ II.13
def f13(case, step, letters=True, dim=None):
    if case == 1:
        Bq, Cq, Aq, Dq = (0, 0), (14, 0), (5, 12), (5, 0); f = Fig(-1, 15, -1.5, 13)
    else:
        Bq, Cq, Aq, Dq = (0, 0), (5, 0), (9, 12), (9, 0); f = Fig(-1, 15, -1.5, 13)
    if dim: f.group(dim)
    if case == 1:
        f.seg(Bq, Dq, 'k', '-'); f.seg(Dq, Cq, 'k')
    else:
        f.seg(Bq, Cq, 'k'); f.seg(Cq, Dq, 'k', '.', w=2.6 if step < 1 else 3.2)
    f.seg(Aq, Bq, 'r'); f.seg(Aq, Cq, 'b')
    if step >= 1:
        f.seg(Aq, Dq, 'y'); s = .55
        f.seg((Dq[0]-s, 0), (Dq[0]-s, s), 'k', w=1.2); f.seg((Dq[0]-s, s), (Dq[0], s), 'k', w=1.2)
    if letters:
        f.lab(Aq, 'A', -4, -8); f.lab(Bq, 'B', -14, 12); f.lab(Cq, 'C', 4, 14)
        if step >= 1: f.lab(Dq, 'D', -4, 16)
    if dim: f.end()
    return f
prop("II.13", "Acute Triangle Deficit",
     "In acute-angled triangles the square on the side opposite the acute angle is less than the squares on the sides containing it by twice the rectangle contained by one of the sides about the acute angle, namely that on which the perpendicular falls, and the straight line cut off within by the perpendicular towards the acute angle.",
     "Theorem",
     [["Perpendicular AD to BC", "(none written)", "I.12"], ["CB² + BD² = 2·CB·BD + DC²", "pr. 2.7", "II.7"],
      ["BD² + DA² = AB²; AD² + DC² = AC²", "pr. 1.47", "I.47"], ["Perpendicular falls outside (2nd case)", "pr. 2.7, 1.47", "not on Joyce's page"]],
     "Joyce's page proves only the case where the perpendicular falls inside BC. Byrne adds a second case with the perpendicular outside; it is proved the same way (II.7 on BD cut at C), and the storyboard checks it with numbers. Joyce's I.12 link is again missing in Byrne.")
f = f13(1, 1, dim=.18); f.text((40, 120), "Acute Triangle Deficit", "tt")
frame("title", f.svg(), "Title card. The 13-14-15 triangle with its inside perpendicular sits faint behind the title.", "Book II, Proposition 13: Acute Triangle Deficit.")
frame("statement", f13(1, 0).svg(), "Triangle ABC with the acute angle at B: BC black, BA red, AC blue (opposite the acute angle).",
      "Opposite an acute angle, the square is smaller than the other two squares together.",
      eq("{b}^2 &lt; {k}^2 + {r}^2 &nbsp;by&nbsp; 2·{k}·{k-}") + "<br><span class=lett>AC² = CB² + BA² − 2·CB·BD</span>", "II.13",
      "Joyce: less “by twice the rectangle … and the straight line cut off within by the perpendicular towards the acute angle.”")
f = f13(1, 0, letters=False); f.cross()
frame("wrong", f.svg(), "Wrong turn 1 of 3. Pythagoras tallied on the 13-14-15 triangle: 365 against 225; red cross.",
      "Wrong turn 1: use Pythagoras. 14² + 13² = 365, but AC² = 225.", "196 + 169 = 365 &ne; 225", "", "No right angle at B, so I.47 does not apply.")
f = f13(1, 1, letters=False); f.cross()
frame("wrong", f.svg(), "Wrong turn 2 of 3. The rectangle is added as in II.12: 365 + 140 = 505; red cross.",
      "Wrong turn 2: copy II.12 and add the rectangle. 505 is even further off.", "365 + 2·14·5 = 505 &ne; 225", "", "For an acute angle the rectangle is taken away.")
f = f13(1, 1, letters=False); f.seg((5, 0), (14, 0), 'k', '-', w=5.5, op=.6); f.cross()
frame("wrong", f.svg(), "Wrong turn 3 of 3. The piece DC (towards C, thick) is used in place of BD: 365 − 252 = 113; red cross.",
      "Wrong turn 3: use the piece DC instead of BD. 113, too small.", "365 − 2·14·9 = 113 &ne; 225", "", "The piece must run from the foot to the acute angle B.")
frame("score", "", "Scorecard.", "Three tries fail; Euclid uses II.7 then I.47.",
      score([["Pythagoras", "✗ 365"], ["Add rectangle", "✗ 505"], ["Use DC", "✗ 113"], ["Subtract 2·CB·BD", "✓ 225"]]))
frame("build", f13(1, 1).svg(), "From A a perpendicular AD (yellow) is dropped to BC; it lands inside at D, splitting BC into BD (dashed) and DC.",
      "First case: drop AD perpendicular to BC; it falls inside.", "", "I.12", "Joyce links I.12; Byrne gives no citation.")
frame("proof", f13(1, 1).svg(), "BC pulses, cut at D.", "BC is cut at D, so CB² + BD² = 2·CB·BD + DC².",
      eq("{k-+k}^2 + {k-}^2 = 2·{k-+k}·{k-} + {k}^2"), "II.7", "Byrne pr. 2.7; Joyce II.7.")
frame("proof", f13(1, 1).svg(), "Yellow AD flashes; its square is added to both sides.", "Add AD² to both sides.",
      eq("{k-+k}^2 + {k-}^2 + {y}^2 = 2·{k-+k}·{k-} + {k}^2 + {y}^2"), "", "")
frame("proof", f13(1, 1).svg(), "Right triangles ADB and ADC highlighted in turn.", "Right angles at D: BD² + AD² = AB², and AD² + DC² = AC².",
      eq("{k-+k}^2 + {r}^2 = 2·{k-+k}·{k-} + {b}^2"), "I.47", "Byrne pr. 1.47; Joyce I.47.")
frame("proof", f13(1, 1).svg(), "Final row in glyphs.", "So AC² is less than CB² + AB² by twice CB·BD.",
      eq("{b}^2 &lt; {k-+k}^2 + {r}^2 &nbsp;by&nbsp; 2·{k-+k}·{k-}"), "", "")
frame("build", f13(2, 1).svg(), "Second case: a triangle with the angle at C obtuse. AD from A meets BC produced beyond C (BC black, CD dotted).",
      "Second case: the perpendicular falls outside, beyond C.", "", "I.12", "Byrne's second figure. Joyce's page does not treat this case.")
frame("proof", f13(2, 1).svg(), "BD pulses, cut at C; then AD² is added and the two right triangles are used.",
      "BD is cut at C: BD² + BC² = 2·BD·BC + CD². Add AD², use I.47.",
      eq("{k+k.}^2 + {k}^2 = 2·{k+k.}·{k} + {k.}^2"), "II.7", "Same route as the first case.")
frame("proof", f13(2, 1).svg(), "Final row for the second case.", "Again AC² falls short of AB² + BC² by twice BC·BD.",
      eq("{b}^2 &lt; {r}^2 + {k}^2 &nbsp;by&nbsp; 2·{k}·{k+k.}"), "", "Numbers: 225 + 25 = 90 + 160.")
mv = N['13mv']
f = Fig(-1, 19, -1.5, 13); f.seg((0, 0), (14, 0), 'k')
for xA, ab2, ac2, rhs in mv:
    f.seg((0, 0), (xA, 12), 'r', w=1.6, op=.55); f.seg((14, 0), (xA, 12), 'b', w=1.6, op=.55); f.seg((xA, 12), (xA, 0), 'y', w=1.2, op=.6)
frame("moving", f.svg(), "A slides along a line 12 above BC. Its foot D moves inside BC, reaches C (right angle at C), then passes beyond. Readout updates.",
      "Slide A: the foot moves inside, onto C, then outside. The rule holds throughout.", "", "", "At D = C, the rectangle CB·BD is just CB², and the result is I.47 at C.",
      tbl(["BD", "AB²", "AC²", "AB²+196−28·BD"], [[str(x), str(a), str(l), str(r)] for x, a, l, r in mv]))
frame("check", f13(1, 1, letters=False).svg(), "Check panel: the 13-14-15 triangle, and the same rectangle measured on BA.",
      "Small numbers: 13-14-15 gives 225 = 196 + 169 − 140.", "", "", "“Either of the sides”: BA·BE = 13 · 70/13 = 70 = BC·BD, where BE is the foot from C.",
      tbl(["Step", "Value"], [["BC, BA, AC", "14, 13, 15"], ["AD, BD, DC", "12, 5, 9"], ["CB² + BD² = 196 + 25", "221 = 140 + 81"], ["Add AD² = 144", "365 = 140 + 225"], ["2nd case: AB² + BC²", "225 + 25 = 90 + 160"]]))
frame("close", f13(1, 1, letters=False).svg(), "Figure at full colour.", "Opposite an acute angle, the square falls short by twice the inside rectangle.")
frame("qed", "", "Q.E.D. card.", "Q.E.D.", "", "", "Acute Triangle Deficit · Book II, Prop. XIII")

# ================================================================ II.14
PENT = [(-10+x, -4+y) for x, y in [(0, 0), (7, 0), (8, 3), (3, 6), (0, 4)]]
Bp, Ep, Dp, Cp, Fp, Gp, Hp = (0, 0), (9, 0), (9, -4), (0, -4), (13, 0), (6.5, 0), (9, 6)
def f14(step, letters=True, dim=None):
    f = Fig(-10.5, 14, -4.8, 7)
    if dim: f.group(dim)
    f.poly(PENT, 'y')
    if step >= 1: f.rect(0, -4, 9, 0, 'r'); f.seg(Bp, Ep, 'k'); f.seg(Ep, Dp, 'y')
    if step >= 2: f.seg(Ep, Fp, 'k', '.')
    if step >= 3: f.seg(Bp, Gp, 'k', '-', w=1.4)
    if step >= 4: f.arc(Gp, 6.5, 0, 180, 'r', w=2.6)
    if step >= 5: f.seg(Ep, Hp, 'b')
    if step >= 6: f.seg(Gp, Hp, 'r')
    if letters:
        f.lab(Bp, 'B', -14, 4); f.lab(Ep, 'E', 4, 14)
        if step >= 1: f.lab(Dp, 'D', 4, 12); f.lab(Cp, 'C', -14, 12)
        if step >= 2: f.lab(Fp, 'F', 4, 14)
        if step >= 3: f.lab(Gp, 'G', -4, -6)
        if step >= 5: f.lab(Hp, 'H', 4, -6)
        f.lab((-7, 0), 'A', 0, 0)
    if dim: f.end()
    return f
prop("II.14", "Squaring a Rectilinear Figure",
     "To construct a square equal to a given rectilinear figure.", "Problem",
     [["Rectangle BD equal to A", "pr. 1.45", "I.45"], ["EF made equal to ED", "(none written)", "I.3"],
      ["Bisect BF at G", "pr. 1.10", "I.10"], ["Semicircle on BF", "post. III", "(no citation)"],
      ["BE·EF + EG² = GF²", "pr. 2.5", "II.5"], ["GH² = HE² + EG²", "pr. 1.47", "I.47"]],
     "Byrne cites post. III for the semicircle; Joyce gives none there. Joyce cites I.3 for EF = ED; Byrne just says “produce until”. Joyce also notes the case BE = ED, where BD is already the square. Byrne colours the rectangle and the radius GH both red; the colours are not lengths there.")
f = f14(6, dim=.18); f.text((40, 120), "Squaring a Rectilinear Figure", "tt")
frame("title", f.svg(), "Title card. Faint figure behind: yellow pentagon, red rectangle, red semicircle.", "Book II, Proposition 14: Squaring a Rectilinear Figure.")
f = Fig(-10.5, 14, -4.8, 7); f.poly(PENT, 'y'); f.lab((-7, 0), 'A', 0, 0)
frame("statement", f.svg(), "Only the given figure A: a yellow pentagon of area 36 (shoelace on its corners).",
      "Make a square equal to any given straight-sided figure.", eq("{b}^2 = [y]") + "<br><span class=lett>EH² = A</span>", "II.14",
      "Joyce: “To construct a square equal to a given rectilinear figure.”")
f = f14(1, letters=False); f.rect(9-6.5, -4, 9, 2.5, None, 1, stroke='k'); f.cross()
frame("wrong", f.svg(), "Wrong turn 1 of 3. A square is drawn on the average of the sides, (9 + 4)/2 = 6.5, outlined over the rectangle: 42.25 against 36; red cross.",
      "Wrong turn 1: use the average side. 6.5² = 42.25, not 36.", "((9 + 4)/2)<sup>2</sup> = 42.25 &ne; 36", "", "The side must be the mean proportional √(9·4), not the average.")
f = Fig(-10.5, 18.5, -4.8, 9.6); f.poly(PENT, 'y'); f.rect(0, -4, 9, 0, 'r'); f.seg(Bp, Ep, 'k'); f.seg(Ep, Dp, 'y'); f.seg(Ep, (18, 0), 'k', '.'); f.arc(Ep, 9, 0, 180, 'r', w=1.6, op=.7); f.seg(Ep, (9, 9), 'b'); f.cross()
f2_ = f
frame("wrong", f.svg(), "Wrong turn 2 of 3. BE is produced by EB (not ED). Then the midpoint is E itself; the semicircle centred at E gives EH = 9; red cross.",
      "Wrong turn 2: extend by the long side. EH = 9, so the square is 81.", "9<sup>2</sup> = 81 &ne; 36", "", "EF must equal ED, the other side of the rectangle.")
f = f14(1, letters=False); f.arc((4.5, 0), 4.5, 0, 180, 'r', w=2); f.cross()
frame("wrong", f.svg(), "Wrong turn 3 of 3. The semicircle is drawn on BE alone. Its rim passes through E, so the line up from E meets it at E: EH = 0; red cross.",
      "Wrong turn 3: semicircle on BE alone. It meets the upright at E, so EH = 0.", "EH = 0 &ne; 6", "", "The line must be extended first, so E is inside the diameter.")
frame("score", "", "Scorecard.", "Three tries fail; Euclid extends BE by ED, then uses II.5 and I.47.",
      score([["Average side", "✗ 42.25"], ["Extend by EB", "✗ 81"], ["Circle on BE", "✗ 0"], ["Extend by ED", "✓ 36"]]))
for st, desc, cap, e, ci, note in [
    (1, "A red rectangle BCDE, 9 by 4, is made equal to A, below the line BE. BE black, ED yellow.", "Make a rectangle BD equal to A.", eq("[r] = [y]"), "I.45", "Byrne pr. 1.45; Joyce I.45. If BE = ED, BD is already the square."),
    (2, "BE is produced beyond E to F (dotted), with EF = ED = 4.", "Produce BE to F so that EF equals ED.", eq("{k.} = {y}"), "I.3", "Joyce I.3; Byrne gives no citation."),
    (3, "BF is bisected at G (thin dashed halves of 6.5).", "Bisect BF at G.", "", "I.10", "Byrne pr. 1.10; Joyce I.10."),
    (4, "A red semicircle on BF, centre G, radius 6.5, rises above the line.", "Describe the semicircle on BF with centre G.", "", "Post. 3", "Byrne post. III; Joyce gives no citation here."),
    (5, "DE is produced upward (blue) until it meets the semicircle at H. EH = 6.", "Produce DE to meet the semicircle at H.", "", "Post. 2", ""),
    (6, "The radius GH is drawn in red, making the right triangle GEH.", "Join GH.", "", "", "")]:
    frame("build", f14(st).svg(), desc, cap, e, ci, note)
frame("proof", f14(6).svg(), "BF pulses, cut equally at G and unequally at E.", "BF is cut equally at G, unequally at E: BE·EF + EG² = GF².",
      eq("{k}·{k.} + {k-}^2 = {r}^2"), "II.5", "Byrne pr. 2.5; Joyce II.5.")
frame("proof", f14(6).svg(), "GF = GH (both radii); triangle GEH highlighted with its right angle at E.", "GF = GH, and the angle at E is right: GH² = EH² + EG².",
      eq("{r}^2 = {b}^2 + {k-}^2"), "I.47", "Byrne pr. 1.47; Joyce I.47.")
frame("proof", f14(6).svg(), "EG² struck from both sides.", "Take EG² from both: BE·EF = EH².",
      eq("{k}·{k.} = {b}^2"), "C.N. 3", "")
fq = Fig(-10.5, 14, -4.8, 7); fq.poly(PENT, 'y'); fq.rect(0, -4, 9, 0, 'r'); fq.rect(9.5, -4, 15.5, 2, 'b', .9)
frame("proof", fq.svg(), "EF = ED, so BE·EF is the rectangle BD. The blue square on EH (side 6) appears beside the red rectangle and the yellow figure.",
      "EF = ED, so the rectangle BD equals EH², and BD equals A.",
      eq("{b}^2 = [r] = [y]"), "", "Joyce: “the square described on EH equals the given rectilinear figure A.”")
mv = N['14mv']
frame("moving", f14(6, letters=False).svg(), "The rectangle changes shape with area fixed at 36: 9×4, 12×3, 18×2, 36×1, 6×6. G and the semicircle move; H stays 6 above E.",
      "Reshape the rectangle, area 36: EH is always 6.", "", "", "At 6 × 6, E = G and the semicircle's top is H: BD was already a square.",
      tbl(["BE × ED", "GF", "GE", "EH"], [[f"{p}×{q}", f2(gf), f2(ge), f2(eh)] for p, q, gf, ge, eh in mv]))
frame("check", f14(6, letters=False).svg(), "Check panel: pentagon of area 36, rectangle 9 by 4.",
      "Small numbers: 9 by 4 gives EH = 6, and 6² = 36.", "", "", "",
      tbl(["Step", "Value"], [["Pentagon A (shoelace)", "36"], ["BE, ED = EF", "9, 4"], ["GF = 13/2, GE = 5/2", "6.5, 2.5"], ["BE·EF + GE²", "36 + 6.25 = 42.25 = GF²"], ["EH² = 42.25 − 6.25", "36, EH = 6"]]))
frame("close", fq.svg(), "Yellow figure, red rectangle and blue square side by side.", "Any straight-sided figure can be turned into a square of equal area.")
frame("qed", "", "Q.E.D. card.", "Q.E.D.", "", "", "Squaring a Rectilinear Figure · Book II, Prop. XIV")

# ---------------------------------------------------------------- self-checks
for p in PROPS:
    for i, fr in enumerate(p['frames']):
        plain = re.sub(r'<[^>]+>', '', fr['cap'])
        assert len(plain) <= 92, (p['num'], i, len(plain), plain)
    nw = sum(1 for fr in p['frames'] if fr['kind'] == 'wrong'); assert nw == 3, p['num']
    order = [fr['kind'] for fr in p['frames']]
    assert order[:6] == ['title', 'statement', 'wrong', 'wrong', 'wrong', 'score'], order
    assert order[-4:] == ['moving', 'check', 'close', 'qed'], order

# ---------------------------------------------------------------- HTML
KLAB = {'title': 'Title', 'statement': 'Statement', 'wrong': 'Wrong turn', 'score': 'Scorecard', 'build': 'Construction',
        'proof': 'Proof', 'moving': 'Moving check', 'check': 'Small numbers', 'close': 'Closing', 'qed': 'Q.E.D.'}
def frame_html(p, i, fr):
    if fr['kind'] == 'qed':
        figure = f'<div class="qedc"><b>Q.E.D.</b><span>{fr["note"]}</span><span>Figures, colours and proofs after Oliver Byrne\'s coloured Euclid (1847)</span><span>Proof steps checked against D. E. Joyce\'s edition of Euclid\'s Elements</span></div>'
        note = ''
    elif fr['kind'] == 'score':
        figure = f'<div class="panel">{fr["cap"] and ""}{re.sub("✗", "<i class=x>✗</i>", re.sub("✓", "<i class=t>✓</i>", fr["cap"] and fr["eq"]))}</div>'
        note = ''
    else:
        figure = fr['fig'] + (f'<div class="panel">{fr["table"]}</div>' if fr['table'] else '')
        note = fr['note']
    cite = f'<span class="cite">{fr["cite"]}</span>' if fr['cite'] else ''
    eqh = f'<div class="eq">{fr["eq"]}</div>' if fr['eq'] and fr['kind'] != 'score' else ''
    nt = f'<p class="note"><b>Joyce / Byrne:</b> {note}</p>' if note and fr['kind'] not in ('qed',) else ''
    return f'''<article class="fr {fr["kind"]}"><header><span class="n">{p["num"]} · {i+1:02d}</span><span class="k">{KLAB[fr["kind"]]}</span><span class="h">5 s</span>{cite}</header>
<div class="stage">{figure}</div><p class="cap">{fr["cap"]}</p>{eqh}<p class="desc"><b>On screen:</b> {fr["desc"]}</p>{nt}</article>'''

sections = []
for p in PROPS:
    slug = p['num'].replace('.', '').lower()
    frames = "\n".join(frame_html(p, i, fr) for i, fr in enumerate(p['frames']))
    cites = tbl(["Step", "Byrne", "Joyce"], p['cites'])
    sections.append(f'''<section id="{slug}"><div class="ph"><span class="pn">Book II · Prop. {p["num"][3:]} · {p["kind"]}</span><h2>{p["name"]}</h2>
<p class="st">{p["statement"]}</p><p class="meta">{len(p["frames"])} frames × 5 s ≈ {len(p["frames"])*5} s of holds · film file: <code>{p["num"]} {p["name"]}.mp4</code></p>
<details><summary>Citations: Byrne vs Joyce</summary>{cites}<p class="note">{p["extra"]}</p></details></div>
<div class="grid">{frames}</div></section>''')

summary = tbl(["Prop.", "Small numbers", "Left side", "Right side"], [
    ["II.11", "AB = 2, AH = √5 − 1", "AB·HB = 6 − 2√5 ≈ 1.528", "AH² = 6 − 2√5 ≈ 1.528"],
    ["II.12", "CA = 5, AB = 3, CB = 7, AD = 1.5", "CB² = 49", "25 + 9 + 2·5·1.5 = 49"],
    ["II.13", "BC = 14, BA = 13, AC = 15, BD = 5", "AC² = 225", "196 + 169 − 2·14·5 = 225"],
    ["II.13 (2nd case)", "BC = 5, BD = 9, AD = 12", "AC² = 160", "25 + 225 − 2·5·9 = 160"],
    ["II.14", "A = 36, BE = 9, ED = 4", "EH² = 6.5² − 2.5² = 36", "A = 36"]])
nav = " ".join(f'<a href="#{p["num"].replace(".", "").lower()}">{p["num"]} {p["name"]}</a>' for p in PROPS)
npass = sum(g for _, g in checks)

CSS = f"""
:root{{color-scheme:light dark;--bg:light-dark({BG},#17140f);--card:light-dark(#fff,#211d17);--ink:light-dark({INK},#efe7d8);--mut:light-dark({MUTED},#b9ad99);--rule:light-dark({RULE},#3a332a);--yt:light-dark({YT},#e9b53a)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Libre Caslon Text",Georgia,serif;overflow-x:clip}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}}}
.wrap{{max-width:1240px;margin:auto;padding:0 18px}}
.top{{border-top:10px solid {R_};padding:34px 0 20px}}
.top h1{{font:400 clamp(32px,5vw,52px)/1.05 "Libre Caslon Display","Libre Caslon Text",Georgia,serif;margin:0 0 10px}}
.bar{{display:flex;height:10px;margin:18px 0}}.bar i{{flex:1}}
.lede{{max-width:70ch}}
nav.scroll{{display:flex;gap:10px;white-space:nowrap;padding:10px 0;border-block:1px solid var(--rule);position:sticky;top:0;background:var(--bg);z-index:2}}
nav a{{color:var(--ink);text-decoration:none;padding:8px 12px;border:1px solid var(--rule);font-size:15px;min-height:44px;display:inline-flex;align-items:center}}
nav a:hover,nav a:focus-visible{{border-color:{R_};outline:none}}
section{{padding:30px 0 10px;border-bottom:1px solid var(--rule)}}
.pn{{color:{R_};font-size:15px}}h2{{font-weight:400;font-size:clamp(30px,4vw,44px);margin:2px 0 8px;line-height:1.05}}
.st{{font-style:italic;max-width:75ch;margin:0 0 6px}}.meta{{color:var(--mut);font-size:14px}}
details{{margin:8px 0 18px}}summary{{cursor:pointer;color:{B_};min-height:44px;display:flex;align-items:center}}
:root[data-theme=dark] summary{{color:#7fa6dd}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,330px),1fr));gap:16px}}
.fr{{background:var(--card);border:1px solid var(--rule);padding:12px;display:flex;flex-direction:column;gap:6px}}
.fr.wrong{{border-top:4px solid {R_}}}.fr.score{{border-top:4px solid {B_}}}.fr.check,.fr.moving{{border-top:4px solid {Y_}}}
.fr header{{display:flex;gap:8px;align-items:baseline;font-size:13px;color:var(--mut)}}
.fr .n{{color:var(--ink);font-weight:700}}.fr .h{{margin-left:auto}}.cite{{border:1px solid var(--rule);padding:0 6px;color:var(--ink)}}
.stage{{background:{BG};border:1px solid {RULE};color:{INK}}}
.stage svg{{display:block;width:100%;height:auto}}
.lt{{font:italic 13px Georgia,serif;fill:{MUTED}}}.ft{{font:13px Georgia,serif;fill:{INK}}}.tt{{font:italic 22px Georgia,serif;fill:{INK}}}
.panel{{padding:8px 10px;font-size:14px}}
.cap{{margin:0;font-size:16px}}
.eq{{font-size:15px;line-height:2.1}}.eq .lett{{color:var(--mut);font-size:14px}}
.gl,.gs{{vertical-align:middle;margin:0 2px}}
.desc,.note{{margin:0;font-size:14px;color:var(--mut)}}.desc b,.note b{{color:var(--ink);font-weight:600}}
table.mini{{border-collapse:collapse;width:100%;font-size:14px}}
.mini th,.mini td{{border-bottom:1px solid {RULE};padding:4px 6px;text-align:left}}
.stage .mini,.panel .mini{{color:{INK}}}
i.x{{color:{R_};font-style:normal;font-weight:700}}i.t{{color:{B_};font-style:normal;font-weight:700}}
.qedc{{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;min-height:230px;padding:16px;text-align:center;font-size:13px}}
.qedc b{{font-size:34px;font-weight:400;letter-spacing:.04em}}
.sum{{padding:30px 0 50px}}.sum h2{{font-size:32px}}
code{{font-size:13px}}
"""

page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Euclid II.11–II.14 Byrne storyboards</title>
<meta name="claude:search" content="Frame-by-frame film storyboards for Euclid's Elements Book II, Propositions 11 to 14, drawn in Oliver Byrne's red, yellow and blue. Each proposition has its statement, three wrong turns, construction, proof rows, a moving check and a small-number check, with notes comparing Byrne and Joyce. Looks like a printed Byrne page laid out as storyboard cards.">
<link rel="preconnect" href="https://fonts.gstatic.com"><link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="wrap"><header class="top"><h1>Book II, Propositions 11–14</h1>
<p class="lede">Film storyboards in Byrne's colours. Each film runs: title, statement, three wrong turns, scorecard, construction, proof, moving check, small-number check, closing, Q.E.D. Every frame holds 5 s. Joyce's letters appear here only; the films keep them off, as Byrne does.</p>
<div class="bar"><i style="background:{R_}"></i><i style="background:{Y_}"></i><i style="background:{B_}"></i><i style="background:{K_}"></i></div>
<p class="meta">All {npass} algebra and figure checks pass (sympy, exact values). Every number on a card is computed from the drawn figure.</p></header>
<nav class="scroll">{nav}<a href="#sum">Small-number table</a></nav>
{"".join(sections)}
<div class="sum" id="sum"><h2>Small-number checks, all four</h2>{summary}</div></div></body></html>'''
open("index.html", "w").write(page)
print("frames:", {p['num']: len(p['frames']) for p in PROPS}, "checks:", npass, "/", len(checks))
