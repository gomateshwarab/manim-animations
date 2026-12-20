"""Tiny SVG + HTML library for Byrne-style storyboards (palette from Oliver_Byrne_theme.py)."""
import html, math, re, sys, pathlib
# Oliver_Byrne_theme.py lives in Euclid_Book2/, three folders up
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[3]))
import Oliver_Byrne_theme as OB

COL = dict(r=OB.BYRNE_RED, y=OB.BYRNE_YELLOW, b=OB.BYRNE_BLUE, k=OB.BYRNE_BLACK,
           p=OB.BYRNE_PALE, w="#FFFFFF", n="none", m=OB.BYRNE_MUTED, i=OB.BYRNE_INK)
BG, INK, MUTED, RULE = OB.BYRNE_BG, OB.BYRNE_INK, OB.BYRNE_MUTED, OB.BYRNE_RULE
YT = "#8F6600"  # readable yellow for words (theme's BYellowText)
DASH = {None: "", "dot": "2 3", "dash": "6 4", "dd": "7 3 2 3"}

CLAIMS = []
def claim(name, cond):
    CLAIMS.append((name, bool(cond)))
    if not cond:
        print("FAIL", name)

# ---------------- figure elements (functions of a transform T)
def c(k): return COL.get(k, k)

def seg(p, q, col="k", w=3.2, dash=None, op=1):
    return lambda T: (f'<line x1="{T(p)[0]:.1f}" y1="{T(p)[1]:.1f}" x2="{T(q)[0]:.1f}" y2="{T(q)[1]:.1f}" '
                      f'stroke="{c(col)}" stroke-width="{w}" stroke-dasharray="{DASH[dash]}" '
                      f'stroke-linecap="butt" opacity="{op}"/>')

def path(pieces, start, w=4, dash=None):
    """Line made of coloured pieces [(col,len,dash?)...] along x from start."""
    out, x = [], start[0]
    for pc in pieces:
        col, ln = pc[0], pc[1]
        dsh = pc[2] if len(pc) > 2 else dash
        out.append(seg((x, start[1]), (x + ln, start[1]), col, w, dsh))
        x += ln
    return out

def poly(pts, fill="p", op=1, stroke="n", sw=1.5, dash=None):
    return lambda T: (f'<polygon points="{" ".join(f"{T(p)[0]:.1f},{T(p)[1]:.1f}" for p in pts)}" '
                      f'fill="{c(fill)}" fill-opacity="{op}" stroke="{c(stroke)}" stroke-width="{sw}" '
                      f'stroke-dasharray="{DASH[dash]}"/>')

def rect(x0, y0, x1, y1, fill="p", op=1, stroke="n", sw=1.5, dash=None):
    return poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, op, stroke, sw, dash)

def wedge(ctr, a0, sweep, r=0.45, col="y"):
    def f(T):
        s = T.s * r
        cx, cy = T(ctr)
        p0 = (cx + s*math.cos(math.radians(a0)), cy - s*math.sin(math.radians(a0)))
        p1 = (cx + s*math.cos(math.radians(a0+sweep)), cy - s*math.sin(math.radians(a0+sweep)))
        large = 1 if sweep > 180 else 0
        return (f'<path d="M{cx:.1f},{cy:.1f} L{p0[0]:.1f},{p0[1]:.1f} A{s:.1f},{s:.1f} 0 {large} 0 '
                f'{p1[0]:.1f},{p1[1]:.1f} Z" fill="{c(col)}"/>')
    return f

def ang(v, p, q):
    """angle (deg) from vertex v toward p, and sweep to q (counter-clockwise)."""
    a = math.degrees(math.atan2(p[1]-v[1], p[0]-v[0]))
    b = math.degrees(math.atan2(q[1]-v[1], q[0]-v[0]))
    sw = (b - a) % 360
    if sw > 180:
        a, sw = b, 360 - sw
    return a, sw

def wedge3(v, p, q, col, r=0.45):
    a, sw = ang(v, p, q)
    return wedge(v, a, sw, r, col)

def lab(p, t, dx=0, dy=0, size=13, col="i", italic=True, weight="normal"):
    return lambda T: (f'<text x="{T(p)[0]+dx:.1f}" y="{T(p)[1]+dy:.1f}" font-size="{size}" fill="{c(col)}" '
                      f'font-family="Georgia,serif" font-style="{"italic" if italic else "normal"}" '
                      f'font-weight="{weight}" text-anchor="middle" dominant-baseline="middle">{html.escape(t)}</text>')

def num(p, t, size=15, col="i"):
    return lab(p, t, 0, 0, size, col, italic=False, weight="bold")

def cross(p, s=9):
    def f(T):
        x, y = T(p)
        return (f'<g stroke="{COL["r"]}" stroke-width="4" stroke-linecap="round">'
                f'<line x1="{x-s}" y1="{y-s}" x2="{x+s}" y2="{y+s}"/><line x1="{x-s}" y1="{y+s}" x2="{x+s}" y2="{y-s}"/></g>')
    return f

def tick(p, s=9):
    def f(T):
        x, y = T(p)
        return (f'<polyline points="{x-s},{y} {x-s/3},{y+s*0.7} {x+s},{y-s*0.8}" fill="none" '
                f'stroke="{COL["b"]}" stroke-width="4" stroke-linecap="round"/>')
    return f

def right_mark(v, u1, u2, s=0.28, col="k"):
    p1 = (v[0]+u1[0]*s, v[1]+u1[1]*s); p2 = (v[0]+u2[0]*s, v[1]+u2[1]*s)
    p3 = (p1[0]+u2[0]*s, p1[1]+u2[1]*s)
    return lambda T: (f'<polyline points="{T(p1)[0]:.1f},{T(p1)[1]:.1f} {T(p3)[0]:.1f},{T(p3)[1]:.1f} '
                      f'{T(p2)[0]:.1f},{T(p2)[1]:.1f}" fill="none" stroke="{c(col)}" stroke-width="1.4"/>')

class Fig:
    def __init__(self, view, elems, dim=None, W=320, H=250):
        self.view, self.elems, self.dim, self.W, self.H = view, elems, dim, W, H

    def svg(self):
        x0, x1, y0, y1 = self.view
        s = min((self.W-20)/(x1-x0), (self.H-20)/(y1-y0))
        ox = (self.W - s*(x1-x0))/2; oy = (self.H - s*(y1-y0))/2
        T = lambda p: (ox + (p[0]-x0)*s, oy + (y1-p[1])*s)
        T.s = s
        body = "".join(e(T) for e in self.elems)
        if self.dim is not None:
            top = "".join(e(T) for e in self.dim)
            body = f'<g opacity="0.12">{body}</g>{top}'
        return (f'<svg viewBox="0 0 {self.W} {self.H}" width="{self.W}" height="{self.H}" '
                f'xmlns="http://www.w3.org/2000/svg" role="img">{body}</svg>')

def overlay(fig, top):
    return Fig(fig.view, fig.elems, dim=top, W=fig.W, H=fig.H)

# ---------------- inline glyphs for Byrne equation rows
U = 9  # px per unit
def L(*parts, unit=U):
    """Line glyph: parts (col, len[, dash])."""
    w = sum(p[1] for p in parts)*unit
    x, out = 0, []
    for p in parts:
        dsh = DASH[p[2] if len(p) > 2 else None]
        out.append(f'<line x1="{x}" y1="5" x2="{x+p[1]*unit}" y2="5" stroke="{c(p[0])}" stroke-width="5" stroke-dasharray="{dsh}"/>')
        x += p[1]*unit
    return f'<svg class="g" width="{w}" height="10">{"".join(out)}</svg>'

def SQ(*parts): return L(*parts) + "<sup>2</sup>"

def I(rects, unit=7):
    """Area icon: rects (x0,y0,x1,y1,col) in units, y up."""
    X1 = max(r[2] for r in rects); Y1 = max(r[3] for r in rects)
    X0 = min(r[0] for r in rects); Y0 = min(r[1] for r in rects)
    out = []
    for x0, y0, x1, y1, col in rects:
        out.append(f'<rect x="{(x0-X0)*unit}" y="{(Y1-y1)*unit}" width="{(x1-x0)*unit}" '
                   f'height="{(y1-y0)*unit}" fill="{c(col)}"/>')
    return f'<svg class="g" width="{(X1-X0)*unit}" height="{(Y1-Y0)*unit}">{"".join(out)}</svg>'

def W_(col, sweep=45):  # angle glyph
    a = math.radians(sweep)
    return (f'<svg class="g" width="18" height="14"><path d="M2,12 L16,12 A14,14 0 0 0 '
            f'{2+14*math.cos(a):.1f},{12-14*math.sin(a):.1f} Z" fill="{c(col)}"/></svg>')

def yw(t): return f'<span style="color:{YT}">{t}</span>'
def rw(t): return f'<span style="color:{COL["r"]}">{t}</span>'
def bw(t): return f'<span style="color:{COL["b"]}">{t}</span>'

# ---------------- frames + page
class F:
    def __init__(self, title, fig, desc, cap, cite="", note="", eq="", kind=""):
        self.title, self.fig, self.desc, self.cap = title, fig, desc, cap
        self.cite, self.note, self.eq, self.kind = cite, note, eq, kind
        plain = re.sub(r"<[^>]+>", "", cap)
        claim(f"caption <= 95 chars: {plain[:40]}", len(plain) <= 95)

def title_card(book_prop, name):
    return (f'<div class="tc"><div class="tcb">Book II · Proposition {book_prop}</div>'
            f'<div class="tcn">{name}</div><div class="rule3"><i style="background:{COL["r"]}"></i>'
            f'<i style="background:{COL["y"]}"></i><i style="background:{COL["b"]}"></i></div></div>')

def qed_card(name, roman):
    return (f'<div class="tc"><div class="tcn">Q.E.D.</div><div class="cred">{name} · Book II, Prop. {roman}<br>'
            "Figures, colours and proofs after Oliver Byrne's coloured Euclid (1847)<br>"
            "Proof steps checked against D. E. Joyce's edition of Euclid's Elements</div></div>")

def scorecard(rows):
    tr = "".join(f'<tr><td>{"<b class=x>✗</b>" if not ok else "<b class=t>✓</b>"}</td><td>{t}</td><td>{v}</td></tr>'
                 for ok, t, v in rows)
    return f'<table class="sc">{tr}</table>'

def frame_html(n, fr):
    vis = fr.fig.svg() if isinstance(fr.fig, Fig) else fr.fig
    eq = f'<div class="eq">{fr.eq}</div>' if fr.eq else ""
    note = f'<div class="jn"><b>Joyce check.</b> {fr.note}</div>' if fr.note else ""
    cite = f'<span class="cite">{fr.cite}</span>' if fr.cite else ""
    return (f'<article class="fr {fr.kind}"><header><span class="fn">{n:02d}</span>'
            f'<span class="ft">{fr.title}</span>{cite}<span class="hold">5 s</span></header>'
            f'<div class="body"><div class="vis">{vis}</div><div class="txt">'
            f'<p class="desc"><b>On screen.</b> {fr.desc}</p>{eq}'
            f'<p class="cap"><b>Caption.</b> “{fr.cap}”</p>{note}</div></div></article>')

CSS = f"""
:root{{color-scheme:light;--bg:{BG};--ink:{INK};--mut:{MUTED};--rule:{RULE};--r:{COL['r']};--y:{COL['y']};--b:{COL['b']}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Georgia,'Libre Caslon Text',serif}}
.wrap{{max-width:1100px;margin:0 auto;padding:32px 20px 80px}}
h1{{font-size:34px;margin:0 0 4px;font-weight:normal;letter-spacing:.5px}}
h2{{font-size:28px;font-weight:normal;margin:56px 0 6px;padding-top:18px;border-top:4px solid var(--ink)}}
h3{{font-size:18px;margin:22px 0 8px;font-weight:bold}}
.sub{{color:var(--mut);margin:0 0 18px}}
.rule3{{display:flex;height:6px;width:180px;margin:10px 0}} .rule3 i{{flex:1}}
nav a{{color:var(--b);margin-right:14px;white-space:nowrap}}
.stmt{{border-left:5px solid var(--r);padding:6px 14px;background:#fff;margin:12px 0}}
table.t{{border-collapse:collapse;width:100%;font-size:14.5px;margin:8px 0 14px;background:#fff}}
table.t td,table.t th{{border:1px solid var(--rule);padding:6px 8px;vertical-align:top;text-align:left}}
table.t th{{background:#F4EFE3;font-weight:bold}}
.fr{{background:#fff;border:1px solid var(--rule);border-radius:6px;margin:14px 0;overflow:hidden}}
.fr header{{display:flex;gap:10px;align-items:center;padding:7px 12px;border-bottom:1px solid var(--rule);background:#FBF8F0}}
.fr.wt header{{background:#FBEDEA}} .fr.ck header{{background:#EEF2F8}}
.fn{{font-weight:bold;color:var(--mut);font-variant-numeric:tabular-nums}} .ft{{font-weight:bold;flex:1}}
.cite{{font-size:13px;border:1px solid var(--rule);padding:1px 7px;border-radius:3px;color:var(--mut)}}
.hold{{font-size:12px;color:var(--mut)}}
.body{{display:grid;grid-template-columns:330px 1fr;gap:16px;padding:12px}}
@media (max-width:760px){{.body{{grid-template-columns:1fr}}}}
.vis{{display:flex;align-items:center;justify-content:center;background:var(--bg);border-radius:4px;min-height:250px}}
.vis svg{{max-width:100%;height:auto}}
.txt p{{margin:0 0 8px}} .cap{{font-style:italic}}
.eq{{background:var(--bg);border-radius:4px;padding:8px 10px;margin:0 0 8px;line-height:2.1}}
svg.g{{vertical-align:middle;margin:0 2px}} sup{{font-size:11px}}
.jn{{font-size:14px;color:var(--mut);border-top:1px dashed var(--rule);padding-top:6px}}
.tc{{text-align:center;padding:20px}} .tcb{{color:var(--mut);letter-spacing:1px}} .tcn{{font-size:28px;margin:6px 0}}
.tc .rule3{{margin:10px auto}} .cred{{font-size:13px;color:var(--mut);line-height:1.7}}
table.sc{{border-collapse:collapse;font-size:14px}} table.sc td{{padding:4px 8px;border-bottom:1px solid var(--rule)}}
b.x{{color:var(--r);font-size:18px}} b.t{{color:var(--b);font-size:18px}}
"""
