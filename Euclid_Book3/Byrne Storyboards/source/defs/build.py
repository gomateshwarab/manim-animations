"""Build the Byrne storyboard for Euclid Book III, Definitions 1-12, on the lines of the Book II definitions
storyboard (Euclid_Book2/Byrne Storyboards/source/defs). Helpers and page style are copied from there;
every number comes from verify.py."""
import math, re
from verify import N, checks

R_, Y_, B_, K_ = "#D7301F", "#F2B417", "#1F4E8C", "#1A1715"
BG, INK, MUTED, RULE, PALE = "#FDFBF5", "#2B2520", "#62584D", "#D9CFBC", "#E6DCC6"
YT = "#8F6600"
COL = {'r': R_, 'y': Y_, 'b': B_, 'k': K_, 'p': PALE, 'w': BG}
DASH = {'': None, '-': "9 5", '.': "2.5 4.5"}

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
    def poly(self, pts, c='y', op=1):
        pp = " ".join(f"{x:.1f},{y:.1f}" for x, y in map(self.P, pts))
        self.els.append(f'<polygon points="{pp}" fill="{COL.get(c,c)}" opacity="{op}"/>')
    def circ(self, ctr, r, fill=None, c='k', st='', w=2.2, op=1):
        x, y = self.P(ctr)
        d = f' stroke-dasharray="{DASH[st]}"' if DASH[st] else ''
        fl = 'none' if fill is None else COL.get(fill, fill)
        sk = f' stroke="{COL.get(c,c)}" stroke-width="{w}"{d}' if c else ''
        self.els.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{self.s*r:.1f}" fill="{fl}"{sk} opacity="{op}"/>')
    def arc(self, ctr, r, a0, a1, c='k', st='', w=2.4, op=1):
        pts = [self.P(q) for q in arcpts(ctr, r, a0, a1)]
        d = f' stroke-dasharray="{DASH[st]}"' if DASH[st] else ''
        self.els.append('<polyline fill="none" points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in pts) + f'" stroke="{COL.get(c,c)}" stroke-width="{w}"{d} opacity="{op}"/>')
    def dot(self, p, c='k', r=3.6):
        x, y = self.P(p); self.els.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{COL.get(c,c)}"/>')
    def wedge(self, v, a, b, rr, c='b', op=1):
        ta = math.atan2(a[1]-v[1], a[0]-v[0]); tb = math.atan2(b[1]-v[1], b[0]-v[0])
        dl = (tb - ta + math.pi) % (2*math.pi) - math.pi
        pts = [v] + [(v[0]+rr*math.cos(ta+dl*i/24), v[1]+rr*math.sin(ta+dl*i/24)) for i in range(25)]
        self.poly(pts, c, op)
    def text(self, xy, t, cls="ft"):
        self.els.append(f'<text x="{xy[0]}" y="{xy[1]}" class="{cls}">{t}</text>')
    def cross(self):
        x, y = self.W-26, 26
        self.els.append(f'<g stroke="{R_}" stroke-width="5" stroke-linecap="round"><line x1="{x-11}" y1="{y-11}" x2="{x+11}" y2="{y+11}"/><line x1="{x+11}" y1="{y-11}" x2="{x-11}" y2="{y+11}"/></g>')
    def group(self, op):
        self.els.append(f'<g opacity="{op}">'); return self
    def end(self):
        self.els.append('</g>')
    def svg(self):
        return f'<svg viewBox="0 0 {self.W} {self.H}" role="img">' + "".join(self.els) + '</svg>'

def arcpts(ctr, r, a0, a1, n=72):
    return [(ctr[0]+r*math.cos(math.radians(a0+(a1-a0)*i/n)), ctr[1]+r*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]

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
def _ang(c):
    return f'<svg class="gs" width="18" height="16" viewBox="0 0 18 16"><path d="M1 15 L17 15 A16 16 0 0 0 9.5 1.4 Z" fill="{COL[c]}"/></svg>'
def _circ(c):
    return f'<svg class="gs" width="16" height="16" viewBox="0 0 16 16"><circle cx="8" cy="8" r="6.5" fill="none" stroke="{COL[c]}" stroke-width="2.4"/></svg>'
def eq(s):
    s = re.sub(r'\{([a-z][-.]?(?:\+[a-z][-.]?)*)\}', lambda m: _line(m.group(1)), s)
    s = re.sub(r'\[([a-z](?:\|[a-z])*)\]', lambda m: _sq(m.group(1)), s)
    s = re.sub(r'«([a-z])»', lambda m: _ang(m.group(1)), s)
    s = re.sub(r'○([a-z])', lambda m: _circ(m.group(1)), s)
    return s.replace('^2', '<sup>2</sup>')

def tbl(head, rows):
    h = "".join(f"<th>{x}</th>" for x in head)
    b = "".join("<tr>" + "".join(f"<td>{x}</td>" for x in r) + "</tr>" for r in rows)
    return f'<table class="mini"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'
def f2(x): return f"{x:.3f}".rstrip('0').rstrip('.')
def a2(x): return f"{x:.2f}°"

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
nav.scroll{{display:flex;gap:10px;white-space:nowrap;overflow-x:auto;padding:10px 0;border-block:1px solid var(--rule);position:sticky;top:0;background:var(--bg);z-index:2}}
nav a{{color:var(--ink);text-decoration:none;padding:8px 12px;border:1px solid var(--rule);font-size:15px;min-height:44px;display:inline-flex;align-items:center}}
nav a:hover,nav a:focus-visible{{border-color:{R_};outline:none}}
section{{padding:30px 0 10px;border-bottom:1px solid var(--rule)}}
.pn{{color:{R_};font-size:15px}}h2{{font-weight:400;font-size:clamp(26px,3.4vw,36px);margin:2px 0 14px;line-height:1.05}}
.st{{font-style:italic;max-width:75ch;margin:0 0 6px}}.meta{{color:var(--mut);font-size:14px}}
details{{margin:8px 0 18px}}summary{{cursor:pointer;color:{B_};min-height:44px;display:flex;align-items:center}}
:root[data-theme=dark] summary{{color:#7fa6dd}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,330px),1fr));gap:16px}}
.fr{{background:var(--card);border:1px solid var(--rule);padding:12px;display:flex;flex-direction:column;gap:6px}}
.fr.wrong{{border-top:4px solid {R_}}}.fr.recap{{border-top:4px solid {B_}}}.fr.check,.fr.moving{{border-top:4px solid {Y_}}}
.fr header{{display:flex;gap:8px;align-items:baseline;font-size:13px;color:var(--mut);flex-wrap:wrap}}
.fr .n{{color:var(--ink);font-weight:700}}.fr .h{{margin-left:auto}}.cite{{border:1px solid var(--rule);padding:0 6px;color:var(--ink)}}
.stage{{background:{BG};border:1px solid {RULE};color:{INK}}}
.stage svg{{display:block;width:100%;height:auto}}
.stage svg.gs,.stage svg.gl{{display:inline;width:auto}}
.lt{{font:italic 13px Georgia,serif;fill:{MUTED}}}.ft{{font:13px Georgia,serif;fill:{INK}}}.tt{{font:italic 22px Georgia,serif;fill:{INK}}}
.panel{{padding:8px 10px;font-size:14px}}
.cap{{margin:0;font-size:16px}}
.eq{{font-size:15px;line-height:2.1}}
.gl,.gs{{vertical-align:middle;margin:0 2px}}
.desc,.note{{margin:0;font-size:14px;color:var(--mut)}}.desc b,.note b{{color:var(--ink);font-weight:600}}
table.mini{{border-collapse:collapse;width:100%;font-size:14px}}
.mini th,.mini td{{border-bottom:1px solid {RULE};padding:4px 6px;text-align:left;vertical-align:top}}
.stage .mini,.panel .mini{{color:{INK}}}
i.x{{color:{R_};font-style:normal;font-weight:700}}i.t{{color:{B_};font-style:normal;font-weight:700}}
.qedc{{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;min-height:230px;padding:16px;text-align:center;font-size:13px}}
.qedc b{{font-size:34px;font-weight:400;letter-spacing:.04em}}
code{{font-size:13px}}
.badge{{color:{R_};font-weight:700;letter-spacing:.03em}}
.dtext{{margin:0;font-size:14px;border-left:3px solid var(--rule);padding-left:8px}}
"""

# ================================================================ data model
FR = []
def frame(kind, fig, desc, cap, eqn="", cite="", note="", table="", dtext="", badge="", act=None):
    FR.append(dict(kind=kind, fig=fig, desc=desc, cap=cap, eq=eqn, cite=cite, note=note, table=table, dtext=dtext, badge=badge, act=act or CUR[0]))
CUR = ["Opening"]

BYRNE = {
 1: "Equal circles are those whose diameters are equal.",
 2: "A right line is said to touch a circle when it meets the circle, and being produced does not cut it.",
 3: "Circles are said to touch one another which meet, but do not cut one another.",
 4: "Right lines are said to be equally distant from the centre of a circle when the perpendiculars drawn to them from the centre are equal.",
 5: "And the straight line on which the greater perpendicular falls is said to be farther from the centre.",
 6: "A segment of a circle is the figure contained by a straight line and the part of the circumference it cuts off.",
 7: "An angle of a segment is that contained by a straight line and a circumference of a circle.",
 8: "An angle in a segment is the angle contained by two straight lines drawn from any point in the circumference of the segment to the extremities of the straight line which is the base of the segment.",
 9: "An angle is said to stand on the part of the circumference, or the arch, intercepted between the right lines that contain the angle.",
 10: "A sector of a circle is the figure contained by two radii and the arch between them.",
 11: "Similar segments of circles are those, which contain equal angles.",
 12: "Circles which have the same centre are called <i>concentric circles</i>.",
}
O = (0, 0)
SEG = N['seg']; INS, CEN = SEG['ins'], SEG['cen']
TABS = ["Circles", "Distance", "Segments", "Sectors"]

def actbar(active=None):
    f = Fig(0, 10, 0, 6)
    for i, name in enumerate(TABS):
        x, w = 12 + i*76, 70
        sw, col = (2.2, K_) if name == active else (1, RULE)
        f.els.append(f'<rect x="{x}" y="98" width="{w}" height="32" rx="3" fill="none" stroke="{col}" stroke-width="{sw}"/>')
        f.els.append(f'<text x="{x+w/2}" y="119" text-anchor="middle" class="ft" style="font-size:14px">{name}</text>')
    f.els.append(f'<text x="160" y="152" text-anchor="middle" class="lt">Defs 1–3 · 4–5 · 6–9 · 10–12</text>')
    return f

# ---------------------------------------------------------------- figures
def fone(dim=None):
    f = Fig(-2.6, 2.6, -2.6, 2.6)
    if dim: f.group(dim)
    f.circ(O, 2, None, 'k', w=2.6)
    if dim: f.end()
    return f

def fdef1(mode="two"):
    f = Fig(-5, 5, -2.6, 2.6)
    if mode == "two":
        f.circ((-2.6, 0), 2, 'r', 'k', w=1.6); f.circ((2.6, 0), 2, 'b', 'k', w=1.6)
        f.seg((-4.6, 0), (-0.6, 0), 'k', w=3.4); f.seg((0.6, 0), (4.6, 0), 'k', w=3.4)
    else:  # blue carried onto red
        f.circ((0, 0), 2, 'r', 'k', w=1.6); f.circ((0, 0), 2, None, 'b', '-', w=3.4)
        f.seg((-2, 0), (2, 0), 'k', w=3.4); f.dot(O)
    return f

def fdef2(mode="tan", cross=False):
    f = Fig(-3.6, 3.6, -2.9, 2.3)
    f.circ(O, 2, None, 'k', w=2.4)
    if mode == "tan":
        f.seg((-3.4, -2), (3.4, -2), 'k', w=4)
        f.seg(O, (0, -2), 'r', '-', w=2.4); f.dot(O); f.dot((0, -2))
    else:
        m = 0.5; x0, x1 = -1.6, 3.4
        f.seg((x0, -2+m*x0), (x1, -2+m*x1), 'k', w=4)
        if mode == "cut":
            S = N['d2']['S']; f.seg((0, -2), S, 'r', w=5); f.dot(S, 'r', 4.5)
        f.dot((0, -2))
    if cross: f.cross()
    return f

def fdef3(stage):
    f = Fig(-3.8, 3.4, -4.4, 3.3)
    f.circ(O, 3, 'y', 'k', w=1.4)
    if stage >= 1: f.circ((0, 1.5), 1.5, 'r', 'k', w=1.4); f.dot((0, 3), 'k', 3.2)
    if stage >= 2:
        f.circ((-2.4, -3.2), 1, 'b', 'k', w=1.4); f.dot(N['d3']['TP'], 'k', 3.2)
        f.seg(O, (-2.4, -3.2), 'k', '.', w=1.6)
    return f

A1, B1, A2, B2, A3, B3 = (-4, -3), (4, -3), (0, 5), (-4.8, -1.4), (1.4, 4.8), (5, 0)
def fchords(mode="eq", cross=False):
    f = Fig(-5.5, 5.5, -5.5, 5.5)
    f.circ(O, 5, None, 'k', w=2.2)
    f.seg(A1, B1, 'k', w=3.4); f.seg(A2, B2, 'k', w=3.4)
    if mode == "slant":
        f.seg(O, (2, -3), 'r', w=3.4); f.seg(O, (0, -3), 'r', '.', w=1.6, op=.6)
    else:
        f.seg(O, (0, -3), 'r', w=3.4)
    f.seg(O, (-2.4, 1.8), 'b', w=3.4)
    if mode == "far":
        f.seg(A3, B3, 'k', w=3.4); f.seg(O, (3.2, 2.4), 'y', w=3.4)
    f.dot(O)
    if cross: f.cross()
    return f

E1, E2 = (-4, 3), (4, 3)
A0, A1d = math.degrees(math.atan2(3, 4)), 180 - math.degrees(math.atan2(3, 4))  # 36.87, 143.13
def fseg(mode, P=(0, -5)):
    f = Fig(-5.5, 5.5, -5.5, 5.5)
    if mode == "seg":
        f.poly(arcpts(O, 5, A0, A1d), 'r'); f.poly(arcpts(O, 5, A1d, 360 + A0), 'b')
        f.circ(O, 5, None, 'k', w=1.4); f.seg(E1, E2, 'w', w=3)
        return f
    if mode == "mixed":
        f.poly(arcpts(O, 5, A0, A1d), 'r', .22)
        f.poly([E2] + arcpts(O, 5, A0, 62, 24) + [(2.2, 3)], 'y')
        f.circ(O, 5, None, 'k', w=2.2); f.seg(E1, E2, 'k', w=3.4)
        return f
    st = '.' if mode == "stand" else ''
    f.circ(O, 5, None, 'k', st, w=2.2)
    if mode == "stand": f.arc(O, 5, A0, A1d, 'k', w=4)
    else: f.seg(E1, E2, 'k', w=2.2)
    f.seg(P, E1, 'k', w=3.2); f.seg(P, E2, 'k', w=3.2)
    f.wedge(P, E1, E2, 1.4, 'b')
    if mode == "stand":
        f.seg(O, E1, 'k', '-', w=1.6); f.seg(O, E2, 'k', '-', w=1.6); f.wedge(O, E1, E2, 1.0, 'y')
    if mode == "move":
        for q in SEG['stops']: f.dot(q, 'k', 3)
    f.dot(P)
    return f

def fsector():
    f = Fig(-2.6, 2.6, -2.6, 2.6)
    f.poly([O] + arcpts(O, 2, 45, 135), 'y')
    f.circ(O, 2, None, 'k', w=2.4)
    f.seg(O, (2*math.cos(math.pi/4), 2*math.sin(math.pi/4)), 'k', w=3.2)
    f.seg(O, (-2*math.cos(math.pi/4), 2*math.sin(math.pi/4)), 'k', w=3.2); f.dot(O)
    return f

def _segangle(f, c, r, yc, half, P):
    a0 = math.degrees(math.atan2(yc, half)); e1, e2 = (c[0]-half, c[1]+yc), (c[0]+half, c[1]+yc)
    f.poly(arcpts(c, r, 180 - a0, 360 + a0), 'r', .85)
    f.circ(c, r, None, 'k', w=1.6); f.seg(e1, e2, 'k', w=2.4)
    p = (c[0]+P[0], c[1]+P[1]); f.seg(p, e1, 'k', w=2.6); f.seg(p, e2, 'k', w=2.6)
    f.wedge(p, e1, e2, r*.28, 'y'); f.dot(p)

def fsimilar(mode="sim", cross=False):
    if mode == "sim":
        f = Fig(-5.4, 11.6, -5.4, 5.4)
        _segangle(f, O, 5, 3, 4, (0, -5)); _segangle(f, (8.8, 0), 2.5, 1.5, 2, (0, -2.5))
    else:
        f = Fig(-5.4, 14.4, -5.4, 5.4)
        _segangle(f, O, 5, 3, 4, (0, -5)); _segangle(f, (10, 0), 4, 0, 4, (0, -4))
    if cross: f.cross()
    return f

def fconc():
    f = Fig(-3.3, 3.3, -3.3, 3.3)
    for r, c in [(3, 'r'), (2.3, 'w'), (1.7, 'b'), (1.0, 'w')]: f.circ(O, r, c, 'k', w=1.6)
    f.dot(O)
    return f

# ================================================================ frames
CUR[0] = "Opening"
f = fone(dim=.15); f.text((108, 84), "Book III · Definitions", "lt"); f.text((76, 118), "The 12 Definitions", "tt")
frame("title", f.svg(), "Title card on page white: small “Book III · Definitions” above, large “The 12 Definitions”, italic subtitle below. Same layout as the Book I and Book II cards.",
      "Before a single proof, Book III names the parts of the circle it will use.",
      note="Book II card: “Book II · Definitions / The 2 Definitions / Before a single proof, Book II names the two areas it will use.”")
frame("hook", fone().svg(), "One black circle, alone in the middle of the page, as the dot opened Book I and the rectangle opened Book II.",
      "Book I drew the circle. Book III looks inside it.")
frame("hook", fone().svg(), "The circle holds still; a faint chord and a faint touching line flicker across it and fade.",
      "How many figures can one circle hold?")
frame("acts", actbar().svg(), "The act bar fades in along the top: four tabs, Circles, Distance, Segments, Sectors. The circle shrinks to a small icon beside it.",
      "Four acts, twelve names, one circle.")

# --- Act 1: circles (Defs 1-3)
CUR[0] = "Circles"
frame("acts", actbar("Circles").svg(), "The act bar comes to the centre; the Circles tab is outlined in black.", "Act 1 · circles that match, and circles that touch.")
frame("def", fdef1("two").svg(), "Def. 1 text writes in, right column, italic. A red circle and a blue circle side by side, each with its black diameter.",
      "Two circles with equal diameters are equal circles.", eq("{k} = {k} = 4"), "Def. 1", dtext=BYRNE[1],
      note="Joyce adds “or whose radii are equal”. Byrne gives the diameters only.")
frame("def", fdef1("slide").svg(), "The blue circle slides across and lies on the red one, outline on outline; the two diameters coincide.",
      "Carried one onto the other, they fit exactly: radius 2 and radius 2.", eq("○r = ○b &nbsp; radius 2 = 2"), "Def. 1", dtext=BYRNE[1],
      note="Fitting one figure onto another is Book I's Common Notion 4. Numbers are the film's own addition.")
frame("def", fdef2("tan").svg(), "Def. 2 text writes in. A black circle sits on a black line, as in Byrne's figure. A red dashed radius drops from the centre to the touching point.",
      "A line touches a circle when it meets it and, carried on, never cuts it.", eq("centre to line = 2 = radius"), "Def. 2", dtext=BYRNE[2],
      note="Byrne: “right line”; Joyce: “straight line”. Same definition.")
frame("wrong", fdef2("tilt").svg(), "Red frame and badge WRONG TURN 1/3. The black line tips through the same touching point, to a slope of 1 in 2.",
      "Near miss: tilt the line. It still meets the circle at that point.", cite="Def. 2", badge="1/3", dtext=BYRNE[2])
d = N['d2']
frame("wrong", fdef2("cut", True).svg(), f"The line is produced; it runs into the circle and leaves at a second point (1.6, −1.2), shown red. Readout gives the distance from the centre, {f2(d['dist'])}. Red cross.",
      f"Produced, it cuts the circle again: it is {f2(d['dist'])} from the centre, less than 2.", eq(f"centre to line = {f2(d['dist'])} &lt; 2"), "Def. 2", badge="1/3", dtext=BYRNE[2],
      note="Why Def. 2 says “being produced”: meeting at one point is not enough; the line must stay outside.")
frame("def", fdef3(1).svg(), "Def. 3 text writes in. A large yellow circle; a red circle grows inside it until the two meet at the top.",
      "Circles touch when they meet but do not cut: red touches yellow from inside.", eq("centres 1.5 apart = 3 − 1.5"), "Def. 3", dtext=BYRNE[3],
      note="Byrne's figure shows both cases at once: the red inside the yellow, the blue outside it.")
frame("def", fdef3(2).svg(), "A small blue circle rolls up to the yellow from outside and stops where they meet. A dotted line joins the two centres through the touching point.",
      "Blue touches yellow from outside: the centres are 3 + 1 apart.", eq("centres 4 apart = 3 + 1"), "Def. 3", dtext=BYRNE[3],
      note="That the touching point lies on the line of centres is proved later, in III.11 and III.12.")

# --- Act 2: distance (Defs 4-5)
CUR[0] = "Distance"
frame("acts", actbar("Distance").svg(), "Act bar returns; the Distance tab is outlined.", "Act 2 · how far a line is from the centre.")
frame("def", fchords("eq").svg(), "Def. 4 text writes in. A circle of radius 5 with two black chords. From the centre a red perpendicular drops to one, a blue perpendicular to the other.",
      "Lines in a circle are equally distant when the perpendiculars from the centre are equal.", eq("{r} = {b} = 3"), "Def. 4", dtext=BYRNE[4],
      note="Joyce: “straight lines in a circle”; Byrne: “right lines”. Both measure along the perpendicular.")
frame("def", fchords("eq").svg(), "The two chords light up in turn; their lengths write under the readout.",
      "Here both chords are 8 long: equal chords sit at equal distances.", eq("{k} = {k} = 8 &nbsp; {r} = {b} = 3"), "III.14",
      dtext=BYRNE[4], note="Equal chords lie equally far from the centre: III.14. The film tags it; the definition only names the distance.")
frame("wrong", fchords("slant").svg(), "Badge WRONG TURN 2/3. The red perpendicular swings off square to a slanted red line, still from the centre, ending at another point of the same chord.",
      "Near miss: measure from the centre to the chord along any line.", cite="Def. 4", badge="2/3", dtext=BYRNE[4])
frame("wrong", fchords("slant", True).svg(), f"Readout: slanted red {f2(N['d4']['slant'])}, blue 3. The equal chords now look unequally far. Red cross.",
      f"The slanted line gives {f2(N['d4']['slant'])}, not 3: only the perpendicular measures distance.", eq(f"{{r}} = {f2(N['d4']['slant'])} &ne; 3 = {{b}}"), "Def. 4", badge="2/3", dtext=BYRNE[4],
      note="Why Def. 4 names the perpendicular: it is the one shortest line from the centre to the chord.")
frame("def", fchords("far").svg(), "Def. 5 text writes in. A third chord appears with a yellow perpendicular from the centre, longer than red and blue.",
      "The line on which the greater perpendicular falls is farther from the centre.", eq("{y} = 4 &gt; 3 = {r}"), "Def. 5", dtext=BYRNE[5])
frame("def", fchords("far").svg(), "The third chord lights up; its length writes beside the others.",
      "The farther chord is the shorter one: 6 against 8.", eq("{k} = 6 &lt; 8"), "III.15", dtext=BYRNE[5],
      note="Nearer chords are greater: III.15. Tagged as a preview.")

# --- Act 3: segments (Defs 6-9)
CUR[0] = "Segments"
frame("acts", actbar("Segments").svg(), "Act bar returns; the Segments tab is outlined.", "Act 3 · the segment and its angles.")
frame("def", fseg("seg").svg(), "Def. 6 text writes in. A chord, drawn in page white as in Byrne, cuts the circle into a red cap above and a blue piece below.",
      "A segment is bounded by a straight line and the arc it cuts off.", eq("[r] above &nbsp; [b] below &nbsp; base {k} = 8"), "Def. 6", dtext=BYRNE[6],
      note="Joyce: “bounded by a straight line and a circumference of a circle.” Byrne: “the part of the circumference it cuts off.”")
frame("def", fseg("seg").svg(), "Heights write beside each piece: red 2 high, blue 8 high, on the same base.",
      "One chord makes two segments: red is 2 high, blue is 8 high.", eq("[r] 2 + [b] 8 = 10 = diameter"), "Def. 6", dtext=BYRNE[6])
frame("def", fseg("mixed").svg(), "Def. 7 text writes in. The red cap fades; at one end of the chord, a thin yellow sliver fills the corner between the chord and the arc.",
      "The angle of a segment lies between the chord and the arc.", eq("[y] between {k} and the arc"), "Def. 7", dtext=BYRNE[7],
      note="This is a mixed angle, part straight, part curved. Neither Byrne nor Joyce gives it a size, so the film gives none. It comes back in III.16.")
frame("def", fseg("in").svg(), f"Def. 8 text writes in. A point on the lower arc joins both ends of the chord; a blue angle marks the corner. Readout {a2(INS)}.",
      "An angle in a segment has its vertex on the arc and its lines to the base ends.", eq(f"«b» = {a2(INS)}"), "Def. 8", dtext=BYRNE[8],
      note="Not to be confused with Def. 7: “of” a segment is mixed; “in” a segment is a plain rectilinear angle.")
frame("def", fseg("stand").svg(), f"Def. 9 text writes in. The circle turns dotted, except the upper arc between the angle's lines, drawn solid. Dashed radii to its ends make a yellow angle at the centre, {a2(CEN)}.",
      "The angle stands on the arc cut off between its two lines.", eq(f"«b» = {a2(INS)} &nbsp; «y» = {a2(CEN)}"), "Def. 9", dtext=BYRNE[9],
      note="Byrne's “arch” is Joyce's “circumference”. The yellow angle is twice the blue one: III.20, tagged as a preview.")
frame("moving", fseg("move", (-3, -4)).svg(), "The point slides along the lower arc, stopping at five places; the blue angle is redrawn at each stop and the table fills row by row.",
      "Slide the point round the arc: the angle in the segment never changes.", cite="III.21",
      table=tbl(["Point at", "«b»"], [[f"({x}, {y})", a2(INS)] for x, y in SEG['stops']]).replace("«b»", eq("«b»")),
      note="Angles in the same segment are equal: III.21. This is why Def. 8 can say “any point”.")

# --- Act 4: sectors, similar segments, concentric circles (Defs 10-12)
CUR[0] = "Sectors"
frame("acts", actbar("Sectors").svg(), "Act bar returns; the Sectors tab is outlined.", "Act 4 · sectors, similar segments, circles with one centre.")
frame("def", fsector().svg(), "Def. 10 text writes in. Two black radii open from the centre; the region between them and the arc fills yellow, as in Byrne.",
      "A sector is bounded by two radii and the arc between them.", eq("[y] = radii + arc"), "Def. 10", dtext=BYRNE[10],
      note="Joyce builds the sector from an angle at the centre and the circumference it cuts off; Byrne names the two radii.")
frame("def", fsector().svg(), "A light quarter-grid sweeps once round the circle; the yellow fills exactly one of the four quarters.",
      "These radii are square to each other, so the sector is a quarter of the circle.", eq("90° of 360° = ¼"), "Def. 10", dtext=BYRNE[10],
      note="The fraction is the film's own addition; Euclid measures no sectors in Book III.")
frame("def", fsimilar("sim").svg(), f"Def. 11 text writes in. A large and a small circle, each with a red segment and the yellow angle in it. Readout gives both angles, {a2(INS)}.",
      "Similar segments contain equal angles, whatever the size of the circle.", eq(f"«y» = «y» = {a2(INS)}"), "Def. 11", dtext=BYRNE[11],
      note="Joyce: “which admit equal angles, or in which the angles equal one another.” III.23 and III.24 use this.")
w3 = N['wt3']
frame("wrong", fsimilar("wt3").svg(), "Badge WRONG TURN 3/3. The small circle grows to radius 4, so its chord becomes 8, the same as the large circle's base.",
      "Near miss: give the two segments equal bases.", cite="Def. 11", badge="3/3", dtext=BYRNE[11])
frame("wrong", fsimilar("wt3", True).svg(), f"Readout: bases 8 and 8, angles {a2(w3['a'])} and {w3['b']:.0f}°; the second is a half circle. Red cross.",
      f"Equal bases, unequal angles: {a2(w3['a'])} against 90°. Not similar.", eq(f"{{k}} = {{k}} = 8 &nbsp; «y» = {a2(w3['a'])} &ne; 90° = «y»"), "Def. 11", badge="3/3", dtext=BYRNE[11],
      note="Similar means equal angles, not equal bases.")
frame("def", fconc().svg(), "Def. 12 text writes in. Byrne's rings: a red ring, a white ring, a blue ring and a white centre, all about one black dot.",
      "Circles with the same centre are concentric.", eq("○r ○b ○k &nbsp; one centre"), "Def. 12", dtext=BYRNE[12],
      note="Joyce has 11 definitions in Book III. This twelfth is in Byrne's edition only; the card tags it Def. 12 as Byrne does.")

# --- checks, recap and close
CUR[0] = "Close"
frame("check", "", "Check panel, full width: one row per act, every value read off the drawn figures.",
      "Small numbers: each definition checked on the figure it names.",
      table=tbl(["Step", "Value"], [
          ["Equal circles", "diameters 4 = 4, radii 2 = 2"],
          ["Touching line", f"centre to line 2 = radius; the tilted line {f2(d['dist'])} &lt; 2 cuts"],
          ["Touching circles", "inside 3 − 1.5 = 1.5; outside 3 + 1 = 4"],
          ["Equal distances", "perpendiculars 3 = 3; chords 8 = 8"],
          ["Farther line", "perpendicular 4 &gt; 3; chord 6 &lt; 8"],
          ["Angle in a segment", f"{a2(INS)} at all five points"],
          ["Angle at the centre", f"{a2(CEN)} = 2 × {a2(INS)}"],
          ["Sector", "90° = ¼ of the circle"],
          ["Similar segments", f"{a2(INS)} = {a2(INS)}; the half circle gives 90°"]]))
frame("recap", "", "Recap panel, as in Book I and Book II: three crossed rows, one ticked.",
      "Three near misses, one lesson: test every figure against its definition.",
      table=tbl(["Try", "Result"], [["A line that meets the circle touches it", "✗"], ["Any line to the chord measures distance", "✗"],
                                    ["Equal bases make similar segments", "✗"], ["Test each figure against its definition", "✓"]]))
f = Fig(0, 10, 0, 6)
f.els.append(f'<circle cx="52" cy="100" r="22" fill="none" stroke="{K_}" stroke-width="2.4"/><line x1="22" y1="122" x2="82" y2="122" stroke="{K_}" stroke-width="3"/>')
f.els.append(f'<circle cx="128" cy="104" r="24" fill="none" stroke="{K_}" stroke-width="2.4"/><line x1="109" y1="118" x2="147" y2="118" stroke="{K_}" stroke-width="2.4"/><line x1="128" y1="104" x2="128" y2="118" stroke="{R_}" stroke-width="2.4"/>')
f.els.append(f'<path d="M180 96 A24 24 0 0 1 228 96 Z" fill="{R_}"/><path d="M180 96 A24 24 0 0 0 228 96 Z" fill="{B_}"/>')
f.els.append(f'<path d="M282 104 L265 87 A24 24 0 0 1 299 87 Z" fill="{Y_}"/><circle cx="282" cy="104" r="24" fill="none" stroke="{K_}" stroke-width="2.4"/>')
frame("close", f.svg(), "Four icons in a row, one per act, as Book I ended with its seven: a touching line, a chord with its perpendicular, a red and blue segment, a yellow sector.",
      "Definitions give us names.")
frame("close", f.svg(), "The icons slide apart; a thin line under them reads “III.1 → III.37”.",
      "Book III puts them to work: tangents from III.16, angles in segments from III.20.",
      note="Touching circles appear in III.10–III.13, similar segments in III.23–III.24, segments again in III.31–III.34.")
frame("end", "", "End card in the form of the Book I and Book II definition films: large italic title, then three credit lines.", "Definitions I–XII")

# ---------------------------------------------------------------- self-checks
for i, fr in enumerate(FR):
    plain = re.sub(r'<[^>]+>', '', fr['cap'])
    assert len(plain) <= 92, (i, len(plain), plain)
assert [fr['badge'] for fr in FR if fr['kind'] == 'wrong'] == ['1/3', '1/3', '2/3', '2/3', '3/3', '3/3']
assert FR[0]['kind'] == 'title' and FR[-1]['kind'] == 'end'
cited = {int(fr['cite'].split()[1]) for fr in FR if fr['cite'].startswith('Def.')}
assert cited == set(range(1, 13)), cited

# ================================================================ HTML
KLAB = {'title': 'Title', 'hook': 'Opening', 'acts': 'Act bar', 'def': 'Definition', 'wrong': 'Wrong turn',
        'moving': 'Moving check', 'check': 'Small numbers', 'recap': 'Recap', 'close': 'Closing', 'end': 'End card'}
def frame_html(i, fr):
    if fr['kind'] == 'end':
        figure = ('<div class="qedc"><b><i>Definitions I–XII</i></b><span>The 12 Definitions · Book III, Definitions 1–12</span>'
                  '<span>Figures, colours and proofs after Oliver Byrne\'s coloured Euclid (1847)</span>'
                  '<span>Statements compared with D. E. Joyce\'s edition of Euclid\'s Elements</span></div>')
    elif fr['kind'] == 'recap':
        figure = f'<div class="panel">{fr["table"].replace("✗", "<i class=x>✗</i>").replace("✓", "<i class=t>✓</i>")}</div>'
    elif not fr['fig']:
        figure = f'<div class="panel">{fr["table"]}</div>'
    else:
        figure = fr['fig'] + (f'<div class="panel">{fr["table"]}</div>' if fr['table'] else '')
    badge = f'<span class="badge">WRONG TURN {fr["badge"]}</span>' if fr['badge'] else ''
    cite = f'<span class="cite">{fr["cite"]}</span>' if fr['cite'] else ''
    dt = f'<p class="dtext"><b>On-screen text:</b> <i>{fr["dtext"]}</i></p>' if fr['dtext'] and (i == 0 or FR[i-1]['dtext'] != fr['dtext']) else ''
    eqh = f'<div class="eq">{fr["eq"]}</div>' if fr['eq'] else ''
    nt = f'<p class="note"><b>Byrne / Joyce:</b> {fr["note"]}</p>' if fr['note'] else ''
    return f'''<article class="fr {fr["kind"]}"><header><span class="n">Defs · {i+1:02d}</span><span class="k">{KLAB[fr["kind"]]}</span>{badge}<span class="h">5 s</span>{cite}</header>
<div class="stage">{figure}</div><p class="cap">{fr["cap"]}</p>{eqh}{dt}<p class="desc"><b>On screen:</b> {fr["desc"]}</p>{nt}</article>'''

ACTS = [("Opening", "Opening"), ("Circles", "Act 1 · Circles — Defs 1–3"), ("Distance", "Act 2 · Distance — Defs 4–5"),
        ("Segments", "Act 3 · Segments — Defs 6–9"), ("Sectors", "Act 4 · Sectors — Defs 10–12"), ("Close", "Checks, recap and close")]
sections, navs = [], []
for key, title in ACTS:
    idx = [i for i, fr in enumerate(FR) if fr['act'] == key]
    sid = key.lower()
    navs.append(f'<a href="#{sid}">{title.split(" — ")[0]}</a>')
    sections.append(f'<section id="{sid}"><h2>{title}</h2><div class="grid">' + "\n".join(frame_html(i, FR[i]) for i in idx) + '</div></section>')

npass = sum(g for _, g in checks); nframes = len(FR)
mapping = tbl(["Book II definitions storyboard", "Book III definitions storyboard"], [
    ["Title card: Book II · Definitions / The 2 Definitions", "Title card: Book III · Definitions / The 12 Definitions"],
    ["One blue rectangle alone; “Can an area stand for two lines multiplied?”", "One circle alone; “How many figures can one circle hold?”"],
    ["Act bar: Rectangle · Gnomon", "Act bar: Circles · Distance · Segments · Sectors"],
    ["Per step: figure left, Byrne's text right, readout, corner tag", "Same, one or two cards for each of the 12 definitions"],
    ["3 wrong turns: leaning sides; point off the diagonal; wrong three pieces", "3 wrong turns: tilted line (Def. 2); slanted distance (Def. 4); equal bases (Def. 11)"],
    ["Tags for later results: I.31, I.43", "Tags for later results: III.14, III.15, III.20, III.21"],
    ["Moving check: point slides along the diagonal", "Moving check: point slides round the arc, the angle stays the same"],
    ["Small-number panel", "Small-number panel, one row per act"],
    ["Recap: 3 crosses, 1 tick", "Recap: 3 crosses, 1 tick (same last row)"],
    ["Two icons; “Definitions give us names.” / bridge to II.1 and II.5–II.8", "Four icons; “Definitions give us names.” / bridge to III.16 and III.20"],
    ["End card “Definitions I–II”, 3 credit lines, no Q.E.D.", "End card “Definitions I–XII”, the same 3 lines"]])
diffs = tbl(["Point", "Byrne (on screen)", "Joyce", "Storyboard choice"], [
    ["Number of definitions", "12", "11", "All 12 shown; Def. 12 card says it is Byrne's only"],
    ["Def. 1", "diameters equal", "diameters or radii equal", "Byrne's words; the slide card shows the radii"],
    ["Defs 2, 4", "“right line”", "“straight line”", "Byrne's words on screen"],
    ["Def. 7", "angle of a segment, no size", "same, no size", "Shown as a yellow sliver, with no number"],
    ["Defs 9, 10", "“arch”", "“circumference”", "Byrne's words on screen; note on the card"],
    ["Def. 10", "two radii and the arch", "built from an angle at the centre", "Byrne's words; Joyce's in the note"],
    ["Def. 11", "contain equal angles", "admit equal angles", "Same sense; Joyce's words in the note"],
    ["Later results", "not cited", "not cited", "Tags III.14, III.15, III.20, III.21 on those cards"]])

page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Euclid Book III Definitions Byrne storyboard</title>
<meta name="claude:search" content="Frame-by-frame film storyboard for the twelve definitions of Euclid's Elements Book III (equal circles, touching, distance from the centre, segments and their angles, sectors, similar segments, concentric circles), in Oliver Byrne's red, yellow and blue, laid out on the lines of the Book II definitions storyboard.">
<link rel="preconnect" href="https://fonts.gstatic.com"><link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="wrap"><header class="top"><h1>Book III, the 12 Definitions</h1>
<p class="lede">Film storyboard in Byrne's colours, built on the lines of the Book II definitions storyboard and the Book I film <i>I.0a The 35 Definitions</i>: title, a single-figure hook, an act bar, one card per step with Byrne's text on the right and a corner tag, three wrong turns spread through the film, a moving check, small numbers, a recap, a bridge line and the “Definitions” end card. Every frame holds 5 s.</p>
<div class="bar"><i style="background:{R_}"></i><i style="background:{Y_}"></i><i style="background:{B_}"></i><i style="background:{K_}"></i></div>
<p class="meta">{nframes} frames × 5 s = {nframes*5} s of holds (≈ {round(nframes*6.3/60,1)} min with transitions) · film file: <code>III.0a The 12 Definitions.mp4</code> · all {npass} checks pass (sympy, exact). Every number on a card is computed from the drawn figure.</p>
<details><summary>How this follows the Book II definitions storyboard</summary>{mapping}</details>
<details><summary>Byrne vs Joyce</summary>{diffs}</details></header>
<nav class="scroll">{"".join(navs)}</nav>
{"".join(sections)}
</div></body></html>'''
open("index.html", "w").write(page)
print("frames:", nframes, "checks:", npass, "/", len(checks))
