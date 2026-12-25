"""Byrne storyboard for Euclid Book V, Definitions I-IV and Axioms I-III, on the lines of the Book III definitions
storyboard; helpers and page style copied from there. Every number comes from verify.py."""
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
 'Def. I': "A less magnitude is said to be an aliquot part or submultiple of a greater magnitude, when the less measures the greater; that is, when the less is contained a certain number of times exactly in the greater.",
 'Def. II': "A greater magnitude is said to be a multiple of a less, when the greater is measured by the less; that is, when the greater contains the less a certain number of times exactly.",
 'Def. III': "Ratio is the relation which one quantity bears to another of the same kind, with respect to magnitude.",
 'Def. IV': "Magnitudes are said to have a ratio to one another, when they are of the same kind, and the one which is not the greater can be multiplied so as to exceed the other.",
 'Ax. I': "Equimultiples or equisubmultiples of the same, or of equal magnitudes, are equal.",
 'Ax. II': "A multiple of a greater magnitude is greater than the same multiple of a less.",
 'Ax. III': "That magnitude, of which a multiple is greater than the same multiple of another, is greater than the other.",
}
A_, B__ = f'<b style="color:{R_}">A</b>', f'<b style="color:{B_}">B</b>'
def ab(s): return s.replace('A', '\0').replace('B', B__).replace('\0', A_)
def ds(cap, desc, k, fig, e="", note="", cross=0, **kw):
    frame("def", fig, desc, cap, e, k, note, dtext=BYRNE[k], **kw)
def wt(n, cap, desc, k, fig, e="", note=""):
    frame("wrong", fig, desc, cap, e, k, note, dtext=BYRNE[k], badge=f"{n}/3")

# ---------------------------------------------------------------- figures: tiled bars
X0, WID = 34, 262
def bars(rows, top, h=26, cross=False, guide=(), extra=None, H=230):
    """rows: (y, length of one copy, copies, colour, label, options). top = longest length, sets one scale for the figure."""
    f = Fig(0, 1, 0, 1, H=H); u = WID/top
    for y, L, n, c, lab, *o in rows:
        o = o[0] if o else {}
        for i in range(n):
            ghost = i in o.get('ghost', ())
            st = f'fill="none" stroke="{COL[c]}" stroke-width="1.8" stroke-dasharray="5 4"' if ghost else f'fill="{COL[c]}" stroke="{BG}" stroke-width="{o.get("sw",2)}"'
            f.els.append(f'<rect x="{X0+i*L*u:.1f}" y="{y}" width="{L*u:.1f}" height="{o.get("h",h)}" {st}/>')
        if lab: f.els.append(f'<text x="{X0-6}" y="{y+o.get("h",h)/2+5}" text-anchor="end" class="ft">{lab}</text>')
    for v, y1, y2 in guide:
        x = X0+v*u; f.els.append(f'<line x1="{x:.1f}" y1="{y1}" x2="{x:.1f}" y2="{y2}" stroke="{K_}" stroke-width="1.6" stroke-dasharray="3 3"/>')
    if extra: extra(f, u)
    if cross: f.cross()
    return f.svg()
def gapbox(a, b, y, h=26):
    def g(f, u): f.els.append(f'<rect x="{X0+a*u:.1f}" y="{y}" width="{(b-a)*u:.1f}" height="{h}" fill="{Y_}"/>')
    return g
def many(*fs):
    def g(f, u):
        for q in fs: q(f, u)
    return g
def brace(a, b, y, t):
    def g(f, u):
        x1, x2 = X0+a*u, X0+b*u
        f.els.append(f'<path d="M{x1:.1f} {y-5} V{y} H{x2:.1f} V{y-5}" fill="none" stroke="{K_}" stroke-width="1.4"/><text x="{(x1+x2)/2:.1f}" y="{y+16}" text-anchor="middle" class="ft">{t}</text>')
    return g
def rect(f, x, y, w, h, c, extra=''): f.els.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{COL[c]}" stroke="{BG}" stroke-width="2" {extra}/>')
def sector(f, cx, cy, r, a0, a1, c):
    p = [(cx, cy)] + [(cx+r*math.cos(math.radians(a0+(a1-a0)*i/20)), cy-r*math.sin(math.radians(a0+(a1-a0)*i/20))) for i in range(21)]
    f.els.append('<polygon points="' + " ".join(f"{x:.1f},{y:.1f}" for x, y in p) + f'" fill="{COL[c]}" stroke="{BG}" stroke-width="2"/>')
def txt(f, x, y, t, cls="ft"): f.els.append(f'<text x="{x}" y="{y}" text-anchor="middle" class="{cls}">{t}</text>')

TABS = ["Parts", "Ratio", "Axioms"]
def actbar(active=None):
    f = Fig(0, 1, 0, 1)
    for i, name in enumerate(TABS):
        x, w = 25+i*92, 86; sw, col = (2.2, K_) if name == active else (1, RULE)
        f.els.append(f'<rect x="{x}" y="98" width="{w}" height="32" rx="3" fill="none" stroke="{col}" stroke-width="{sw}"/>')
        txt(f, x+w/2, 119, name)
    for i, t in enumerate(["Defs I–II", "Defs III–IV", "Axioms I–III"]): txt(f, 68+i*92, 150, t, "lt")
    return f.svg()

def fkinds():                                   # squares in a rectangle, angles in a right angle
    f = Fig(0, 1, 0, 1)
    rect(f, 20, 40, 38, 38, 'r')
    for i in range(3): rect(f, 20+i*38, 120, 38, 38, 'b')
    txt(f, 77, 186, "3 squares fill the area")
    sector(f, 200, 78, 62, 0, 30, 'r')
    for i in range(3): sector(f, 200, 164, 74, 30*i, 30*i+30, 'b')
    txt(f, 238, 186, "3 × 30° = 90°")
    return f.svg()
def fsame():
    f = Fig(0, 1, 0, 1)
    rect(f, 20, 62, 44, 10, 'r'); rect(f, 20, 118, 66, 10, 'b'); txt(f, 53, 186, "line, line")
    rect(f, 128, 50, 30, 30, 'r'); rect(f, 128, 104, 46, 46, 'b'); txt(f, 151, 186, "area, area")
    sector(f, 226, 80, 50, 0, 30, 'r'); sector(f, 226, 152, 56, 0, 60, 'b'); txt(f, 256, 186, "angle, angle")
    return f.svg()
def fmixed(n, cross=False):                     # line 3 copied n times against a square of side 2; scale 21 px
    f = Fig(0, 1, 0, 1); u = 21
    rect(f, 34, 116, 2*u, 2*u, 'b'); txt(f, 126, 142, "area 4")
    for i in range(n):
        x = 34+i*3*u
        f.els.append(f'<line x1="{x+1}" y1="70" x2="{x+3*u-1}" y2="70" stroke="{R_}" stroke-width="3.4"/>')
    txt(f, 34+n*3*u/2, 54, f"length {3*n}")
    if cross: f.cross()
    return f.svg()
def fdiag(stage):
    f = Fig(0, 1, 0, 1); s = 74; x, y = 28, 66
    f.els.append(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="none" stroke="{MUTED}" stroke-width="1.4"/>')
    f.els.append(f'<line x1="{x}" y1="{y+s}" x2="{x+s}" y2="{y+s}" stroke="{R_}" stroke-width="5"/><line x1="{x}" y1="{y+s}" x2="{x+s}" y2="{y}" stroke="{B_}" stroke-width="5"/>')
    d = s*N['diag']/2
    for i in range(stage): rect(f, 142+i*s, 76, s, 22, 'r')
    rect(f, 142, 112, round(d, 1), 22, 'b')
    f.els.append(f'<line x1="{142+d:.1f}" y1="68" x2="{142+d:.1f}" y2="142" stroke="{K_}" stroke-width="1.6" stroke-dasharray="3 3"/>')
    txt(f, 65, 162, "side and diagonal")
    return f.svg()

# ================================================================ frames
CUR[0] = "Opening"
f = Fig(0, 1, 0, 1); txt(f, 160, 84, "Book V · Definitions and Axioms", "lt"); txt(f, 160, 118, "4 Definitions, 3 Axioms", "tt")
frame("title", f.svg(), "Title card on page white: small “Book V · Definitions and Axioms” above, large “4 Definitions, 3 Axioms”, italic subtitle below. Same layout as the Book III card.",
      "Before a single proof, Book V says how magnitudes are compared.")
frame("hook", bars([(100, 2, 1, 'r', '')], 6), "One red bar, alone on the page, as the circle opened Book III. It stands for any magnitude: a line, an area, an angle.",
      "Books I to IV drew figures. Book V needs only magnitudes.")
frame("hook", bars([(74, 2, 1, 'r', ''), (120, 6, 1, 'b', '')], 6), "A longer blue bar slides in under the red one, left ends level. Red is A and blue is B for the whole film.",
      "How do you compare two magnitudes without dividing them?")
frame("acts", actbar(), "The act bar fades in: three tabs, Parts, Ratio, Axioms. The two bars shrink to a small icon beside it.",
      "Lay copies end to end, and look. That is the whole method.")

CUR[0] = "Parts"
frame("acts", actbar("Parts"), "The act bar comes to the centre; the Parts tab is outlined in black.", "Act 1 · parts and multiples.")
ds("Red is less than blue. Does red measure blue?", "Def. I text writes in, right column, italic. A red bar of length 2 sits above a blue bar of length 6.", 'Def. I',
   bars([(74, 2, 1, 'r', '2'), (120, 6, 1, 'b', '6')], 6), eq("{r} = 2 &nbsp; {b} = 6"),
   "Joyce: “a part of a magnitude”. Byrne adds “aliquot” and “submultiple” and spells out what measuring means.")
ds("Three copies of red fill blue exactly, so red is an aliquot part of blue.", "The red bar is copied twice more, each copy landing against the last. The third ends level with blue; a dotted line drops through both ends.", 'Def. I',
   bars([(74, 2, 3, 'r', '3×2'), (120, 6, 1, 'b', '6')], 6, guide=[(6, 64, 156)]), eq(ab("3A = B") + " &nbsp; 3 × 2 = 6"))
wt(1, "Near miss: red is smaller than blue, so red must be a part of blue.", "Red frame and badge WRONG TURN 1/3. Red grows from 2 to 4; blue stays at 6. Red still looks like a piece of blue.", 'Def. I',
   bars([(74, 4, 1, 'r', '4'), (120, 6, 1, 'b', '6')], 6), eq("{r} = 4 &lt; 6 = {b}"), "The idea: in everyday speech any smaller piece is a part.")
wt(1, "Test it: one copy falls 2 short of blue, and two copies run 2 over.", "The gap after one copy fills yellow. A second red copy, dashed, is laid down and sticks out past blue by the same amount.", 'Def. I',
   bars([(74, 4, 2, 'r', '2×4', {'ghost': (1,)}), (120, 6, 1, 'b', '6')], 8, guide=[(6, 64, 156)], extra=many(gapbox(4, 6, 82, 10), brace(6, 8, 168, "2 over"))), eq("1 × 4 = 4 &lt; 6 &nbsp; 2 × 4 = 8 &gt; 6"), "The test: lay copies, as Def. I says.")
wt(1, "No number of copies ends level with blue, so red is less but not a part.", "The two attempts stay on screen, one short and one long. Red cross.", 'Def. I',
   bars([(56, 4, 1, 'r', '1×4'), (94, 4, 2, 'r', '2×4'), (140, 6, 1, 'b', '6')], 8, cross=True, guide=[(6, 46, 176)]), eq("4 &lt; 6 &lt; 8"),
   "Why it fails: Def. I asks for “a certain number of times exactly”. Red is two thirds of blue, which Book VII calls “parts”, not “a part”.")
ds("Read it the other way: blue contains red three times, so blue is a multiple of red.", "The first picture returns with blue on top. Blue is scored into three equal pieces, each the size of red.", 'Def. II',
   bars([(74, 2, 3, 'b', '6'), (120, 2, 1, 'r', '2')], 6), eq(ab("B = 3A") + " &nbsp; 6 = 3 × 2"),
   "Defs I and II are one fact seen from its two ends: red is a part of blue exactly when blue is a multiple of red.")
ds("Twice, three times, four times: each row is a multiple of the same red.", "A staircase of red bars grows downwards, one copy longer at each step; the labels 2A, 3A, 4A write beside them.", 'Def. II',
   bars([(48, 2, 1, 'r', 'A'), (86, 2, 2, 'r', '2A'), (124, 2, 3, 'r', '3A'), (162, 2, 4, 'r', '4A')], 8), eq(ab("2A = 4 &nbsp; 3A = 6 &nbsp; 4A = 8")),
   "“3A” always means three copies of A laid together. It is counting, not arithmetic on lengths.")
ds("Areas and angles have parts and multiples too, not only lines.", "Left: a red square, and a blue rectangle made of three such squares. Right: a red angle of 30°, and a blue right angle holding three of them.", 'Def. II',
   fkinds(), eq("[b|b|b] = 3 × [r] &nbsp; 90° = 3 × 30°"), "Joyce draws magnitudes as lines but says they can be plane figures, solids or angles.")

CUR[0] = "Ratio"
frame("acts", actbar("Ratio"), "Act bar returns; the Ratio tab is outlined.", "Act 2 · what a ratio is, and when there is one.")
ds("Ratio is how one magnitude stands to another in size.", "Def. III text writes in. Red 4 and blue 6 lie side by side, left ends level; the film writes A : B beside them and gives no number.", 'Def. III',
   bars([(74, 4, 1, 'r', 'A'), (120, 6, 1, 'b', 'B')], 6), eq(ab("A : B")), "A relation, not a number. Red 4 was no part of blue 6, yet the two have a ratio. Joyce: “a sort of relation in respect of size”.")
ds("The two must be of the same kind: line with line, area with area, angle with angle.", "Three pairs, red over blue: two lines, two squares, two angles.", 'Def. III', fsame(), eq("{r} : {b} &nbsp; [r] : [b] &nbsp; «r» : «b»"))
wt(2, "Near miss: a line of 3 and a square of area 4 must be in the ratio 3 to 4.", "Badge WRONG TURN 2/3. A thin red line of length 3 above a blue square of side 2. The figures 3 and 4 write beside them.", 'Def. III',
   fmixed(1), eq("{r} = 3 &nbsp; [b] = 4"), "The idea: both have a number, so the numbers can be compared.")
wt(2, "Test it: copy the line. It grows longer, but it never covers any of the square.", "Three more copies are laid end to end: 6, 9, 12. The line runs right across the page; the blue square is untouched.", 'Def. III',
   fmixed(4), eq("length 3, 6, 9, 12 &nbsp; area 0, 0, 0, 0"), "The test looks ahead to Def. IV: can copies of one exceed the other?")
wt(2, "A line and an area are not of the same kind, so they have no ratio.", "Line and square stay on screen. The “3 : 4” is struck out. Red cross.", 'Def. III', fmixed(4, True), eq("{r} : [b] &nbsp; ✗"),
   "Why it fails: Def. III says “of the same kind”. Change the unit from 1 to ½ and the 3 becomes 6 but the 4 becomes 16, so “3 to 4” meant nothing.")
ds("Red is much less than blue. Can copies of red pass it?", "Def. IV text writes in. Red 2 above blue 7.", 'Def. IV', bars([(74, 2, 1, 'r', '2'), (120, 7, 1, 'b', '7')], 8), eq("{r} = 2 &nbsp; {b} = 7"))
ds("Three copies fall short; the fourth passes blue. So red and blue have a ratio.", "Copies land one by one. The third stops at 6, short of the dotted line at 7; the fourth crosses it.", 'Def. IV',
   bars([(74, 2, 4, 'r', '4×2'), (120, 7, 1, 'b', '7')], 8, guide=[(7, 64, 156)]), eq("3 × 2 = 6 &lt; 7 &nbsp; 4 × 2 = 8 &gt; 7"),
   "Passing is enough. Red need not land exactly on the end of blue, as it had to in Def. I. Joyce: “can, when multiplied, exceed one another”.")
ds("A square's side never measures its diagonal, yet the two have a ratio.", "A square with its side red and diagonal blue. The two are laid out as bars; one side falls short of the diagonal.", 'Def. IV',
   fdiag(1), eq(f"{{r}} = 2 &nbsp; {{b}} ≈ {f2(N['diag'])}"), f"The diagonal is 2√2 ≈ {f2(N['diag'])} (I.47), and √2 is not a fraction. This is why Book V counts copies in place of dividing. Example added by the film.")
ds("Two sides pass the diagonal. That is all Definition IV asks.", "A second red copy lands and crosses the dotted line at the end of blue.", 'Def. IV', fdiag(2), eq(f"2 × 2 = 4 &gt; {f2(N['diag'])}"))
frame("moving", bars([(64, .5, 15, 'r', '15A', {'sw': 1}), (110, 7, 1, 'b', 'B')], 7.5, guide=[(7, 54, 146)], H=170), "Red shrinks through five stops while blue stays at 7. At each stop the copies are laid again until they pass blue, and the table fills. The figure shows the stop at ½.",
      "However small red becomes, enough copies of it pass blue.", cite="Def. IV", dtext=BYRNE['Def. IV'],
      table=tbl([ab("A"), ab("B"), "Copies needed to pass"], [[str(a), "7", str(n)] for a, n in N['mv']]),
      note="At 1, seven copies only equal blue, so it takes an eighth. Joyce treats Def. IV as an axiom of comparison, first needed in V.8.")

CUR[0] = "Axioms"
frame("acts", actbar("Axioms"), "Act bar returns; the Axioms tab is outlined.", "Act 3 · three things Book V takes for granted.", note="These axioms are in Byrne only. Joyce lists none for Book V and points back to the Common Notions of Book I.")
ds("Red and blue are equal. Copy each the same number of times.", "Axiom I text writes in. A red bar and a blue bar, both 2 long, end level.", 'Ax. I', bars([(74, 2, 1, 'r', 'A'), (120, 2, 1, 'b', 'B')], 8, guide=[(2, 64, 156)]), eq(ab("If A = B,")))
ds("Twice, three times, four times: equal multiples of equals stay equal.", "Red and blue grow together, pair by pair. Every pair ends on its own dotted line.", 'Ax. I',
   bars([(34, 2, 2, 'r', '2A'), (56, 2, 2, 'b', '2B'), (94, 2, 3, 'r', '3A'), (116, 2, 3, 'b', '3B'), (154, 2, 4, 'r', '4A'), (176, 2, 4, 'b', '4B')], 8, h=20,
        guide=[(4, 28, 82), (6, 88, 142), (8, 148, 202)]), eq(ab("2A = 2B &nbsp; 3A = 3B &nbsp; 4A = 4B &nbsp; &amp;c.")))
ds("It works downwards too: halves, thirds and quarters of equals are equal.", "Red and blue are now 6 long. They are cut together into two, then three, then four; the first piece of each stays solid and the rest turn to dashed outlines.", 'Ax. I',
   bars([(34, 3, 2, 'r', '½', {'ghost': (1,)}), (56, 3, 2, 'b', '½', {'ghost': (1,)}), (94, 2, 3, 'r', '⅓', {'ghost': (1, 2)}), (116, 2, 3, 'b', '⅓', {'ghost': (1, 2)}),
         (154, 1.5, 4, 'r', '¼', {'ghost': (1, 2, 3)}), (176, 1.5, 4, 'b', '¼', {'ghost': (1, 2, 3)})], 6, h=20),
   eq(ab("½ of A = ½ of B &nbsp; ⅓ of A = ⅓ of B &nbsp; ¼ of A = ¼ of B")) + "", "“Equisubmultiples” means the same part of each. Here the parts are 3, 2 and 1½.")
ds("Red is greater than blue. Copy each twice.", "Axiom II text writes in. Red 3 and blue 2; then two copies of each. The amount by which red is ahead fills yellow.", 'Ax. II',
   bars([(44, 3, 1, 'r', 'A'), (70, 2, 1, 'b', 'B'), (124, 3, 2, 'r', '2A'), (150, 2, 2, 'b', '2B')], 6, h=22, extra=many(gapbox(2, 3, 70, 22), gapbox(4, 6, 150, 22))), eq(ab("A &gt; B &nbsp; so 2A &gt; 2B")))
ds("Red stays ahead, and its lead grows with every copy: 1, 2, 3, 4.", "The rows run on to three and four copies. The yellow leads line up as a growing staircase.", 'Ax. II',
   bars([(22, 3, 1, 'r', 'A'), (42, 2, 1, 'b', 'B'), (72, 3, 2, 'r', '2A'), (92, 2, 2, 'b', '2B'), (122, 3, 3, 'r', '3A'), (142, 2, 3, 'b', '3B'), (172, 3, 4, 'r', '4A'), (192, 2, 4, 'b', '4B')], 12, h=18,
        extra=many(*[gapbox(2*n, 3*n, 42+50*(n-1), 18) for n in (1, 2, 3, 4)])), eq(ab("2A &gt; 2B &nbsp; 3A &gt; 3B &nbsp; 4A &gt; 4B &nbsp; &amp;c.")), "The growing lead is the film's own addition; the axiom says only “greater”.")
wt(3, "Near miss: red is greater, so any multiple of red beats any multiple of blue.", "Badge WRONG TURN 3/3. Red 3 and blue 2 stand alone again.", 'Ax. II',
   bars([(74, 3, 1, 'r', 'A'), (120, 2, 1, 'b', 'B')], 8), eq(ab("A &gt; B")), "The idea drops one word from the axiom: “same”.")
wt(3, "Test it: take two of red, but four of blue.", "Two red copies land, reaching 6. Four blue copies land one by one, reaching 8.", 'Ax. II',
   bars([(74, 3, 2, 'r', '2A'), (120, 2, 4, 'b', '4B')], 8), eq(ab("2A = 6 &nbsp; 4B = 8")))
wt(3, "Now blue is ahead, 8 against 6. The axiom needs the same number of each.", "The yellow gap opens on the red row this time. Red cross.", 'Ax. II',
   bars([(74, 3, 2, 'r', '2A'), (120, 2, 4, 'b', '4B')], 8, cross=True, extra=gapbox(6, 8, 74)), eq(ab("2A &lt; 4B, &nbsp; though A &gt; B")),
   "Why it fails: Axiom II says “the same multiple”. Comparing different multiples is a separate tool, and the idea of same ratio is later built on it.")
ds("Now start from the multiples: three reds are greater than three blues.", "Axiom III text writes in. Three red copies and three blue copies; the lead is yellow. The single bars are not shown yet.", 'Ax. III',
   bars([(74, 3, 3, 'r', '3A'), (120, 2, 3, 'b', '3B')], 9, extra=gapbox(6, 9, 120)), eq(ab("Let 3A &gt; 3B")))
ds("Then one red is greater than one blue: Axiom II, read backwards.", "Two copies in each row fade to dashed outlines, leaving one red and one blue. A dotted line marks the end of blue.", 'Ax. III',
   bars([(74, 3, 3, 'r', 'A', {'ghost': (1, 2)}), (120, 2, 3, 'b', 'B', {'ghost': (1, 2)})], 9, guide=[(2, 64, 156)]), eq(ab("then A &gt; B")))
ds("Red cannot equal blue, by Axiom I, or be less, by Axiom II. So it is greater.", "The two other cases play quickly and are crossed out: equal bars give equal rows; a shorter red gives a shorter red row.", 'Ax. III',
   bars([(44, 2, 3, 'r', '3A'), (70, 2, 3, 'b', '3B'), (130, 1.5, 3, 'r', '3A'), (156, 2, 3, 'b', '3B')], 7, h=22, guide=[(6, 36, 100)], extra=many(
        lambda f, u: [f.els.append(f'<g stroke="{R_}" stroke-width="4" stroke-linecap="round"><line x1="281" y1="{y-8}" x2="297" y2="{y+8}"/><line x1="297" y1="{y-8}" x2="281" y2="{y+8}"/></g>') for y in (68, 154)])),
   eq(ab("if A = B, 3A = 3B ✗ &nbsp; if A &lt; B, 3A &lt; 3B ✗")), "Byrne gives no reason, since it is an axiom. This frame is the film's own addition: Axiom III follows from the other two.")
ds("Any number of copies will do, as long as it is the same number.", "The tiles lose their count: each row breaks in the middle with three dots, and the labels change from 3A and 3B to mA and mB.", 'Ax. III',
   bars([(74, 3, 3, 'r', 'mA'), (120, 2, 3, 'b', 'mB')], 9, extra=lambda f, u: [f.els.append(f'<rect x="{X0+a*u:.1f}" y="{y}" width="{w*u:.1f}" height="28" fill="{BG}"/><text x="{X0+(a+w/2)*u:.1f}" y="{y+17}" text-anchor="middle" class="tt">…</text>') for a, w, y in ((3.6, 1.8, 73), (2.4, 1.2, 119))]),
   eq(ab("let mA &gt; mB, &nbsp; then A &gt; B")), "Byrne's own last line. From here on, m stands for any whole number.")

CUR[0] = "Close"
frame("check", "", "Check panel, full width: one row per definition and axiom, every value read off the drawn bars.", "Small numbers: each definition and axiom checked on its own bars.",
      table=tbl(["Step", "Value"], [["Def. I, part", "3 × 2 = 6; but 4 &lt; 6 &lt; 2 × 4"], ["Def. II, multiple", "6 = 3 × 2; 90° = 3 × 30°"], ["Def. III, same kind", "4 copies of a line still have area 0"],
        ["Def. IV, a ratio", f"4 × 2 = 8 &gt; 7; 2 × 2 = 4 &gt; {f2(N['diag'])}"], ["Ax. I", "4 × 2 = 4 × 2; ⅓ of 6 = 2 in both"], ["Ax. II", "3 × 3 = 9 &gt; 6 = 3 × 2"], ["Ax. III", "9 &gt; 6, so 3 &gt; 2"]]))
frame("recap", "", "Recap panel, as in Books I to III: three crossed rows, one ticked.", "Three near misses, one lesson: lay out the copies and look.",
      table=tbl(["Try", "Result"], [["Anything smaller is a part", "✗"], ["Any two numbers make a ratio", "✗"], ["Any multiple of the greater is greater", "✗"], ["Same kind, same count, then compare", "✓"]]))
f = Fig(0, 1, 0, 1)
for i in range(3): rect(f, 28+i*22, 84, 22, 14, 'r')
rect(f, 28, 104, 66, 14, 'b')
for i in range(4): rect(f, 124+i*20, 84, 20, 14, 'r')
rect(f, 124, 104, 70, 14, 'b')
for i in range(2): rect(f, 226+i*33, 84, 33, 14, 'r'); rect(f, 226+i*22, 104, 22, 14, 'b')
rect(f, 270, 104, 22, 14, 'y')
for x, t in ((61, "Parts"), (162, "Ratio"), (259, "Axioms")): txt(f, x, 142, t, "lt")
frame("close", f.svg(), "Three icons in a row, one per act: copies that fit, copies that pass, copies that stay ahead.", "Definitions give us names; axioms give us somewhere to start.")
frame("close", f.svg(), "The icons slide apart; a thin line under them reads “V.1 → V.25”.", "The other definitions wait until Book V first needs them.",
      note="Byrne's closing line on the page: “The other definitions will be given throughout the book where their aid is first required.” Joyce lists all 18 at the start.")
frame("end", "", "End card in the form of the earlier definitions films: large italic title, then three credit lines.", "Definitions I–IV, Axioms I–III")

# ---------------------------------------------------------------- self-checks
for i, fr in enumerate(FR):
    plain = re.sub(r'<[^>]+>', '', fr['cap']); assert len(plain) <= 92, (i, len(plain), plain)
assert [fr['badge'] for fr in FR if fr['kind'] == 'wrong'] == [f'{k}/3' for k in (1, 2, 3) for _ in range(3)]
assert FR[0]['kind'] == 'title' and FR[-1]['kind'] == 'end'
assert {fr['cite'] for fr in FR if fr['cite']} == set(BYRNE)

# ================================================================ HTML
KLAB = {'title': 'Title', 'hook': 'Opening', 'acts': 'Act bar', 'def': 'Definition', 'wrong': 'Wrong turn',
        'moving': 'Moving check', 'check': 'Small numbers', 'recap': 'Recap', 'close': 'Closing', 'end': 'End card'}
WSTEP = ["the idea", "the test", "why it fails"]
def frame_html(i, fr):
    if fr['kind'] == 'end':
        figure = ('<div class="qedc"><b><i>Definitions I–IV, Axioms I–III</i></b><span>4 Definitions, 3 Axioms · Book V, Definitions 1–4 and Axioms 1–3</span>'
                  '<span>Figures, colours and proofs after Oliver Byrne\'s coloured Euclid (1847)</span>'
                  '<span>Statements compared with D. E. Joyce\'s edition of Euclid\'s Elements</span></div>')
    elif not fr['fig']: figure = f'<div class="panel">{fr["table"]}</div>'
    else: figure = fr['fig'] + (f'<div class="panel">{fr["table"]}</div>' if fr['table'] else '')
    mark = lambda s: s.replace("✗", "<i class=x>✗</i>").replace("✓", "<i class=t>✓</i>")
    lab = KLAB[fr['kind']]
    if fr['kind'] == 'def' and fr['cite'].startswith('Ax'): lab = 'Axiom'
    step = ''
    if fr['badge']:
        k = sum(1 for g in FR[:i] if g['badge'] == fr['badge']); step = f'<span class="badge">WRONG TURN {fr["badge"]}</span><span>{WSTEP[k]}</span>'; lab = ''
    cite = f'<span class="cite">{fr["cite"]}</span>' if fr['cite'] else ''
    dt = f'<p class="dtext"><b>On-screen text:</b> <i>{fr["dtext"]}</i></p>' if fr['dtext'] and (i == 0 or FR[i-1]['dtext'] != fr['dtext']) else ''
    eqh = f'<div class="eq">{mark(fr["eq"])}</div>' if fr['eq'] else ''
    nt = f'<p class="note"><b>Note:</b> {fr["note"]}</p>' if fr['note'] else ''
    return f'''<article class="fr {fr["kind"]}"><header><span class="n">V.0 · {i+1:02d}</span><span class="k">{lab}</span>{step}<span class="h">5 s</span>{cite}</header>
<div class="stage">{mark(figure)}</div><p class="cap">{fr["cap"]}</p>{eqh}{dt}<p class="desc"><b>On screen:</b> {fr["desc"]}</p>{nt}</article>'''

ACTS = [("Opening", "Opening"), ("Parts", "Act 1 · Parts and multiples: Defs I–II"), ("Ratio", "Act 2 · Ratio: Defs III–IV"), ("Axioms", "Act 3 · Axioms I–III"), ("Close", "Checks, recap and close")]
sections, navs = [], []
for key, title in ACTS:
    idx = [i for i, fr in enumerate(FR) if fr['act'] == key]; sid = key.lower()
    navs.append(f'<a href="#{sid}">{title.split(":")[0]}</a>')
    sections.append(f'<section id="{sid}"><h2>{title}</h2><div class="grid">' + "\n".join(frame_html(i, FR[i]) for i in idx) + '</div></section>')
npass = sum(g for _, g in checks); nframes = len(FR)
diffs = tbl(["Point", "Byrne (on screen)", "Joyce", "Storyboard choice"], [
    ["Definitions at the start", "4; the rest come where they are needed", "all 18", "Byrne's 4, with his closing line near the end"],
    ["Axioms", "3", "none listed; Common Notions of Book I", "All 3 shown; the act card says they are Byrne's"],
    ["Def. I", "“aliquot part or submultiple”", "“a part”", "Byrne's words; “aliquot part” in the caption"],
    ["Def. III", "“relation … with respect to magnitude”", "“a sort of relation in respect of size”", "Byrne's words; shown as A : B with no number"],
    ["Def. IV", "says “of the same kind” and “the one which is not the greater”", "“can, when multiplied, exceed one another”", "Byrne's words; Joyce's in the note"]])
changes = tbl(["Point", "Book III definitions", "This storyboard"], [
    ["Wrong turns", "2 frames each", "3 frames each: the idea, the test, why it fails (your III.2 rule)"],
    ["Figures", "circles and chords", "tiled bars, so that every comparison is copies laid end to end"],
    ["Colour", "one colour, one length", "red is always A, blue is always B, yellow is the gap between them"],
    ["Letters", "none", "A and B appear in the readouts and row labels, because Byrne prints them in the axioms; captions say red and blue"],
    ["Acts", "4", "3: Parts, Ratio, Axioms"]])
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Euclid Book V Definitions and Axioms Byrne storyboard</title>
<meta name="claude:search" content="Frame-by-frame film storyboard for the four definitions and three axioms that open Euclid's Elements Book V in Oliver Byrne's edition (part, multiple, ratio, having a ratio, equal multiples, greater multiples). Red and blue tiled bars on cream, one card per five-second frame, with wrong turns, a moving check and small-number checks.">
<link rel="preconnect" href="https://fonts.gstatic.com"><link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="wrap"><header class="top"><h1>Book V, the 4 Definitions and 3 Axioms</h1>
<p class="lede">Film storyboard in Byrne's colours, on the lines of the Book III definitions storyboard. Every idea is shown one way: lay copies end to end and compare the ends. Red is always A, blue is always B, and yellow is the gap between them.</p>
<div class="bar"><i style="background:{R_}"></i><i style="background:{Y_}"></i><i style="background:{B_}"></i><i style="background:{K_}"></i></div>
<p class="meta">{nframes} frames × 5 s = {nframes*5} s of holds (about {round(nframes*6.3/60,1)} min with transitions) · film file: <code>V.0a The 4 Definitions and 3 Axioms.mp4</code> · all {npass} number checks pass (sympy, exact)</p>
<details><summary>What changes from the Book III definitions storyboard</summary>{changes}</details>
<details><summary>Byrne and Joyce compared</summary>{diffs}</details></header>
<nav class="scroll">{"".join(navs)}</nav>
{"".join(sections)}
</div></body></html>'''
open("index.html", "w").write(page)
print("frames:", nframes, "checks:", npass, "/", len(checks))
