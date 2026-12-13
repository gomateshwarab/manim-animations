"""The Print Gallery: how Escher's lithograph comes out of one complex power map.

Math-To-Manim example. Render (1080p, 30 fps):

    manim -r 1920,1080 --fps 30 print_gallery.py PrintGallery

Pipeline shown on screen (de Smit & Lenstra, Notices AMS 50(4), 2003):

  0. Four straight studies p2-1 .. p2-4 (Leiden "Escher and the Droste effect"
     project), each a 4x zoom into the previous; p2-4 zooms back into p2-1.
  1. Stacked, they form one straight picture f with f(256 z) = f(z).
  2. Pulled back by exp, F(zeta) = f(e^zeta) is doubly periodic:
     periods log 256 and 2 pi i (the Leiden "P4" picture).
  3. Rotate and scale by alpha = (2 pi i + log 256) / (2 pi i):
     G(t) = F(Lambda + alpha t) has the vertical period 2 pi i.
  4. Exponentiate: g(w) = G(log w) = f(kappa * w^alpha) is the Print Gallery.
     It contains itself rotated by 157.6256 deg and shrunk by 22.5837.

Every frame of the picture is sampled from ONE precomputed periodic tile
(step 2) through an exact complex map, with mip-mapped filtering. The tile is
rebuilt from the four studies by ``build_tile()`` when it is missing.
"""
from __future__ import annotations

import json
import os
from pathlib import Path

import cv2
import numpy as np
from manim import *

# ----------------------------------------------------------------- palette
BG = "#0c0c0b"
IVORY = "#faf9f5"
FOG = "#b0aea5"
GOLD = "#d4a27f"
CORAL = "#d97757"
SKY = "#6a9bcc"
PAPER = np.array([246, 242, 232], np.float32)        # warm page for the line art
FONT = "DM Sans"

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "print_gallery_assets"

# ----------------------------------------------------------------- the math
LOG_P = float(np.log(256.0))                           # log of the Droste factor
ALPHA = (2j * np.pi + LOG_P) / (2j * np.pi)            # 1 - 0.88254i
GAMMA = np.exp(2j * np.pi * LOG_P / (2j * np.pi + LOG_P))   # |gamma| = 22.5837, arg = 157.6256 deg

# Study j+1 pixel q  <->  study j pixel q/4 + t_j   (measured by registration)
STUDY_SHIFT = [(328.9375, 342.75), (364.25, 343.75), (363.75, 338.625), (330.375, 336.75)]
# Offset that puts our periodic picture on the Leiden P4 framing (fitted)
TILE_U0, TILE_V0 = 3.8501715897967497, 5.615415566804274
# Print Gallery framing fitted to Escher's lithograph (5 landmarks): log kappa
LAMBDA = complex(2.305038482720781, -0.5884249509676531)
TILE_DENSITY = 600.0                                   # tile pixels per unit of zeta


# ----------------------------------------------------------- tile builder
def build_tile(out: Path = ASSETS / "print_gallery_tile.png") -> np.ndarray:
    """Rebuild the doubly periodic picture F from the four studies."""
    ims = [cv2.imread(str(ASSETS / f"p2-{i}.png"), cv2.IMREAD_GRAYSCALE) for i in range(1, 5)]
    origin = [np.zeros(2)]
    for j, t in enumerate(STUDY_SHIFT):
        origin.append(origin[-1] + np.array(t) / 4 ** j)
    z0 = origin[4] * 256 / 255                         # Droste centre in p2-1 pixels
    feather = 70.0
    outer_feather = 45.0                               # p2-1 pixels

    def coords(px, py, j):
        return (px - origin[j][0]) * 4.0 ** j, (py - origin[j][1]) * 4.0 ** j

    def edge(qx, qy, j):
        h, w = ims[j].shape
        return np.minimum.reduce([qx, qy, w - 1 - qx, h - 1 - qy])

    def f(px, py):
        d = np.hypot(px - z0[0], py - z0[1]) + 1e-9
        k = np.floor(np.log(d / 640.0) / LOG_P + 1.0)
        px = z0[0] + (px - z0[0]) * 256.0 ** -k
        py = z0[1] + (py - z0[1]) * 256.0 ** -k
        for _ in range(6):                             # into study-0, outside study-4
            qx, qy = coords(px, py, 4)
            inner = edge(qx, qy, 0) > feather + 2
            outer = edge(px, py, 0) < 0
            px = np.where(inner, qx, np.where(outer, z0[0] + (px - z0[0]) / 256, px))
            py = np.where(inner, qy, np.where(outer, z0[1] + (py - z0[1]) / 256, py))
        a = sample(px, py)
        # p2-1's outer edge: there is no data beyond it at this scale, so the picture
        # continues with the same point one 256x level down (drawn in p2-4).  Feather
        # the two so the outer frame of p2-1 is not a hard seam.
        d0 = edge(px, py, 0)
        band = d0 < outer_feather
        if band.any():
            bx = z0[0] + (px[band] - z0[0]) / 256; by = z0[1] + (py[band] - z0[1]) / 256
            wa = np.clip(d0[band] / outer_feather, 0, 1).astype(np.float32)
            a[band] = wa * a[band] + (1 - wa) * sample(bx, by)
        return np.clip(a, 0, 255).astype(np.uint8)

    def sample(px, py):
        acc = np.zeros(px.shape, np.float32); rem = np.ones(px.shape, np.float32)
        for j in range(4, -1, -1):                     # finest study first, feathered
            qx, qy = coords(px, py, j)
            d = edge(qx, qy, j % 4)
            w = (np.clip(d / feather, 0, 1) if j else (d >= -1)).astype(np.float32) * rem
            v = cv2.remap(ims[j % 4], qx.astype(np.float32), qy.astype(np.float32),
                          cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).reshape(qx.shape)
            acc += w * v; rem -= w
        return acc + rem * 255

    tw, th = int(round(LOG_P * TILE_DENSITY)), int(round(2 * np.pi * TILE_DENSITY))
    rows = []
    for ys in np.array_split(np.arange(th), 24):
        y, x = np.meshgrid(ys.astype(np.float64), np.arange(tw, dtype=np.float64), indexing="ij")
        z = np.exp((TILE_U0 + x / TILE_DENSITY) + 1j * (TILE_V0 - y / TILE_DENSITY))
        rows.append(f(z0[0] + z.real, z0[1] - z.imag))
    tile = np.vstack(rows)
    cv2.imwrite(str(out), tile)
    return tile


class PeriodicPicture:
    """F(zeta), sampled from the tile with per-pixel mip-map level selection."""

    def __init__(self):
        path = ASSETS / "print_gallery_tile.png"
        tile = cv2.imread(str(path), cv2.IMREAD_GRAYSCALE)
        if tile is None:
            tile = build_tile(path)
        self.levels = []
        for lvl in range(6):
            pad = 4
            self.levels.append((TILE_DENSITY / 2 ** lvl, tile.shape[1], tile.shape[0],
                                cv2.copyMakeBorder(tile, pad, pad, pad, pad, cv2.BORDER_WRAP)))
            tile = cv2.pyrDown(tile) if lvl < 5 else tile
            # keep exact period: rescale to the ideal size of the next level
            tw = int(round(LOG_P * TILE_DENSITY / 2 ** (lvl + 1)))
            th = int(round(2 * np.pi * TILE_DENSITY / 2 ** (lvl + 1)))
            tile = cv2.resize(tile, (tw, th), interpolation=cv2.INTER_AREA)

    def __call__(self, zeta: np.ndarray) -> np.ndarray:
        dz = np.minimum(np.abs(np.diff(zeta, axis=1, append=zeta[:, -1:] * 2 - zeta[:, -2:-1])),
                        np.abs(np.diff(zeta, axis=0, append=zeta[-1:] * 2 - zeta[-2:-1])))
        lod = np.clip(np.log2(np.maximum(dz * TILE_DENSITY, 1e-6)), 0, len(self.levels) - 1)
        out = np.zeros(zeta.shape, np.float32)
        for lvl in range(int(lod.min()), int(np.ceil(lod.max())) + 1):
            w = np.clip(1 - np.abs(lod - lvl), 0, 1).astype(np.float32)
            if not w.any():
                continue
            dens, tw, th, img = self.levels[lvl]
            xs = (np.mod((zeta.real - TILE_U0) * dens, tw) + 4).astype(np.float32)
            ys = (np.mod((TILE_V0 - zeta.imag) * dens, th) + 4).astype(np.float32)
            out += w * cv2.remap(img, xs, ys, cv2.INTER_LINEAR)
        return out


# ------------------------------------------------------------ panel maps
N = int(os.environ.get("PG_PANEL", 1000))   # panel pixels (square); 1000 = 1:1 at 1080p
HALF = 3.7                                 # panel half-size in scene units (1000 px at 1080p)
PANEL_CENTER = np.array([-3.25, -0.05, 0.0])
K = 1.5 * np.pi                            # log-plane half-width shown on the panel
U_STRAIGHT = float(np.log(450.0 / K))      # straight picture: p2-1 framing (450 px half-size)
C_GALLERY = float(np.log(400.0 / K))       # gallery: Escher framing (400 px half-size)

_y, _x = np.mgrid[0:N, 0:N].astype(np.float64)
P = ((_x - N / 2 + 0.5) - 1j * (_y - N / 2 + 0.5)) / (N / 2)   # panel coordinate, math orientation


def unroll(t: float, p=P):
    """(1/t) log(1 + tKp): straight plane at t = 1, log plane (Kp) as t -> 0."""
    if t < 1e-4:
        return K * p
    return np.log(1 + t * K * p) / t


def p_to_scene(p: complex) -> np.ndarray:
    return PANEL_CENTER + np.array([p.real * HALF, p.imag * HALF, 0.0])


class PrintGallery(Scene):
    def construct(self):
        Text.set_default(font=FONT)
        self.camera.background_color = BG
        F = PeriodicPicture()
        state = {"zeta": lambda: U_STRAIGHT + np.log(1 + K * P)}

        def frame_rgba():
            g = F(state["zeta"]()) / 255.0
            rgb = (g[..., None] * PAPER[None, None, :]).astype(np.uint8)
            return np.dstack([rgb, np.full((N, N), 255, np.uint8)])

        panel = ImageMobject(frame_rgba()).set_height(2 * HALF).move_to(PANEL_CENTER)
        panel.set_resampling_algorithm(RESAMPLING_ALGORITHMS["bilinear"])
        panel.add_updater(lambda m: setattr(m, "pixel_array", frame_rgba()))
        frame = Square(2 * HALF, stroke_color=GOLD, stroke_width=2).move_to(PANEL_CENTER)

        col = np.array([3.95, 0, 0])

        def caption(title, *lines, color=IVORY):
            head = Text(title, font_size=34, color=color, weight=BOLD)
            body = VGroup(*[ln if isinstance(ln, Mobject) else
                            Text(ln, font_size=27, color=FOG) for ln in lines])
            g = VGroup(head, *body).arrange(DOWN, aligned_edge=LEFT, buff=0.32)
            if g.width > 5.7:
                g.scale_to_fit_width(5.7)
            return g.move_to(col).align_to(np.array([0.95, 0, 0]), LEFT)

        def swap(old, new, rt=0.8):
            if old is not None:
                self.play(FadeOut(old, shift=0.15 * UP), run_time=rt * 0.45)
            self.play(FadeIn(new, shift=0.15 * UP), run_time=rt * 0.55)
            return new

        # ---------------------------------------------- Act 0: the studies
        title = Text("The Print Gallery", font_size=72, color=IVORY, weight=BOLD)
        sub = Text("M. C. Escher, 1956   ·   de Smit & Lenstra, 2003", font_size=28, color=GOLD)
        VGroup(title, sub).arrange(DOWN, buff=0.3).move_to(UP * 0.4)
        self.play(FadeIn(title, shift=0.2 * UP), run_time=1.2)
        self.play(FadeIn(sub), run_time=0.8)
        self.wait(1.2)
        self.play(FadeOut(VGroup(title, sub)), run_time=0.7)

        thumbs = Group()
        for i in range(4):
            img = cv2.imread(str(ASSETS / f"p2-{i + 1}.png"), cv2.IMREAD_GRAYSCALE)
            img = cv2.resize(img, (900, 900), interpolation=cv2.INTER_AREA)
            rgb = (img[..., None] / 255.0 * PAPER).astype(np.uint8)
            im = ImageMobject(rgb).set_height(3.0)
            sx, sy = STUDY_SHIFT[i]
            box = Rectangle(width=3.0 * 225 / 900, height=3.0 * 225 / 900,
                            stroke_color=CORAL, stroke_width=3)
            box.move_to(im.get_corner(UL) + np.array([3.0 * (sx + 112.5) / 900, -3.0 * (sy + 112.5) / 900, 0]))
            lab = Text(f"p2-{i + 1}", font_size=24, color=FOG).next_to(im, DOWN, buff=0.15)
            thumbs.add(Group(im, box, lab))
        thumbs.arrange(RIGHT, buff=0.35).move_to(UP * 0.35)
        head = Text("Four straight studies, each 4× closer than the last",
                    font_size=34, color=IVORY).to_edge(UP, buff=0.55)
        note = Text("the coral box is the next study  ·  the fourth zooms back into the first",
                    font_size=24, color=FOG).to_edge(DOWN, buff=0.7)
        self.play(FadeIn(head), run_time=0.6)
        for g in thumbs:
            self.play(FadeIn(g, shift=0.2 * RIGHT), run_time=0.6)
        self.play(FadeIn(note), run_time=0.5)
        self.wait(2.2)

        # ---------------------------------------- Act 1: the straight picture
        zoom = ValueTracker(0.0)
        off = ValueTracker(1.0 / K)                    # panel offset of the Droste centre
        state["zeta"] = lambda: (U_STRAIGHT + np.log(1 + K * (P - off.get_value()))
                                 - zoom.get_value() * LOG_P)
        first = thumbs[0][0]
        self.play(FadeOut(head), FadeOut(note), FadeOut(thumbs[1:]), FadeOut(thumbs[0][1:]),
                  first.animate.set_height(2 * HALF).move_to(PANEL_CENTER), run_time=1.4)
        self.add(panel, frame)
        self.remove(first)
        cap = swap(None, caption("1 · One straight picture",
                                 "Stack the four studies.",
                                 "Zooming in 256× returns",
                                 "the same picture:",
                                 MathTex(r"f(256\,z)=f(z)", color=GOLD, font_size=52)))
        self.play(zoom.animate.set_value(1.0), run_time=7.0, rate_func=smooth)
        zoom.set_value(0.0)                            # identical frame: seamless
        self.play(off.animate.set_value(0.0), run_time=1.5)

        # ------------------------------------------- Act 2: take the log
        tt = ValueTracker(1.0)
        state["zeta"] = lambda: U_STRAIGHT + unroll(tt.get_value())
        cap = swap(cap, caption("2 · Take the logarithm",
                                MathTex(r"\zeta=\log z", color=GOLD, font_size=52),
                                "Cut the plane along a ray",
                                "and unroll it: circles around",
                                "the centre become vertical lines,",
                                "zooming becomes sliding sideways."))
        self.play(tt.animate.set_value(0.0), run_time=6.0, rate_func=smooth)
        self.wait(0.5)

        # ---------------------------------------- Act 3: doubly periodic
        pan = ValueTracker(0.0)
        state["zeta"] = lambda: U_STRAIGHT + K * P + pan.get_value() * LOG_P

        def zeta_to_scene(z, base):
            return p_to_scene((z - base) / K)

        def lattice():
            base = U_STRAIGHT + pan.get_value() * LOG_P
            g = VGroup()
            k0 = int(np.floor((base.real - K - U_STRAIGHT) / LOG_P)) - 1
            for k in range(k0, k0 + 5):
                u = U_STRAIGHT + 0.6 + k * LOG_P
                if abs(u - base.real) < K:
                    a, b = zeta_to_scene(complex(u, -K), base), zeta_to_scene(complex(u, K), base)
                    g.add(Line(a, b, color=SKY, stroke_width=3))
            for v in (-np.pi, np.pi):
                a = zeta_to_scene(complex(base.real - K, v), base)
                b = zeta_to_scene(complex(base.real + K, v), base)
                g.add(DashedLine(a, b, color=SKY, stroke_width=2.5, dash_length=0.12))
            return g

        lat = always_redraw(lattice)
        cap = swap(cap, caption("3 · A doubly periodic picture",
                                MathTex(r"F(\zeta)=f(e^{\zeta})", color=GOLD, font_size=46),
                                "Periods: log 256 sideways",
                                "(one 256× zoom) and 2πi",
                                "upwards (one full turn).",
                                "This is the Leiden picture P4."))
        self.play(Create(lat), run_time=1.0)
        self.play(pan.animate.set_value(1.0), run_time=4.0, rate_func=smooth)
        pan.set_value(0.0)
        PC = complex(-0.3, 0.0)                                # arrow centre on the panel
        V = (LOG_P + 2j * np.pi) / K                           # the lattice vector, panel units
        vec = Arrow(p_to_scene(PC - V / 2), p_to_scene(PC + V / 2),
                    buff=0, color=CORAL, stroke_width=7, max_tip_length_to_length_ratio=0.06)
        vlab = MathTex(r"\log 256+2\pi i", color=CORAL, font_size=40)
        vlab.next_to(vec.get_center(), RIGHT, buff=0.25)
        vlab = VGroup(BackgroundRectangle(vlab, color=BG, fill_opacity=0.85, buff=0.1), vlab)
        self.play(GrowArrow(vec), FadeIn(vlab), run_time=1.2)
        self.wait(1.0)

        # -------------------------------------- Act 4: rotate and scale by alpha
        tau = ValueTracker(0.0)
        end_shift = LAMBDA + ALPHA * C_GALLERY

        def lin():
            s = tau.get_value()
            a = ALPHA ** s
            lam = (1 - s) * U_STRAIGHT + s * end_shift
            return lam, a

        state["zeta"] = lambda: (lambda la: la[0] + la[1] * K * P)(lin())

        def red_arrow():
            lam, a = lin()
            # the same lattice vector in the new coordinates: dp = dzeta / (a K)
            v = (LOG_P + 2j * np.pi) / (a * K)
            return Arrow(p_to_scene(PC - v / 2), p_to_scene(PC + v / 2), buff=0, color=CORAL, stroke_width=7,
                         max_tip_length_to_length_ratio=0.06)

        arrow = always_redraw(red_arrow)
        self.remove(vec)
        self.add(arrow)
        cap = swap(cap, caption("4 · Rotate and scale",
                                MathTex(r"\alpha=\frac{2\pi i+\log 256}{2\pi i}", color=GOLD, font_size=48),
                                MathTex(r"\approx 1-0.8825\,i", color=GOLD, font_size=40),
                                "Multiplying by α turns the",
                                "vector log 256 + 2πi into 2πi:",
                                "one turn now equals one zoom."))
        self.play(FadeOut(lat), FadeOut(vlab), run_time=0.6)
        self.play(tau.animate.set_value(1.0), run_time=6.0, rate_func=smooth)
        self.wait(0.8)
        self.play(FadeOut(arrow), run_time=0.5)

        # ---------------------------------------------- Act 5: exponentiate
        te = ValueTracker(0.0)
        state["zeta"] = lambda: LAMBDA + ALPHA * (C_GALLERY + unroll(te.get_value()))
        cap = swap(cap, caption("5 · Exponentiate",
                                MathTex(r"w=e^{t}", color=GOLD, font_size=50),
                                MathTex(r"g(w)=F(\Lambda+\alpha\log w)", color=GOLD, font_size=44),
                                "Rolling the strip back up",
                                "closes the vertical period",
                                "into circles around one centre."))
        self.play(te.animate.set_value(1.0), run_time=6.0, rate_func=smooth)

        # ------------------------------------------- Act 6: the Print Gallery
        coff = ValueTracker(0.0)
        zg = ValueTracker(0.0)

        def gallery():
            w = np.exp(C_GALLERY) * (1 + K * (P - coff.get_value())) * GAMMA ** (-zg.get_value())
            return LAMBDA + ALPHA * np.log(w)

        state["zeta"] = gallery
        self.play(coff.animate.set_value(1.0 / K), run_time=1.8)
        cap = swap(cap, caption("The Print Gallery",
                                MathTex(r"h(w)=w^{\alpha}", color=GOLD, font_size=56),
                                "Escher's lithograph, with the",
                                "white hole in the middle filled in.",
                                color=GOLD))
        self.wait(3.0)
        cap = swap(cap, caption("It contains itself",
                                "rotated 157.6256°",
                                "and shrunk 22.5837×",
                                MathTex(r"\gamma=\exp\!\Big(\frac{2\pi i\,\log 256}{2\pi i+\log 256}\Big)",
                                        color=GOLD, font_size=36)))
        self.play(zg.animate.set_value(1.0), run_time=8.0, rate_func=linear)
        zg.set_value(0.0)                              # identical frame: seamless
        self.wait(1.0)

        # ----------------------------------------------------- end card
        panel.clear_updaters()
        credits = VGroup(
            Text("The Print Gallery", font_size=56, color=IVORY, weight=BOLD),
            Text("Studies: Leiden project “Escher and the Droste effect”", font_size=26, color=FOG),
            Text("(B. de Smit, H. W. Lenstra Jr., H. Richter, J. Hofstra)", font_size=26, color=FOG),
            Text("Notices of the AMS 50(4), 446–451, 2003", font_size=26, color=FOG),
            Text("Math-To-Manim", font_size=30, color=GOLD),
        ).arrange(DOWN, buff=0.28)
        self.play(FadeOut(Group(panel, frame, cap)), run_time=1.0)
        self.play(FadeIn(credits, shift=0.2 * UP), run_time=1.0)
        self.wait(3.0)
        self.play(FadeOut(credits), run_time=0.8)
