"""Small SVG/HTML helpers for Byrne-style storyboards (palette from Oliver_Byrne_theme.py)."""
import math

R, Y, B, K = "#D7301F", "#F2B417", "#1F4E8C", "#1A1715"
BG, INK, MUTED, YT = "#FDFBF5", "#2B2520", "#62584D", "#8F6600"
COL = {"r": R, "y": Y, "b": B, "k": K, "w": "#FFFFFF", "g": "#B8AFA3"}


def c(x):
    return COL.get(x, x)


# ---------- shapes in model coordinates ----------
def rect(x0, y0, x1, y1, fill, op=1.0, stroke=None, sw=0):
    return ("poly", [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill, stroke, op, sw)


def poly(pts, fill, op=1.0, stroke=None, sw=0):
    return ("poly", pts, fill, stroke, op, sw)


def seg(p, q, col, w=3.2, dash=None, op=1.0):
    return ("seg", p, q, col, w, dash, op)


def path(pieces, p0, direction, w=3.2):
    """Coloured line made of pieces [(col,len),...] starting at p0 in unit direction."""
    out, (x, y) = [], p0
    dx, dy = direction
    for col, ln in pieces:
        q = (x + dx * ln, y + dy * ln)
        out.append(seg((x, y), q, col, w))
        x, y = q
    return out


def lab(p, s, dx=0, dy=0, size=11, col=MUTED):
    return ("txt", p, s, col, size, dx, dy)


def wedge(cen, r, a0, a1, col, op=1.0):
    return ("wedge", cen, r, a0, a1, col, op)


def cross(p, size=0.45):
    return ("cross", p, size)


def tick(p, size=0.45):
    return ("tick", p, size)


def arc(cen, r, a0, a1, col, w=1.6, dash="4 3"):
    return ("arc", cen, r, a0, a1, col, w, dash)


# ---------- renderer ----------
def _bbox(shapes):
    xs, ys = [], []
    for s in shapes:
        if s[0] == "poly":
            for x, y in s[1]:
                xs.append(x); ys.append(y)
        elif s[0] == "seg":
            for x, y in (s[1], s[2]):
                xs.append(x); ys.append(y)
        elif s[0] in ("wedge", "arc"):
            (x, y), r = s[1], s[2]
            xs += [x - r, x + r]; ys += [y - r, y + r]
        elif s[0] in ("cross", "tick"):
            (x, y), r = s[1], s[2]
            xs += [x - r, x + r]; ys += [y - r, y + r]
        elif s[0] == "txt":
            xs.append(s[1][0]); ys.append(s[1][1])
    return min(xs), min(ys), max(xs), max(ys)


FIXED = None


def svg(shapes, W=360, H=220, pad=24, bbox=None, dim=False, inline=False, title=""):
    x0, y0, x1, y1 = bbox or FIXED or _bbox(shapes)
    sx = (W - 2 * pad) / max(x1 - x0, 1e-9)
    sy = (H - 2 * pad) / max(y1 - y0, 1e-9)
    s = min(sx, sy)
    ox = pad + ((W - 2 * pad) - s * (x1 - x0)) / 2
    oy = pad + ((H - 2 * pad) - s * (y1 - y0)) / 2

    def T(p):
        return ox + (p[0] - x0) * s, H - (oy + (p[1] - y0) * s)

    out = []
    for sh in shapes:
        k = sh[0]
        if k == "poly":
            _, pts, fill, stroke, op, sw = sh
            d = " ".join(f"{a:.1f},{b:.1f}" for a, b in map(T, pts))
            st = f' stroke="{c(stroke)}" stroke-width="{sw}"' if stroke else ""
            out.append(f'<polygon points="{d}" fill="{c(fill)}" fill-opacity="{op}"{st}/>')
        elif k == "seg":
            _, p, q, col, w, dash, op = sh
            (a, b), (e, f) = T(p), T(q)
            da = f' stroke-dasharray="{dash}"' if dash else ""
            sw = w if not inline else max(1.6, w * 0.6)
            out.append(f'<line x1="{a:.1f}" y1="{b:.1f}" x2="{e:.1f}" y2="{f:.1f}" stroke="{c(col)}" '
                       f'stroke-width="{sw}" stroke-opacity="{op}" stroke-linecap="butt"{da}/>')
        elif k == "txt":
            _, p, t, col, size, dx, dy = sh
            a, b = T(p)
            out.append(f'<text x="{a + dx:.1f}" y="{b + dy:.1f}" font-size="{size}" fill="{c(col)}" '
                       f'font-family="Georgia, serif" font-style="italic" text-anchor="middle">{t}</text>')
        elif k == "wedge":
            _, cen, r, a0, a1, col, op = sh
            cx, cy = T(cen); rr = r * s
            p0 = (cx + rr * math.cos(math.radians(a0)), cy - rr * math.sin(math.radians(a0)))
            p1 = (cx + rr * math.cos(math.radians(a1)), cy - rr * math.sin(math.radians(a1)))
            large = 1 if (a1 - a0) % 360 > 180 else 0
            out.append(f'<path d="M{cx:.1f},{cy:.1f} L{p0[0]:.1f},{p0[1]:.1f} A{rr:.1f},{rr:.1f} 0 {large} 0 '
                       f'{p1[0]:.1f},{p1[1]:.1f} Z" fill="{c(col)}" fill-opacity="{op}"/>')
        elif k == "arc":
            _, cen, r, a0, a1, col, w, dash = sh
            cx, cy = T(cen); rr = r * s
            p0 = (cx + rr * math.cos(math.radians(a0)), cy - rr * math.sin(math.radians(a0)))
            p1 = (cx + rr * math.cos(math.radians(a1)), cy - rr * math.sin(math.radians(a1)))
            large = 1 if (a1 - a0) % 360 > 180 else 0
            out.append(f'<path d="M{p0[0]:.1f},{p0[1]:.1f} A{rr:.1f},{rr:.1f} 0 {large} 0 {p1[0]:.1f},{p1[1]:.1f}" '
                       f'fill="none" stroke="{c(col)}" stroke-width="{w}" stroke-dasharray="{dash}"/>')
        elif k in ("cross", "tick"):
            _, p, r = sh
            cx, cy = T(p); rr = r * s
            rr = min(rr, 16)
            if k == "cross":
                out.append(f'<g stroke="{R}" stroke-width="4" stroke-linecap="round">'
                           f'<line x1="{cx-rr:.1f}" y1="{cy-rr:.1f}" x2="{cx+rr:.1f}" y2="{cy+rr:.1f}"/>'
                           f'<line x1="{cx-rr:.1f}" y1="{cy+rr:.1f}" x2="{cx+rr:.1f}" y2="{cy-rr:.1f}"/></g>')
            else:
                out.append(f'<polyline points="{cx-rr:.1f},{cy:.1f} {cx-rr*0.3:.1f},{cy+rr*0.7:.1f} {cx+rr:.1f},{cy-rr*0.8:.1f}" '
                           f'fill="none" stroke="{B}" stroke-width="4" stroke-linecap="round"/>')
    body = "".join(out)
    if dim:
        body = f'<g opacity="0.14">{body}</g>'
    cls = "glyph" if inline else "thumb"
    return (f'<svg class="{cls}" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg"'
            f' role="img" aria-label="{title}">{body}</svg>')


def overlay(base_shapes, top_shapes, W=360, H=220):
    """Dim base figure (wrong-turn style, 0.14 opacity) with full-strength top shapes, same frame."""
    x0, y0, x1, y1 = _bbox(base_shapes + top_shapes)
    if FIXED:
        x0, y0, x1, y1 = min(x0, FIXED[0]), min(y0, FIXED[1]), max(x1, FIXED[2]), max(y1, FIXED[3])
    bb = (x0, y0, x1, y1)
    a = svg(base_shapes, W, H, bbox=bb)
    b = svg(top_shapes, W, H, bbox=bb)
    inner_a = a[a.index(">") + 1:-6]
    inner_b = b[b.index(">") + 1:-6]
    return (f'<svg class="thumb" viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">'
            f'<g opacity="0.14">{inner_a}</g>{inner_b}</svg>')


# ---------- Byrne glyph equations (HTML) ----------
def S(*pieces, k=9):
    """Coloured line glyph: S(('b',3),('r',2))."""
    spans = "".join(f'<i style="background:{c(col)};width:{ln*k}px"></i>' for col, ln in pieces)
    return f'<span class="sg">{spans}</span>'


GU = 6.0   # glyph pixels per unit; set per proposition so glyphs share one scale


def A(shapes):
    """Area glyph: a tiny figure inline, drawn at the proposition's common scale GU."""
    x0, y0, x1, y1 = _bbox(shapes)
    w, h = max(4, round((x1 - x0) * GU)) + 2, max(4, round((y1 - y0) * GU)) + 2
    return svg(shapes, W=w, H=h, pad=1, inline=True, bbox=(x0, y0, x1, y1))
