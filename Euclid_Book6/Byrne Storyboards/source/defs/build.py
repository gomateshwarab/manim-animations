"""Build the Byrne storyboard for Euclid Book VI, Definitions 1-4, on the lines of the Book III definitions
storyboard (Euclid_Book3/Byrne Storyboards/source/defs). Helpers and page style are copied from there;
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
nav a{{flex:none;color:var(--ink);text-decoration:none;padding:8px 12px;border:1px solid var(--rule);font-size:15px;min-height:44px;display:inline-flex;align-items:center}}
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
 1: "Rectilinear figures are said to be similar, when they have their several angles equal, each to each, and the sides about the equal angles proportional.",
 2: "Two sides of one figure are said to be reciprocally proportional to two sides of another figure when one of the sides of the first is to the second, as the remaining side of the second is to the remaining side of the first.",
 3: "A straight line is said to be cut in extreme and mean ratio, when the whole is to the greater segment, as the greater segment is to the less.",
 4: "The altitude of any figure is the straight line drawn from its vertex perpendicular to its base, or the base produced.",
}
TABS = ["Similar", "Reciprocal", "Mean ratio", "Altitude"]
def actbar(active=None):
    f = Fig(0, 10, 0, 6)
    for i, name in enumerate(TABS):
        x, w = 8 + i*77, 73
        sw, col = (2.2, K_) if name == active else (1, RULE)
        f.els.append(f'<rect x="{x}" y="98" width="{w}" height="32" rx="3" fill="none" stroke="{col}" stroke-width="{sw}"/>')
        f.els.append(f'<text x="{x+w/2}" y="119" text-anchor="middle" class="ft">{name}</text>')
    f.els.append('<text x="160" y="152" text-anchor="middle" class="lt">Def. 1 · Def. 2 · Def. 3 · Def. 4</text>')
    return f

# ---------------------------------------------------------------- figures
def num(f, p, t, c=None, dx=0, dy=0, sz=15):
    x, y = f.P(p); f.els.append(f'<text x="{x+dx:.1f}" y="{y+dy+5:.1f}" text-anchor="middle" style="font:{sz}px Georgia,serif;fill:{c or INK}">{t}</text>')
def outline(f, P, c='k', w=3.2, st=''):
    for i in range(len(P)): f.seg(P[i], P[(i+1) % len(P)], c, st, w)
def sh(P, dx, dy=0, k=1): return [(k*x+dx, k*y+dy) for x, y in P]
def mark(f, P, i, r, c): f.wedge(P[i], P[i-1], P[(i+1) % len(P)], r, c)
def mid(p, q): return ((p[0]+q[0])/2, (p[1]+q[1])/2)
def sq(f, v, sx, sy, s, c='k'):
    f.seg((v[0]+sx*s, v[1]), (v[0]+sx*s, v[1]+sy*s), c, '', 1.6); f.seg((v[0], v[1]+sy*s), (v[0]+sx*s, v[1]+sy*s), c, '', 1.6)

TRI, PAR = [(0, 0), (6, 0), (3, 4)], [(0, 0), (4, 0), (7, 4), (3, 4)]
def ftri(mode="plain", dim=None, one=False):
    f = Fig(-.6, 21, -1.2, 9) if not one else Fig(-5, 11, -3.5, 7.5)
    pairs = [(TRI, 1, '')] if one else [(TRI, 1, ''), (sh(TRI, 8, 0, 2), 2, '-')]
    if dim: f.group(dim)
    for P, k, st in pairs:
        f.poly(P, 'b', .22 if mode == "sides" else 1)
        if mode == "angles":
            for i, c in ((0, 'y'), (1, 'y'), (2, 'r')): mark(f, P, i, 1.15*k, c)
        if mode == "sides":
            f.seg(P[0], P[1], 'k', st, 4); f.seg(P[0], P[2], 'r', st, 4); mark(f, P, 0, 1*k, 'y')
            num(f, mid(P[0], P[1]), 6*k, dy=14); num(f, mid(P[0], P[2]), 5*k, R_, dx=-14, dy=-6)
    if dim: f.end()
    return f
def fpar(mode="plain"):
    f = Fig(-1, 24, -1.6, 9.2)
    for P, k, st in ((PAR, 1, ''), (sh(PAR, 9, 0, 2), 2, '-')):
        f.poly(P, 'r')
        if mode == "sides":
            mark(f, P, 0, 1.2*k, 'y')
            f.seg(P[0], P[1], 'k', st, 4); f.seg(P[0], P[3], 'b', st, 4)
            num(f, mid(P[0], P[1]), 4*k, dy=14); num(f, mid(P[0], P[3]), 5*k, B_, dx=-14, dy=-6)
    return f
def fwt1(stage):
    if stage < 4:
        f = Fig(-1, 15, -1.6, 5.4)
        A, B = [(0, 0), (4, 0), (4, 4), (0, 4)], [(6, 0), (14, 0), (14, 4), (6, 4)]
        S = (4, 4, 8, 4)
    else:
        f = Fig(-1, 16, -1.6, 6)
        A, B = [(0, 0), (5, 0), (5, 5), (0, 5)], [(7, 0), (12, 0), (15, 4), (10, 4)]
        S = (5, 5, 5, 5)
    for i in range(4): mark(f, A, i, .9, 'y'); mark(f, B, i, .9, 'y' if stage < 4 or i % 2 == 0 else 'r')
    if stage == 4:
        f.els = f.els[:0]
        for i in range(4): mark(f, A, i, .9, 'y'); mark(f, B, i, .9, 'b' if i % 2 == 0 else 'r')
    outline(f, A); outline(f, B)
    if stage >= 2:
        num(f, mid(A[0], A[1]), S[0], dy=14); num(f, mid(A[0], A[3]), S[1], dx=-10)
        num(f, mid(B[0], B[1]), S[2], dy=14); num(f, mid(B[0], B[3]), S[3], dx=-11, dy=-2 if stage < 4 else -5)
    if stage >= 3: f.cross()
    return f

def rect(f, x, y, w, h, cw, ch, fill, st='', nums=True, op=.25):
    P = [(x, y), (x+w, y), (x+w, y+h), (x, y+h)]
    f.poly(P, fill, op); f.seg(P[2], P[3], 'k', '', 1.2); f.seg(P[1], P[2], 'k', '', 1.2)
    f.seg(P[0], P[1], cw, st, 4.6); f.seg(P[0], P[3], ch, st, 4.6)
    if nums:
        t = lambda c: {'y': YT, 'k': INK}.get(c, COL[c])
        num(f, mid(P[0], P[1]), w, t(cw), dy=14); num(f, mid(P[0], P[3]), h, t(ch), dx=-12)
def frec(mode="def"):
    f = Fig(-1, 13, -2.4, 5)
    rect(f, 0, 0, 6, 2, 'r', 'y', 'p', op=.8); rect(f, 8, 0, 4, 3, 'b', 'k', 'p', op=.8)
    if mode == "grid":
        for (x0, w, h) in ((0, 6, 2), (8, 4, 3)):
            for i in range(1, w): f.seg((x0+i, 0), (x0+i, h), 'k', '', .9)
            for j in range(1, h): f.seg((x0, j), (x0+w, j), 'k', '', .9)
    return f
def fwt2(stage):
    f = Fig(-1, 13, -2.4, 6.4)
    rect(f, 0, 0, 6, 2, 'r', 'y', 'p', op=.8)
    rect(f, 8, 0, 3, 1, 'b', 'k', 'p', op=.8)
    if stage == 3:
        outline(f, [(8, 0), (11, 0), (11, 4), (8, 4)], 'k', 2, '-'); num(f, (11, 2.4), 4, dx=11); f.cross()
    return f

G, LS = N['g'], N['l']
def fcut(mode="def", x=None, cross=False):
    f = Fig(-.6, 10.6, -3.6, 3.6); x = G if x is None else x
    f.seg((0, 1), (10, 1), 'k', '', 5); num(f, (5, 1), 10, dy=-15)
    f.seg((0, -.6), (x, -.6), 'r', '', 5); f.seg((x, -.6), (10, -.6), 'y', '', 5)
    f.seg((x, 1.35), (x, -.95), 'k', '.', 1.6)
    num(f, (x/2, -.6), f2(x), R_, dy=17); num(f, ((x+10)/2, -.6), f2(10-x), YT, dy=17)
    if cross: f.cross()
    return f
def fstairs():
    f = Fig(-.6, 12, -4, 4)
    for y, a, c, t, tc in ((2, 10, 'k', '10', INK), (0, G, 'r', f2(G), R_), (-2, LS, 'y', f2(LS), YT)):
        f.seg((0, y), (a, y), c, '', 6); num(f, (a, y), t, tc, dx=26)
    f.seg((10, 2), (G, 0), 'k', '.', 1.5); f.seg((G, 0), (LS, -2), 'k', '.', 1.5)
    num(f, ((10+G)/2, 1), "÷ 1.618", MUTED, dx=36, dy=4, sz=13); num(f, ((G+LS)/2, -1), "÷ 1.618", MUTED, dx=36, dy=4, sz=13)
    return f
def fsquare():
    f = Fig(-.4, 19.4, -1.6, 7)
    f.poly([(0, 0), (G, 0), (G, G), (0, G)], 'r'); f.poly([(7.4, 0), (17.4, 0), (17.4, LS), (7.4, LS)], 'y')
    f.seg((7.4, 0), (17.4, 0), 'k', '', 4.5)
    num(f, (G/2, 0), f2(G), R_, dy=14); num(f, (12.4, 0), 10, dy=15); num(f, (17.4, LS/2), f2(LS), YT, dx=16)
    return f
def fmove():
    f = Fig(-.6, 10.6, -4.6, 3.4)
    for i, (x, a, b) in enumerate(N['stops']):
        y = 2.6 - i*1.55; hit = abs(a-b) < 1e-9; o = 1 if hit else .35
        f.seg((0, y), (x, y), 'r', '', 6 if hit else 4, o); f.seg((x, y), (10, y), 'y', '', 6 if hit else 4, o); f.dot((x, y), 'k', 4 if hit else 3)
    return f

H = 12
YTR = [(0, 0), (15, 0), (7.5, 12)]; BPR = [(0, 0), (5, 0), (14, 12), (9, 12)]
KTR = [(0, 0), (7, 0), (12, 12)]; RPN = [(5, 0), (10, 0), (15, 6), (7.5, 12), (0, 6)]
def alt(f, which, dx=0, w=3.4):
    P = {'y': YTR, 'b': BPR, 'k': KTR, 'r': RPN}[which]
    f.poly(sh(P, dx), which)
    s = lambda p, q, c: f.seg((p[0]+dx, p[1]), (q[0]+dx, q[1]), c, '-', w)
    if which in 'yr': s((7.5, 12), (7.5, 0), 'w')
    if which == 'b':
        s((5, 0), (14, 0), 'b'); s((14, 0), (14, 12), 'b'); s((9, 0), (9, 20/3), 'b'); s((9, 20/3), (9, 12), 'w')
    if which == 'k': s((7, 0), (12, 0), 'k'); s((12, 0), (12, 12), 'k')
def falt(which):
    f = Fig(-2, 19, -2, 13); alt(f, which)
    v = {'y': 7.5, 'b': 14, 'k': 12, 'r': 7.5}[which]
    if which in 'yr': num(f, (v, 5), 12, INK if which == 'y' else BG, dx=16)
    else: num(f, (v, 6), 12, dx=16)
    if which == 'b': num(f, (9, 3), 12, dx=13)
    sq(f, (v, 0), -1, 1, 1, 'w' if which == 'r' else 'k')
    return f
def fwt3(stage):
    f = Fig(-2, 17, -2, 13); f.poly(KTR, 'k')
    if stage == 1: f.seg((0, 0), (7, 0), 'k', '', 3)
    f.seg((7, 0), (12, 12), 'r', '', 5)
    if stage >= 2:
        f.seg((7, 0), (16, 0), 'k', '-', 2.6); f.wedge((7, 0), (12, 12), (16, 0), 2.4, 'y'); num(f, mid((7, 0), (12, 12)), 13, R_ if stage == 2 else '#FDFBF5', dx=16 if stage == 2 else -15, dy=0 if stage == 2 else -12)
    if stage == 3:
        f.seg((12, 0), (12, 12), 'b', '', 4.4); sq(f, (12, 0), 1, 1, .9); num(f, (12, 6), 12, B_, dx=14); num(f, (9.5, 0), 5, dy=14); num(f, (3.5, 0), 7, dy=14); f.cross()
    return f
def frow():
    f = Fig(-.5, 63, -8, 20)
    for w, x in (('y', 0), ('b', 17), ('k', 32.5), ('r', 47.5)): alt(f, w, x, 2.2)
    f.seg((0, 12), (62.5, 12), 'k', '.', 1.3); f.seg((0, 0), (62.5, 0), 'k', '.', 1.3)
    return f
def fbases():
    f = Fig(-.8, 15.4, -1.6, 5.4); F = N['F']
    A, B = TRI, sh(TRI, 8.6)
    f.poly(A, 'b', .22); f.poly(B, 'b', .22)
    f.seg(A[0], A[1], 'k', '', 4.4); f.seg((3, 0), (3, 4), 'b', '-', 3.4); sq(f, (3, 0), 1, 1, .4); num(f, (4.5, 0), 6, dy=14); num(f, (3, 1.6), 4, B_, dx=11)
    f.seg(B[0], B[2], 'r', '', 4.4); f.seg(B[1], (F[0]+8.6, F[1]), 'b', '-', 3.4)
    num(f, mid(B[0], B[2]), 5, R_, dx=-13, dy=-5); num(f, mid(B[1], (F[0]+8.6, F[1])), 4.8, B_, dx=-4, dy=14)
    u, v = (.6*.4, .8*.4), (.8*.4, -.6*.4); q = (F[0]+8.6, F[1])
    f.seg((q[0]-u[0], q[1]-u[1]), (q[0]-u[0]+v[0], q[1]-u[1]+v[1]), 'k', '', 1.6); f.seg((q[0]+v[0], q[1]+v[1]), (q[0]-u[0]+v[0], q[1]-u[1]+v[1]), 'k', '', 1.6)
    return f
def fvi1():
    f = Fig(-.5, 29.5, -3, 14)
    alt(f, 'y', 0, 2.8); alt(f, 'k', 17, 2.8)
    f.seg((0, 12), (29.4, 12), 'k', '.', 1.4)
    num(f, (7.5, 0), 15, dy=14); num(f, (20.5, 0), 7, dy=14)
    return f

# ================================================================ frames
X = lambda s: f'“{s}”'
CUR[0] = "Opening"
f = ftri(dim=.15); f.text((106, 84), "Book VI · Definitions", "lt"); f.text((82, 118), "The 4 Definitions", "tt")
frame("title", f.svg(), "Title card on page white: small “Book VI · Definitions” above, large “The 4 Definitions”, italic subtitle below. Same layout as the earlier definition cards.",
      "Before a single proof, Book VI names the shapes and ratios it will use.",
      note="Book III card: “Before a single proof, Book III names the parts of the circle it will use.”")
frame("hook", ftri(one=True).svg(), "One of Byrne's blue triangles, alone in the middle of the page, where Book III had the circle.",
      "Book V compared sizes. Book VI compares shapes.")
frame("hook", ftri().svg(), "The triangle slides left; a second one, twice as large each way, grows beside it.",
      "When do two figures have the same shape?")
frame("acts", actbar().svg(), "The act bar fades in along the top: four tabs, Similar, Reciprocal, Mean ratio, Altitude. The two triangles shrink to a small icon beside it.",
      "Four acts, four names: one definition to each act.")

# --- Act 1
CUR[0] = "Similar"
frame("acts", actbar("Similar").svg(), "The act bar comes to the centre; the Similar tab is outlined in black.", "Act 1 · figures of the same shape.")
frame("def", ftri().svg(), "Def. 1 text writes in, right column, italic. Byrne's two blue triangles, small and large.",
      "Similar figures pass two tests: equal angles, and proportional sides.", eq("[b] similar to [b]"), "Def. 1", dtext=BYRNE[1],
      note="Byrne's figure and colour. On the source page the large triangle is twice the small one each way. The film's triangle is a little flatter, so its sides are 5, 5 and 6.")
frame("def", ftri("angles").svg(), "“Several angles equal, each to each” lights up in the text. The angles fill in pairs, small then large: yellow, yellow, red.",
      "First test: the angles are equal, each to each.", eq(f"«y» = {a2(N['base'])} &nbsp; «r» = {a2(N['apex'])}, in both"), "Def. 1", dtext=BYRNE[1])
frame("def", ftri("sides").svg(), "“The sides about the equal angles proportional” lights up. The blue fades to a tint. The two sides about one yellow angle draw in, solid on the small triangle, dashed on the large.",
      "Second test: the sides about each equal angle are in the same ratio.", eq("{r} : {k} = {r-} : {k-} &nbsp; 5 : 6 = 10 : 12"), "Def. 1", dtext=BYRNE[1],
      note="Solid lines belong to the small figure, dashed lines to the large one, so each line still means one length.")
frame("def", fpar("sides").svg(), f"The triangles give way to Byrne's two red parallelograms. One yellow angle, {a2(N['pa'])}, is marked in each, and the sides about it are read off.",
      "It works for any straight-sided figure: these parallelograms are similar too.", eq("{k} : {b} = {k-} : {b-} &nbsp; 4 : 5 = 8 : 10"), "Def. 1", dtext=BYRNE[1],
      note="Byrne sets the red pair beside Def. 2, but the large one is an exact doubling of the small one. They are similar, not reciprocal, so the film uses them here.")
frame("wrong", fwt1(1).svg(), "Red frame and badge WRONG TURN 1/3. A square and a longer rectangle; all eight right angles fill yellow.",
      "The idea: equal angles are enough to make two figures similar.", eq("«y» = 90°, in all eight corners"), "Def. 1", badge="1/3", dtext=BYRNE[1])
frame("wrong", fwt1(2).svg(), "The sides about one right angle are measured in each figure: 4 and 4, then 8 and 4.",
      "The test: compare the sides about a right angle in each figure.", eq("4 : 4 = 1 &nbsp;&nbsp; 8 : 4 = 2"), "Def. 1", badge="1/3", dtext=BYRNE[1])
frame("wrong", fwt1(3).svg(), "The second half of the definition, “and the sides … proportional”, lights up. Red cross.",
      "It fails: the sides are not proportional. A square is not a long rectangle.", eq("4 : 4 &ne; 8 : 4"), "Def. 1", badge="1/3", dtext=BYRNE[1])
frame("wrong", fwt1(4).svg(), f"The figures change to a square and a leaning four-sided figure, every side 5. The leaning angles fill blue, {a2(N['rh'])}, and red. The red cross stays.",
      f"Proportional sides alone fail too: every side is 5, but 90° is not {a2(N['rh'])}.", eq(f"5 : 5 = 5 : 5 &nbsp; «y» = 90° &ne; {a2(N['rh'])} = «b»"), "Def. 1", badge="1/3", dtext=BYRNE[1],
      note="Joyce's guide also says a pair of figures needs both conditions.")
frame("def", ftri("angles").svg(), "The blue triangles return with their angles filled. Two tags slide in at the corner.",
      "Triangles are special: there, either test on its own brings the other with it.", eq("angles ⇒ sides: VI.4 &nbsp;&nbsp; sides ⇒ angles: VI.5"), "VI.4, VI.5", dtext=BYRNE[1],
      note="Tagged as a preview. The definition itself always asks for both.")

# --- Act 2
CUR[0] = "Reciprocal"
frame("acts", actbar("Reciprocal").svg(), "Act bar returns; the Reciprocal tab is outlined.", "Act 2 · when one side gains what the other gives up.")
frame("def", frec().svg(), "Def. 2 text writes in. Two rectangles, 6 by 2 and 4 by 3. The two sides of the first are red and yellow; of the second, blue and black.",
      "Two sides of one figure, two sides of another: red, yellow and blue, black.", eq("first: {r} 6, {y} 2 &nbsp;&nbsp; second: {b} 4, {k} 3"), "Def. 2", dtext=BYRNE[2],
      note="The source page has no figure that shows Def. 2, so this one is the film's own.")
frame("def", frec().svg(), "The four lines lift off the figures and set themselves in a row, in the order of the text: first, second, second, first.",
      "First is to second, as second is to first: the order turns round.", eq("{r} : {b} = {k} : {y} &nbsp; 6 : 4 = 3 : 2"), "Def. 2", dtext=BYRNE[2],
      note="Joyce puts it as sides about corresponding angles being reciprocally proportional. His guide says the definition may have been added after Euclid.")
frame("wrong", fwt2(1).svg(), "Badge WRONG TURN 2/3. The second rectangle shrinks to 3 by 1, exactly half the first each way.",
      "The idea: reciprocal just means proportional, in the same order both times.", eq("{r} : {b} = {y} : {k} &nbsp; 6 : 3 = 2 : 1"), "Def. 2", badge="2/3", dtext=BYRNE[2])
frame("wrong", fwt2(2).svg(), "The last two lines swap places, as the definition orders them: second first, then first. The two ratios are read again.",
      "The test: put them in the order of Def. 2, and the ratios are 2 and ½.", eq("{r} : {b} = 6 : 3 = 2 &nbsp;&nbsp; {k} : {y} = 1 : 2 = ½"), "Def. 2", badge="2/3", dtext=BYRNE[2])
frame("wrong", fwt2(3).svg(), "A dashed outline 3 wide and 4 high grows out of the small rectangle: the side that would satisfy Def. 2. Red cross on the 3 by 1.",
      "It fails: beside a side of 3, the other side must be 4, not 1.", eq("6 : 3 = 4 : 2 &nbsp; ✓ &nbsp;&nbsp; 6 : 3 &ne; 1 : 2"), "Def. 2", badge="2/3", dtext=BYRNE[2],
      note="Halving both sides gives a similar figure, Def. 1. Reciprocal sides move opposite ways: as one is halved, the other doubles.")
frame("def", frec("grid").svg(), "The 6 by 2 and 4 by 3 rectangles return. Unit squares rule themselves across both and are counted: 12 and 12.",
      "With equal angles, reciprocal sides mean equal areas.", eq("6 × 2 = 12 = 4 × 3"), "VI.14", dtext=BYRNE[2],
      note="VI.14 proves this for parallelograms, VI.15 for triangles. Tagged as a preview.")

# --- Act 3
CUR[0] = "Mean"
frame("acts", actbar("Mean ratio").svg(), "Act bar returns; the Mean ratio tab is outlined.", "Act 3 · one line, one cut, one ratio used twice.")
frame("def", fcut().svg(), "Def. 3 text writes in. A black line of 10. Below it the same line, cut: the greater part red, the less yellow. A dotted line marks the cut.",
      "The whole is to the greater part, as the greater part is to the less.", eq(f"{{k}} : {{r}} = {{r}} : {{y}}"), "Def. 3", dtext=BYRNE[3],
      note="The source page has no figure for Def. 3, so this one is the film's own. Joyce gives the same definition.")
frame("def", fstairs().svg(), "The three lines stack like steps: black, red, yellow. Each step down divides by the same number, written beside it.",
      "Whole, greater, less: each step down is the same ratio, about 1.618.", eq(f"10 : {f2(G)} = {f2(G)} : {f2(LS)} &asymp; {f2(N['phi'])}"), "Def. 3", dtext=BYRNE[3],
      note="The lengths are rounded to three places. The exact greater part is 5(√5 − 1).")
frame("def", fcut().svg(), "The words “extreme” and “mean” light up in the text. The black and yellow lines pulse together, then the red one twice.",
      "The whole and the less are the extremes; the greater is the mean between them.", eq("extremes {k} , {y} &nbsp;&nbsp; mean {r} , {r}"), "Def. 3", dtext=BYRNE[3])
frame("moving", fmove().svg(), "The cut slides along the line and stops at five places. Both ratios are read at each stop and the table fills; the fourth row lights up.",
      "Slide the cut along: the two ratios agree at one place only.", cite="Def. 3",
      table=tbl(["{r}", "{k} : {r}", "{r} : {y}"], [[(f"<b>{f2(c)}</b>" if abs(a-b) < 1e-9 else f2(c)), f2(a), f2(b)] for c, a, b in N['stops']]).replace("{r}", eq("{r}")).replace("{k}", eq("{k}")).replace("{y}", eq("{y}")),
      note="A cut at 6 looks close, but gives 1.667 against 1.5. No cut in whole numbers is ever exact, on a line of any whole length.")
frame("def", fsquare().svg(), "A red square rises on the greater part. A yellow rectangle is built from the whole line and the less part. Both areas are read.",
      "You have met this cut before: the red square equals the yellow rectangle.", eq(f"[r] = [y] &asymp; {f2(N['g2'])}"), "II.11", dtext=BYRNE[3],
      note="Joyce's guide points to II.11, which makes the same cut with areas, before ratios are defined. VI.30 makes it again with proportion.")

# --- Act 4
CUR[0] = "Altitude"
frame("acts", actbar("Altitude").svg(), "Act bar returns; the Altitude tab is outlined.", "Act 4 · how high a figure stands.")
frame("def", falt('y').svg(), "Def. 4 text writes in. Byrne's yellow triangle, with a page-white broken line from the top corner square to the base.",
      "The altitude runs from the vertex, perpendicular to the base.", eq("altitude = 12"), "Def. 4", dtext=BYRNE[4],
      note="Byrne draws the altitude as a broken line inside the figure. His yellow triangle, 15 wide and 12 high, keeps its proportions.")
frame("def", falt('b').svg(), "Byrne's slanting blue parallelogram. Its base is produced to the right as a blue broken line, and a perpendicular drops from each upper corner.",
      "When a figure leans past its base, produce the base to meet the perpendicular.", eq("altitude = 12, from either upper corner"), "Def. 4", dtext=BYRNE[4],
      note="“Or the base produced” is in Byrne only. Joyce has the perpendicular from the vertex to the base, and also allows either upper corner of a parallelogram.")
frame("wrong", fwt3(1).svg(), "Badge WRONG TURN 3/3. Byrne's black triangle leans past its base. Its near side turns red, from the vertex down to the end of the base.",
      "The idea: take the side from the vertex down to the base as the altitude.", eq("{r} vertex to base"), "Def. 4", badge="3/3", dtext=BYRNE[4])
frame("wrong", fwt3(2).svg(), f"The base is produced as a broken line. The red side reads 13, and the angle it makes with the base fills yellow, {a2(N['slant'])}.",
      f"The test: the side measures 13, and meets the base at {a2(N['slant'])}.", eq(f"{{r}} = 13 &nbsp; «y» = {a2(N['slant'])}"), "Def. 4", badge="3/3", dtext=BYRNE[4])
frame("wrong", fwt3(3).svg(), "A blue perpendicular drops from the vertex to the produced base, 5 beyond its end, with a right-angle mark. It reads 12. Red cross.",
      f"It fails: {a2(N['slant'])} is not a right angle. The perpendicular is 12.", eq(f"«y» = {a2(N['slant'])} &ne; 90° &nbsp; {{b}} = 12 &lt; 13 = {{r}}"), "Def. 4", badge="3/3", dtext=BYRNE[4],
      note="The sides 5, 12 and 13 make a right-angled triangle, so the lengths are exact.")
frame("def", falt('k').svg(), "The red side goes. Byrne's black figure stands as he prints it: base produced and perpendicular, both in black broken line.",
      "Outside the figure, but still its altitude: the base produced makes room for it.", eq("altitude = 12"), "Def. 4", dtext=BYRNE[4])
frame("def", falt('r').svg(), "Byrne's red five-sided figure, a page-white broken line running from its top corner to the base.",
      "“Any figure”: a five-sided one has an altitude too.", eq("altitude = 12"), "Def. 4", dtext=BYRNE[4])
frame("def", frow().svg(), "All four of Byrne's figures stand in a row, as at the foot of his page, between two dotted lines.",
      "Byrne's four figures: very different shapes, one altitude.", eq("[y] [b] [k] [r] &nbsp; all 12 high"), "Def. 4", dtext=BYRNE[4],
      note="On the source page the four are drawn the same height. The film gives that height the value 12.")
frame("def", fbases().svg(), "The first blue triangle returns, twice. Left: base black 6, altitude 4. Right: the red side 5 is the base, and the altitude to it is 4.8.",
      "The altitude belongs to its base: choose another base, and it changes.", eq("6 × 4 = 24 = 5 × 4.8"), "Def. 4", dtext=BYRNE[4],
      note="The two products agree because each is twice the same triangle.")
frame("def", fvi1().svg(), "The yellow and black triangles stand under one dotted line, 12 high. Their bases, 15 and 7, and their areas are read.",
      "Triangles with one altitude are to each other as their bases.", eq("[y] : [k] = 90 : 42 = 15 : 7"), "VI.1", dtext=BYRNE[4],
      note="This is VI.1, the first proposition of the book. Tagged as a preview.")

# --- close
CUR[0] = "Close"
frame("check", "", "Check panel, full width: every value read off the drawn figures.",
      "Small numbers: each definition checked on the figure it names.",
      table=tbl(["Def.", "Step", "Value"], [
          ["1", "Blue triangles", f"angles {a2(N['base'])}, {a2(N['apex'])} in both; 5 : 6 = 10 : 12"],
          ["1", "Red parallelograms", "4 : 5 = 8 : 10"],
          ["1", "Square and long rectangle", "4 : 4 = 1, but 8 : 4 = 2: not similar"],
          ["2", "6 by 2 and 4 by 3", "6 : 4 = 3 : 2; areas 12 = 12"],
          ["2", "6 by 2 and 3 by 1", "2, but ½: not reciprocal"],
          ["3", "Line of 10", f"10 : {f2(G)} = {f2(G)} : {f2(LS)} &asymp; {f2(N['phi'])}"],
          ["3", "Square and rectangle", f"both &asymp; {f2(N['g2'])}"],
          ["4", "Four figures", "all 12 high"],
          ["4", "Black triangle", "perpendicular 12; slanting side 13"]]))
frame("recap", "", "Recap panel, as in the earlier books: three crossed rows, one ticked.",
      "Three near misses, one lesson: test every figure against its definition.",
      table=tbl(["Try", "Result"], [["Equal angles make figures similar", "✗"], ["Reciprocal means the same order twice", "✗"],
                                    ["The slanting side is the altitude", "✗"], ["Test each figure against its definition", "✓"]]))
f = Fig(0, 10, 0, 6)
f.els.append(f'<path d="M14 122 h20 l-10 -20 Z M38 122 h40 l-20 -40 Z" fill="{B_}"/>')
f.els.append(f'<path d="M94 122 h42 M94 122 v-14" stroke="{R_}" stroke-width="3" fill="none"/><path d="M94 108 h42 v14" stroke="{K_}" stroke-width="1.6" fill="none"/><path d="M144 122 h21 v-28 h-21 Z" stroke="{B_}" stroke-width="3" fill="none"/>')
f.els.append(f'<path d="M180 100 H229.4" stroke="{R_}" stroke-width="7"/><path d="M229.4 100 H260" stroke="{Y_}" stroke-width="7"/><path d="M229.4 90 v20" stroke="{K_}" stroke-width="1.8"/>')
f.els.append(f'<path d="M274 122 h13 l13 -40 Z" fill="{K_}"/><path d="M287 122 h13 v-40" stroke="{K_}" stroke-width="2.4" stroke-dasharray="4 3" fill="none"/>')
frame("close", f.svg(), "Four icons in a row, one per act: two blue triangles, a long and a tall rectangle, a red and yellow cut line, a black triangle with its altitude.",
      "Definitions give us names.")
frame("close", f.svg(), "The icons slide apart; a thin line under them reads “VI.1 → VI.33”.",
      "Book VI puts them to work: altitude in VI.1, similar figures from VI.4, the cut in VI.30.",
      note="Reciprocal sides return in VI.14 and VI.15.")
frame("end", "", "End card in the form of the earlier definition films: large italic title, then three credit lines.", "Definitions I–IV")

# ---------------------------------------------------------------- self-checks
for i, fr in enumerate(FR):
    plain = re.sub(r'<[^>]+>', '', fr['cap'])
    assert len(plain) <= 92, (i, len(plain), plain)
assert [fr['badge'] for fr in FR if fr['kind'] == 'wrong'] == ['1/3']*4 + ['2/3']*3 + ['3/3']*3
assert FR[0]['kind'] == 'title' and FR[-1]['kind'] == 'end'
assert {int(fr['cite'].split()[1]) for fr in FR if fr['cite'].startswith('Def.')} == {1, 2, 3, 4}

# ================================================================ HTML
KLAB = {'title': 'Title', 'hook': 'Opening', 'acts': 'Act bar', 'def': 'Definition', 'wrong': 'Wrong turn',
        'moving': 'Moving check', 'check': 'Small numbers', 'recap': 'Recap', 'close': 'Closing', 'end': 'End card'}
def frame_html(i, fr):
    if fr['kind'] == 'end':
        figure = ('<div class="qedc"><b><i>Definitions I–IV</i></b><span>The 4 Definitions · Book VI, Definitions 1–4</span>'
                  '<span>Figures, colours and proofs after Oliver Byrne\'s coloured Euclid (1847)</span>'
                  '<span>Statements compared with D. E. Joyce\'s edition of Euclid\'s Elements</span></div>')
    elif fr['kind'] == 'recap':
        figure = f'<div class="panel">{fr["table"].replace("✗", "<i class=x>✗</i>").replace("✓", "<i class=t>✓</i>")}</div>'
    elif not fr['fig']: figure = f'<div class="panel">{fr["table"]}</div>'
    else: figure = fr['fig'] + (f'<div class="panel">{fr["table"]}</div>' if fr['table'] else '')
    badge = f'<span class="badge">WRONG TURN {fr["badge"]}</span>' if fr['badge'] else ''
    cite = f'<span class="cite">{fr["cite"]}</span>' if fr['cite'] else ''
    dt = f'<p class="dtext"><b>On-screen text:</b> <i>{fr["dtext"]}</i></p>' if fr['dtext'] and fr['dtext'] not in SHOWN else ''
    if fr['dtext']: SHOWN.add(fr['dtext'])
    eqh = f'<div class="eq">{fr["eq"]}</div>' if fr['eq'] else ''
    nt = f'<p class="note"><b>Note:</b> {fr["note"]}</p>' if fr['note'] else ''
    return f'''<article class="fr {fr["kind"]}"><header><span class="n">Defs · {i+1:02d}</span><span class="k">{KLAB[fr["kind"]]}</span>{badge}<span class="h">5 s</span>{cite}</header>
<div class="stage">{figure}</div><p class="cap">{fr["cap"]}</p>{eqh}{dt}<p class="desc"><b>On screen:</b> {fr["desc"]}</p>{nt}</article>'''
SHOWN = set()
ACTS = [("Opening", "Opening"), ("Similar", "Act 1 · Similar — Def. 1"), ("Reciprocal", "Act 2 · Reciprocal — Def. 2"),
        ("Mean", "Act 3 · Mean ratio — Def. 3"), ("Altitude", "Act 4 · Altitude — Def. 4"), ("Close", "Checks, recap and close")]
sections, navs = [], []
for key, title in ACTS:
    idx = [i for i, fr in enumerate(FR) if fr['act'] == key]; assert idx, key
    navs.append(f'<a href="#{key.lower()}">{title.split(" — ")[0]}</a>')
    sections.append(f'<section id="{key.lower()}"><h2>{title}</h2><div class="grid">' + "\n".join(frame_html(i, FR[i]) for i in idx) + '</div></section>')

npass = sum(g for _, g in checks); nframes = len(FR)
mapping = tbl(["Book III definitions storyboard", "Book VI definitions storyboard"], [
    ["Title card: Book III · Definitions / The 12 Definitions", "Title card: Book VI · Definitions / The 4 Definitions"],
    ["One circle alone; “How many figures can one circle hold?”", "One blue triangle alone; “When do two figures have the same shape?”"],
    ["Act bar: Circles · Distance · Segments · Sectors", "Act bar: Similar · Reciprocal · Mean ratio · Altitude"],
    ["Per step: figure left, Byrne's text right, readout, corner tag", "Same, several cards for each of the 4 definitions"],
    ["3 wrong turns, 2 frames each", "3 wrong turns, at least 3 frames each (idea, test, why it fails), the series rule since III.2: equal angles only (Def. 1); same order twice (Def. 2); slanting side (Def. 4)"],
    ["Tags for later results: III.14, III.15, III.20, III.21", "Tags for other results: II.11, VI.1, VI.4, VI.5, VI.14"],
    ["Moving check: point slides round the arc", "Moving check: the cut slides along the line"],
    ["Small-number panel, recap with 3 crosses and 1 tick", "Same"],
    ["Four icons; “Definitions give us names.” / bridge to III.16 and III.20", "Four icons; same line / bridge to VI.1, VI.4 and VI.30"],
    ["End card “Definitions I–XII”, 3 credit lines, no Q.E.D.", "End card “Definitions I–IV”, the same 3 lines"]])
diffs = tbl(["Point", "Byrne (on screen)", "Joyce", "Storyboard choice"], [
    ["Number of definitions", "4", "4", "All 4, one act each"],
    ["Def. 1", "several angles equal, sides about them proportional", "same two conditions", "Byrne's words; two blue triangles and two red parallelograms"],
    ["Def. 2", "two sides of one figure, two sides of another", "figures whose sides are reciprocally proportional; may be a later addition", "Byrne's words; the film's own figure"],
    ["Def. 3", "whole : greater = greater : less", "same", "Byrne's words; the film's own figure"],
    ["Def. 4", "“altitude”; to the base “or the base produced”", "“height”; base produced not mentioned", "Byrne's words and his four figures"]])
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Euclid Book VI Definitions Byrne storyboard</title>
<meta name="claude:search" content="Frame-by-frame film storyboard for the four definitions of Euclid's Elements Book VI (similar figures, reciprocally proportional sides, extreme and mean ratio, altitude), in Oliver Byrne's red, yellow and blue, laid out on the lines of the Book III definitions storyboard.">
<link rel="preconnect" href="https://fonts.gstatic.com"><link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div class="wrap"><header class="top"><h1>Book VI, the 4 Definitions</h1>
<p class="lede">Film storyboard in Byrne's colours, built on the lines of the Book III definitions storyboard: title, a single-figure hook, an act bar, cards with Byrne's text on the right and a corner tag, three wrong turns spread through the film, a moving check, small numbers, a recap, a bridge line and the “Definitions” end card. Every frame holds 5 s.</p>
<div class="bar"><i style="background:{R_}"></i><i style="background:{Y_}"></i><i style="background:{B_}"></i><i style="background:{K_}"></i></div>
<p class="meta">{nframes} frames × 5 s = {nframes*5} s of holds (≈ {round(nframes*7.33/60,1)} min at the pace of the finished Book III and IV definition films) · film file: <code>VI.0a The 4 Definitions.mp4</code> · all {npass} checks pass (sympy), and the three wrong turns pass a second check on random figures.</p>
<details><summary>How this follows the Book III definitions storyboard</summary>{mapping}</details>
<details><summary>Byrne vs Joyce</summary>{diffs}</details></header>
<nav class="scroll">{"".join(navs)}</nav>
{"".join(sections)}
</div></body></html>'''
open("index.html", "w").write(page)
print("frames:", nframes, "checks:", npass, "/", len(checks))
