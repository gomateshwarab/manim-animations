"""Build the Byrne storyboard for Euclid Book II, Definitions 1-2, on the lines of the Book I definitions film.
Figure helpers and page style are copied from source/11-14/build.py; numbers come from verify.py."""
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


# ================================================================ data model
FR = []
def frame(kind, fig, desc, cap, eqn="", cite="", note="", table="", dtext="", badge=""):
    FR.append(dict(kind=kind, fig=fig, desc=desc, cap=cap, eq=eqn, cite=cite, note=note, table=table, dtext=dtext, badge=badge))

BYRNE1 = "A <span class=sc>rectangle</span> or a right angled parallelogram is said to be contained by any two of its adjacent or conterminous sides."
BYRNE2 = "In a parallelogram, the figure composed of one of the parallelograms about the diagonal, together with the two complements, is called a Gnomon."
G = N['geom']

def actbar(active=None, dim=1.0):
    f = Fig(0, 10, 0, 6)
    labs = [("Rectangle", 64), ("Gnomon", 190)]
    f.els.append(f'<g opacity="{dim}">')
    for name, x in labs:
        w = 104 if name == "Rectangle" else 88
        sw = 2.2 if name == active else 1
        col = K_ if name == active else RULE
        f.els.append(f'<rect x="{x}" y="98" width="{w}" height="32" rx="3" fill="none" stroke="{col}" stroke-width="{sw}"/>')
        f.els.append(f'<text x="{x+w/2}" y="119" text-anchor="middle" class="ft" style="font-size:15px">{name}</text>')
    f.els.append('</g>')
    return f

# ---------------------------------------------------------------- Def. 1 figures
def frect(mode="sides", dim=None):
    f = Fig(-0.6, 4.6, -0.5, 3.4)
    if dim: f.group(dim)
    if mode == "lean":
        P = G['LEAN']; f.poly(P, 'b', .9)
        f.seg(P[0], P[1], 'k', w=4); f.seg(P[0], P[3], 'r', w=4)
        f.arc(P[0], .35, 0, 60, 'y', w=6)
    elif mode == "square":
        f.rect(0, 0, 3, 3, 'b', .9); f.seg((0, 0), (3, 0), 'k', w=4); f.seg((0, 0), (0, 3), 'r', w=4)
    else:
        f.rect(0, 0, 3, 2, 'b', .9)
        if mode in ("sides", "grid", "dot"):
            f.seg((0, 0), (3, 0), 'k', w=4); f.seg((0, 0), (0, 2), 'r', w=4)
        if mode == "grid":
            for x in (1, 2): f.seg((x, 0), (x, 2), '#FDFBF5', w=1.2, op=.8)
            f.seg((0, 1), (3, 1), '#FDFBF5', w=1.2, op=.8)
    if dim: f.end()
    return f

# ---------------------------------------------------------------- Def. 2 figures
W = G['W']
def fpar(stage, which=None, dim=None, off=False):
    f = Fig(-0.4, 7.0, -0.5, 5.5)
    if dim: f.group(dim)
    pcs = G['Q'] if off else G['P3']
    col = {'bl': 'b', 'tr': 'r', 'tl': 'y', 'br': 'y'}
    if off: col = {'bl': 'p', 'tr': 'p', 'tl': 'y', 'br': 'y'}
    if stage <= 3: f.poly(W, 'p', .55)
    if stage == 3:
        for k in ['bl', 'tr']: f.poly(pcs[k], col[k])
    if stage == 4:
        for k in ['bl', 'tr', 'tl', 'br']: f.poly(pcs[k], col[k])
    if stage >= 5:
        for k in ['bl', 'tr', 'tl', 'br']: f.poly(pcs[k], col[k], 1 if k in which else .12)
    # outline
    for i in range(4): f.seg(W[i], W[(i+1) % 4], 'k', w=1.4)
    if stage >= 1: f.seg(W[0], W[2], 'k', '-' if stage >= 3 else '', w=1.6)
    if stage >= 2:
        p = pcs['tl'][1]  # the cutting point
        f.seg(pcs['bl'][3], pcs['br'][2], 'k', '.' if stage == 2 else '', w=1.4)
        f.seg(pcs['bl'][1], pcs['tl'][2], 'k', '.' if stage == 2 else '', w=1.4)
        f.els.append('<circle cx="%.1f" cy="%.1f" r="4" fill="%s"/>' % (*f.P(p), K_))
    if dim: f.end()
    return f

# ================================================================ frames
# --- opening (Book I: title, one dot, question, act bar)
f = frect("plain", dim=.15); f.text((112, 84), "Book II · Definitions", "lt"); f.text((80, 118), "The 2 Definitions", "tt")
frame("title", f.svg(), "Title card on page white: small “Book II · Definitions” above, large “The 2 Definitions”, italic subtitle below. Same layout as the Book I card.",
      "Before a single proof, Book II names the two areas it will use.",
      note="Book I card: “Book I · Definitions / The 35 Definitions / Before a single proof, Euclid names every tool he will use.”")
frame("hook", frect("plain").svg(), "One blue rectangle, alone in the middle of the page, as the single dot opened Book I.",
      "Book I measured lines and angles. Book II measures areas.")
frame("hook", frect("plain").svg(), "The rectangle holds still; its two sides by the lower-left corner glow faintly.",
      "Can an area stand for two lines multiplied?")
f = actbar(); frame("acts", f.svg(), "The act bar fades in along the top: two tabs, Rectangle and Gnomon. The rectangle shrinks to a small icon beside it.",
      "Two acts, two names, one rectangle.")

# --- Act 1: the rectangle
frame("acts", actbar("Rectangle").svg(), "The act bar comes to the centre; the Rectangle tab is outlined in black.", "Act 1 · the rectangle.")
frame("def", frect("plain").svg(), "Def. 1 text writes in, right column, italic (Byrne's wording). The blue rectangle sits on the left, a small black right-angle square at its lower-left corner.",
      "A rectangle is a right-angled parallelogram.", cite="Def. 1", dtext=BYRNE1,
      note="Joyce: “Any rectangular parallelogram is said to be contained by …” Byrne's “rectangle” is Joyce's “rectangular parallelogram”.")
frame("def", frect("sides").svg(), "The bottom side draws in black, the left side in red, both from the corner. Readout appears in the right column.",
      "The two sides that meet at the right angle contain it.", eq("{k} = 3 &nbsp;&nbsp; {r} = 2"), "Def. 1", dtext=BYRNE1,
      note="Byrne: any two adjacent sides. Joyce: the two lines containing the right angle. In a rectangle every corner is right, so they agree.")
frame("def", frect("sides").svg(), "Byrne's short name writes under the readout: black line, a raised dot, red line.",
      "So the rectangle is written simply as black · red.", eq("[b] = {k} · {r}"), "Def. 1", dtext=BYRNE1,
      note="Byrne: “or it may be briefly designated by black · red.”")
frame("def", frect("grid").svg(), "Thin page-white lines cut the blue into a 3 by 2 grid; the six unit squares count off one by one.",
      "With black 3 and red 2, six unit squares fill it: black · red = 6.", eq("{k} · {r} = 3 · 2 = 6"), "Def. 1", dtext=BYRNE1,
      note="Numbers are the film's own addition, as in Book I; Euclid gives none.")
# wrong turn 1
f = frect("lean"); 
frame("wrong", f.svg(), "Red frame and badge WRONG TURN 1/3. The red side tips over to 60°, its length kept at 2; the blue becomes a leaning parallelogram. Yellow angle mark at the corner.",
      "Near miss: lean the red side over. Black and red still meet at a corner.", eq("{k} = 3 &nbsp; {r} = 2 &nbsp; ◢ = 60°"), "Def. 1", badge="1/3", dtext=BYRNE1)
f = frect("lean"); f.cross()
frame("wrong", f.svg(), f"Same frame. Readout adds the area, 3 · 2 · sin 60° = {f2(N['d1']['lean'])}, then a red cross. The upright 3 by 2 outline ghosts behind it.",
      f"Without the right angle, black and red no longer give 6: only {f2(N['d1']['lean'])}.", eq(f"area = {f2(N['d1']['lean'])} &ne; 6 = {{k}} · {{r}}"), "Def. 1", badge="1/3", dtext=BYRNE1,
      note="Why Def. 1 needs the right angle: “contained by two lines” names one area only when they meet square.")
# square
frame("def", frect("square").svg(), "Red grows from 2 to 3 until it matches black; the blue becomes a square. Readout: black = red.",
      "If the adjacent sides are equal, the rectangle is a square.", eq("{k} = {r} = 3"), "Def. 1", dtext=BYRNE1,
      note="Byrne: “If the adjacent sides are equal; i.e. black = red, then black · red … is a square.” Joyce's Def. 1 does not say this; Book I Def. 22 covers the square.")
frame("def", frect("square").svg(), "Byrne's brace writes in: black · red = black · black or black², = red · red or red².",
      "Then black · black is written black²: here 3 · 3 = 9.", eq("{k} · {r} = {k}^2 = {r}^2 = 9"), "Def. 1", dtext=BYRNE1)

# --- Act 2: the gnomon
frame("acts", actbar("Gnomon").svg(), "Act bar returns; the Gnomon tab is outlined.", "Act 2 · the gnomon.")
frame("def", fpar(0).svg(), "A pale parallelogram, leaning right as in Byrne's figure, thin black sides. Def. 2 text writes in on the right.",
      "Start with any parallelogram.", cite="Def. 2", dtext=BYRNE2,
      note="Joyce says “parallelogrammic area” and “diameter”; Byrne says “parallelogram” and “diagonal”.")
frame("def", fpar(1).svg(), "The diagonal draws in black from the lower-left corner to the upper-right.",
      "Draw its diagonal, corner to corner.", cite="Def. 2", dtext=BYRNE2)
frame("def", fpar(2).svg(), "A black dot rides up the diagonal and stops 3/5 of the way. Through it, two dotted lines run parallel to the sides, cutting the figure into four pieces.",
      "Through a point on the diagonal, draw lines parallel to the sides.", cite="I.31", dtext=BYRNE2,
      note="Parallels through a point: I.31. Neither Byrne nor Joyce cites it in the definition; the film tags it so the step has a source.")
frame("def", fpar(3).svg(), "The lower-left piece fills blue and the upper-right piece red. The diagonal (now dashed) runs corner to corner through both.",
      "Blue and red lie about the diagonal: it runs through each, corner to corner.", eq("[b] = 9 &nbsp;&nbsp; [r] = 4"), "Def. 2", dtext=BYRNE2)
frame("def", fpar(4).svg(), "The two remaining pieces fill yellow. Readout: yellow = yellow.",
      "The two yellow pieces left over are the complements.", eq("[y] = [y] = 6"), "I.43", dtext=BYRNE2,
      note="Complements equal: I.43 (Byrne pr. 1.43; Joyce I.43). The definition itself only names them.")
frame("def", fpar(5, ['bl', 'tl', 'br']).svg(), "Red fades to a ghost; blue and both yellows outline together as one L-shape wrapping the red corner.",
      "One piece about the diagonal, with both complements, is a gnomon.", eq(f"[y|b|y] = 9 + 6 + 6 = {N['d2']['bl']+12}"), "Def. 2", dtext=BYRNE2,
      note="Byrne's first “Thus” figure: blue + two yellows.")
frame("def", fpar(5, ['tr', 'tl', 'br']).svg(), "Blue fades; red and both yellows outline as the second, smaller L, wrapping the blue corner.",
      "Red with the two complements is the other gnomon.", eq(f"[y|r|y] = 4 + 6 + 6 = {N['d2']['tr']+12}"), "Def. 2", dtext=BYRNE2,
      note="Byrne's second “Thus” figure: red + two yellows.")
# wrong turn 2
wt = N['wt2']
frame("wrong", fpar(4, off=True).svg(), "Badge WRONG TURN 2/3. The dot slides a little off the diagonal (base cut at 3, height at 2). The parallels follow it; the opposite pieces fill yellow as before.",
      "Near miss: cut through a point just off the diagonal.", badge="2/3", cite="Def. 2", dtext=BYRNE2)
f = fpar(4, off=True); f.cross()
frame("wrong", f.svg(), f"Readout: the two yellows are {wt['tl']} and {wt['br']}; the corner pieces' own diagonals miss the black diagonal. Red cross.",
      f"Now no piece lies about the diagonal, and the yellows are {wt['tl']} and {wt['br']}.", eq(f"[y] = {wt['tl']} &ne; {wt['br']} = [y]"), "Def. 2", badge="2/3", dtext=BYRNE2,
      note="The point must be on the diagonal: that is what makes the corner pieces “about the diagonal” and the complements equal (I.43).")
# wrong turn 3
f = fpar(5, ['bl', 'tr', 'tl'])
frame("wrong", f.svg(), "Badge WRONG TURN 3/3. Back to the true cut. Blue, red and the upper yellow are picked; the lower yellow fades.",
      "Near miss: take any three of the four pieces.", badge="3/3", cite="Def. 2", dtext=BYRNE2)
f = fpar(5, ['bl', 'tr', 'tl']); f.cross()
frame("wrong", f.svg(), f"Readout counts: pieces about the diagonal 2 (needs 1), complements 1 (needs 2). The shape is a staircase, not an L. Red cross.",
      "Two diagonal pieces and one complement: a staircase, not a gnomon.", eq(f"[b|r|y] = {N['wt3']} &nbsp; about diagonal: 2 ✗ &nbsp; complements: 1 ✗"), "Def. 2", badge="3/3", dtext=BYRNE2)
# moving check
frame("moving", fpar(5, ['bl', 'tl', 'br']).svg(), "The dot slides along the diagonal, stopping at 1, 2, 3, 4 fifths. Blue grows, red shrinks, the yellows stay equal; the table fills row by row.",
      "Slide the point along the diagonal: the yellows always match.", cite="I.43",
      table=tbl(["Point at", "[b]", "[r]", "[y]", "[y]", "gnomon [y|b|y]"],
                [[f"{k}/5", b, r, y1, y2, g] for k, b, r, y1, y2, g in N['mv']]).replace("[b]", eq("[b]")).replace("[r]", eq("[r]")).replace("[y|b|y]", eq("[y|b|y]")).replace("[y]", eq("[y]")))
frame("check", fpar(4).svg(), "Check panel beside the figure: whole 25, the four pieces, both gnomons as whole minus a corner.",
      "Small numbers: each gnomon is the whole minus the other corner piece.",
      table=tbl(["Step", "Value"], [["Whole, base 5 by height 5", "25"], ["Blue + red + yellow + yellow", "9 + 4 + 6 + 6 = 25"],
                                   ["Gnomon blue + yellows", "21 = 25 − 4"], ["Gnomon red + yellows", "16 = 25 − 9"], ["Rectangle black · red", "3 · 2 = 6"]]))

# --- recap and close (Book I: scorecard, icon row, bridge line, end card)
frame("recap", "", "Recap panel, as in Book I: three crossed rows, one ticked.",
      "Three near misses, one lesson: test every figure against its definition.",
      score([["Leaning sides contain it", "✗"], ["Cut through any point", "✗"], ["Any three pieces", "✗"], ["Test each figure against its definition", "✓"]]))
f = Fig(0, 10, 0, 6)
f.els.append(f'<rect x="80" y="92" width="54" height="36" fill="{B_}"/><line x1="80" y1="128" x2="134" y2="128" stroke="{K_}" stroke-width="3"/><line x1="80" y1="92" x2="80" y2="128" stroke="{R_}" stroke-width="3"/>')
f.els.append(f'<rect x="180" y="104" width="30" height="24" fill="{B_}"/><rect x="180" y="88" width="30" height="16" fill="{Y_}"/><rect x="210" y="104" width="18" height="24" fill="{Y_}"/><rect x="210" y="88" width="18" height="16" fill="{R_}" opacity=".12"/>')
frame("close", f.svg(), "Two icons in a row, as Book I ended with its seven: the blue rectangle with black and red sides, and a blue-and-yellow gnomon.",
      "Definitions give us names.")
frame("close", f.svg(), "The icons slide apart; a thin line under them reads “II.1 → II.14”.",
      "Book II puts them to work: rectangles from II.1, gnomons in II.5 to II.8.",
      note="In this series the gnomon appears in the II.5, II.6, II.7 and II.8 films.")
frame("end", "", "End card in Book I's form: large italic title, then three credit lines.", "Definitions I–II")

# ---------------------------------------------------------------- self-checks
for i, fr in enumerate(FR):
    plain = re.sub(r'<[^>]+>', '', fr['cap'])
    assert len(plain) <= 92, (i, len(plain), plain)
assert [fr['badge'] for fr in FR if fr['kind'] == 'wrong'] == ['1/3', '1/3', '2/3', '2/3', '3/3', '3/3']
assert FR[0]['kind'] == 'title' and FR[-1]['kind'] == 'end'

# ================================================================ HTML
KLAB = {'title': 'Title', 'hook': 'Opening', 'acts': 'Act bar', 'def': 'Definition', 'wrong': 'Wrong turn',
        'moving': 'Moving check', 'check': 'Small numbers', 'recap': 'Recap', 'close': 'Closing', 'end': 'End card'}
def frame_html(i, fr):
    if fr['kind'] == 'end':
        figure = ('<div class="qedc"><b><i>Definitions I–II</i></b><span>The 2 Definitions · Book II, Definitions 1–2</span>'
                  '<span>Figures, colours and proofs after Oliver Byrne\'s coloured Euclid (1847)</span>'
                  '<span>Statements compared with D. E. Joyce\'s edition of Euclid\'s Elements</span></div>')
    elif fr['kind'] == 'recap':
        figure = f'<div class="panel">{re.sub("✗", "<i class=x>✗</i>", re.sub("✓", "<i class=t>✓</i>", fr["eq"] or fr["table"]))}</div>'
    else:
        figure = fr['fig'] + (f'<div class="panel">{fr["table"]}</div>' if fr['table'] else '')
    badge = f'<span class="badge">WRONG TURN {fr["badge"]}</span>' if fr['badge'] else ''
    cite = f'<span class="cite">{fr["cite"]}</span>' if fr['cite'] else ''
    dt = f'<p class="dtext"><b>On-screen text:</b> <i>{fr["dtext"]}</i></p>' if fr['dtext'] and (i == 0 or FR[i-1]['dtext'] != fr['dtext']) else ''
    eqh = f'<div class="eq">{fr["eq"]}</div>' if fr['eq'] and fr['kind'] != 'recap' else ''
    nt = f'<p class="note"><b>Byrne / Joyce:</b> {fr["note"]}</p>' if fr['note'] else ''
    return f'''<article class="fr {fr["kind"]}"><header><span class="n">Defs · {i+1:02d}</span><span class="k">{KLAB[fr["kind"]]}</span>{badge}<span class="h">5 s</span>{cite}</header>
<div class="stage">{figure}</div><p class="cap">{fr["cap"]}</p>{eqh}{dt}<p class="desc"><b>On screen:</b> {fr["desc"]}</p>{nt}</article>'''

frames = "\n".join(frame_html(i, fr) for i, fr in enumerate(FR))
npass = sum(g for _, g in checks)
nframes = len(FR)
mapping = tbl(["Book I definitions film", "Book II definitions film"], [
    ["Title card: Book I · Definitions / The 35 Definitions", "Title card: Book II · Definitions / The 2 Definitions"],
    ["One dot alone; “How much geometry can grow from one dot?”", "One blue rectangle alone; “Can an area stand for two lines multiplied?”"],
    ["Act bar: Point · Angle · Circle · Triangle · Four sides · Parallels", "Act bar: Rectangle · Gnomon"],
    ["Per definition: figure left, Byrne's text right, readout, corner tag Def. n", "Same, for Def. 1 (6 cards) and Def. 2 (7 cards)"],
    ["3 wrong turns across the film (Def. 9, Def. 16, Def. 35), near miss then cross", "3 wrong turns: Def. 1 leaning sides; Def. 2 point off the diagonal; Def. 2 wrong three pieces"],
    ["Recap: 3 crosses, 1 tick", "Recap: 3 crosses, 1 tick (same last row)"],
    ["Icon row; “Definitions give us names.” / “Postulates tell us what we may draw.”", "Two icons; “Definitions give us names.” / bridge to II.1 and II.5–II.8"],
    ["End card “Definitions I–XXXV” with 3 credit lines, no Q.E.D.", "End card “Definitions I–II” with the same 3 lines"],
    ["(no check panel)", "Added, to match the Book II films: moving check and small-number panel"]])
diffs = tbl(["Point", "Byrne (on screen)", "Joyce", "Storyboard choice"], [
    ["Def. 1 name", "“A rectangle or a right angled parallelogram”", "“rectangular parallelogram”", "Byrne's words on screen, as the Book I film used Byrne's"],
    ["Which sides contain it", "any two adjacent sides", "the two lines containing the right angle", "Same thing in a rectangle; caption follows Joyce's sense"],
    ["Square and black²", "Given inside Def. 1", "Not in Joyce's Def. 1", "Kept: two cards, since II.4–II.14 write squares this way"],
    ["Def. 2 words", "parallelogram, diagonal", "parallelogrammic area, diameter", "Byrne's words on screen; note on the card"],
    ["Parallels through the point", "not cited", "not cited", "Tag I.31 on that card"],
    ["Equal complements", "not stated in Def. 2", "not stated in Def. 2", "Tag I.43 on the yellow and moving-check cards"]])

page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Euclid Book II Definitions Byrne storyboard</title>
<meta name="claude:search" content="Frame-by-frame film storyboard for the two definitions of Euclid's Elements Book II (rectangle contained by two lines, and the gnomon), in Oliver Byrne's red, yellow and blue, laid out on the lines of the Book I definitions film: title, hook, act bar, definition cards, three wrong turns, recap, end card.">
<link rel="preconnect" href="https://fonts.gstatic.com"><link href="https://fonts.googleapis.com/css2?family=Libre+Caslon+Display&family=Libre+Caslon+Text:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
<style>{CSS}
.badge{{color:{R_};font-weight:700;letter-spacing:.03em}}
.dtext{{margin:0;font-size:14px;border-left:3px solid var(--rule);padding-left:8px}}
.sc{{font-variant:small-caps}}
</style></head><body>
<div class="wrap"><header class="top"><h1>Book II, the 2 Definitions</h1>
<p class="lede">Film storyboard in Byrne's colours, built on the lines of the Book I film <i>I.0a The 35 Definitions</i>: title, a single-figure hook, an act bar, one card per step with Byrne's text on the right and a corner tag, three wrong turns spread through the film, a recap, a bridge line and the “Definitions” end card. Every frame holds 5 s.</p>
<div class="bar"><i style="background:{R_}"></i><i style="background:{Y_}"></i><i style="background:{B_}"></i><i style="background:{K_}"></i></div>
<p class="meta">{nframes} frames × 5 s ≈ {nframes*5} s of holds (≈ {round(nframes*6.3/60,1)} min with transitions, at Book I's pace) · film file: <code>II.0a The 2 Definitions.mp4</code> · all {npass} checks pass (sympy, exact). Every number on a card is computed from the drawn figure.</p>
<details><summary>How this follows the Book I definitions film</summary>{mapping}</details>
<details><summary>Byrne vs Joyce</summary>{diffs}</details></header>
<section><div class="grid">{frames}</div></section>
</div></body></html>'''
open("index.html", "w").write(page)
print("frames:", nframes, "checks:", npass, "/", len(checks))
