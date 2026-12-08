"""Build the preview GIF, review frames and contact sheet for The Shape and Its Shadow.

Usage: python tools/build_previews.py <film.mp4> <output_dir>

Matches the published Math-To-Manim showcase assets:
  * the-shape-and-its-shadow.gif -- 960x540, 12 fps, the 18 s dissection excerpt (31 s -> 49 s), looping
  * frames/mahler-review-tNNN.png -- full 1280x720 frames at the 23 audited timestamps
  * the-shape-and-its-shadow-contact-sheet.png -- 4 x 6 grid (320x180 thumbs + timestamp strip), 1280x1224
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

REVIEWED_TIMES = [8, 18, 25, 34, 38, 46, 58, 64, 80, 96, 114, 123, 126,
                  129, 138, 141, 143, 148, 154, 160, 167, 170, 177]
GIF_START, GIF_SECONDS, GIF_FPS, GIF_WIDTH = 31.0, 18.0, 12, 960
COLS, TILE_W, THUMB_H, TILE_H = 4, 320, 180, 204
BG = (8, 14, 28)


def run(cmd):
    subprocess.run(cmd, check=True)


def build_gif(video, out):
    vf = (f"fps={GIF_FPS},scale={GIF_WIDTH}:-1:flags=lanczos,split[a][b];"
          "[a]palettegen=max_colors=256:stats_mode=diff[p];"
          "[b][p]paletteuse=dither=sierra2_4a:diff_mode=rectangle")
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(GIF_START), "-t", str(GIF_SECONDS),
         "-i", str(video), "-filter_complex", vf, "-loop", "0", str(out)])


def build_frames_and_sheet(video, outdir):
    frames = []
    for t in REVIEWED_TIMES:
        path = outdir / "frames" / f"mahler-review-t{t:03d}.png"
        path.parent.mkdir(exist_ok=True)
        run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(video),
             "-frames:v", "1", str(path)])
        frames.append((t, path))
    rows = -(-len(frames) // COLS)
    sheet = Image.new("RGB", (COLS * TILE_W, rows * TILE_H), BG)
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("Inter-Regular.otf", 12)
    except OSError:
        font = ImageFont.load_default()
    for i, (t, path) in enumerate(frames):
        x, y = (i % COLS) * TILE_W, (i // COLS) * TILE_H
        with Image.open(path) as img:
            sheet.paste(ImageOps.contain(img.convert("RGB"), (TILE_W, THUMB_H)), (x, y))
        draw.text((x + 8, y + THUMB_H + 4), f"{t}s", fill="white", font=font)
    sheet.save(outdir / "the-shape-and-its-shadow-contact-sheet.png", optimize=True)


def main():
    video, outdir = Path(sys.argv[1]), Path(sys.argv[2])
    outdir.mkdir(parents=True, exist_ok=True)
    build_gif(video, outdir / "the-shape-and-its-shadow.gif")
    build_frames_and_sheet(video, outdir)


if __name__ == "__main__":
    main()
