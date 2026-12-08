"""Make a 4 x 3 contact sheet from 12 timestamps of a movie.

Usage: python3 contact_sheet.py <movie.mp4> <sheet.png>
Each tile is 480 x 270 with a 4 px ink gap and a time label in the corner.
"""

import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

TIMES = [5.0, 24.6, 30.0, 42.0, 56.0, 70.0, 81.0, 100.0, 106.0, 122.0, 129.0, 142.0]
COLS, ROWS = 4, 3
TILE_W, TILE_H, GAP = 480, 270, 4
INK = (12, 12, 11)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def frame_at(movie: str, t: float, path: Path) -> Image.Image:
    subprocess.run(
        ["ffmpeg", "-v", "error", "-y", "-ss", f"{t}", "-i", movie, "-frames:v", "1",
         "-vf", f"scale={TILE_W}:{TILE_H}:flags=lanczos", str(path)],
        check=True,
    )
    return Image.open(path).convert("RGB")


def main(movie: str, out: str) -> None:
    sheet = Image.new("RGB", (COLS * TILE_W + (COLS - 1) * GAP, ROWS * TILE_H + (ROWS - 1) * GAP), INK)
    font = ImageFont.truetype(FONT, 17)
    with tempfile.TemporaryDirectory() as tmp:
        for i, t in enumerate(TIMES):
            tile = frame_at(movie, t, Path(tmp) / f"{i}.png")
            draw = ImageDraw.Draw(tile)
            label = f"{t:.1f}s"
            box = draw.textbbox((8, 5), label, font=font)
            draw.rectangle((0, 0, box[2] + 8, box[3] + 6), fill=(2, 2, 2))
            draw.text((8, 5), label, font=font, fill=(255, 255, 255))
            col, row = i % COLS, i // COLS
            sheet.paste(tile, (col * (TILE_W + GAP), row * (TILE_H + GAP)))
    sheet.save(out, optimize=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
